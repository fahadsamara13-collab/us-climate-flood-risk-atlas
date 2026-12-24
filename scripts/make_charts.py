#!/usr/bin/env python3
"""
U.S. Climate & Flood Risk Atlas — publication charts (round-4 fixes).

Source: FEMA National Risk Index, Dec 2025 (v1.20), county table.
Input : data/NRI_Table_Counties.csv, data/NRI_HazardInfo.csv
Output: assets/charts/{national_eal_by_hazard,suffolk_hazard_profile,
        risk_rating_distribution,top_counties_eal}.png  (3200x1920 each)

Methodology rules implemented here (review/methodology_fixes.md,
review/red_team_round2.md N2 + objections 3,4,5,6,8,10,14,17):
  * Missing values stay missing (NaN). They are never converted to zero:
    "Not Applicable" / "Insufficient Data" / "No Rating" render as labelled
    hatched no-data, never as a dollar amount. National hazard sums are
    taken over counties that have a value for that hazard, with that
    denominator (n) printed on the chart.
  * Composite percentile is RISK_SCORE only (national percentile rank
    among the 3,144 scored counties). The quarantined state-percentile
    field documented in methodology_fixes.md section 0 is not loaded.
  * Every EAL bar is stacked into its three components -- buildings,
    agriculture, population equivalence (expected fatality-equivalents
    monetised at $13.7M each) -- except the rating-count chart, which
    shows no EAL and says so. A segment that is absent means that
    component is not modelled for that hazard (e.g. drought models
    agriculture only); it does not mean zero.
  * Rounding (methodology_fixes.md section 8): money to 3 significant
    figures via the single money() formatter, percentiles to 0.1,
    shares to 0.1%, per-capita EAL to the nearest dollar. Percentile
    scores are displayed via score_str(): decimal half-up, matching the
    app's fmtScore, rounded ONCE from the full-precision source value
    (counties.json likewise stores full source precision) — so a score
    reads identically on the chart, in the app, and against the CSV
    (e.g. Suffolk Tornado raw 74.745547... -> "74.7" everywhere; Suffolk
    RESL raw 94.052162... -> "94.1"; overall 97.328244... -> "97.3").
    No intermediate rounding: the old 2 dp storage double-rounded 2,817
    of 57,314 scores 0.1 too high (red team round 5, R5-2). Python's
    format-spec rounding (half-even on the binary float) is never used
    for scores.
  * Every chart carries the historical-baseline disclaimer and the exact
    FEMA attribution / non-endorsement wording (methodology_fixes.md
    section 9; identical to README "Attribution and terms") in its footer,
    plus denominators and the rounding note.
  * Combined-flood convention (binding, methodology_round4.md §1.2A):
    combined flood EAL (inland + coastal) is defined, ranked and
    totalled over all 3,232 county records. The 88 territory counties
    rated "Insufficient Data" have published inland and coastal flood
    EAL values; they lack a composite risk score only, so they are
    included in every flood-EAL figure and hatched only on risk-score
    surfaces. Coastal "Not Applicable" (n=2,644) means no coastal
    component applies there, so combined flood there is the inland
    value alone — a defined absence, labelled as such.

Accessibility check (red-team objection 17), verified 2026-12-23:
  * Rating ramp follows the app choropleth identity (app/index.html
    RAMP = navy -> teal -> green -> amber -> orange -> red) with
    luminance spacing widened beyond the app steps for the five
    rating bands: #06806a -> #45a35c -> #e3c04f -> #d96a2b ->
    #c92a2a. Adjacent-step WCAG contrast ratios (recomputed
    2026-12-23): 1.54 / 1.79 / 1.97 / 1.57 (min 1.54:1, up from
    1.41:1 for the app steps) — still below 3:1 step-to-step, which
    is mathematically unreachable for a 5-step ramp inside this
    luminance range, so bands are also numbered 1-5 on the axis and
    every bar is named and counted; colour is never the only cue.
  * WCAG relative-luminance contrast against the navy background
    (#0a1628): white text 17.3:1, muted text 7.1:1, buildings teal
    #14b8a6 7.3:1, agriculture amber #f59e0b 8.4:1, population-
    equivalence violet #c084fc 6.9:1, rating ramp 3.7:1 / 5.7:1 /
    10.3:1 / 5.2:1 / 3.3:1 (all bars >= 3:1 graphical-object guidance;
    all text >= 6.9:1, above the 4.5:1 AA text threshold). Luminance
    is deliberately non-monotonic (amber mid-band is brightest);
    band identity never depends on luminance or hue alone — bands are
    ordered left-to-right and every bar is named and counted.
  * Colour is never the only encoding: every bar is directly labelled
    with its value/category, population equivalence is hatched (///),
    agriculture is dotted (..), no-data is grey cross-hatched (xxx),
    flood bars carry a white outline plus a "FLOOD" tag.
  * Colourblind check: component colours were run through a Machado
    et al. deuteranopia (severity 1.0) simulation; pairwise simulated
    RGB distances are teal-amber 0.73, amber-violet 0.99, teal-violet
    0.32 (plus the hatch), so the three components remain separable
    without red-green discrimination. Rating classes are additionally
    ordered left-to-right and named, so identity never depends on hue.

Run from the project root:  python3 scripts/make_charts.py
"""
import textwrap
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.patches import Patch, Rectangle
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "assets" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- style
BG = "#0a1628"          # dark navy background (specified style)
TEAL = "#14b8a6"
WHITE = "#f8fafc"
MUTED = "#94a3b8"
GRID = "#1e3a5f"
NO_DATA = "#64748b"     # grey, cross-hatched; never on the risk ramp
FLOOD_TAG = "#fbbf24"

