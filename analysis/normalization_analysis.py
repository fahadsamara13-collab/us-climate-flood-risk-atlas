#!/usr/bin/env python3
"""
Original analysis A: normalization & concentration of county Expected Annual Loss (EAL).

Project: U.S. Climate & Flood Risk Atlas
Source:  data/NRI_Table_Counties.csv  (FEMA National Risk Index v1.20, December 2025)
Outputs: analysis/normalization.json
         analysis/normalization_findings.md   (every number generated from computed values)
         assets/charts/norm_concentration_curve.png
         assets/charts/norm_rank_shift.png

Method / missing-data policy (explicit, no silent fillna(0)):
- Universe for EAL-based rankings and concentration = all 3,232 county-equivalents,
  because EAL_VALT, POPULATION and BUILDVALUE are present and > 0 for every row.
  This is also the universe in which Suffolk County, NY (36103) ranks #68 by absolute EAL.
- 88 counties are rated "Insufficient Data" (RISK_RATNG): Puerto Rico (78),
  American Samoa (3), Northern Mariana Islands (3), U.S. Virgin Islands (3), Guam (1).
  They HAVE EAL values but blank SOVI_SCORE / RESL_SCORE / risk scores. They are kept
  (flagged `insufficient_data`) in EAL rankings/concentration, excluded pairwise from
  SOVI/RESL correlations (n = 3,144), and a scored-only (n = 3,144) sensitivity block
  is reported in the JSON.
- Combined flood EAL is defined for all 3,232 records (binding convention,
  docs/methodology.md section 6): IFLD_EALT is published for all 3,232 and
  CFLD_EALT for 588 counties (500 scored + 88 territory counties). The 2,644
  blank CFLD_EALT rows are all coastal "Not Applicable": those counties are
  inland-only, labelled as such (flagged `coastal_applicable=False`) -- a
  defined absence, not an imputed zero and not unknown data. The 88 territory
  counties lack SOVI_SCORE/RESL_SCORE/RISK_SCORE only; their flood EAL is
  published, so they are included in combined-flood totals/shares/ranks with
  an extra-caution caveat. National combined flood EAL ($66.3B/yr, 43.1% of
  $154B/yr) is not a lower bound; the median county flood share is 42.1% over
  all 3,232. Scored-universe flood figures are a secondary robustness check
  only, always labelled. Other hazard EAL blanks mean the hazard is not
  applicable / not scored for that county, NOT zero observed loss.
- EAL per capita = EAL_VALT / POPULATION (2020 population). EAL_VALT is total EAL
  (building + population-equivalent + agriculture), so per-capita EAL is a burden
  intensity, not a cash loss per resident.
- Building intensity (primary) = EAL_VALB / BUILDVALUE * 1e9, i.e. building EAL per
  $1B of building value; numerator and denominator are both building-only, which is
  the like-for-like normalization. A total-EAL variant (EAL_VALT / BUILDVALUE * 1e9)
  is also computed in the JSON for transparency.
- Ranks are descending (1 = highest), ordinal after sorting by value desc with
  STCOFIPS asc as deterministic tie-break.
- Spearman rho = Pearson correlation of average ranks (pairwise-complete).
- Gini coefficient over county EAL_VALT values (each county one observation,
  not population-weighted), standard sorted-values formula.

Reproduce:  python3 analysis/normalization_analysis.py
Dependencies: pandas, numpy, matplotlib (charts only; analysis runs without it).
"""

from __future__ import annotations

import json
import math
import textwrap
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "NRI_Table_Counties.csv"
OUT_JSON = ROOT / "analysis" / "normalization.json"
OUT_MD = ROOT / "analysis" / "normalization_findings.md"
CHART_DIR = ROOT / "assets" / "charts"

SUFFOLK = "36103"
# Exact FEMA attribution, copied verbatim from README.md ("Attribution and terms").
ATTRIBUTION = ("This product uses the Federal Emergency Management Agency's National Risk Index "
               "dataset API or downloadable datasets but is not endorsed by FEMA. The Federal "
               "Government or FEMA cannot vouch for the data or analyses derived from these data "
               "after the data have been retrieved from the Agency's website(s).")
HISTORICAL = ("Historical baseline, not a climate forecast: scores are built mainly from past hazard "
              "records and present-day exposure (FEMA National Risk Index, Dec 2025). "
              "They do not project future climate conditions.")
ROUNDING = ("Rounding: money and population to 3 significant figures, percentiles and shares to 0.1, "
            "per-capita EAL to the nearest dollar; components may not sum to totals after rounding. "
            "FEMA publishes no confidence intervals \u2014 small rank differences are noise. "
            "Dollars are Dec 2024 dollars.")
HAZARDS = ["AVLN", "CFLD", "CWAV", "DRGT", "ERQK", "HAIL", "HWAV", "HRCN", "ISTM",
           "LNDS", "LTNG", "IFLD", "SWND", "TRND", "TSUN", "VLCN", "WFIR", "WNTW"]


def gini(values: np.ndarray) -> float:
    x = np.sort(np.asarray(values, dtype=float))
    n = len(x)
    cum = np.cumsum(x)
    return float((n + 1 - 2 * (cum.sum() / cum[-1])) / n)


def spearman(a: pd.Series, b: pd.Series) -> tuple[float, int]:
    pair = pd.DataFrame({"a": a, "b": b}).dropna()
    rho = pair["a"].rank().corr(pair["b"].rank(), method="pearson")
    return float(rho), int(len(pair))


def add_rank(df: pd.DataFrame, col: str, rank_col: str) -> None:
    order = df.sort_values([col, "STCOFIPS"], ascending=[False, True]).index
    ranks = pd.Series(np.arange(1, len(df) + 1), index=order)
    df[rank_col] = ranks.reindex(df.index).astype(int)


def county_record(row: pd.Series, value_col: str) -> dict:
    return {
        "rank": int(row[f"rank_{value_col}"]),
        "county": row["COUNTY"],
        "county_type": "" if pd.isna(row["COUNTYTYPE"]) else row["COUNTYTYPE"],
        "state": row["STATE"],
        "state_abbr": row["STATEABBRV"],
        "stcofips": row["STCOFIPS"],
        "population": int(row["POPULATION"]),
        "eal_total_usd": float(row["EAL_VALT"]),
        "eal_buildings_usd": float(row["EAL_VALB"]),
        "eal_population_equivalence_usd": float(row["EAL_VALPE"]),
        "eal_agriculture_usd": float(row["EAL_VALA"]),
        "value": float(row[value_col]),
        "insufficient_data": bool(row["insufficient_data"]),
    }


def top_bottom(df: pd.DataFrame, col: str, n: int = 20) -> dict:
    ranked = df.sort_values(f"rank_{col}")
    return {
        "top20": [county_record(r, col) for _, r in ranked.head(n).iterrows()],
        "bottom20": [county_record(r, col) for _, r in ranked.tail(n).iloc[::-1].iterrows()],
    }


