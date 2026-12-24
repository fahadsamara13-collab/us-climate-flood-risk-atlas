#!/usr/bin/env python3
"""
Suffolk County, NY (STCOFIPS 36103) county-level case study for the
U.S. Climate & Flood Risk Atlas.

Source: FEMA National Risk Index v1.20 (December 2025), county table
        data/NRI_Table_Counties.csv (3,232 records; 3,144 scored, 88
        Insufficient Data) and data/NRI_HazardInfo.csv (18 hazards).

Outputs (this script's only outputs):
    analysis/suffolk.json
    analysis/suffolk_case_study.md

Stdlib only. No external publishing.

Method rules (see review/methodology_fixes.md):
  * Composite percentile is RISK_SCORE only. The quarantined
    state-percentile field (named once in the output anomaly note)
    duplicates the national score in this extract and is never read or
    displayed here; New York standing is ranked within the 62 NY counties.
  * Every percentile carries its rating and denominator n. Hazard EAL
    ranks use counties with a published EAL value for that hazard; hazard
    score percentiles use counties scored for that hazard. The two
    denominators differ (e.g. coastal flooding EAL n=588, score n=500)
    and are never merged.
  * Combined flooding uses the single project convention everywhere
    (estimand A): combined flood EAL is defined for all 3,232 records.
    Inland EAL is published for all 3,232; coastal EAL is published for
    588 counties (500 scored + 88 territory); counties rated "Not
    Applicable" for coastal flooding (2,644) contribute inland only,
    labelled as such. The 88 territory counties lack SOVI/RESL/
    RISK_SCORE only; their flood EAL is published and included.
  * EAL splits (buildings / population equivalence / agriculture) are
    shown with every EAL display. Population equivalence monetizes
    expected fatality-equivalents at $13.7M each; it is not property
    damage. EAL_VALP is in persons (fatality-equivalents), not dollars.
  * Rounding: percentiles/shares to 0.1, money/population to three
    significant figures, per-capita to the nearest dollar. Raw values
    appear only in the JSON section labelled audit_raw_values.
"""

import csv
import json
import math
import statistics
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COUNTIES_CSV = ROOT / "data" / "NRI_Table_Counties.csv"
HAZARD_CSV = ROOT / "data" / "NRI_HazardInfo.csv"
JSON_OUT = ROOT / "analysis" / "suffolk.json"
MD_OUT = ROOT / "analysis" / "suffolk_case_study.md"
SUFFOLK_FIPS = "36103"
PEERS = [
    ("36103", "Suffolk"), ("36059", "Nassau"), ("36081", "Queens"),
    ("36047", "Kings (Brooklyn)"), ("36005", "Bronx"),
    ("36061", "New York (Manhattan)"), ("36085", "Richmond (Staten Island)"),
    ("36119", "Westchester"), ("36029", "Erie"),
]
FIVE_RATINGS = {"Very High", "Relatively High", "Relatively Moderate",
                "Relatively Low", "Very Low"}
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


def num(row, field):
    v = (row.get(field) or "").strip()
    return float(v) if v else None


def rank_desc(rows, field, value):
    if value is None:
        return None
    return 1 + sum(1 for r in rows
                   if num(r, field) is not None and num(r, field) > value)


def denominator(rows, field):
    return sum(1 for r in rows if num(r, field) is not None)


def sig(v, n=3):
    if v is None or v == 0:
        return v
    return round(v, -int(math.floor(math.log10(abs(v)))) + (n - 1))


def money(v):
    if v is None:
        return "n/a"
    for scale, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= scale:
            x = v / scale
            dec = max(0, 2 - int(math.floor(math.log10(abs(x)))))
            return f"${x:,.{dec}f}{suffix}"
    return f"${v:,.0f}"


def pop_fmt(v):
    if v is None:
        return "n/a"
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
    return "n/a" if v is None else score_str(v)


def pct(v):
    if v is None:
        return "n/a"
    return "<0.1%" if 0 < v < 0.05 else f"{v:.1f}%"


def per_capita_fmt(v):
    return "<$1" if v is not None and 0 <= v < 0.5 else f"${v:,.0f}"


def split_cell(b, p, a):
    def f(v):
        if v is None:
            return "n/m"
        return "<0.1" if 0 < v < 0.05 else f"{v:.1f}"
    return f"{f(b)}/{f(p)}/{f(a)}"


def flood_split_cell(inland_pct, coastal_pct):
    def f(v):
        if v is None:
            return "n/m"
        return "<0.1" if 0 < v < 0.05 else f"{v:.1f}"
    return f"{f(inland_pct)}/{f(coastal_pct)}"


def publishable(obj, key=""):
    if isinstance(obj, dict):
        return {k: publishable(v, k) for k, v in obj.items()}
    if isinstance(obj, list):
        return [publishable(v, key) for v in obj]
    if isinstance(obj, float):
        if any(t in key for t in ("percentile", "score", "pct", "share")):
            return round(obj, 1)
        if "per_capita" in key:
            return round(obj)
        return sig(obj)
    if isinstance(obj, int) and "population" in key:
        return int(sig(obj))
    return obj