# EAL components: hue + pattern, see accessibility note above.
COMPONENTS = [
    ("B",  "Buildings", "#14b8a6", ""),
    ("A",  "Agriculture", "#f59e0b", ".."),
    ("PE", "Population equivalence ($13.7M per fatality-equivalent)",
     "#c084fc", "///"),
]
# Rating ramp: app RAMP identity (teal/green/amber/orange/red) with widened
# luminance spacing; adjacent ratios 1.54/1.79/1.97/1.57 — see note above.
RATING_COLORS = {
    "Very Low": "#06806a",
    "Relatively Low": "#45a35c",
    "Relatively Moderate": "#e3c04f",
    "Relatively High": "#d96a2b",
    "Very High": "#c92a2a",
}
NO_DATA_RATINGS = {"Not Applicable", "Insufficient Data", "No Rating"}
FLOOD_PREFIXES = {"CFLD", "IFLD"}  # Coastal Flooding, Inland Flooding

HISTORICAL = ("Historical baseline, not a climate forecast: scores are built mainly from past hazard "
              "records and present-day exposure (FEMA National Risk Index, Dec 2025). "
              "They do not project future climate conditions.")
ROUNDING = ("Rounding: money to 3 significant figures, percentiles to 0.1, shares to 0.1%; components may not "
            "sum to totals after rounding. FEMA publishes no confidence intervals — small rank differences "
            "are noise. Dollars are Dec 2024 dollars.")
# Exact wording, review/methodology_fixes.md section 9.
ATTRIBUTION = ("This product uses the Federal Emergency Management Agency's National Risk Index "
               "dataset API or downloadable datasets but is not endorsed by FEMA. The Federal "
               "Government or FEMA cannot vouch for the data or analyses derived from these data "
               "after the data have been retrieved from the Agency's website(s).")
SOURCE = "Source: FEMA National Risk Index v1.20 (Dec 2025), county table, 3,232 counties."

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": WHITE,
    "axes.edgecolor": GRID,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": WHITE,
    "font.family": "DejaVu Sans",
    "axes.linewidth": 0.8,
})


def esc(text: str) -> str:
    """Escape $ for matplotlib mathtext."""
    return str(text).replace("$", r"\$")


def money(v: float) -> str:
    """The single money formatter: 3 significant figures (objection 14).

    Examples: $154B, $65.3B, $193M, $25.3M, $2.74M, $686, $9.04.
    Only ever called on real (non-missing) values.
    """
    assert v is not None and not (isinstance(v, float) and np.isnan(v)), \
        "money() called on a missing value — missing must render as no-data"
    if v == 0:
        return "$0"  # axis origin only; never used for a no-data county/hazard
    for scale, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "K"), (1.0, "")):
        if abs(v) >= scale:
            scaled = v / scale
            # 3 significant figures, trailing zeros kept ($7.60B, $1.00B).
            decimals = max(0, 2 - int(np.floor(np.log10(abs(scaled)))))
            if round(scaled, decimals) >= 1000 and scale < 1e9:
                continue  # e.g. 999.6M rounds up into the $B range
            return f"${scaled:.{decimals}f}{suffix}"


def share(part: float, whole: float) -> str:
    pct = 100.0 * part / whole
    return "<0.1%" if 0 < pct < 0.05 else f"{pct:.1f}%"


