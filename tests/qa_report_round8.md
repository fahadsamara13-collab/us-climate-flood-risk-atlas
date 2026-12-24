# QA Report — Round 8

- **Date:** 2026-12-23 (run 22:57–23:02 UTC)
- **Scope:** (1) run the full `tests/test_atlas.py` suite and document the result verbatim; (2) structural (static) inspection of `app/index.html`: links / missing assets, obvious HTML errors, and size.
- **Method:** test-suite execution + static inspection only (`html.parser` tag/attribute audit, grep, local path resolution + JSON parsing, `node --check` on the extracted inline script for syntax only). **No real browser was run in this round.** Nothing below claims rendered-pixel, layout, interaction, runtime-CDN, or device verification; the pre-existing real-browser visual-QA gap (STATUS R7-1) is untouched by this round. CDN URLs were **not fetched** (no external requests made), so their live availability and runtime export shape are unverified here.
- **Files modified:** this report only (`tests/qa_report_round8.md`). No code or tests were edited by this QA round. Nothing was published externally.

## Concurrent-change notice (read first)

`app/index.html` **changed under this QA round** — a parallel agent was editing it while QA ran:

| Snapshot | mtime (UTC) | Bytes / lines | SHA-256 | QA applied |
|---|---|---|---|---|
| A (round start) | 22:01:06 | 79,084 / 1,491 | `ea374f6bea7eb6c078d6929fe89c6bc4bb4cdb3494b2500c7cacf003459a732e` | full suite 45/45 in 18.563s + structural audit |
| B (from 23:01:11) | 23:01:11 | **89,852 / 1,677** | **`9e6b1cd8106bc428690e1dd617d0f768306218e4775dffcf7b2112d64413a102`** | **re-inspected + full suite re-run 45/45 in 15.522s** |

All findings below describe **snapshot B**, whose hash was identical before and after the second suite run (last checked 23:02:39 UTC). Snapshot A matched the "frozen app SHA-256" in `STATUS.md`; snapshot B does **not** — that frozen-hash line in `STATUS.md` is now stale and the manager should refresh it once the parallel edit is final. If the file changes again after 23:02 UTC, this report covers snapshot B only and the suite should be re-run on the new hash before any claim is repeated.

## Verdict summary (snapshot B)

| # | Check | Verdict |
|---|-------|---------|
| 1 | `tests/test_atlas.py` full suite | **PASS — 45/45, `OK`, exit 0** on both snapshots (round 7 was 42/45; see §1) |
| 2 | `app/index.html` size / fingerprint | 89,852 bytes, 1,677 lines, SHA-256 `9e6b1cd8…` (above); `STATUS.md` frozen hash now stale |
| 3 | Links / assets referenced by the page | **PASS (static)** — 4 pinned CDN scripts are the only external references; the single `<a>` is an in-page skip link to an existing ID; all 3 relative `fetch` targets exist and parse; zero `<link>`/`<img>` references. Caveats: no SRI `integrity`, no favicon link (§3) |
| 4 | Obvious HTML structural errors | **None found (static)** — balanced tags, 37 unique IDs, no duplicate attributes, all static ARIA/label/skip-link/JS ID references resolve (§4) |
| 5 | Inline JS syntax | **PASS** — `node --check` (Node v24.22.1) on the extracted inline script; syntax only, not execution |
| 6 | Real-browser / visual check | **NOT PERFORMED** — explicitly out of evidence in this round |

---

## 1. Test suite — PASS (45/45, twice)

Command (from project root `~/workspace/climate-risk-atlas`, Python 3.12.3):

```sh
python3 tests/test_atlas.py -v
```

Literal result on snapshot B (tail of stderr, verbatim):

```
----------------------------------------------------------------------
Ran 45 tests in 15.522s

OK
```

Exit code **0**: **45 tests ran, 45 passed, 0 failures, 0 errors, 0 skips** (every verbose line ends `ok`; no `FAIL` / `ERROR` / `skipped` strings in stdout or stderr). The same command on snapshot A earlier in this round also returned `Ran 45 tests in 18.563s / OK`, exit 0.

Change since round 7 (`tests/qa_report_round7.md`, 42/45): the three `TestRound4PublishableGuards` failures all named `content/audit_round6.md`, an internal audit note that the guards scan as publishable `content/` text. That file is no longer in `content/` — the directory now contains only the four publishable drafts (`github_release_notes.md`, `linkedin_post.md`, `medium_article.md`, `storymaps_outline.md`), and the audits live under `review/` (`content_audit_round6.md`, `content_audit_round7.md`), consistent with `STATUS.md`'s note that R7-2 was closed by moving the audits with the guards unweakened. This round independently confirms the suite is green on the current tree; the "45/45" claim in `STATUS.md` matches (its frozen app hash does not — see the concurrent-change notice).

Suite `[qa]` stdout highlights (verbatim values, not re-derived here):

