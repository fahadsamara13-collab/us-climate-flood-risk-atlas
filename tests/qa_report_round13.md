# QA Report — Round 13

Date: 2026-12-24 (run started 05:57 Asia/Beirut / 03:57 UTC)
Scope: `python3 tests/test_atlas.py` execution + static accessibility audit
of `app/index.html` + local real-browser availability check + ready-to-run
Tier-A checklist. No app code or tests were modified; this report is the
only file written.

Frozen-build identity (recomputed this round):

- `app/index.html`: SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`,
  89,949 bytes, 1,678 lines — **byte-identical to the round-12 freeze**
  recorded in `STATUS.md` and `tests/qa_report_round12.md`. Nothing in the
  app changed since round 12, so round-12 findings D1–D6 carry over
  unchanged (restated in §3); this round adds an independent re-verification,
  a touch-target audit (not covered in round 12), and the Tier-A runbook.

## Method and limits (read first)

- The test suite was executed for real (Python 3.12.3, stdlib `unittest`).
- The `app/index.html` audit is **static only**: source reading,
  regex/grep inventories, and arithmetic WCAG contrast computation from
  the declared hex colours. **No real browser was run** (see §4 for why),
  and no jsdom/DOM execution was performed this round (jsdom is not
  installed locally; earlier jsdom evidence stands as recorded in
  `tests/visual_qa_round4.md` / `tests/visual_qa_round5.md` and is not
  re-claimed here). Nothing here verifies rendered layout, actual focus
  movement, screen-reader announcement, CDN script behaviour, or
  post-fetch DOM state; statements about dynamic ARIA describe what the
  source code sets, not observed runtime behaviour.
- Contrast ratios use the WCAG 2.x relative-luminance formula on solid
  colour pairs, recomputed independently this round.

## 1. Test suite result

Command (as tasked this round; the suite's own docstring names the
equivalent `python3 -m unittest tests.test_atlas -v` used in round 12):

```
cd ~/workspace/climate-risk-atlas && python3 tests/test_atlas.py
```

Result: **Ran 45 tests in 15.846s — OK** (exit code 0; 45 `... ok`,
0 failures, 0 errors, 0 skipped).

Full test list, all `ok`: `test_app_html`;
`test_each_hazard_has_county_columns`, `test_eighteen_hazards`;
`test_counties_json_shape_and_suffolk_exact`,
`test_cross_validation_deterministic_sample`,
`test_null_handling_insufficient_and_not_applicable`,
`test_processed_duplicate_fips_and_score_ranges`;
`test_no_negative_total_eal`, `test_required_overall_columns_present`,
`test_risk_percentiles_within_0_100`, `test_row_count`,
`test_scored_vs_insufficient_counts`,
`test_stcofips_unique_and_five_digit`,
`test_suffolk_county_case_study_exact`;
`test_decomposition_headlines`, `test_normalization_headlines`,
`test_sensitivity_json_if_present`;
`test_component_fields_exist_overall_and_per_hazard`,
`test_components_cross_validate_full_population`,
`test_components_sum_to_eal_total`,
`test_null_not_zero_for_na_and_blank_insufficient`;
`test_patch_has_11_features_joining_to_nri`,
`test_patch_plus_base_covers_all_3232_and_superseded_documented`;
`test_no_dollar_zero_na_labels`, `test_no_fillna_zero_in_scripts`,
`test_no_literal_fillna_zero_except_explicit_policy`,
`test_no_risk_percentile_in_app_or_scripts`,
`test_no_risk_spctl_read_in_analysis`,
`test_no_risk_spctl_use_in_app_or_scripts`;
`test_no_risk_percentile_key_anywhere_in_counties_json`,
`test_overall_risk_score_matches_csv_risk_score_full_population`;
`test_suffolk_hazard_components_exact`,
`test_suffolk_overall_components_exact`;
`test_combined_flood_convention_string_consistent`,
`test_combined_flood_rank_33_of_3232_in_analysis_json`,
`test_exact_attribution_in_chart_generating_scripts`,
`test_exact_attribution_in_readme_methodology_content`,
`test_no_false_territory_coastal_unknown_or_flood_lower_bound`,
`test_no_placeholders_in_content_publishable_text`,
`test_no_slot_placeholders_anywhere_in_content`;
`test_display_rounding_stored_scores_matches_direct_from_csv`,
`test_stored_scores_retain_at_least_4dp_precision`,
`test_suffolk_tornado_and_resl_display_pinned`;
`test_counties_topojson`,
`test_geometry_join_coverage_exact_known_gaps`.

Selected exact outputs printed by the suite this run:

- `app/index.html: 89,691 bytes, data refs + Suffolk hook present`
  (the suite prints `len(html)` in characters; the file is 89,949 UTF-8
  bytes on disk — round-12 observation D5, still present).
- Suffolk (36103) exact: `RISK_SCORE=97.32824427480917` (rank #85/3144,
  Relatively High), `IFLD_EALT=$193,341,418.62` (rank #40),
  `EAL_VALT=$320,508,679.07`; counties.json Suffolk `riskScore
  97.32824427480917`, `reslScore 94.05216284987277`, inland-flood
  `score 98.31424936386769`, `eal 193341419`.
- Processed data: 3,232 unique FIPS, 58,176 hazard cells range-checked,
  88 null riskScore; 168,236 percentile/score cells range-checked;
  cross-validated 41 counties (every 97th + Suffolk + top-5 EAL +
  1 insufficient).
- Null handling: 88 insufficient-data counties + 11,849 Not Applicable
  hazard cells, all null.
- EAL components cross-validated: 245,632 cells, 73,395 null;
  component sums checked on 49,085, worst |total−sum| $11.00.
- R5-2: half-up(stored, 1dp) == half-up(raw CSV, 1dp) for all 57,314
  scores; Suffolk tornado stored 74.74554707379136 → **74.7**, RESL
  94.05216284987277 → **94.1** (the two rendered values Tier-A must
  observe in the card, §5).
- Geometry: base 3,231 − superseded 9 + patch 11 = 3,232/3,232 NRI
  counties; join coverage 3,221 matched, 11 unmapped CSV FIPS,
  10 orphan geometries (pinned exactly by the suite).

## 2. Static accessibility audit of `app/index.html`

Independently re-verified this round on the identical frozen bytes;
round-12 §2 remains the detailed record. Summary of this round's checks:

### 2.1 Document basics

- `<html lang="en">`, `<meta charset="utf-8">`, descriptive `<title>`
  ("U.S. Climate & Flood Risk Atlas — County-Level Natural Hazard Risk").
- Viewport `width=device-width, initial-scale=1`, exactly once; no
  `user-scalable=no` / `maximum-scale` — pinch zoom not disabled. PASS.
- Media blocks present: `max-width:1180px`, `max-width:680px`,
  `prefers-reduced-motion: reduce`, `forced-colors: active`
  (static presence only; rendering unverified).
- Headings: 1× `h1`, 7× `h2`, 2× `h3`, 2× `h4` in source (including
  JS templates); no duplicate `id`s.

### 2.2 Skip link

- First element in `<body>`:
  `<a class="skip-link" href="#app">Skip to map, county search and report card</a>`
  (the page's only static anchor; no JS-created anchors).
- Off-screen (`top:-60px`), revealed on `:focus` (`top:0`);
  `#04241f` on `--teal #2dd4bf` = **8.83:1** (recomputed).
