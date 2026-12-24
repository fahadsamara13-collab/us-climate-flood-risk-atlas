#!/usr/bin/env python3
"""
Sensitivity analysis for the U.S. Climate & Flood Risk Atlas.

Question: which headline conclusions survive defensible alternative choices
about (a) ranking basis, (b) hazard scope, (c) EAL composition / the $13.7M
population-equivalence convention, and (d) rating class vs percentile?

Source: FEMA National Risk Index v1.20 (December 2025), county table
(data/NRI_Table_Counties.csv, 3,232 county-equivalents x 465 fields).
Outputs: analysis/sensitivity.json and
assets/charts/sensitivity_rank_scatter.png. The narrative companion is
analysis/sensitivity_findings.md; every number quoted there is produced here,
and the rho-coincidence note in it is inserted/refreshed in place by
ensure_coincidence_note() so it survives regeneration.

NA policy (binding, see findings Methods):
  * No blanket zero-filling of missing values. A missing value excludes the
    county from that view (pairwise-complete comparisons); it is never
    rendered or ranked as zero.
  * Project combined-flood convention (estimand A, the single convention
    used across the atlas): combined flood EAL is defined for ALL 3,232
    records. Inland-flood EAL is published for all 3,232; coastal-flood
    EAL is published for 588 counties (500 scored + 88 territory); the
    2,644 counties rated "Not Applicable" for coastal flooding contribute
    inland only, labelled as such (a defined absence, mirroring FEMA's
    composite accounting, verified below: max abs difference < $0.01).
    The 88 territory counties lack SOVI/RESL/RISK_SCORE only; their flood
    EAL is published and included. This is the
    "flood_eal_fema_consistent" view below. A scored-universe (3,144)
    version is reported only as a clearly labelled secondary robustness
    note, never as the headline.
  * RISK_SPCTL is never read: in this extract it duplicates RISK_SCORE and is
    quarantined project-wide (review/methodology_fixes.md section 0).
  * Zero is kept as zero only where FEMA published an actual 0 value
    (e.g. 96 counties with CFLD_EALT == 0, 4 with IFLD_EALT == 0).

Ranks are descending (rank 1 = highest), ties take the minimum rank.
Top-100 overlap is reported two ways: natural universes (each view's own
denominator, so coverage differences count) and the common scored universe
(n=3,144, isolating the ranking-basis choice from coverage).
Rank-shift statistics recompute ranks inside the pairwise-complete subset so
the two rank scales are commensurate.
"""

import hashlib
import json
from itertools import combinations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import kendalltau, spearmanr

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "data" / "NRI_Table_Counties.csv"
OUT_JSON = ROOT / "analysis" / "sensitivity.json"
OUT_MD = ROOT / "analysis" / "sensitivity_findings.md"
OUT_CHART = ROOT / "assets" / "charts" / "sensitivity_rank_scatter.png"
SUFFOLK_FIPS = 36103
VSL = 13_700_000  # FEMA population-equivalence rate, Dec 2024 dollars
TOP_K = 100

NAVY = "#0b1f3a"
TEAL = "#14b8a6"
CYAN = "#38bdf8"
SLATE = "#94a3b8"
AMBER = "#f59e0b"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ranks_desc(s: pd.Series) -> pd.Series:
    """Descending ranks (1 = highest), NaN stays NaN, ties = min rank."""
    return s.rank(ascending=False, method="min")


def top_k_index(s: pd.Series, k: int = TOP_K) -> pd.Index:
    return s.dropna().nlargest(k).index


def view_summary(df: pd.DataFrame, s: pd.Series) -> dict:
    r = ranks_desc(s)
    suf = df.index[df["STCOFIPS"] == SUFFOLK_FIPS][0]
    top = top_k_index(s)
    threshold = float(s.loc[top].min())
    return {
        "n": int(s.notna().sum()),
        "n_missing": int(s.isna().sum()),
        "suffolk_value": None if pd.isna(s.loc[suf]) else float(s.loc[suf]),
        "suffolk_rank": None if pd.isna(r.loc[suf]) else int(r.loc[suf]),
        "suffolk_percentile_of_universe": (
            None
            if pd.isna(r.loc[suf])
            else round(100.0 * (s.notna().sum() - r.loc[suf] + 1) / s.notna().sum(), 2)
        ),
        "top100_threshold_value": threshold,
        "n_tied_at_top100_threshold": int((s == threshold).sum()),
        "median": float(s.median()),
    }