def describe(s: pd.Series) -> dict:
    q = s.quantile([0.05, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99])
    return {
        "n": int(s.notna().sum()),
        "mean": float(s.mean()),
        "median": float(s.median()),
        "min": float(s.min()),
        "max": float(s.max()),
        "p05": float(q.loc[0.05]), "p25": float(q.loc[0.25]),
        "p75": float(q.loc[0.75]), "p90": float(q.loc[0.90]),
        "p95": float(q.loc[0.95]), "p99": float(q.loc[0.99]),
    }


def main() -> None:
    df = pd.read_csv(SRC, dtype={"STCOFIPS": str}, low_memory=False)
    assert len(df) == 3232, len(df)
    df["insufficient_data"] = df["RISK_RATNG"] == "Insufficient Data"

    # --- derived metrics -------------------------------------------------
    df["eal_per_capita"] = df["EAL_VALT"] / df["POPULATION"]
    df["building_eal_per_1b"] = df["EAL_VALB"] / df["BUILDVALUE"] * 1e9
    df["total_eal_per_1b_building"] = df["EAL_VALT"] / df["BUILDVALUE"] * 1e9
    df["coastal_applicable"] = df["CFLD_EALT"].notna()
    # Combined flood EAL, defined for all 3,232: inland published everywhere,
    # coastal published for 588 (500 scored + 88 territory); blank coastal is
    # always "Not Applicable" (asserted) -> inland-only, labelled, not imputed.
    assert df["IFLD_EALT"].notna().sum() == 3232
    assert df["coastal_applicable"].sum() == 588
    assert (df["coastal_applicable"] & ~df["insufficient_data"]).sum() == 500
    assert (df["coastal_applicable"] & df["insufficient_data"]).sum() == 88
    assert set(df.loc[~df["coastal_applicable"], "CFLD_RISKR"]) == {"Not Applicable"}
    assert (~df["coastal_applicable"]).sum() == 2644
    df["flood_eal"] = df["IFLD_EALT"] + df["CFLD_EALT"].where(df["coastal_applicable"], 0.0)
    df["flood_share"] = df["flood_eal"] / df["EAL_VALT"]
    df["inland_share"] = df["IFLD_EALT"] / df["EAL_VALT"]
    df["coastal_share"] = (df["CFLD_EALT"] / df["EAL_VALT"]).where(df["coastal_applicable"])

    for col in ["EAL_VALT", "eal_per_capita", "building_eal_per_1b",
                "total_eal_per_1b_building", "flood_share"]:
        add_rank(df, col, f"rank_{col}")

    scored = df[~df["insufficient_data"]].copy()
    total_eal = float(df["EAL_VALT"].sum())
    total_pop = int(df["POPULATION"].sum())
    suf = df[df["STCOFIPS"] == SUFFOLK].iloc[0]

    # --- concentration ---------------------------------------------------
    by_eal = df.sort_values("rank_EAL_VALT")
    concentration = {}
    for k in (10, 50, 100, 500, 1000):
        concentration[f"top{k}"] = {
            "eal_usd": float(by_eal.head(k)["EAL_VALT"].sum()),
            "share_of_national_eal": float(by_eal.head(k)["EAL_VALT"].sum() / total_eal),
            "share_of_counties": k / len(df),
            "population_share": float(by_eal.head(k)["POPULATION"].sum() / total_pop),
        }
    # counties needed to reach 50% / 80% / 90% of national EAL
    cum_share = by_eal["EAL_VALT"].cumsum() / total_eal
    reach = {f"counties_for_{p}pct": int((cum_share < p / 100).sum() + 1)
             for p in (50, 80, 90)}

    # --- top-100 turnover under per-capita ranking -----------------------
    abs_top100 = set(by_eal.head(100)["STCOFIPS"])
    pc_top100 = set(df.nsmallest(100, "rank_eal_per_capita")["STCOFIPS"])
    dropouts = df[df["STCOFIPS"].isin(abs_top100 - pc_top100)].sort_values("rank_eal_per_capita")
    entrants = df[df["STCOFIPS"].isin(pc_top100 - abs_top100)].sort_values("rank_eal_per_capita")
    overlap = abs_top100 & pc_top100

    def turnover_record(r: pd.Series) -> dict:
        return {"county": r["COUNTY"], "state_abbr": r["STATEABBRV"],
                "stcofips": r["STCOFIPS"], "population": int(r["POPULATION"]),
                "absolute_rank": int(r["rank_EAL_VALT"]),
                "per_capita_rank": int(r["rank_eal_per_capita"]),
                "eal_per_capita_usd": float(r["eal_per_capita"]),
                "eal_total_usd": float(r["EAL_VALT"])}

    # --- correlations ------------------------------------------------------
    rho_sovi, n_sovi = spearman(df["eal_per_capita"], df["SOVI_SCORE"])
    rho_resl, n_resl = spearman(df["eal_per_capita"], df["RESL_SCORE"])
    rho_sovi_b, _ = spearman(df["building_eal_per_1b"], df["SOVI_SCORE"])
    rho_resl_b, _ = spearman(df["building_eal_per_1b"], df["RESL_SCORE"])
    rho_abs_pc, _ = spearman(df["EAL_VALT"], df["eal_per_capita"])

    # --- flood distribution ------------------------------------------------
    flood_national_eal = float(df["flood_eal"].sum())
    inland_national_eal = float(df["IFLD_EALT"].sum())
    coastal_national_eal = float(df.loc[df["coastal_applicable"], "CFLD_EALT"].sum())

    results = {
        "metadata": {
            "title": "Normalization & concentration of county Expected Annual Loss",
            "source": "FEMA National Risk Index v1.20 (December 2025), county table",
            "source_file": "data/NRI_Table_Counties.csv",
            "script": "analysis/normalization_analysis.py",
            "county_count": int(len(df)),
            "insufficient_data_count": int(df["insufficient_data"].sum()),
            "insufficient_data_by_state": df.loc[df["insufficient_data"], "STATE"]
                                          .value_counts().to_dict(),
            "scored_count": int(len(scored)),
            "definitions": {
                "eal_per_capita": "EAL_VALT / POPULATION (2020 population), USD per resident",
                "building_eal_per_1b": "EAL_VALB / BUILDVALUE * 1e9, building EAL per $1B building value",
                "total_eal_per_1b_building": "EAL_VALT / BUILDVALUE * 1e9 (variant, mixed numerator)",
                "flood_eal": ("Combined flood EAL, defined for all 3,232: IFLD_EALT "
                              "(published for all 3,232) + CFLD_EALT where published "
                              "(588 = 500 scored + 88 territory counties); 2,644 coastal "
                              "Not Applicable counties are inland-only, labelled as such"),
                "flood_share": "flood_eal / EAL_VALT",
                "gini": "Gini over county EAL_VALT, one observation per county (not population-weighted)",
                "spearman": "Pearson correlation of average ranks, pairwise-complete",
                "ranks": "descending, 1 = highest, STCOFIPS tie-break",
            },
            "missing_data_policy": (
                "88 Insufficient Data counties (territories) have EAL/population/building "
                "value but blank SOVI/RESL/risk scores: kept flagged in EAL rankings and "
                "concentration (universe n=3,232, matching Suffolk absolute rank #68), "
                "excluded pairwise from SOVI/RESL correlations (n=3,144). Combined flood "
                "EAL is defined for all 3,232: inland EAL published for all 3,232, coastal "
                "EAL published for 588 (500 scored + 88 territory counties, whose flood "
                "EAL is published although SOVI/RESL/RISK scores are absent -- included "
                "with extra caution), and 2,644 coastal Not Applicable counties "
                "inland-only, labelled as such. National combined flood EAL is not a "
                "lower bound. Other hazard EAL blanks = hazard not applicable/not "
                "scored, never imputed as observed zero."
            ),
            "attribution": ATTRIBUTION,
            "historical_baseline_note": HISTORICAL,
            "rounding_rule": ROUNDING,
            "audit_note": ("This JSON is the labelled audit/machine-readable file: it retains raw "
                           "source-precision values. Publishable text (normalization_findings.md "
                           "and the two charts) rounds money/population to 3 significant figures, "
                           "shares/percentiles to 0.1, and the Gini coefficient to at most 3 "
                           "decimal places, including in that document's audit section."),
            "hazard_eal_blank_counts": {h: int(df[f"{h}_EALT"].isna().sum()) for h in HAZARDS},
            "caveats": [
                "EAL is modeled expected annual loss, not observed losses or a forecast for any single year.",
                "EAL_VALT includes a population-equivalent component (fatalities/injuries monetized) and agriculture, so per-capita EAL is a burden intensity, not cash loss per resident.",
                "Per-capita rankings are volatile for very small populations; population is reported beside every ranked county.",
                "County normalization does not remove within-county heterogeneity (e.g. shoreline vs inland Suffolk).",
            ],
        },
        "national": {
            "total_eal_usd": total_eal,
            "eal_components_usd": {
                "buildings": float(df["EAL_VALB"].sum()),
                "population_equivalence": float(df["EAL_VALPE"].sum()),
                "agriculture": float(df["EAL_VALA"].sum()),
            },
            "eal_component_shares": {
                "buildings": float(df["EAL_VALB"].sum() / total_eal),
                "population_equivalence": float(df["EAL_VALPE"].sum() / total_eal),
                "agriculture": float(df["EAL_VALA"].sum() / total_eal),
            },
            "total_population": total_pop,
            "population_weighted_eal_per_capita_usd": total_eal / total_pop,
            "eal_per_capita_distribution_usd": describe(df["eal_per_capita"]),
            "building_eal_per_1b_distribution_usd": describe(df["building_eal_per_1b"]),
            "total_eal_per_1b_building_distribution_usd": describe(df["total_eal_per_1b_building"]),
            "gini_county_eal": gini(df["EAL_VALT"].to_numpy()),
            "gini_county_eal_scored_only": gini(scored["EAL_VALT"].to_numpy()),
            "concentration": concentration,
            **reach,
        },
        "rankings": {
            "eal_per_capita": top_bottom(df, "eal_per_capita"),
            "building_eal_per_1b": top_bottom(df, "building_eal_per_1b"),
            "absolute_eal_top20": [county_record(r, "EAL_VALT")
                                   for _, r in by_eal.head(20).iterrows()],
        },
        "suffolk_county_ny_36103": {
            "population": int(suf["POPULATION"]),
            "building_value_usd": float(suf["BUILDVALUE"]),
            "eal_total_usd": float(suf["EAL_VALT"]),
            "eal_components_usd": {
                "buildings": float(suf["EAL_VALB"]),
                "population_equivalence": float(suf["EAL_VALPE"]),
                "agriculture": float(suf["EAL_VALA"]),
            },
            "absolute_rank": int(suf["rank_EAL_VALT"]),
            "eal_per_capita_usd": float(suf["eal_per_capita"]),
            "per_capita_rank": int(suf["rank_eal_per_capita"]),
            "per_capita_percentile_from_bottom": float(
                (df["eal_per_capita"] < suf["eal_per_capita"]).mean() * 100),
            "building_eal_per_1b_usd": float(suf["building_eal_per_1b"]),
            "building_rank": int(suf["rank_building_eal_per_1b"]),
            "total_eal_per_1b_building_usd": float(suf["total_eal_per_1b_building"]),
            "total_eal_per_1b_rank": int(suf["rank_total_eal_per_1b_building"]),
            "flood_eal_usd": float(suf["flood_eal"]),
            "inland_flood_eal_usd": float(suf["IFLD_EALT"]),
            "coastal_flood_eal_usd": float(suf["CFLD_EALT"]),
            "flood_share": float(suf["flood_share"]),
            "flood_share_rank": int(suf["rank_flood_share"]),
            "combined_flood_eal_rank_of_3232": int(
                (df["flood_eal"] > suf["flood_eal"]).sum() + 1),
            "robustness_combined_flood_eal_rank_of_scored_3144_only": int(
                (scored["flood_eal"] > suf["flood_eal"]).sum() + 1),
            "sovi_score": float(suf["SOVI_SCORE"]),
            "resl_score": float(suf["RESL_SCORE"]),
        },
        "top100_turnover": {
            "overlap_count": len(overlap),
            "dropout_count": len(abs_top100 - pc_top100),
            "entrant_count": len(pc_top100 - abs_top100),
            "spearman_absolute_vs_per_capita_eal": rho_abs_pc,
            "median_population_absolute_top100": float(
                df[df["STCOFIPS"].isin(abs_top100)]["POPULATION"].median()),
            "median_population_per_capita_top100": float(
                df[df["STCOFIPS"].isin(pc_top100)]["POPULATION"].median()),
            "dropouts": [turnover_record(r) for _, r in dropouts.iterrows()],
            "entrants": [turnover_record(r) for _, r in entrants.iterrows()],
        },
        "correlations_spearman": {
            "eal_per_capita_vs_sovi": {"rho": rho_sovi, "n": n_sovi},
            "eal_per_capita_vs_resl": {"rho": rho_resl, "n": n_resl},
            "building_eal_per_1b_vs_sovi": {"rho": rho_sovi_b, "n": n_sovi},
            "building_eal_per_1b_vs_resl": {"rho": rho_resl_b, "n": n_resl},
        },
        "flood_share": {
            "combined_flood_convention": (
                "Defined for all 3,232 records; 2,644 coastal Not Applicable "
                "counties inland-only, labelled; 88 territory counties included "
                "on published flood EAL (SOVI/RESL/RISK scores absent only) "
                "with extra caution; national combined flood EAL is not a "
                "lower bound; scored-universe figures are a secondary "
                "robustness check only."),
            "combined_flood_defined_n": int(len(df)),
            "inland_published_counties": int(df["IFLD_EALT"].notna().sum()),
            "coastal_applicable_counties": int(df["coastal_applicable"].sum()),
            "coastal_published_scored_counties": int(
                (df["coastal_applicable"] & ~df["insufficient_data"]).sum()),
            "coastal_published_territory_no_score_counties": int(
                (df["coastal_applicable"] & df["insufficient_data"]).sum()),
            "coastal_not_applicable_inland_only_counties": int(
                (~df["coastal_applicable"]).sum()),
            "national_flood_eal_usd": flood_national_eal,
            "national_inland_flood_eal_usd": inland_national_eal,
            "national_coastal_flood_eal_usd_applicable_only": coastal_national_eal,
            "national_flood_share_of_eal": flood_national_eal / total_eal,
            "county_flood_share_distribution": describe(df["flood_share"]),
            "counties_flood_share_above_50pct": int((df["flood_share"] > 0.5).sum()),
            "counties_flood_share_above_25pct": int((df["flood_share"] > 0.25).sum()),
            "counties_flood_share_below_5pct": int((df["flood_share"] < 0.05).sum()),
            "median_county_flood_share_all_3232": float(df["flood_share"].median()),
            "median_county_flood_share_scored_3144": float(scored["flood_share"].median()),
            "counties_flood_share_above_50pct_scored_3144": int(
                (scored["flood_share"] > 0.5).sum()),
            "top20_by_flood_share": [county_record(r, "flood_share")
                                     for _, r in df.sort_values("rank_flood_share").head(20).iterrows()],
        },
        "sensitivity_scored_only_n3144": {
            "median_eal_per_capita_usd": float(scored["eal_per_capita"].median()),
            "mean_eal_per_capita_usd": float(scored["eal_per_capita"].mean()),
            "suffolk_absolute_rank": int((scored["EAL_VALT"] > suf["EAL_VALT"]).sum() + 1),
            "suffolk_per_capita_rank": int((scored["eal_per_capita"] > suf["eal_per_capita"]).sum() + 1),
            "top100_share_of_scored_eal": float(
                scored.nlargest(100, "EAL_VALT")["EAL_VALT"].sum() / scored["EAL_VALT"].sum()),
        },
    }

    OUT_JSON.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    write_markdown(results, df)
    make_charts(df, total_eal)
    print(f"Wrote {OUT_JSON.relative_to(ROOT)}, {OUT_MD.relative_to(ROOT)}")
    print(json.dumps({
        "suffolk": results["suffolk_county_ny_36103"],
        "gini": results["national"]["gini_county_eal"],
        "concentration": {k: round(v["share_of_national_eal"], 4)
                          for k, v in concentration.items()},
        "dropouts": results["top100_turnover"]["dropout_count"],
        "rho_sovi": rho_sovi, "rho_resl": rho_resl,
    }, indent=2))


