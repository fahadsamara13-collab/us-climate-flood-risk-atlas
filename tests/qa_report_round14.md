# QA Report — Round 14

Date: 2026-12-24. Scope: test-suite execution, frozen-build hash
verification, inventory of existing jsdom/static evidence and its limits,
claim-by-claim audit of publishable surfaces, and accessibility residual
inventory. This report is the only file written; no app, content, or test
code was edited. Nothing was published or hosted.

**Owner decision applied throughout (2026-12-24):** jsdom/static-only QA is
accepted; no temporary hosting will be requested again. R13-1 (real-browser
visual QA) is therefore closed as a **documented owner-accepted residual**,
not as a pass — and every UI claim must be worded to match the absence of
real-browser verification.

## 1. Test suite result — 44/45, one guard failure (not a data/app failure)

Command: `cd ~/workspace/climate-risk-atlas && python3 tests/test_atlas.py`

Exact result: **`Ran 45 tests in 14.539s — FAILED (failures=1)`, exit 1**
(44 tests `ok`, 0 errors, 0 skipped). This differs from round 13's 45/45.

The single failure is
`TestRound4PublishableGuards.test_no_placeholders_in_content_publishable_text`.
Its regex includes `\bplaceholder`, which now matches the legitimate
technical phrase **"64 No Rating placeholder zeros"** (FEMA's zero score
values for No Rating counties) in publishable text. The 10 flagged lines:
`content/github_release_notes.md:70,115`, `content/linkedin_post.md:20,26`,
`content/medium_article.md:40,42,64`, `content/storymaps_outline.md:31,46,81`.
None is an actual editorial placeholder; the guard cannot distinguish the
domain term from a drafting placeholder.

All data, geometry, rounding, attribution, and app-structure tests pass,
including: 3,232 unique FIPS; 88 null riskScore; 11,849 Not Applicable cells
null; Suffolk exact (RISK_SCORE 97.32824427480917, IFLD EAL $193,341,418.62,
RESL 94.05216284987277 → 94.1, tornado 74.74554707379136 → 74.7);
57,314 scores with no double-rounding mismatch; geometry 3,232/3,232 drawn.

**Required fix before any "suite green" claim (owner/manager choice, not
made here):** either (a) narrow the guard to exempt the exact phrase
"No Rating placeholder zeros", or (b) rename the phrase everywhere to
"64 No Rating zero-score records". Until then, every surface claiming
"45/45" (README.md:24,159,305; docs/methodology.md §9) is stale and must
read "44/45, one placeholder-guard false positive on 'No Rating placeholder
zeros'" or be updated after the fix and a green re-run.

## 2. Frozen-build hashes — both match exactly

```
3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841  app/index.html
6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720  data/processed/counties.json
```

Both SHA-256 values match the frozen values given for this round,
character for character. The app and processed data are byte-identical to
the round 9–13 freeze, so all jsdom evidence gathered on this hash
(rounds 9–10) and all static audits (rounds 12–13) still describe the
current build. No re-verification of app behaviour was needed or claimed.

## 3. What the jsdom/static evidence proves — and what it does not

### Evidence that exists

- **jsdom on the exact frozen hash** (`tests/qa_report_round9.md`,
  `tests/qa_report_round10.md`, jsdom 31.3.0, real app code + real CDN
  scripts + real data, only `fetch`/`matchMedia`/`ResizeObserver`/
  `scrollIntoView` polyfilled): exactly 3,232 `path.county` elements with
  fill census summing to 3,232; zero console errors/warnings; search
  combobox (typing, ArrowDown, Enter, Escape, no-match, 2-char minimum)
  with correct `aria-expanded`/`aria-activedescendant`/`aria-selected`
  and live-region announcements written; metric switching (score / EAL
  total / EAL per capita) and hazard switching (Overall, Inland n=3,144,
  Coastal n=500, Tornado, Hurricane n=2,397, Tsunami n=65) updating title,
  legend denominators, ranking, and `aria-pressed`; Suffolk button and
  report card values (97.3, RESL 94.1, tornado 74.7, B/A/P split);
  pre-load controls disabled and switches queued (B4); map keyboard
  handler dispatch (arrows pan, `+` zoom, `0` reset) changing the zoom
  transform; skip link present first in body; all ARIA references resolve;
  zero `<img>` elements (no people imagery).
