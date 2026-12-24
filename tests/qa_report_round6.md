# QA Report — Round 6

- **Date:** 2026-12-23
- **Scope:** (1) run `tests/test_atlas.py`; (2) static inspection of `app/index.html` for the pre-load guard, Suffolk RESL display `94.1`, territory insets, and mobile CSS at 390 px.
- **Method:** test-suite execution + static code/CSS inspection only. No browser rendering was performed, so visual claims (actual pixel overlap, CDN behaviour at runtime, real-device layout) are explicitly marked unverified below.
- **File under test:** `app/index.html` — 1,490 lines, 78,907 bytes (78,651 characters), md5 `d64c5927e5b1a67cd222c389e72eabf9`, unmodified during this QA round. No code was edited; this report is the only file written.

## Verdict summary

| # | Check | Verdict |
|---|-------|---------|
| 1 | `tests/test_atlas.py` full suite | **PASS** — 45 tests, OK |
| 2 | Pre-load guard (controls inert before data loads) | **PASS** (static) |
| 3 | Suffolk RESL displays `94.1` | **PASS** (static + data + test pin) |
| 4 | Territory insets (PR/VI/GU/MP/AS) | **PASS** (static; runtime rendering unverified) |
| 5 | Mobile layout at 390 px | **PASS with caveats** (static; no horizontal-overflow source found, but inset labels are illegibly small at that width — see §5) |

---

## 1. Test suite — PASS

Command: `python3 tests/test_atlas.py` from the project root.

```
Ran 45 tests in 11.025s

OK
```

Evidence highlights from the suite's own `[qa]` output:

- Suffolk exact: `riskScore 97.32824427480917`, `reslScore 94.05216284987277`, inland-flood EAL `$193,341,419`.
- `R5-2 display: half-up(stored, 1dp) == half-up(raw CSV, 1dp) for all 57,314 scores`.
- `R5-2 Suffolk pins: tornado stored=74.74554707379136 -> 74.7, RESL stored=94.05216284987277 -> 94.1`.
- Geometry: `base 3231 - superseded 9 + patch 11 = 3232/3232 NRI counties`.
- Null handling: `88 insufficient-data counties + 11,849 Not Applicable hazard cells all null`.
- Publishable-text guards (attribution phrase, no placeholders, no falsified territory rationale) all pass.

No failures, errors, or skips.

## 2. Pre-load guard — PASS (static)

The B4 guard is implemented in four independent layers, so no single failure re-opens the old "legend of `—` placeholders" bug:

1. **Hidden app shell:** `<main id="app" hidden>` (line 253). The whole control/map/report area is not rendered until load succeeds; it is unhidden only at line 1455, after `state.loaded = true` (1453) and `setControlsEnabled(true)` (1454). On error it is re-hidden (1465).
2. **Disabled in markup:** the three metric buttons (`metric-score/eal/ealpc`, lines 264–266) and the Suffolk button (line 273) carry `disabled` in the HTML itself, before any JS runs. Disabled styling (opacity/cursor) is at lines 122–123. Hazard chips cannot be clicked pre-load because they do not exist yet — `buildHazardSwitcher()` is only called inside the successful-load branch (line 1445).
3. **State gate + queue:** `state.loaded` starts `false` (line 459) and `load()` resets it and disables controls at entry (lines 1413–1414). `setHazard()` / `setMetric()` return early when `!state.loaded`, queuing the choice in `pendingHazard` / `pendingMetric` instead of rendering (lines 789, 800). The Suffolk button handler is a no-op pre-load (line 1481). Queued choices are applied before the first render (lines 1437–1442), and because `buildHazardSwitcher()` (1445) and `syncMetricButtons()` run after that, the pressed-state UI matches the queued choice on first paint.
4. **Failure path stays guarded:** the `.catch` branch sets `state.loaded = false`, disables controls, and hides the app (lines 1463–1465); a retry re-enters `load()`, which re-applies the guard. A missing D3/topojson CDN script also bails out before any render (lines 1415–1419) with controls still disabled.