- Suffolk exact: `riskScore 97.32824427480917`, `reslScore 94.05216284987277`, inland-flood EAL `$193,341,419`, overall EAL `$320,508,679`; CSV-side rank `#85/3144` overall, IFLD rank `#40`.
- `geometry: base 3231 - superseded 9 + patch 11 = 3232/3232 NRI counties`
- `null handling: 88 insufficient-data counties + 11,849 Not Applicable hazard cells all null`
- `R5-2 display: half-up(stored, 1dp) == half-up(raw CSV, 1dp) for all 57,314 scores`; Suffolk pins `tornado … -> 74.7, RESL … -> 94.1`
- `EAL components cross-validated: 245,632 cells, 73,395 null (blank/not-modeled)`
- `sensitivity.json headlines verified vs CSV (Suffolk combined-flood rank #33/3232 all-record EAL estimand, #21/588 complete-case)`

Minor labelling nit in the suite's own output (not an app defect, not fixed here — report-only round): the suite prints `[qa] app/index.html: 89,594 bytes` for snapshot B, but 89,594 is the **character** count (`len(html)` on the decoded string); the file is 89,852 **bytes** on disk (142 non-ASCII characters account for the difference). Anyone quoting the suite line as a byte size would understate it by 258 bytes.

## 2. `app/index.html` size and fingerprint (snapshot B)

| Measure | Value |
|---|---|
| Bytes on disk | **89,852** |
| Lines | 1,677 |
| Characters (UTF-8 decoded) | 89,594 |
| gzip −9 estimate (local computation) | 26,194 bytes |
| SHA-256 | `9e6b1cd8106bc428690e1dd617d0f768306218e4775dffcf7b2112d64413a102` |
| MD5 | `7b5bc510c4a0e8114c995a1b93398e1a` |
| Inline `<style>` | 16,812 chars, braces balanced 170/170 |
| Inline `<script>` | 61,765 chars (plus 4 external scripts, §3) |

- Growth during this round: +10,768 bytes / +186 lines versus snapshot A (accessibility-flavoured additions are visible statically — skip link, `sr-announcer` live region, SVG `<title>`/`<desc>`, keyboard hints, `prefers-reduced-motion` handling — but this QA round did not review that change's correctness beyond the structural checks in §4; it is another agent's in-flight work).
- `app/` contains exactly one file (`index.html`); there are no sibling CSS/JS/image assets to go missing.
- Local page weight (uncompressed, HTML + the three fetched data files): **12,356,293 bytes ≈ 12.4 MB**, dominated by `data/processed/counties.json` (11,378,192 bytes). Gzip-9 estimate for the same four files: 1,921,416 bytes ≈ 1.9 MB. CDN script weight is **not** included (not fetched this round).

## 3. Links and assets — PASS (static), two minor caveats

### External references (the only ones in the file)

`grep` for `https?://` over the whole file returns exactly four URLs, all exact-version-pinned jsDelivr scripts. The only other `src=`/`href=` in the file is the in-page skip link `<a class="skip-link" href="#app">` (line 256), whose target ID exists. There are no `<link>` elements and no protocol-relative URLs:

| Line | URL |
|---|---|
| 396 | `https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js` |
| 397 | `https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/dist/topojson-client.min.js` |
| 398 | `https://cdn.jsdelivr.net/npm/d3-geo-projection@4.0.0/dist/d3-geo-projection.min.js` |
| 402 | `https://cdn.jsdelivr.net/npm/d3-composite-projections@2.0.0/d3-composite-projections.min.js` |

Caveats (static observations, unchanged from round 7):

- **No SRI:** none of the four scripts carries `integrity=` or `crossorigin=`. Acceptable for a draft; worth adding before public hosting.
- **No favicon:** there is no `<link rel="icon">`, so a browser *may* request a default `/favicon.ico` when hosted (not verified — no browser run). Cosmetic only; no markup reference is broken.
- The scripts are classic parser-blocking tags (no `defer`/`async`) placed at the end of `<body>` before the inline script, so load order d3 → topojson → projections → app is structurally guaranteed *if* they load; whether they load is a runtime/CDN question this round did not test.

### Local `fetch` targets — all present and parseable

Path constants (lines 430–432), relative to `app/`:

```js
var DATA_URL  = "../data/processed/counties.json";
var MAP_URL   = "../maps/counties-10m.json";
var PATCH_URL = "../maps/missing_counties.geojson";
```

Resolved from `app/` and parsed with Python `json` this round:

| Target | Bytes | Parses | Content check |
|---|---:|---|---|
| `data/processed/counties.json` | 11,378,192 | yes | `counties` array = **3,232** records |
| `maps/counties-10m.json` | 842,143 | yes | objects `counties` 3,231 / `states` 56 / `nation` 1 geometries |
| `maps/missing_counties.geojson` | 46,106 | yes | **11** patch features (3,231 − 9 superseded + 11 = 3,232, as pinned by the suite) |

