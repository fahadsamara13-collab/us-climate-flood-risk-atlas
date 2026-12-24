# QA Report — Round 9 (frozen build)

- **Date:** 2026-12-24 (00:00 UTC)
- **Scope:** Verify the frozen build: SHA-256 fingerprint vs `STATUS.md`, full
  `tests/test_atlas.py` suite, and programmatic (jsdom) QA of the current build —
  county path count, console errors, dynamic Suffolk case-study box (B/A/P
  split pointer), RESL 94.1, search, metric/hazard switching, and the new
  accessibility elements (skip link, ARIA, keyboard navigation) in the live DOM.
- **Freeze honoured:** `app/index.html` and `data/processed/counties.json` were
  **not modified** (hashes identical before and after this round, §1). Only this
  report and one new raster under `tests/qa_screenshots/` were created; no older
  screenshots were deleted. Nothing was published externally.
- **Method:** Python test suite + **jsdom 31.3.0** (Node v24.22.1, installed in
  `/tmp` only) running the real `app/index.html` inline code with the real pinned
  CDN scripts (d3 7.9.0, topojson-client 3.1.0, d3-geo-projection 4.0.0,
  d3-composite-projections 2.0.0, fetched from jsDelivr and inlined verbatim by
  the harness) and the real data files, with only `fetch` (served from disk),
  `matchMedia`, `ResizeObserver`, and `scrollIntoView` polyfilled — the same
  approach as `tests/visual_qa_round5.md`. The app-rendered SVG was rasterized
  with CairoSVG (see §5 for fidelity limits).
- **Honest limit up front:** this is **not a real-browser pass**. jsdom has no
  layout engine, no real focus/paint, and no accessibility tree. **R8-1
  (real-browser visual QA, desktop + 390 px, on the frozen hash) remains OPEN**
  after this round; §6 lists exactly what still cannot be proven here.

## Verdict summary

| # | Check | Verdict |
|---|-------|---------|
| 1 | Frozen SHA-256 matches `STATUS.md` | **PASS** — exact match, before and after (§1) |
| 2 | `tests/test_atlas.py` | **PASS — 45/45, `OK`, exit 0** (§2) |
| 3 | County paths / fill census | **PASS** — exactly 3,232 `path.county` (§3) |
| 4 | Console errors (jsdom) | **PASS** — zero errors, zero warnings (§3) |
| 5 | Dynamic Suffolk case-study box carries B/A/P pointer | **PASS** — R8-2 fix present in the *dynamic* text, not only static HTML (§3) |
| 6 | RESL displays 94.1 (not 94.0) | **PASS** (§3) |
| 7 | Search (incl. keyboard combobox) | **PASS** in jsdom (§4) |
| 8 | Metric + hazard switching | **PASS** in jsdom (§4) |
| 9 | Accessibility elements in live DOM (skip link, ARIA, keyboard) | **PASS (DOM-level)** — presence, wiring, and handler behaviour verified; real AT/focus behaviour unverified (§4, §6) |
| 10 | Real-browser visual QA (R8-1) | **NOT PERFORMED — remains OPEN** (§6) |

No app defect was found in this round's scope. One harness artifact occurred and
was discarded (see note in §3); it was not an app bug.

## 1. Frozen fingerprint — PASS

```
3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841  app/index.html
6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720  data/processed/counties.json
```