- Target `<main id="app" hidden tabindex="-1" …>`. PASS with carried-over
  defect D1 (target `hidden` until data load succeeds).

### 2.3 Focus styles

- Global `:focus-visible` 3px teal outline + offset + dark halo;
  `svg#map:focus-visible` inset variant; forced-colors `Highlight`
  outline. **0 `outline:none` anywhere.** Focus outline teal on `--bg`
  = **9.74:1** (recomputed; non-text needs 3:1). PASS statically;
  rendered visibility/obscuration is a Tier-A observation (A4).

### 2.4 ARIA inventory

Source-wide attribute occurrences (static markup + JS templates;
round 12 counted static markup only, hence different totals):
`aria-label` ×13, `aria-pressed` ×12, `aria-hidden` ×11,
`aria-labelledby` ×5, `aria-activedescendant` ×5, `aria-selected` ×4,
`aria-live` ×3, `aria-expanded` ×3, `aria-describedby` ×2,
`aria-controls` / `aria-autocomplete` / `aria-haspopup` /
`aria-disabled` ×1 each. Roles: `option` ×4, `group` ×4, `status` ×3,
`note` / `img` / `combobox` / `listbox` ×1 each. Only two `tabindex`
values (`-1` on `main`, `0` on the map SVG); no positive tabindex.
8 static `<button>`s + dynamically built chips/ranking buttons, 1
`<input>` (search, with real `<label for="search">` and full combobox
wiring). All `aria-labelledby`/`aria-describedby`/`aria-controls`
references resolve (round-12 check, bytes unchanged). Keyboard handlers:
map pan/zoom keys and combobox Arrow/Enter/Escape/Tab (round-12 §2.5).

### 2.5 Contrast (recomputed this round, WCAG 2.x formula)