Fetched via `Promise.all([fetchJson(DATA_URL), fetchJson(MAP_URL), fetchJson(PATCH_URL).catch(...)])` (line 1609); only the patch fetch is failure-tolerant. Consequence, by design and messaged in the page's own error branch (lines 1656–1657): the project root must be served over HTTP — opening `app/index.html` via `file://` or copying `app/` alone breaks all three fetches.

### Images

Zero `<img>` tags, zero CSS `background-image`, zero image-file references (`.png/.jpg/.gif/.webp/.svg/.ico`) and zero external image URLs. The only `url(...)` values are internal SVG hatch-pattern fills (`url(#pattern-na)`, `url(#pattern-insufficient)`). Maps/data only, as required; no images of people or women are referenced.

## 4. HTML structure — no obvious errors found (static)

Method: Python `html.parser` walk with an explicit tag stack, plus attribute/reference audits. This is **not** a full HTML5 validator run (`tidy`/`xmllint` are not installed in the VM) and **not** a browser parse; it catches unbalanced/stray tags, duplicate IDs/attributes, and dangling references, not every spec-level content-model rule.

- **Document shell:** `<!DOCTYPE html>`, `<html lang="en">`, `<meta charset="utf-8">` first in `<head>`, viewport meta present, `<title>` present, meta description present (268 chars). File ends `</script></body></html>` with a trailing newline; no CRLF.
- **Tag balance:** parser stack empty at EOF, zero unmatched/stray/implicitly-unclosed tags. Tag census is small and sane (30 `div`, 14 `p`, 7 `button`, 6 `h2`, 5 `script`, 4 `section`, 3 `kbd`, 1 each of `html/head/body/header/main/footer/svg/ul/ol/input/label/a`, …). The second `<title>` in the census is the SVG `<title id="map-svg-title">` (line 319), not a duplicate document title.
- **IDs:** 37 IDs in markup, all unique, no duplicates. No duplicate attributes on any tag. No inline `on*` event handlers.
- **Reference integrity:** every static `aria-labelledby` / `aria-describedby` / `aria-controls` target (including the SVG's `aria-describedby="map-desc map-keys"`, line 318), the `<label for="search">`, and the skip link `href="#app"` resolve to existing IDs. Heading order in markup is a single `h1` followed by `h2`/`h3` without skips (dynamic headings injected by JS were not rendered, so their order in the live DOM is unverified).
- **JS ↔ DOM references:** all `getElementById(...)` arguments exist in markup **except** `"retry"`, which is created dynamically in `showStatus()` (line 778) and only wired up inside `if (showRetry)` (lines 780–781) — structurally sound, not a missing element. One near-miss checked explicitly: JS re-creates `<title id="map-svg-title">` / `<desc id="map-desc">` (lines 932–935) that also exist statically (lines 319–320), but only after `svg.selectAll("*").remove()` (line 931) clears the static ones, so no duplicate IDs result *if* that code path runs as written — runtime confirmation needs a browser. `querySelector(".map-card")` matches markup; `.chip[data-hazard]` targets JS-built hazard chips; `d3.select("#map")` matches the SVG.
- **Placeholder text:** no `TODO`/`FIXME`/`lorem` in the file. The word "placeholder" occurs only as the search input's `placeholder` attribute, the `.placeholder` CSS class for empty-state text, and code comments — intended UI empty states, not unfinished-content markers.
- **Inline JS syntax:** extracted inline script (61,765 chars) passes `node --check`. Syntax only — no execution, no DOM, no CDN globals were exercised.

## 5. Not verified in this round (explicit limits)

- **No real-browser check of any kind:** no rendering, layout (desktop or 390 px), label/inset placement in pixels, tooltip/zoom/search/keyboard interaction, console errors, or accessibility-tree behaviour was observed. Any statement above about the UI is static/structural only — including the new skip link / live regions / reduced-motion code, whose *effect* is unverified.
- **CDN liveness and runtime export shape** of the four pinned scripts (not fetched; no external requests made).
- **Full HTML5 validation** (no validator available in the VM; `html.parser` audit only) and **runtime DOM** after JS injection (dynamic headings, chips, retry button, territory callouts, SVG title/desc replacement).
- **Post-23:02 UTC state of `app/index.html`** — a parallel edit was in flight; anything landing after snapshot B (`9e6b1cd8…`) is outside this report.
- Anything outside the stated scope (content drafts, charts, analysis files) beyond what the test suite itself checks.

## Recommendation

No blocking defect found in this round's scope: the suite is green at **45/45** on both snapshots seen (closing the round-7 42/45 discrepancy), and snapshot B has no missing asset or obvious HTML structural error statically. Action items for the manager: (1) refresh the stale frozen app hash in `STATUS.md` (`ea374f6b…` → current) once the parallel app edit is final, and re-run `python3 tests/test_atlas.py` on that final hash; (2) non-blocking polish — SRI hashes for the four CDN scripts, a favicon, and the suite's cosmetic character-count-as-"bytes" label (§1). The one substantive evidence gap is unchanged and outside this round's method: **real-browser visual QA (R7-1)** — this report must not be cited as visual verification.
