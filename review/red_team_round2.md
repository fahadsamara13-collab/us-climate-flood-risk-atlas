# Red Team Report, Round 2 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent (round 2). Mandate: try to reject.
**Date:** 2026-12-23. **Snapshot audited:** project state as of ~16:02 UTC,
2026-12-23. Note: parallel agents were actively editing during this audit
(`content/*.md`, `app/index.html`, new `analysis/normalization_*`,
`analysis/eal_decomposition_*`, hero maps, tightened tests all landed
mid-audit). Verdicts below reflect the latest state I could verify; anything
changed after the snapshot needs a round-3 spot check, not trust.
**Material audited:** `STATUS.md`, `review/red_team_report.md` (round 1),
`app/index.html`, `content/*.md`, `analysis/*.md`, `docs/*.md`, `README.md`,
`scripts/*.py`, `analysis/*.py`, `assets/charts/`, `tests/`, geometry join.
Every headline number below was recomputed by me from
`data/NRI_Table_Counties.csv` (3,232 rows × 465 cols, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`).

## Verdict: **REJECT — do not publish yet**

Real progress since round 1: the publishing drafts and the app now carry
percentile definitions, hazard denominators, per-capita qualifiers, the
$13.7M/person disclosure, historical-baseline disclaimers, and
non-endorsement lines, and two new derived analyses exist. That closes the
*cheap* objections. It does not close the fatal ones: there is still no
independent/original analytical layer that an employer would credit as the
author's own GIS work, `RISK_SPCTL` is still used pipeline-wide under two
contradictory definitions, and several surfaces (README, Suffolk case study,
national findings, the four original charts, the app map projection) still
contain claims the fixed drafts no longer make. Publishing now would ship a
project whose best pages are honest and whose other pages contradict them.

**Round-1 score: 2 closed / 15 open** (of 17). Fatal #1–#7: **0 closed**
(all mitigated, none meeting their acceptance condition in full).

## Independent recomputation (headline numbers)

All verified correct to stated rounding: Suffolk (36103) `RISK_SCORE` 97.328,
"Relatively High", rank **#85 of 3,144 scored**; `EAL_VALT` $320.5M (#68 of
3,232); `IFLD_EALT` $193.3M (60.3%, #40); `CFLD_EALT` $25.3M (#4 of **588**
with EAL values; 500 with risk scores; Suffolk `CFLD_RISKS` 98.6 "Very
High"); flood combined $218.7M = 68.2%; SOVI 21.6, RESL 94.1; EAL/capita
$210 vs county median $564 (mean $746); national EAL $153.75B, inland flood
$65.27B (42.5%), flood combined $66.27B (43.1%); top-100 share 42.4%;
179 Relatively/Very High counties, 165.9M residents; 88 Insufficient Data;
17 Very High / 162 Relatively High. The arithmetic was never the problem.
The interpretation, denominators, and originality still are.

## Round-1 objections #1–#17: status and evidence

| # | Sev. | Status | Evidence (current state) |
|---|---|---|---|
| 1 No original methodology | Fatal | **OPEN** (mitigated) | New `analysis/normalization_findings.md` (per-capita/per-building-value, Gini 0.719, concentration) and `analysis/eal_decomposition.md` (component splits, overlap correlations) are genuine derived analysis, reproducible by script. But both are arithmetic on FEMA's own fields: no independent data source, no tract/NFHL layer, no sensitivity analysis, no validation. Acceptance examples (tract overlay, sensitivity, independent comparison) unmet, and the publishing drafts' "How I built it" doesn't even claim the new analyses — an employer still sees a re-skin. |
| 2 `RISK_SPCTL` misinterpreted | Fatal | **OPEN** | Still load-bearing everywhere: `scripts/build_county_dataset.py:150` exports it as `riskPercentile`, app prefers it over `riskScore` (`app/index.html` report/header), `make_charts.py:177`, `make_hero_maps.py:277`, `compute_rankings.py` throughout. Worse, the repo now asserts both definitions: `docs/methodology.md` §4 and `docs/data_dictionary.md` call it *state percentile*; `analysis/national_findings.md` calls it national. I verified it equals `RISK_SCORE` for all 3,144 scored rows (and `EAL_/SOVI_/RESL_SPCTL` genuinely differ from their scores, so this column specifically is anomalous). Acceptance was: resolve from FEMA docs, use `RISK_SCORE` only, remove `RISK_SPCTL` from outputs. None done. |
| 3 Percentile as absolute risk | Fatal | **OPEN** (much improved) | Drafts + app now define the percentile and give Suffolk's rating. But acceptance was *every* appearance: `README.md` ("97th percentile nationally", no adjacent definition), Suffolk chart subtitle ("percentile 97.3", no definition/denominator), `analysis/national_findings.md` 2-decimal percentiles in tables, hero-map subtitle. One undefined surface is enough for a screenshot to mislead. |
| 4 Hidden hazard denominators | Fatal | **OPEN** (much improved) | App shows runtime-computed `n=` per hazard and distinct NA/Insufficient hatching; drafts state 588/500 for coastal. But `analysis/suffolk_case_study.md` hazard table gives scores/ranks with no n (coastal #4 presented among "all 3,232"), national-findings hazard tables omit n, README gives coastal score 98.6 with no denominator, charts show no denominators. |
| 5 Absolute loss hides exposure | Fatal | **OPEN** (much improved) | App has EAL-per-capita metric + median comparison; drafts state Suffolk $210 vs ~$564 median; normalization analysis exists. But `README.md`, `analysis/national_findings.md` rankings, and `assets/charts/top_counties_eal.png` still rank absolute dollars with no normalized counterpart. Acceptance: *every* absolute ranking paired. |
| 6 EAL composition / $13.7M per person | Fatal | **OPEN** (much improved) | Decomposition analysis verifies the flat $13.7M rate; drafts disclose split ($277.5M + $2.7M + $40.3M). But the app cannot show the split — `counties.json` carries no components, so every report card shows a "split unavailable" gap note; charts show EAL with no split (Suffolk heat wave $6.7M bar is ~99.7% population-equivalence, unlabeled); README/national findings don't disclose. Acceptance: split in *every* display. |
| 7 "3,232 counties" coverage claim | Fatal | **OPEN** | Drafts/app/hero maps now say "3,144 scored of 3,232" and hero footer discloses the 3,221/3,232 geometry match. But `README.md` still claims maps "for all 3,232 counties"; app meta description says "every U.S. county"; app uses plain `geoAlbersUsa` (`app/index.html:672`), which drops Puerto Rico/territories from view silently — 78 PR municipios are searchable but not visible; 11 CT/AK records have no geometry and are not flagged in the UI; 10 orphan polygons render as no-data without explanation. Geometry unpatched. |
| 8 "Climate" title, historical data | Major | **OPEN** (much improved) | Prominent "historical baseline, not a climate forecast" in drafts/app; period-of-record table in `docs/methodology.md` §5; overlap/double-counting now discussed in drafts and decomposition §7. But README has no such disclaimer, charts carry none, Medium still suggests the tag "Climate Change", and the title is unchanged. Acceptance required rename *or* prominent disclaimer — partially met, not uniformly. |
| 9 County unit too coarse | Major | **OPEN** | County-overview caveats added to drafts. No tract-level analysis exists; Suffolk is still sold as a "deep dive" and Medium still implies site-level payoff ("where first"). |
| 10 No reproducibility | Major | **OPEN** | README exists with version/source, but no SHA-256, no download link, no access date, no pinned requirements (pandas/CDN unversioned). `scripts/make_charts.py:114` still `fillna(0)` — and its consequence is visible: Suffolk chart labels Not Applicable/Insufficient hazards "$0" (see N2). `compute_rankings.py` treats blanks as zero in national sums (disclosed, still conceptually wrong per acceptance). |
| 11 False precision | Major | **OPEN** | App now rounds (1-decimal percentile, 3-sig-fig money) and states no uncertainty intervals are published. Elsewhere: $153.75B, 42.45%, 2-decimal percentiles, exact-dollar tables (`$320,508,679`, building value to the dollar), $210.17/capita, Gini 0.719, correlations to 2 dp — no written rounding rule outside the app, no uncertainty section in publishing drafts. |
| 12 LinkedIn/employer publishing risk | Major | **OPEN** | This round-2 review exists, but exact FEMA attribution wording appears only in README/docs; drafts/app/charts use paraphrases ("not endorsed by FEMA" short form). Links are still `[INSERT …]` placeholders; draft checklists are stale (LinkedIn still says hero map "TO PRODUCE" though it now exists). Not publishable as-is, literally. |
| 13 Rating chart title | Minor | **CLOSED** | `risk_rating_distribution.png` now includes the 88 Insufficient Data as its own bar; "all 3,232" is accurate. |
| 14 Inconsistent `money()` rounding | Minor | **OPEN** | Still $193M / $321M / $219M in charts vs $193.3M / $320.5M / $218.7M in text; no documented rule in `make_charts.py`. |
| 15 Loose tests | Minor | **CLOSED** | `tests/test_atlas.py` now asserts exact Suffolk values (score to 1e-9, EAL to the cent/dollar). |
| 16 Duplicate FIPS / ties | Minor | **OPEN** (half) | Duplicate-FIPS checks exist (tests + build script abort). Tie handling still absent: 4 counties ≥99.9, Los Angeles at exactly 100.0 still narrated as a clean "highest percentile" with no tie/rounding note in most surfaces. |
| 17 Chart color accessibility | Minor | **OPEN** | Rating ramp still runs to light cyan (`#67e8f9`) for Very High; no WCAG contrast or colorblind check documented anywhere; app's new grey/purple hatching is likewise untested. |

## New objections found in round 2

- **N1 (Major) — Stale Suffolk case study contradicts the fixed drafts.**
  `analysis/suffolk_case_study.md` still says "#85 of 3,232 nationally"
  (wrong denominator — the exact error round 1 flagged, now fixed in
  `content/` but not here), calls rating bands "national quintile-style
  bands" (false: 17 Very High vs 1,345 Very Low is not quintiles), and
  ranks combined flood EAL "#33 nationally" — a rank computed by treating
  blank coastal EAL as $0 across 3,232 counties, while the same document
  ranks coastal EAL among 588. Two denominator conventions in one document,
  neither stated.
- **N2 (Major) — Suffolk chart prints "$0" for Not Applicable / Insufficient
  Data.** `assets/charts/suffolk_hazard_profile.png` labels Avalanche,
  Volcanic Activity (Not Applicable) and Tsunami (**Insufficient Data**)
  as $0 — the `fillna(0)` conflation rendered as a publishable graphic.
  "Tsunami: $0" for a Long Island county is exactly the kind of screenshot
  that destroys credibility. The other three original charts likewise lack
  denominators, EAL-split disclosure, historical-baseline note, and
  non-endorsement line.
- **N3 (Major) — App map silently drops the territories it claims to
  cover.** Header says "3,144 of 3,232 scored"; the `geoAlbersUsa`
  projection cannot display PR/GU/VI/AS/MP, and nothing in the UI says so.
  Hero maps handle this (PR inset + coverage footer); the app does not.
- **N4 (Major) — Documentation claims features that don't exist.**
  `docs/methodology.md` says "the atlas uses both views" (EAL rate) and
  "labels any state-percentile view explicitly" — the app has neither an
  EAL-rate view nor a state-percentile view. README roadmap/structure is
  stale (app "still being built", no `review/`). An employer who checks
  docs against product finds fiction.
- **N5 (Minor) — Averaging percentiles.** `analysis/national_findings.md`
  reports "mean county risk percentile" by state — a mean of ranks,
  presented beside dollar totals as if comparable. Its hazard tables also
  pair hazard EAL with the *overall* percentile/rating, inviting misreading
  as the hazard's own score.
- **N6 (Minor) — Residual hype language.** Medium title option "America's
  Flood Bill: $66 Billion a Year" (modeled expectation ≠ bill); LinkedIn
  "compound flood exposure" (compounding is not modeled — hazards are
  summed, possibly double-counted); "97.3rd percentile" throughout
  (percentiles don't take ordinal suffixes at one decimal; "97.3rd" also
  implies precision the model lacks). Drafts also say population-equivalence
  monetizes "fatalities/injuries" — the supplied dictionary does not state
  an injury conversion (decomposition analysis correctly avoids this claim;
  drafts don't).
- **N7 (Minor) — Normalization leaderboard fragility.** Per-capita leaders
  are tiny-population counties (max $19,799/capita, Kenedy County TX,
  population 345) presented without shrinkage or small-denominator warning;
  building-intensity top-20 includes Insufficient Data territory counties.
  The caution is noted once; the ranking is still the headline.

## Exact acceptance conditions for round 3 (all must hold)

1. **Original layer:** at least one of — Suffolk tract-level flood overlay
   (NFHL × population/buildings), NRI-vs-independent-source comparison, or
   documented sensitivity analysis — with a Methods section separating
   "FEMA did" from "I did", and the claim surfaced in README + drafts.
2. **`RISK_SPCTL` eliminated** from every output/pipeline (use `RISK_SCORE`);
   docs/methodology/data-dictionary contradiction resolved with a cited
   FEMA source or an explicit anomaly note in both.
3. **Every** percentile appearance (README, charts, analysis tables
   included) carries definition + rating + denominator n; every absolute-EAL
   ranking is paired with a normalized view; every EAL display shows the
   three-component split or is labeled buildings-only — including app report
   cards (ship components in `counties.json`) and all charts.
4. Coverage honesty everywhere: README/meta corrected to 3,144/3,232;
   app either renders territories (insets) or states plainly that they are
   not shown; 11 unmapped / 10 orphan geometries flagged in UI or patched
   with current Census boundaries.
5. `fillna(0)` removed; NA/Insufficient never rendered as $0 (regenerate
   Suffolk chart); combined-flood rank recomputed under one stated
   denominator convention; Suffolk case study corrected (#85 of 3,144,
   delete "quintile-style").
6. Reproducibility: README gains source URL, access date, SHA-256 of the
   CSV, pinned requirements; written rounding rule applied to analysis/docs
   (no exact-dollar or 2-decimal-percentile tables in publishable text);
   uncertainty/limitations section in each draft.
7. Exact FEMA attribution + non-endorsement wording on every publishable
   surface (app footer, each chart, each draft); placeholders replaced;
   stale checklists/README roadmap updated; docs claim only features that
   exist.
8. Accessibility: documented contrast/colorblind check of chart ramps and
   app hatching; tie note where ≥99.9 counties are ranked.

Until 1–8 hold, my verdict stands: **reject**. The drafts are close to
honest; the project around them is not yet.
