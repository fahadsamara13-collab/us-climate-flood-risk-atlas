# Visual QA — Round 5 (agent C2)

Date: 2026-12-23. Scope: independently verify the round-5 app fixes for round-4
bugs B1 (invisible territory insets), B2 (Suffolk RESL 94.0 vs 94.1), B4
(pre-load metric click rendering a "—" legend), plus regression checks
(3,232 paths, console errors, metric/hazard switching, search) and a static
mobile-layout audit. No app/project files were edited; only this report and
`round5_*` screenshots under `tests/qa_screenshots/` were created.

## Method (same as round 4) — and its limits

No standalone headless browser is usable in this VM (round 4 established the
managed Chromium is policy-gated), so this is **not a real-browser pass**.
Fallback, as in round 4: **jsdom** (in `/tmp` only) running the *real*
`app/index.html` inline code + the real CDN scripts it references
(d3 7.9.0, topojson-client 3.1.0, d3-geo-projection 4.0.0,
d3-composite-projections 2.0.0, fetched from jsDelivr) + the real data files
(`data/processed/counties.json`, `maps/counties-10m.json`,
`maps/missing_counties.geojson`), with only `fetch` (served from disk, and
held pending for the pre-load test), `matchMedia`, `ResizeObserver`, and
`scrollIntoView` polyfilled. The app-rendered SVG county paths/fills, callout
rects, and label positions were then rasterized with PIL at 2× (1950×1220)
and visually inspected.