Residual notes (not failures):

- Zoom buttons and the search input are not individually `disabled`, but they live inside the hidden `<main>` and their handlers are only wired up during/after a successful load (`buildMap` zoom handlers; `setupSearch()` at line ~1447), so they are inert pre-load.
- The queue is only reachable programmatically (disabled buttons can't be user-clicked); that is the intended defence-in-depth, correctly documented at lines 768–771.

## 3. Suffolk RESL `94.1` — PASS

- **Source value:** `data/processed/counties.json`, Suffolk County (FIPS 36103), `overall.reslScore = 94.05216284987277`, `reslRating = "Very High"` — full precision, not pre-rounded.
- **Rounding:** decimal half-up to 1 dp of 94.052162… is **94.1** (verified independently with `Decimal.quantize(..., ROUND_HALF_UP)` during this round, and pinned by `test_suffolk_tornado_and_resl_display_pinned`).
- **Render path:** the report card prints `fmtScore(o.reslScore)` (line 1233), i.e. the value is computed from data at runtime. `fmtScore` (line 506) implements decimal half-up on the shortest round-trip decimal string rather than binary-float `toFixed(1)`; for 94.052… the hundredths digit is 5, so tenths rounds 0 → 1, giving `94.1`.
- **Not hard-coded:** the only literal `94.1` in `app/index.html` is inside the explanatory comment at line 496. There is no hard-coded RESL figure in markup that could drift from the data.
- Suffolk is auto-selected on load (line 1459), so this is the value a visitor sees in the default report card: "Community resilience (RESL percentile, n=3,144) — 94.1 · Very High".

## 4. Territory insets — PASS (static; rendering unverified)

- **Projection:** `d3-composite-projections@2.0.0` is loaded (line 360) specifically because `d3-geo-projection@4.0.0` does not export `geoAlbersUsaTerritories` (comment lines 357–359). `buildMap` checks `typeof d3.geoAlbersUsaTerritories === "function"` before using it (line 847) and fits it to the 975×610 frame (line 849), setting `territoriesShown = true`.
- **Callouts:** four dashed callout boxes with halo labels — `PR-VI` (prefixes 72/78, separate PR and VI labels), `MP` (69), `GU` (66), `AS` (60) — defined at lines 908–922. Box positions are computed from the actual projected geometry bounds (`state.path.bounds`, lines 923–933), never hard-coded coordinates; a minimum size of 38×22 viewBox units is enforced and boxes are clamped inside the frame (lines 945–947). CSS (lines 117–121): dashed teal stroke, `pointer-events:none`, so county hover/click passes through; labels carry `paint-order:stroke` halos.
- **Data present to draw:** `counties.json` contains 88 territory records (PR 78, VI 3, GU 1, MP 3, AS 3), matching the coverage note's statement that these are Insufficient Data overall.
- **Honest degradation:** if the territories projection is unavailable, the fallback is `geoAlbersUsa` and the coverage note explicitly states the five territories are **NOT shown** (lines 1006–1008) rather than silently dropping them. If a territory's geometry is absent, its callout is skipped (line 939). Each callout `<title>` and the coverage note state "inset placement is not geography" (lines 910–921, 1001–1005).

Residual risks (static inspection cannot settle these):

- Whether the CDN build actually exports `geoAlbersUsaTerritories` at runtime, and whether labels (offsets up to ±26 viewBox units, e.g. GU `dx:26`, AS `dy:24`) stay inside the frame and clear of neighbouring geometry — label positions are **not clamped**, only the boxes are. Needs one rendered screenshot at default zoom to confirm.
- Callouts live inside the zoom `<g>`, so they scale with zoom; at high zoom the boxes/labels will be large relative to the counties. Acceptable annotation behaviour, but worth a visual check.

## 5. Mobile 390 px CSS — PASS with caveats (static)

Breakpoints: `@media (max-width:1180px)` (line 213) and `@media (max-width:680px)` (line 218). At 390 px both apply; the 680 block wins where they conflict. Viewport meta is present (line 5) and `*{box-sizing:border-box}` (line 17) makes the arithmetic below exact.

Computed layout at 390 px:

| Element | Rule | Result at 390 px |
|---|---|---|
| Header / footer / status | side padding 14 px (line 220) | content width 362 px |
| `.stats` | 2 columns (line 216; no 1-column rule at 680) | 2 × 174 px cards, labels wrap |
| `main` | 1 column, padding 12/14 px (line 219) | content width 362 px |
| `.card` | padding 16 px | inner width 330 px |
| Map SVG | `width:100%; height:auto`, viewBox 975×610 (lines 95, 284) | 334 × ~209 px |
| `.big-row` | stays 2 columns (line 152) | 2 × 159 px |
| `.bar-row` | `96px 1fr 66px` (line 222) | track = 150 px; labels ellipsis-truncate (line 176) |
| Footer grid | 1 column (line 221) | stacked |
| `#tooltip` | `max-width:280px` (line 128), JS clamps `left ≤ innerWidth − 300` | left ≤ 90 px, right edge ≤ 370 px — fits |
| `h1` | `clamp(1.7rem, 3.4vw, 2.6rem)` (line 35) | 1.7 rem floor, wraps |

No horizontal-overflow source found statically: there are no fixed pixel widths above 362 px in the layout path (the 292 px/348 px desktop grid columns at line 55 are replaced by `1fr` at ≤680 px), chips and the metric toggle use `flex-wrap:wrap` (lines 63, 76) so `white-space:nowrap` labels wrap to a new line instead of overflowing, the legend wraps with a full-width note (lines 106–113), and search results are `left:0; right:0` within their container (line 140).

Caveats:

1. **Territory inset labels are illegible at 390 px.** The SVG scales by 334/975 ≈ 0.34, so the 13 px inset labels render at ≈4.5 px effective size and the minimum callout box at ≈13×7.5 px. The insets are findable only after zooming (zoom buttons/pinch exist). Layout passes; legibility of this one annotation does not. A future fix could enlarge labels under a small-width media query or in JS based on container width — not done here (QA round, no code edits).
2. **Touch targets below 44 px:** hazard chips (~32 px tall: 6 px vertical padding, 0.86 rem font) and zoom buttons (34×34 px, line 102). Usable, but under common mobile guidance.
3. **Map-first ordering:** `order:-1` on `.map-card` (line 215) still applies in the single-column layout, so on mobile the map appears before the hazard switcher. Deliberate-looking, but a first-time mobile visitor sees the map before the controls that change it.
4. **No `overflow-x:hidden` safety net** on `html`/`body`, and `.sr-only` (line 302) has no CSS definition — it relies on its inline `position:absolute;left:-9999px`. Neither causes overflow in the current markup (longest unbreakable strings, e.g. `geoAlbersUsaTerritories` in the coverage note, fit the 330 px card), but any future long unbreakable token would scroll the page sideways.
5. `.stats` staying 2-column means the EAL stat label ("combined modeled expected annual loss/yr, all hazards — …") wraps to several lines in a 174 px card; readable, not broken.

## Not verified in this round

- Actual browser rendering at 390 px or desktop (no screenshot taken; CSS conclusions are arithmetic from the stylesheet).
- Live CDN availability/export shape for `d3-composite-projections@2.0.0`.
- Runtime interaction (hover tooltip, zoom, search) beyond reading the handlers.

## Recommendation

No blocking defects. Before publishing, one rendered check (desktop default zoom + 390 px) to confirm territory label placement (§4) and decide whether the §5.1 inset-label legibility at mobile width needs a fix or is accepted as zoom-to-read.