def score_str(v: float) -> str:
    """The single score/percentile display formatter: 1 decimal, decimal
    half-up, rounded ONCE from the full-precision source value —
    identical to the app's fmtScore (app/index.html).

    No intermediate rounding (red team round 5, R5-2): the previous
    version first rounded to the 2 dp the app dataset then carried,
    so Suffolk Tornado raw 74.745547... became 74.75 and displayed
    "74.8" instead of the direct half-up "74.7" (2,817 of 57,314
    scores were 0.1 too high). counties.json now stores full source
    precision and this formatter quantizes the source value straight
    to 0.1. repr() gives the shortest decimal that round-trips the
    binary float, i.e. the source value at float precision. Never use
    f"{v:.1f}" for a score: it rounds half-even on the binary float,
    so an exact .x5 half can display one tenth low (94.05 -> "94.0",
    not "94.1").
    """
    return str(Decimal(repr(float(v))).quantize(Decimal("0.1"),
                                                 rounding=ROUND_HALF_UP))


def header(fig, title, subtitle_lines):
    fig.text(0.04, 0.972, esc(title), fontsize=25, fontweight="bold",
             color=WHITE, ha="left", va="top")
    y = 0.925
    for line in subtitle_lines:
        for wrapped in textwrap.wrap(line, width=152):
            fig.text(0.04, y, esc(wrapped), fontsize=12.5, color=MUTED,
                     ha="left", va="top")
            y -= 0.027
    fig.patches.append(Rectangle((0.04, y + 0.004), 0.92, 0.0032,
                                 transform=fig.transFigure, facecolor=TEAL,
                                 edgecolor="none", clip_on=False, zorder=5))
    return y - 0.012  # suggested axes top


def footer(fig, notes=()):
    """Chart-specific notes, then disclaimer / rounding / attribution."""
    lines = [(n, WHITE) for n in notes]
    lines += [(HISTORICAL, MUTED), (ROUNDING, MUTED),
              (SOURCE + "  •  U.S. Climate & Flood Risk Atlas", MUTED),
              (ATTRIBUTION, MUTED)]
    y = 0.168
    for text, color in lines:
        for wrapped in textwrap.wrap(text, width=198):
            fig.text(0.04, y, esc(wrapped), fontsize=9.3, color=color,
                     ha="left", va="top")
            y -= 0.0155
        y -= 0.003


def style_ax(ax, xlabel=None):
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, labelsize=12)
    if xlabel:
        ax.set_xlabel(esc(xlabel), fontsize=12, color=MUTED, labelpad=8)


def component_legend(fig, y=0.188):
    handles = [Patch(facecolor=color, hatch=hatch, edgecolor=BG,
                     label=esc(label))
               for _, label, color, hatch in COMPONENTS]
    leg = fig.legend(handles=handles, loc="lower left",
                     bbox_to_anchor=(0.04, y), ncol=3, frameon=False,
                     fontsize=11.5, handlelength=1.6, handleheight=1.1,
                     columnspacing=1.4)
    for txt in leg.get_texts():
        txt.set_color(WHITE)
    return leg


def stacked_barh(ax, y, comp_values, height=0.66, outline=False):
    """One horizontal stacked bar. comp_values: {suffix: value or None}.

    None means the component is not modelled for this hazard/county:
    the segment is simply absent (never drawn as zero-width data).
    Returns the total of the modelled components.
    """
    left = 0.0
    for suffix, _label, color, hatch in COMPONENTS:
        v = comp_values.get(suffix)
        if v is None or (isinstance(v, float) and np.isnan(v)):
            continue
        ax.barh(y, v, left=left, height=height, color=color, hatch=hatch,
                edgecolor=BG if hatch else "none", linewidth=0.4)
        left += v
    if outline and left > 0:
        ax.add_patch(Rectangle((0, y - height / 2), left, height,
                               fill=False, edgecolor=WHITE, linewidth=1.3,
                               zorder=6))
    return left


def save(fig, name):
    path = OUT / name
    # No bbox_inches="tight": fixed 16x9.6in at 200dpi = exactly 3200x1920.
    fig.savefig(path, dpi=200)
    plt.close(fig)
    print(f"  wrote {path.relative_to(ROOT)}  ({path.stat().st_size:,} bytes)")
    return path


# ---------------------------------------------------------------- data
hazards = pd.read_csv(DATA / "NRI_HazardInfo.csv", encoding="utf-8-sig")
hazards = hazards[["Hazard", "Prefix"]].dropna()
prefixes = list(hazards["Prefix"])