def pairwise(df: pd.DataFrame, views: dict, scored_mask: pd.Series) -> dict:
    out = {}
    for a, b in combinations(views, 2):
        sa, sb = views[a]["series"], views[b]["series"]
        both = sa.notna() & sb.notna()
        rho, _ = spearmanr(sa[both], sb[both])
        tau, _ = kendalltau(sa[both], sb[both])
        # Rank shifts on commensurate scales: re-rank inside the common subset.
        ra = ranks_desc(sa[both])
        rb = ranks_desc(sb[both])
        shift = (ra - rb).abs()
        top_a, top_b = set(top_k_index(sa)), set(top_k_index(sb))
        # Common-universe top-100: restrict both views to scored counties.
        top_a_c = set(top_k_index(sa.where(scored_mask)))
        top_b_c = set(top_k_index(sb.where(scored_mask)))
        out[f"{a}__vs__{b}"] = {
            "n_pairwise": int(both.sum()),
            "spearman_rho": round(float(rho), 4),
            "kendall_tau_b": round(float(tau), 4),
            "top100_overlap_natural_universes": len(top_a & top_b),
            "top100_jaccard_natural": round(
                len(top_a & top_b) / len(top_a | top_b), 4
            ),
            "top100_overlap_common_scored_universe": len(top_a_c & top_b_c),
            "median_abs_rank_shift_pairwise": float(shift.median()),
            "p90_abs_rank_shift_pairwise": float(shift.quantile(0.90)),
            "share_moving_more_than_500_ranks": round(float((shift > 500).mean()), 4),
            "max_abs_rank_shift": int(shift.max()),
        }
    return out


def ensure_coincidence_note(pairs: dict) -> None:
    """Persist the rho-coincidence note in the narrative companion.

    sensitivity_findings.md is hand-written narrative (this script only
    generates sensitivity.json and the chart), so the note is inserted
    or refreshed in place from the computed pairwise values; rerunning
    leaves an already-current note byte-identical.
    """
    buildings = pairs["eal_total__vs__buildings_only_eal"]
    composite = pairs["composite_score__vs__eal_total"]
    note = (
        f"**Coincidence note:** the buildings-only \u03c1 = "
        f"{buildings['spearman_rho']:.3f} in the table above and\n"
        f"the composite-score-vs-total-EAL \u03c1 = "
        f"{composite['spearman_rho']:.3f} in \u00a72 are two distinct\n"
        f"correlations \u2014 different variable pairs, on different universes "
        f"(n = {buildings['n_pairwise']:,}\n"
        f"vs n = {composite['n_pairwise']:,}) \u2014 that happen to round to "
        f"the same three decimals; at the\n"
        f"four-decimal precision recorded in `sensitivity.json` they are "
        f"{buildings['spearman_rho']:.4f}\n"
        f"(buildings-only) and {composite['spearman_rho']:.4f} "
        f"(composite vs EAL), so the identical display\n"
        f"value is a rounding coincidence, not a copied figure."
    )
    text = OUT_MD.read_text(encoding="utf-8")
    if note in text:
        return
    marker = "**Coincidence note:**"
    if marker in text:
        start = text.index(marker)
        end = text.index("\n\n", start)
        text = text[:start] + note + text[end:]
    else:
        anchor = "\nConcentration is likewise"
        assert anchor in text, "coincidence-note anchor missing in findings"
        text = text.replace(anchor, f"\n{note}\n{anchor}", 1)
    OUT_MD.write_text(text, encoding="utf-8")


