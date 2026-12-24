#!/usr/bin/env python3
"""
U.S. Climate & Flood Risk Atlas — static hero choropleths for publishing drafts.

Outputs (dark navy / teal, maps + data only, English labels):
  assets/charts/national_risk_percentile_map.png  overall risk score by county
  assets/charts/national_flood_eal_map.png        combined flood EAL, two panels:
                                                  absolute $/yr + per-resident
                                                  $/person/yr (normalized companion)

Combined-flood convention (binding, review/methodology_round4.md §1.2A):
combined flood EAL (inland + coastal) is ranked/coloured/totalled over
all 3,232 county records. The 88 territory counties rated "Insufficient
Data" have published inland and coastal flood EAL; they lack a composite
risk score only, so they are coloured by their flood EAL on the flood map
and hatched only on the risk-score map. Coastal "Not Applicable"
(n=2,644) means no coastal component applies there, so combined flood
there is the inland value alone.

Inputs:
  maps/counties-10m.json          TopoJSON (us-atlas / Census 2017), unprojected lon/lat
  maps/missing_counties.geojson   Census GENZ2024 patch: 9 Connecticut planning
                                  regions + Alaska Chugach/Copper River (11 counties)
  data/processed/counties.json    FEMA National Risk Index v1.20 county records;
                                  the risk map uses overall.riskScore (FEMA
                                  RISK_SCORE, the national percentile rank)
  data/NRI_Table_Counties.csv     read only for the flood-EAL component split
                                  (buildings / agriculture / population
                                  equivalence) disclosed on the flood map (all 3,232 records)

Geometry handling: the 9 superseded 2017 polygons (historic Connecticut
counties 09001-09015 and Valdez-Cordova 02261) are dropped and replaced by the
GENZ2024 patch; 69085 Northern Islands (MP), which has no NRI record, is
excluded. Result: exactly the 3,232 NRI county records are drawn — 3,144
scored plus 88 territory counties rated Insufficient Data.

No geopandas/shapely in this environment, so TopoJSON arcs are decoded manually
(delta-encoded, quantized) and counties are drawn with matplotlib PatchCollections
after a hand-coded Albers equal-area projection. CONUS is the main panel; Alaska,
Hawaii, Puerto Rico, U.S. Virgin Islands, Guam, Northern Mariana Islands and
American Samoa are insets (not to scale), so every territory county is drawn.

Run from anywhere:  python3 scripts/make_hero_maps.py
"""
import csv
import json
import math
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import Patch, Polygon as MplPolygon

ROOT = Path(__file__).resolve().parent.parent
GEOM_PATH = ROOT / "maps" / "counties-10m.json"
PATCH_PATH = ROOT / "maps" / "missing_counties.geojson"
DATA_PATH = ROOT / "data" / "processed" / "counties.json"
CSV_PATH = ROOT / "data" / "NRI_Table_Counties.csv"
OUT = ROOT / "assets" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

# Superseded 2017 polygons replaced by the GENZ2024 patch, plus the one
# polygon with no NRI record (69085 Northern Islands, MP).
SUPERSEDED = {"09001", "09003", "09005", "09007", "09009", "09011", "09013",
              "09015", "02261"}
NO_NRI_RECORD = {"69085"}

# ---------------------------------------------------------------- style
BG = "#0a1628"          # dark navy (project style, matches scripts/make_charts.py)
PANEL = "#0f2140"
TEAL = "#14b8a6"
WHITE = "#f8fafc"
MUTED = "#a8bdd4"
FAINT = "#7d93ad"
GRID = "#1e3a5f"
NO_DATA = "#701a75"     # app insufficient-data purple — never on the ramp
NO_DATA_HATCH = "#f0abfc"  # app hatch stripe; 5.7:1 against NO_DATA fill

# Choropleth ramp follows the app/index.html RAMP identity (deep navy ->
# teal -> green -> amber -> orange -> red) with luminance spacing widened
# beyond the app steps. Adjacent-step WCAG contrast ratios (recomputed
# 2026-12-23): RAMP7 1.65/1.54/1.54/1.79/1.97/1.57 (min 1.54:1, up from
# the app ramp's 1.41:1); RAMP8 1.36/1.50/1.58/1.37/1.64/1.80/1.57
# (min 1.36:1, up from 1.14:1 for the earlier interpolated 8-step ramp).
# 3:1 step-to-step is mathematically unreachable for 7-8 steps inside
# this luminance range, so it is not claimed: legend bins are numbered
# and labelled with ranges and counts, so colour is never the only cue.
# Lowest bin vs navy background is 1.3-1.5:1 by design (low = recedes);
# state borders and the numbered legend carry identification.
RAMP7 = ["#18345e", "#075e63", "#06806a", "#45a35c", "#e3c04f", "#d96a2b", "#c92a2a"]
RAMP8 = ["#142c52", "#0a4757", "#05665f", "#0a8a68", "#45a35c", "#d9b84a", "#d96a2b", "#c92a2a"]

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "text.color": WHITE, "font.family": "DejaVu Sans",
})