available = set(pd.read_csv(DATA / "NRI_Table_Counties.csv",
                            encoding="utf-8-sig", nrows=0).columns)
cols_needed = ["STATEABBRV", "COUNTY", "STCOFIPS", "POPULATION",
               "RISK_SCORE", "RISK_RATNG",
               "EAL_VALT", "EAL_VALB", "EAL_VALA", "EAL_VALPE"]
for p in prefixes:
    cols_needed += [f"{p}_EALT", f"{p}_RISKS", f"{p}_RISKR"]
    # Component columns exist only where FEMA models that component
    # (e.g. no agriculture column for avalanche; drought is agriculture
    # only). Absent column -> component not modelled -> no segment.
    cols_needed += [f"{p}_EAL{s}" for s in ("B", "A", "PE")
                    if f"{p}_EAL{s}" in available]
df = pd.read_csv(DATA / "NRI_Table_Counties.csv", encoding="utf-8-sig",
                 usecols=cols_needed, low_memory=False)
df["STCOFIPS"] = (df["STCOFIPS"].astype(str)
                  .str.replace(r"\.0$", "", regex=True).str.zfill(5))
# Numeric coercion only. Missing stays NaN; nothing is zero-filled.
for c in cols_needed:
    if c not in ("STATEABBRV", "COUNTY", "STCOFIPS", "RISK_RATNG") \
            and not c.endswith("_RISKR"):
        df[c] = pd.to_numeric(df[c], errors="coerce")

n_counties = len(df)
n_scored = int(df["RISK_SCORE"].notna().sum())
assert n_counties == 3232 and n_scored == 3144, (n_counties, n_scored)
print(f"Counties loaded: {n_counties:,}  scored (RISK_SCORE present): {n_scored:,}")


def hazard_components(prefix, row=None):
    """Component values for one hazard: national sums, or one county row.

    Returns ({suffix: value or None}, n_with_ealt, n_scored_for_hazard).
    None = component not modelled for this hazard.
    """
    comps = {}
    for suffix, *_ in COMPONENTS:
        col = f"{prefix}_EAL{suffix}"
        if col not in df.columns:
            comps[suffix] = None
        elif row is None:
            comps[suffix] = float(df[col].sum(skipna=True))
        else:
            v = row[col]
            comps[suffix] = None if pd.isna(v) else float(v)
    n_ealt = int(df[f"{prefix}_EALT"].notna().sum())
    n_score = int(df[f"{prefix}_RISKS"].notna().sum())
    return comps, n_ealt, n_score


# ------------------------------------------------- 1. national EAL by hazard
nat = []
for _, r in hazards.iterrows():
    comps, n_ealt, n_score = hazard_components(r["Prefix"])
    total = float(df[f"{r['Prefix']}_EALT"].sum(skipna=True))
    comp_sum = sum(v for v in comps.values() if v is not None)
    # Components reproduce the hazard total to within source rounding.
    assert abs(comp_sum - total) <= max(100.0, total * 1e-7), \
        (r["Prefix"], comp_sum, total)
    nat.append(dict(name=r["Hazard"], prefix=r["Prefix"], comps=comps,
                    total=total, n_ealt=n_ealt, n_score=n_score))
nat.sort(key=lambda d: d["total"])  # ascending; largest on top in barh
total_eal = float(df["EAL_VALT"].sum(skipna=True))
# Combined flood, binding convention (methodology_round4.md §1.2A): all
# 3,232 records. Inland EAL is published for every county and coastal EAL
# for 588 (including all 88 territory counties, which lack a risk score
# only); coastal "Not Applicable" (NaN here, n=2,644) contributes no
# coastal component, so the row sum is inland alone there. skipna row-sum
# is used instead of any zero-fill of the source columns.
flood_by_county = df[["IFLD_EALT", "CFLD_EALT"]].sum(axis=1, skipna=True)
assert flood_by_county.notna().all() and len(flood_by_county) == n_counties
flood_total = float(flood_by_county.sum())
flood_buildings = float(df["IFLD_EALB"].sum(skipna=True)
                        + df["CFLD_EALB"].sum(skipna=True))
flood_bars_sum = sum(d["total"] for d in nat if d["prefix"] in FLOOD_PREFIXES)
print("\n[1] National EAL by hazard (sums over counties with a value):")
for d in sorted(nat, key=lambda d: -d["total"]):
    print(f"    {d['name']:<20s} {d['prefix']}  n={d['n_ealt']:>5,}  "
          f"{d['total']:>18,.0f}  {money(d['total'])}")