- `app/index.html`: 89,949 bytes, mtime 2026-12-23 23:04 UTC. SHA-256 is
  **character-identical** to the frozen hash recorded in `STATUS.md`
  (`3dee013b…c841`), checked at round start and again at round end — the build
  under test is the frozen build, and it did not change under this round
  (unlike round 8's concurrent edit).
- `data/processed/counties.json`: 11,378,192 bytes, SHA-256 `6df20208…4720`
  (recorded here for future comparison; `STATUS.md` pins only the app hash).

## 2. Test suite — PASS (45/45)

Command (from project root, Python 3.12):

```sh
python3 tests/test_atlas.py
```

Literal result: `Ran 45 tests in 26.778s` / `OK`, exit code **0** — 45 passed,
0 failures, 0 errors, 0 skips. Suite `[qa]` highlights (verbatim values):
Suffolk `riskScore 97.32824427480917`, `reslScore 94.05216284987277`, inland-flood
EAL `$193,341,419`, overall EAL `$320,508,679`; `geometry: base 3231 -
superseded 9 + patch 11 = 3232/3232 NRI counties`; R5-2 display rounding holds
for all 57,314 scores with Suffolk pins `tornado … -> 74.7, RESL … -> 94.1`;
combined-flood rank `#33/3232` (all-record EAL estimand).

## 3. jsdom runtime checks — PASS

After load (`#app` unhidden, status cleared, controls enabled):

- **County paths:** exactly **3,232** `path.county` in `#map` (3,234 total paths
  = 3,232 counties + state border + nation border). Overall-score fill census
  sums to exactly 3,232: ramp bins 314 / 629 / 628 / 472 / 629 / 314 / 158
  (= 3,144 scored) + 88 `url(#pattern-insufficient)`. Territory callouts present:
  4 `rect.territory-callout` (PR-VI, MP, GU, AS) and 5 labels (PR, VI, MP, GU, AS).
  19 hazard chips (Overall + 18), all enabled, each labelled with scored-n.
  Zero `<img>` elements.
- **Console:** zero console errors and zero warnings (jsdom `virtualConsole` +
  `window.onerror`) across load, both searches, all metric switches, three
  hazard switches, the Suffolk button, and map keyboard events.
- **Dynamic Suffolk case-study box (R8-2):** after load, `#case-study-text` is
  rewritten by `renderHeaderStats` and the dynamic text **does** carry the
  buildings/agriculture/population-equivalence pointer. Verbatim dynamic text:
  > "Overall percentile **97.3** (n=3,144 scored; FEMA rating: Relatively High).
  > **Inland flooding**: percentile **98.3** (n=3,144; Relatively High), EAL
  > **$193M**/yr; **coastal flooding** percentile **98.6** but only among n=500
  > scored coastal counties (Very High). Total EAL $321M/yr is **$210 per
  > capita** vs. a national county median of $564 — the headline total is driven
  > by exposure, not per-person loss **(buildings/agriculture/
  > population-equivalence split in the county report card below)**."
  The header EAL stat label likewise carries the national split: "combined
  modeled expected annual loss/yr, all hazards, across all 3,232 counties —
  buildings 70.4% + agriculture 3.1% + population-equivalence 26.5% (not
  property loss alone)". Header stats render `3,144 / 3,232`, `$154B`,
  `97.3 percentile`.
- **RESL 94.1:** the initial report card (Suffolk auto-selected on load) renders
  "Community resilience (RESL percentile, n=3,144) **94.1 · Very High**"; the
  string `94.0` does not appear in the report. Report also shows 97.3 overall
  (n=3,144, Relatively High), $321M total EAL, $210/capita vs $564 median, and
  the B/A/P split $277M (86.6%) / $2.74M (0.9%) / $40.3M (12.6%).
- **Harness-artifact note (not an app defect):** the first harness run inlined
  the CDN scripts with a string `replace`, whose `$`-pattern substitution
  corrupted the library code and produced a spurious `t.geoAlbers is not a
  function` load error. Fixed with a function replacer; the clean rerun above
  is the evidence. Recorded here so the discarded run is not mistaken for an
  app failure.

## 4. Interaction + accessibility DOM checks — PASS (jsdom level)

### Search (combobox pattern)

- `"Suffolk"` → `aria-expanded="true"`, live status "3 counties found. Use the
  arrow keys and Enter to choose.", options Suffolk County NY / MA / VA
  (`role="option"`, ids `search-option-0..2`, `aria-selected="false"`).
- `ArrowDown` → `aria-activedescendant="search-option-0"`, that option gets
  `aria-selected="true"` + `.active`, others stay `false`.
- `Enter` → input becomes "Suffolk County, NY", list closes
  (`aria-expanded="false"`), report card opens Suffolk with RESL 94.1.
- `"Miami-Dade"` → 1 result (Florida). `"zzzzqq"` → single disabled option
  `No county matches "zzzzqq".` (`aria-disabled="true"`) + live status "No
  county matches your search."; `Escape` closes the list (0 children,
  `aria-expanded="false"`). 1-character query → no dropdown (2-char minimum).

### Metric / hazard switching

- **EAL total:** title "Overall Risk — expected annual loss (total)", legend
  bins `< $14.8M … $500M+`, ranking "(n=3,232 with a value)", `aria-pressed`
  follows, still 3,232 paths. **EAL per capita:** bins `< $564 … $3.34K+`,
  same shape. **Back to Risk score:** percentile legend (n=3,144) restored.
- **Inland Flooding:** title/legend n=3,144, census = 3,144 ramp + 88
  insufficient hatch. **Coastal Flooding:** n=500; census 500 ramp-coloured +
  2,644 `url(#pattern-na)` + 88 insufficient = 3,232. **Overall:** initial
  census restored exactly. `aria-pressed` correct on every chip tested.
- **Suffolk button:** switches to Inland Flooding, keeps Suffolk selected;
  report shows inland percentile 98.3, EAL $193M/yr ($127/capita), inland B/A/P
  split $192M (99.1%) / $26.4K (0.0%) / $1.71M (0.9%), RESL 94.1.

### Accessibility elements present and wired in the live DOM

- **Skip link:** `<a class="skip-link" href="#app">Skip to map, county search
  and report card</a>` is the first element in `<body>`; target `#app` exists
  with `tabindex="-1"` and `aria-label="Atlas controls, map and county report"`;
  CSS has a `.skip-link:focus` reveal rule (static check).
