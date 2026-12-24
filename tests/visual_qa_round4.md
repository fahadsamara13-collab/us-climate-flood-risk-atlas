# Visual QA — Round 4 (agent A8)

Date: 2026-12-23. App: `app/index.html` served from project root (`python3 -m http.server 8791`).

## Browser availability — honest status

**No usable standalone headless browser in this VM.** Evidence:

- `chromium`, `chromium-browser`, `google-chrome`, `playwright`, `firefox`, `wkhtmltoimage` — none on PATH; no Python/Node playwright or selenium installed.
- The only Chromium present is the managed Muse browser at `/opt/meta-chromium/chrome` (v158.0.8127.123). It refuses standalone startup:
  `ERROR:chrome/app/chrome_main_delegate.cc:1292] Hatch WebGL domain policy is required for browser startup` (exit 2, also with `--headless --disable-gpu --disable-webgl --no-sandbox`; CDP port never opens). This is a deliberate policy gate of the browser-task infrastructure; not circumvented.
- Fallback used (per brief): **jsdom** (installed light, 29 packages, in `/tmp` only) running the *real* app code + real CDN scripts (d3 7.9.0, topojson-client, d3-geo-projection, d3-composite-projections 2.0.0) + real data files, with only `fetch`/`matchMedia`/`ResizeObserver`/`scrollIntoView` polyfills. The rendered SVG path geometry + fills were then rasterized with PIL to PNGs that I visually inspected. These are **map renders from the app's own output**, not full-page browser screenshots: layout, typography, legend rendering, and mobile overflow could NOT be pixel-verified. A real-browser pass (desktop + 390px) is still owed before publishing.

## Screenshots / renders saved (`tests/qa_screenshots/`)

| File | What it is |
|---|---|
| `01_map_risk_score.png` | Overall Risk score map, rasterized from app-rendered SVG paths/fills (1400×900, navy bg) |
| `01_map_risk_score_insets_crop.png` | Bottom crop: AK/HI insets + territory specks |
| `02_map_eal.png` | After clicking "EAL total" (Inland Flooding EAL) — same method |
| `02_map_eal_insets_crop.png` | Bottom crop of EAL view |

Note: hatched Insufficient-Data counties render flat gray in my rasterizer (pattern fills can't rasterize this way); in the app they are `url(#pattern-insufficient)`.

## Checks — pass/fail

| Check | Result | Evidence |
|---|---|---|
| Map renders | ✅ PASS | Visually inspected: CONUS + AK + HI choropleth, county boundaries crisp, no holes/gaps |
| 3,232 geometries drawn | ✅ PASS (exact) | 3,234 `<path>` in `#map` = 3,232 counties + 2 unfilled outline paths. Fill census sums to exactly 3,232: bins 314/629/628/472/629/314/158 (=3,144 scored) + 88 `url(#pattern-insufficient)` |
| Territory insets AK/HI | ✅ PASS | Both clearly drawn, colored, inside frame, not clipped |
| Territory insets PR/VI/GU/MP/AS | ⚠️ PARTIAL | Present inside bounds (path x∈[8,967], y∈[29,581]) but rendered as a near-invisible speck cluster at bottom-right at default zoom; a viewer cannot identify them. See bug B1 |
| Legend numbered bins | ✅ PASS (DOM) | "Risk percentile (n=3,144 scored) 1 · <10.0 … 7 · 95.0+", plus NA + Insufficient entries and "colour alone does not identify a bin" note. Pixel legibility not verified (no browser) |
| Suffolk report card | ✅ PASS | Click `#suffolk-btn` → card: 97.3 percentile (n=3,144), Relatively High, $321M EAL, $210/capita vs $564 median, component split $277M/$2.74M/$40.3M, pop 1,524,969, SOVI 21.6, RESL 94.0, Inland Flooding 98.3 / $193M |
| Search | ✅ PASS | Typing "Suffolk" → Suffolk County NY / MA / VA results |
| Metric switch | ✅ PASS | EAL total + EAL per capita both update title, legend bins ($5.8M…$214M+; $210…$1.04K+), `aria-pressed`; EAL map visually metro-concentrated, clearly different from score map |
| Hazard buttons | ✅ PASS | 19 buttons (Overall + 18 hazards) each with scored-n (e.g. Coastal n=500, Tsunami n=65, Hurricane n=2,397) |
| Navy/teal style | ✅ PASS | Page bg `#0c1c34`, ramp `#1b3358→#0b5563→#0d8a6a→#57a773→#c9b458→#e07a3f→#d62828` |
| No people imagery | ✅ PASS | Zero `<img>` elements in rendered DOM |
| Attribution footer | ✅ PASS | Exact FEMA non-endorsement attribution + source line (NRI v1.20 Dec 2025, Census boundaries) present in footer |
| Console errors | ✅ PASS | Zero console errors/warnings during load + Suffolk click + both metric switches + search (jsdom virtualConsole) |
| Headline stats | ✅ PASS | 3,144/3,232 scored, $154B EAL, Suffolk 97.3 — match STATUS.md |
| Mobile 390px layout/overflow | ❌ NOT VERIFIED | No browser. Static signals only: viewport meta present, media queries at 1180px and 680px, no `100vw`/`min-width`/`overflow-x` hacks found. Needs real-browser check |
| Desktop full-page layout | ❌ NOT VERIFIED | Same reason |

## Bugs / findings (report only — app not edited)

- **B1 (minor, visual):** PR/VI/GU/MP/AS insets are technically drawn but practically invisible specks at default zoom (bottom-right). If the "3,232 drawn incl. territories" claim is made publicly, consider inset labels or a minimum-size territory callout so a viewer can actually see them.
- **B2 (minor, cross-surface):** Suffolk RESL shows **94.0** in the app report card vs **94.1** in STATUS.md verified numbers. One of them is stale — reconcile (rounding sweep item).
- **B3 (check):** Hurricane button says n=2,397 scored; STATUS round-4 list mentions README "hurricane rank #74 of 2,485" — different universes (2,397 vs 2,485) need the same convention fix as the combined-flood rank.
- **B4 (robustness, low):** Before data loads, clicking a metric button renders legend bins with "—" placeholders and switches the title to "Inland Flooding — …" even though Overall was selected. Only reachable during the loading window / if fetch fails; harmless but looks broken if data load stalls. (Observed in a run where my harness broke fetch; in a real browser this is the slow-network path.)
- Not a bug: `scrollIntoView` unguarded — fine in real browsers, only jsdom lacked it.

## Verdict

App logic, data rendering, interactions, legend, attribution, and the 3,232-geometry claim all verified working. **Still missing: one real-browser visual pass** (desktop + mobile screenshots, legend/typography legibility, mobile overflow, territory inset appearance with real hatching). That requires the managed browser task route, since standalone Chromium is policy-blocked in this VM.