Rasterizer fidelity notes: geometry, fills, callout box coordinates, and
label anchor positions are the app's exact output; hatch patterns, the dashed
callout stroke, label halo, county stroke width, and the flat navy background
(vs the app's radial gradient) are approximations, and labels are rendered in
DejaVu Sans Bold instead of the system font stack. Layout, typography, legend
rendering, and mobile overflow still cannot be pixel-verified this way.

## Screenshots / renders saved (`tests/qa_screenshots/`)

| File | What it is |
|---|---|
| `round5_01_map_overall_score.png` | Overall Risk score map rasterized from app-rendered SVG (1950×1220), incl. territory callouts/labels |
| `round5_02_map_ifld_eal.png` | Inland Flooding EAL-total map after hazard+metric switching, same method |
| `round5_03_territory_left_mp_gu_as_crop.png` | Enlarged crop of MP/GU/AS callouts (viewBox x 0–150, y 320–475) |
| `round5_04_territory_pr_vi_crop.png` | Enlarged crop of PR/VI callout (viewBox x 855–975, y 515–610) |
| `round5_05_bottom_insets_ak_hi_pr_vi_crop.png` | Bottom strip: AS label, AK/HI insets, PR/VI callout (viewBox y 430–610) |

## Checks — pass/fail

### Round-5 fixes

| Check | Result | Evidence |
|---|---|---|
| B1 territory callout boxes visible, in-frame (PR/VI/GU/MP/AS) | ✅ PASS | 4 `rect.territory-callout` in the rendered SVG (PR+VI share one box by design), all inside the 975×610 viewBox, each fully containing its territory geometry (table below). Visually confirmed in `round5_01/03/04`: dashed teal boxes are clearly findable at default zoom on the left (MP/GU/AS) and bottom-right (PR/VI) |
| B1 territory labels PR/VI/GU/MP/AS visible, in-frame | ✅ PASS | 5 `text.territory-callout-label` elements, one per territory, all with estimated text bboxes inside the frame (tightest: VI right edge ≈968.9, 6.1 units from the edge). Visually legible in full-map render and crops; each label sits next to its own cluster (PR over the PR island, VI over the VI islands, GU right of its box, MP above, AS below) |
| B2 Suffolk RESL shows 94.1 | ✅ PASS | Raw data value `reslScore = 94.05`; report card renders "Community resilience (RESL percentile, n=3,144) **94.1 · Very High**". Formatter spot-checks: 94.05→94.1, 94.04→94.0, 94.15→94.2, 97.25→97.3, 99.95→100.0 (decimal half-up) |
| B4 pre-load metric click produces no "—" legend | ✅ PASS | With `fetch` held pending: metric buttons + Suffolk button are `disabled` in the initial HTML, hazard chips don't exist yet, legend is empty, title is "Overall risk". Clicking the disabled EAL / EAL-per-capita / Suffolk buttons changed nothing. Even bypassing `disabled` programmatically (`setMetric('eal')` + `setHazard('ifld')`) only queued the switch (`pendingMetric='eal'`, `pendingHazard='ifld'`; state/title/legend untouched, no placeholder bins). On load release the queued switch was applied and the first legend rendered with real bins ("EAL total / yr 1 · < $5.8M … 7 · $214M+") |

Territory geometry vs callout box vs label (viewBox units, from the app's own
`path.bounds` and DOM attributes):

| Territory | Counties drawn | Geometry bounds | Callout box | Label (anchor) |
|---|---|---|---|---|
| PR | 78 | x 899.5–954.0, y 560.6–573.3 (54.5×12.7) | PR-VI shared: x 895.5–971.0, y 556.6–582.2 (75.5×25.6) | "PR" at (926.7, 550.9) middle |
| VI | 3 | x 956.7–967.0, y 563.3–578.2 (10.3×14.9) | (same shared box) | "VI" at (968.9, 550.7) end |
| MP | 3 | x 24.2–38.6, y 354.2–379.1 (14.5×24.9) | x 12.4–50.4, y 350.2–383.1 (38×32.9) | "MP" at (31.4, 342.6) middle |
| GU | 1 | x 13.9–20.9, y 388.8–397.3 (6.9×8.6) | x 3.0–41.0, y 382.1–404.1 (38×22) | "GU" at (43.4, 398.1) start |
| AS | 3 | x 8.3–66.4, y 417.0–425.6 (58.2×8.6) | x 4.3–70.4, y 410.3–432.3 (66.2×22) | "AS" at (37.3, 445.3) middle |

Coverage note rendered by the app matches this: "…are shown in labeled insets
with dashed teal callout boxes (PR/VI bottom-right, MP/GU/AS on the left;
inset placement is not geography…)". Each callout also carries a `<title>`
("…inset — placement is not geography"). AK (30 boroughs/census areas,
x 8–250) and HI (5 counties, x 263–371) insets remain drawn and unclipped
(`round5_05`).

### Regression checks

| Check | Result | Evidence |
|---|---|---|
| 3,232 county paths | ✅ PASS (exact) | 3,232 `path.county` in `#map`, 3,232 unique FIPS, `coverage = {drawn: 3232, patchLoaded: true, patchCount: 11, territoriesShown: true}`; 3,234 total paths = 3,232 counties + state-border + nation-border. Overall-score fill census sums to exactly 3,232: ramp bins 314/629/628/472/629/314/158 (=3,144 scored) + 88 `url(#pattern-insufficient)` |
| Console errors | ✅ PASS | Zero console errors and zero warnings (jsdom virtualConsole + `window.onerror`) across both runs: pre-load clicks, load, Suffolk button, all metric switches, 5 hazard switches, and 5 searches |
| Metric switching | ✅ PASS | EAL total: title "Overall Risk — expected annual loss (total)", legend bins $14.8M…$500M+, census sums to 3,232 with no hatch (all counties have overall EAL), ranking retitled "(n=3,232 with a value)", `aria-pressed` follows. EAL per capita: bins $564…$3.34K+, same census shape. Back to Risk score restores percentile legend (n=3,144) and the exact initial census. Inland Flooding + EAL map (`round5_02`) is visibly metro/coastal-concentrated and clearly different from the score map; territory callouts/labels persist across switches (overlay is not re-rendered away) |
| Hazard switching | ✅ PASS | 19 hazard chips (Overall + 18), each labelled with scored-n and enabled after load. Switching verified for Inland Flooding (n=3,144), Coastal Flooding (n=500; census 412 scored-coloured + 2,644 NA hatch + 88 insufficient = 3,232), Hurricane (n=2,397 scored; chip says "n=2,397 scored" while EAL views use n=2,485 with a value — the two universes are now labelled distinctly in the UI), Tsunami (n=65), and back to Overall; title, legend n, ranking title, and `aria-pressed` update each time. Suffolk button switches to Inland Flooding and keeps Suffolk selected (98.3 percentile, $193M EAL in report) |
| Search | ✅ PASS | "Suffolk" → Suffolk County NY/MA/VA; clicking the first opens Suffolk County, NY (FIPS 36103, 97.3, RESL 94.1). "Miami-Dade" → 1 result (Florida). "San Juan" → San Juan, Puerto Rico first, then NM/WA/UT/CO (territory counties searchable). "zzzzqq" → "No county matches" message. 1-character query → no dropdown (2-char minimum) |
| Headline stats / report card | ✅ PASS | Header: "3,144 / 3,232", "$154B", "97.3 percentile". Suffolk card: 97.3 (n=3,144), Relatively High, $321M EAL, $210/capita vs $564 median, split $277M/$2.74M/$40.3M, pop 1,524,969, SOVI 21.6, RESL 94.1. Zero `<img>` elements (no people imagery) |

## Static mobile-layout audit — ⚠️ NOT a real-browser pass

CSS/DOM inspection only (media queries, fixed sizes, 390px arithmetic).
**Nothing here was rendered at 390px**; a real-browser mobile pass is still
owed before publishing.

What the CSS does:

- Viewport meta present (`width=device-width, initial-scale=1`);
  `*{box-sizing:border-box}`; no `100vw`, no `min-width`, no `overflow-x`
  hacks anywhere.
- Two breakpoints: ≤1180px (main grid 3-col → 2-col with map full-width on
  top via `order:-1`; stats 4 → 2 columns) and ≤680px (main → 1 column,
  padding 24px → 14px; footer grid → 1 column; report bar rows
  118px/1fr/74px → 96px/1fr/66px).
- At 390px: main column = 362px, card content ≈330px. Derived fits: bar-row
  track ≈150px, report `.big` cells ≈159px each, metric-toggle buttons
  ≈108px each ("EAL per capita" at .8rem nowrap ≈102px incl. padding — fits,
  and the toggle has `flex-wrap:wrap` so worst case it wraps 2+1 instead of
  overflowing). Hazard chips wrap (`flex-wrap:wrap`); longest chip
  ("Volcanic Activity n=307 scored") ≈200px < 330px. Legend wraps. Search
  input is `width:100%`; results dropdown is `left:0;right:0` with
  `max-height:300px;overflow:auto`. Tooltip is `position:fixed`,
  `max-width:280px`, and its JS clamps `left ≤ innerWidth−300` (=90px at
  390px, so right edge ≤370px). Map SVG is `width:100%;height:auto` with a
  viewBox, so it scales to ≈334×209px inside its card; `.map-wrap` has
  `overflow:hidden`. No tables, `<pre>`, or fixed-width content blocks were
  found that would force horizontal scrolling.

Overflow / usability risks found statically (unverified in a browser):

1. **Territory labels illegible at 390px (expected, by geometry).** The SVG
   scales 975 units → ≈334px, so the 13-unit inset labels render at ≈4.5px
   and the minimum 38-unit callout boxes at ≈13px (GU's actual geometry
   ≈2.4px). The dashed boxes should still be *findable*, but PR/VI/GU/MP/AS
   text will not be readable until the user zooms (labels scale with the
   zoom transform). The B1 fix is therefore a desktop/tablet fix; on a
   phone at default zoom the territories remain effectively unlabelled.
2. **Stats cards likely wrap awkwardly at 390px.** Stats stay 2-column at
   ≤680px (the 1180px rule is not overridden), so each card is ≈174px wide
   (≈142px content) while "3,144 / 3,232" at 1.55rem needs ≈160px — it will
   probably wrap to two lines. Not overflow, but verify visually.
3. **Report bar labels truncate.** `.bar-label` is `white-space:nowrap;
   overflow:hidden; text-overflow:ellipsis` at 96px (mobile) / 118px
   (desktop), and its `<small>` sublabel ("percentile 98.3 · n=3,144 ·
   Relatively High", ≈240px) inherits the nowrap — so the percentile/n/rating
   sublabel is mostly ellipsized at *all* widths, with the full text only in
   the `title` attribute (unavailable on touch). Hazard names like "Inland
   Flooding" (≈98px) are borderline at 96px.
4. **Ranking rows may get cramped.** `.ranking button` is
   `grid-template-columns:26px 1fr auto`; the auto value column's sublabel
   ("Relatively High · n=3,144 · EAL $321M", longer in EAL views) sizes to
   content and squeezes the county-name column at 330px. `1fr` can shrink to
   the name's longest word, so this should cramp/wrap rather than overflow —
   verify.
5. **Touch targets / iOS zoom.** Zoom buttons are 34×34px (below the 44px
   guideline) and overlay the top-right of a ≈209px-tall map (3 buttons +
   gaps ≈114px, over half the map height, covering the Maine/Atlantic
   corner). Search input font-size is .95rem (15.2px), just under the 16px
   threshold where iOS Safari auto-zooms on focus.
6. **Off-screen heading pattern.** `#report-heading` uses inline
   `position:absolute;left:-9999px` with no width/height/clip. In LTR this
   normally creates no scrollable overflow, but it is an incomplete sr-only
   pattern; confirm no horizontal scrollbar in a real browser.
7. **Scroll order.** At ≤1180px the map is first, then the hazard switcher,
   then search/report — on a phone the report card is a long scroll below
   19 hazard chips. UX observation, not a layout bug.

## Minor findings (report only — app not edited)

- **M1 (cosmetic):** The MP and GU callout boxes overlap slightly — MP box
  bottom y=383.1 vs GU box top y=382.1, a 28.6×1.0-unit overlap; the dashed
  borders cross in `round5_03`. Both geometries and labels remain clear, but
  nudging one box would look cleaner.
- **M2 (tight margin):** The PR-VI box right edge (971.0) and VI label
  (≈968.9) sit 4–6 units from the viewBox edge — in-frame, but with almost
  no breathing room; any future projection tweak could clip them. The GU/AS
  boxes similarly sit 3.0/4.3 units from the left edge (clamped).
- **M3:** Mobile items 1–6 above; of these, only #1 (label legibility)
  affects a round-5 fix claim, and only at phone widths.

## Verdict

Round-5 fixes verified: **B1 PASS** (all five territory labels + dashed
callout boxes visible and in-frame at default zoom, geometry inside boxes),
**B2 PASS** (Suffolk RESL 94.1 from raw 94.05), **B4 PASS** (pre-load clicks
disabled/queued, no "—" placeholder legend, queued switch applied on load).
Regressions clean: exactly 3,232 county paths, zero console errors/warnings,
metric/hazard switching and search all working. Remaining gap is unchanged
from round 4: **one real-browser visual pass** (desktop + 390px) to confirm
layout/typography, the static mobile risks above (especially territory-label
legibility and stats-card wrapping), and true hatch/legend rendering.