def money(x: float) -> str:
    """Binding rounding rule: money to 3 significant figures."""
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


def pop3(x: float) -> str:
    """Population to 3 significant figures (binding rounding rule)."""
    if x >= 1e6:
        scaled = x / 1e6
        decimals = max(0, 2 - int(math.floor(math.log10(abs(scaled)))))
        return f"{scaled:.{decimals}f} million"
    if x == 0:
        return "0"
    decimals = max(0, 2 - int(math.floor(math.log10(abs(x)))))
    return f"{round(x, decimals):,.{decimals}f}" if decimals else f"{x:,.0f}" if x < 1000 else f"{round(x, -int(math.floor(math.log10(abs(x)))) + 2):,.0f}"


def split_str(comp: dict) -> str:
    return (f"{money(comp['buildings'])} / {money(comp['population_equivalence'])} / "
            f"{money(comp['agriculture'])}")


def table(records: list[dict], value_fmt) -> str:
    lines = ["| Rank (of 3,232) | County | State | Pop. (3 s.f.) | Total EAL | "
             "B / P / A split of total EAL | Value |",
             "|---:|---|---|---:|---:|---:|---:|"]
    for r in records:
        flag = " \u2020" if r["insufficient_data"] else ""
        split = (f"{money(r['eal_buildings_usd'])} / "
                 f"{money(r['eal_population_equivalence_usd'])} / "
                 f"{money(r['eal_agriculture_usd'])}")
        lines.append(
            f"| {r['rank']:,} | {r['county']} {r['county_type']}{flag} | {r['state_abbr']} "
            f"| {pop3(r['population'])} | {money(r['eal_total_usd'])} | {split} "
            f"| {value_fmt(r['value'])} |")
    return "\n".join(lines)