def main():
    with open(COUNTIES_CSV, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    with open(HAZARD_CSV, encoding="utf-8-sig", newline="") as f:
        hazards_info = list(csv.DictReader(f))
    assert len(rows) == 3232 and len(hazards_info) == 18
    by_fips = {r["STCOFIPS"]: r for r in rows}
    assert len(by_fips) == len(rows), "duplicate STCOFIPS"
    s = by_fips[SUFFOLK_FIPS]
    assert s["COUNTY"] == "Suffolk" and s["STATEABBRV"] == "NY"
    ny_rows = [r for r in rows if r["STATEABBRV"] == "NY"]
    assert len(ny_rows) == 62
    scored_n = denominator(rows, "RISK_SCORE")
    assert scored_n == 3144
    version = s["NRI_VER"]

    eal_total, eal_building = num(s, "EAL_VALT"), num(s, "EAL_VALB")
    eal_pop_persons, eal_pop_equiv = num(s, "EAL_VALP"), num(s, "EAL_VALPE")
    eal_agri = num(s, "EAL_VALA")
    population = int(float(s["POPULATION"]))
    building_value = num(s, "BUILDVALUE")
    per_capita_all = [
        num(r, "EAL_VALT") / num(r, "POPULATION") for r in rows
        if num(r, "POPULATION") and num(r, "EAL_VALT") is not None]
    median_per_capita = statistics.median(per_capita_all)
    suffolk_per_capita = eal_total / population
    per_capita_rank = 1 + sum(1 for v in per_capita_all if v > suffolk_per_capita)

    core = {
        "county": s["COUNTY"], "state": s["STATE"],
        "state_abbr": s["STATEABBRV"], "stcofips": s["STCOFIPS"],
        "population_2020": population,
        "building_value_usd": building_value,
        "agriculture_value_usd": num(s, "AGRIVALUE"),
        "area_sq_mi": num(s, "AREA"),
        "overall_risk": {
            "risk_value_usd_per_year": num(s, "RISK_VALUE"),
            "risk_score_percentile": num(s, "RISK_SCORE"),
            "risk_score_denominator_scored_counties_n": scored_n,
            "risk_rating": s["RISK_RATNG"],
            "national_rank_by_risk_score": rank_desc(rows, "RISK_SCORE", num(s, "RISK_SCORE")),
            "national_rank_denominator_n": scored_n,
            "ny_rank_by_risk_score": rank_desc(ny_rows, "RISK_SCORE", num(s, "RISK_SCORE")),
            "ny_rank_denominator_n": len(ny_rows),
        },
        "expected_annual_loss": {
            "eal_score_percentile": num(s, "EAL_SCORE"),
            "eal_score_denominator_n": denominator(rows, "EAL_SCORE"),
            "eal_rating": s["EAL_RATNG"],
            "eal_state_percentile": num(s, "EAL_SPCTL"),
            "eal_state_percentile_denominator_ny_counties_n": len(ny_rows),
            "total_usd_per_year": eal_total,
            "building_usd_per_year": eal_building,
            "building_share_pct": 100 * eal_building / eal_total,
            "population_fatality_equivalents_per_year": eal_pop_persons,
            "population_equivalence_usd_per_year": eal_pop_equiv,
            "population_equivalence_share_pct": 100 * eal_pop_equiv / eal_total,
            "agriculture_usd_per_year": eal_agri,
            "agriculture_share_pct": 100 * eal_agri / eal_total,
            "national_rank_by_total_eal": rank_desc(rows, "EAL_VALT", eal_total),
            "national_rank_denominator_n": denominator(rows, "EAL_VALT"),
            "ny_rank_by_total_eal": rank_desc(ny_rows, "EAL_VALT", eal_total),
            "ny_rank_denominator_n": len(ny_rows),
            "eal_per_capita_usd_per_year": suffolk_per_capita,
            "median_county_eal_per_capita_usd_per_year": median_per_capita,
            "national_rank_by_eal_per_capita": per_capita_rank,
            "national_rank_by_eal_per_capita_denominator_n": len(per_capita_all),
            "eal_per_1000_building_value_usd_per_year":
                1000 * eal_total / building_value,
        },
        "social_vulnerability": {
            "sovi_score": num(s, "SOVI_SCORE"),
            "sovi_score_denominator_n": denominator(rows, "SOVI_SCORE"),
            "sovi_rating": s["SOVI_RATNG"],
            "sovi_state_percentile": num(s, "SOVI_SPCTL"),
            "sovi_state_percentile_denominator_ny_counties_n": len(ny_rows),
        },
        "community_resilience": {
            "resl_score_percentile": num(s, "RESL_SCORE"),
            "resl_score_denominator_n": denominator(rows, "RESL_SCORE"),
            "resl_rating": s["RESL_RATNG"],
            "resl_state_percentile": num(s, "RESL_SPCTL"),
            "resl_state_percentile_denominator_ny_counties_n": len(ny_rows),
            "community_risk_factor": num(s, "CRF_VALUE"),
        },
    }

    hazards = []
    for h in hazards_info:
        p = h["Prefix"]
        eal = num(s, f"{p}_EALT")
        def share(col):
            v = num(s, col)
            return 100 * v / eal if v is not None and eal else None
        hazards.append({
            "prefix": p, "hazard": h["Hazard"],
            "risk_score_percentile": num(s, f"{p}_RISKS"),
            "risk_score_denominator_n": denominator(rows, f"{p}_RISKS"),
            "risk_rating": s.get(f"{p}_RISKR") or None,
            "eal_total_usd_per_year": eal,
            "eal_denominator_n": denominator(rows, f"{p}_EALT"),
            "eal_share_of_county_total_pct":
                (100 * eal / eal_total) if eal is not None else None,
            "eal_per_capita_usd_per_year":
                (eal / population) if eal is not None else None,
            "eal_building_usd_per_year": num(s, f"{p}_EALB"),
            "eal_building_share_pct": share(f"{p}_EALB"),
            "eal_population_fatality_equivalents_per_year": num(s, f"{p}_EALP"),
            "eal_population_equivalence_usd_per_year": num(s, f"{p}_EALPE"),
            "eal_population_equivalence_share_pct": share(f"{p}_EALPE"),
            "eal_agriculture_usd_per_year": num(s, f"{p}_EALA"),
            "eal_agriculture_share_pct": share(f"{p}_EALA"),
            "annualized_frequency": num(s, f"{p}_AFREQ"),
            "events_in_record": num(s, f"{p}_EVNTS"),
            "period_of_record": h["PeriodOfRecord"],
            "national_rank_by_eal": rank_desc(rows, f"{p}_EALT", eal),
            "national_rank_denominator_n": denominator(rows, f"{p}_EALT"),
            "ny_rank_by_eal": rank_desc(ny_rows, f"{p}_EALT", eal),
            "ny_rank_denominator_n": denominator(ny_rows, f"{p}_EALT"),
        })
    hazards.sort(key=lambda x: (x["eal_total_usd_per_year"] is None,
                                -(x["eal_total_usd_per_year"] or 0)))
    cumulative = 0.0
    for i, hz in enumerate(hazards, 1):
        hz["rank_within_suffolk_by_eal"] = (
            i if hz["eal_total_usd_per_year"] is not None else None)
        if hz["eal_share_of_county_total_pct"] is not None:
            cumulative += hz["eal_share_of_county_total_pct"]
            hz["cumulative_share_pct"] = cumulative
        else:
            hz["cumulative_share_pct"] = None
    hazard_eal_sum = sum(hz["eal_total_usd_per_year"] for hz in hazards
                         if hz["eal_total_usd_per_year"] is not None)
    top3_share = sum(hz["eal_share_of_county_total_pct"] for hz in hazards[:3])
    hz_by_prefix = {hz["prefix"]: hz for hz in hazards}
    ifld, cfld, hwav = (hz_by_prefix["IFLD"], hz_by_prefix["CFLD"],
                        hz_by_prefix["HWAV"])

    # Coverage assertions for estimand A (verified from the CSV).
    assert denominator(rows, "IFLD_EALT") == 3232
    assert denominator(rows, "CFLD_EALT") == 588
    assert sum(1 for r in rows if num(r, "RISK_SCORE") is not None
               and num(r, "CFLD_EALT") is not None) == 500
    assert sum(1 for r in rows if num(r, "RISK_SCORE") is None
               and num(r, "CFLD_EALT") is not None) == 88
    assert sum(1 for r in rows
               if r["CFLD_RISKR"] == "Not Applicable") == 2644

    def combined_flood(r):
        """Project convention (estimand A): all 3,232 records.

        Inland EAL (published for all 3,232) plus the coastal component
        where FEMA publishes one (588 counties = 500 scored + 88
        territory, whose flood EAL is published; they lack SOVI/RESL/
        RISK_SCORE only). Counties rated "Not Applicable" for coastal
        flooding (2,644) contribute inland only, labelled as such.
        """
        a, b = num(r, "IFLD_EALT"), num(r, "CFLD_EALT")
        if a is None:
            return None
        if r["CFLD_RISKR"] == "Not Applicable":
            return a  # inland only; coastal not applicable
        return a + b if b is not None else None

    flood_combined = combined_flood(s)
    flood = {
        "convention": (
            "Combined flood EAL is defined for all 3,232 records: "
            "inland-flood EAL is published for all 3,232 and "
            "coastal-flood EAL for 588 counties (500 scored + 88 "
            "territory); counties rated 'Not Applicable' for coastal "
            "flooding (2,644) contribute inland only, labelled as "
            "such. The 88 territory counties lack SOVI/RESL/RISK_SCORE "
            "only; their flood EAL is published and included in "
            "ranking and totals. This atlas-derived sum excludes "
            "hurricane-attributed flood damage."
        ),
        "secondary_robustness_scored_universe": {
            "status": "SECONDARY robustness note only, never the headline",
            "suffolk_rank_scored_universe": 1 + sum(
                1 for r in rows if num(r, "RISK_SCORE") is not None
                and combined_flood(r) is not None
                and combined_flood(r) > combined_flood(s)),
            "denominator_n_scored": sum(
                1 for r in rows if num(r, "RISK_SCORE") is not None),
        },
        "inland_flooding_eal_usd_per_year": ifld["eal_total_usd_per_year"],
        "inland_share_of_total_pct": ifld["eal_share_of_county_total_pct"],
        "inland_risk_score_percentile": ifld["risk_score_percentile"],
        "inland_risk_score_denominator_n": ifld["risk_score_denominator_n"],
        "inland_risk_rating": ifld["risk_rating"],
        "inland_national_rank_by_eal": ifld["national_rank_by_eal"],
        "inland_national_rank_denominator_n": ifld["national_rank_denominator_n"],
        "inland_ny_rank_by_eal": ifld["ny_rank_by_eal"],
        "coastal_flooding_eal_usd_per_year": cfld["eal_total_usd_per_year"],
        "coastal_share_of_total_pct": cfld["eal_share_of_county_total_pct"],
        "coastal_risk_score_percentile": cfld["risk_score_percentile"],
        "coastal_risk_score_denominator_n": cfld["risk_score_denominator_n"],
        "coastal_risk_rating": cfld["risk_rating"],
        "coastal_national_rank_by_eal": cfld["national_rank_by_eal"],
        "coastal_national_rank_denominator_n": cfld["national_rank_denominator_n"],
        "coastal_ny_rank_by_eal": cfld["ny_rank_by_eal"],
        "combined_flood_eal_usd_per_year": flood_combined,
        "combined_flood_split_bpa_pct": {
            "buildings_pct": 100.0 * (
                (num(s, "IFLD_EALB") or 0) + (num(s, "CFLD_EALB") or 0)
            ) / flood_combined,
            "population_equivalence_pct": 100.0 * (
                (num(s, "IFLD_EALPE") or 0) + (num(s, "CFLD_EALPE") or 0)
            ) / flood_combined,
            # Coastal flooding models no agriculture component.
            "agriculture_pct": 100.0 * (num(s, "IFLD_EALA") or 0)
            / flood_combined,
        },
        "national_combined_flood_eal_usd_per_year": sum(
            combined_flood(r) for r in rows),
        "national_total_eal_usd_per_year": sum(
            num(r, "EAL_VALT") for r in rows),
        "national_combined_flood_share_of_total_pct": 100.0 * sum(
            combined_flood(r) for r in rows)
        / sum(num(r, "EAL_VALT") for r in rows),
        "national_combined_flood_split_usd_per_year": {
            "buildings": sum(num(r, "IFLD_EALB") or 0 for r in rows)
            + sum(num(r, "CFLD_EALB") or 0 for r in rows),
            "population_equivalence": sum(
                num(r, "IFLD_EALPE") or 0 for r in rows)
            + sum(num(r, "CFLD_EALPE") or 0 for r in rows),
            "fatality_equivalents_per_year": sum(
                num(r, "IFLD_EALP") or 0 for r in rows)
            + sum(num(r, "CFLD_EALP") or 0 for r in rows),
            # Coastal flooding models no agriculture component.
            "agriculture_inland_only": sum(
                num(r, "IFLD_EALA") or 0 for r in rows),
        },
        "combined_share_of_total_pct": 100 * flood_combined / eal_total,
        "combined_flood_eal_per_capita_usd_per_year": flood_combined / population,
        "combined_national_rank": 1 + sum(
            1 for r in rows if combined_flood(r) is not None
            and combined_flood(r) > flood_combined),
        "combined_national_rank_denominator_n": sum(
            1 for r in rows if combined_flood(r) is not None),
        "combined_ny_rank": 1 + sum(
            1 for r in ny_rows if combined_flood(r) is not None
            and combined_flood(r) > flood_combined),
        "combined_ny_rank_denominator_n": sum(
            1 for r in ny_rows if combined_flood(r) is not None),
    }

    peers = []
    for fips, label in PEERS:
        r = by_fips[fips]
        p_eal, p_flood = num(r, "EAL_VALT"), combined_flood(r)
        p_inland, p_coastal = num(r, "IFLD_EALT"), num(r, "CFLD_EALT")
        peers.append({
            "label": label, "county": r["COUNTY"], "stcofips": fips,
            "population_2020": int(float(r["POPULATION"])),
            "risk_score_percentile": num(r, "RISK_SCORE"),
            "risk_score_denominator_n": scored_n,
            "risk_rating": r["RISK_RATNG"],
            "eal_total_usd_per_year": p_eal,
            "eal_per_capita_usd_per_year": p_eal / float(r["POPULATION"]),
            "combined_flood_eal_usd_per_year": p_flood,
            "combined_flood_eal_per_capita_usd_per_year": (
                p_flood / float(r["POPULATION"])),
            "combined_flood_share_pct": 100 * p_flood / p_eal,
            "inland_flood_eal_usd_per_year": p_inland,
            "coastal_flood_eal_usd_per_year": p_coastal,
            "inland_share_of_combined_flood_pct": (
                100 * p_inland / p_flood if p_flood else None),
            "coastal_share_of_combined_flood_pct": (
                100 * p_coastal / p_flood
                if p_flood and p_coastal is not None else None),
            "sovi_score": num(r, "SOVI_SCORE"), "sovi_rating": r["SOVI_RATNG"],
            "resl_score_percentile": num(r, "RESL_SCORE"),
            "resl_rating": r["RESL_RATNG"],
        })

    split_sum = eal_building + eal_pop_equiv + eal_agri
    checks = {
        "county_records": len(rows), "counties_scored_n": scored_n,
        "ny_county_records": len(ny_rows),
        "hazards_in_profile": len(hazards),
        "hazards_with_eal_for_suffolk": sum(
            1 for hz in hazards if hz["eal_total_usd_per_year"] is not None),
        "sum_of_suffolk_hazard_eal_usd_per_year": hazard_eal_sum,
        "hazard_sum_minus_total_eal_usd": hazard_eal_sum - eal_total,
        "dollar_split_sum_usd_per_year": split_sum,
        "split_sum_minus_total_eal_usd": split_sum - eal_total,
        "top3_hazards_share_pct": top3_share,
    }
    assert abs(checks["hazard_sum_minus_total_eal_usd"]) < 1.0
    assert abs(checks["split_sum_minus_total_eal_usd"]) < 1.0
    assert checks["hazards_with_eal_for_suffolk"] == 15

    raw = {
        "metadata": {
            "title": "Suffolk County, NY — Climate & Flood Risk Case Study",
            "source": "FEMA National Risk Index v1.20, county table",
            "source_url": "https://www.fema.gov/about/openfema/data-sets/national-risk-index-data",
            "accessed": "2026-12-23",
            "source_files": ["data/NRI_Table_Counties.csv", "data/NRI_HazardInfo.csv"],
            "nri_version": version,
            "generated_by": "analysis/suffolk_case_study.py",
            "disclaimer": DISCLAIMER,
            "attribution": ATTRIBUTION,
            "anomaly_note": (
                "Quarantined field: RISK_SPCTL is defined as a state "
                "percentile in FEMA's v1.20 dictionary but duplicates the "
                "national RISK_SCORE for all 3,144 scored counties in this "
                "extract; it is not read or displayed anywhere in this "
                "output. Composite percentile is RISK_SCORE only; NY "
                "standing is ranked within the 62 NY counties."
            ),
            "rounding_rule": (
                "Percentiles/shares to 0.1; money/population to three "
                "significant figures; per-capita to the nearest dollar. "
                "Raw values only in audit_raw_values."
            ),
        },
        "suffolk": core,
        "hazards_ranked_by_eal": hazards,
        "flood_focus": flood,
        "peer_comparison": peers,
        "verification": checks,
    }
    pub = publishable({k: v for k, v in raw.items() if k != "metadata"})
    for k in list(pub["verification"]):
        if "minus" in k:
            del pub["verification"][k]
    output = {
        "metadata": publishable(raw["metadata"]),
        "publishable_rounded": pub,
        "audit_raw_values": {
            "_label": ("AUDIT ONLY — raw unrounded source/derived values "
                       "for reproducibility checks. Do not publish from "
                       "this section; use publishable_rounded."),
            **{k: v for k, v in raw.items() if k != "metadata"},
        },
    }
    JSON_OUT.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    MD_OUT.write_text(render_markdown(raw), encoding="utf-8")
    print(f"Suffolk percentile {one(core['overall_risk']['risk_score_percentile'])} "
          f"({core['overall_risk']['risk_rating']}), "
          f"#{core['overall_risk']['national_rank_by_risk_score']} of {scored_n:,} scored")
    print(f"EAL {money(eal_total)}/yr; combined flood {money(flood_combined)}/yr "
          f"({flood['combined_share_of_total_pct']:.1f}%), "
          f"#{flood['combined_national_rank']} of "
          f"{flood['combined_national_rank_denominator_n']:,}")
    print(f"Wrote {JSON_OUT} and {MD_OUT}")


def render_markdown(raw):
    core, flood, peers = raw["suffolk"], raw["flood_focus"], raw["peer_comparison"]
    hazards, checks = raw["hazards_ranked_by_eal"], raw["verification"]
    o, e = core["overall_risk"], core["expected_annual_loss"]
    sv, cr = core["social_vulnerability"], core["community_resilience"]
    hz = {h["prefix"]: h for h in hazards}
    ifld, cfld, hwav = hz["IFLD"], hz["CFLD"], hz["HWAV"]
    lines, a = [], None
    a = lines.append
    a("# Suffolk County, New York — Climate & Flood Risk Case Study")
    a("")
    a(f"> {DISCLAIMER}")
    a("")
    a("*U.S. Climate & Flood Risk Atlas · Source: FEMA National Risk Index "
      "v1.20 (December 2025), 3,232 county records of which 3,144 are "
      "scored and 88 territory counties lack SOVI/RESL/RISK_SCORE only "
      "(their EAL, including flood EAL, is published). Computed from "
      "`data/NRI_Table_Counties.csv` by `analysis/suffolk_case_study.py`; "
      "structured data (rounded publishable values plus a labelled raw "
      "audit section): `analysis/suffolk.json`. County-level screening "
      "only — a county score averages shoreline and inland, floodplain "
      "and high ground, and cannot classify a neighbourhood or property.*")
    a("")
    a("Scores are national percentile ranks among scored counties: a score "
      "of 97.3 means the modeled risk value is higher than about 97.3% of "
      "the 3,144 scored counties. It is a rank, not a probability, not a "
      "share of land or residents affected, and not a forecast. Every "
      "percentile below carries its FEMA rating and denominator n. "
      "Expected annual loss (EAL) is a modeled long-run average in "
      "December 2024 dollars summing building damage, agricultural loss, "
      "and expected deaths/injuries monetized at $13.7M per "
      "fatality-equivalent (ten injuries = one fatality-equivalent); it "
      "is not a prediction for next year. Rounding: percentiles/shares "
      "to 0.1, money/population to three significant figures, per-capita "
      "to the nearest dollar; components may not sum after rounding, and "
      "FEMA publishes no confidence intervals, so small rank differences "
      "are noise.")
    a("")
    a("## Headline")
    a("")
    a(f"Suffolk County (STCOFIPS 36103), Long Island's eastern county, "
      f"sits at percentile **{one(o['risk_score_percentile'])}** among "
      f"U.S. counties in FEMA's modeled composite risk index — **rank "
      f"#{o['national_rank_by_risk_score']} of "
      f"{o['national_rank_denominator_n']:,} scored counties**, rated "
      f"**{o['risk_rating']}** (only 17 counties nationally reach Very "
      f"High) — and #{o['ny_rank_by_risk_score']} of 62 in New York. Its "
      f"modeled EAL is **{money(e['total_usd_per_year'])}/yr** (rank "
      f"#{e['national_rank_by_total_eal']} of "
      f"{e['national_rank_denominator_n']:,}; #{e['ny_rank_by_total_eal']} "
      f"of 62 in New York), split {money(e['building_usd_per_year'])}/yr "
      f"buildings ({pct(e['building_share_pct'])}), "
      f"{money(e['population_equivalence_usd_per_year'])}/yr population "
      f"equivalence ({pct(e['population_equivalence_share_pct'])}; about "
      f"{sig(e['population_fatality_equivalents_per_year']):.2f} expected "
      f"fatality-equivalents/yr monetized — not property damage), and "
      f"{money(e['agriculture_usd_per_year'])}/yr agriculture "
      f"({pct(e['agriculture_share_pct'])}). **"
      f"{pct(flood['combined_share_of_total_pct'])} of that loss is "
      f"flooding** under the combined-flood convention stated below. "
      f"Per resident, however, Suffolk is below typical: "
      f"${e['eal_per_capita_usd_per_year']:,.0f} per capita/yr versus a "
      f"${e['median_county_eal_per_capita_usd_per_year']:,.0f} county "
      f"median (rank #{e['national_rank_by_eal_per_capita']:,} of "
      f"{e['national_rank_by_eal_per_capita_denominator_n']:,}) — its "
      f"absolute rank is exposure-driven.")
    a("")
    a("## County snapshot")
    a("")
    a("| Metric | Value |")
    a("|---|---|")
    a(f"| Population (2020) | {pop_fmt(core['population_2020'])} |")
    a(f"| Building value (exposure) | {money(core['building_value_usd'])} |")
    a(f"| Agriculture value (exposure) | {money(core['agriculture_value_usd'])} |")
    a(f"| Area | {sig(core['area_sq_mi']):,.0f} sq mi |")
    a(f"| Overall risk percentile (n=3,144 scored) | "
      f"{one(o['risk_score_percentile'])} — {o['risk_rating']} |")
    a(f"| National rank by overall risk | "
      f"#{o['national_rank_by_risk_score']} of 3,144 scored |")
    a(f"| New York rank by overall risk | #{o['ny_rank_by_risk_score']} of 62 |")
    a(f"| Total EAL | {money(e['total_usd_per_year'])}/yr "
      f"(rank #{e['national_rank_by_total_eal']} of 3,232; "
      f"#{e['ny_rank_by_total_eal']} of 62 in NY) |")
    a(f"| EAL split B/P/A | {money(e['building_usd_per_year'])} / "
      f"{money(e['population_equivalence_usd_per_year'])} / "
      f"{money(e['agriculture_usd_per_year'])} per yr "
      f"({pct(e['building_share_pct'])} / "
      f"{pct(e['population_equivalence_share_pct'])} / "
      f"{pct(e['agriculture_share_pct'])}) |")
    a(f"| EAL percentile (n={e['eal_score_denominator_n']:,}) | "
      f"{one(e['eal_score_percentile'])} — {e['eal_rating']} "
      f"(FEMA state percentile {one(e['eal_state_percentile'])} among "
      f"62 NY counties) |")
    a(f"| EAL per capita | ${e['eal_per_capita_usd_per_year']:,.0f}/yr "
      f"(county median ${e['median_county_eal_per_capita_usd_per_year']:,.0f}/yr) |")
    a(f"| EAL per $1,000 of building value | "
      f"${e['eal_per_1000_building_value_usd_per_year']:.2f}/yr |")
    a(f"| Social vulnerability score (n={sv['sovi_score_denominator_n']:,}) | "
      f"{one(sv['sovi_score'])} — {sv['sovi_rating']} "
      f"(FEMA state percentile {one(sv['sovi_state_percentile'])} among "
      f"62 NY counties) |")
    a(f"| Community resilience percentile "
      f"(n={cr['resl_score_denominator_n']:,}) | "
      f"{one(cr['resl_score_percentile'])} — {cr['resl_rating']} "
      f"(FEMA state percentile {one(cr['resl_state_percentile'])} among "
      f"62 NY counties) |")
    a("")
    a("Social vulnerability in v1.20 comes from the Census Bureau's "
      "Community Resilience Estimates and resilience from a FEMA-modified "
      "2020 BRIC; both are relative constructs that adjust EAL via the "
      "community risk factor "
      f"({cr['community_risk_factor']:.3f} for Suffolk), not verdicts on "
      "a community.")
    a("")
    a("## The 18-hazard profile, ranked by EAL")
    a("")
    a("Each hazard's EAL rank uses the counties with a published EAL value "
      "for that hazard (n in the rank cell); each hazard percentile uses "
      "the counties scored for that hazard (n in the percentile cell). "
      "These denominators differ and are never merged. Split B/P/A = "
      "buildings / population-equivalence / agriculture shares of that "
      "hazard's EAL (%); \"n/m\" = not modeled for that hazard. A "
      "hazard rated Not Applicable for Suffolk has no Suffolk value "
      "for that hazard (shown n/a, never $0 or low risk); nationally, "
      "the 88 territory counties lack SOVI/RESL/RISK_SCORE only and "
      "their published EAL values are included in EAL ranks.")
    a("")
    a("| # in Suffolk | Hazard | Hazard percentile (rating) | EAL/yr | "
      "EAL/capita/yr | Split B/P/A % | Share | Cumulative | EAL rank |")
    a("|---:|---|---|---:|---:|---|---:|---:|---|")
    for h in hazards:
        if h["eal_total_usd_per_year"] is None:
            a(f"| — | {h['hazard']} ({h['prefix']}) | n/a ({h['risk_rating']}) "
              f"| n/a | n/a | — | n/a | n/a | — |")
        else:
            a(f"| {h['rank_within_suffolk_by_eal']} | {h['hazard']} "
              f"({h['prefix']}) | {one(h['risk_score_percentile'])} "
              f"(n={h['risk_score_denominator_n']:,}; {h['risk_rating']}) | "
              f"{money(h['eal_total_usd_per_year'])} | "
              f"{per_capita_fmt(h['eal_per_capita_usd_per_year'])} | "
              f"{split_cell(h['eal_building_share_pct'], h['eal_population_equivalence_share_pct'], h['eal_agriculture_share_pct'])} | "
              f"{pct(h['eal_share_of_county_total_pct'])} | "
              f"{pct(h['cumulative_share_pct'])} | "
              f"#{h['national_rank_by_eal']:,} of "
              f"{h['national_rank_denominator_n']:,} |")
    a("")
    a(f"The 15 hazards with Suffolk EAL values sum to total EAL within $1 "
      f"(raw reconciliation in the labelled audit section of "
      f"`suffolk.json`). The top three hazards are "
      f"{pct(checks['top3_hazards_share_pct'])} of EAL. Heat wave proves "
      f"why splits matter: of Suffolk's "
      f"{money(hwav['eal_total_usd_per_year'])}/yr heat-wave EAL, "
      f"{money(hwav['eal_population_equivalence_usd_per_year'])}/yr is "
      f"population equivalence (about "
      f"{sig(hwav['eal_population_fatality_equivalents_per_year']):.3f} "
      f"expected fatality-equivalents/yr) and modeled building loss is "
      f"{money(hwav['eal_building_usd_per_year'])}/yr.")
    a("")
    a("## Flood focus")
    a("")
    a(f"**Combined-flood convention (used everywhere in this case "
      f"study):** {flood['convention']}")
    a("")
    a(f"- **Inland flooding** dominates: "
      f"**{money(ifld['eal_total_usd_per_year'])}/yr**, "
      f"{pct(ifld['eal_share_of_county_total_pct'])} of total EAL "
      f"(split B/P/A "
      f"{split_cell(ifld['eal_building_share_pct'], ifld['eal_population_equivalence_share_pct'], ifld['eal_agriculture_share_pct'])}%), "
      f"percentile {one(ifld['risk_score_percentile'])} among "
      f"{ifld['risk_score_denominator_n']:,} scored for inland flooding "
      f"({ifld['risk_rating']}), EAL rank "
      f"#{ifld['national_rank_by_eal']} of "
      f"{ifld['national_rank_denominator_n']:,} with inland-flood EAL "
      f"values and #{ifld['ny_rank_by_eal']} of 62 in New York "
      f"({ifld['events_in_record']:.0f} events in the "
      f"{ifld['period_of_record']} record).")
    a(f"- **Coastal flooding** adds "
      f"**{money(cfld['eal_total_usd_per_year'])}/yr** "
      f"({pct(cfld['eal_share_of_county_total_pct'])} of total; split "
      f"B/P/A "
      f"{split_cell(cfld['eal_building_share_pct'], cfld['eal_population_equivalence_share_pct'], cfld['eal_agriculture_share_pct'])}%), "
      f"percentile {one(cfld['risk_score_percentile'])} among "
      f"{cfld['risk_score_denominator_n']} counties scored for coastal "
      f"flooding ({cfld['risk_rating']}; score rank #8 of 500), with EAL "
      f"rank #{cfld['national_rank_by_eal']} of "
      f"{cfld['national_rank_denominator_n']} counties with a coastal-"
      f"flood EAL value and #{cfld['ny_rank_by_eal']} in New York. The "
      f"score denominator (500) and EAL denominator (588) are different "
      f"claims; most other counties are inland counties FEMA does not "
      f"score for this hazard at all.")
    a(f"- **Combined flooding: "
      f"{money(flood['combined_flood_eal_usd_per_year'])}/yr, "
      f"{pct(flood['combined_share_of_total_pct'])} of total EAL "
      f"(split B/P/A "
      f"{split_cell(flood['combined_flood_split_bpa_pct']['buildings_pct'], flood['combined_flood_split_bpa_pct']['population_equivalence_pct'], flood['combined_flood_split_bpa_pct']['agriculture_pct'])}%), "
      f"${flood['combined_flood_eal_per_capita_usd_per_year']:,.0f} per "
      f"resident/yr, rank #{flood['combined_national_rank']} of "
      f"{flood['combined_national_rank_denominator_n']:,} records "
      f"under the convention above and "
      f"#{flood['combined_ny_rank']} of "
      f"{flood['combined_ny_rank_denominator_n']} counties in "
      f"New York.** (Secondary robustness note: the rank is also "
      f"#{flood['secondary_robustness_scored_universe']['suffolk_rank_scored_universe']} "
      f"among the "
      f"{flood['secondary_robustness_scored_universe']['denominator_n_scored']:,} "
      f"scored counties.) Nationally, combined flood EAL is "
      f"{money(flood['national_combined_flood_eal_usd_per_year'])}/yr, "
      f"{pct(flood['national_combined_flood_share_of_total_pct'])} of "
      f"total EAL ({money(flood['national_total_eal_usd_per_year'])}/yr, "
      f"all 3,232 records), split "
      f"{money(flood['national_combined_flood_split_usd_per_year']['buildings'])}/yr "
      f"buildings, "
      f"{money(flood['national_combined_flood_split_usd_per_year']['population_equivalence'])}/yr "
      f"population equivalence (about "
      f"{sig(flood['national_combined_flood_split_usd_per_year']['fatality_equivalents_per_year']):,.0f} "
      f"expected fatality-equivalents/yr), and "
      f"{money(flood['national_combined_flood_split_usd_per_year']['agriculture_inland_only'])}/yr "
      f"agriculture (inland only; coastal flooding models no "
      f"agriculture component).")
    a(f"- Next hazards are far smaller: hurricane "
      f"{money(hz['HRCN']['eal_total_usd_per_year'])}/yr "
      f"({pct(hz['HRCN']['eal_share_of_county_total_pct'])}), earthquake "
      f"{money(hz['ERQK']['eal_total_usd_per_year'])}/yr, cold wave "
      f"{money(hz['CWAV']['eal_total_usd_per_year'])}/yr. Several hazards "
      f"score high but cost little (winter weather percentile "
      f"{one(hz['WNTW']['risk_score_percentile'])} among "
      f"{hz['WNTW']['risk_score_denominator_n']:,}, "
      f"{hz['WNTW']['risk_rating']}; lightning "
      f"{one(hz['LTNG']['risk_score_percentile'])} among "
      f"{hz['LTNG']['risk_score_denominator_n']:,}, "
      f"{hz['LTNG']['risk_rating']}) — percentile and dollars tell "
      f"different stories, so the atlas shows both, with per-capita and "
      f"split companions.")
    a("")
    a("## Peer comparison: Suffolk vs. downstate New York")
    a("")
    a("Risk percentile denominator n=3,144 scored counties; combined "
      "flood uses the convention above (defined for all 3,232 records; "
      "all 62 New York counties are scored); SOVI/RESL scores are "
      "0–100 relative scores among 3,144 scored counties, shown with "
      "FEMA ratings. Absolute EAL is paired with EAL per capita, and "
      "absolute flood EAL is paired with flood EAL per resident. "
      "\"Flood EAL\" is combined inland + coastal flood EAL (all nine "
      "counties below have both components published; the inland/coastal "
      "split of that combined total is shown).")
    a("")
    a("| County | Population | Risk percentile (n=3,144) | Rating | "
      "EAL/yr | EAL/capita/yr | Flood EAL/yr | Flood EAL/resident/yr | "
      "Flood share | Flood inland/coastal % | "
      "SOVI (rating) | RESL (rating) |")
    a("|---|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|")
    for p in peers:
        label = f"**{p['label']}**" if p["stcofips"] == SUFFOLK_FIPS else p["label"]
        a(f"| {label} | {pop_fmt(p['population_2020'])} | "
          f"{one(p['risk_score_percentile'])} | {p['risk_rating']} | "
          f"{money(p['eal_total_usd_per_year'])} | "
          f"${p['eal_per_capita_usd_per_year']:,.0f} | "
          f"{money(p['combined_flood_eal_usd_per_year'])} | "
          f"${p['combined_flood_eal_per_capita_usd_per_year']:,.0f} | "
          f"{pct(p['combined_flood_share_pct'])} | "
          f"{flood_split_cell(p['inland_share_of_combined_flood_pct'], p['coastal_share_of_combined_flood_pct'])} | "
          f"{one(p['sovi_score'])} ({p['sovi_rating']}) | "
          f"{one(p['resl_score_percentile'])} ({p['resl_rating']}) |")
    a("")
    a("Component split pointer (B/P/A = buildings / population "
      "equivalence / agriculture): per-peer B/P/A shares are not "
      "repeated in this table — Suffolk's total-EAL and flood B/P/A "
      "splits are given in the summary table and flood section above, "
      "and no peer EAL total here should be read as building damage "
      "alone (population equivalence is monetized "
      "fatality-equivalents, not property damage).")
    a("")
    queens = next(p for p in peers if p["stcofips"] == "36081")
    kings = next(p for p in peers if p["stcofips"] == "36047")
    nassau = next(p for p in peers if p["stcofips"] == "36059")
    bronx = next(p for p in peers if p["stcofips"] == "36005")
    suffolk_peer = next(p for p in peers if p["stcofips"] == SUFFOLK_FIPS)
    westchester = next(p for p in peers if p["stcofips"] == "36119")
    erie = next(p for p in peers if p["stcofips"] == "36029")
    borough_flood_per_resident = [
        p["combined_flood_eal_per_capita_usd_per_year"] for p in peers
        if p["stcofips"] in ("36081", "36047", "36005", "36061", "36085")]
    a(f"Only Queens ({money(queens['eal_total_usd_per_year'])}/yr) and "
      f"Kings/Brooklyn ({money(kings['eal_total_usd_per_year'])}/yr) "
      f"exceed Suffolk's absolute EAL in New York, yet Suffolk's EAL per "
      f"capita (${e['eal_per_capita_usd_per_year']:,.0f}/yr) is below "
      f"the county median — exposure, not per-resident loss, drives its "
      f"rank. Nassau is the closest analogue "
      f"({money(nassau['eal_total_usd_per_year'])}/yr, "
      f"{pct(nassau['combined_flood_share_pct'])} flood). Flood EAL per "
      f"resident reorders the peers again: Erie is highest at "
      f"${erie['combined_flood_eal_per_capita_usd_per_year']:,.0f}"
      f"/resident/yr and Suffolk "
      f"(${suffolk_peer['combined_flood_eal_per_capita_usd_per_year']:,.0f}) "
      f"sits near Nassau "
      f"(${nassau['combined_flood_eal_per_capita_usd_per_year']:,.0f}) and "
      f"Westchester "
      f"(${westchester['combined_flood_eal_per_capita_usd_per_year']:,.0f}), "
      f"while the denser boroughs run "
      f"${min(borough_flood_per_resident):,.0f}–"
      f"${max(borough_flood_per_resident):,.0f}/resident/yr despite "
      f"comparable absolute flood EAL. The boroughs "
      f"pair high social vulnerability (Bronx SOVI "
      f"{one(bronx['sovi_score'])}, {bronx['sovi_rating']}, n=3,144) "
      f"with low resilience — the inverse of Suffolk (SOVI "
      f"{one(sv['sovi_score'])}, {sv['sovi_rating']}; RESL "
      f"{one(cr['resl_score_percentile'])}, {cr['resl_rating']}). Same "
      f"metro, same storms, different risk anatomy.")
    a("")
    a("## What this case study does and does not claim")
    a("")
    a(f"1. **Flood-first, at county scale.** Flooding is "
      f"{pct(flood['combined_share_of_total_pct'])} of Suffolk's modeled "
      f"EAL — a screening finding that justifies tract-level flood "
      f"analysis, not a site verdict.")
    a(f"2. **Coastal rank with its denominator.** Suffolk's coastal-flood "
      f"EAL ranks #{cfld['national_rank_by_eal']} of "
      f"{cfld['national_rank_denominator_n']} counties with a published "
      f"value — shareable only with that denominator attached.")
    a("3. **Exposure vs. vulnerability.** Layering EAL, per-capita EAL, "
      "SOVI, and RESL separates exposure-driven Long Island from "
      "vulnerability-driven boroughs; one EAL choropleth would hide it.")
    a("4. **Next step is sub-county.** Tract-level NRI, FEMA flood-hazard "
      "(NFHL) zones, elevation, and local drainage data are required "
      "before any neighbourhood, property, or capital decision.")
    a("")
    a("## Caveats & methods")
    a("")
    a(f"- **Historical baseline.** {DISCLAIMER} Hazard periods of record "
      "differ by hazard (see `suffolk.json`); a single storm can exceed "
      "many years of EAL and most years will see far less.")
    a("- **Ratings are not quintiles.** FEMA rating bands are cut from "
      "the skewed distribution of risk values: nationally 17 counties "
      "are Very High, 162 Relatively High, 420 Relatively Moderate, "
      "1,200 Relatively Low, and 1,345 Very Low (of 3,144 scored; the "
      "88 territory counties lack SOVI/RESL/RISK_SCORE only, while "
      "their EAL is published). Suffolk at 97.3 is Relatively High, "
      "not Very "
      "High.")
    a("- **County averages mask local variation** (modifiable areal unit "
      "problem): coast vs. interior, elevation, and drainage vary sharply "
      "within Suffolk.")
    a(f"- **Field anomaly (quarantine).** {raw['metadata']['anomaly_note']}")
    a("- **FEMA did vs. this atlas did.** FEMA modeled frequency/"
      "probability, exposure, loss ratios, EAL, scores, and ratings. "
      "This atlas computed Suffolk's ranks and denominators, combined-"
      "flood grouping, per-capita companions, component splits, and peer "
      "comparison from FEMA's county table; it did not remodel hazard or "
      "loss.")
    a("- Population is 2020 Census; building/agriculture values are NRI "
      "exposure estimates in December 2024 dollars, not market appraisals.")
    a("")
    a("## Reproducibility")
    a("")
    a("```bash")
    a("python3 analysis/suffolk_case_study.py   # regenerates suffolk.json + this file")
    a("```")
    a("")
    a(f"Built-in verification: {checks['county_records']:,} county "
      f"records, {checks['counties_scored_n']:,} scored, 62 NY counties, "
      f"18 hazards ({checks['hazards_with_eal_for_suffolk']} with Suffolk "
      f"EAL); hazard EALs and the B/P/A split each reconcile to total EAL "
      f"within $1 (raw values in the labelled audit section of "
      f"`suffolk.json`).")
    a("")
    a(f"> {ATTRIBUTION}")
    a("")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
