#!/usr/bin/env python3
"""National rankings for the U.S. Climate & Flood Risk Atlas.

Source: FEMA National Risk Index v1.20 (December 2025), county table
(data/NRI_Table_Counties.csv, 3,232 county records; 3,144 with a composite
score and 88 territory counties rated "Insufficient Data") and hazard list
(data/NRI_HazardInfo.csv, 18 hazards).

Stdlib only. Writes analysis/top_rankings.json and
analysis/national_findings.md, and prints spot checks.

Method rules implemented here (see review/methodology_fixes.md):
- Composite percentile is RISK_SCORE only. The quarantined state-percentile
  field (named once in the output anomaly note) duplicates the national
  score in this extract and is never read or displayed by this script.
- Every percentile is shown at one decimal with its FEMA rating and its
  denominator n. Hazard EAL ranks use the count of counties with a published
  EAL value for that hazard; hazard score percentiles use the (different)
  count of counties with a published score for that hazard. The two
  denominators are never merged.
- Every absolute-EAL ranking carries an EAL-per-capita companion column and
  a buildings / population-equivalence / agriculture split. Population
  equivalence monetizes expected fatality-equivalents at $13.7M each; it is
  not property damage.
- National hazard totals are sums of published county values. A blank cell
  (Not Applicable / Insufficient Data / No Rating) contributes no published
  amount to the sum; that is a coverage statement, not a claim of zero risk,
  and the coverage count travels with every total.
- Combined flooding uses the single project convention: combined flood
  EAL is defined for all 3,232 records and ranked over that universe.
  Inland EAL is published for all 3,232; coastal EAL for 588 counties
  (500 scored + 88 territory counties); the 2,644 counties rated
  "Not Applicable" for coastal flooding are inland-only, labelled as such
  (a defined absence, not an imputed zero). The 88 territory counties lack
  SOVI_SCORE/RESL_SCORE/RISK_SCORE only -- their flood EAL is published, so
  they are included with an extra-caution caveat. Scored-universe combined
  figures appear only as a clearly labelled secondary robustness check.
- Rounding: percentiles/shares to 0.1, money and population to three
  significant figures, per-capita EAL to the nearest dollar. Raw source
  values appear only in the JSON section labelled audit_raw_values.
"""

import csv
import json
import math
import statistics
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COUNTIES_CSV = ROOT / "data" / "NRI_Table_Counties.csv"
HAZARDS_CSV = ROOT / "data" / "NRI_HazardInfo.csv"
JSON_OUT = ROOT / "analysis" / "top_rankings.json"
MD_OUT = ROOT / "analysis" / "national_findings.md"

HAZARD_RANKINGS = [
    ("inland_flooding", "Inland Flooding", "IFLD"),
    ("coastal_flooding", "Coastal Flooding", "CFLD"),
    ("heat_wave", "Heat Wave", "HWAV"),
    ("wildfire", "Wildfire", "WFIR"),
    ("hurricane", "Hurricane", "HRCN"),
]
RATING_ORDER = [
    "Very High", "Relatively High", "Relatively Moderate",
    "Relatively Low", "Very Low", "Insufficient Data",
]
FIVE_RATINGS = set(RATING_ORDER[:5])
DISCLAIMER = (
    "Historical baseline, not a climate forecast: scores are built mainly "
    "from past hazard records and present-day exposure (FEMA National Risk "
    "Index, Dec 2025). They do not project future climate conditions."
)
ATTRIBUTION = (
    "This product uses the Federal Emergency Management Agency's National "
    "Risk Index dataset API or downloadable datasets but is not endorsed by "
    "FEMA. The Federal Government or FEMA cannot vouch for the data or "
    "analyses derived from these data after the data have been retrieved "
    "from the Agency's website(s)."
)
PERCENTILE_DEF = (
    "Scores are national percentile ranks among the 3,144 U.S. counties "
    "FEMA could score in the December 2025 National Risk Index (88 "
    "territory counties have insufficient data and no score). A score of "
    "97.3 means the county's modeled risk value is higher than about 97.3% "
    "of scored counties. It is a rank, not a probability, not a percentage "
    "of land or residents affected, and not a forecast. Hazard scores are "
    "percentile ranks among the counties scored for that hazard only; the "
    "denominator n is stated with every hazard table."
)
EAL_DEF = (
    "Expected annual loss (EAL) is FEMA's modeled long-run average loss "
    "per year, in December 2024 dollars. It sums three unlike things: "
    "building damage, agricultural loss, and expected deaths and injuries "
    "converted to dollars at $13.7 million per fatality-equivalent (the "
    "federal value-of-statistical-life convention; ten injuries count as "
    "one fatality-equivalent). It is not a prediction for next year — most "
    "years lose far less, and a catastrophic year can lose many times the "
    "average. Every EAL figure below is a total unless labelled otherwise, "
    "and its buildings / population-equivalence / agriculture split is "
    "shown as B/P/A shares."
)
ROUNDING = (
    "Rounding rule: percentiles and shares to one decimal; money and "
    "population to three significant figures; per-capita EAL to the "
    "nearest dollar; ranks are integers with denominators, ordered by "
    "unrounded source values. Components may not sum exactly to totals "
    "after rounding. FEMA publishes no confidence intervals in the county "
    "table, so small differences between neighbouring ranks are noise. "
    "Raw source values are kept only in the labelled audit_raw_values "
    "section of top_rankings.json."
)


def num(row, col):
    v = (row.get(col) or "").strip()
    if not v:
        return None
    try:
        return float(v)
    except ValueError:
        return None


def sig(v, n=3):
    if v is None or v == 0:
        return v
    return round(v, -int(math.floor(math.log10(abs(v)))) + (n - 1))


def money(v):
    if v is None:
        return "—"
    for scale, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= scale:
            x = v / scale
            dec = max(0, 2 - int(math.floor(math.log10(abs(x)))))
            return f"${x:,.{dec}f}{suffix}"
    return f"${v:,.0f}"


def pop_fmt(v):
    if v is None:
        return "—"
    if abs(v) >= 1e6:
        x = v / 1e6
        dec = max(0, 2 - int(math.floor(math.log10(abs(x)))))
        return f"{x:,.{dec}f}M"
    if abs(v) >= 1e3:
        return f"{sig(v) / 1e3:,.0f}k"
    return f"{v:,.0f}"