SUBTITLE = "3,232 of 3,232 counties drawn; 3,144 scored, 88 territory counties Insufficient Data"
# Exact FEMA attribution / non-endorsement wording (review/methodology_fixes.md §9).
ATTRIBUTION = ("Source: FEMA National Risk Index v1.20 (December 2025), county table.  "
               "Boundaries: U.S. Census Bureau cartographic boundary files (2017 base; "
               "2024 for Connecticut planning regions and Alaska Chugach/Copper River), "
               "via us-atlas TopoJSON + Census GENZ2024.  "
               "This product uses the Federal Emergency Management Agency's National Risk Index "
               "dataset API or downloadable datasets but is not endorsed by FEMA. The Federal "
               "Government or FEMA cannot vouch for the data or analyses derived from these data "
               "after the data have been retrieved from the Agency's website(s).")
COVERAGE = ("Coverage: all 3,232 NRI county records are drawn. Insets (not to scale): Alaska, Hawaii, "
            "Puerto Rico, U.S. Virgin Islands, Guam, Northern Mariana Islands and American Samoa — "
            "every territory county is shown. Superseded 2017 polygons (8 historic Connecticut counties, "
            "Valdez-Cordova) and 69085 Northern Islands (no NRI record) are excluded.")
BASELINE = ("Historical baseline, not a climate forecast: scores are built mainly from past hazard "
            "records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not "
            "project future climate conditions.")
ROUNDING = ("Rounding: money to 3 significant figures, percentiles to 0.1, shares to 0.1%; components may "
            "not sum to totals after rounding. FEMA publishes no confidence intervals — small rank "
            "differences are noise. Dollars are Dec 2024 dollars.")


def score_str(v) -> str:
    """The single score/percentile display formatter: 1 decimal, decimal
    half-up, rounded ONCE from the full-precision source value —
    identical to the app's fmtScore (app/index.html) and to score_str
    in scripts/make_charts.py. Scores here come from
    data/processed/counties.json, which stores full source precision
    (no intermediate rounding; red team round 5, R5-2 — the old 2 dp
    storage double-rounded e.g. Suffolk Tornado 74.745547... via 74.75
    to "74.8" instead of "74.7"). repr() gives the shortest decimal
    that round-trips the binary float, so an exact .x5 half displays
    up (94.05 -> "94.1"). Never use f"{v:.1f}" for a score: it rounds
    half-even on the binary float.
    """
    return str(Decimal(repr(float(v))).quantize(Decimal("0.1"),
                                                 rounding=ROUND_HALF_UP))


# ---------------------------------------------------------------- TopoJSON
def decode_arcs(topo):
    """Delta-decode + dequantize every arc to a list of (lon, lat) tuples."""
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    arcs = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx
            y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    return arcs


def ring_points(ring, arcs):
    """Stitch a ring's arcs (negative index = reversed arc ~i) into one point list."""
    pts = []
    for idx in ring:
        arc = arcs[idx] if idx >= 0 else list(reversed(arcs[~idx]))
        pts.extend(arc[1:] if pts else arc)
    return pts


def geometry_rings(geom, arcs):
    """Yield exterior+holes rings (lon/lat) for a Polygon/MultiPolygon geometry."""
    polys = [geom["arcs"]] if geom["type"] == "Polygon" else geom["arcs"]
    for poly in polys:
        for ring in poly:
            yield ring_points(ring, arcs)


def geojson_rings(geom):
    """Yield exterior+holes rings (lon/lat) for a GeoJSON Polygon/MultiPolygon."""
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    for poly in polys:
        for ring in poly:
            yield [(float(lon), float(lat)) for lon, lat in ring]


# ---------------------------------------------------------------- projection
def albers(lon, lat, lon0, lat0, lat1, lat2):
    """Albers equal-area conic projection (degrees in, unitless x/y out)."""
    p, p0, p1, p2 = map(math.radians, (lat, lat0, lat1, lat2))
    n = 0.5 * (math.sin(p1) + math.sin(p2))
    theta = n * math.radians(lon - lon0)
    c = math.cos(p1) ** 2 + 2 * n * math.sin(p1)
    rho = math.sqrt(max(c - 2 * n * math.sin(p), 0.0)) / n
    rho0 = math.sqrt(max(c - 2 * n * math.sin(p0), 0.0)) / n
    return rho * math.sin(theta), rho0 - rho * math.cos(theta)


