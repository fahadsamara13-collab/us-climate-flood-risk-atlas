# QA Report — Round 10 (frozen build, re-run)

- **Date:** 2026-12-24 (00:59 UTC)
- **Scope:** Re-run automated QA on the current frozen build: full
  `tests/test_atlas.py` suite plus the jsdom programmatic checks from round 9
  (county path count, console errors, Suffolk card RESL 94.1 / tornado 74.7,
  search, metric/hazard switching, dynamic case-study B/A/P pointer,
  accessibility DOM: skip link, combobox, keyboard).
- **Freeze honoured:** `app/index.html` and `data/processed/counties.json`
  were **not modified** (hashes identical before and after this round, §1).
  The only file written in the project is this report; no new raster was
  produced this round (CairoSVG is not installed in this environment, and the
  round-9 raster already covers this identical hash — see §5). Nothing was
  published externally.
- **Method:** Python test suite + **jsdom 31.3.0** (Node v24.22.1, installed
  in `/tmp` only, harness in `/tmp`) running the real `app/index.html` inline
  code with the real pinned CDN scripts (d3 7.9.0, topojson-client 3.1.0,
  d3-geo-projection 4.0.0, d3-composite-projections 2.0.0, fetched from
  jsDelivr and inlined verbatim by the harness via split/join, avoiding the
  round-9 `$`-substitution harness artifact) and the real data files, with
  only `fetch` (served from disk), `matchMedia`, `ResizeObserver`, and
  `scrollIntoView` polyfilled — the same approach as round 9.
- **Honest limit up front:** this is **not a real-browser pass**. jsdom has
  no layout engine, no real focus/paint, and no accessibility tree.
  **R9-1 (real-browser visual QA, desktop + 390 px, on the frozen hash)
  remains OPEN** after this round; §6 lists exactly what still cannot be
  proven here. No real-browser QA was performed or is claimed.

## Verdict summary

| # | Check | Verdict |
|---|-------|---------|
| 1 | Frozen SHA-256 matches `STATUS.md` | **PASS** — exact match, before and after (§1) |
| 2 | `tests/test_atlas.py` | **PASS — 45/45, `OK`, exit 0** (§2) |
| 3 | County paths / fill census | **PASS** — exactly 3,232 `path.county` (§3) |
| 4 | Console errors (jsdom) | **PASS** — zero errors, zero warnings (§3) |
| 5 | Dynamic Suffolk case-study box carries B/A/P pointer | **PASS** — present in the *dynamic* text (§3) |
| 6 | Suffolk card RESL 94.1 / tornado 74.7 | **PASS** — both displayed, no 94.0 / 74.8 (§3) |
| 7 | Search (incl. keyboard combobox) | **PASS** in jsdom (§4) |
| 8 | Metric + hazard switching | **PASS** in jsdom (§4) |
| 9 | Accessibility elements in live DOM (skip link, ARIA, keyboard) | **PASS (DOM-level)** — presence, wiring, and handler behaviour verified; real AT/focus behaviour unverified (§4, §6) |
| 10 | Real-browser visual QA (R9-1) | **NOT PERFORMED — remains OPEN** (§6) |

No app defect was found in this round's scope. Results reproduce round 9
exactly on the identical frozen hash, as expected.

## 1. Frozen fingerprint — PASS

```
3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841  app/index.html
6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720  data/processed/counties.json
```

- `app/index.html`: 89,949 bytes, mtime 2026-12-23 23:04 UTC. SHA-256 is
  **character-identical** to the frozen hash recorded in `STATUS.md`
  (`3dee013b…c841`), checked at round start and again at round end.
- `data/processed/counties.json`: 11,378,192 bytes, SHA-256 `6df20208…4720`,
  identical to the hash pinned in `STATUS.md` and recorded in round 9.
- `tests/test_atlas.py` SHA-256
  `00638ec14a266acaeb7290fecbc5a4d74d7fde077fd5e42be4ac9a69142fb597`
  (100,144 bytes; includes the round-9 R9-4 dynamic-JS guard strengthening).

## 2. Test suite — PASS (45/45)

Command (from project root, Python 3.12):

```sh
python3 tests/test_atlas.py
```

Literal result: `Ran 45 tests in 15.768s` / `OK`, exit code **0** — 45 passed,
0 failures, 0 errors, 0 skips. Suite `[qa]` highlights (verbatim values):
Suffolk `riskScore 97.32824427480917`, `reslScore 94.05216284987277`,
inland-flood EAL `$193,341,419`, overall EAL `$320,508,679`;
`geometry: base 3231 - superseded 9 + patch 11 = 3232/3232 NRI counties`;
R5-2 display rounding holds for all 57,314 scores with Suffolk pins
`tornado stored=74.74554707379136 -> 74.7, RESL stored=94.05216284987277 ->
94.1`; combined-flood rank `#33/3232` (all-record EAL estimand).

