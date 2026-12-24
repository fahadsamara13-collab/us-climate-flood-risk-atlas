# QA Report — Round 7

- **Date:** 2026-12-23 (run at 21:57 UTC)
- **Scope:** (1) run `tests/test_atlas.py` and record the count/result verbatim; (2) static inspection of `app/index.html`: CDN links and versions, relative `fetch` paths and target-file existence, pre-load guards, territory inset callouts (PR/VI/GU/MP/AS), `fmtScore` half-up rounding, absence of images of people/women and of external image links; (3) compare fingerprints of `app/index.html` and `data/processed/counties.json` against `STATUS.md` if stated there.
- **Method:** test-suite execution + static inspection only. **No real-browser check was performed in this round**; nothing below claims rendered-pixel, runtime-CDN, or device-layout verification.
- **Files modified:** this report only. Nothing was published externally.

## Verdict summary

| # | Check | Verdict |
|---|-------|---------|
| 1 | `tests/test_atlas.py` full suite | **FAIL — 42/45 pass, 3 failures**, all three caused by `content/audit_round6.md` tripping publishable-text guards (see §1) |
| 2 | CDN links / pinned versions | **PASS** (static) — 4 pinned jsDelivr scripts, no other external URLs; no SRI `integrity` attributes |
| 3 | Relative `fetch` paths + target files exist | **PASS** — all 3 paths resolve and parse |
| 4 | Pre-load guards | **PASS** (static) |
| 5 | Territory inset callouts PR/VI/GU/MP/AS | **PASS** (static; runtime rendering unverified) |
| 6 | `fmtScore` decimal half-up | **PASS** (static + suite pin + independent Decimal spot checks) |
| 7 | No images of people/women, no external image links | **PASS** — zero image references of any kind |
| 8 | Fingerprints vs `STATUS.md` | **NOT STATED in `STATUS.md`** — nothing to match; current hashes recorded in §8. Note: `STATUS.md`'s "tests 45/45 manager-verified" no longer matches the current tree (see §1) |

---

## 1. Test suite — FAIL (42/45)

Command (from project root `~/workspace/climate-risk-atlas`):

```sh
python3 tests/test_atlas.py; echo EXIT:$?
```

Literal result (tail of stderr, verbatim):

```
Ran 45 tests in 23.603s

FAILED (failures=3)
EXIT:1
```

So: **45 tests ran, 42 passed, 3 failed, 0 errors, 0 skips.** All 3 failures are in `TestRound4PublishableGuards` and all 3 name the same file, `content/audit_round6.md` (an internal audit note that the guards scan as publishable `content/` text):

1. `test_combined_flood_convention_string_consistent` — `content/audit_round6.md` contains `#33 of 3,144` in a robustness parenthetical; the guard bans that string outright in `content/`:
   > `'#33 of 3,144' outside a clearly labelled robustness context (banned outright in content/) on publishable surfaces (1)`
2. `test_no_false_territory_coastal_unknown_or_flood_lower_bound` — the audit note *quotes* the banned phrasing while certifying its absence (`no "lower bound" / "coastal eal unknown" phrasing`), and the grep guard cannot distinguish quotation from assertion (2 hits, both in `content/audit_round6.md`).
3. `test_no_placeholders_in_content_publishable_text` — the audit note contains the words `bracket placeholders` / `TODO/TBD` while certifying their absence (3 lines: 7, 153, 157 of `audit_round6.md`).