def main() -> None:
    df = pd.read_csv(CSV, low_memory=False)
    assert len(df) == 3232, len(df)
    suf_mask = df["STCOFIPS"] == SUFFOLK_FIPS
    assert suf_mask.sum() == 1
    suf = df.index[suf_mask][0]
    scored = df["RISK_SCORE"].notna()

    # ---- Verification of FEMA's own accounting (the one NA-as-zero place) --
    hazard_prefixes = [c[:-5] for c in df.columns if c.endswith("_EALT")]
    assert len(hazard_prefixes) == 18
    hazard_sum = df[[f"{h}_EALT" for h in hazard_prefixes]].sum(axis=1, skipna=True)
    hazard_sum_max_diff = float((hazard_sum - df["EAL_VALT"]).abs().max())
    component_sum = df["EAL_VALB"] + df["EAL_VALPE"] + df["EAL_VALA"]
    component_max_diff = float((component_sum - df["EAL_VALT"]).abs().max())
    # Composite risk value = EAL x community risk factor (scored counties).
    crf_check = (df.loc[scored, "EAL_VALT"] * df.loc[scored, "CRF_VALUE"]
                 - df.loc[scored, "RISK_VALUE"]).abs()
    crf_rel_max = float((crf_check / df.loc[scored, "RISK_VALUE"]).max())
    implied_vsl = df.loc[df["EAL_VALP"] > 0, "EAL_VALPE"] / df.loc[df["EAL_VALP"] > 0, "EAL_VALP"]

    # ---- Derived views (all atlas-derived except the FEMA fields noted) ----
    # Estimand A: combined flood EAL defined for all 3,232 records.
    # Inland EAL is published for all 3,232; coastal EAL for 588
    # (500 scored + 88 territory, whose flood EAL is published; they lack
    # SOVI/RESL/RISK_SCORE only); 2,644 "Not Applicable" counties
    # contribute inland only (labelled structural absence, not imputed
    # missingness). No zero-filling call is used.
    assert df["IFLD_EALT"].notna().sum() == 3232
    assert df["CFLD_EALT"].notna().sum() == 588
    assert df.loc[scored, "CFLD_EALT"].notna().sum() == 500
    assert df.loc[~scored, "CFLD_EALT"].notna().sum() == 88
    assert (df["CFLD_RISKR"] == "Not Applicable").sum() == 2644
    flood_fema = df["IFLD_EALT"] + df["CFLD_EALT"].where(
        df["CFLD_RISKR"] != "Not Applicable", 0.0
    )
    assert flood_fema.notna().sum() == 3232
    # Secondary robustness only (never headline): scored universe.
    flood_scored_secondary = flood_fema.where(scored)
    flood_complete = (df["IFLD_EALT"] + df["CFLD_EALT"]).where(df["CFLD_EALT"].notna())

    def vsl_scenario(rate: float) -> pd.Series:
        # Buildings + agriculture + fatality-equivalents at an alternative rate.
        return df["EAL_VALB"] + df["EAL_VALA"] + df["EAL_VALP"] * rate

    views = {
        "composite_score": {
            "label": "Composite risk score (FEMA RISK_SCORE, national percentile)",
            "series": df["RISK_SCORE"],
        },
        "eal_total": {
            "label": "Total EAL, all hazards (FEMA EAL_VALT, $/yr)",
            "series": df["EAL_VALT"],
        },
        "eal_per_capita": {
            "label": "Total EAL per resident (EAL_VALT / POPULATION, $/person/yr)",
            "series": df["EAL_VALT"] / df["POPULATION"],
        },
        "eal_loss_rate_total": {
            "label": "Total EAL per $1B building value (EAL_VALT / BUILDVALUE)",
            "series": df["EAL_VALT"] / df["BUILDVALUE"] * 1e9,
        },
        "building_loss_rate": {
            "label": "Building EAL per $1B building value (EAL_VALB / BUILDVALUE)",
            "series": df["EAL_VALB"] / df["BUILDVALUE"] * 1e9,
        },
        "flood_eal_fema_consistent": {
            "label": ("Combined flood EAL (inland + coastal where "
                      "published; inland only where coastal is Not "
                      "Applicable), all 3,232 records ($/yr)"),
            "series": flood_fema,
        },
        "flood_eal_complete_case": {
            "label": "Flood EAL inland+coastal, complete-case only ($/yr)",
            "series": flood_complete,
        },
        "inland_flood_eal": {
            "label": "Inland flood EAL only (FEMA IFLD_EALT, $/yr)",
            "series": df["IFLD_EALT"],
        },
        "coastal_flood_eal": {
            "label": "Coastal flood EAL only (FEMA CFLD_EALT, $/yr)",
            "series": df["CFLD_EALT"],
        },
        "buildings_only_eal": {
            "label": "Buildings-only EAL (FEMA EAL_VALB, $/yr)",
            "series": df["EAL_VALB"],
        },
        "non_population_eal_vsl0": {
            "label": "EAL with population equivalence removed (VSL = $0)",
            "series": vsl_scenario(0),
        },
        "eal_vsl_half": {
            "label": "EAL at half the VSL ($6.85M per fatality-equivalent)",
            "series": vsl_scenario(VSL / 2),
        },
        "eal_vsl_double": {
            "label": "EAL at double the VSL ($27.4M per fatality-equivalent)",
            "series": vsl_scenario(VSL * 2),
        },
    }

    view_out = {}
    for name, v in views.items():
        view_out[name] = {"label": v["label"], **view_summary(df, v["series"])}

    pairs = pairwise(df, views, scored)

    # ---- (a) Composite vs EAL-only: what the community risk factor does ----
    comp_rank = ranks_desc(df["RISK_SCORE"].where(scored))
    eal_rank_scored = ranks_desc(df["EAL_VALT"].where(scored))
    gain = (eal_rank_scored - comp_rank).dropna()  # >0: composite ranks higher
    def county_label(i):
        return f"{df.loc[i, 'COUNTY']} County, {df.loc[i, 'STATEABBRV']}" \
            if df.loc[i, "COUNTYTYPE"] == "County" else \
            f"{df.loc[i, 'COUNTY']}, {df.loc[i, 'STATE']}"
    crf_block = {
        "identity": "RISK_VALUE = EAL_VALT x CRF_VALUE (verified, scored counties)",
        "max_relative_deviation": crf_rel_max,
        "crf_min": float(df.loc[scored, "CRF_VALUE"].min()),
        "crf_median": float(df.loc[scored, "CRF_VALUE"].median()),
        "crf_max": float(df.loc[scored, "CRF_VALUE"].max()),
        "suffolk_crf": float(df.loc[suf, "CRF_VALUE"]),
        "counties_ranked_higher_by_composite_than_eal": int((gain > 0).sum()),
        "counties_ranked_lower_by_composite_than_eal": int((gain < 0).sum()),
        "largest_composite_gains": [
            {"county": county_label(i), "eal_rank_scored": int(eal_rank_scored[i]),
             "composite_rank": int(comp_rank[i]), "gain": int(gain[i])}
            for i in gain.nlargest(5).index
        ],
        "largest_composite_losses": [
            {"county": county_label(i), "eal_rank_scored": int(eal_rank_scored[i]),
             "composite_rank": int(comp_rank[i]), "gain": int(gain[i])}
            for i in gain.nsmallest(5).index
        ],
    }

    # ---- (b) Flood scope ----------------------------------------------------
    flood_share = (flood_fema / df["EAL_VALT"]).where(flood_fema.notna())
    national = {
        "eal_total_usd": float(df["EAL_VALT"].sum()),
        "buildings_usd": float(df["EAL_VALB"].sum()),
        "population_equivalence_usd": float(df["EAL_VALPE"].sum()),
        "agriculture_usd": float(df["EAL_VALA"].sum()),
        "fatality_equivalents_per_year": float(df["EAL_VALP"].sum()),
        "inland_flood_usd_all_3232": float(df["IFLD_EALT"].sum()),
        "coastal_flood_usd_where_present_n588": float(
            df["CFLD_EALT"].sum(skipna=True)),
        # Headline combined flood (estimand A): all 3,232 records, with
        # its B/P/A split. Agriculture is inland-only (coastal flooding
        # models no agriculture component).
        "combined_flood_all_3232_usd": float(flood_fema.sum()),
        "combined_flood_share_of_total_eal_all_3232": float(
            flood_fema.sum() / df["EAL_VALT"].sum()),
        "combined_flood_buildings_usd": float(
            df["IFLD_EALB"].sum() + df["CFLD_EALB"].sum(skipna=True)),
        "combined_flood_population_equivalence_usd": float(
            df["IFLD_EALPE"].sum() + df["CFLD_EALPE"].sum(skipna=True)),
        "combined_flood_fatality_equivalents_per_year": float(
            df["IFLD_EALP"].sum() + df["CFLD_EALP"].sum(skipna=True)),
        "combined_flood_agriculture_inland_only_usd": float(
            df["IFLD_EALA"].sum()),
        "combined_flood_territory_88_usd": float(flood_fema[~scored].sum()),
        # Secondary robustness only (never headline): scored universe.
        # Inland and coastal components below are the same 3,144-county
        # universe, so they add to the combined total exactly.
        "eal_total_scored_3144_usd": float(df.loc[scored, "EAL_VALT"].sum()),
        "inland_flood_scored_3144_usd": float(
            df.loc[scored, "IFLD_EALT"].sum()),
        "coastal_flood_scored_3144_usd": float(
            df.loc[scored, "CFLD_EALT"].sum(skipna=True)),
        "combined_flood_scored_3144_usd_secondary": float(flood_scored_secondary.sum(skipna=True)),
        "combined_flood_share_of_scored_eal_secondary": float(
            flood_scored_secondary.sum(skipna=True)
            / df.loc[scored, "EAL_VALT"].sum()
        ),
        "inland_flood_share_of_scored_eal": float(
            df.loc[scored, "IFLD_EALT"].sum()
            / df.loc[scored, "EAL_VALT"].sum()),
        "inland_flood_buildings_usd": float(df["IFLD_EALB"].sum()),
        "inland_share_of_buildings_only_eal": float(
            df["IFLD_EALB"].sum() / df["EAL_VALB"].sum()),
        "inland_share_of_national_eal": float(df["IFLD_EALT"].sum() / df["EAL_VALT"].sum()),
        "top100_share_total_eal": float(
            df["EAL_VALT"].nlargest(TOP_K).sum() / df["EAL_VALT"].sum()),
        "top100_share_buildings_only": float(
            df["EAL_VALB"].nlargest(TOP_K).sum() / df["EAL_VALB"].sum()),
        "top100_share_flood_eal_all_3232": float(
            flood_fema.nlargest(TOP_K).sum() / flood_fema.sum()),
        "top100_share_vsl_double": float(
            views["eal_vsl_double"]["series"].nlargest(TOP_K).sum()
            / views["eal_vsl_double"]["series"].sum()),
        "top100_share_vsl0": float(
            views["non_population_eal_vsl0"]["series"].nlargest(TOP_K).sum()
            / views["non_population_eal_vsl0"]["series"].sum()),
    }
    flood_share_scored_secondary = (
        flood_scored_secondary / df["EAL_VALT"]).where(
        flood_scored_secondary.notna())
    flood_block = {
        "combined_flood_convention": (
            "Estimand A: combined flood EAL is defined for all 3,232 "
            "records. Inland-flood EAL is published for all 3,232; "
            "coastal-flood EAL is published for 588 counties (500 scored "
            "+ 88 territory); the 2,644 counties rated 'Not Applicable' "
            "for coastal flooding contribute inland only, labelled as "
            "such. The 88 territory counties lack SOVI/RESL/RISK_SCORE "
            "only; their flood EAL is published and included in ranking "
            "and totals. This atlas-derived sum excludes "
            "hurricane-attributed flood damage. (Sensitivity-only "
            "complete-case view: the 588 counties with a published "
            "coastal-flood EAL value.)"
        ),
        "suffolk_flood_share_of_own_eal": float(flood_share.loc[suf]),
        "suffolk_combined_flood_rank": int(ranks_desc(flood_fema).loc[suf]),
        "suffolk_combined_flood_rank_denominator_n": int(
            flood_fema.notna().sum()),
        "median_county_flood_share_all_3232": float(flood_share.median()),
        "counties_flood_share_ge_50pct_all_3232": int(
            (flood_share >= 0.5).sum()),
        "counties_flood_share_ge_25pct_all_3232": int(
            (flood_share >= 0.25).sum()),
        "n_flood_share_universe_all_records": int(flood_share.notna().sum()),
        "secondary_robustness_scored_universe": {
            "status": "SECONDARY robustness note only, never the headline",
            "definition": (
                "Same combined-flood quantity restricted to the 3,144 "
                "counties FEMA scores (composite RISK_SCORE present), "
                "for comparability with percentile statements."
            ),
            "suffolk_rank_scored_universe": int(
                ranks_desc(flood_scored_secondary).loc[suf]),
            "denominator_n_scored": int(
                flood_scored_secondary.notna().sum()),
            "combined_flood_scored_usd": float(
                flood_scored_secondary.sum(skipna=True)),
            "combined_flood_share_of_scored_eal": float(
                flood_scored_secondary.sum(skipna=True)
                / df.loc[scored, "EAL_VALT"].sum()),
            "median_county_flood_share_scored": float(
                flood_share_scored_secondary.median()),
        },
    }

    # ---- (c) VSL scenarios ---------------------------------------------------
    vsl_block = {}
    for name, rate in [("vsl_0", 0), ("vsl_half_6.85M", VSL / 2),
                       ("vsl_actual_13.7M", VSL), ("vsl_double_27.4M", VSL * 2)]:
        s = df["EAL_VALT"] if rate == VSL else vsl_scenario(rate)
        rho, _ = spearmanr(s, df["EAL_VALT"])
        vsl_block[name] = {
            "rate_usd_per_fatality_equivalent": rate,
            "national_total_usd": float(s.sum()),
            "suffolk_total_usd": float(s.loc[suf]),
            "suffolk_rank_of_3232": int(ranks_desc(s).loc[suf]),
            "spearman_vs_actual_total_eal": round(float(rho), 4),
            "top100_overlap_vs_actual": len(
                set(top_k_index(s)) & set(top_k_index(df["EAL_VALT"]))),
            # Flood share recomputed consistently: flood numerator also
            # contains population equivalence, so it moves with the rate.
            "suffolk_flood_share": float(
                (df.loc[suf, "IFLD_EALB"] + df.loc[suf, "IFLD_EALA"]
                 + df.loc[suf, "CFLD_EALB"]
                 + (df.loc[suf, "IFLD_EALP"] + df.loc[suf, "CFLD_EALP"]) * rate)
                / s.loc[suf]),
        }
    # Suffolk heat-wave composition (why the split matters), if fields exist.
    heat = {}
    if "HWAV_EALT" in df.columns:
        heat = {
            "suffolk_heat_eal_total_usd": float(df.loc[suf, "HWAV_EALT"]),
            "suffolk_heat_buildings_usd": float(df.loc[suf, "HWAV_EALB"]),
            "suffolk_heat_population_equivalence_usd": float(df.loc[suf, "HWAV_EALPE"]),
            "suffolk_heat_fatality_equivalents": float(df.loc[suf, "HWAV_EALP"]),
        }

    # ---- (d) Rating class vs percentile -------------------------------------
    order = ["Very Low", "Relatively Low", "Relatively Moderate",
             "Relatively High", "Very High"]
    rating_block = {"classes": {}}
    comp_ranks_all = ranks_desc(df["RISK_SCORE"])
    for cls in order:
        m = df["RISK_RATNG"] == cls
        rating_block["classes"][cls] = {
            "n": int(m.sum()),
            "score_min": float(df.loc[m, "RISK_SCORE"].min()),
            "score_max": float(df.loc[m, "RISK_SCORE"].max()),
            "composite_rank_best": int(comp_ranks_all[m].min()),
            "composite_rank_worst": int(comp_ranks_all[m].max()),
            "eal_median_usd": float(df.loc[m, "EAL_VALT"].median()),
            "eal_min_usd": float(df.loc[m, "EAL_VALT"].min()),
            "eal_max_usd": float(df.loc[m, "EAL_VALT"].max()),
            "eal_max_min_ratio": float(
                df.loc[m, "EAL_VALT"].max() / df.loc[m, "EAL_VALT"].min()),
            "share_of_national_eal": float(
                df.loc[m, "EAL_VALT"].sum() / df["EAL_VALT"].sum()),
        }
    rating_block["insufficient_data_n"] = int((df["RISK_RATNG"] == "Insufficient Data").sum())
    # No composite score, but EAL is published for these 88 counties.
    _ins = df["RISK_RATNG"] == "Insufficient Data"
    rating_block["insufficient_data_eal_median_usd"] = float(
        df.loc[_ins, "EAL_VALT"].median())
    rating_block["insufficient_data_share_of_national_eal"] = float(
        df.loc[_ins, "EAL_VALT"].sum() / df["EAL_VALT"].sum())
    rh = df["RISK_RATNG"] == "Relatively High"
    rating_block["suffolk"] = {
        "rating": str(df.loc[suf, "RISK_RATNG"]),
        "score": float(df.loc[suf, "RISK_SCORE"]),
        "rank_within_relatively_high_by_score": int(
            ranks_desc(df.loc[rh, "RISK_SCORE"]).loc[suf]),
        "n_relatively_high": int(rh.sum()),
        "counties_above_suffolk": int((df["RISK_SCORE"] > df.loc[suf, "RISK_SCORE"]).sum()),
        "score_points_below_very_high_floor": float(
            df.loc[df["RISK_RATNG"] == "Very High", "RISK_SCORE"].min()
            - df.loc[suf, "RISK_SCORE"]),
        "score_points_above_relatively_high_floor": float(
            df.loc[suf, "RISK_SCORE"] - df.loc[rh, "RISK_SCORE"].min()),
    }
    # Equal-quintile counterfactual: labels if bands were percentile fifths.
    quintile_edges = [0, 20, 40, 60, 80, 100]
    q = pd.cut(df.loc[scored, "RISK_SCORE"], quintile_edges, include_lowest=True)
    rating_block["equal_quintile_counterfactual_counts"] = [
        int(x) for x in q.value_counts().sort_index().tolist()
    ]
    rating_block["relatively_or_very_high_n"] = int(
        df["RISK_RATNG"].isin(["Relatively High", "Very High"]).sum())
    rating_block["top_quintile_n"] = int((df.loc[scored, "RISK_SCORE"] >= 80).sum())

    # ---- Small-denominator fragility of normalized views --------------------
    percap = views["eal_per_capita"]["series"]
    lossrate = views["eal_loss_rate_total"]["series"]
    small = {}
    for name, s, denom in [("per_capita", percap, df["POPULATION"]),
                           ("loss_rate", lossrate, df["BUILDVALUE"])]:
        top = top_k_index(s)
        small[name] = {
            "median_denominator_top100": float(denom.loc[top].median()),
            "median_denominator_all": float(denom.median()),
        }
    small["per_capita"]["top100_with_population_under_10000"] = int(
        (df.loc[top_k_index(percap), "POPULATION"] < 10_000).sum())
    small["per_capita"]["top100_with_population_under_50000"] = int(
        (df.loc[top_k_index(percap), "POPULATION"] < 50_000).sum())
    for floor in [10_000, 50_000, 100_000]:
        m = df["POPULATION"] >= floor
        s = percap.where(m)
        small[f"per_capita_population_ge_{floor}"] = {
            "n": int(m.sum()),
            "suffolk_rank": int(ranks_desc(s).loc[suf]),
            "top100_overlap_vs_unrestricted": len(
                set(top_k_index(s)) & set(top_k_index(percap))),
            "median_per_capita_usd": float(s.median()),
        }
    # Insufficient-Data territories inside normalized leaderboards.
    small["per_capita_top100_insufficient_data"] = int(
        (df.loc[top_k_index(percap), "RISK_RATNG"] == "Insufficient Data").sum())
    small["loss_rate_top100_insufficient_data"] = int(
        (df.loc[top_k_index(lossrate), "RISK_RATNG"] == "Insufficient Data").sum())
    small["building_loss_rate_top100_insufficient_data"] = int(
        (df.loc[top_k_index(views["building_loss_rate"]["series"]),
                "RISK_RATNG"] == "Insufficient Data").sum())

    # ---- Suffolk dossier across views ---------------------------------------
    suffolk = {
        "county": "Suffolk County, New York",
        "stcofips": SUFFOLK_FIPS,
        "population": int(df.loc[suf, "POPULATION"]),
        "building_value_usd": float(df.loc[suf, "BUILDVALUE"]),
        "rating": str(df.loc[suf, "RISK_RATNG"]),
        "sovi_score": float(df.loc[suf, "SOVI_SCORE"]),
        "resl_score": float(df.loc[suf, "RESL_SCORE"]),
        "crf_value": float(df.loc[suf, "CRF_VALUE"]),
        "eal_components_usd": {
            "buildings": float(df.loc[suf, "EAL_VALB"]),
            "population_equivalence": float(df.loc[suf, "EAL_VALPE"]),
            "agriculture": float(df.loc[suf, "EAL_VALA"]),
            "total": float(df.loc[suf, "EAL_VALT"]),
            "fatality_equivalents_per_year": float(df.loc[suf, "EAL_VALP"]),
        },
        "ranks_by_view": {
            name: {"rank": view_out[name]["suffolk_rank"],
                   "of_n": view_out[name]["n"],
                   "value": view_out[name]["suffolk_value"]}
            for name in views
        },
        "coastal_score_rank_of_500": int(
            ranks_desc(df["CFLD_RISKS"]).loc[suf]),
        "coastal_score_n": int(df["CFLD_RISKS"].notna().sum()),
        "inland_score_rank_of_3144": int(
            ranks_desc(df["IFLD_RISKS"]).loc[suf]),
        "inland_score": float(df.loc[suf, "IFLD_RISKS"]),
        "coastal_score": float(df.loc[suf, "CFLD_RISKS"]),
    }

    result = {
        "metadata": {
            "source": "FEMA National Risk Index v1.20 (December 2025), county table",
            "source_file": "data/NRI_Table_Counties.csv",
            "source_sha256": sha256(CSV),
            "rows": int(len(df)),
            "scored_counties": int(scored.sum()),
            "insufficient_data_counties": int((~scored).sum()),
            "generated_by": "analysis/sensitivity_analysis.py",
            "na_policy": (
                "Pairwise-complete; missing never ranked as zero. Combined "
                "flood (flood_eal_fema_consistent, estimand A) is defined "
                "for all 3,232 records: inland EAL published for all "
                "3,232, coastal EAL published for 588 (500 scored + 88 "
                "territory), and 2,644 coastal 'Not Applicable' counties "
                "contribute inland only, labelled. The 88 territory "
                "counties lack SOVI/RESL/RISK_SCORE only; their flood EAL "
                "is published and included. RISK_SPCTL unused."
            ),
            "rank_convention": "Descending, rank 1 = highest, ties = minimum rank.",
            "attribution": (
                "This product uses the Federal Emergency Management "
                "Agency's National Risk Index dataset API or downloadable "
                "datasets but is not endorsed by FEMA. The Federal "
                "Government or FEMA cannot vouch for the data or analyses "
                "derived from these data after the data have been "
                "retrieved from the Agency's website(s)."
            ),
            "verification": {
                "hazard_eal_sum_vs_eal_valt_max_abs_diff_usd": hazard_sum_max_diff,
                "component_sum_vs_eal_valt_max_abs_diff_usd": component_max_diff,
                "risk_value_identity_max_relative_deviation": crf_rel_max,
                "implied_vsl_median_usd": float(implied_vsl.median()),
            },
        },
        "views": view_out,
        "pairwise": pairs,
        "composite_vs_eal_community_risk_factor": crf_block,
        "national_totals": national,
        "flood_scope": flood_block,
        "vsl_scenarios": vsl_block,
        "suffolk_heat_wave_composition": heat,
        "rating_vs_percentile": rating_block,
        "small_denominator": small,
        "suffolk": suffolk,
    }
    OUT_JSON.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    ensure_coincidence_note(pairs)

    make_chart(df, views, suf)
    print(f"Wrote {OUT_JSON.relative_to(ROOT)} and {OUT_CHART.relative_to(ROOT)}")
    for name in views:
        v = view_out[name]
        print(f"{name:32s} n={v['n']:5d}  Suffolk rank "
              f"#{v['suffolk_rank']} of {v['n']}")
    for key in ["composite_score__vs__eal_total",
                "eal_total__vs__eal_per_capita",
                "eal_total__vs__eal_loss_rate_total",
                "eal_total__vs__flood_eal_fema_consistent",
                "eal_total__vs__buildings_only_eal"]:
        p = pairs[key]
        print(f"{key:55s} rho={p['spearman_rho']:+.3f} "
              f"top100 overlap (common)={p['top100_overlap_common_scored_universe']}")