print(f"    TOTAL EAL_VALT {total_eal:,.0f} ({money(total_eal)}); "
      f"combined flood (all {n_counties:,} records) {money(flood_total)} "
      f"({share(flood_total, total_eal)} of all-record EAL, "
      f"{share(flood_buildings, flood_total)} buildings); "
      f"outlined hazard bars sum to {money(flood_bars_sum)} over their own n's")

fig, ax = plt.subplots(figsize=(16, 9.6))
top = header(fig, "Expected Annual Loss by Hazard — United States", [
    f"Modeled total {money(total_eal)}/yr over {n_counties:,} counties "
    f"({n_scored:,} scored; {n_counties - n_scored} Insufficient Data counties have EAL but no risk score)  •  "
    f"Combined flood (outlined hazards, all {n_counties:,} counties) = {money(flood_total)}/yr "
    f"({share(flood_total, total_eal)} of all-record EAL; {share(flood_buildings, flood_total)} buildings)",
    "n = counties with a value for that hazard; each bar sums over its own n, and the two outlined flood bars "
    f"add to the combined-flood figure above ({money(flood_bars_sum)}/yr): inland EAL covers all {n_counties:,} counties, "
    "coastal EAL the 588 where it is published (including the 88 territory counties, which lack a risk score only); "
    "coastal 'Not Applicable' (n=2,644) adds no coastal component. "
    "An absent segment = component not modelled for that hazard, not zero.",
])
fig.subplots_adjust(left=0.205, right=0.90, top=top - 0.01, bottom=0.255)
for i, d in enumerate(nat):
    stacked_barh(ax, i, d["comps"], outline=d["prefix"] in FLOOD_PREFIXES)
    tag = "  FLOOD" if d["prefix"] in FLOOD_PREFIXES else ""
    ax.text(d["total"] + total_eal * 0.004, i,
            esc(f"{money(d['total'])}  ·  {share(d['total'], total_eal)}{tag}"),
            va="center", ha="left", fontsize=11.5,
            color=FLOOD_TAG if tag else WHITE,
            fontweight="bold" if tag else "normal")
ax.set_yticks(range(len(nat)))
ax.set_yticklabels([f"{d['name']}  (n={d['n_ealt']:,})" for d in nat])
for lbl, d in zip(ax.get_yticklabels(), nat):
    if d["prefix"] in FLOOD_PREFIXES:
        lbl.set_fontweight("bold")
ax.set_xlim(0, max(d["total"] for d in nat) * 1.22)
ax.xaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: esc(money(x))))
ax.grid(axis="x", color=GRID, linewidth=0.6, alpha=0.55)
ax.set_axisbelow(True)
style_ax(ax)  # axis meaning in subtitle; legend sits below axis
component_legend(fig)
footer(fig, notes=[
    f"National split: buildings {money(float(df['EAL_VALB'].sum(skipna=True)))}/yr, "
    f"population equivalence {money(float(df['EAL_VALPE'].sum(skipna=True)))}/yr, "
    f"agriculture {money(float(df['EAL_VALA'].sum(skipna=True)))}/yr. "
    "Drought models agriculture only; several hazards model no agriculture. "
    "Hazard EALs are FEMA accounting silos — one storm can produce surge, rain flooding and wind together.",
])
save(fig, "national_eal_by_hazard.png")

# ------------------------------------------------- 2. Suffolk County profile
suf = df[df["STCOFIPS"] == "36103"]
assert len(suf) == 1
s = suf.iloc[0]
suf_total = float(s["EAL_VALT"])
suf_score = float(s["RISK_SCORE"])
suf_rank = int((df["RISK_SCORE"] > suf_score).sum()) + 1
suf_percap = suf_total / float(s["POPULATION"])
median_percap = float((df["EAL_VALT"] / df["POPULATION"]).median())
prof = []
for _, r in hazards.iterrows():
    p = r["Prefix"]
    rating = s[f"{p}_RISKR"]
    ealt = s[f"{p}_EALT"]
    comps, n_ealt, n_score = hazard_components(p, row=s)
    # No-data if FEMA gives no rating for this county/hazard or no EAL
    # value. Such hazards are labelled, never plotted as $0.
    no_data = (rating in NO_DATA_RATINGS) or pd.isna(ealt)
    prof.append(dict(name=r["Hazard"], prefix=p, rating=rating,
                     ealt=None if pd.isna(ealt) else float(ealt),
                     score=None if pd.isna(s[f"{p}_RISKS"])
                     else float(s[f"{p}_RISKS"]),
                     comps=comps, n_ealt=n_ealt, n_score=n_score,
                     no_data=no_data))