- **Earlier jsdom + PIL rasterisation** (`tests/visual_qa_round4.md`,
  `tests/visual_qa_round5.md`; pre-freeze builds): territory callout
  boxes/labels PR/VI/GU/MP/AS in-frame with geometry inside boxes (B1),
  RESL 94.1 (B2), pre-load guard (B4), metric/hazard/search regressions.
  Rasters in `tests/qa_screenshots/`: `01_map_risk_score.png`,
  `02_map_eal.png` (+ insets crops), `round5_01…05_*.png`,
  `round9_01_map_overall_score_jsdom_raster.png`. These are rasterisations
  of the app-rendered SVG geometry/fills — **not browser screenshots**:
  hatch patterns, dashed strokes, label halos, fonts (DejaVu substituted),
  legend, and page layout are approximations or absent.
- **Static audits** (`tests/qa_report_round13.md` §2, round 12): viewport
  meta without zoom disabling; breakpoints ≤1180px/≤680px present;
  `prefers-reduced-motion` and `forced-colors` blocks present; heading
  order, no duplicate ids; skip-link CSS reveal rule; `:focus-visible`
  3px outline, 0 `outline:none`, focus teal 9.74:1 on background; full
  ARIA attribute/role inventory; WCAG 2.x contrast computed from declared
  hex colours — all text pairs pass AA (worst `--faint` 5.70:1 on
  `--panel2`; ink 15.86:1; pressed chip 8.83:1; control boundary 3.51:1
  ≥ 3:1 SC 1.4.11); touch targets ≥40px declared (pass WCAG 2.2 AA
  SC 2.5.8 ≥24px; 40px items below AAA/HIG 44px); 390px layout arithmetic
  (visual_qa_round5: 362px column, derived fits, tooltip clamp) — derived,
  not rendered.

### What it does NOT prove (owner-accepted residual, R13-1)

- Rendered layout at any width: overlap, clipping, wrapping, scrollbars,
  stats-card behaviour, legend/typography legibility as painted.
- Anything at 390px as rendered, incl. territory-label legibility
  (statically ≈4.5px — expected illegible until zoom), iOS Safari
  focus auto-zoom (search input 15.2px < 16px threshold).
- Focus visibility/obscuration in a real browser (SC 2.4.7/2.4.11),
  skip-link reveal and target behaviour on real Tab (target is `hidden`
  pre-load, D1), real keyboard/IME behaviour.
- CDN runtime in a browser: the four pinned jsDelivr scripts (d3 7.9.0,
  topojson-client 3.1.0, d3-geo-projection 4.0.0,
  d3-composite-projections 2.0.0) ran under jsdom, but browser fetch,
  CORS, caching, and paint timing are unobserved; console cleanliness in
  a browser is unobserved.
- Assistive-technology behaviour: accessibility-tree exposure of the SVG
  `role="img"` + desc, screen-reader announcement timing/assertiveness
  (D2), combobox with a real screen reader. No AT was run.
- Colour appearance as painted (hatches, gradients, forced-colors and
  reduced-motion *effects*), and any WCAG conformance claim.

Licensed claim, in full: "Functionally tested in jsdom on the frozen build
(3,232 county paths, 0 console errors, search/switching/report verified at
DOM level) and statically audited for contrast/ARIA/touch targets;
rendered layout, mobile rendering, focus visibility, and
assistive-technology behaviour have not been verified in a real browser
(owner-accepted residual, 2026-12-24)." Anything shorter must not imply
more than this.

## 4. Claim audit of publishable surfaces

Grep terms: interactive, responsive, mobile, accessible/accessibility,
WCAG, colourblind/colorblind, works, tested, browser — over `README.md`,
`content/*.md`, `docs/methodology.md`, and user-visible text/meta in
`app/index.html` (CSS selectors and JS internals excluded; they make no
public claim). "Responsive", "accessible" (as a product claim), and
"works" do not occur on any publishable surface — good. Verdicts:

### Downgrade / update required (16 lines)