# panel -> (lon0, lat0, lat1, lat2)
PROJECTIONS = {
    "conus": (-96.0, 37.5, 29.5, 45.5),
    "ak":    (-154.0, 50.0, 55.0, 65.0),
    "hi":    (-157.0, 13.0, 8.0, 18.0),
    "pr":    (-66.5, 18.0, 17.0, 19.0),
    "vi":    (-64.85, 18.0, 17.0, 19.0),
    "gu":    (144.8, 13.45, 12.5, 14.5),
    "mp":    (145.6, 15.0, 14.0, 16.0),
    "as":    (-170.0, -14.3, -15.3, -13.3),
}
PANEL_OF_PREFIX = {"02": "ak", "15": "hi", "72": "pr", "78": "vi",
                   "66": "gu", "69": "mp", "60": "as"}


def project_ring(ring, panel):
    lon0, lat0, lat1, lat2 = PROJECTIONS[panel]
    pts = []
    for lon, lat in ring:
        if panel == "ak" and lon > 0:      # Aleutians cross the antimeridian
            lon -= 360.0
        pts.append(albers(lon, lat, lon0, lat0, lat1, lat2))
    return pts


# ---------------------------------------------------------------- data
def load():
    """Return (state-border geometries, arcs, county geometries, counties).

    County geometries are a unified list of {"id", "rings"} dicts: the 2017
    base minus superseded/no-record polygons, plus the 11 GENZ2024 patch
    counties. Verified to be exactly the 3,232 NRI records.
    """
    topo = json.loads(GEOM_PATH.read_text())
    arcs = decode_arcs(topo)
    counties = {c["fips"]: c for c in json.loads(DATA_PATH.read_text())["counties"]}

    geometries = []
    for geom in topo["objects"]["counties"]["geometries"]:
        if geom["id"] in SUPERSEDED or geom["id"] in NO_NRI_RECORD:
            continue
        geometries.append({"id": geom["id"],
                           "rings": list(geometry_rings(geom, arcs))})
    patch = json.loads(PATCH_PATH.read_text())
    patch_ids = []
    for feat in patch["features"]:
        fips = str(feat.get("id") or feat["properties"]["FIPS"]).zfill(5)
        patch_ids.append(fips)
        geometries.append({"id": fips, "rings": list(geojson_rings(feat["geometry"]))})

    drawn_ids = [g["id"] for g in geometries]
    assert len(drawn_ids) == len(set(drawn_ids)), "duplicate drawn geometry ids"
    assert set(drawn_ids) == set(counties), (
        f"drawn {len(drawn_ids)} vs NRI {len(counties)}; "
        f"missing {sorted(set(counties) - set(drawn_ids))}, "
        f"extra {sorted(set(drawn_ids) - set(counties))}")
    assert not (set(drawn_ids) & SUPERSEDED), "superseded polygon still drawn"
    assert not (set(drawn_ids) & NO_NRI_RECORD), "no-record polygon still drawn"
    assert len(patch_ids) == 11 and set(patch_ids) <= set(drawn_ids)
    return topo["objects"]["states"]["geometries"], arcs, geometries, counties, patch_ids


def flood_eal(c):
    """Combined inland + coastal flood EAL ($/yr), all 3,232 records.

    Inland EAL is published for every county, including the 88 territory
    counties (which lack a risk score only); coastal EAL is published for
    588 counties. Coastal 'Not Applicable' (2,644 counties, EAL null)
    adds no coastal component — combined flood there is the inland value
    alone, a defined absence rather than missing data.
    """
    inland = c["hazards"]["ifld"]["eal"]
    assert inland is not None, c["fips"]
    coastal = c["hazards"]["cfld"]["eal"]
    return inland + (coastal if coastal is not None else 0)


def flood_per_capita(c):
    """Combined flood EAL per resident ($/person/yr), all 3,232 records."""
    v = flood_eal(c)
    return None if v is None else v / c["population"]