def score_str(v):
    """Single score/percentile display formatter (red team R6-3): 1 dp,
    Decimal ROUND_HALF_UP, rounded ONCE from the full-precision source
    value — identical to score_str in scripts/make_charts.py and the
    app's fmtScore. Never f"{v:.1f}" for a score: half-even on the
    binary float displays exact .x5 halves a tenth low (e.g. an
    EAL_SCORE of 56.25 would print 56.2, not 56.3)."""
    return str(Decimal(repr(float(v))).quantize(Decimal("0.1"),
                                                 rounding=ROUND_HALF_UP))


def one(v):
    """Score/percentile at 1 dp via score_str (all callers pass scores)."""
    return "—" if v is None else score_str(v)


def split_shares(row, prefix=None):
    """B/P/A shares (%) of total EAL, or of one hazard's EAL."""
    if prefix is None:
        total, b = num(row, "EAL_VALT"), num(row, "EAL_VALB")
        p, a = num(row, "EAL_VALPE"), num(row, "EAL_VALA")
    else:
        total, b = num(row, f"{prefix}_EALT"), num(row, f"{prefix}_EALB")
        p, a = num(row, f"{prefix}_EALPE"), num(row, f"{prefix}_EALA")
    if not total:
        return None
    return {
        "buildings_pct": 100.0 * b / total if b is not None else None,
        "population_equivalence_pct": 100.0 * p / total if p is not None else None,
        # None where FEMA does not model agriculture for the hazard.
        "agriculture_pct": 100.0 * a / total if a is not None else None,
    }


def county_entry(rank, row, metric_col, metric_value, hazard_prefix=None):
    pop = num(row, "POPULATION")
    eal_total = num(row, "EAL_VALT")
    entry = {
        "rank": rank,
        "county": row["COUNTY"],
        "county_type": row.get("COUNTYTYPE", ""),
        "state": row["STATE"],
        "state_abbr": row["STATEABBRV"],
        "stcofips": row["STCOFIPS"],
        "population": int(pop) if pop else 0,
        "overall_risk_score_percentile_n3144": num(row, "RISK_SCORE"),
        "overall_risk_rating": row["RISK_RATNG"],
        "total_eal_usd_per_year": eal_total,
        "total_eal_per_capita_usd_per_year": (
            eal_total / pop if eal_total is not None and pop else None
        ),
        "total_eal_split_bpa_pct": split_shares(row),
        "metric_column": metric_col,
        "metric_value": metric_value,
    }
    if hazard_prefix:
        entry["hazard_risk_score_percentile"] = num(row, f"{hazard_prefix}_RISKS")
        entry["hazard_risk_rating"] = row.get(f"{hazard_prefix}_RISKR")
        entry["hazard_eal_per_capita_usd_per_year"] = (
            metric_value / pop if metric_value is not None and pop else None
        )
        entry["hazard_eal_split_bpa_pct"] = split_shares(row, hazard_prefix)
    return entry


def top_counties(rows, col, n, hazard_prefix=None):
    scored = [(num(r, col), r) for r in rows]
    scored = [(v, r) for v, r in scored if v is not None]
    scored.sort(key=lambda t: (-t[0], t[1]["STATE"], t[1]["COUNTY"], t[1]["STCOFIPS"]))
    return [
        county_entry(i + 1, r, col, v, hazard_prefix)
        for i, (v, r) in enumerate(scored[:n])
    ], len(scored)


def publishable(obj, key=""):
    """Round a raw result tree to the publishable rounding rule."""
    if isinstance(obj, dict):
        return {k: publishable(v, k) for k, v in obj.items()}
    if isinstance(obj, list):
        return [publishable(v, key) for v in obj]
    if isinstance(obj, float):
        if any(t in key for t in ("percentile", "score", "pct", "share")):
            return round(obj, 1)
        if "per_capita" in key:
            return round(obj)
        if "fatality" in key or "persons" in key:
            return sig(obj)
        return sig(obj)
    if isinstance(obj, int) and key in ("population", "total_population"):
        return int(sig(obj))
    return obj