| Location | Claim | Exact replacement |
|---|---|---|
| README.md:3 | "An interactive, county-level atlas…" | "A county-level atlas of natural-hazard risk… with an interactive web app (functionally tested in jsdom; rendered layout not verified in a real browser — see Status)." |
| README.md:29,35 | R13-1 open, "needs a browser-reachable URL / owner-approved hosting" | "R13-1 real-browser visual QA is closed as a documented owner-accepted residual (2026-12-24): jsdom/static QA accepted, no hosting; rendered layout/mobile/focus/AT behaviour unverified, and UI claims are worded accordingly." Delete the hosting request. |
| README.md:39,172,307,341 | "documented accessibility residual" (unnamed) | Name it: "accessibility residual (tests/qa_report_round14.md §5: not colourblind-safe as standalone encoding; 40px targets below AAA/HIG 44px; D1–D8) awaiting owner acceptance." |
| README.md:159,164–165,171 | "suite 45/45… real-browser visual QA… still outstanding (major R13-1)" | "suite 44/45 (one placeholder-guard false positive, round 14); real-browser visual QA closed as owner-accepted residual 2026-12-24, not performed." |
| README.md:230 | "Interactive atlas web application" | "Atlas web application (interactive; jsdom-tested, not real-browser-verified)" |
| README.md:305,316–317,321–322 | "45/45… R13-1… not a real-browser pass… Next: 1. Real-browser visual QA… screenshots" | Update suite count per §1; replace roadmap item 1 with the owner-accepted-residual wording above; do not re-request hosting/screenshots. |
| content/github_release_notes.md:65 | "First public release of an interactive GIS atlas…" | "First public release of a GIS atlas… (interactive web app included; functionally tested in jsdom, rendered layout not verified in a real browser)." |
| content/github_release_notes.md:80 | "Interactive atlas app (`app/index.html`, static; serve…)" | "Atlas app (`app/index.html`, static HTML/CSS/JS; serve the repository root over HTTP and open `/app/`; jsdom-tested, not real-browser-verified)" |
| content/linkedin_post.md:15 | "an interactive GIS analysis" | "a GIS analysis with an interactive atlas app (jsdom-tested; real-browser rendering not verified)" — or, if space forbids, "a GIS analysis" (drop "interactive"). |
| content/linkedin_post_short.md:17 | "an interactive GIS analysis" (owner-approved short post) | Same as above; the qualifier costs ~55 chars — recount against the 3,000 limit, or drop "interactive" (safest within limit). Do not publish "interactive" unqualified while no live app link is included. |
| content/linkedin_post_trimmed_round12.md:17 | "an interactive GIS analysis" | As linkedin_post.md:15. |
| content/medium_article.md:20 | "An interactive GIS atlas of FEMA…" | "A GIS atlas of FEMA… (interactive app jsdom-tested; real-browser rendering not verified)" |
| content/storymaps_outline.md:35 | "Interactive/map-tour choropleth" | "Map-tour choropleth (StoryMaps-native; atlas app itself jsdom-tested only)" |
| content/storymaps_outline.md:75,77 | "Embedded interactive atlas (iframe/app embed)… Interactive; default layer…" | Keep only if an embed/link is actually approved and added; otherwise "Linked atlas app (jsdom-tested; real-browser rendering not verified) or static map exports". An embed claim implies a hosted, browser-verified app that does not exist. |
| docs/methodology.md:457 | "real-browser visual QA remains the open major blocker (Red Team round 7, R7-1 = R6-1)" | "real-browser visual QA was closed 2026-12-24 as a documented owner-accepted residual (jsdom/static QA accepted, no hosting); no rendered-layout, mobile, focus-visibility, or AT claim is made." |
| app/index.html:7 (meta description) | "Interactive choropleth atlas of…" | Keep "Interactive" only with the §3 licensed disclosure on the page/README; standalone meta should read "Choropleth atlas of…" (meta text travels without context). Note: editing app/index.html changes the frozen hash and voids jsdom-on-hash evidence — owner decision; if the hash must stay frozen, keep the meta and rely on README disclosure. |

### Keep as-is (already honest or not a UI claim)

- README.md:249 "open <http://localhost:8000/app/> in a browser" — run
  instructions, not a verification claim. Keep.
- content/linkedin_post.md:30 "every variant tested" — sensitivity
  analysis variants, not UI testing. Keep.