def flood_component_split():
    """National flood-EAL component shares from the pinned NRI county CSV.

    Coastal flooding models no agriculture component, so agriculture is
    inland-only. Population equivalence is expected fatality-equivalents
    monetized at $13.7M each (FEMA convention). All 3,232 records,
    matching the combined-flood convention (territory flood EAL is
    published; those counties lack a risk score only).
    """
    with CSV_PATH.open(newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 3232, len(rows)

    def total(col):
        return sum(float(r[col]) for r in rows if r.get(col) not in ("", "NA", None))

    parts = {
        "buildings": total("IFLD_EALB") + total("CFLD_EALB"),
        "agriculture": total("IFLD_EALA"),
        "pop_equiv_dollars": total("IFLD_EALPE") + total("CFLD_EALPE"),
        "pop_equiv_persons": total("IFLD_EALP") + total("CFLD_EALP"),
        "total": total("IFLD_EALT") + total("CFLD_EALT"),
    }
    component_sum = parts["buildings"] + parts["agriculture"] + parts["pop_equiv_dollars"]
    # Source rounding: components sum to the total within a few dollars.
    assert abs(component_sum - parts["total"]) < 100.0, (component_sum, parts["total"])
    return parts


# ---------------------------------------------------------------- drawing
def draw_panel(ax, states, arcs, geometries, counties, panel, classify):
    """classify(county) -> (facecolor, hatch). Returns Suffolk ring pts if in panel."""
    fills, colors, hatches = [], [], []
    suffolk = []
    for geom in geometries:
        if PANEL_OF_PREFIX.get(geom["id"][:2], "conus") != panel:
            continue
        county = counties[geom["id"]]  # load() verified drawn ids == NRI records
        color, hatch = classify(county)
        for ring in geom["rings"]:
            pts = project_ring(ring, panel)
            if len(pts) < 3:
                continue
            fills.append(MplPolygon(pts, closed=True))
            colors.append(color)
            hatches.append(hatch)
            if geom["id"] == "36103":
                suffolk.append(pts)
    coll = PatchCollection(fills, facecolors=colors, edgecolors=BG, linewidths=0.12)
    ax.add_collection(coll)
    # hatching needs its own pass (PatchCollection hatch is per-collection in practice)
    hatched = [p for p, h in zip(fills, hatches) if h]
    if hatched:
        hc = PatchCollection(hatched, facecolors="none", edgecolors=NO_DATA_HATCH,
                             linewidths=0.0, hatch="///")
        ax.add_collection(hc)
    # state borders on top (skipped for MP: the 2017 state outline includes
    # Northern Islands, which has no NRI record and is not drawn)
    if panel != "mp":
        borders = []
        for geom in states:
            if PANEL_OF_PREFIX.get(geom["id"], "conus") != panel:
                continue
            for ring in geometry_rings(geom, arcs):
                pts = project_ring(ring, panel)
                if len(pts) >= 3:
                    borders.append(MplPolygon(pts, closed=True))
        ax.add_collection(PatchCollection(borders, facecolors="none",
                                          edgecolors="#c7d7e8", linewidths=0.55, alpha=0.55))
    if suffolk:  # case-study county outline
        ax.add_collection(PatchCollection(
            [MplPolygon(p, closed=True) for p in suffolk],
            facecolors="none", edgecolors=WHITE, linewidths=1.6, zorder=6))
    ax.set_aspect("equal")
    ax.autoscale_view()
    ax.axis("off")
    return suffolk


def annotate_suffolk(ax, suffolk, label, dx=0.045, dy=-0.105, fontsize=11.5,
                     ha="left"):
    xs = [x for ring in suffolk for x, _ in ring]
    ys = [y for ring in suffolk for _, y in ring]
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    ax.annotate(label, xy=(cx, cy), xytext=(cx + dx, cy + dy),
                fontsize=fontsize, color=WHITE, fontweight="bold", ha=ha, va="center",
                zorder=7,
                arrowprops=dict(arrowstyle="-", color=WHITE, lw=1.1,
                                connectionstyle="arc3,rad=0.15"),
                bbox=dict(boxstyle="round,pad=0.35", facecolor=PANEL,
                          edgecolor=TEAL, linewidth=0.9))


def make_map(filename, title, subtitle2, classify, legend_items, legend_title,
             legend_note, suffolk_label):
    states, arcs, geometries, counties, _ = load()
    fig = plt.figure(figsize=(16, 9.6))        # 3200 x 1920 px at dpi=200
    fig.patch.set_facecolor(BG)

    fig.text(0.035, 0.970, title, fontsize=27, fontweight="bold", color=WHITE,
             ha="left", va="top")
    fig.text(0.035, 0.926, SUBTITLE + "  •  " + subtitle2, fontsize=14,
             color=MUTED, ha="left", va="top")
    fig.patches.append(plt.Rectangle((0.035, 0.898), 0.93, 0.0035,
                                     transform=fig.transFigure, facecolor=TEAL,
                                     edgecolor="none", clip_on=False, zorder=5))

    main = fig.add_axes([0.02, 0.255, 0.96, 0.630])
    suffolk = draw_panel(main, states, arcs, geometries, counties, "conus", classify)
    main.set_xlim(main.get_xlim()); main.set_ylim(main.get_ylim())
    if suffolk:
        annotate_suffolk(main, suffolk, suffolk_label)

    insets = [("ak", [0.035, 0.265, 0.185, 0.165], "Alaska", 11),
              ("hi", [0.235, 0.265, 0.105, 0.095], "Hawaii", 11),
              ("pr", [0.505, 0.260, 0.125, 0.070], "Puerto Rico", 11),
              ("vi", [0.718, 0.278, 0.070, 0.065], "U.S. Virgin Islands", 9),
              ("gu", [0.796, 0.278, 0.042, 0.070], "Guam", 9),
              ("mp", [0.846, 0.278, 0.042, 0.070], "N. Mariana Is.", 9),
              ("as", [0.896, 0.285, 0.082, 0.050], "American Samoa", 9)]
    for panel, rect, name, title_size in insets:
        ax = fig.add_axes(rect)
        draw_panel(ax, states, arcs, geometries, counties, panel, classify)
        ax.set_title(name, fontsize=title_size, color=MUTED, pad=2)

    # legend: one horizontal row of swatches above the footer
    handles = [Patch(facecolor=c, edgecolor=NO_DATA_HATCH if h else GRID,
                     hatch=h, label=lab.replace("$", r"\$")) for lab, c, h in legend_items]
    leg = fig.legend(handles=handles, loc="lower center",
                     bbox_to_anchor=(0.5, 0.192), ncol=len(handles), frameon=False,
                     fontsize=11.5, handlelength=1.4, handleheight=1.4,
                     columnspacing=1.1, handletextpad=0.45, title=legend_title.replace("$", r"\$"),
                     title_fontsize=12.5)
    leg.get_title().set_color(WHITE)
    leg.get_title().set_fontweight("bold")
    for txt in leg.get_texts():
        txt.set_color(MUTED)

    import textwrap
    note_lines = textwrap.wrap(legend_note, 168)
    assert len(note_lines) <= 3, f"legend note wraps to {len(note_lines)} lines; footer holds 3"
    note = "\n".join(note_lines)
    fig.text(0.5, 0.178, note.replace("$", r"\$"), fontsize=10.5, color=MUTED,
             ha="center", va="top", linespacing=1.35)
    fig.text(0.035, 0.120, "\n".join(textwrap.wrap(ATTRIBUTION, 212)),
             fontsize=9.0, color=FAINT, ha="left", va="top", linespacing=1.3)
    fig.text(0.035, 0.006,
             "\n".join(textwrap.wrap(COVERAGE + "  " + BASELINE + "  " + ROUNDING, 228)),
             fontsize=8.3, color=FAINT, ha="left", va="bottom", linespacing=1.3)
    fig.text(0.965, 0.970, "U.S. Climate &\nFlood Risk Atlas", fontsize=13,
             color=TEAL, ha="right", va="top", fontweight="bold", linespacing=1.25)

    path = OUT / filename
    fig.savefig(path, dpi=200)
    plt.close(fig)
    print(f"wrote {path.relative_to(ROOT)}  ({path.stat().st_size:,} bytes)")
    return counties


# ---------------------------------------------------------------- map 1: risk score
RISK_BINS = [(0, 20), (20, 40), (40, 60), (60, 80), (80, 90), (90, 95), (95, 100.01)]
RISK_LABELS = ["0–<20", "20–<40", "40–<60", "60–<80", "80–<90", "90–<95", "95–100"]


def risk_classify(county):
    score = county["overall"]["riskScore"]  # FEMA RISK_SCORE, national percentile rank
    if score is None:
        return NO_DATA, "///"  # Insufficient Data — hatched, never zero risk
    for (lo, hi), color in zip(RISK_BINS, RAMP7):
        if lo <= score < hi:
            return color, None
    return RAMP7[-1], None


# ---------------------------------------------------------------- map 2: flood EAL
FLOOD_BINS = [0, 1e5, 1e6, 5e6, 1.5e7, 4e7, 1e8, 3e8, float("inf")]
FLOOD_LABELS = ["<$100K", "$100K–<$1M", "$1M–<$5M", "$5M–<$15M",
                "$15M–<$40M", "$40M–<$100M", "$100M–<$300M", "≥$300M"]


def flood_classify(county):
    v = flood_eal(county)
    if v is None:  # no published flood EAL (does not occur in v1.20) — hatched
        return NO_DATA, "///"
    for i in range(len(FLOOD_LABELS)):
        if FLOOD_BINS[i] <= v < FLOOD_BINS[i + 1]:
            return RAMP8[i], None
    return RAMP8[-1], None


# Per-resident companion bins ($/person/yr), chosen on the all-record
# distribution (median ~$212 over 3,232 counties) so every bin is populated.
FLOOD_PC_BINS = [0, 50, 100, 200, 350, 600, 1000, 2000, float("inf")]
FLOOD_PC_LABELS = ["<$50", "$50–<$100", "$100–<$200", "$200–<$350",
                   "$350–<$600", "$600–<$1,000", "$1,000–<$2,000", "≥$2,000"]


def flood_pc_classify(county):
    v = flood_per_capita(county)
    if v is None:
        return NO_DATA, "///"
    for i in range(len(FLOOD_PC_LABELS)):
        if FLOOD_PC_BINS[i] <= v < FLOOD_PC_BINS[i + 1]:
            return RAMP8[i], None
    return RAMP8[-1], None


INSETS = [("ak", "Alaska"), ("hi", "Hawaii"), ("pr", "Puerto Rico"),
          ("vi", "U.S. Virgin Is."), ("gu", "Guam"),
          ("mp", "N. Mariana Is."), ("as", "American Samoa")]
INSET_SHORT = {"ak": "AK", "hi": "HI", "pr": "PR", "vi": "VI", "gu": "GU",
               "mp": "MP", "as": "AS"}


def make_flood_map(counties, suffolk_label_abs, suffolk_label_pc, note):
    """Two-panel flood map: absolute EAL (left) + per-resident (right).

    The normalized companion panel is required so the absolute choropleth
    (which rewards exposure/population) is never read alone. Both panels
    colour all 3,232 counties by their published flood EAL (the 88
    territory counties included; they are hatched only on the risk-score
    map); territory insets are drawn under each panel.
    """
    import textwrap
    states, arcs, geometries, counties, _ = load()
    fig = plt.figure(figsize=(16, 9.6))        # 3200 x 1920 px at dpi=200
    fig.patch.set_facecolor(BG)
    fig.text(0.035, 0.972, "Flood Expected Annual Loss by County — Absolute vs Per Resident",
             fontsize=25, fontweight="bold", color=WHITE, ha="left", va="top")
    fig.text(0.035, 0.928,
             "Combined flood (inland + coastal) EAL for all 3,232 counties; "
             "88 territory counties coloured by published flood EAL (no risk score)",
             fontsize=13.5, color=MUTED, ha="left", va="top")
    fig.patches.append(plt.Rectangle((0.035, 0.902), 0.93, 0.0035,
                                     transform=fig.transFigure, facecolor=TEAL,
                                     edgecolor="none", clip_on=False, zorder=5))
    pc_vals = sorted(flood_per_capita(c) for c in counties.values()
                     if flood_per_capita(c) is not None)
    median_pc = (pc_vals[len(pc_vals) // 2 - 1] + pc_vals[len(pc_vals) // 2]) / 2
    panels = [(0.012, flood_classify, suffolk_label_abs,
               "A. Absolute ($/yr) — favours populous, high-exposure counties", "left"),
              (0.508, flood_pc_classify, suffolk_label_pc,
               f"B. Per resident ($/person/yr) — normalized "
               f"(median ${median_pc:,.0f}, n=3,232)", "right")]
    for x0, classify, label, panel_title, annot_ha in panels:
        fig.text(x0 + 0.008, 0.892, panel_title.replace("$", r"\$"),
                 fontsize=12, color=WHITE, fontweight="bold",
                 ha="left", va="top")
        main = fig.add_axes([x0, 0.415, 0.48, 0.455])
        suffolk = draw_panel(main, states, arcs, geometries, counties,
                             "conus", classify)
        main.set_xlim(main.get_xlim()); main.set_ylim(main.get_ylim())
        if suffolk:
            # Right panel box goes left of the point so it stays on-canvas.
            annotate_suffolk(main, suffolk, label,
                             dx=0.035 if annot_ha == "left" else -0.03,
                             dy=-0.115, fontsize=10.5, ha=annot_ha)
        # territory/AK/HI insets in a strip under each panel (not to scale)
        widths = [0.115, 0.075, 0.085, 0.055, 0.045, 0.045, 0.06]
        ix = x0 + 0.004
        for (panel, _name), w in zip(INSETS, widths):
            ax = fig.add_axes([ix, 0.345, w, 0.058])
            draw_panel(ax, states, arcs, geometries, counties, panel, classify)
            ax.set_title(INSET_SHORT[panel], fontsize=8.5, color=MUTED, pad=1)
            ix += w + 0.004
    # legends: one per panel, numbered bins with counts (all 3,232 coloured)
    all_counties = list(counties.values())
    abs_counts = [sum(1 for c in all_counties
                      if FLOOD_BINS[i] <= flood_eal(c) < FLOOD_BINS[i + 1])
                  for i in range(len(FLOOD_LABELS))]
    pc_counts = [sum(1 for c in all_counties
                     if FLOOD_PC_BINS[i] <= flood_per_capita(c) < FLOOD_PC_BINS[i + 1])
                 for i in range(len(FLOOD_PC_LABELS))]
    assert sum(abs_counts) == sum(pc_counts) == 3232
    print("flood absolute bin counts (all 3,232):",
          dict(zip(FLOOD_LABELS, abs_counts)))
    print("flood per-capita bin counts (all 3,232):",
          dict(zip(FLOOD_PC_LABELS, pc_counts)))
    for cx, labels, counts, title in (
            (0.252, FLOOD_LABELS, abs_counts,
             "Combined flood EAL ($/yr), n=3,232 counties"),
            (0.748, FLOOD_PC_LABELS, pc_counts,
             "Combined flood EAL per resident ($/person/yr), n=3,232 counties")):
        items = [(f"{i + 1}: {lab} (n={n:,})", col, None)
                 for i, (lab, col, n) in enumerate(zip(labels, RAMP8, counts))]
        handles = [Patch(facecolor=c, edgecolor=NO_DATA_HATCH if h else GRID,
                         hatch=h, label=lab.replace("$", r"\$"))
                   for lab, c, h in items]
        leg = fig.legend(handles=handles, loc="upper center",
                         bbox_to_anchor=(cx, 0.335), ncol=3, frameon=False,
                         fontsize=9.3, handlelength=1.3, handleheight=1.3,
                         columnspacing=1.0, handletextpad=0.4,
                         title=title.replace("$", r"\$"), title_fontsize=11)
        leg.get_title().set_color(WHITE)
        leg.get_title().set_fontweight("bold")
        for txt in leg.get_texts():
            txt.set_color(MUTED)
    note_lines = textwrap.wrap(note, 190)
    assert len(note_lines) <= 3, f"flood note wraps to {len(note_lines)} lines"
    fig.text(0.5, 0.205, "\n".join(note_lines).replace("$", r"\$"),
             fontsize=10, color=MUTED, ha="center", va="top", linespacing=1.35)
    fig.text(0.035, 0.128, "\n".join(textwrap.wrap(ATTRIBUTION, 205)),
             fontsize=9.3, color=FAINT, ha="left", va="top", linespacing=1.35)
    fig.text(0.035, 0.008,
             "\n".join(textwrap.wrap(COVERAGE + "  " + BASELINE + "  " + ROUNDING, 218)),
             fontsize=8.6, color=FAINT, ha="left", va="bottom", linespacing=1.35)
    path = OUT / "national_flood_eal_map.png"
    fig.savefig(path, dpi=200)
    plt.close(fig)
    print(f"wrote {path.relative_to(ROOT)}  ({path.stat().st_size:,} bytes)")


def main():
    states, arcs, geometries, counties, patch_ids = load()
    drawn_ids = [g["id"] for g in geometries]
    scored = [c for c in counties.values() if c["overall"]["riskScore"] is not None]
    insufficient = [c for c in counties.values() if c["overall"]["riskScore"] is None]
    by_panel = {}
    for fips in drawn_ids:
        panel = PANEL_OF_PREFIX.get(fips[:2], "conus")
        by_panel[panel] = by_panel.get(panel, 0) + 1
    print(f"geometry: {len(drawn_ids)} counties drawn of {len(counties)} NRI records; "
          f"patch counties drawn: {len(patch_ids)} {sorted(patch_ids)}; "
          f"superseded dropped: {sorted(SUPERSEDED)}; no-record excluded: {sorted(NO_NRI_RECORD)}")
    print(f"drawn by panel: {dict(sorted(by_panel.items()))} (sum {sum(by_panel.values())})")
    print(f"NRI records: {len(counties)}; scored (riskScore): {len(scored)}; "
          f"Insufficient Data (hatched on risk map): {len(insufficient)}")
    assert len(drawn_ids) == 3232 and len(scored) == 3144 and len(insufficient) == 88
    assert all(c["overall"]["riskRating"] == "Insufficient Data" for c in insufficient)

    suffolk = counties["36103"]
    suffolk_score = suffolk["overall"]["riskScore"]
    suffolk_rank = 1 + sum(1 for c in scored if c["overall"]["riskScore"] > suffolk_score)
    ratings = {}
    for c in counties.values():
        ratings[c["overall"]["riskRating"]] = ratings.get(c["overall"]["riskRating"], 0) + 1
    print(f"Suffolk riskScore {suffolk_score} rating {suffolk['overall']['riskRating']!r} "
          f"rank #{suffolk_rank} of {len(scored)} scored; ratings: {ratings}")

    risk_counts = [sum(1 for c in scored if lo <= c["overall"]["riskScore"] < hi)
                   for lo, hi in RISK_BINS]
    print("risk bin counts (3,144 scored, all drawn):", dict(zip(RISK_LABELS, risk_counts)),
          "sum", sum(risk_counts))
    make_map(
        "national_risk_percentile_map.png",
        "Overall Natural-Hazard Risk Percentile by County",
        "all 18 hazards combined (FEMA RISK_SCORE)",
        risk_classify,
        [(f"{i + 1}: {lab}", col, None)
         for i, (lab, col) in enumerate(zip(RISK_LABELS, RAMP7))]
        + [("Insufficient Data (88)", NO_DATA, "///")],
        "Overall risk score — national percentile rank (0–100), relative, not a probability",
        "Percentile definition: a score of 90 means higher modeled overall risk than about 90% of the "
        "3,144 scored counties (denominator: 3,144 of 3,232 drawn) — a rank, not a probability. "
        "FEMA ratings are not quintiles: only 17 counties are “Very High” and 162 “Relatively High” "
        f"(Suffolk {score_str(suffolk_score)} = “Relatively High”, #{suffolk_rank} of 3,144), while 1,345 are “Very Low”. "
        "Purple hatched = 88 territory counties, Insufficient Data (no score — not zero risk). "
        "No EAL is shown on this map, so no EAL component split applies.",
        f"Suffolk County, NY\n{score_str(suffolk_score)} percentile — “Relatively High”\n"
        f"#{suffolk_rank} of 3,144 scored",
    )

    split = flood_component_split()
    json_total = sum(flood_eal(c) for c in counties.values())
    print(f"combined flood EAL total (all 3,232 records): ${json_total:,.0f}/yr "
          f"(counties.json); CSV total ${split['total']:,.0f}/yr; components: buildings "
          f"${split['buildings']:,.0f} ({split['buildings'] / split['total']:.1%}), agriculture "
          f"${split['agriculture']:,.0f} ({split['agriculture'] / split['total']:.1%}), population "
          f"equivalence ${split['pop_equiv_dollars']:,.0f} "
          f"({split['pop_equiv_dollars'] / split['total']:.1%}, "
          f"{split['pop_equiv_persons']:.1f} fatality-equivalents/yr)")
    assert abs(json_total - split["total"]) < 3232  # counties.json rounds to whole dollars
    # Territory flood EAL is published; only the risk score is missing.
    assert all(flood_eal(c) is not None for c in insufficient)
    inland_n = sum(1 for c in counties.values()
                   if c["hazards"]["ifld"]["eal"] is not None)
    coastal_n = sum(1 for c in counties.values()
                    if c["hazards"]["cfld"]["eal"] is not None)
    coastal_na = sum(1 for c in counties.values()
                     if c["hazards"]["cfld"]["rating"] == "Not Applicable")
    print(f"flood denominators (all records): inland EAL n={inland_n}; coastal EAL "
          f"n={coastal_n}; coastal Not Applicable n={coastal_na}; "
          f"territory counties coloured by published flood EAL n={len(insufficient)}")
    assert (inland_n, coastal_n, coastal_na) == (3232, 588, 2644)
    suf_flood = flood_eal(suffolk)
    suf_flood_rank = 1 + sum(1 for c in counties.values()
                             if flood_eal(c) > suf_flood)
    suf_pc = flood_per_capita(suffolk)
    pc_sorted = sorted(flood_per_capita(c) for c in counties.values())
    median_pc = (pc_sorted[len(pc_sorted) // 2 - 1]
                 + pc_sorted[len(pc_sorted) // 2]) / 2
    print(f"Suffolk combined flood ${suf_flood:,.0f}/yr rank #{suf_flood_rank} "
          f"of 3,232 counties; ${suf_pc:,.0f}/person/yr vs median county "
          f"${median_pc:,.0f}/person/yr (n=3,232)")
    make_flood_map(
        counties,
        f"Suffolk County, NY\n${suf_flood / 1e6:.0f}M/yr, #{suf_flood_rank} of 3,232",
        f"Suffolk County, NY\n${suf_pc:,.0f}/person/yr\n(median ${median_pc:,.0f}, n=3,232)",
        f"Convention: combined flood EAL coloured/ranked over all 3,232 counties; the 88 territory "
        f"counties have published flood EAL and are included (hatched only on the risk-score map). "
        f"Component split (all 3,232): ${split['total'] / 1e9:.1f}B/yr = buildings "
        f"{split['buildings'] / split['total']:.1%}, agriculture {split['agriculture'] / split['total']:.1%} "
        f"(inland only), population equivalence {split['pop_equiv_dollars'] / split['total']:.1%} "
        f"(~{split['pop_equiv_persons']:.0f} fatality-equivalents/yr at $13.7M each — not property damage). "
        f"Denominators: inland EAL n=3,232; coastal EAL "
        f"n=588; coastal \u201cNot Applicable\u201d n=2,644 (combined = inland alone there). "
        f"Atlas-derived; excludes hurricane-attributed flood damage; insets not to scale.",
    )

if __name__ == "__main__":
    main()