- **Live regions:** `#status`, `#sr-announcer`, and `#search-status` all carry
  `role="status"` + `aria-live="polite"`. After the Suffolk button,
  `#sr-announcer` contains "Suffolk County, NY selected. Overall risk
  percentile 97.3 (n=3,144 scored), FEMA rating Relatively High. Report card
  updated." — announcements are actually written, not just declared.
- **Map:** `role="img"`, `tabindex="0"`, dynamic `aria-label`
  ("Choropleth map: Overall Risk — risk score, U.S. counties"),
  `aria-describedby="map-desc map-keys"`; the JS-rebuilt SVG `<title>`/`<desc>`
  exist exactly once (no duplicate IDs anywhere in the live DOM) and the desc
  is a real text alternative ("3,144 of 3,232 counties have a value for this
  view; hatched counties are Not Applicable or Insufficient Data, not low risk.
  Highest: Los Angeles County, CA (100.0 percentile); …"). `#map-keys` documents
  the keyboard controls. Tooltip is `aria-hidden="true"` (hover duplicate).
- **Map keyboard handler works:** dispatching `ArrowRight` panned the zoom
  transform (`translate(-6630.10,-1355.92) scale(8)` →
  `translate(-7110.10,-1355.92) scale(8)`; the scale-8 start is the Suffolk
  button's zoom-to-county), `+` zoomed to `scale(11.2)`, and `0` reset to
  `translate(0,0) scale(1)`.
- **Search ARIA:** `role="combobox"`, `aria-controls="search-results"`,
  `aria-autocomplete="list"`, `aria-haspopup="listbox"`,
  `aria-describedby="search-hint"` (hint text present), results
  `role="listbox"`. Every `aria-labelledby` / `aria-describedby` /
  `aria-controls` reference in the live DOM resolves to an existing ID
  (zero dangling references). Metric buttons and hazard chips expose
  `aria-pressed`; zoom buttons have `aria-label`s (Zoom in / Zoom out /
  Reset map view).
- **CSS (static presence only):** `prefers-reduced-motion` and `forced-colors`
  media queries exist in the stylesheet. Their *effect* cannot be observed in
  jsdom.

## 5. New raster (not a browser screenshot)

`tests/qa_screenshots/round9_01_map_overall_score_jsdom_raster.png` (1950×1220):
the app-rendered SVG from this jsdom run (overall risk score, Suffolk selected
with white outline), rasterized with CairoSVG after injecting the app's own
county/border/callout CSS values and a flat navy background. Geometry, fills,
and callout boxes are the app's exact output and were visually inspected: the
choropleth, AK/HI insets, dashed territory callouts (MP/GU/AS left, PR/VI
bottom-right), and purple insufficient-data hatching in the territories all
render as expected. Fidelity limits: CairoSVG renders the inset-label halo
(`paint-order:stroke`) incorrectly — labels appear dark in the raster although
the five label elements exist in the DOM with correct text/positions (§3) — and
the radial-gradient background, system fonts, legend, and page layout are not
represented. **This raster must not be cited as label-legibility or layout
evidence.**

## 6. What this round cannot prove — R8-1 remains OPEN

jsdom evidence covers DOM structure, JS behaviour, and SVG geometry. It does
**not** establish any of the following, all of which still require a real
browser on the frozen hash `3dee013b…c841`:

- Rendered layout at desktop width or **390 px** (overflow, wrapping, stats-card
  and ranking behaviour, territory-label legibility at phone scale).
- Real paint: hatch patterns, legend swatches, label halos, focus outlines,
  skip-link reveal on actual Tab focus, and visible focus order.
- Assistive-technology behaviour: accessibility-tree exposure of the SVG
  `role="img"` + desc, live-region announcement timing in a screen reader,
  combobox behaviour with real keystrokes/IME.
- `prefers-reduced-motion` / `forced-colors` effects, touch targets, iOS
  input-zoom, tooltip positioning/clamping, and zoom/pan feel with real
  pointer events.
- Live CDN delivery over the network as a browser would fetch it (this round
  fetched the pinned files with curl and inlined them; SRI is still absent).

**Therefore R8-1 stays open.** Closing it needs the managed/real browser
against a browser-reachable URL (or user-approved hosting) at desktop + 390 px,
exactly as specified in earlier rounds. No claim in this report should be
read as visual or real-browser verification.

## Recommendation

The frozen build is internally consistent: fingerprint matches `STATUS.md`,
suite 45/45, jsdom runtime clean (3,232 paths, 0 console errors, dynamic
case-study B/A/P pointer present, RESL 94.1, search/metric/hazard/keyboard
all working, accessibility wiring present and exercised at DOM level). The
only substantive QA gap is unchanged: **R8-1 real-browser visual QA
(desktop + 390 px)**. No code change is recommended from this round; if the
app changes at all, the frozen hash and this report must be refreshed together.