## 3. jsdom runtime checks — PASS

After load (`#app` unhidden, status cleared, controls enabled):

- **County paths:** exactly **3,232** `path.county` in `#map` (3,234 total
  paths = 3,232 counties + state border + nation border). Overall-score fill
  census sums to exactly 3,232: ramp bins 314 / 629 / 628 / 472 / 629 / 314 /
  158 (= 3,144 scored) + 88 `url(#pattern-insufficient)`. Territory callouts
  present: 4 `rect.territory-callout` and 5 labels (PR, VI, MP, GU, AS).
  19 hazard chips (Overall + 18), all enabled, each labelled with scored-n
  (e.g. Coastal Flooding n=500, Tsunami n=65). Zero `<img>` elements.
- **Console:** zero console errors and zero warnings (jsdom `virtualConsole`
  + `window.onerror`) across load, both searches, all metric switches, four
  hazard switches (inland, coastal, overall, tornado), the Suffolk button,
  and map keyboard events.
- **Dynamic Suffolk case-study box:** after load, `#case-study-text` is
  rewritten by `renderHeaderStats` and the dynamic text **does** carry the
  buildings/agriculture/population-equivalence pointer. Verbatim dynamic
  text:
  > "Overall percentile **97.3** (n=3,144 scored; FEMA rating: Relatively
  > High). **Inland flooding**: percentile **98.3** (n=3,144; Relatively
  > High), EAL **$193M**/yr; **coastal flooding** percentile **98.6** but
  > only among n=500 scored coastal counties (Very High). Total EAL $321M/yr
  > is **$210 per capita** vs. a national county median of $564 — the
  > headline total is driven by exposure, not per-person loss
  > **(buildings/agriculture/population-equivalence split in the county
  > report card below)**."
  The header EAL stat label likewise carries the national split: "combined
  modeled expected annual loss/yr, all hazards, across all 3,232 counties —
  buildings 70.4% + agriculture 3.1% + population-equivalence 26.5% (not
  property loss alone)". Header stats render `3,144 / 3,232`, `$154B`,
  `97.3 percentile`.
- **RESL 94.1 / tornado 74.7:** the initial report card (Suffolk
  auto-selected on load) renders "Community resilience (RESL percentile,
  n=3,144) **94.1 · Very High**"; the string `94.0` does not appear in the
  report. Report also shows 97.3 overall (n=3,144, Relatively High), $321M
  total EAL, $210/capita vs $564 median, and the B/A/P split $277M (86.6%) /
  $2.74M (0.9%) / $40.3M (12.6%). After switching to the Tornado hazard chip,
  the Suffolk card shows "Tornado in this county: percentile **74.7**
  (n=3,144 scored; FEMA rating: Relatively Moderate)"; `74.8` does not
  appear. (Tornado is not in the initial top-hazards list, so 74.7 is
  verified on the tornado view, exactly where a user would read it.)

## 4. Interaction + accessibility DOM checks — PASS (jsdom level)

### Search (combobox pattern)

- `"Suffolk"` → `aria-expanded="true"`, live status "3 counties found. Use
  the arrow keys and Enter to choose.", options Suffolk County NY / MA / VA
  (`role="option"`, ids `search-option-0..2`, `aria-selected="false"`).
- `ArrowDown` → `aria-activedescendant="search-option-0"`, that option gets
  `aria-selected="true"` + `.active`, others stay `false`.
- `Enter` → input becomes "Suffolk County, NY", list closes
  (`aria-expanded="false"`), report card opens Suffolk with RESL 94.1, and
  `#sr-announcer` reads "Suffolk County, NY selected. Overall risk
  percentile 97.3 (n=3,144 scored), FEMA rating Relatively High. Report card
  updated."
- `"Miami-Dade"` → 1 result (Florida). `"zzzzqq"` → single disabled option
  `No county matches "zzzzqq".` (`aria-disabled="true"`) + live status "No
  county matches your search."; `Escape` closes the list (0 children,
  `aria-expanded="false"`). 1-character query → no dropdown (2-char minimum).

### Metric / hazard switching

- **EAL total:** title "Overall Risk — expected annual loss (total)", legend
  bins `< $14.8M … $500M+`, ranking "(n=3,232 with a value)", `aria-pressed`
  follows, still 3,232 paths, census sums to 3,232. **EAL per capita:** bins
  `< $564 … $3.34K+`, same shape. **Back to Risk score:** percentile legend
  (n=3,144) and the initial census restored exactly.
