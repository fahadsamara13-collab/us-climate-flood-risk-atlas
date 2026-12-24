#!/usr/bin/env python3
"""EAL decomposition & hazard-overlap analysis (original analysis B).

Addresses red-team fatal #6 (hidden EAL composition; $13.7M/person
population-equivalence) and major #8 (hazard overlap / double counting,
unequal periods of record) for the U.S. Climate & Flood Risk Atlas.

Inputs (read-only):
  data/NRI_Table_Counties.csv   FEMA National Risk Index v1.20, county table
  data/NRI_HazardInfo.csv       per-hazard period of record / components modeled
  data/NRIDataDictionary.csv    field definitions (used to validate columns)

Outputs:
  analysis/eal_decomposition.json
  analysis/eal_decomposition.md

NA policy: missing values are NEVER silently filled with 0. Every aggregate
reports how many counties contributed (n_non_na) and how many were NA.
A hazard component that FEMA does not model (per NRI_HazardInfo flags, e.g.
drought has no building/population EAL) is reported as "not modeled", which
is distinct from a modeled value of zero and from a missing (NA) value.
Shares/correlations use pairwise-complete observations with n reported.
Combined flood EAL is defined for all 3,232 records (docs/methodology.md
section 6): IFLD_EALT is published for all 3,232, CFLD_EALT for 588
(500 scored + 88 territory counties), and the 2,644 blank CFLD_EALT rows
are all coastal "Not Applicable", labelled inland-only. The 88 territory
counties lack SOVI/RESL/RISK scores only; their flood EAL is published.
"""
import json
import math
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT_JSON = ROOT / "analysis" / "eal_decomposition.json"
OUT_MD = ROOT / "analysis" / "eal_decomposition.md"
SUFFOLK_FIPS = "36103"
OVERLAP_THRESHOLD = 0.25  # hazard >= 25% of a county's total EAL
TOP_HAZARDS = ["IFLD", "CFLD", "HRCN", "TRND", "WFIR"]
# Exact FEMA attribution, copied verbatim from README.md ("Attribution and terms").
ATTRIBUTION = ("This product uses the Federal Emergency Management Agency's National Risk Index "
               "dataset API or downloadable datasets but is not endorsed by FEMA. The Federal "
               "Government or FEMA cannot vouch for the data or analyses derived from these data "
               "after the data have been retrieved from the Agency's website(s).")
HISTORICAL = ("Historical baseline, not a climate forecast: scores are built mainly from past hazard "
              "records and present-day exposure (FEMA National Risk Index, Dec 2025). "
              "They do not project future climate conditions.")
ROUNDING = ("Rounding: money and population to 3 significant figures, percentiles and shares to 0.1, "
            "expected fatality-equivalents to 3 significant figures; components may not sum to "
            "totals after rounding. FEMA publishes no confidence intervals \u2014 small rank "
            "differences are noise. Dollars are Dec 2024 dollars.")


def score_str(v):
    """Single score/percentile display formatter (red team R6-3): 1 dp,
    Decimal ROUND_HALF_UP, rounded ONCE from the full-precision source
    value — identical to score_str in scripts/make_charts.py and the
    app's fmtScore. Never f"{v:.1f}" for a score: half-even on the
    binary float displays exact .x5 halves a tenth low."""
    return str(Decimal(repr(float(v))).quantize(Decimal("0.1"),
                                                 rounding=ROUND_HALF_UP))


def num(s):
    return pd.to_numeric(s, errors="coerce")


def agg(s):
    """Sum with explicit NA accounting. Returns dict; sum is None if all NA."""
    s = num(s)
    n_na = int(s.isna().sum())
    return {
        "sum": None if s.notna().sum() == 0 else float(s.sum(skipna=True)),
        "n_non_na": int(s.notna().sum()),
        "n_na": n_na,
        "n_zero": int((s == 0).sum()),
    }


def share(part, whole):
    if part is None or whole in (None, 0):
        return None
    return 100.0 * part / whole


def money(x):
    """Binding rounding rule: money to 3 significant figures."""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "n/a"
    if x == 0:
        return "$0"
    for scale, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "K"), (1.0, "")):
        if abs(x) >= scale:
            scaled = x / scale
            decimals = max(0, 2 - int(math.floor(math.log10(abs(scaled)))))
            if round(scaled, decimals) >= 1000 and scale < 1e9:
                continue
            return f"${scaled:.{decimals}f}{suffix}"
    return f"${x:.3g}"  # sub-$1 audit residual, 3 s.f.


def pop3(x):
    """Population to 3 significant figures (binding rounding rule)."""
    if x >= 1e6:
        scaled = x / 1e6
        decimals = max(0, 2 - int(math.floor(math.log10(abs(scaled)))))
        return f"{scaled:.{decimals}f} million"
    if x == 0:
        return "0"
    decimals = max(0, 2 - int(math.floor(math.log10(abs(x)))))
    return (f"{round(x, decimals):,.{decimals}f}" if decimals
            else f"{x:,.0f}" if x < 1000
            else f"{round(x, -int(math.floor(math.log10(abs(x)))) + 2):,.0f}")


def persons3(x):
    """Expected fatality-equivalents to 3 significant figures."""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "n/a"
    if x == 0:
        return "0"
    decimals = max(0, 2 - int(math.floor(math.log10(abs(x)))))
    if x >= 1000:
        return f"{round(x, -int(math.floor(math.log10(abs(x)))) + 2):,.0f}"
    return f"{x:,.{decimals}f}"


def pct(x, nd=1):
    if x is None:
        return "n/a"
    v = round(x, nd)
    return f"{0.0 if v == 0 else v:.{nd}f}%"