- Checklist lines (internal, not publishable text):
  github_release_notes.md:131, linkedin_post.md:59–60,
  linkedin_post_short.md:43–44, linkedin_post_trimmed_round12.md:43,50,
  medium_article.md:104, storymaps_outline.md:97–98 ("must be tested
  before publishing", "legible at mobile size", "Mobile preview checked")
  — future checks, correctly stated as not yet done. Keep; they must not
  be ticked without the check actually happening.
- docs/methodology.md:552,558,564,606–610 — accessibility section already
  states "computed check, not a user test and not a WCAG conformance
  claim" and "not colourblind-safe as a standalone encoding". Keep
  verbatim; it is the model wording. ("colourblind-tested ramp" at :610
  describes a hypothetical future ramp — keep, it is clearly conditional.)
- app/index.html visible text: :263 "Pick a hazard, search for a county,
  or click the map", :313/:1164/:1166/:1169 "click a county", :320/:935
  "Use the county search to select a county by keyboard…", :328–329
  keyboard instructions, :1230 "hover, search, or click a county…",
  :1657 "(browsers block fetch() from file:// pages…)". These are usage
  instructions whose handlers are jsdom-verified; they claim no rendered
  or AT behaviour. Keep. (Editing any of them breaks the freeze hash.)
- app/index.html:11,13,473–481 comments citing WCAG ratios — internal
  code comments matching the computed values. Keep.

**Count: 16 lines need downgrade/update** (grouped above; README status
block counts as its constituent lines 29,35,39,159,164,165,171,172,305,
307,316,317,321,322,341 plus :3 and :230 — if the README status block is
rewritten once, the distinct edits are: README status/roadmap rewrite,
README:3, README:230, github:65, github:80, linkedin:15, linkedin_short:17,
linkedin_trimmed:17, medium:20, storymaps:35, storymaps:75/77,
methodology:457, app meta:7 = **13 distinct edits**).

## 5. Accessibility residual inventory (for owner decision)

Static PASS (declared colours / source, round 13 §2): all text ≥5.70:1
(AA normal text 4.5:1); control boundaries 3.51:1 (SC 1.4.11 ≥3:1);
focus outline 9.74:1, no `outline:none`; skip link present with reveal
rule, 8.83:1; ARIA wiring resolves, live regions written in jsdom;
touch targets ≥40px (WCAG 2.2 AA SC 2.5.8 pass); viewport allows pinch
zoom; reduced-motion/forced-colors blocks present; legend bins numbered
with ranges + "colour alone does not identify a bin"; hatches 4.6–5.7:1
between stripes, angle+hue distinguished; no people imagery.

Open residuals requiring owner acceptance or a fix (any app fix changes
the freeze hash and restarts jsdom-on-hash evidence):

1. **Colour encoding:** app ramp adjacent steps 1.41–1.95:1 (no pair
   ≥3:1; darkest steps 1.37/2.06:1 vs map background; greyscale order
   non-monotonic at amber→red); chart/hero ramps unchanged (adjacent
   1.2–2.4:1, ΔE ≈5). Verdict stands: **not colourblind-safe as a
   standalone encoding**; mitigations are numbered/ranged legends, rating
   words, exact values. Owner: accept with that wording, or commission a
   colourblind-tested ramp for chart/hero scripts.
2. **D7 touch targets:** metric buttons, chips, zoom, search options at
   40px — AA pass, below AAA SC 2.5.5 / Apple HIG 44px.
3. **D8 small text:** `.72rem` (≈11.5px) labels; contrast passes,
   rendered legibility at 390px unobserved. Territory inset labels
   statically ≈4.5px at 390px — effectively unlabelled on phones.
4. **D1** skip-link target `hidden` until data loads; **D2** `#status`
   `aria-live="polite"` with role switched to `alert` (assertiveness
   unverified); **D3** combobox Enter with no active option picks first
   match, hint doesn't say so; **D4** county shapes mouse-only
   (keyboard/AT path is search + Top 10 + report, stated in UI; SVG
   `role="img"` + pan/zoom keys unconfirmed in AT); **D6** disabled-state
   ≈3.4–3.7:1 effective contrast (WCAG-exempt).
5. **Unverified-by-design (owner-accepted 2026-12-24):** rendered focus
   visibility/obscuration, 390px rendering/overflow, iOS focus zoom
   (15.2px input), sr-only heading pattern scroll behaviour, CDN runtime
   and console in a real browser, all AT/screen-reader behaviour,
   forced-colors/reduced-motion effects. No WCAG conformance claim may
   be made; only the §3 licensed wording.

## 6. Summary

- Suite: **44/45** (`Ran 45 tests in 14.539s — FAILED (failures=1)`,
  exit 1); sole failure is the placeholder guard matching "No Rating
  placeholder zeros" on 10 content lines — fix guard or phrase, then
  re-run before claiming green.
- Frozen hashes: **both match exactly**; jsdom/static evidence on this
  build remains valid.
- R13-1: closed as documented owner-accepted residual; hosting is not
  re-requested. UI claims must use the §3 licensed wording.
- Claims needing downgrade/update: **16 lines / 13 distinct edits** (§4),
  mostly unqualified "interactive" and stale README status/roadmap text
  (open-major/hosting language, "45/45").
- Accessibility: static AA contrast/ARIA/touch-target PASS on declared
  values; residuals in §5 remain for explicit owner acceptance, headed
  by "not colourblind-safe as a standalone encoding".