- **Inland Flooding:** title/legend n=3,144, census = 3,144 ramp + 88
  insufficient hatch. **Coastal Flooding:** n=500; census 500 ramp-coloured +
  2,644 `url(#pattern-na)` + 88 insufficient = 3,232. **Tornado:** title
  "Tornado — risk score", Suffolk card 74.7 (see §3). **Overall:** initial
  census restored exactly. `aria-pressed` correct on every chip tested
  (exactly one pressed at a time).
- **Suffolk button:** switches to Inland Flooding, keeps Suffolk selected;
  report shows inland percentile 98.3, EAL $193M/yr ($127/capita), inland
  B/A/P split $192M (99.1%) / $26.4K (0.0%) / $1.71M (0.9%), RESL 94.1.

### Accessibility elements present and wired in the live DOM

- **Skip link:** `<a class="skip-link" href="#app">Skip to map, county search
  and report card</a>` is the first element in `<body>`; target `#app`
  exists with `tabindex="-1"` and `aria-label="Atlas controls, map and
  county report"`; CSS has a `.skip-link:focus` reveal rule (static check).
- **Live regions:** `#status`, `#sr-announcer`, and `#search-status` all
  carry `role="status"` + `aria-live="polite"`, and announcements are
  actually written during search/selection (see above), not just declared.
- **Map:** `role="img"`, `tabindex="0"`, dynamic `aria-label`
  ("Choropleth map: Overall Risk — risk score, U.S. counties"),
  `aria-describedby="map-desc map-keys"`; the JS-rebuilt SVG `<title>`/`<desc>`
  exist exactly once (no duplicate IDs anywhere in the live DOM) and the
  desc is a real text alternative ("3,144 of 3,232 counties have a value for
  this view; hatched counties are Not Applicable or Insufficient Data, not
  low risk. Highest: Los Angeles County, CA (100.0 percentile); …").
  Tooltip is `aria-hidden="true"` (hover duplicate).
- **Map keyboard handler works:** dispatching `ArrowRight` panned the zoom
  transform (`translate(-6630.10,-1355.92) scale(8)` →
  `translate(-7110.10,-1355.92) scale(8)`; the scale-8 start is the Suffolk
  button's zoom-to-county), `+` zoomed to `scale(11.2)`, and `0` reset to
  `translate(0,0) scale(1)` — all read after the zoom transition settled.
- **Search ARIA:** `role="combobox"`, `aria-controls="search-results"`,
  `aria-autocomplete="list"`, `aria-haspopup="listbox"`,
  `aria-describedby="search-hint"` (hint text present), results
  `role="listbox"`. Every `aria-labelledby` / `aria-describedby` /
  `aria-controls` reference in the live DOM resolves to an existing ID
  (zero dangling references). Metric buttons and hazard chips expose
  `aria-pressed`; zoom buttons have `aria-label`s (Zoom in / Zoom out /
  Reset map view).
- **CSS (static presence only):** `prefers-reduced-motion` and
  `forced-colors` media queries exist in the stylesheet. Their *effect*
  cannot be observed in jsdom.

## 5. Raster

No new raster was produced this round: CairoSVG is not installed in this
environment, and the build hash is identical to round 9, whose
`tests/qa_screenshots/round9_01_map_overall_score_jsdom_raster.png` already
documents the app-rendered SVG geometry/fills for this exact build (with the
fidelity limits stated there). A duplicate raster would add no evidence.
No screenshots were deleted or overwritten.

## 6. What this round cannot prove — R9-1 remains OPEN

jsdom evidence covers DOM structure, JS behaviour, and SVG geometry. It does
**not** establish any of the following, all of which still require a real
browser on the frozen hash `3dee013b…c841`:

- Rendered layout at desktop width or **390 px** (overflow, wrapping,
  stats-card and ranking behaviour, territory-label legibility at phone
  scale).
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

**Therefore R9-1 stays open.** Closing it needs the managed/real browser
against a browser-reachable URL (or user-approved hosting) at desktop +
390 px, exactly as specified in earlier rounds. No claim in this report
should be read as visual or real-browser verification, and none is made.

## Recommendation

The frozen build is internally consistent and unchanged: fingerprint matches
`STATUS.md`, suite 45/45, jsdom runtime clean (3,232 paths, 0 console
errors/warnings, dynamic case-study B/A/P pointer present, RESL 94.1,
tornado 74.7, search/metric/hazard/keyboard all working, accessibility
wiring present and exercised at DOM level). The only substantive QA gap is
unchanged: **R9-1 real-browser visual QA (desktop + 390 px)**, which this
environment cannot perform. No code change is recommended from this round;
if the app changes at all, the frozen hash and this report must be refreshed
together.