def main():
    counties = pd.read_csv(DATA / "NRI_Table_Counties.csv", encoding="utf-8-sig",
                           dtype={"STCOFIPS": str}, low_memory=False)
    hazards = pd.read_csv(DATA / "NRI_HazardInfo.csv", encoding="utf-8-sig")
    dictionary = pd.read_csv(DATA / "NRIDataDictionary.csv", encoding="utf-8-sig")
    dict_fields = set(dictionary.iloc[:, 1].astype(str))  # field-name column
    counties["STCOFIPS"] = counties["STCOFIPS"].str.zfill(5)
    suffolk_rows = counties[counties["STCOFIPS"] == SUFFOLK_FIPS]
    assert len(suffolk_rows) == 1, f"Suffolk rows: {len(suffolk_rows)}"
    suffolk = suffolk_rows.iloc[0]

    result = {
        "meta": {
            "source": "FEMA National Risk Index v1.20 (December 2025), county table",
            "n_county_rows": int(len(counties)),
            "n_hazards": int(len(hazards)),
            "suffolk_fips": SUFFOLK_FIPS,
            "na_policy": "No fillna(0). Aggregates report n_non_na/n_na; "
                         "unmodeled components reported as not modeled.",
            "overlap_threshold_share": OVERLAP_THRESHOLD,
            "attribution": ATTRIBUTION,
            "historical_baseline_note": HISTORICAL,
            "rounding_rule": ROUNDING,
            "audit_note": ("This JSON is the labelled audit/machine-readable file: it retains raw "
                           "source-precision values. Publishable text (eal_decomposition.md) "
                           "rounds money/population to 3 significant figures and shares/"
                           "percentiles to 0.1, except in that document's labelled audit "
                           "section."),
        }
    }

    # ---------- 1. Composite EAL split: national + Suffolk ----------
    comp_cols = {"buildings": "EAL_VALB", "population_equivalence": "EAL_VALPE",
                 "agriculture": "EAL_VALA", "total": "EAL_VALT",
                 "population_persons": "EAL_VALP"}
    for c in comp_cols.values():
        assert c in counties.columns and c in dict_fields, c

    def composite(frame_row_or_df, is_national):
        out = {}
        for name, col in comp_cols.items():
            if is_national:
                out[name] = agg(frame_row_or_df[col])
            else:
                v = num(pd.Series([frame_row_or_df[col]])).iloc[0]
                out[name] = {"value": None if pd.isna(v) else float(v)}
        tot = out["total"]["sum" if is_national else "value"]
        for name in ("buildings", "population_equivalence", "agriculture"):
            v = out[name]["sum" if is_national else "value"]
            out[name]["share_of_total_pct"] = share(v, tot)
        parts = sum(out[n]["sum" if is_national else "value"]
                    for n in ("buildings", "population_equivalence", "agriculture"))
        out["reconciliation"] = {
            "sum_of_components": float(parts),
            "total_minus_components": float(tot - parts),
            "relative_gap_pct": share(tot - parts, tot),
        }
        return out

    result["composite_national"] = composite(counties, True)
    result["composite_suffolk"] = composite(suffolk, False)
    risk_scores = num(counties["RISK_SCORE"])
    suffolk_score = float(num(pd.Series([suffolk["RISK_SCORE"]])).iloc[0])
    result["suffolk_context"] = {
        "county": str(suffolk["COUNTY"]), "state": str(suffolk["STATE"]),
        "population_2020": float(num(pd.Series([suffolk["POPULATION"]])).iloc[0]),
        "risk_score": suffolk_score,
        "risk_rating": str(suffolk["RISK_RATNG"]),
        "n_scored_counties": int(risk_scores.notna().sum()),
        "risk_score_rank_of_scored": int((risk_scores > suffolk_score).sum() + 1),
    }

    # ---------- 2. Verify $13.7M/person population-equivalence rate ----------
    def rate_stats(persons, dollars):
        p, d = num(persons), num(dollars)
        ok = p.notna() & d.notna() & (p > 0)
        ratio = d[ok] / p[ok]
        return {
            "n_counties_with_positive_persons": int(ok.sum()),
            "n_na_persons_or_dollars": int((p.isna() | d.isna()).sum()),
            "n_zero_persons": int((p == 0).sum()),
            "ratio_min": float(ratio.min()), "ratio_max": float(ratio.max()),
            "ratio_median": float(ratio.median()),
            "ratio_weighted_total_dollars_over_total_persons":
                float(d[ok].sum() / p[ok].sum()),
            "max_abs_deviation_from_13_700_000": float((ratio - 13_700_000).abs().max()),
        }

    result["population_equivalence_rate"] = {
        "composite_national": rate_stats(counties["EAL_VALP"], counties["EAL_VALPE"]),
        "suffolk": {
            "persons": float(num(pd.Series([suffolk["EAL_VALP"]])).iloc[0]),
            "dollars": float(num(pd.Series([suffolk["EAL_VALPE"]])).iloc[0]),
        },
    }
    s = result["population_equivalence_rate"]["suffolk"]
    s["ratio"] = s["dollars"] / s["persons"]

    # ---------- 3. Per-hazard component splits ----------
    per_hazard = []
    for _, h in hazards.iterrows():
        pfx, name = str(h["Prefix"]), str(h["Hazard"])
        modeled = {"buildings": int(h["EAL_Building"]) == 1,
                   "population": int(h["EAL_Population"]) == 1,
                   "agriculture": int(h["EAL_Agriculture"]) == 1}
        cols = {"buildings": f"{pfx}_EALB", "population_persons": f"{pfx}_EALP",
                "population_equivalence": f"{pfx}_EALPE",
                "agriculture": f"{pfx}_EALA", "total": f"{pfx}_EALT"}
        entry = {"prefix": pfx, "hazard": name, "modeled": modeled,
                 "period_of_record": str(h["PeriodOfRecord"]),
                 "frequency_model": str(h["FrequencyModel"]),
                 "national": {}, "suffolk": {}}
        for comp, col in cols.items():
            key = "population" if comp in ("population_persons",
                                           "population_equivalence") else comp
            if not modeled.get(key, True) or col not in counties.columns:
                entry["national"][comp] = {"status": "not modeled"}
                entry["suffolk"][comp] = {"status": "not modeled"}
                continue
            entry["national"][comp] = agg(counties[col])
            v = num(pd.Series([suffolk[col]])).iloc[0]
            entry["suffolk"][comp] = {"value": None if pd.isna(v) else float(v)}
        for scope in ("national", "suffolk"):
            tot = entry[scope]["total"].get("sum" if scope == "national" else "value")
            for comp in ("buildings", "population_equivalence", "agriculture"):
                v = entry[scope][comp].get("sum" if scope == "national" else "value")
                if v is not None:
                    entry[scope][comp]["share_of_hazard_total_pct"] = share(v, tot)
            pe = entry[scope]["population_equivalence"].get(
                "share_of_hazard_total_pct")
            entry[scope]["population_equivalence_dominates"] = bool(
                pe is not None and pe > 50.0)
        if modeled["population"]:
            entry["rate_check"] = rate_stats(counties[f"{pfx}_EALP"],
                                             counties[f"{pfx}_EALPE"])
        per_hazard.append(entry)
    per_hazard.sort(key=lambda e: -(e["national"]["total"].get("sum") or 0))
    result["per_hazard"] = per_hazard
    result["hazards_population_dominated_national"] = [
        e["hazard"] for e in per_hazard
        if e["national"]["population_equivalence_dominates"]]
    result["hazards_population_dominated_suffolk"] = [
        e["hazard"] for e in per_hazard
        if e["suffolk"]["population_equivalence_dominates"]]

    # Cross-check: sum of per-hazard totals vs composite total (national, Suffolk)
    haz_nat = sum(e["national"]["total"].get("sum") or 0 for e in per_hazard)
    haz_suf = sum(e["suffolk"]["total"].get("value") or 0 for e in per_hazard)
    result["hazard_sum_vs_composite"] = {
        "national_sum_of_hazard_ealt": float(haz_nat),
        "national_composite_eal_valt": result["composite_national"]["total"]["sum"],
        "national_gap_pct": share(haz_nat - result["composite_national"]["total"]["sum"],
                                  result["composite_national"]["total"]["sum"]),
        "suffolk_sum_of_hazard_ealt": float(haz_suf),
        "suffolk_composite_eal_valt": result["composite_suffolk"]["total"]["value"],
        "suffolk_gap_pct": share(haz_suf - result["composite_suffolk"]["total"]["value"],
                                 result["composite_suffolk"]["total"]["value"]),
        "note": "Per-hazard national sums use each hazard's own non-NA counties; "
                "county sets differ by hazard, so this is an accounting check, "
                "not an exact identity.",
    }

    # ---------- 4. Expected annual population-equivalent persons ----------
    persons_nat = result["composite_national"]["population_persons"]
    result["expected_annual_persons"] = {
        "national": persons_nat,
        "suffolk_persons": s["persons"],
        "by_hazard_national": [
            {"hazard": e["hazard"],
             "persons": e["national"]["population_persons"].get("sum"),
             "n_na": e["national"]["population_persons"].get("n_na")}
            for e in per_hazard if e["modeled"]["population"]],
        "by_hazard_suffolk": [
            {"hazard": e["hazard"],
             "persons": e["suffolk"]["population_persons"].get("value")}
            for e in per_hazard if e["modeled"]["population"]],
        "terminology_note": "EAL_VALP / <HAZ>_EALP are FEMA's expected annual "
            "population loss in person units (fatality-equivalent units as "
            "modeled by FEMA; the supplied data dictionary names the field "
            "but does not state an injury-to-fatality conversion). They are "
            "reported here as population-equivalent persons, not as a "
            "verified count of deaths.",
    }

    # ---------- 5. Hazard co-occurrence within counties ----------
    total = num(counties["EAL_VALT"])
    shares = pd.DataFrame(index=counties.index)
    for _, h in hazards.iterrows():
        col = f"{h['Prefix']}_EALT"
        if col in counties.columns:
            shares[h["Prefix"]] = num(counties[col]) / total.where(total > 0)
    valid = total.notna() & (total > 0)
    # A hazard share is NA when that hazard is NA for the county; count only
    # observed shares >= threshold, and report NA-share exposure separately.
    n_big = (shares >= OVERLAP_THRESHOLD).sum(axis=1)  # NA comparisons -> False
    n_na_shares = shares.isna().sum(axis=1)
    dist = {int(k): int(v) for k, v in
            n_big[valid].value_counts().sort_index().items()}
    result["cooccurrence"] = {
        "threshold_share_of_county_eal": OVERLAP_THRESHOLD,
        "n_counties_positive_total_eal": int(valid.sum()),
        "n_counties_na_or_zero_total_eal": int((~valid).sum()),
        "distribution_n_hazards_at_or_above_threshold": dist,
        "n_counties_2plus": int((n_big[valid] >= 2).sum()),
        "n_counties_3plus": int((n_big[valid] >= 3).sum()),
        "share_counties_2plus_pct": share(int((n_big[valid] >= 2).sum()),
                                          int(valid.sum())),
        "median_na_hazard_shares_per_county": float(n_na_shares[valid].median()),
        "caveat": "NA hazard shares are counted as 'not observed above "
                  "threshold', so counts are lower bounds where hazard data "
                  "are missing; median NA shares per county reported above.",
    }
    # Which hazard pairs most often co-dominate (>= threshold in same county)?
    prefixes = list(shares.columns)
    pairs = []
    for i, a in enumerate(prefixes):
        for b in prefixes[i + 1:]:
            both = ((shares[a] >= OVERLAP_THRESHOLD)
                    & (shares[b] >= OVERLAP_THRESHOLD) & valid)
            pairs.append({"pair": [a, b], "n_counties": int(both.sum())})
    pairs.sort(key=lambda d: -d["n_counties"])
    result["cooccurrence"]["top_codominant_pairs"] = pairs[:10]
    # Suffolk profile
    suf_idx = suffolk_rows.index[0]
    result["cooccurrence"]["suffolk"] = {
        "n_hazards_at_or_above_threshold": int(n_big.loc[suf_idx]),
        "hazards_at_or_above_threshold": [
            {"prefix": p, "share_pct": float(100 * shares.loc[suf_idx, p])}
            for p in prefixes
            if pd.notna(shares.loc[suf_idx, p])
            and shares.loc[suf_idx, p] >= OVERLAP_THRESHOLD],
        "top_hazard_shares_pct": [
            {"prefix": p, "share_pct": float(100 * v)}
            for p, v in shares.loc[suf_idx].dropna().sort_values(
                ascending=False).head(6).items()],
    }

    # ---------- 6. Correlation matrix of top hazard EALs ----------
    eal = pd.DataFrame({p: num(counties[f"{p}_EALT"]) for p in TOP_HAZARDS})
    pearson = eal.corr(method="pearson")          # pairwise complete
    spearman = eal.corr(method="spearman")
    log_eal = np.log10(eal.where(eal > 0))         # zeros -> NA, reported
    pearson_log = log_eal.corr(method="pearson")
    n_pair = pd.DataFrame(index=TOP_HAZARDS, columns=TOP_HAZARDS, dtype=int)
    for a in TOP_HAZARDS:
        for b in TOP_HAZARDS:
            n_pair.loc[a, b] = int((eal[a].notna() & eal[b].notna()).sum())
    result["correlations"] = {
        "hazards": TOP_HAZARDS,
        "pearson_raw_eal": {a: {b: float(pearson.loc[a, b]) for b in TOP_HAZARDS}
                            for a in TOP_HAZARDS},
        "spearman_raw_eal": {a: {b: float(spearman.loc[a, b]) for b in TOP_HAZARDS}
                             for a in TOP_HAZARDS},
        "pearson_log10_positive_eal": {
            a: {b: float(pearson_log.loc[a, b]) for b in TOP_HAZARDS}
            for a in TOP_HAZARDS},
        "n_pairwise_complete": {a: {b: int(n_pair.loc[a, b]) for b in TOP_HAZARDS}
                                for a in TOP_HAZARDS},
        "n_na_per_hazard": {p: int(eal[p].isna().sum()) for p in TOP_HAZARDS},
        "n_zero_per_hazard": {p: int((eal[p] == 0).sum()) for p in TOP_HAZARDS},
        "note": "County-level ecological correlation of modeled EALs. It "
                "reflects shared exposure (population/building value) and "
                "geography as much as shared events; it is NOT evidence that "
                "the same event's losses were counted twice, nor proof they "
                "were not.",
    }

    # Flood-family combined EAL (binding convention, docs/methodology.md
    # section 6): defined for ALL 3,232 records. IFLD_EALT is published for
    # all 3,232; CFLD_EALT for 588 (500 scored + 88 territory counties);
    # the 2,644 blank CFLD_EALT rows are all coastal "Not Applicable" and
    # contribute the inland value alone, labelled inland-only -- a defined
    # absence, not zero-filling missing data. The 88 territory counties
    # lack SOVI_SCORE/RESL_SCORE/RISK_SCORE only; their flood EAL is
    # published, so they are included (extra caution), never described as
    # unknown. Scored-universe figures are a labelled robustness check.
    ifld_all, cfld_all = num(counties["IFLD_EALT"]), num(counties["CFLD_EALT"])
    scored_mask = risk_scores.notna()
    blank_ratings = set(counties.loc[cfld_all.isna(), "CFLD_RISKR"].astype(str))
    assert blank_ratings <= {"Not Applicable"}, blank_ratings
    assert int(ifld_all.notna().sum()) == 3232
    assert int(cfld_all.notna().sum()) == 588
    assert int((cfld_all.notna() & scored_mask).sum()) == 500
    assert int((cfld_all.notna() & ~scored_mask).sum()) == 88
    assert int(cfld_all.isna().sum()) == 2644
    combined_all = ifld_all + cfld_all.where(cfld_all.notna(), 0.0)
    combined_scored = combined_all[scored_mask]
    both_obs = cfld_all.notna() & valid
    result["flood_family"] = {
        "combined_flood_convention": (
            "Defined for all 3,232 records: inland EAL published for all "
            "3,232; coastal EAL published for 588 (500 scored + 88 territory "
            "counties); 2,644 coastal Not Applicable counties are "
            "inland-only, labelled as such. The 88 territory counties lack "
            "SOVI_SCORE/RESL_SCORE/RISK_SCORE only -- their flood EAL is "
            "published, so they are included with an extra-caution caveat. "
            "National combined flood EAL is not a lower bound. "
            "Scored-universe figures are a secondary robustness check only."),
        "n_all_records": int(len(counties)),
        "n_inland_published": int(ifld_all.notna().sum()),
        "n_coastal_published": int(cfld_all.notna().sum()),
        "n_coastal_published_scored": int((cfld_all.notna() & scored_mask).sum()),
        "n_coastal_published_territory_no_score": int(
            (cfld_all.notna() & ~scored_mask).sum()),
        "n_coastal_not_applicable_inland_only": int(cfld_all.isna().sum()),
        "n_counties_both_flood_hazards_observed": int(both_obs.sum()),
        "both_observed_subset_ifld_plus_cfld_usd": float(
            (ifld_all[both_obs] + cfld_all[both_obs]).sum()),
        "national_combined_flood_eal_usd_per_year": float(combined_all.sum()),
        "national_combined_share_of_national_eal_pct": share(
            float(combined_all.sum()), float(num(counties["EAL_VALT"]).sum())),
        "national_total_eal_usd_per_year": float(num(counties["EAL_VALT"]).sum()),
        "median_county_flood_share_pct_all_3232": float(
            100.0 * (combined_all / num(counties["EAL_VALT"])).median()),
        "combined_flood_split_bpa_pct_all_3232": {
            "buildings_pct": share(float(
                num(counties["IFLD_EALB"]).sum()
                + num(counties["CFLD_EALB"]).sum()), float(combined_all.sum())),
            "population_equivalence_pct": share(float(
                num(counties["IFLD_EALPE"]).sum()
                + num(counties["CFLD_EALPE"]).sum()), float(combined_all.sum())),
            # Coastal flooding models no agriculture component.
            "agriculture_pct": share(float(
                num(counties["IFLD_EALA"]).sum()), float(combined_all.sum())),
        },
        "suffolk_ifld": float(num(pd.Series([suffolk["IFLD_EALT"]])).iloc[0]),
        "suffolk_cfld": float(num(pd.Series([suffolk["CFLD_EALT"]])).iloc[0]),
        "robustness_scored_universe_only": {
            "n_scored_counties": int(scored_mask.sum()),
            "n_scored_coastal_published": int(
                (cfld_all.notna() & scored_mask).sum()),
            "n_scored_coastal_not_applicable": int(
                (cfld_all.isna() & scored_mask).sum()),
            "national_combined_scored_universe_usd_per_year": float(
                combined_scored.sum()),
            "national_combined_share_of_scored_eal_pct": share(
                float(combined_scored.sum()),
                float(num(counties.loc[scored_mask, "EAL_VALT"]).sum())),
            "median_county_flood_share_pct_scored_universe": float(
                100.0 * (combined_scored
                         / num(counties.loc[scored_mask, "EAL_VALT"])).median()),
        },
    }
    ff = result["flood_family"]
    ff["suffolk_combined"] = ff["suffolk_ifld"] + ff["suffolk_cfld"]
    ff["suffolk_combined_share_pct"] = share(
        ff["suffolk_combined"], result["composite_suffolk"]["total"]["value"])
    ff["suffolk_combined_rank_of_3232"] = int(
        (combined_all > ff["suffolk_combined"]).sum() + 1)
    ff["robustness_scored_universe_only"]["suffolk_combined_rank_of_scored"] = int(
        (combined_scored > ff["suffolk_combined"]).sum() + 1)

    OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    OUT_MD.write_text(render_md(result), encoding="utf-8")
    print(f"Wrote {OUT_JSON} and {OUT_MD}")