Spot recomputation matches round 12 exactly; all PASS AA normal text
(≥4.5:1) unless noted:

| Foreground | Background | Ratio |
|---|---|---|
| `--ink #e8f1f8` | `--bg #0a1628` | 15.86:1 |
| `--muted #9db4c8` | `--panel2 #132747` | 6.95:1 |
| `--faint #8aa3ba` (smallest labels) | `--panel2 #132747` | 5.70:1 |
| `--teal #2dd4bf` | `--bg #0a1628` | 9.74:1 |
| `#04241f` (skip link / pressed chip) | `--teal #2dd4bf` | 8.83:1 |
| `#04222e` (pressed flood chip) | `#38bdf8` | 7.70:1 |
| `--line-control #557fa3` (control boundary, non-text) | `--panel2 #132747` | 3.51:1 (≥3:1, WCAG 1.4.11) |

Full pair table incl. rating pills and gradient approximations:
round-12 §2.6 (same bytes, still valid).

### 2.6 Touch targets (new this round — not audited in round 12)

Declared CSS sizes of every interactive element class:

| Control | Declared size | Gap to neighbours |
|---|---|---|
| Metric-switch buttons | `min-height:40px`, padding 8px 6px | segmented group |
| Hazard chips (`.chip`) | `min-height:40px`, padding 8px 13px | `gap:7px` (`.chips`) |
| Zoom buttons | 40×40px fixed | `gap:6px` column |
| Search input (`#search`) | `min-height:44px`, padding 11px 12px | — |
| Search result options | `min-height:40px`, padding 10px | list padding 5px |
| Top-10 ranking buttons | `min-height:44px`, padding 9px 4px | stacked rows |
| Skip link | padding 10px 16px (≈40px+ tall at default font) | — |

Assessment against the standards (static arithmetic only; rendered
sizes at 390px still need Tier-A):

- **WCAG 2.2 SC 2.5.8 Target Size (Minimum), AA — PASS.** Every target
  is ≥40px in both dimensions where fixed, well above the 24×24 CSS px
  minimum; no spacing-exception reasoning is needed.
- **WCAG 2.1 SC 2.5.5 Target Size (Enhanced), AAA (44×44) — partial.**
  Search input and ranking buttons meet 44px height; metric buttons,
  chips, zoom buttons and search options are 40px — 4px short of AAA
  and of Apple HIG's 44pt guidance (Material guidance is 48dp).
  This is **not** an AA failure and not a publish blocker by itself;
  recorded as new observation D7 (§3) for the owner's accessibility
  residual decision. If the owner wants AAA/HIG alignment, it is a
  small CSS change — but any change creates a new freeze hash and
  restarts Tier-A (methodology_round12 §2.1 A5), so it must be decided
  *before* the Tier-A run, not after.
- Smallest text: `.72rem` (≈11.5px at default root size) for minor
  labels, with `--faint` contrast 5.70:1 on the lightest panel —
  legible by contrast, small by size; observation only (D8). No
  WCAG AA minimum font size exists; rendered legibility at 390px is a
  Tier-A observation.

### 2.7 Imagery / no-people check

0 `<img>` elements, 0 `background-image` declarations, 0 JS image
creation; the only external resources are 4 pinned jsDelivr CDN scripts
(d3 7.9.0, topojson-client 3.1.0, d3-geo-projection 4.0.0,
d3-composite-projections 2.0.0). No images of people — indeed no imagery
beyond the choropleth SVG, CSS bars and hatch patterns. (CDN script
contents not audited; CDN runtime behaviour is a Tier-A observation.)

## 3. Defects and observations

**No new blocking or major defect.** App bytes are unchanged since
round 12, so D1–D6 carry over verbatim in substance:

- **D1 (minor):** Skip-link target `#app` is `hidden` until data load
  succeeds (re-hidden on error); pre-load/on-error the skip link points
  at a hidden element. Browser focus behaviour unverified.
- **D2 (minor):** `#status` keeps `aria-live="polite"` while JS switches
  its role to `alert` on error; may downgrade assertiveness in some
  screen readers. Unverified without AT.
- **D3 (minor):** Search combobox Enter with no active option silently
  chooses the first match; hint text describes arrow-then-Enter only.
- **D4 (observation):** County shapes are mouse-only; keyboard/AT path
  is search + Top 10 + report card (stated in UI). Focusable SVG with
  `role="img"` + pan/zoom keys needs a real browser/AT confirmation.
- **D5 (observation):** Suite log labels `len(html)` (89,691 chars) as
  "bytes"; file is 89,949 UTF-8 bytes. Cosmetic, test output only.