rated = sorted([d for d in prof if not d["no_data"]],
               key=lambda d: d["ealt"])               # ascending for barh
no_data_rows = [d for d in prof if d["no_data"]]      # plotted at bottom
plot_rows = no_data_rows + rated
suf_flood = sum(d["ealt"] for d in rated if d["prefix"] in FLOOD_PREFIXES)
# Combined-flood rank/per-capita over all 3,232 records (binding convention).
suf_flood_rank = int((flood_by_county > suf_flood).sum()) + 1
suf_flood_percap = suf_flood / float(s["POPULATION"])
median_flood_percap = float((flood_by_county / df["POPULATION"]).median())
print(f"\n[2] Suffolk County, NY (36103) EAL={money(suf_total)}/yr, "
      f"RISK_SCORE={score_str(suf_score)} rank #{suf_rank} of {n_scored:,}, "
      f"rating={s['RISK_RATNG']}, per-capita=${suf_percap:,.0f} "
      f"vs median ${median_percap:,.0f}")
for d in sorted(prof, key=lambda d: -(d["ealt"] or -1)):
    val = "NO DATA (" + str(d["rating"]) + ")" if d["no_data"] \
        else f"{d['ealt']:>16,.0f}  {money(d['ealt'])}"
    print(f"    {d['name']:<20s} {d['prefix']}  {val}  rating={d['rating']}")

fig, ax = plt.subplots(figsize=(16, 9.6))
top = header(fig, "Suffolk County, NY — Hazard Loss Profile", [
    f"Total expected annual loss {money(suf_total)}/yr  •  ${suf_percap:,.0f} per resident vs "
    f"${median_percap:,.0f} median county (n={n_counties:,}) — the absolute total is exposure-driven  •  "
    f"Combined flood (outlined) = {money(suf_flood)}/yr ({share(suf_flood, suf_total)}), "
    f"rank #{suf_flood_rank} of {n_counties:,} counties; ${suf_flood_percap:,.0f} per resident "
    f"vs ${median_flood_percap:,.0f} median county (n={n_counties:,})",
    f"Overall RISK_SCORE {score_str(suf_score)}, rank #{suf_rank} of {n_scored:,} scored counties, FEMA rating "
    f"'{s['RISK_RATNG']}'. A percentile score is a rank: modeled risk value higher than about that % of "
    "scored counties — not a probability.",
    "Hazard score = national percentile rank among the n counties scored for that hazard (n shown per bar). Linear scale; Suffolk County FIPS 36103.",
])
fig.subplots_adjust(left=0.185, right=0.86, top=top - 0.01, bottom=0.255)
xmax = max(d["ealt"] for d in rated)
for i, d in enumerate(plot_rows):
    if d["no_data"]:
        # Hatched placeholder whose length is NOT a value.
        ax.add_patch(Rectangle((0, i - 0.33), xmax * 0.20, 0.66,
                               facecolor=NO_DATA, hatch="xxx",
                               edgecolor=WHITE, linewidth=0.8, alpha=0.55))
        ax.text(xmax * 0.215, i,
                esc(f"NO DATA — {d['rating']} (not $0)"),
                va="center", ha="left", fontsize=11.5, color=WHITE,
                fontweight="bold")
    else:
        stacked_barh(ax, i, d["comps"],
                     outline=d["prefix"] in FLOOD_PREFIXES)
        tag = "  FLOOD" if d["prefix"] in FLOOD_PREFIXES else ""
        ax.text(d["ealt"] + xmax * 0.008, i,
                esc(f"{money(d['ealt'])}  ·  score {score_str(d['score'])} "
                    f"(n={d['n_score']:,}){tag}"),
                va="center", ha="left", fontsize=11.5,
                color=FLOOD_TAG if tag else WHITE,
                fontweight="bold" if tag else "normal")
if no_data_rows and rated:
    ax.axhline(len(no_data_rows) - 0.5, color=GRID, linewidth=1.0)
ax.set_yticks(range(len(plot_rows)))
ax.set_yticklabels([d["name"] for d in plot_rows])
for lbl, d in zip(ax.get_yticklabels(), plot_rows):
    if d["no_data"]:
        lbl.set_color(MUTED)
        lbl.set_style("italic")
    elif d["prefix"] in FLOOD_PREFIXES:
        lbl.set_fontweight("bold")