def main():
    with open(HAZARDS_CSV, encoding="utf-8-sig", newline="") as f:
        hazards = list(csv.DictReader(f))
    assert len(hazards) == 18
    prefixes = [(h["Hazard"], h["Prefix"]) for h in hazards]
    with open(COUNTIES_CSV, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 3232
    scored_rows = [r for r in rows if num(r, "RISK_SCORE") is not None]
    assert len(scored_rows) == 3144

    total_population = sum(int(num(r, "POPULATION") or 0) for r in rows)
    total_eal = sum(num(r, "EAL_VALT") or 0.0 for r in rows)
    national_split = {
        "buildings_usd_per_year": sum(num(r, "EAL_VALB") or 0.0 for r in rows),
        "population_equivalence_usd_per_year": sum(num(r, "EAL_VALPE") or 0.0 for r in rows),
        "agriculture_usd_per_year": sum(num(r, "EAL_VALA") or 0.0 for r in rows),
        "fatality_equivalents_per_year": sum(num(r, "EAL_VALP") or 0.0 for r in rows),
    }
    for k in ("buildings", "population_equivalence", "agriculture"):
        national_split[f"{k}_pct"] = (
            100.0 * national_split[f"{k}_usd_per_year"] / total_eal
        )
    per_capita = [
        num(r, "EAL_VALT") / num(r, "POPULATION")
        for r in rows if num(r, "POPULATION") and num(r, "EAL_VALT") is not None
    ]
    median_per_capita = statistics.median(per_capita)

    def combined_flood(row):
        """Project convention: defined for all 3,232 records; see header.

        Inland EAL is published everywhere; coastal EAL is added where
        published (588 = 500 scored + 88 territory). Blank coastal EAL is
        always coastal "Not Applicable" (asserted below): inland-only,
        labelled as such, never an imputed zero for missing data.
        """
        inland, coastal = num(row, "IFLD_EALT"), num(row, "CFLD_EALT")
        if inland is None:
            return None
        return inland + (coastal if coastal is not None else 0.0)

    assert sum(num(r, "IFLD_EALT") is not None for r in rows) == 3232
    assert sum(num(r, "CFLD_EALT") is not None for r in rows) == 588
    assert sum(num(r, "CFLD_EALT") is not None for r in scored_rows) == 500
    assert sum(num(r, "CFLD_EALT") is not None
               for r in rows if num(r, "RISK_SCORE") is None) == 88
    assert {r["CFLD_RISKR"] for r in rows
            if num(r, "CFLD_EALT") is None} == {"Not Applicable"}
    assert sum(num(r, "CFLD_EALT") is None for r in rows) == 2644

    def combined_split(subset, combined_total):
        return {
            "buildings_pct": 100.0 * sum(
                (num(r, "IFLD_EALB") or 0.0) + (num(r, "CFLD_EALB") or 0.0)
                for r in subset) / combined_total,
            "population_equivalence_pct": 100.0 * sum(
                (num(r, "IFLD_EALPE") or 0.0) + (num(r, "CFLD_EALPE") or 0.0)
                for r in subset) / combined_total,
            # Coastal flooding models no agriculture component.
            "agriculture_pct": 100.0 * sum(
                num(r, "IFLD_EALA") or 0.0 for r in subset) / combined_total,
        }

    combined_all = sum(combined_flood(r) for r in rows)
    combined_block = {
        "convention": (
            "Combined flood EAL is defined for all 3,232 records: inland "
            "EAL published for all 3,232; coastal EAL published for 588 "
            "counties (500 scored + 88 territory counties); 2,644 coastal "
            "'Not Applicable' counties are inland-only, labelled as such. "
            "The 88 territory counties lack SOVI_SCORE/RESL_SCORE/"
            "RISK_SCORE only -- their flood EAL is published, so they are "
            "included with an extra-caution caveat. National combined "
            "flood EAL is not a lower bound. This atlas-derived sum "
            "excludes hurricane-attributed flood damage."
        ),
        "universe_all_records_n": len(rows),
        "inland_published_n": 3232,
        "coastal_published_n": 588,
        "coastal_published_scored_n": 500,
        "coastal_published_territory_no_score_n": 88,
        "coastal_not_applicable_inland_only_n": 2644,
        "inland_flood_usd_per_year": sum(
            num(r, "IFLD_EALT") or 0.0 for r in rows),
        "coastal_flood_usd_per_year": sum(
            num(r, "CFLD_EALT") or 0.0 for r in rows),
        "combined_flood_usd_per_year": combined_all,
        "national_total_eal_usd_per_year": total_eal,
        "combined_flood_share_of_national_eal_pct":
            100.0 * combined_all / total_eal,
        "median_county_flood_share_pct_all_3232": statistics.median(
            100.0 * combined_flood(r) / num(r, "EAL_VALT") for r in rows),
        "combined_flood_split_bpa_pct": combined_split(rows, combined_all),
        "robustness_scored_universe_only": {
            "label": "Secondary robustness check only -- not the headline "
                     "combined-flood universe.",
            "universe_scored_counties_n": len(scored_rows),
            "inland_flood_usd_per_year": sum(
                num(r, "IFLD_EALT") or 0.0 for r in scored_rows),
            "coastal_flood_usd_per_year": sum(
                num(r, "CFLD_EALT") or 0.0 for r in scored_rows),
            "combined_flood_usd_per_year": sum(
                combined_flood(r) for r in scored_rows),
            "robustness_universe_total_eal_usd_per_year": sum(
                num(r, "EAL_VALT") or 0.0 for r in scored_rows),
        },
    }
    _rob = combined_block["robustness_scored_universe_only"]
    _rob["combined_flood_share_of_scored_eal_pct"] = (
        100.0 * _rob["combined_flood_usd_per_year"]
        / _rob["robustness_universe_total_eal_usd_per_year"])
    _rob["median_county_flood_share_pct_scored_3144"] = statistics.median(
        100.0 * combined_flood(r) / num(r, "EAL_VALT") for r in scored_rows)
    _rob["combined_flood_split_bpa_pct"] = combined_split(
        scored_rows, _rob["combined_flood_usd_per_year"])

    hazard_totals = []
    for name, prefix in prefixes:
        vals = [num(r, f"{prefix}_EALT") for r in rows]
        present = [v for v in vals if v is not None]
        total = sum(present)
        comp = {}
        for label, suffix in (("buildings", "EALB"),
                              ("population_equivalence", "EALPE"),
                              ("agriculture", "EALA")):
            cvals = [num(r, f"{prefix}_{suffix}") for r in rows]
            cpresent = [v for v in cvals if v is not None]
            comp[label] = {
                "usd_per_year": sum(cpresent) if cpresent else None,
                "pct_of_hazard_eal": (
                    100.0 * sum(cpresent) / total if cpresent and total else None
                ),
                "modeled": bool(cpresent),
            }
        hazard_totals.append({
            "hazard": name, "prefix": prefix, "column": f"{prefix}_EALT",
            "national_eal_usd_per_year": total,
            "share_of_national_eal_pct": 100.0 * total / total_eal,
            "counties_with_eal_value_n": len(present),
            "counties_with_risk_score_n": sum(
                1 for r in rows if num(r, f"{prefix}_RISKS") is not None),
            "counties_rated_n": sum(
                1 for r in rows if r.get(f"{prefix}_RISKR") in FIVE_RATINGS),
            "eal_split": comp,
        })
    hazard_totals.sort(key=lambda h: -h["national_eal_usd_per_year"])
    for i, h in enumerate(hazard_totals):
        h["rank"] = i + 1
    hazard_by_prefix = {h["prefix"]: h for h in hazard_totals}

    # States: median county percentile (an order statistic) replaces the
    # former mean of percentiles; plus share rated Relatively/Very High.
    by_state = defaultdict(list)
    for r in rows:
        by_state[(r["STATE"], r["STATEABBRV"])].append(r)
    state_aggs = []
    for (state, abbr), srows in by_state.items():
        scores = [num(r, "RISK_SCORE") for r in srows]
        scores = [s for s in scores if s is not None]
        eal = sum(num(r, "EAL_VALT") or 0.0 for r in srows)
        pop = sum(int(num(r, "POPULATION") or 0) for r in srows)
        high = sum(1 for r in srows
                   if r["RISK_RATNG"] in ("Relatively High", "Very High"))
        state_aggs.append({
            "state": state, "state_abbr": abbr,
            "county_count": len(srows),
            "counties_scored_n": len(scores),
            "total_eal_usd_per_year": eal,
            "share_of_national_eal_pct": 100.0 * eal / total_eal,
            "eal_per_capita_usd_per_year": eal / pop if pop else None,
            "median_county_risk_score_percentile": (
                statistics.median(scores) if scores else None),
            "counties_relatively_or_very_high_n": high,
            "counties_relatively_or_very_high_pct_of_scored": (
                100.0 * high / len(scores) if scores else None),
            "population": pop,
        })
    state_aggs.sort(key=lambda s: -s["total_eal_usd_per_year"])
    top_states = state_aggs[:15]
    for i, s in enumerate(top_states):
        s["rank"] = i + 1

    rating_counts = Counter(r["RISK_RATNG"] for r in rows)
    rating_pop = Counter()
    for r in rows:
        rating_pop[r["RISK_RATNG"]] += int(num(r, "POPULATION") or 0)
    ratings = [{
        "rating": rating,
        "county_count": rating_counts.get(rating, 0),
        "share_of_3232_counties_pct": 100.0 * rating_counts.get(rating, 0) / len(rows),
        "population": rating_pop.get(rating, 0),
        "share_of_population_pct": 100.0 * rating_pop.get(rating, 0) / total_population,
    } for rating in RATING_ORDER]
    assert sum(rating_counts.values()) == len(rows)

    very_high = [r for r in rows if r["RISK_RATNG"] == "Very High"]
    vh_pop = sum(int(num(r, "POPULATION") or 0) for r in very_high)
    vh_eal = sum(num(r, "EAL_VALT") or 0.0 for r in very_high)
    at_top = sorted(
        (r for r in scored_rows if num(r, "RISK_SCORE") >= 99.9),
        key=lambda r: -num(r, "RISK_SCORE"))

    top25, top25_n = top_counties(rows, "RISK_SCORE", 25)
    top15_eal, top15_n = top_counties(rows, "EAL_VALT", 15)
    hazard_rankings = {}
    for key, name, prefix in HAZARD_RANKINGS:
        entries, eal_n = top_counties(rows, f"{prefix}_EALT", 15, prefix)
        hazard_rankings[key] = {
            "hazard": name, "prefix": prefix, "column": f"{prefix}_EALT",
            "ranked_among_counties_with_eal_value_n": eal_n,
            "hazard_score_percentile_denominator_n":
                hazard_by_prefix[prefix]["counties_with_risk_score_n"],
            "top15": entries,
        }

    suffolk = next(r for r in rows if r["STCOFIPS"] == "36103")
    def rank_of(col, value, pool=rows):
        return 1 + sum(1 for r in pool
                       if num(r, col) is not None and num(r, col) > value)
    suffolk_summary = {
        "county": suffolk["COUNTY"], "state_abbr": suffolk["STATEABBRV"],
        "stcofips": suffolk["STCOFIPS"],
        "population": int(num(suffolk, "POPULATION")),
        "overall_risk_score_percentile": num(suffolk, "RISK_SCORE"),
        "overall_risk_rating": suffolk["RISK_RATNG"],
        "rank_by_overall_risk_score": rank_of("RISK_SCORE", num(suffolk, "RISK_SCORE")),
        "rank_by_overall_risk_score_denominator_n": len(scored_rows),
        "total_eal_usd_per_year": num(suffolk, "EAL_VALT"),
        "total_eal_split_bpa_pct": split_shares(suffolk),
        "rank_by_total_eal": rank_of("EAL_VALT", num(suffolk, "EAL_VALT")),
        "rank_by_total_eal_denominator_n": sum(
            1 for r in rows if num(r, "EAL_VALT") is not None),
        "total_eal_per_capita_usd_per_year":
            num(suffolk, "EAL_VALT") / num(suffolk, "POPULATION"),
        "median_county_eal_per_capita_usd_per_year": median_per_capita,
        "inland_flooding_eal_usd_per_year": num(suffolk, "IFLD_EALT"),
        "rank_by_inland_flooding_eal": rank_of("IFLD_EALT", num(suffolk, "IFLD_EALT")),
        "rank_by_inland_flooding_eal_denominator_n":
            hazard_by_prefix["IFLD"]["counties_with_eal_value_n"],
        "coastal_flooding_eal_usd_per_year": num(suffolk, "CFLD_EALT"),
        "rank_by_coastal_flooding_eal": rank_of("CFLD_EALT", num(suffolk, "CFLD_EALT")),
        "rank_by_coastal_flooding_eal_denominator_n":
            hazard_by_prefix["CFLD"]["counties_with_eal_value_n"],
        "coastal_flooding_score_percentile": num(suffolk, "CFLD_RISKS"),
        "coastal_flooding_rating": suffolk["CFLD_RISKR"],
        "coastal_flooding_score_denominator_n":
            hazard_by_prefix["CFLD"]["counties_with_risk_score_n"],
        "combined_flood_eal_usd_per_year": combined_flood(suffolk),
        "combined_flood_share_of_total_eal_pct":
            100.0 * combined_flood(suffolk) / num(suffolk, "EAL_VALT"),
        "rank_by_combined_flood_eal": 1 + sum(
            1 for r in rows
            if combined_flood(r) > combined_flood(suffolk)),
        "rank_by_combined_flood_eal_denominator_n": len(rows),
        "robustness_rank_by_combined_flood_eal_scored_only": 1 + sum(
            1 for r in scored_rows
            if combined_flood(r) > combined_flood(suffolk)),
        "robustness_rank_by_combined_flood_eal_scored_denominator_n":
            len(scored_rows),
    }

    raw = {
        "metadata": {
            "title": "U.S. Climate & Flood Risk Atlas — national rankings",
            "source": "FEMA National Risk Index v1.20 (December 2025), county table",
            "source_url": "https://www.fema.gov/about/openfema/data-sets/national-risk-index-data",
            "accessed": "2026-12-23",
            "source_files": ["data/NRI_Table_Counties.csv", "data/NRI_HazardInfo.csv"],
            "county_records": len(rows),
            "counties_scored_n": len(scored_rows),
            "counties_insufficient_data_n": len(rows) - len(scored_rows),
            "hazard_count": len(prefixes),
            "total_population": total_population,
            "total_expected_annual_loss_usd_per_year": total_eal,
            "national_eal_split": national_split,
            "median_county_eal_per_capita_usd_per_year": median_per_capita,
            "disclaimer": DISCLAIMER,
            "percentile_definition": PERCENTILE_DEF,
            "eal_definition": EAL_DEF,
            "rounding_rule": ROUNDING,
            "attribution": ATTRIBUTION,
            "anomaly_note": (
                "Quarantined field: RISK_SPCTL is defined as a state "
                "percentile in FEMA's v1.20 dictionary but duplicates the "
                "national RISK_SCORE for all 3,144 scored counties in this "
                "extract; it is not read or displayed anywhere in this "
                "output. Composite percentile is RISK_SCORE only."
            ),
            "combined_flood_convention": combined_block["convention"],
        },
        "top25_by_overall_risk_score": {
            "ranked_among_scored_counties_n": top25_n, "entries": top25},
        "top15_by_total_expected_annual_loss": {
            "ranked_among_counties_with_eal_value_n": top15_n,
            "entries": top15_eal},
        "hazard_county_rankings": hazard_rankings,
        "national_eal_by_hazard_ranked": hazard_totals,
        "combined_flood_all_records": combined_block,
        "top15_states_by_total_eal": top_states,
        "county_count_by_risk_rating": ratings,
        "very_high_risk": {
            "county_count": len(very_high), "population": vh_pop,
            "share_of_national_population_pct": 100.0 * vh_pop / total_population,
            "total_eal_usd_per_year": vh_eal,
            "share_of_national_eal_pct": 100.0 * vh_eal / total_eal,
            "eal_per_capita_usd_per_year": vh_eal / vh_pop,
            "counties": [f"{r['COUNTY']}, {r['STATEABBRV']}" for r in sorted(
                very_high, key=lambda r: -num(r, "RISK_SCORE"))],
        },
        "top_score_tie_note": {
            "counties_at_or_above_99_9_n": len(at_top),
            "counties": [{
                "county": r["COUNTY"], "state_abbr": r["STATEABBRV"],
                "overall_risk_score_percentile": num(r, "RISK_SCORE"),
                "overall_risk_rating": r["RISK_RATNG"],
            } for r in at_top],
            "note": (
                "Ranks follow unrounded source values. Los Angeles is the "
                "only county at exactly 100.0 before rounding; at the "
                "published one-decimal rounding Cook also displays as "
                "100.0 while remaining rank #2. Percentile gaps at the top "
                "are not risk ratios."
            ),
        },
        "suffolk_county_ny_case_study": suffolk_summary,
    }

    output = {
        "metadata": publishable(raw["metadata"]),
        "publishable_rounded": publishable(
            {k: v for k, v in raw.items() if k != "metadata"}),
        "audit_raw_values": {
            "_label": ("AUDIT ONLY — raw unrounded source/derived values "
                       "for reproducibility checks. Do not publish from "
                       "this section; use publishable_rounded."),
            **{k: v for k, v in raw.items() if k != "metadata"},
        },
    }
    JSON_OUT.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    MD_OUT.write_text(render_markdown(raw), encoding="utf-8")

    hazard_sum = sum(h["national_eal_usd_per_year"] for h in hazard_totals)
    print("SPOT CHECKS")
    print(f"  county records {len(rows)}; scored {len(scored_rows)}; "
          f"Insufficient Data {len(rows) - len(scored_rows)}")
    print(f"  18-hazard published-value sum {money(hazard_sum)}/yr vs "
          f"EAL_VALT sum {money(total_eal)}/yr (reconciles within $1: "
          f"{abs(hazard_sum - total_eal) < 1.0})")
    assert abs(hazard_sum - total_eal) < 1.0
    print(f"  counties >=99.9 percentile: {len(at_top)}; exactly 100.0: "
          f"{sum(1 for r in rows if num(r, 'RISK_SCORE') == 100.0)}")
    print(f"  Suffolk: percentile {one(suffolk_summary['overall_risk_score_percentile'])} "
          f"({suffolk_summary['overall_risk_rating']}), "
          f"#{suffolk_summary['rank_by_overall_risk_score']} of {len(scored_rows):,} scored; "
          f"EAL {money(suffolk_summary['total_eal_usd_per_year'])}/yr")
    print(f"Wrote {JSON_OUT} and {MD_OUT}")


def per_capita_fmt(v):
    return "<$1" if v is not None and 0 <= v < 0.5 else f"${v:,.0f}"


def split_cell(split):
    if not split:
        return "—"
    def f(v):
        if v is None:
            return "n/m"
        return "<0.1" if 0 < v < 0.05 else f"{v:.1f}"
    return (f"{f(split['buildings_pct'])}/{f(split['population_equivalence_pct'])}"
            f"/{f(split['agriculture_pct'])}")


def county_name(e):
    ctype = (e.get("county_type") or "").strip()
    return e["county"] if ctype in ("", "County") else f"{e['county']} ({ctype.lower()})"


def overall_table(entries):
    lines = [
        "| Rank | County | State | Total EAL/yr | EAL/capita/yr | Split B/P/A % | "
        "Overall percentile (n=3,144 scored) | Rating | Population |",
        "|---:|---|---|---:|---:|---|---:|---|---:|",
    ]
    for e in entries:
        lines.append(
            f"| {e['rank']} | {county_name(e)} | {e['state_abbr']} | "
            f"{money(e['total_eal_usd_per_year'])} | "
            f"{per_capita_fmt(e['total_eal_per_capita_usd_per_year'])} | "
            f"{split_cell(e['total_eal_split_bpa_pct'])} | "
            f"{one(e['overall_risk_score_percentile_n3144'])} | "
            f"{e['overall_risk_rating']} | {pop_fmt(e['population'])} |")
    return "\n".join(lines)


def hazard_table(block):
    n_eal = block["ranked_among_counties_with_eal_value_n"]
    n_score = block["hazard_score_percentile_denominator_n"]
    lines = [
        f"Ranked by {block['hazard'].lower()} EAL among the {n_eal:,} counties "
        f"with a published {block['hazard'].lower()} EAL value. The hazard "
        f"percentile is that hazard's own score among the {n_score:,} counties "
        f"scored for {block['hazard'].lower()} — a different denominator, "
        f"shown separately and never merged with the EAL rank. Counties where "
        f"the hazard is Not Applicable have no published EAL value here; "
        f"a missing hazard score is not missing EAL (the 88 territory "
        f"counties' EAL values are published), and absence is not low risk.",
        "",
        f"| Rank (of {n_eal:,}) | County | State | {block['hazard']} EAL/yr | "
        f"Hazard EAL/capita/yr | Split B/P/A % | Hazard percentile (n={n_score:,}) | "
        f"Hazard rating | Population |",
        "|---:|---|---|---:|---:|---|---:|---|---:|",
    ]
    for e in block["top15"]:
        lines.append(
            f"| {e['rank']} | {county_name(e)} | {e['state_abbr']} | "
            f"{money(e['metric_value'])} | "
            f"{per_capita_fmt(e['hazard_eal_per_capita_usd_per_year'])} | "
            f"{split_cell(e['hazard_eal_split_bpa_pct'])} | "
            f"{one(e['hazard_risk_score_percentile'])} | "
            f"{e['hazard_risk_rating']} | {pop_fmt(e['population'])} |")
    return "\n".join(lines)


def render_markdown(raw):
    m = raw["metadata"]
    hazards = raw["national_eal_by_hazard_ranked"]
    flood = {h["prefix"]: h for h in hazards}
    combined = raw["combined_flood_all_records"]
    combined_rob = combined["robustness_scored_universe_only"]
    states = raw["top15_states_by_total_eal"]
    vh = raw["very_high_risk"]
    suf = raw["suffolk_county_ny_case_study"]
    top25 = raw["top25_by_overall_risk_score"]["entries"]
    top15 = raw["top15_by_total_expected_annual_loss"]["entries"]
    split = m["national_eal_split"]
    top3_share = sum(h["share_of_national_eal_pct"] for h in hazards[:3])
    top15_share = 100.0 * sum(e["total_eal_usd_per_year"] for e in top15) \
        / m["total_expected_annual_loss_usd_per_year"]
    la, cook = top25[0], top15[1]

    out = []
    a = out.append
    a("# U.S. Climate & Flood Risk Atlas — National Findings\n")
    a(f"> {DISCLAIMER}\n")
    a("Source: FEMA National Risk Index v1.20 (December 2025), "
      "3,232 county records of which 3,144 are scored and 88 territory "
      "counties are \"Insufficient Data\" with no composite score, across "
      "18 natural hazards. Computed from the county table by "
      "`analysis/compute_rankings.py`; machine-readable results (rounded "
      "publishable values plus a labelled raw audit section) are in "
      "`analysis/top_rankings.json`.\n")
    a(f"**How to read percentiles.** {PERCENTILE_DEF}\n")
    a(f"**How to read EAL.** {EAL_DEF}\n")
    a(f"**Rounding and uncertainty.** {ROUNDING} These are modeled "
      "estimates, not measurements; flood-loss research finds absolute "
      "expected-annual-damage estimates can plausibly vary several-fold "
      "under alternative assumptions, even when relative comparisons are "
      "more stable.\n")

    a("## Headline findings\n")
    a(f"- **Modeled national EAL totals "
      f"{money(m['total_expected_annual_loss_usd_per_year'])}/yr** across "
      f"all 3,232 county records and 18 hazards: buildings "
      f"{money(split['buildings_usd_per_year'])}/yr "
      f"({split['buildings_pct']:.1f}%), population equivalence "
      f"{money(split['population_equivalence_usd_per_year'])}/yr "
      f"({split['population_equivalence_pct']:.1f}%, about "
      f"{sig(split['fatality_equivalents_per_year']):,.0f} expected "
      f"fatality-equivalents/yr at $13.7M each), agriculture "
      f"{money(split['agriculture_usd_per_year'])}/yr "
      f"({split['agriculture_pct']:.1f}%). The median county's EAL per "
      f"capita is ${m['median_county_eal_per_capita_usd_per_year']:,.0f}/yr "
      f"(median over 3,232 counties) — the normalized companion to every "
      f"absolute ranking below.")
    a(f"- **{hazards[0]['hazard']} is the costliest hazard nationally** at "
      f"{money(hazards[0]['national_eal_usd_per_year'])}/yr "
      f"({hazards[0]['share_of_national_eal_pct']:.1f}% of national EAL; "
      f"published for {hazards[0]['counties_with_eal_value_n']:,} counties), "
      f"followed by {hazards[1]['hazard']} "
      f"({money(hazards[1]['national_eal_usd_per_year'])}/yr, "
      f"{hazards[1]['share_of_national_eal_pct']:.1f}%) and "
      f"{hazards[2]['hazard']} "
      f"({money(hazards[2]['national_eal_usd_per_year'])}/yr, "
      f"{hazards[2]['share_of_national_eal_pct']:.1f}%). The top three "
      f"hazards are {top3_share:.1f}% of modeled EAL. Hazard inputs cover "
      f"different periods and methods, so cross-hazard ranks compare "
      f"estimates of unequal vintage and uncertainty.")
    a(f"- **Flooding combined (all 3,232 records):** under the single "
      f"project convention (combined flood EAL defined for all 3,232 "
      f"records: inland EAL published for all 3,232, coastal EAL for 588 "
      f"counties = 500 scored + 88 territory counties, and 2,644 coastal "
      f"'Not Applicable' counties inland-only, labelled as such; the 88 "
      f"territory counties lack SOVI/RESL/RISK scores only -- their flood "
      f"EAL is published, so they are included with an extra-caution "
      f"caveat), combined flood EAL is "
      f"{money(combined['combined_flood_usd_per_year'])}/yr -- inland "
      f"{money(combined['inland_flood_usd_per_year'])}/yr plus coastal "
      f"{money(combined['coastal_flood_usd_per_year'])}/yr -- "
      f"{combined['combined_flood_share_of_national_eal_pct']:.1f}% of "
      f"national total EAL "
      f"({money(combined['national_total_eal_usd_per_year'])}/yr over all "
      f"3,232 records; split B/P/A "
      f"{split_cell(combined['combined_flood_split_bpa_pct'])}%; not a lower "
      f"bound). The median county flood share is "
      f"{combined['median_county_flood_share_pct_all_3232']:.1f}% over all "
      f"3,232 counties. Inland flooding ranks "
      f"#{flood['IFLD']['rank']} of 18 hazards by national EAL; coastal "
      f"flooding ranks #{flood['CFLD']['rank']} of 18. Secondary robustness "
      f"check only (scored universe): combined flood EAL is "
      f"{money(combined_rob['combined_flood_usd_per_year'])}/yr "
      f"({combined_rob['combined_flood_share_of_scored_eal_pct']:.1f}% of "
      f"scored-county EAL) and the median county flood share is "
      f"{combined_rob['median_county_flood_share_pct_scored_3144']:.1f}% "
      f"over the 3,144 scored counties. This atlas-derived sum excludes "
      f"hurricane-attributed flood damage, and real compound events do not "
      f"respect hazard silos.")
    a(f"- **Risk is concentrated.** Only {vh['county_count']} of 3,144 "
      f"scored counties are rated **Very High** overall, yet they hold "
      f"{pop_fmt(vh['population'])} people "
      f"({vh['share_of_national_population_pct']:.1f}% of the dataset "
      f"population) and {money(vh['total_eal_usd_per_year'])}/yr "
      f"({vh['share_of_national_eal_pct']:.1f}%) of national EAL — "
      f"${vh['eal_per_capita_usd_per_year']:,.0f} per capita/yr in those "
      f"counties. Rating bands are not percentile quintiles: 17 counties "
      f"are Very High while 1,345 are Very Low, because bands are cut from "
      f"the skewed distribution of risk values.")
    a(f"- **Los Angeles County, CA ranks #1 of 3,144 scored counties** "
      f"(percentile {one(la['overall_risk_score_percentile_n3144'])}, "
      f"rating {la['overall_risk_rating']}) with total EAL "
      f"{money(la['total_eal_usd_per_year'])}/yr "
      f"(${la['total_eal_per_capita_usd_per_year']:,.0f} per capita/yr; "
      f"split B/P/A {split_cell(la['total_eal_split_bpa_pct'])}%) — about "
      f"{la['total_eal_usd_per_year'] / cook['total_eal_usd_per_year']:.1f}× "
      f"the next county by EAL ({cook['county']}, {cook['state_abbr']}, "
      f"{money(cook['total_eal_usd_per_year'])}/yr, "
      f"${cook['total_eal_per_capita_usd_per_year']:,.0f} per capita/yr). "
      f"The top 15 counties by absolute EAL hold {top15_share:.1f}% of "
      f"national EAL; absolute ranks reward exposed population and "
      f"building value, so read them with the per-capita column.")
    a(f"- **Tie/rounding note at the top:** "
      f"{raw['top_score_tie_note']['counties_at_or_above_99_9_n']} counties "
      f"sit at or above the 99.9th percentile (of 3,144 scored). Los "
      f"Angeles is the only county at exactly 100.0 before rounding; Cook "
      f"County displays as 100.0 at one-decimal rounding while remaining "
      f"rank #2. Ranks follow unrounded values, and percentile gaps are "
      f"not risk ratios.")
    ca, tx, fl = states[0], states[1], states[2]
    a(f"- **{ca['state']} has the largest state EAL total** at "
      f"{money(ca['total_eal_usd_per_year'])}/yr "
      f"({ca['share_of_national_eal_pct']:.1f}% of national EAL; "
      f"${ca['eal_per_capita_usd_per_year']:,.0f} per capita/yr) across "
      f"{ca['county_count']} counties, ahead of {tx['state']} "
      f"({money(tx['total_eal_usd_per_year'])}/yr; "
      f"${tx['eal_per_capita_usd_per_year']:,.0f} per capita/yr across "
      f"{tx['county_count']} counties) and {fl['state']} "
      f"({money(fl['total_eal_usd_per_year'])}/yr; "
      f"${fl['eal_per_capita_usd_per_year']:,.0f} per capita/yr across "
      f"{fl['county_count']} counties). Each per-capita figure divides "
      f"the state's summed county EAL by its summed county population "
      f"(2020 Census populations in the NRI table; state denominators: "
      f"{ca['state']} {pop_fmt(ca['population'])}, {tx['state']} "
      f"{pop_fmt(tx['population'])}, {fl['state']} "
      f"{pop_fmt(fl['population'])} residents), so the absolute state "
      f"ranking — which rewards population — is paired with its "
      f"per-resident companion.")
    a(f"- **Case study — Suffolk County, NY:** percentile "
      f"{one(suf['overall_risk_score_percentile'])} of 3,144 scored "
      f"counties (rank #{suf['rank_by_overall_risk_score']} of 3,144; "
      f"rating {suf['overall_risk_rating']}), total EAL "
      f"{money(suf['total_eal_usd_per_year'])}/yr (rank "
      f"#{suf['rank_by_total_eal']} of "
      f"{suf['rank_by_total_eal_denominator_n']:,}; split B/P/A "
      f"{split_cell(suf['total_eal_split_bpa_pct'])}%), but only "
      f"${suf['total_eal_per_capita_usd_per_year']:,.0f} per capita/yr "
      f"versus the ${suf['median_county_eal_per_capita_usd_per_year']:,.0f} "
      f"county median — exposure-driven, not per-resident extreme. Inland "
      f"flooding is {money(suf['inland_flooding_eal_usd_per_year'])}/yr "
      f"(rank #{suf['rank_by_inland_flooding_eal']} of "
      f"{suf['rank_by_inland_flooding_eal_denominator_n']:,} with inland-"
      f"flood EAL values); coastal flooding is "
      f"{money(suf['coastal_flooding_eal_usd_per_year'])}/yr (EAL rank "
      f"#{suf['rank_by_coastal_flooding_eal']} of "
      f"{suf['rank_by_coastal_flooding_eal_denominator_n']} with coastal-"
      f"flood EAL values; score percentile "
      f"{one(suf['coastal_flooding_score_percentile'])} among "
      f"{suf['coastal_flooding_score_denominator_n']} scored for coastal "
      f"flooding, rating {suf['coastal_flooding_rating']}). Combined "
      f"flooding is {money(suf['combined_flood_eal_usd_per_year'])}/yr "
      f"({suf['combined_flood_share_of_total_eal_pct']:.1f}% of Suffolk's "
      f"total EAL), rank #{suf['rank_by_combined_flood_eal']} of "
      f"{suf['rank_by_combined_flood_eal_denominator_n']:,} under the "
      f"project convention above (secondary robustness check only: also "
      f"#{suf['robustness_rank_by_combined_flood_eal_scored_only']} of "
      f"{suf['robustness_rank_by_combined_flood_eal_scored_denominator_n']:,} "
      f"scored counties).")
    a("")

    a("## Top 25 counties by overall risk score (RISK_SCORE, n=3,144 scored)\n")
    a(overall_table(top25))
    a("\nPercentile = national rank among 3,144 scored counties (88 "
      "Insufficient Data counties have no score); rating is FEMA's label. "
      "Split B/P/A = buildings / population-equivalence / agriculture "
      "shares of total EAL (%); \"n/m\" = not modeled for that hazard. "
      "Four counties are at or above 99.9; see the tie/rounding note "
      "above.\n")

    a("## Top 15 counties by total EAL (EAL_VALT, n=3,232 with values)\n")
    a(overall_table(top15))
    a("\nAbsolute EAL ranks are paired with EAL per capita and the B/P/A "
      "split in the same table; a high absolute rank largely reflects "
      "exposed people and building value.\n")

    for key in ("inland_flooding", "coastal_flooding", "heat_wave",
                "wildfire", "hurricane"):
        block = raw["hazard_county_rankings"][key]
        a(f"## Top 15 counties by {block['hazard'].lower()} EAL "
          f"({block['column']})\n")
        a(hazard_table(block))
        if key == "heat_wave":
            a("\nHeat-wave EAL is almost entirely monetized mortality "
              "(population equivalence), not building damage — see the "
              "B/P/A split column before comparing it with flood EAL.")
        a("")

    a("## National EAL by hazard (all 18, ranked by published-value sum)\n")
    a("| Rank (of 18) | Hazard | National EAL/yr | Share of national EAL | "
      "Counties with EAL value (n) | Counties scored for hazard (n) | "
      "Split B/P/A % |")
    a("|---:|---|---:|---:|---:|---:|---|")
    for h in hazards:
        comp = h["eal_split"]
        split = {
            "buildings_pct": comp["buildings"]["pct_of_hazard_eal"],
            "population_equivalence_pct":
                comp["population_equivalence"]["pct_of_hazard_eal"],
            "agriculture_pct": comp["agriculture"]["pct_of_hazard_eal"],
        }
        a(f"| {h['rank']} | {h['hazard']} | "
          f"{money(h['national_eal_usd_per_year'])} | "
          f"{'<0.1' if 0 < h['share_of_national_eal_pct'] < 0.05 else format(h['share_of_national_eal_pct'], '.1f')}% | "
          f"{h['counties_with_eal_value_n']:,} | "
          f"{h['counties_with_risk_score_n']:,} | {split_cell(split)} |")
    a("\nTotals sum published county values only. A blank source cell "
      "contributes no published amount; that is a coverage limit, not "
      "evidence of zero risk -- except coastal flooding, where the 2,644 "
      "blank cells are all 'Not Applicable' (inland-only, labelled; see "
      "the combined-flood convention above), while the 88 territory "
      "counties' coastal EAL is published. EAL-value counts and score "
      "counts differ by hazard and are both shown. Not every hazard models "
      "all three components (drought is agriculture-only; \"n/m\" = not "
      "modeled).\n")

    a("## Top 15 states by total EAL\n")
    a("| Rank | State | Total EAL/yr | Share of national EAL | "
      "EAL/capita/yr | Median county percentile (of 3,144 scored) | "
      "Counties Relatively/Very High (of scored) | Counties (scored) | "
      "Population |")
    a("|---:|---|---:|---:|---:|---:|---|---:|---:|")
    for s in states:
        med = one(s["median_county_risk_score_percentile"])
        high_pct = s["counties_relatively_or_very_high_pct_of_scored"]
        high = ("—" if high_pct is None else
                f"{s['counties_relatively_or_very_high_n']} ({high_pct:.1f}%)")
        a(f"| {s['rank']} | {s['state']} ({s['state_abbr']}) | "
          f"{money(s['total_eal_usd_per_year'])} | "
          f"{s['share_of_national_eal_pct']:.1f}% | "
          f"${s['eal_per_capita_usd_per_year']:,.0f} | {med} | {high} | "
          f"{s['county_count']} ({s['counties_scored_n']}) | "
          f"{pop_fmt(s['population'])} |")
    a("\nState context uses the **median** county percentile (the middle "
      "scored county in the state) and the count/share of counties rated "
      "Relatively High or Very High — not a mean of percentiles, which "
      "would average ranks as if they were quantities. Puerto Rico "
      "appears on EAL alone: its 78 municipios carry modeled EAL but no "
      "composite score (\"Insufficient Data\"), so it has no median "
      "percentile. State EAL totals are paired with EAL per capita.\n")

    a("## Counties by overall risk rating (RISK_RATNG, n=3,232 records)\n")
    a("| Rating | Counties | Share of 3,232 records | Population | "
      "Share of population |")
    a("|---|---:|---:|---:|---:|")
    for r in raw["county_count_by_risk_rating"]:
        a(f"| {r['rating']} | {r['county_count']:,} | "
          f"{r['share_of_3232_counties_pct']:.1f}% | "
          f"{pop_fmt(r['population'])} | "
          f"{r['share_of_population_pct']:.1f}% |")
    a(f"\n{pop_fmt(vh['population'])} people "
      f"({vh['share_of_national_population_pct']:.1f}% of the dataset "
      f"population) live in the {vh['county_count']} Very High counties: "
      f"{', '.join(vh['counties'])}. Most counties are Very Low or "
      f"Relatively Low; the national story is concentration, not uniform "
      f"exposure.\n")

    a("## Interpretation\n")
    a("- **Exposure follows people and property.** The highest-EAL "
      "counties are large metropolitan counties; EAL scales with building "
      "value and population in harm's way, so absolute rankings map "
      "concentrated assets as much as hazard intensity. Per-capita "
      "companions are in every table.")
    a("- **Different hazards, different geographies and denominators.** "
      "Inland flooding reaches riverine and urban counties far from any "
      "coast (EAL n=3,232); coastal flooding is confined to shoreline "
      "counties (EAL n=588, score n=500); heat-wave EAL is driven largely "
      "by monetized mortality; wildfire concentrates in the West; "
      "hurricane EAL clusters on the Gulf and Atlantic coasts.")
    a("- **Percentiles compress the top.** The difference between rank "
      "#1 and #25 looks small in percentile terms while representing a "
      "large absolute EAL gap. Always pair percentile maps with dollar "
      "EAL and per-capita EAL.")
    a(f"- **Suffolk County, NY** is flood-first: percentile "
      f"{one(suf['overall_risk_score_percentile'])} (rank "
      f"#{suf['rank_by_overall_risk_score']} of 3,144 scored; "
      f"{suf['overall_risk_rating']}), inland flooding "
      f"{money(suf['inland_flooding_eal_usd_per_year'])}/yr of "
      f"{money(suf['total_eal_usd_per_year'])}/yr total EAL, coastal "
      f"flooding {money(suf['coastal_flooding_eal_usd_per_year'])}/yr, "
      f"and below-median EAL per capita.")
    a("")

    a("## Caveats and methods\n")
    a(f"- **Historical baseline.** {DISCLAIMER} Hazard records span very "
      "different periods (e.g. hurricane 1851/1949–2024 vs. probability "
      "snapshots for 2023/2024 vs. an ice-storm record ending in 2014).")
    a("- **County view — screening only.** A county score averages the "
      "whole county and cannot classify a neighbourhood or property; "
      "results would change at census-tract scale (modifiable areal unit "
      "problem).")
    a("- **Coverage.** 3,144 of 3,232 records are scored; 88 territory "
      "counties are Insufficient Data for scores (they lack SOVI/RESL/RISK "
      "scores only; their EAL values are published and flagged for extra "
      "caution). Hazard denominators vary and are stated per table; a "
      "missing score (Not Applicable / Insufficient Data / No Rating) is "
      "no-data, never low risk and never $0.")
    a(f"- **Field anomaly (quarantine).** {m['anomaly_note']}")
    a("- **FEMA did vs. this atlas did.** FEMA modeled hazard frequency/"
      "probability, exposure, loss ratios, EAL, vulnerability/resilience "
      "adjustment, scores, and ratings. This atlas computed the rankings, "
      "denominators, per-capita companions, component splits, state "
      "medians/shares, combined-flood grouping, and Suffolk comparisons "
      "from FEMA's published county table; it did not remodel hazard or "
      "loss.")
    a("- Reproduce with `python3 analysis/compute_rankings.py` (stdlib "
      "only). Spot checks verify 3,232 records / 3,144 scored and that "
      "the 18 hazard published-value sums reconcile to the EAL_VALT sum "
      "within $1 (raw values in the labelled audit section of the JSON).")
    a("")
    a(f"> {ATTRIBUTION}")
    a("")
    return "\n".join(out)


if __name__ == "__main__":
    main()