- **D6 (observation):** Disabled-state `opacity:.55` ≈3.4–3.7:1
  effective contrast pre-load; WCAG-exempt, usability only.
- **D7 (NEW, observation):** 40px touch targets (metric buttons, chips,
  zoom, search options) pass WCAG 2.2 AA SC 2.5.8 (≥24px) but sit below
  AAA SC 2.5.5 / Apple HIG 44px. Decide before Tier-A freeze; fixing
  after Tier-A would void the run (new hash).
- **D8 (NEW, observation):** Smallest labels `.72rem` (≈11.5px);
  contrast passes AA, rendered legibility at ~390px unobserved.

## 4. Real-browser availability — honest status

Checked this round, without bypassing any policy gate, hosting anything
externally, or opening any port:

- **No browser binary on this machine:** `chromium`, `chromium-browser`,
  `google-chrome`, `google-chrome-stable`, `chrome`, `firefox`,
  `playwright` — none on `PATH`; no `chrom`/`firefox`/`webkit`/
  `playwright` entries in `/usr/bin` or `/usr/local/bin`.
- **No automation libraries:** Python `playwright` / `selenium` modules
  not installed; Node v24.22.1 present but `jsdom`, `playwright`,
  `puppeteer` not resolvable, no `node_modules`, no
  `~/.cache/ms-playwright` or `~/.cache/puppeteer` browser caches.
  Nothing was installed this round (installing a browser + ~150MB of
  binaries, or fetching one, is an owner/manager decision, and a
  locally installed engine still would not by itself produce an
  approved, shareable QA URL).
- **Managed browser:** not available to this QA subagent (generic
  subagents cannot operate the live browser). Project record
  (`STATUS.md`, round 7) already documents that the managed browser
  refused `http://127.0.0.1:8765/app/index.html` (`invalid_request`,
  page never loaded) — localhost is not a route, and it was not retried
  or worked around here.
- **What was therefore NOT done:** no rendered screenshot, no layout /
  overlap / clipping check, no real focus or keyboard pass, no console
  check, no CDN runtime check, no 390px rendering. Real-browser visual
  QA remains at **zero**, exactly as in rounds 4–12. The only honest
  closure routes remain those pre-registered in
  `review/methodology_round12.md` §2: Path A (owner-approved
  browser-reachable URL for the frozen build → Tier-A below), Path B′
  (publish static artefacts, withhold app link), or Path B (recorded
  owner acceptance of the unobserved set). More static/jsdom/unit work
  does not close it (§1.2 construct argument).

## 5. Tier-A checklist — ready to execute on an approved URL

Pre-registered acceptance: `review/methodology_round12.md` §2.1
(A1–A6). The runbook below operationalises it; it changes no criterion.
Execute only on a URL the owner has approved for QA hosting of the
frozen build. Record everything in a new `tests/qa_report_tierA.md`
(or the next round report) with screenshots under
`tests/qa_screenshots/` named with the freeze hash prefix, e.g.
`tierA-3dee013b-desktop-1280.png`, `tierA-3dee013b-mobile-390.png`.

### 5.0 Preconditions (A1 byte identity)

- [ ] Owner-approved QA URL recorded verbatim; date/time, browser
  name+version, OS, device/emulation mode recorded.
- [ ] SHA-256 of `app/index.html` and `data/processed/counties.json`
  recomputed immediately before QA and matched to the freeze
  (`3dee013b…c841` and `6df20208…4720` per `STATUS.md`); state whether
  served bytes were hash-verified (fetch-and-hash) or only
  source-verified. Any edit during QA voids the run.
- [ ] Suite green on the same hash (`python3 tests/test_atlas.py`,
  45/45) — done this round; re-run if the hash ever changes.
- [ ] D7 touch-target decision (keep 40px vs bump to 44px) taken
  *before* this run; a post-run CSS fix restarts Tier-A (A5).

### 5.1 Desktop viewport (≥1280px, real engine) (A2/A3)

- [ ] Full-page screenshot after load completes; map, controls, legend,
  report card, Top 10, methodology/source sections all rendered, no
  overlap/clipping, no horizontal scrollbar.
- [ ] Territory inset callouts/labels **PR / VI / GU / MP / AS** legible,
  in-frame, non-overlapping; territory colouring vs hatching matches
  the selected surface (flood EAL coloured; risk-score hatched).
- [ ] Legend legible with numbered/ranged bins; NA vs insufficient-data
  hatches distinguishable and explained.
- [ ] Suffolk card *rendered* (not merely in DOM): overall 97.3,
  tornado **74.7**, RESL **94.1**, inland flood $193M, B/P/A split
  pointer visible. Screenshot the card.