ax.set_xlim(0, xmax * 1.38)
ax.xaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: esc(money(x))))
ax.grid(axis="x", color=GRID, linewidth=0.6, alpha=0.55)
ax.set_axisbelow(True)
style_ax(ax)  # axis meaning in subtitle; legend sits below axis
component_legend(fig)
heat = next(d for d in prof if d["prefix"] == "HWAV")
footer(fig, notes=[
    f"Suffolk split: buildings {money(float(s['EAL_VALB']))}/yr, population equivalence "
    f"{money(float(s['EAL_VALPE']))}/yr, agriculture {money(float(s['EAL_VALA']))}/yr. "
    f"Heat Wave is almost entirely population equivalence ({money(heat['comps']['PE'])} of "
    f"{money(heat['ealt'])}); modelled heat-wave building loss is {money(heat['comps']['B'])}/yr. "
    "Coastal Flooding denominators differ: score n=500 scored counties, EAL value n=588 counties — not merged. "
    f"Combined flood is ranked among all {n_counties:,} counties: the 88 territory counties have published "
    "flood EAL and are included (they lack a risk score only). Hatched no-data placeholder length is not a value.",
])
save(fig, "suffolk_hazard_profile.png")

# ------------------------------------------------- 3. risk rating distribution
order = ["Very Low", "Relatively Low", "Relatively Moderate",
         "Relatively High", "Very High", "Insufficient Data"]
counts = df["RISK_RATNG"].value_counts(dropna=False)
assert set(counts.index) == set(order), counts.index.tolist()
values = [int(counts[c]) for c in order]
print("\n[3] Counties by RISK_RATNG:")
for c, v in zip(order, values):
    print(f"    {c:<24s} {v:>6,}  ({share(v, n_counties)})")

fig, ax = plt.subplots(figsize=(16, 9.6))
top = header(fig, "Counties by Overall Risk Rating", [
    f"{n_scored:,} scored counties + {n_counties - n_scored} Insufficient Data = {n_counties:,} counties  •  "
    "FEMA cuts the rating bands from the distribution of risk values "
    "(expected annual loss × community risk factor) — not from the percentile score",
    f"RISK_SCORE is the separate national percentile rank among the {n_scored:,} scored counties: a rank "
    "(modeled risk value higher than about that % of scored counties), not a probability. "
    "Because bands are cut from skewed risk values, they are not quintiles: 1,345 Very Low vs only 17 Very High.",
])
fig.subplots_adjust(left=0.07, right=0.97, top=top - 0.02, bottom=0.255)
for i, (label, v) in enumerate(zip(order, values)):
    if label == "Insufficient Data":
        ax.bar(i, v, width=0.62, color=NO_DATA, hatch="xxx",
               edgecolor=WHITE, linewidth=0.8, alpha=0.75)
    else:
        ax.bar(i, v, width=0.62, color=RATING_COLORS[label],
               edgecolor="none")
    ax.text(i, v + max(values) * 0.018,
            esc(f"{v:,}\n({share(v, n_counties)} of {n_counties:,})"),
            ha="center", va="bottom", fontsize=13, color=WHITE,
            fontweight="bold", linespacing=1.3)
ax.set_xticks(range(len(order)))
ax.set_xticklabels([f"{i + 1} · {label}" if label != "Insufficient Data"
                    else label for i, label in enumerate(order)],
                   fontsize=13)
ax.set_ylim(0, max(values) * 1.20)
ax.yaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
ax.grid(axis="y", color=GRID, linewidth=0.6, alpha=0.55)
ax.set_axisbelow(True)
style_ax(ax, "FEMA overall rating (RISK_RATNG); Insufficient Data = no score, shown as hatched no-data — not low risk")
footer(fig, notes=[
    "Count chart — no EAL is shown here, so no EAL component split applies "
    "(see the companion EAL charts for the buildings / agriculture / population-equivalence split). "
    "Colour is redundant with the category names and counts printed on every bar.",
])
save(fig, "risk_rating_distribution.png")

# ------------------------------------------------- 4. top 12 counties by EAL
# Absolute ranking (left) is always paired with the per-capita
# normalised view of the same counties (right) — objection 5.
top12 = df.nlargest(12, "EAL_VALT").iloc[::-1].copy()  # ascending for barh
top12_sum = float(top12["EAL_VALT"].sum())
suf_eal_rank = int((df["EAL_VALT"] > suf_total).sum()) + 1
print("\n[4] Top 12 counties by EAL_VALT (absolute + per-capita):")
for _, r in top12.iloc[::-1].iterrows():
    print(f"    {r['COUNTY']}, {r['STATEABBRV']:<3s} {money(r['EAL_VALT']):>8s}  "
          f"${r['EAL_VALT'] / r['POPULATION']:,.0f}/person  "
          f"pop {r['POPULATION']:,.0f}")