def render_md(r):
    cn, cs = r["composite_national"], r["composite_suffolk"]
    rate = r["population_equivalence_rate"]["composite_national"]
    L = []
    a = L.append
    a("# EAL Decomposition & Hazard Overlap — Original Analysis B")
    a("")
    a("*U.S. Climate & Flood Risk Atlas · FEMA National Risk Index v1.20 "
      "(December 2025) · generated by `analysis/eal_decomposition.py`; every "
      "number below is script output (`analysis/eal_decomposition.json`).*")
    a("")
    a("This analysis answers red-team fatal **#6** (EAL composition hidden; "
      "population losses monetized silently) and major **#8** (hazard "
      "overlap / double counting; unequal periods of record).")
    a("")
    a("> **Historical baseline, not a climate forecast:** scores are built mainly "
      "from past hazard records and present-day exposure (FEMA National Risk "
      "Index, Dec 2025). They do not project future climate conditions, "
      "despite \"Climate\" in this project's title.")
    a("")
    a("> **How to read EAL here.** \"Total EAL\" always means buildings + "
      "population equivalence (expected fatality-equivalents monetized at "
      "$13.7M each) + agriculture, with the split shown. " + ROUNDING)
    a("")
    a("## 1. What \"expected annual loss\" actually contains")
    a("")
    a("Composite EAL (`EAL_VALT`) is **not** property damage. It is the sum of "
      "three unlike quantities: building loss, agriculture loss, and a "
      "**population-equivalence** term that converts expected annual "
      "population loss (person units) into dollars. Any chart, map, or "
      "sentence that shows EAL without this split mixes dollars with lives.")
    a("")
    a("| Component | National (sum over counties) | Share | Suffolk County, NY (36103) | Share |")
    a("|---|---:|---:|---:|---:|")
    for label, key in [("Buildings (`EAL_VALB`)", "buildings"),
                       ("Population equivalence (`EAL_VALPE`)", "population_equivalence"),
                       ("Agriculture (`EAL_VALA`)", "agriculture"),
                       ("**Total (`EAL_VALT`)**", "total")]:
        a(f"| {label} | {money(cn[key]['sum'])} | "
          f"{pct(cn[key].get('share_of_total_pct'))} | "
          f"{money(cs[key]['value'])} | {pct(cs[key].get('share_of_total_pct'))} |")
    a("")
    a(f"National sums cover {cn['total']['n_non_na']:,} counties with non-NA "
      f"composite EAL; {cn['total']['n_na']} of {r['meta']['n_county_rows']:,} "
      f"county rows are NA and are excluded, not zero-filled. Component sums "
      f"reconcile with the total to source-file rounding (exact audit "
      f"differences in the labelled audit section below). Shares may not sum to 100.0% "
      f"after rounding (Suffolk's rounded shares sum to 100.1%). Suffolk "
      f"population (2020): {pop3(r['suffolk_context']['population_2020'])}; "
      f"overall risk score {score_str(r['suffolk_context']['risk_score'])} "
      f"(\"{r['suffolk_context']['risk_rating']}\", rank "
      f"#{r['suffolk_context']['risk_score_rank_of_scored']} of "
      f"{r['suffolk_context']['n_scored_counties']:,} scored counties; the "
      f"score is a national percentile rank among those "
      f"{r['suffolk_context']['n_scored_counties']:,} scored counties, not a "
      f"probability).")
    a("")
    a("## 2. The $13.7 million-per-person rate, verified from the data")
    a("")
    a(f"Dividing population-equivalence dollars by population person-units "
      f"(`EAL_VALPE / EAL_VALP`) across the "
      f"{rate['n_counties_with_positive_persons']:,} counties with positive "
      f"population EAL gives a median of {money(rate['ratio_median'])} per "
      f"person, and the same {money(r['population_equivalence_rate']['suffolk']['ratio'])} "
      f"per person in Suffolk (exact audit range in the labelled audit "
      f"section below). So the conversion is a flat **$13.7M per "
      f"population-equivalent person**, applied uniformly \u2014 it is FEMA's "
      f"accounting convention for combining population and property loss into "
      f"one dollar figure, not a statement about the value of any resident's "
      f"life, and it must be disclosed wherever total EAL is shown.")
    a("")
    a("## 3. Expected annual population-equivalent persons")
    a("")
    ep = r["expected_annual_persons"]
    a(f"Nationally, FEMA's model implies **{persons3(ep['national']['sum'])} "
      f"expected population-equivalent persons per year** (3 s.f.; "
      f"{ep['national']['sum']:,.0f} to the nearest person, exact audit "
      f"value below) "
      f"({ep['national']['n_non_na']:,} counties reporting, "
      f"{ep['national']['n_na']} NA), monetized above at $13.7M each. In "
      f"Suffolk County the figure is **{persons3(ep['suffolk_persons'])} "
      f"expected persons per year**. Terminology caution: the supplied data dictionary names "
      f"`EAL_VALP` \"Expected Annual Loss – Population\" but does not state an "
      f"injury-to-fatality conversion, so this atlas reports "
      f"\"population-equivalent persons (fatality-equivalent units as modeled "
      f"by FEMA)\" and never an unqualified \"deaths per year\" claim.")
    a("")
    a("Largest contributors nationally (expected persons/year, 3 s.f.): " + ", ".join(
        f"{d['hazard']} {persons3(d['persons'])}" for d in
        sorted(ep["by_hazard_national"], key=lambda d: -(d["persons"] or 0))[:5])
      + ". In Suffolk: " + ", ".join(
        f"{d['hazard']} {persons3(d['persons'])}" for d in
        sorted(ep["by_hazard_suffolk"], key=lambda d: -(d["persons"] or 0))[:5]
        if d["persons"]) + ".")
    a("")
    a("## 4. Per-hazard splits: where the dollar figure is mostly people")
    a("")
    a("National figures are sums over each hazard's own non-NA counties "
      "(denominators in the JSON); Suffolk figures are that county only. "
      "Component shares are of the hazard's total EAL and may not sum to "
      "100.0% after rounding.")
    a("")
    a("| Hazard | Period of record | National total EAL | Buildings | Pop.-equiv. | Agriculture | Expected persons/yr | Suffolk total EAL | Suffolk pop.-equiv. share |")
    a("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for e in r["per_hazard"]:
        n, s = e["national"], e["suffolk"]
        def cell(d, comp):
            if d[comp].get("status") == "not modeled":
                return "not modeled"
            v = d[comp].get("sum", d[comp].get("value"))
            sh = d[comp].get("share_of_hazard_total_pct")
            return f"{money(v)} ({pct(sh,1)})" if sh is not None else money(v)
        persons = n["population_persons"].get("sum")
        a(f"| {e['hazard']} | {e['period_of_record']} | {money(n['total'].get('sum'))} | "
          f"{cell(n,'buildings')} | {cell(n,'population_equivalence')} | "
          f"{cell(n,'agriculture')} | "
          f"{'not modeled' if persons is None else persons3(persons)} | "
          f"{money(s['total'].get('value'))} | "
          f"{pct(s['population_equivalence'].get('share_of_hazard_total_pct'),1)} |")
    a("")
    a(f"**Population-equivalence dominates (>50.0% of hazard total EAL) nationally "
      f"for: {', '.join(r['hazards_population_dominated_national']) or 'none'}.** "
      f"In Suffolk it dominates for: "
      f"{', '.join(r['hazards_population_dominated_suffolk']) or 'none'}. "
      f"Heat wave is the extreme case the red team flagged: nationally its "
      f"EAL is overwhelmingly monetized population loss with negligible "
      f"building loss, so ranking heat wave against flood or hurricane on a "
      f"single dollar axis is ranking expected deaths-equivalent against "
      f"roof damage. The atlas must show the component split (or separate "
      f"persons/year) wherever hazards are compared. \"Not modeled\" means "
      f"FEMA does not estimate that component for that hazard (e.g. drought "
      f"is agriculture-only) — it is not a zero and not missing data.")
    a("")
    a("## 5. Hazard overlap: co-dominance within counties")
    a("")
    co = r["cooccurrence"]
    a(f"Of {co['n_counties_positive_total_eal']:,} counties with positive "
      f"composite EAL ({co['n_counties_na_or_zero_total_eal']} NA/zero, "
      f"excluded), **{co['n_counties_2plus']:,} "
      f"({pct(co['share_counties_2plus_pct'])}) have two or more hazards each "
      f"accounting for at least {100*co['threshold_share_of_county_eal']:.1f}% "
      f"of county EAL**, and {co['n_counties_3plus']:,} have three or more. "
      f"Distribution of the count of such hazards per county: " +
      ", ".join(f"{k}: {v:,}" for k, v in
                co["distribution_n_hazards_at_or_above_threshold"].items()) +
      f". (Median {co['median_na_hazard_shares_per_county']:.0f} hazard shares "
      f"per county are NA; NA shares count as \"not observed above threshold\", "
      f"so these are lower bounds.)")
    a("")
    a("Most frequent co-dominant pairs (both \u226525.0% of county total EAL): " + "; ".join(
        f"{' + '.join(d['pair'])} ({d['n_counties']:,} counties)"
        for d in co["top_codominant_pairs"][:6]) + ".")
    a("")
    suf = co["suffolk"]
    a(f"Suffolk County: {suf['n_hazards_at_or_above_threshold']} hazard(s) at "
      f"or above 25.0% of county total EAL (" +
      ", ".join(f"{d['prefix']} {d['share_pct']:.1f}%"
                for d in suf["hazards_at_or_above_threshold"]) +
      "); top shares: " + ", ".join(
        f"{d['prefix']} {d['share_pct']:.1f}%"
        for d in suf["top_hazard_shares_pct"]) +
      f". Inland + coastal flooding together are "
      f"{money(r['flood_family']['suffolk_combined'])} "
      f"({pct(r['flood_family']['suffolk_combined_share_pct'])} of Suffolk total EAL), "
      f"ranking **#{r['flood_family']['suffolk_combined_rank_of_3232']} of "
      f"{r['flood_family']['n_all_records']:,}** under the binding "
      f"combined-flood convention (defined for all "
      f"{r['flood_family']['n_all_records']:,} records: inland EAL published "
      f"for all {r['flood_family']['n_inland_published']:,}; coastal EAL "
      f"published for {r['flood_family']['n_coastal_published']:,} counties "
      f"({r['flood_family']['n_coastal_published_scored']:,} scored + "
      f"{r['flood_family']['n_coastal_published_territory_no_score']:,} "
      f"territory counties); the "
      f"{r['flood_family']['n_coastal_not_applicable_inland_only']:,} coastal "
      f"\"Not Applicable\" counties are inland-only, labelled as such. The "
      f"88 territory counties lack SOVI/RESL/RISK scores only -- their flood "
      f"EAL is published, so they are included with an extra-caution caveat). "
      f"Nationally, combined flood EAL is "
      f"{money(r['flood_family']['national_combined_flood_eal_usd_per_year'])}/yr "
      f"({pct(r['flood_family']['national_combined_share_of_national_eal_pct'])} "
      f"of the {money(r['flood_family']['national_total_eal_usd_per_year'])}/yr "
      f"national total EAL over all {r['flood_family']['n_all_records']:,} "
      f"records; split B/P/A "
      f"{r['flood_family']['combined_flood_split_bpa_pct_all_3232']['buildings_pct']:.1f}/"
      f"{r['flood_family']['combined_flood_split_bpa_pct_all_3232']['population_equivalence_pct']:.1f}/"
      f"{r['flood_family']['combined_flood_split_bpa_pct_all_3232']['agriculture_pct']:.1f}%; "
      f"not a lower bound), and the median county flood share is "
      f"{pct(r['flood_family']['median_county_flood_share_pct_all_3232'])} "
      f"(median over all {r['flood_family']['n_all_records']:,} counties). "
      f"Secondary robustness check only (scored universe): Suffolk also ranks "
      f"#{r['flood_family']['robustness_scored_universe_only']['suffolk_combined_rank_of_scored']} "
      f"of {r['flood_family']['robustness_scored_universe_only']['n_scored_counties']:,} "
      f"scored counties, combined flood EAL is "
      f"{money(r['flood_family']['robustness_scored_universe_only']['national_combined_scored_universe_usd_per_year'])}/yr "
      f"({pct(r['flood_family']['robustness_scored_universe_only']['national_combined_share_of_scored_eal_pct'])} "
      f"of scored-county EAL), and the median county flood share is "
      f"{pct(r['flood_family']['robustness_scored_universe_only']['median_county_flood_share_pct_scored_universe'])} "
      f"over the scored counties. The flood story is the county story, but the "
      f"two flood hazards are modeled separately (see \u00a77) and must not be "
      f"narrated as one measured quantity without that caveat.")
    a("")
    a("## 6. Correlation of top hazard EALs across counties (technical audit table)")
    a("")
    corr = r["correlations"]
    hz = corr["hazards"]
    a("Labelled technical audit table \u2014 correlations are shown to 2 decimal "
      "places here only and are not headline claims. Pearson correlation of "
      "raw county total EAL (pairwise-complete; n in JSON), with Spearman "
      "rank correlation in parentheses:")
    a("")
    a("| | " + " | ".join(hz) + " |")
    a("|---|" + "---:|" * len(hz))
    for a_ in hz:
        a(f"| {a_} | " + " | ".join(
            f"{corr['pearson_raw_eal'][a_][b]:.2f} ({corr['spearman_raw_eal'][a_][b]:.2f})"
            for b in hz) + " |")
    a("")
    a("NA counts per hazard (of "
      f"{r['meta']['n_county_rows']:,} rows): " + ", ".join(
        f"{p} {corr['n_na_per_hazard'][p]:,}" for p in hz) +
      "; exact zeros: " + ", ".join(
        f"{p} {corr['n_zero_per_hazard'][p]:,}" for p in hz) +
      ". Log10-scale Pearson values (positive EAL only) are in the JSON. "
      "Interpretation discipline: these are ecological correlations of "
      "*modeled* county totals. Counties with more people and building value "
      "mechanically have larger EAL for almost every hazard, so positive "
      "correlation mostly reflects shared exposure and coastal geography — "
      "it neither proves that one storm's losses were double-counted across "
      "hurricane/coastal-flood/strong-wind, nor proves they were not. "
      "Raw-EAL Pearson values are also dominated by a few very large "
      "counties; Spearman/log values are the safer summary.")
    a("")
    a("## 7. Overlap and double counting: what can and cannot be claimed")
    a("")
    hs = r["hazard_sum_vs_composite"]
    a(f"Accounting check: summing the 18 per-hazard national EAL totals "
      f"(each over its own non-NA counties) gives "
      f"{money(hs['national_sum_of_hazard_ealt'])}, matching the composite "
      f"{money(hs['national_composite_eal_valt'])} at the stated rounding "
      f"(gap {pct(hs['national_gap_pct'])}); in Suffolk "
      f"{money(hs['suffolk_sum_of_hazard_ealt'])} vs. "
      f"{money(hs['suffolk_composite_eal_valt'])} "
      f"(gap {pct(hs['suffolk_gap_pct'])}). Exact audit gaps are in the "
      f"labelled audit section below. Two consequences. First, "
      f"FEMA's composite is exactly the sum of hazard EALs — which is why "
      f"overlap matters. Second, because the identity holds despite "
      f"extensive per-hazard NA (e.g. coastal flooding is NA in "
      f"{r['correlations']['n_na_per_hazard']['CFLD']:,} counties, hurricane "
      f"in {r['correlations']['n_na_per_hazard']['HRCN']:,}), FEMA's "
      f"composite effectively treats an NA hazard as a zero contribution. "
      f"'No data' and 'no risk' are therefore already conflated inside the "
      f"composite; the atlas must not repeat that conflation visually.")
    a("")
    a("- **Same event, several hazards.** A landfalling hurricane can generate "
      "hurricane (wind) loss, coastal-flood loss, inland-flood loss, and "
      "strong-wind/tornado loss in the same county. The county table alone "
      "cannot show whether FEMA's hazard models partition one event's damage "
      "or partially recount it; the supplied files contain no event-level "
      "linkage. The honest claim is: *composite EAL assumes hazard losses "
      "are additive; any real-world overlap would bias totals upward, by an "
      "amount this dataset cannot quantify.*")
    a("- **Unlike periods of record.** Hazard EALs annualize very different "
      "evidence bases (table in §4): hurricane 1851–2024 (East) / 1949–2024 "
      "(West), ice storm 1946–2014, inland flooding 1996–2023, heat/cold "
      "wave 2005–2024, while coastal flooding, earthquake, landslide, "
      "lightning, tsunami, volcanic activity, and wildfire are "
      "probability-model snapshots (\"Various\" / single dataset year). "
      "Comparing or summing these as if they were measured over a common "
      "window overstates precision; older records also embed past climate, "
      "past exposure, and past reporting practices.")
    a("- **Historical baseline, not a climate projection.** Nothing in these "
      "files models future climate. \"Climate\" framing must carry the "
      "disclaimer that EAL is a historical/probabilistic baseline under "
      "present-day exposure, not a forecast.")
    a("- **Exposure confounding.** Because EAL scales with building value and "
      "population, high-EAL counties are largely high-exposure counties. "
      "Overlap statistics (§5–§6) describe the model's accounting, not "
      "independent physical compounding; compounding-risk claims would need "
      "event-level or tract-level analysis beyond this table.")
    a("")
    a("## 8. Rules this analysis imposes on the atlas")
    a("")
    a("1. Every EAL figure shows buildings / population-equivalence / "
      "agriculture, or is explicitly labeled buildings-only.")
    a("2. The $13.7M-per-person conversion and the persons/year figure are "
      "stated wherever population equivalence is included; heat-wave (and "
      "any population-dominated hazard) is never ranked against property "
      "hazards on dollars alone.")
    a("3. Composite EAL is described as an additive-model total with an "
      "unquantified overlap caveat; hazard comparisons carry period-of-record "
      "labels.")
    a("4. NA counties/hazards are shown as no-data, never as zero risk; "
      "\"not modeled\" components are distinguished from both.")
    a("")
    a("## Audit section (labelled; exact values, not for quotation)")
    a("")
    a("Raw source-precision checks from the county table by this script. "
      "Publishable text above rounds these per the binding rule; raw values "
      "also live in the labelled audit/machine-readable file "
      "`analysis/eal_decomposition.json`.")
    a("")
    a(f"- Population-equivalence rate (`EAL_VALPE / EAL_VALP`, "
      f"{rate['n_counties_with_positive_persons']:,} counties with positive "
      f"population EAL): median ${rate['ratio_median']:,.0f} per person, "
      f"range ${rate['ratio_min']:,.0f}\u2013${rate['ratio_max']:,.0f}, maximum "
      f"deviation from $13,700,000 of "
      f"${rate['max_abs_deviation_from_13_700_000']:,.2f} (source rounding); "
      f"Suffolk ${r['population_equivalence_rate']['suffolk']['ratio']:,.0f} "
      f"per person.")
    a(f"- National composite EAL exact sums (all "
      f"{cn['total']['n_non_na']:,} county rows): buildings "
      f"${cn['buildings']['sum']:,.0f} ({pct(cn['buildings']['share_of_total_pct'])}), "
      f"population equivalence ${cn['population_equivalence']['sum']:,.0f} "
      f"({pct(cn['population_equivalence']['share_of_total_pct'])}; "
      f"{r['expected_annual_persons']['national']['sum']:,.1f} expected "
      f"population-equivalent persons/yr, "
      f"{r['expected_annual_persons']['national']['sum']:,.0f} to the "
      f"nearest person), agriculture ${cn['agriculture']['sum']:,.0f} "
      f"({pct(cn['agriculture']['share_of_total_pct'])}), total "
      f"${cn['total']['sum']:,.0f}. Publishable prose above rounds these to "
      f"3 significant figures with shares to 0.1.")
    a(f"- Hazard-sum vs composite gap: national {pct(hs['national_gap_pct'], 4)}, "
      f"Suffolk {pct(hs['suffolk_gap_pct'], 4)}; component reconciliation "
      f"difference ${abs(cn['reconciliation']['total_minus_components']):,.2f} "
      f"nationally and "
      f"${abs(cs['reconciliation']['total_minus_components']):,.2f} in Suffolk "
      f"(source-file rounding).")
    a(f"- Suffolk context: population (2020) "
      f"{pop3(r['suffolk_context']['population_2020'])} (3 s.f.); risk score "
      f"{score_str(r['suffolk_context']['risk_score'])} "
      f"(\"{r['suffolk_context']['risk_rating']}\", "
      f"#{r['suffolk_context']['risk_score_rank_of_scored']} of "
      f"{r['suffolk_context']['n_scored_counties']:,} scored counties).")
    a("")
    a("## Attribution and terms")
    a("")
    a(ATTRIBUTION)
    a("")
    a("Source citation: Federal Emergency Management Agency (FEMA), *National "
      "Risk Index*, December 2025 release (version 1.20), county table "
      "(`NRI_Table_Counties.csv`), accessed 2026-12-23 from "
      "<https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>.")
    a("")
    return "\n".join(L)


if __name__ == "__main__":
    main()