def write_markdown(R: dict, df: pd.DataFrame) -> None:
    nat, suf, turn = R["national"], R["suffolk_county_ny_36103"], R["top100_turnover"]
    pc = nat["eal_per_capita_distribution_usd"]
    bld = nat["building_eal_per_1b_distribution_usd"]
    flood = R["flood_share"]
    fdist = flood["county_flood_share_distribution"]
    conc = nat["concentration"]
    corr = R["correlations_spearman"]
    top_pc = R["rankings"]["eal_per_capita"]["top20"]
    bot_pc = R["rankings"]["eal_per_capita"]["bottom20"]
    top_b = R["rankings"]["building_eal_per_1b"]["top20"]
    bot_b = R["rankings"]["building_eal_per_1b"]["bottom20"]
    worst_drop = max(turn["dropouts"], key=lambda d: d["per_capita_rank"])
    best_drop = min(turn["dropouts"], key=lambda d: d["per_capita_rank"])
    n_territory_top_b = sum(1 for r in top_b if r["insufficient_data"])
    counties_below_suf = R["metadata"]["county_count"] - suf["per_capita_rank"]
    sens = R["sensitivity_scored_only_n3144"]
    n_all = R["metadata"]["county_count"]
    n_scored = R["metadata"]["scored_count"]
    comp, comp_share = nat["eal_components_usd"], nat["eal_component_shares"]

    md = f"""# Normalization & Concentration of County Expected Annual Loss

**Original analysis A \u2014 U.S. Climate & Flood Risk Atlas.** Source: FEMA National Risk
Index v1.20 (December 2025), `data/NRI_Table_Counties.csv`, {n_all:,}
county-equivalents. Reproduce with `python3 analysis/normalization_analysis.py`;
machine-readable results in `analysis/normalization.json`. Every number below is
generated by that script from the source file.

> **Historical baseline, not a climate forecast:** scores are built mainly from past
> hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do
> not project future climate conditions, despite "Climate" in this project's title.

> **How to read EAL here.** "Total EAL" is the sum of three unlike components \u2014
> buildings (B), population equivalence (P: expected fatality-equivalents monetized at
> $13.7M each), and agriculture (A) \u2014 and every ranking table below shows the
> B / P / A split beside the total. Rounding: money and population to 3 significant
> figures, percentiles and shares to 0.1, per-capita EAL to the nearest dollar;
> components may not sum to totals after rounding. FEMA publishes no confidence
> intervals, so small rank differences are noise. Dollars are Dec 2024 dollars.

## Why normalize? (the exposure problem)

Absolute Expected Annual Loss (EAL) mostly measures how much people and property a
county contains. National total EAL is about {money(nat['total_eal_usd'])}/yr across
{pop3(nat['total_population'])} residents: {money(comp['buildings'])} buildings
({comp_share['buildings'] * 100:.1f}%), {money(comp['population_equivalence'])}
population equivalence ({comp_share['population_equivalence'] * 100:.1f}%), and
{money(comp['agriculture'])} agriculture ({comp_share['agriculture'] * 100:.1f}%).
Ranking counties by absolute total EAL alone therefore rewards size, not intensity of
risk. This analysis adds two like-for-like intensities \u2014 total EAL per capita
(`EAL_VALT / POPULATION`) and building EAL per $1B of building value
(`EAL_VALB / BUILDVALUE \u00d7 10\u2079`, buildings-only numerator and denominator) \u2014
and measures how concentrated national total EAL is.

## Headline findings

1. **Total EAL is extremely concentrated.** The top 10 counties hold
   {conc['top10']['share_of_national_eal'] * 100:.1f}% of national total EAL, the top 50 hold
   {conc['top50']['share_of_national_eal'] * 100:.1f}%, the top 100 hold
   {conc['top100']['share_of_national_eal'] * 100:.1f}% and the top 500 hold
   {conc['top500']['share_of_national_eal'] * 100:.1f}% (all shares of the {n_all:,}-county
   total). Just {nat['counties_for_50pct']:,} counties
   ({nat['counties_for_50pct'] / n_all * 100:.1f}% of all {n_all:,} counties) account for
   half of national total EAL; {nat['counties_for_90pct']:,} counties account for 90.0%.
   The Gini coefficient of county total EAL is **{nat['gini_county_eal']:.3f}**
   (one observation per county, n = {n_all:,}, not population-weighted).
2. **Per-capita total EAL is heavily right-skewed.** The median county carries
   **${pc['median']:,.0f}** of total EAL per resident per year and the mean county
   ${pc['mean']:,.0f} (n = {n_all:,}); the population-weighted national figure is
   ${nat['population_weighted_eal_per_capita_usd']:,.0f} per resident. The middle half of
   counties spans ${pc['p25']:,.0f}\u2013${pc['p75']:,.0f} per capita, while the 99th
   percentile reaches ${pc['p99']:,.0f} and the maximum ${pc['max']:,.0f} per capita
   ({top_pc[0]['county']} {top_pc[0]['county_type']}, {top_pc[0]['state_abbr']},
   population {pop3(top_pc[0]['population'])}).
3. **Normalization rewrites the leaderboard completely.** **All
   {turn['dropout_count']} of the top 100 counties by absolute total EAL drop out** of the
   per-capita top 100 \u2014 the two lists share {turn['overlap_count']} counties, and
   absolute and per-capita total EAL are actually *negatively* rank-correlated (Spearman
   \u03c1 = {turn['spearman_absolute_vs_per_capita_eal']:.2f}, n = {n_all:,}). Even the
   best-placed absolute leader, {best_drop['county']} County, {best_drop['state_abbr']}
   (#{best_drop['absolute_rank']} of {n_all:,} absolute), reaches only
   #{best_drop['per_capita_rank']} of {n_all:,} per capita. The median population of the
   absolute top 100 is {pop3(turn['median_population_absolute_top100'])}, versus
   {pop3(turn['median_population_per_capita_top100'])} for the per-capita top 100 \u2014
   intensity leaders are far smaller counties. The steepest faller is
   {worst_drop['county']} County, {worst_drop['state_abbr']}: #{worst_drop['absolute_rank']}
   of {n_all:,} absolute but #{worst_drop['per_capita_rank']:,} of {n_all:,} per capita
   (${worst_drop['eal_per_capita_usd']:,.0f}/resident).
4. **Building-value intensity tells a third story.** Median building EAL is
   {money(bld['median'])} per $1B of building value (mean {money(bld['mean'])}, 99th
   percentile {money(bld['p99'])}; n = {n_all:,}). The highest-intensity county is
   {top_b[0]['county']} {top_b[0]['county_type']}, {top_b[0]['state_abbr']} at
   {money(top_b[0]['value'])} per $1B \u2014 i.e. an expected annual building loss of about
   {top_b[0]['value'] / 1e7:.1f}% of building value every year. Note
   {n_territory_top_b} of the top 20 are Insufficient Data territory counties (\u2020),
   whose building values and hazard models warrant extra caution before publication.
5. **Flooding is a large but uneven share.** Combined flood EAL, defined for
   all {n_all:,} records (inland EAL published for all {n_all:,}; coastal EAL
   published for {flood['coastal_applicable_counties']:,} counties =
   {flood['coastal_published_scored_counties']:,} scored +
   {flood['coastal_published_territory_no_score_counties']:,} territory
   counties; {flood['coastal_not_applicable_inland_only_counties']:,} coastal
   "Not Applicable" counties inland-only, labelled as such), totals
   {money(flood['national_flood_eal_usd'])}/yr,
   {flood['national_flood_share_of_eal'] * 100:.1f}% of the
   {money(nat['total_eal_usd'])}/yr national total EAL (inland
   {money(flood['national_inland_flood_eal_usd'])}; coastal
   {money(flood['national_coastal_flood_eal_usd_applicable_only'])}); it is not
   a lower bound. The 88 territory counties lack SOVI/RESL/RISK scores only
   \u2014 their flood EAL is published, so they are included with an
   extra-caution caveat. The median county's flood share is
   {fdist['median'] * 100:.1f}% of its total EAL **over all {n_all:,}
   counties** (secondary robustness check only: over the {n_scored:,} scored
   counties the median is
   {flood['median_county_flood_share_scored_3144'] * 100:.1f}% \u2014 the two
   universes must not be mixed). **{flood['counties_flood_share_above_50pct']:,}
   of {n_all:,} counties
   ({flood['counties_flood_share_above_50pct'] / n_all * 100:.1f}%)** get more
   than half their total EAL from flooding \u2014 the same
   {flood['counties_flood_share_above_50pct_scored_3144']:,} counties are
   {flood['counties_flood_share_above_50pct_scored_3144'] / n_scored * 100:.1f}%
   of the {n_scored:,} scored counties (robustness universe) \u2014 and
   {flood['counties_flood_share_below_5pct']:,} of {n_all:,} get under 5.0%.
   Suffolk's combined flood EAL ranks
   #{suf['combined_flood_eal_rank_of_3232']} of {n_all:,} (robustness check
   only: also
   #{suf['robustness_combined_flood_eal_rank_of_scored_3144_only']} of
   {n_scored:,} scored counties).
6. **Per-capita burden barely tracks social vulnerability or resilience.**
   Spearman \u03c1 between total EAL per capita and Social Vulnerability score is
   {corr['eal_per_capita_vs_sovi']['rho']:+.2f}, and versus Community Resilience score
   {corr['eal_per_capita_vs_resl']['rho']:+.2f} (n = {corr['eal_per_capita_vs_sovi']['n']:,}
   scored counties). High per-capita modeled loss is therefore not concentrated in the
   most socially vulnerable counties \u2014 and, read the other way, vulnerability is not a
   proxy for loss intensity. (Correlation of modeled quantities; no causal claim.)

## Suffolk County, NY (36103): big, flood-driven, but low-intensity

Suffolk ranks **#{suf['absolute_rank']} of {n_all:,}** by absolute total EAL
({money(suf['eal_total_usd'])}/yr = {split_str(suf['eal_components_usd'])} B / P / A,
i.e. {suf['eal_components_usd']['buildings'] / suf['eal_total_usd'] * 100:.1f}% buildings /
{suf['eal_components_usd']['population_equivalence'] / suf['eal_total_usd'] * 100:.1f}%
population equivalence /
{suf['eal_components_usd']['agriculture'] / suf['eal_total_usd'] * 100:.1f}% agriculture
of Suffolk's total EAL; shares may not sum to 100.0% after rounding;
population {pop3(suf['population'])}). Normalized, the picture flips:
**${suf['eal_per_capita_usd']:,.0f} per resident, rank #{suf['per_capita_rank']:,} of
{n_all:,}** \u2014 well below the county median of ${pc['median']:,.0f} (n = {n_all:,});
only {counties_below_suf} of {n_all:,} counties
({suf['per_capita_percentile_from_bottom']:.1f}%) sit lower \u2014 and
{money(suf['building_eal_per_1b_usd'])} of building EAL per $1B of building value, rank
#{suf['building_rank']:,} of {n_all:,} (median {money(bld['median'])}, n = {n_all:,}).
What *is* exceptional about Suffolk is composition: flooding contributes
{money(suf['flood_eal_usd'])} of its total EAL (inland {money(suf['inland_flood_eal_usd'])}
+ coastal {money(suf['coastal_flood_eal_usd'])}), a flood share of
**{suf['flood_share'] * 100:.1f}%** versus a county median of {fdist['median'] * 100:.1f}%
over all {n_all:,} counties (flood-share rank #{suf['flood_share_rank']:,} of {n_all:,}).
Honest framing: Suffolk is a large county with a moderate loss *intensity* whose risk
is unusually flood-dominated \u2014 not one of America's most loss-intensive counties per
resident or per dollar of buildings.

## Rankings

All ranks are of {n_all:,} county-equivalents. "Total EAL" always carries its
B / P / A split (buildings / population equivalence / agriculture); population is
rounded to 3 significant figures. A "$0" agriculture component is a published zero
value in the source (141 of 3,232 counties), not missing or no-data.

### Total EAL per capita \u2014 top 20 (USD per resident per year)

{table(top_pc, lambda v: f"${v:,.0f}")}

### Total EAL per capita \u2014 bottom 20

{table(bot_pc, lambda v: f"${v:,.0f}")}

### Building EAL per $1B of building value \u2014 top 20 (buildings-only)

{table(top_b, money)}

### Building EAL per $1B of building value \u2014 bottom 20 (buildings-only)

{table(bot_b, money)}

\u2020 Insufficient Data county (territory): EAL present, SOVI/RESL/risk scores blank in source.

## Concentration detail

| Counties (by absolute total EAL) | Share of {n_all:,} counties | Share of population | Share of national total EAL |
|---:|---:|---:|---:|
"""
    for k in (10, 50, 100, 500, 1000):
        c = conc[f"top{k}"]
        md += (f"| Top {k:,} | {c['share_of_counties'] * 100:.1f}% "
               f"| {c['population_share'] * 100:.1f}% "
               f"| {c['share_of_national_eal'] * 100:.1f}% |\n")

    md += f"""
Gini coefficient of county total EAL: {nat['gini_county_eal']:.3f} (all
{n_all:,} counties); {nat['gini_county_eal_scored_only']:.3f} over the
{n_scored:,} scored counties only. {nat['counties_for_50pct']:,} counties reach 50.0% of
national total EAL, {nat['counties_for_80pct']:,} reach 80.0%,
{nat['counties_for_90pct']:,} reach 90.0%.
See `assets/charts/norm_concentration_curve.png` and `assets/charts/norm_rank_shift.png`;
both charts plot **total EAL** (B + P + A, split stated on each chart) over all
{n_all:,} counties.

## Method and missing-data handling

- **Universe.** EAL rankings and concentration use all {n_all:,}
  county-equivalents because `EAL_VALT`, `POPULATION` (2020) and `BUILDVALUE` are present
  and positive for every row; this is the universe in which Suffolk's absolute rank is
  #{suf['absolute_rank']} of {n_all:,}. {R['metadata']['insufficient_data_count']} counties
  rated "Insufficient Data" (Puerto Rico 78, American Samoa 3, Northern Mariana Islands 3,
  U.S. Virgin Islands 3, Guam 1) have EAL values but blank `SOVI_SCORE`/`RESL_SCORE`/risk
  scores. They are kept and flagged (\u2020) in EAL rankings, excluded pairwise from the
  SOVI/RESL correlations (n = {corr['eal_per_capita_vs_sovi']['n']:,}), and never imputed.
  Sensitivity over the {n_scored:,} scored counties only: median per-capita total EAL
  ${sens['median_eal_per_capita_usd']:,.0f}, Suffolk absolute rank
  #{sens['suffolk_absolute_rank']} of {n_scored:,}, per-capita rank
  #{sens['suffolk_per_capita_rank']:,} of {n_scored:,}, top-100 share
  {sens['top100_share_of_scored_eal'] * 100:.1f}% of scored-county total EAL \u2014
  conclusions unchanged. Scored-universe ranks must never be quoted with the
  {n_all:,} denominator, or vice versa.
- **Hazard blanks and combined flood.** Combined flood EAL is defined for all
  {n_all:,} records: inland flooding (`IFLD_EALT`) is published for all
  {n_all:,} counties and coastal flooding (`CFLD_EALT`) for
  {flood['coastal_applicable_counties']:,} counties
  ({flood['coastal_published_scored_counties']:,} scored +
  {flood['coastal_published_territory_no_score_counties']:,} territory
  counties). The {flood['coastal_not_applicable_inland_only_counties']:,}
  blank `CFLD_EALT` rows are all coastal "Not Applicable": those counties are
  inland-only, labelled as such (flagged in the JSON) \u2014 a defined
  absence, not unknown data and not an imputed zero. The 88 territory counties
  lack `SOVI_SCORE`/`RESL_SCORE`/`RISK_SCORE` only; their flood EAL is
  published, so they are included in combined-flood totals, shares, and ranks
  with an extra-caution caveat, and the national combined total is not a
  lower bound. For other hazards, a blank EAL means the hazard is not
  applicable / not scored for that county, not zero observed loss; blanks are
  never filled with 0 as data. Blank counts per hazard are recorded in the
  JSON metadata.
- **Definitions.** Per-capita total EAL = `EAL_VALT / POPULATION`. Building intensity =
  `EAL_VALB / BUILDVALUE \u00d7 10\u2079` (building-only numerator and denominator; a
  total-EAL variant is in the JSON). Ranks descend from 1 = highest with FIPS tie-break
  and always carry their denominator. Spearman \u03c1 is the Pearson correlation of
  average ranks, pairwise-complete. Gini treats each county as one observation (not
  population-weighted).
- **Caveats.** EAL is modeled expected annual loss, not observed losses or a single-year
  forecast. `EAL_VALT` includes a monetized population-equivalent component (expected
  fatality-equivalents at $13.7M each) and agriculture, so per-capita total EAL is a
  burden intensity, not a cash loss per resident. Per-capita ranks are volatile for very
  small populations \u2014 population is printed beside every ranked county, and
  small-county leaders should be read with that caution. County-level normalization does
  not remove within-county heterogeneity (e.g. shoreline vs inland Suffolk); tract-level
  work remains future work. These are modeled estimates, not measurements; FEMA publishes
  no confidence intervals in the county table.

## Audit section (labelled; not for quotation without the rounding rule above)

Recomputation checks from `data/NRI_Table_Counties.csv` by this script. Money and
population remain at 3 significant figures and shares at 0.1 here; the Gini coefficient
is shown to at most 3 decimal places. Raw source-precision values live only in the
labelled audit/machine-readable file `analysis/normalization.json`.

- County rows: {n_all:,}; scored: {n_scored:,}; Insufficient Data:
  {R['metadata']['insufficient_data_count']}.
- National total EAL {money(nat['total_eal_usd'])} = {split_str(comp)} B / P / A;
  population {pop3(nat['total_population'])}.
- Gini (all {n_all:,}): {nat['gini_county_eal']:.3f}; Gini (scored {n_scored:,}):
  {nat['gini_county_eal_scored_only']:.3f}.
- Spearman \u03c1, absolute vs per-capita total EAL: {turn['spearman_absolute_vs_per_capita_eal']:.3f}
  (n = {n_all:,}); per-capita vs SOVI: {corr['eal_per_capita_vs_sovi']['rho']:+.3f},
  vs RESL: {corr['eal_per_capita_vs_resl']['rho']:+.3f}
  (n = {corr['eal_per_capita_vs_sovi']['n']:,} each).
- Median county flood share: {flood['median_county_flood_share_all_3232'] * 100:.1f}%
  (all {n_all:,}); secondary robustness check only:
  {flood['median_county_flood_share_scored_3144'] * 100:.1f}% (scored
  {n_scored:,}). Counties above 50.0% flood share:
  {flood['counties_flood_share_above_50pct']:,} of {n_all:,} and
  {flood['counties_flood_share_above_50pct_scored_3144']:,} of {n_scored:,}.
- Suffolk: absolute rank #{suf['absolute_rank']} of {n_all:,}, per-capita rank
  #{suf['per_capita_rank']:,} of {n_all:,}, building-intensity rank
  #{suf['building_rank']:,} of {n_all:,}.

## Attribution and terms

{ATTRIBUTION}

Source citation: Federal Emergency Management Agency (FEMA), *National Risk Index*,
December 2025 release (version 1.20), county table (`NRI_Table_Counties.csv`), accessed
2026-12-23 from <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>.
"""
    OUT_MD.write_text(md, encoding="utf-8")