print(f"    Top-12 sum {money(top12_sum)} ({share(top12_sum, total_eal)} of national)")

fig, (ax_abs, ax_pc) = plt.subplots(
    1, 2, figsize=(16, 9.6), sharey=True,
    gridspec_kw=dict(width_ratios=[1.35, 1.0], wspace=0.06))
top = header(fig, "Top 12 Counties by Expected Annual Loss — Absolute vs Per Capita", [
    f"Left: absolute EAL, ranked over all {n_counties:,} counties (every county has an EAL value) — "
    "this favours populous, high-exposure counties. Right: the same 12 counties per resident.",
    f"These 12 counties = {money(top12_sum)}/yr ({share(top12_sum, total_eal)} of the national "
    f"{money(total_eal)}/yr). Dashed line = median county, ${median_percap:,.0f} per person per year "
    f"(n={n_counties:,}). Suffolk County, NY for scale: {money(suf_total)}/yr "
    f"(rank #{suf_eal_rank} of {n_counties:,}) but ${suf_percap:,.0f} per person — below the median.",
])
fig.subplots_adjust(left=0.205, right=0.955, top=top - 0.035, bottom=0.255)
def pop_millions(v):
    scaled = v / 1e6
    decimals = max(0, 2 - int(np.floor(np.log10(scaled))))
    return f"{scaled:.{decimals}f}M"


labels = [f"{r['COUNTY']}, {r['STATEABBRV']}  (pop. {pop_millions(r['POPULATION'])})"
          for _, r in top12.iterrows()]
xmax_abs = float(top12["EAL_VALT"].max())
percap = top12["EAL_VALT"] / top12["POPULATION"]
xmax_pc = float(percap.max())
for i, (_, r) in enumerate(top12.iterrows()):
    comps = {"B": float(r["EAL_VALB"]), "A": float(r["EAL_VALA"]),
             "PE": float(r["EAL_VALPE"])}
    stacked_barh(ax_abs, i, comps)
    ax_abs.text(r["EAL_VALT"] + xmax_abs * 0.012, i, esc(money(r["EAL_VALT"])),
                va="center", ha="left", fontsize=11.5, color=WHITE,
                fontweight="bold")
    pc_comps = {k: v / float(r["POPULATION"]) for k, v in comps.items()}
    stacked_barh(ax_pc, i, pc_comps)
    ax_pc.text(percap.iloc[i] + xmax_pc * 0.015, i,
               esc(f"${percap.iloc[i]:,.0f}"), va="center", ha="left",
               fontsize=11.5, color=WHITE, fontweight="bold")
ax_abs.set_yticks(range(len(top12)))
ax_abs.set_yticklabels(labels)
ax_abs.set_xlim(0, xmax_abs * 1.18)
ax_pc.set_xlim(0, xmax_pc * 1.22)
ax_abs.xaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: esc(money(x))))
ax_pc.xaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: esc(f"${x:,.0f}")))
ax_pc.axvline(median_percap, color=WHITE, linestyle="--", linewidth=1.2)
ax_pc.text(median_percap, len(top12) - 0.35,
           esc(f"  median county ${median_percap:,.0f}"),
           va="bottom", ha="left", fontsize=11, color=WHITE)
for ax in (ax_abs, ax_pc):
    ax.grid(axis="x", color=GRID, linewidth=0.6, alpha=0.55)
    ax.set_axisbelow(True)
    style_ax(ax)
ax_abs.set_title(esc("Absolute EAL per year (all 18 hazards)"),
                 fontsize=13, color=WHITE, pad=10)
ax_pc.set_title(esc("EAL per resident per year (normalised)"),
                fontsize=13, color=WHITE, pad=10)
# Panel titles carry the axis meaning; legend sits below the axes.
component_legend(fig)
footer(fig, notes=[
    "Both panels use the same three-component split; per-capita components are the county components "
    "divided by population. Per-capita figures for very small counties elsewhere can be volatile — "
    "all 12 counties here are large-population counties. Overall-EAL ranking universe is all "
    f"{n_counties:,} counties (every county has an EAL value); combined flood EAL uses the same "
    f"all-{n_counties:,}-county universe.",
])
save(fig, "top_counties_eal.png")

print("\nDone. Charts in", OUT)
