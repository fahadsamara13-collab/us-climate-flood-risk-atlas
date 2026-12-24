# QA Report — Round 12

Date: 2026-12-24 (UTC run at 02:58)
Scope: `tests/test_atlas.py` execution + static audit of `app/index.html`
(`sha256 3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`, 89,949 bytes, 1,679 lines).

## Method and limits (read first)

- The test suite was executed for real (Python `unittest`, stdlib only).
- The `app/index.html` audit is **static only**: source reading, regex/grep
  inventories, and arithmetic WCAG contrast computation from the declared
  hex colours. **No real browser was run, and no jsdom/DOM execution was
  performed.** Nothing here verifies rendered layout, actual focus
  movement, screen-reader announcement, CDN script behaviour, or
  post-fetch DOM state; statements about dynamic ARIA describe what the
  source code sets, not observed runtime behaviour.
- Contrast ratios use the WCAG 2.x relative-luminance formula on solid
  colour pairs. Where the CSS uses gradients/translucency, the worst
  (lightest) endpoint or an alpha-composited approximation is used and
  labelled as such; rendered pixels were not sampled.

## 1. Test suite result

Command (the runner named in the suite's own docstring):

```
python3 -m unittest tests.test_atlas -v
```

Result: **Ran 45 tests in 12.688s — OK** (exit code 0; 45 `... ok`,
0 failures, 0 errors, 0 skipped reported).

Note: `python3 -m pytest` is not installed in this environment
(`No module named pytest`); that is an environment fact, not a suite
failure — the suite is stdlib `unittest` by design.

Selected exact outputs printed by the suite:

- `app/index.html: 89,691 bytes, data refs + Suffolk hook present`
  (the suite prints `len(html)` in characters; the file is 89,949
  UTF-8 bytes on disk — the difference is multibyte characters).
- Suffolk (36103) exact: `RISK_SCORE=97.32824427480917` (rank #85/3144,
  Relatively High), `IFLD_EALT=$193,341,418.62` (rank #40),
  `EAL_VALT=$320,508,679.07`.
- Processed data: 3,232 unique FIPS, 58,176 hazard cells range-checked,
  88 null riskScore; 168,236 percentile/score cells range-checked.
- Null handling: 88 insufficient-data counties + 11,849 Not Applicable
  hazard cells, all null.
- EAL components cross-validated: 245,632 cells, 73,395 null;
  component sums checked on 49,085, worst |total−sum| $11.00.
- R5-2: half-up(stored, 1dp) == half-up(raw CSV, 1dp) for all 57,314
  scores; Suffolk tornado stored 74.74554707379136 → 74.7, RESL
  94.05216284987277 → 94.1.
- Geometry: base 3,231 − superseded 9 + patch 11 = 3,232/3,232 NRI
  counties; join coverage 3,221 matched, 11 unmapped CSV FIPS,
  10 orphan geometries (pinned exactly by the suite).

## 2. Static audit of `app/index.html`

### 2.1 Document basics

- `<html lang="en">`, `<meta charset="utf-8">`, descriptive `<title>`.
- Viewport: `<meta name="viewport" content="width=device-width, initial-scale=1">`
  — present exactly once; **no** `user-scalable=no` / `maximum-scale`,
  so pinch zoom is not disabled. PASS.
- Responsive breakpoints at 1180px and 680px; `prefers-reduced-motion`
  and `forced-colors: active` blocks present (static presence only).
- Heading order in static markup: one `h1`, then `h2` sections
  (Choose a hazard / Overall risk / County report card / Top 10 /
  Source / Methodology) with an `h3` case study. No skipped levels in
  the static tree. 41 static `id`s, no duplicates.

### 2.2 Skip link

- Present as the first element in `<body>`:
  `<a class="skip-link" href="#app">Skip to map, county search and report card</a>`.
- CSS: positioned off-screen (`top:-60px`), `.skip-link:focus{top:0}`
  reveals it; colours `#04241f` on `--teal #2dd4bf` = **8.83:1**.
- Target `<main id="app" hidden tabindex="-1" aria-label="Atlas controls, map and county report">`
  — `tabindex="-1"` makes it programmatically/anchor focusable. PASS
  with defect D1 (target is `hidden` until data load succeeds).

### 2.3 Focus styles

- Global `:focus-visible{outline:3px solid var(--teal); outline-offset:2px; box-shadow:0 0 0 5px #04241f}`.
- `svg#map:focus-visible` uses an inset offset (`-3px`, no shadow).
- `#search:focus{border-color:var(--teal)}` in addition to the global rule.
- **No `outline:none` anywhere** (0 matches).
- Forced-colors mode: `:focus-visible{outline:3px solid Highlight}` and
  pressed chips get a `Highlight` outline.
- Focus outline `--teal` on `--bg` = **9.74:1** (non-text, needs 3:1). PASS.

### 2.4 ARIA inventory

Static attributes (43 total): `aria-hidden` ×10, `aria-pressed` ×9,
`aria-label` ×9, `aria-labelledby` ×5, `aria-live` ×3,
`aria-describedby` ×2, `aria-selected` ×1, `aria-expanded` ×1,
`aria-controls` ×1, `aria-autocomplete` ×1, `aria-haspopup` ×1.
Static roles: `option` ×4 (in JS templates), `group` ×4, `status` ×3,
`note`, `img`, `combobox`, `listbox` ×1 each.

Verified statically:

- Every `aria-labelledby` / `aria-describedby` / `aria-controls`
  reference resolves to an existing static `id`
  (`hazard-heading`, `metric-label`, `map-title`, `report-heading`,
  `ranking-title`, `map-desc`, `map-keys`, `search-hint`,
  `search-results`). No dangling references.
- Search input has a real `<label for="search">`, plus combobox wiring:
  `role="combobox"`, `aria-expanded`, `aria-controls="search-results"`,
  `aria-autocomplete="list"`, `aria-haspopup="listbox"`,
  `aria-describedby="search-hint"`; results are `role="listbox"` with
  `aria-label`, options get `role="option"` + `aria-selected`, and the
  code maintains `aria-activedescendant` and `aria-expanded`.
- Icon-only zoom buttons have `aria-label`s (Zoom in / Zoom out /
  Reset map view) with the glyphs `aria-hidden="true"`.
- Map SVG: `role="img"`, `tabindex="0"`, `aria-label`,
  `aria-describedby="map-desc map-keys"`, with `<title>`/`<desc>`
  children; JS updates the label/description per hazard/metric,
  including top-3 counties and n.
- Toggle buttons (metric switch, dynamically built hazard chips) use
  `aria-pressed`; chips also get an `aria-label` with n scored and a
  flood flag; chip groups use `role="group"` + `aria-label`.
- Ranking buttons get descriptive `aria-label`s (county, value, n,
  FEMA rating). Legend swatches, bar tracks, spinner, tooltip and
  territory callouts are `aria-hidden="true"`; the tooltip duplicates
  report-card data that is available via search/report/ranking.
- Live regions: `#status` and `#sr-announcer` (`role="status"`,
  `aria-live="polite"`), `#search-status` for result counts.
  `announce()` posts concise selection/view-change messages.
- Decorative arrow in the Suffolk button is `aria-hidden="true"`.

### 2.5 Keyboard handlers

Exactly two keyboard handlers in source; no inline `onkey*` attributes
in static markup, and only two `tabindex` values (`-1` on `main`,
`0` on the map SVG) — no positive tabindex, no tab-order traps in source.

1. Map (`#map`.onkeydown): `+`/`=` zoom in, `-`/`_` zoom out, `0`
   reset, arrow keys pan; `preventDefault()` only for handled keys.
   Instructions are visible in `#map-keys` and referenced by the
   SVG's `aria-describedby`.
2. Search combobox (input `keydown`): ArrowDown/ArrowUp move the
   active option with wrap-around, Enter chooses, Escape closes,
   Tab closes. County shapes themselves are not focusable (3,232 tab
   stops deliberately avoided); keyboard county selection is via
   search and the Top 10 buttons, and this is stated in the UI text.

All other controls are native `<button>`/`<input>` elements
(8 static buttons + dynamically created chips/ranking buttons), so
Enter/Space activation is native. No `Home`/`End`/`PageUp`/`PageDown`
support in the combobox (optional in the ARIA APG pattern; noted, not
a failure).

### 2.6 Contrast (computed, WCAG 2.x formula)

Main text/background pairs — all PASS AA for normal text (≥4.5:1):

| Foreground | Background | Ratio |
|---|---|---|
| `--ink #e8f1f8` (body text) | `--bg #0a1628` | 15.86:1 |
| `--ink #e8f1f8` | `--panel #101f3a` | 14.36:1 |
| `--ink #e8f1f8` | `--panel2 #132747` (lightest card endpoint) | 13.04:1 |
| `--muted #9db4c8` | `--bg #0a1628` | 8.46:1 |
| `--muted #9db4c8` | `--panel2 #132747` | 6.95:1 |
| `--faint #8aa3ba` (smallest labels) | `--bg #0a1628` | 6.93:1 |
| `--faint #8aa3ba` | `--panel2 #132747` | 5.70:1 |
| `--teal #2dd4bf` (links/accents) | `--bg #0a1628` | 9.74:1 |
| `--teal #2dd4bf` | `--panel2 #132747` | 8.01:1 |
| `#04241f` (pressed chip / primary button / skip link) | `--teal #2dd4bf` | 8.83:1 |
| `#04222e` (pressed flood chip) | `#38bdf8` | 7.70:1 |
| `#a8dcf0` (flood chip) | `#0c1c34` | 11.50:1 |
| `--muted` (unpressed chip) | `#0c1c34` | 7.96:1 |
| `--faint` (search placeholder) | `#0c1c34` | 6.52:1 |
| `#ffffff` (stat/big values) | `--panel2 #132747` | 14.91:1 |

Rating pills (all PASS AA normal text): very-high 6.93:1,
relatively-high 6.92:1, relatively-moderate 6.96:1,
relatively-low 7.52:1, very-low 7.30:1, no-rating 5.71:1,
not-applicable 7.18:1, insufficient-data 8.62:1.

Gradient/translucency approximations (alpha-composited over `--bg`,
worst case): body radial teal overlays keep `--faint` at ≈5.76–5.77:1;
disclaimer amber overlay keeps `--muted` at ≈6.05:1; case-study sky
overlay keeps `--muted` at ≈6.60:1. Still AA.

Non-text: control boundary `--line-control #557fa3` on `--panel2`
= 3.51:1 (passes WCAG 1.4.11's 3:1; it is not a text colour).
Disabled controls use `opacity:.55`, giving ≈3.4–3.7:1 effective
contrast — inactive components are exempt from WCAG contrast
requirements, and these are only disabled pre-load/on error; noted
for usability, not counted as a failure.

### 2.7 Imagery / no-people check

- 0 `<img>`, `<picture>`, `<video>`, `<source>`, `<iframe>`, `<embed>`,
  `<object>`, `<image>` elements; 0 `background-image` declarations;
  0 `data:image` URIs; 0 image-file URLs; no JS image creation
  (`createElement("img")` / `new Image` absent).
- The only `url(...)` references are the two SVG hatch patterns
  (`#pattern-na`, `#pattern-insufficient`).
- The only external resources are 4 JavaScript CDN scripts
  (d3, topojson-client, d3-geo-projection, d3-composite-projections).
- Keyword scan: `woman/women/girl/female/portrait/face/avatar/headshot`
  = 0 occurrences. `person/people` occur only as data terminology
  (population-equivalence, "persons/yr", "per person"), not imagery.
- Conclusion (static): the page contains no images of people — indeed
  no raster/vector imagery at all beyond the choropleth SVG, charts
  drawn as CSS bars, and hatch patterns. Caveat: this does not audit
  the contents of the CDN scripts or fetched data files.

## 3. Defects and observations

No blocking defects found statically. Minor items, in order:

- **D1 (minor):** Skip-link target `#app` is `hidden` until data load
  succeeds, and is re-hidden on load error. Before load / on error,
  activating the skip link points at a hidden element with no visible
  destination (header and status remain reachable by normal tabbing).
  Static analysis only; actual browser focus behaviour unverified.
- **D2 (minor):** `#status` keeps `aria-live="polite"` in markup while
  JS switches its role to `alert` on error; the explicit polite live
  setting may downgrade the alert's assertiveness in some screen
  readers. Unverified without a real AT/browser run.
- **D3 (minor):** Search combobox: pressing Enter with no active
  option silently chooses the first match, while the hint text says
  to arrow-key then Enter. Behaviour is convenient but undocumented
  in the hint.
- **D4 (observation):** County shapes are mouse-only (click/hover
  tooltip); keyboard/AT users rely on search + Top 10 + report card,
  which the UI states explicitly. The focusable SVG carries
  `role="img"` while also handling pan/zoom keys — an unusual
  combination whose screen-reader treatment should be confirmed in a
  real browser/AT pass before publishing.
- **D5 (observation):** The suite's log line labels `len(html)`
  (89,691 characters) as "bytes"; the file is 89,949 UTF-8 bytes.
  Cosmetic mislabel in the test output only.
- **D6 (observation):** Disabled-state opacity (`.55`) yields
  ≈3.4–3.7:1 effective contrast pre-load; WCAG-exempt, usability only.

## 4. Verdict

- Tests: **45/45 PASS** (`Ran 45 tests in 12.688s — OK`).
- Static accessibility audit: skip link, focus-visible styles,
  ARIA labelling/references, keyboard handlers, viewport, and
  computed text contrast all pass AA thresholds on the declared
  colours; no people imagery of any kind.
- Remaining risk is runtime-only (real browser + screen reader),
  which this static round explicitly did not test, plus the minor
  items D1–D6 above. No code was modified in this round; this report
  is the only file written.