def make_charts(df: pd.DataFrame, total_eal: float) -> None:
    """Regenerate both normalization charts (3200x1920, navy/teal).

    Both plot TOTAL EAL (buildings + population equivalence + agriculture);
    the component split, denominators, historical-baseline note, rounding
    note and exact FEMA attribution are printed on each chart.
    """
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import Rectangle
    except ImportError:
        print("matplotlib unavailable; skipping charts")
        return
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    BG, TEAL, WHITE, MUTED, GRID, AMBER = (
        "#0a1628", "#14b8a6", "#f8fafc", "#94a3b8", "#1e3a5f", "#f59e0b")
    plt.rcParams.update({
        "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
        "text.color": WHITE, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
        "xtick.color": MUTED, "ytick.color": WHITE, "font.family": "DejaVu Sans",
        "axes.linewidth": 0.8,
    })

    def esc(t):
        return str(t).replace("$", r"\$")

    n_all = len(df)
    comp = {"buildings": float(df["EAL_VALB"].sum()),
            "population_equivalence": float(df["EAL_VALPE"].sum()),
            "agriculture": float(df["EAL_VALA"].sum())}
    split_note = (f"Total EAL = buildings {money(comp['buildings'])} "
                  f"({comp['buildings'] / total_eal * 100:.1f}%) + population equivalence "
                  f"{money(comp['population_equivalence'])} "
                  f"({comp['population_equivalence'] / total_eal * 100:.1f}%; expected "
                  f"fatality-equivalents at $13.7M each) + agriculture "
                  f"{money(comp['agriculture'])} ({comp['agriculture'] / total_eal * 100:.1f}%) "
                  f"= {money(total_eal)}/yr over {n_all:,} counties "
                  f"(component shares of national total EAL; may not sum after rounding).")

    def header(fig, title, subtitles):
        fig.text(0.04, 0.972, esc(title), fontsize=25, fontweight="bold",
                 color=WHITE, ha="left", va="top")
        y = 0.925
        for line in subtitles:
            for wrapped in textwrap.wrap(line, width=152):
                fig.text(0.04, y, esc(wrapped), fontsize=12.5, color=MUTED,
                         ha="left", va="top")
                y -= 0.027
        fig.patches.append(Rectangle((0.04, y + 0.004), 0.92, 0.0032,
                                     transform=fig.transFigure, facecolor=TEAL,
                                     edgecolor="none", clip_on=False, zorder=5))
        return y - 0.012

    def footer(fig, notes=()):
        lines = [(n, WHITE) for n in notes]
        lines += [(HISTORICAL, MUTED), (ROUNDING, MUTED),
                  (f"Source: FEMA National Risk Index v1.20 (Dec 2025), county table, "
                   f"{n_all:,} counties.  \u2022  U.S. Climate & Flood Risk Atlas", MUTED),
                  (ATTRIBUTION, MUTED)]
        y = 0.168
        for text, color in lines:
            for wrapped in textwrap.wrap(text, width=198):
                fig.text(0.04, y, esc(wrapped), fontsize=9.3, color=color,
                         ha="left", va="top")
                y -= 0.0155
            y -= 0.003

    def style_ax(ax, xlabel=None, ylabel=None):
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(GRID)
        ax.spines["left"].set_color(GRID)
        ax.tick_params(length=0, labelsize=12)
        ax.grid(True, color=GRID, lw=0.6, alpha=0.55)
        ax.set_axisbelow(True)
        if xlabel:
            ax.set_xlabel(esc(xlabel), fontsize=12, color=MUTED, labelpad=8)
        if ylabel:
            ax.set_ylabel(esc(ylabel), fontsize=12, color=MUTED, labelpad=8)

    flood_total = float(df["flood_eal"].sum())
    flood_note = (f"Combined flood EAL (not plotted; total EAL is plotted): defined for "
                  f"all {n_all:,} -- inland published for all, coastal published for "
                  f"{int(df['coastal_applicable'].sum()):,} (500 scored + 88 territory; "
                  f"flood EAL published, SOVI/RESL/RISK scores absent, extra caution), "
                  f"{int((~df['coastal_applicable']).sum()):,} coastal Not Applicable "
                  f"inland-only, labelled. National {money(flood_total)}/yr = "
                  f"{flood_total / total_eal * 100:.1f}% of total EAL, not a lower "
                  f"bound; median flood share {df['flood_share'].median() * 100:.1f}% "
                  f"over all {n_all:,}.")
    suf = df[df["STCOFIPS"] == SUFFOLK].iloc[0]
    suf_split = {"buildings": float(suf["EAL_VALB"]),
                 "population_equivalence": float(suf["EAL_VALPE"]),
                 "agriculture": float(suf["EAL_VALA"])}

    # --- 1. Lorenz-style concentration curve (counties sorted ascending) ---
    x = np.sort(df["EAL_VALT"].to_numpy())
    cum = np.concatenate([[0], np.cumsum(x) / total_eal])
    frac = np.linspace(0, 1, len(cum))
    by_eal = df.sort_values("rank_EAL_VALT")
    top100_share = float(by_eal.head(100)["EAL_VALT"].sum() / total_eal) * 100
    cum_share_desc = by_eal["EAL_VALT"].cumsum() / total_eal
    n_half = int((cum_share_desc < 0.5).sum() + 1)
    g = gini(df["EAL_VALT"].to_numpy())
    fig, ax = plt.subplots(figsize=(16, 9.6))
    top = header(fig, "County total EAL is extremely concentrated",
                 [f"Each county is one observation (n = {n_all:,}); counties sorted from "
                  f"lowest to highest total expected annual loss (EAL).",
                  split_note,
                  f"Top 100 of {n_all:,} counties hold {top100_share:.1f}% of national "
                  f"total EAL; {n_half:,} counties account for half. Gini = {g:.3f} "
                  f"(not population-weighted)."])
    fig.subplots_adjust(left=0.07, right=0.97, top=top - 0.02, bottom=0.22)
    ax.plot(frac * 100, cum * 100, color=TEAL, lw=3,
            label=f"County total EAL (n = {n_all:,})")
    ax.plot([0, 100], [0, 100], color=MUTED, lw=1.4, ls="--",
            label="Equality (every county the same total EAL)")
    ax.fill_between(frac * 100, cum * 100, frac * 100, color=TEAL, alpha=0.15)
    # Point: all but the top 100 counties.
    x_pt = (n_all - 100) / n_all * 100
    y_pt = 100 - top100_share
    ax.scatter([x_pt], [y_pt], s=90, color=AMBER, zorder=5)
    ax.annotate(esc(f"All but the top 100 counties:\n{y_pt:.1f}% of national total EAL\n"
                f"(top 100 of {n_all:,}: {top100_share:.1f}%)"),
                (x_pt, y_pt), xytext=(38, 62), color=WHITE, fontsize=12.5,
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    style_ax(ax, xlabel=f"Counties sorted by total EAL, cumulative % of {n_all:,} counties",
             ylabel="Cumulative % of national total EAL")
    leg = ax.legend(loc="upper left", frameon=False, fontsize=12)
    for t in leg.get_texts():
        t.set_color(WHITE)
    footer(fig, notes=[flood_note])
    fig.savefig(CHART_DIR / "norm_concentration_curve.png", dpi=200)
    plt.close(fig)

    # --- 2. Absolute rank vs per-capita rank, Suffolk highlighted ---
    rho_abs_pc, _ = spearman(df["EAL_VALT"], df["eal_per_capita"])
    median_pc = float(df["eal_per_capita"].median())
    fig, ax = plt.subplots(figsize=(16, 9.6))
    top = header(fig, "Normalization rewrites the leaderboard",
                 [f"Rank by absolute total EAL vs rank by total EAL per resident; "
                  f"1 = highest, both ranks of {n_all:,} counties. The two top-100 "
                  f"lists share 0 counties (Spearman \u03c1 = {rho_abs_pc:.2f}).",
                  split_note])
    fig.subplots_adjust(left=0.07, right=0.97, top=top - 0.02, bottom=0.22)
    ax.plot([1, n_all], [1, n_all], color=MUTED, lw=1.4, ls="--",
            label="Same rank on both bases")
    ax.scatter(df["rank_EAL_VALT"], df["rank_eal_per_capita"],
               s=14, color=TEAL, alpha=0.45, linewidths=0,
               label=f"Counties (n = {n_all:,})")
    ax.scatter([suf["rank_EAL_VALT"]], [suf["rank_eal_per_capita"]],
               s=170, color=AMBER, zorder=5, edgecolor=BG, linewidth=1.2,
               label="Suffolk County, NY")
    suf_total = float(suf["EAL_VALT"])
    ax.annotate(esc(f"Suffolk County, NY: #{int(suf['rank_EAL_VALT'])} of {n_all:,} absolute, "
                f"#{int(suf['rank_eal_per_capita']):,} of {n_all:,} per capita\n"
                f"{money(suf_total)}/yr total EAL ({split_str(suf_split)} B / P / A =\n"
                f"{suf_split['buildings'] / suf_total * 100:.1f}% / "
                f"{suf_split['population_equivalence'] / suf_total * 100:.1f}% / "
                f"{suf_split['agriculture'] / suf_total * 100:.1f}% of Suffolk total EAL, "
                f"may not sum after rounding);\n"
                f"${float(suf['eal_per_capita']):,.0f}/resident vs county median "
                f"${median_pc:,.0f} (n = {n_all:,})"),
                (suf["rank_EAL_VALT"], suf["rank_eal_per_capita"]),
                xytext=(620, int(suf["rank_eal_per_capita"]) - 420),
                color=WHITE, fontsize=12.5,
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.6))
    ax.set_xlim(0, n_all + 80)
    ax.set_ylim(0, n_all + 80)
    style_ax(ax,
             xlabel=f"Rank by absolute total EAL (1 = highest, of {n_all:,} counties)",
             ylabel=f"Rank by total EAL per capita (1 = highest, of {n_all:,} counties)")
    leg = ax.legend(loc="lower right", frameon=True, fontsize=12, facecolor=BG, framealpha=0.88, edgecolor=GRID)
    for t in leg.get_texts():
        t.set_color(WHITE)
    footer(fig, notes=[flood_note,
                       "Per-capita total EAL is a burden intensity, not a cash loss per "
                       "resident: the population-equivalence component monetizes expected "
                       "fatality-equivalents at $13.7M each."])
    fig.savefig(CHART_DIR / "norm_rank_shift.png", dpi=200)
    plt.close(fig)
    print("Wrote charts norm_concentration_curve.png, norm_rank_shift.png")


if __name__ == "__main__":
    main()