- [ ] Search: type "Suffolk" → results list appears with counts;
  select Suffolk County, NY by mouse → card + map highlight update.
- [ ] Metric toggle (score ↔ EAL) and hazard switching (incl. inland
  flood, coastal flood, hurricane): map repaint + legend + card +
  Top 10 update consistently; denominators/n labels change correctly.
- [ ] Zoom in/out/reset buttons and map drag-pan work; tooltip on
  county hover shows county + value and does not clip at edges.
- [ ] Browser console clean (0 errors; record any warnings verbatim);
  all 4 CDN scripts loaded; data fetch succeeded.

### 5.2 Mobile viewport (~390px, same engine, emulated) (A2/A3)

- [ ] Full-page screenshot at ~390px width; no horizontal scroll, no
  clipped controls, chips wrap without overlap, tap targets usable.
- [ ] Insets PR/VI/GU/MP/AS still legible/non-overlapping at 390px
  (the known weak point from round 4); legend legible.
- [ ] Suffolk card rendered at 390px with 74.7 / 94.1 visible without
  horizontal scrolling; search usable (input, results, selection);
  metric/hazard switching repaints correctly.
- [ ] Smallest labels (D8, `.72rem`) legible in the screenshot;
  40px targets (D7) tappable without mis-taps on adjacent chips.

### 5.3 Pre-load and error states (A3)

- [ ] With network throttling (or data request blocked/delayed in
  devtools on the approved URL): pre-load state visible and
  non-misleading — controls disabled/queued as designed, no "—"
  legend presented as data, status message explains loading.
- [ ] Clicking metric/hazard controls pre-load does not corrupt state;
  after load completes the queued/default view is consistent.
- [ ] (If feasible on the QA URL) data-fetch failure shows the error
  status and re-hides `#app` without a broken half-rendered page;
  skip-link behaviour in this state recorded against D1.

### 5.4 Keyboard pass (A4)

- [ ] Tab from page top: skip link is first, visibly appears on focus,
  and activating it moves focus as documented (record actual target
  behaviour post-load; compare D1).
- [ ] Focus indicator visible and not entirely obscured on every
  interactive element (WCAG 2.2 SC 2.4.7 / 2.4.11); ≥1 screenshot
  showing a visible focus state.
- [ ] Combobox by keyboard alone: type, ArrowDown/Up (wrap), Enter
  selects Suffolk, Escape closes, Tab closes; Enter-with-no-active
  behaviour recorded against D3.
- [ ] Map keyboard: focus SVG, `+`/`-`/`0` zoom/reset, arrows pan;
  Top-10 buttons and chips operable with Enter/Space; no keyboard trap.

### 5.5 Defect rule and sign-off (A5/A6)

- [ ] Every item above recorded pass/fail with screenshot evidence;
  defects classified P0 (blocks a named A3/A4 observation) / P1
  (misleads about a number, denominator, or rating) / minor.
- [ ] Zero P0/P1 open at sign-off. A fix creates a new hash, suite
  re-run green, Tier-A restarted on the new snapshot. A defect the
  owner keeps is recorded as owner-accepted residual by name.
- [ ] SHA-256 of both frozen files recomputed after QA (A1) and
  recorded; QA report states URL, browser+version, OS, viewports,
  date/time, and served-vs-source hash verification.
- [ ] Next Red Team round inspects the screenshot package against
  A1–A5; the QA agent's own PASS is not closure (A6).
- [ ] Claims discipline: a Tier-A pass licenses only "visually QA'd in
  [browser+version] at desktop and ~390px viewport on [date], frozen
  build [hash prefix]" — not physical-device, Safari/iOS, other-engine,
  320px-reflow, screen-reader, or WCAG-conformance claims (Tier B).

## 6. Verdict

- Tests: **45/45 PASS** (`Ran 45 tests in 15.846s — OK`, exit 0),
  on app bytes identical to the round-12 freeze.
- Static accessibility: skip link, focus-visible, ARIA wiring, keyboard
  handlers, viewport and computed contrast all pass AA on declared
  colours; touch targets pass WCAG 2.2 AA SC 2.5.8 (new D7: below
  AAA/HIG 44px); no people imagery.
- Real browser: **none available locally and none used** — no binary,
  no automation library, managed browser unavailable to this agent and
  documented to refuse localhost. Rendered-layout risk is unchanged
  and remains the open major (R12-1) pending an owner-approved QA URL
  or recorded residual acceptance.
- Tier-A runbook (§5) is ready to execute verbatim the moment an
  approved URL exists; decide D7 before running it.
- No code was modified; this report is the only file written.