Interpretation: no data, geometry, rounding, or app defect is implicated — every data/geometry/rounding test passed (highlights from the suite's own `[qa]` stdout: `R5-2 display: half-up(stored, 1dp) == half-up(raw CSV, 1dp) for all 57,314 scores`; `geometry: base 3231 - superseded 9 + patch 11 = 3232/3232 NRI counties`; `null handling: 88 insufficient-data counties + 11,849 Not Applicable hazard cells all null`; Suffolk `riskScore 97.32824427480917`, `reslScore 94.05216284987277`, inland-flood EAL `$193,341,419`). The failure is a placement/scope problem: an internal audit file lives in `content/`, where the publishable-text guards treat its quoted banned strings as violations. Fixes (not applied here — QA round, report only): move `content/audit_round6.md` out of `content/` (e.g. to `review/`), or exempt audit files in the three guards. Either way the suite must be re-run to green before any "45/45" claim is repeated.

Note the discrepancy this creates: `STATUS.md` (line 4) currently states "tests **45/45 manager-verified**", which does not match the tree as tested in this round.

## 2. CDN links and versions — PASS (static)

Command: `grep -nE 'https?://|cdn|src=|href=' app/index.html`

Exactly four external references exist in the whole file, all pinned-version jsDelivr scripts (lines 354–360):

| Line | URL | Version |
|------|-----|---------|
| 354 | `https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js` | d3 7.9.0 |
| 355 | `https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/dist/topojson-client.min.js` | topojson-client 3.1.0 |
| 356 | `https://cdn.jsdelivr.net/npm/d3-geo-projection@4.0.0/dist/d3-geo-projection.min.js` | d3-geo-projection 4.0.0 |
| 360 | `https://cdn.jsdelivr.net/npm/d3-composite-projections@2.0.0/d3-composite-projections.min.js` | d3-composite-projections 2.0.0 |

- All versions are exact pins (no `@latest`, no ranges, no unversioned paths).
- No other `http(s)://` URL appears anywhere in the file (verified with `grep -nEo 'https?://[^"'\'' )]+' app/index.html` — same 4 lines).
- Caveat: no `integrity=` (SRI) or `crossorigin=` attributes (`grep -nEi 'integrity=|crossorigin='` → no matches). Acceptable for a draft, worth adding before public hosting.
- Runtime availability / export shape of these CDN builds was **not** fetched or executed in this round; the only runtime guard verified statically is the `typeof d3 === "undefined" || typeof topojson === "undefined"` bail-out in `load()` (line 1415) and the `typeof d3.geoAlbersUsaTerritories === "function"` check (line 847).

## 3. Relative fetch paths and target files — PASS

Command: `grep -nE 'fetch\(|counties\.json|counties-10m|missing_counties' app/index.html`

Path constants (lines 388–390), all relative to `app/`:

```js
var DATA_URL  = "../data/processed/counties.json";
var MAP_URL   = "../maps/counties-10m.json";
var PATCH_URL = "../maps/missing_counties.geojson";
```

Fetched in `load()` via `Promise.all([fetchJson(DATA_URL), fetchJson(MAP_URL), fetchJson(PATCH_URL).catch(...)])` (lines 1425–1426); the patch fetch is failure-tolerant (resolves `null`), the other two are not. `fetchJson` (line 732) uses `cache: "no-cache"`.

Existence and parseability, resolved from `app/` (reproducible):

```sh
ls -l data/processed/counties.json maps/counties-10m.json maps/missing_counties.geojson
python3 -c "
import json
d=json.load(open('data/processed/counties.json')); print(len(d['counties']))
t=json.load(open('maps/counties-10m.json')); print(len(t['objects']['counties']['geometries']))
g=json.load(open('maps/missing_counties.geojson')); print(len(g['features']))"
```

Observed: `data/processed/counties.json` 11,378,192 bytes, parses, **3,232 counties**; `maps/counties-10m.json` 842,143 bytes, parses, objects `counties/states/nation`, **3,231 county geometries**; `maps/missing_counties.geojson` 46,106 bytes, parses, **11 patch features** (3,231 − 9 superseded + 11 patch = 3,232, as pinned by the suite). The paths therefore require serving the project root over HTTP (the error branch at lines 1463–1474 says exactly this, including the `file://` fetch block); opening `app/index.html` alone from a copied `app/` folder would break all three fetches — by design, and messaged.

## 4. Pre-load guards — PASS (static)

Command: `grep -nE 'hidden|disabled|state\.loaded|pendingHazard|pendingMetric|setControlsEnabled' app/index.html`

Four independent layers, unchanged from round 6:

1. **Hidden shell:** `<main id="app" hidden>` (line 253); unhidden only at line 1455, after `state.loaded = true` (1453) and `setControlsEnabled(true)` (1454); re-hidden on error (1465).
2. **Disabled in markup:** metric buttons (lines 264–266) and Suffolk button (line 273) carry `disabled` before any JS runs; hazard chips do not exist until `buildHazardSwitcher()` runs inside the successful-load branch (line 1445).
3. **State gate + queue:** `state.loaded` starts `false` (line 459); `load()` resets it and disables controls at entry (1413–1414); `setHazard()`/`setMetric()` return early when `!state.loaded`, queuing into `pendingHazard`/`pendingMetric` (lines 789, 800); Suffolk handler is a no-op pre-load (1481); queued choices are applied before first render (1437–1442).
4. **Failure path stays guarded:** `.catch` sets `state.loaded = false`, disables controls, hides the app (1463–1465); missing D3/topojson CDN bails before any render (1415–1419).

## 5. Territory inset callouts PR/VI/GU/MP/AS — PASS (static)

Command: `grep -nE 'territor|callout|PR-VI|geoAlbersUsaTerritories' app/index.html`

- Projection: `d3.geoAlbersUsaTerritories().fitExtent([[8, 8], [967, 602]], fc)` (line 849), gated by a `typeof … === "function"` check (847); fallback `geoAlbersUsa` sets `territoriesShown = false` and the coverage note then explicitly states the territories are **not shown** (lines 1006–1008) rather than dropping them silently.
- Callouts (lines 908–922): four dashed boxes — `PR-VI` (FIPS prefixes 72/78, separate PR and VI labels), `MP` (69), `GU` (66), `AS` (60). Positions derive from actual projected geometry bounds (`state.path.bounds`, lines 923–933), never hard-coded coordinates; minimum size 38×22 viewBox units, clamped inside the frame (lines 945–947); CSS dashed teal stroke + `pointer-events:none` + halo labels (lines 114–121); each `<title>` and the coverage note state "inset placement is not geography" (lines 910–921, 1001–1005); a callout is skipped if its geometry is absent (line 939).
- Unverified here (needs a real browser): whether labels (offsets up to ±26 viewBox units; label positions are **not** clamped, only boxes are) stay in-frame and clear of neighbouring geometry at default zoom, and mobile legibility. This remains the known open evidence gap; this round does not close it.

## 6. `fmtScore` half-up — PASS

`fmtScore` is defined at line 506 (comment block lines 490–505). It does **not** use `toFixed(1)` (binary-float rounding); it takes `String(Math.abs(n))` (shortest round-trip decimal), then rounds the tenths digit up iff the hundredths digit is `>= "5"` (line ~533, `if ((frac.charAt(1) || "0") >= "5")`), with digit-by-digit carry (e.g. 99.95 → "100.0") and exponent-form handling. Null/non-numeric input returns `"—"`. All score surfaces route through it (grep `fmtScore(`: tooltip 1123, report card 1205/1216/1231/1233, ranking 1279/1284, hazard rows 1372/1380/1382/1386).

Independent spot checks this round (`Decimal.quantize(Decimal("0.1"), ROUND_HALF_UP)`):

```
94.05216284987277 -> 94.1    (Suffolk RESL)
74.74554707379136 -> 74.7    (Suffolk tornado)
97.32824427480917 -> 97.3    (Suffolk overall)
94.05 -> 94.1   94.049 -> 94.0   99.95 -> 100.0   0.05 -> 0.1
```

Consistent with the suite pins that passed in §1 (`R5-2 display: half-up(stored, 1dp) == half-up(raw CSV, 1dp) for all 57,314 scores`; `tornado stored=74.74554707379136 -> 74.7, RESL stored=94.05216284987277 -> 94.1`).

## 7. No images of people/women, no external image links — PASS

Commands:

```sh
grep -nEi '<img|background-image|\.(png|jpe?g|gif|webp|svg)|unsplash|pexels|pixabay' app/index.html   # -> no matches
grep -nEo 'https?://[^"'\'' )]+' app/index.html                                                        # -> only the 4 CDN scripts in §2
```

There are **zero** `<img>` tags, zero CSS `background-image`, zero image-file references, and zero external image URLs in `app/index.html`. The only `url(...)` values are internal SVG hatch-pattern fills (`url(#pattern-na)`, `url(#pattern-insufficient)`, lines 444–445). The words "person/people" occur only in FEMA population-equivalence methodology text (e.g. line 341, "$13.7M per person"), not as imagery. The page is maps/data only, navy/teal, as required.

## 8. Fingerprints vs `STATUS.md` — NOT STATED there

Command: `grep -nEi 'sha256|md5|fingerprint|hash' STATUS.md` → **no matches**. `STATUS.md` records no fingerprint for `app/index.html` or `data/processed/counties.json`, so there is nothing to match against; this check is recorded as "not stated", not as a pass.

Current fingerprints (reproducible with `sha256sum app/index.html data/processed/counties.json` and `md5sum …`), unchanged between the start and end of this QA round:

| File | Bytes | SHA-256 | MD5 |
|------|-------|---------|-----|
| `app/index.html` (1,490 lines) | 78,907 | `611ad055faf4b641cd449fcdeaebd1fc1c61bd6d7de39330b9cf984b2ab9726f` | `d64c5927e5b1a67cd222c389e72eabf9` |
| `data/processed/counties.json` | 11,378,192 | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | `39fbe3c243e82e1ef0902b08e0199c6c` |

Cross-reference: the `app/index.html` MD5 `d64c5927e5b1a67cd222c389e72eabf9` is identical to the one recorded in `tests/qa_report_round6.md`, i.e. the app file is byte-identical to the round-6 QA snapshot. (For completeness: `maps/counties-10m.json` SHA-256 `145aaf5d1433352a6a1d8e86b5f149c7c653f9171baf14aaf75ee66575def1b0`; `maps/missing_counties.geojson` SHA-256 `483f5a42945f0a3d52dcbcda6bc426cddad1ee80520ec8f28c54e649bd0a01c7`.)

## Not verified in this round

- Real-browser rendering (desktop or 390 px), label placement in pixels, tooltip/zoom/search interaction — **no browser was run**; all UI conclusions above are static.
- Live CDN availability and runtime export shape of the four pinned scripts.
- Anything outside the listed scope (content drafts, charts, analysis JSONs beyond what the suite itself checks).

## Recommendation

One blocking item: resolve the `content/audit_round6.md` placement (move it out of `content/` or exempt audit files in the three publishable-text guards), re-run `python3 tests/test_atlas.py` to a literal `Ran 45 tests … OK`, and correct the "45/45" line in `STATUS.md` accordingly — until then the suite is red at 42/45 and no publishable claim should cite it. Everything else checked this round passes statically; the pre-existing real-browser visual QA gap remains open and untouched by this round.