def make_chart(df: pd.DataFrame, views: dict, suf) -> None:
    """Rank-vs-rank scatter on ONE stated universe: all 3,232 county
    records, matching the EAL rows of sensitivity_findings.md section 1
    (Suffolk total EAL #68, per resident #3,129, buildings-only #51, each
    of 3,232). EAL exists for all 3,232 records, including the 88
    Insufficient Data territory counties, which lack SOVI/RESL/RISK_SCORE
    only (their EAL, including flood EAL, is published) and are not
    plotted by score anywhere here. The right panel plots
    buildings-only EAL (EAL_VALB): it drops BOTH population equivalence
    and agriculture, unlike the population-equivalence-removed view
    (Suffolk #50 of 3,232) in findings section 4. Navy/teal, data only."""
    eal_rank = ranks_desc(df["EAL_VALT"])
    percap_rank = ranks_desc(views["eal_per_capita"]["series"])
    bldg_rank = ranks_desc(df["EAL_VALB"])
    assert int(eal_rank.notna().sum()) == 3232
    assert int(percap_rank.notna().sum()) == 3232
    assert int(bldg_rank.notna().sum()) == 3232
    rho_percap = spearmanr(df["EAL_VALT"], views["eal_per_capita"]["series"])[0]
    rho_bldg = spearmanr(df["EAL_VALT"], df["EAL_VALB"])[0]

    fig, axes = plt.subplots(1, 2, figsize=(16, 10.4), dpi=200)
    fig.patch.set_facecolor(NAVY)
    panels = [
        (axes[0], percap_rank,
         "Total EAL per resident rank (of 3,232)",
         "Total EAL vs total EAL per resident\n"
         f"normalization rewrites the ranking (Spearman \u03c1 = {rho_percap:.3f})"),
        (axes[1], bldg_rank,
         "Buildings-only EAL rank (of 3,232)",
         "Total EAL vs buildings-only EAL\n"
         "buildings only (drops population equivalence and agriculture);\n"
         f"ranks barely move (Spearman \u03c1 = {rho_bldg:.3f})"),
    ]
    for ax, y_rank, ylabel, title in panels:
        ax.set_facecolor(NAVY)
        m = eal_rank.notna() & y_rank.notna()
        ax.scatter(eal_rank[m], y_rank[m], s=7, c=TEAL, alpha=0.45,
                   edgecolors="none")
        ax.plot([1, 3232], [1, 3232], color=SLATE, lw=1, ls="--", alpha=0.8)
        ax.axvline(100, color=CYAN, lw=0.9, alpha=0.55)
        ax.axhline(100, color=CYAN, lw=0.9, alpha=0.55)
        ax.scatter([eal_rank.loc[suf]], [y_rank.loc[suf]], s=150,
                   facecolors="none", edgecolors=AMBER, linewidths=2.2, zorder=5)
        ax.annotate(
            f"Suffolk County, NY\n"
            f"total EAL #{int(eal_rank.loc[suf])} of 3,232;\n"
            f"this view #{int(y_rank.loc[suf]):,} of 3,232",
            xy=(eal_rank.loc[suf], y_rank.loc[suf]),
            xytext=(420, 2350) if y_rank is percap_rank else (900, 300),
            color="white", fontsize=12,
            arrowprops=dict(color=AMBER, lw=1.6, shrinkB=6,
                            arrowstyle="->", mutation_scale=16),
        )
        ax.set_xlim(0, 3300)
        ax.set_ylim(3300, 0)
        ax.set_xlabel("Total EAL rank of 3,232 (1 = highest modeled loss)",
                      color="white", fontsize=12)
        ax.set_ylabel(f"{ylabel} (1 = highest)", color="white", fontsize=12)
        ax.set_title(title, color="white", fontsize=15, loc="left", pad=12)
        ax.tick_params(colors=SLATE, labelsize=11)
        for spine in ax.spines.values():
            spine.set_color("#1e3a5f")
        ax.grid(color="#1e3a5f", lw=0.5, alpha=0.6)
    fig.suptitle(
        "Sensitivity: county rankings depend on the question asked",
        color="white", fontsize=21, x=0.045, ha="left", fontweight="bold",
    )
    fig.text(
        0.045, 0.018,
        "Universe: all 3,232 county records (EAL is published for every record; "
        "the 88 territory counties lack SOVI/RESL/RISK_SCORE only). "
        "Ranks match sensitivity_findings.md \u00a71.\n"
        "Combined flood EAL (inland + coastal where published; inland only "
        "where coastal is Not Applicable, n=2,644) is likewise defined for "
        "all 3,232 records; Suffolk ranks #33 of 3,232.\n"
        "Components: total EAL = buildings + agriculture + population equivalence "
        "(expected fatality-equivalents at $13.7M each); right panel is the "
        "buildings component only.\n"
        "Historical baseline, not a climate forecast: scores are built mainly from "
        "past hazard records and present-day exposure (FEMA National Risk Index, "
        "Dec 2025). They do not project future climate conditions.\n"
        "Dashed line = identical ranks; cyan lines = top 100. Atlas-derived ranks "
        "from FEMA National Risk Index v1.20 (December 2025).\n"
        "This product uses the Federal Emergency Management Agency's National Risk "
        "Index dataset API or downloadable datasets but is not endorsed by FEMA.\n"
        "The Federal Government or FEMA cannot vouch for the data or analyses "
        "derived from these data after the data have been retrieved from the "
        "Agency's website(s).",
        color=SLATE, fontsize=10, ha="left", va="bottom",
    )
    fig.tight_layout(rect=[0, 0.12, 1, 0.94])
    OUT_CHART.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_CHART, facecolor=NAVY)
    plt.close(fig)

if __name__ == "__main__":
    main()
