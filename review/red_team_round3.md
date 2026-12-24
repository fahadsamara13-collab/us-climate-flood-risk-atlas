# Red Team Report, Round 3 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent (round 3). Mandate: try to reject.
**Date:** 2026-12-23. **Snapshot audited:** project state after the round-3
fixes from 9 parallel agents landed. Two items were explicitly in flight
during this audit and are flagged, not finally judged: (a) app accessibility
palette fixes, (b) sensitivity numbers being filled into `content/*.md`
drafts. Everything else is audited as-is.
**Material audited:** `STATUS.md` (round-2 state, now partly stale),
`review/red_team_round2.md`, `review/methodology_fixes.md`,
`review/methodology_round3.md`, `README.md`, `app/index.html`,
`content/*.md`, `analysis/*.md`, `docs/*.md`, `scripts/*.py`, `tests/`,
all 9 PNGs in `assets/charts/` (viewed individually), and
`data/processed/counties.json`.
**Independent recomputation:** every headline number below was recomputed by
me from `data/NRI_Table_Counties.csv` (3,232 rows × 465 cols, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`,
hash re-verified). Test suite re-run by me: exit 0 (33 tests per
`tests/qa_report_round3.md`).

## Verdict: **REJECT — not publish-ready yet, but close**

Round 3 did real work: `RISK_SPCTL` is purged from the pipeline, the Suffolk
chart no longer prints "$0" for no-data, the geometry patch and territory
insets are in the app and hero maps, components ship in `counties.json`, and
a genuine sensitivity analysis now exists. The arithmetic remains correct
everywhere I checked. What still blocks publishing is **cross-surface
consistency**: the new sensitivity layer contradicts the rest of the project
on the combined-flood denominator, three charts still lack the exact FEMA
attribution/disclaimer package, two analysis documents still violate the
project's own rounding rule, and every draft still contains placeholder
slots/links. An employer who reads two pages will find them disagreeing.
That is exactly the failure mode round 2 rejected, in smaller form.

**Condition score: 2 closed (2, 4) / 6 open (1, 3, 5, 6, 7, 8)**, with 1 and 8
partly in flight. No fatal arithmetic errors found; the blockers are major
consistency/completeness defects, all fixable without new analysis.

## Independent recomputation (headline numbers — all verified)

Suffolk (36103): `RISK_SCORE` 97.328, "Relatively High", **#85 of 3,144
scored**; `EAL_VALT` $320.5M (#68 of 3,232); components buildings $277.5M /
population equivalence $40.3M (2.9415 fatality-equivalents) / agriculture
$2.74M; `IFLD_EALT` $193.3M (60.3%, #40 of 3,232); `CFLD_EALT` $25.3M (#4 of
588 with values; score 98.6, #8 of 500 scored); combined flood $218.7M =
68.2%; hurricane $42.7M (**#74 of 2,485** — a rank README omits, see N3-7);
SOVI 21.6, RESL 94.1; EAL/capita $210 vs median $564 (#3,129 of 3,232).
National: EAL $153.75B = buildings $108.2B (70.4%) + population equivalence
$40.7B (26.5%, 2,971.9 persons/yr) + agriculture $4.82B (3.1%); inland flood
$65.27B (42.5%), coastal $993M (n=588, 96 exact zeros), combined $66.27B
(43.1%); top-100 share 42.4%; ratings 17/162/420/1,200/1,345 + 88
Insufficient Data; `RISK_SPCTL` − `RISK_SCORE` max difference exactly 0.0
over 3,144 scored; ≥99.9 counties are exactly Los Angeles 100.000, Cook
99.968, Harris 99.936, Riverside 99.905. Sensitivity spot-checks verified:
Spearman absolute-vs-per-capita ρ = −0.233, composite-vs-EAL ρ = 0.963,
top-100 absolute/per-capita overlap 0, Suffolk heat-wave EAL $6.73M of which
buildings $9.04 and population equivalence $6.71M (0.490 persons), CRF range
0.515–2.00 (median 1.13, Suffolk 0.892), `RISK_VALUE = EAL × CRF` to
<10⁻¹⁵. The numbers are not the problem. Their framing still is, in places.

## The 8 acceptance conditions: status and evidence

### 1. Original layer + "FEMA did / I did" + surfaced in README and drafts — **OPEN (in-flight; substance built)**

The sensitivity route was taken and it is real:
`analysis/sensitivity_analysis.py` → `sensitivity.json` +
`sensitivity_findings.md` (354 lines) + `sensitivity_rank_scatter.png`,
covering ranking basis, hazard scope, EAL composition/VSL scenarios, and
rating-vs-percentile, with GAO-26-107894 and OECD/JRC rationale, an explicit
"FEMA did / I did" Methods section (§7), a robust-vs-fragile claim audit
(§6), and honest limits (interpretive, not model, sensitivity; no
independent data). README now surfaces it plus normalization and
decomposition under "What FEMA did vs. what this atlas did". That satisfies
the *substance* of condition 1 via the documented-sensitivity route.

Why still open: **(a)** the drafts do not yet claim it — LinkedIn and GitHub
drafts literally contain "*[slot: sensitivity-check summary to be added once
that analysis is final]*" / "*[slot: summary to be added once final]*"
(**in-flight, needs spot-check** once the concurrent agent finishes);
**(b)** the sensitivity layer introduces its own contradictions (N3-1,
N3-2, N3-3 below), so surfacing it as-is would publish internal
disagreement; **(c)** it remains true that no tract/NFHL or independent-source
layer exists — acceptable under condition 1's "at least one of" wording, but
drafts must claim sensitivity as interpretive robustness, never validation
(the findings doc does this correctly; the drafts must not over-claim when
the slot is filled).

### 2. `RISK_SPCTL` eliminated; docs contradiction resolved — **CLOSED** (one minor residual)

Verified by grep and by data: no `riskPercentile` anywhere in
`counties.json` (recursive scan + my own text search), `riskScore` ==
`RISK_SCORE` for all 3,232 (88 null), components present overall and per
hazard with nulls (not $0) for not-modeled. `app/index.html`,
`scripts/*.py`, `analysis/compute_rankings.py`,
`analysis/suffolk_case_study.py`, `analysis/sensitivity_analysis.py` do not
read `RISK_SPCTL`; remaining mentions are quarantine documentation.
Identical anomaly note with FEMA citation in `docs/methodology.md` §4 and
`docs/data_dictionary.md` §2. `analysis/national_findings.md` has been
regenerated (heading now "Top 25 counties by overall risk score
(RISK_SCORE, n=3,144 scored)"). Residual (Minor, N3-6): `maps/geometry_notes.md`
lines 39 and 112 still show `RISK_SPCTL` as the field to colour by, including
a copy-paste code snippet — the one place a future contributor would
reintroduce the quarantined field. Historical mentions in
`tests/qa_report*.md` and `review/` are fine as history.

### 3. Every percentile defined; every absolute ranking paired; every EAL split — **OPEN**

Much improved: app (runtime denominators, per-capita metric, report-card
split), README, national findings (B/P/A + per-capita columns, denominators
in every table), Suffolk case study (denominators per hazard, splits,
per-capita), and 6 of 9 charts now meet this. But "every" still fails:

- `assets/charts/norm_concentration_curve.png` and `norm_rank_shift.png`
  (1280×800, pre-round-3): no component split, no historical-baseline note,
  no exact attribution; rank-shift annotation "#68 absolute, #3,129 per
  capita" carries no denominators.
- `assets/charts/sensitivity_rank_scatter.png`: no exact attribution (only
  "not endorsed by FEMA"), no component split, and its annotations use the
  scored universe (#67 / #3,041 / #50 of 3,144) while
  `sensitivity_findings.md` §1 headlines the all-county universe (#68 /
  #3,129 / #51 of 3,232) — same county, two rank sets, reconciled nowhere
  on the chart (N3-3).
- `assets/charts/national_flood_eal_map.png` is an absolute-EAL choropleth
  with component *shares* in the footer but no per-capita/normalized
  companion anywhere on the graphic.
- `analysis/normalization_findings.md` ranking tables show total EAL with no
  B/P/A split; `analysis/eal_decomposition.md` §1 Suffolk line gives score
  97.3 with no rating/denominator; national findings' state ranking gives
  per-capita for California only, not Texas/Florida; Suffolk peer table
  shows flood EAL with neither split nor per-capita.
- README asserts "the split is shown wherever EAL appears" — false for the
  three charts above. A claim about the project's own honesty must itself
  be true.

### 4. Coverage honesty (3,144/3,232; territories; geometry) — **CLOSED** (stale-doc residual under #7)

README and app meta/subtitle/coverage note all read 3,144 of 3,232 scored,
88 Insufficient Data. App merges the GENZ2024 patch (11 counties), drops
superseded polygons and orphan 69085, uses `geoAlbersUsaTerritories` with a
disclosed fallback message if the projection or patch fails to load, and
labels territory insets. Both hero maps draw all 3,232 records including
GU/VI/AS/MP insets and state coverage on-map (verified visually); the risk
map hatches the 88 Insufficient Data. Tests pin join coverage
(3,221 + 11 patch = 3,232). Residuals are documentation staleness, counted
under condition 7: `docs/methodology.md` §8 still says hero maps do not draw
GU/VI/AS/MP, README still says geometry integration is "still pending", and
there is still **no visual browser QA evidence** (screenshot/mobile) in the
repo for the app — the code path is convincing, the rendered result is
unverified.

### 5. `fillna(0)` removed; NA never $0; one combined-flood convention; Suffolk case fixed — **OPEN**

Fixed and verified: `scripts/make_charts.py` has no `fillna(0)`;
`suffolk_hazard_profile.png` now renders Avalanche/Volcanic Activity as
"NO DATA — Not Applicable (not $0)" and Tsunami as "NO DATA — Insufficient
Data (not $0)" with hatched placeholders, denominators per bar, split,
disclaimers, exact attribution. Suffolk case study now reads "#85 of 3,144
scored", "ratings are not quintiles", hazard table with denominators.

Still open, and this is the round's worst defect (**N3-1, Major**): there are
now **two stated combined-flood conventions that contradict each other**.
README, `analysis/national_findings.md`, and `analysis/suffolk_case_study.md`
define combined flood over all 3,232 counties (coastal added where
published) and rank Suffolk **#33 of 3,232**. `analysis/sensitivity_findings.md`
§3 defines the primary convention over the 3,144 scored counties, ranks
Suffolk **#33 of 3,144**, and explicitly calls "#33 of 3,232" "the trap this
avoids… the same rank with a false denominator". Both cannot be the project
convention; the sensitivity doc is, in effect, red-teaming the README. The
rank is #33 under both (verified), so this is purely a denominator-honesty
fight the project is having with itself in public-facing text. Relatedly,
`analysis/sensitivity_analysis.py:313` contains a literal
`df["CFLD_EALT"].fillna(0)` — documented as mirroring FEMA composite
accounting, but condition 5 said "`fillna(0)` removed", and the test suite's
grep guard covers only `scripts/*.py`, not `analysis/*.py`, which is how it
survived. Pick one convention, state it identically everywhere (including
hero-map footer, which currently colours the 88 territory counties by flood
EAL under the all-3,232 convention), and either remove the `fillna(0)` call
or amend the condition explicitly with the FEMA-accounting justification in
the code and docs.

### 6. Reproducibility + rounding rule + uncertainty in drafts — **OPEN**

README now has source URL, access date (2026-12-23), SHA-256 (verified
correct), version, exposure basis, limitations, and exact attribution;
`requirements.txt` pins matplotlib/numpy/pandas/scipy and app CDN versions
are exact. All four drafts carry uncertainty/limitations sections. But:
README still says "Pinning the remaining build/chart dependencies is on the
roadmap" although `requirements.txt` exists, and its reproduce block lists
only 2 of the analysis scripts (sensitivity, normalization, decomposition,
charts, hero maps, dataset build are absent — a reader cannot rebuild the
project from the README). The binding rounding rule is still violated in
publishable analysis text: `analysis/normalization_findings.md` prints
$153.75B, population 334,721,307, $1,342,970 / $21,123,056 per $1B,
Gini 0.7190/0.7235, concentration shares to 2 dp (0.31%, 15.47%);
`analysis/eal_decomposition.md` prints $153.75B, 2,971.9 persons, exact
$13,700,000 range, correlations to 2 dp — none labelled audit-only.
`docs/methodology.md` §9 script inventory is stale (claims
`national_findings.md` "not yet regenerated", Suffolk prose "still contains
denominator errors", sensitivity "narrative findings doc pending" — all
three now false).

### 7. Exact attribution everywhere; placeholders replaced; docs claim only what exists — **OPEN**

Exact FEMA attribution/non-endorsement wording verified present in README,
all four `content/*.md`, `docs/*.md`, `app/index.html`,
`analysis/national_findings.md`, `suffolk_case_study.md`,
`sensitivity_findings.md`, and 6 of 9 charts. Missing or paraphrased in:
`norm_concentration_curve.png`, `norm_rank_shift.png` (absent entirely),
`sensitivity_rank_scatter.png` ("not endorsed by FEMA" short form only),
`analysis/eal_decomposition.md` and `analysis/normalization_findings.md`
(absent). Placeholders remain in every draft: sensitivity slots (in-flight),
"links to be added on publication" in all four drafts, GitHub draft's
"How to run / reproduce — to be completed", license "to be confirmed",
website/author links pending. Honest placeholders are better than fake
links, but condition 7 requires them replaced before publishing, and the
drafts are therefore literally not publishable as-is. Stale claims:
README roadmap (purge "finish…", geometry "integrate…", pinning "on the
roadmap" — all done), `docs/methodology.md` §8 hero-map coverage and §9
inventory (above), `maps/geometry_notes.md` ("frontend has not yet merged
the patch" + `RISK_SPCTL` snippet), `STATUS.md` (round-2 state; its "next
steps" are largely completed). Draft checklists also still instruct
regenerating the Suffolk chart / verifying chart footers that are now done.

### 8. Accessibility check + tie note — **OPEN (palette in-flight; check documented, fixes not landed)**

The documented check exists and is honest: `docs/methodology.md` §10 reports
computed WCAG ratios and CVD simulation with failures stated (faint text
4.4:1, pressed toggle 3.8:1, adjacent ramp steps 1.2–2.4:1, purple hatch
2.3:1, app ramp luminance non-monotonic) and the verdict "not
colourblind-safe as a standalone encoding". That satisfies "documented
check" but not a publishable palette; the concurrent agent's app palette
fixes are **in-flight, needs spot-check** (recompute ratios from the final
hex values; confirm chart ramps in `make_charts.py`/`make_hero_maps.py` and
the two normalization charts, which §10 may not cover after regeneration).
Tie note: present in `docs/methodology.md` §9, `analysis/national_findings.md`
("4 counties at or above the 99.9th percentile… Cook displays as 100.0"),
and LinkedIn draft ("four counties score at or above 99.9"); absent from
README (no top-county ranking there, acceptable) — Medium/GitHub/StoryMaps
drafts must be spot-checked for it wherever Los Angeles/top counties are
ranked, especially after the in-flight sensitivity edits.

## New objections found in round 3

- **N3-1 (Major) — Two contradictory combined-flood conventions** (condition
  5 above). Sensitivity §3 vs README/national findings/Suffolk case study:
  #33 of 3,144 vs #33 of 3,232, with the sensitivity doc calling the other
  form a false denominator. One convention must win everywhere, including
  chart footers and drafts.
- **N3-2 (Major) — Sensitivity §3 dollar sentence is wrong/ambiguous.**
  "On the scored universe the same quantities are $65.9B/yr and 43.9% of
  scored EAL" — $65.9B is *combined* flood on the scored universe (verified:
  $65.93B); scored-universe *inland* is $64.94B. As written, after a sentence
  giving inland $65.3B and combined $66.3B, "$65.9B" reads as either and is
  correct for neither label. Name the quantity.
- **N3-3 (Major) — Sensitivity chart vs findings rank universes.**
  Chart annotations (#67, #3,041, #50 of 3,144 scored) vs findings §1 table
  (#68, #3,129, #51 of 3,232). Both are correct in their universe (verified
  #68/#3,129; scored-universe values consistent with normalization
  findings), but nothing on the chart or in §1 reconciles them, and the
  chart's right panel title "removing population equivalence barely moves
  ranks" actually plots buildings-only EAL, which also removes agriculture
  (findings §4 distinguishes #50 pop-removed vs #51 buildings-only; the
  chart conflates them and shows #50, the pop-removed rank, on a
  buildings-only axis — verify which series is plotted; label and number
  currently disagree with the findings table).
- **N3-4 (Major) — Three charts and two analysis docs lack the exact
  attribution/disclaimer package** (condition 7 above). The two
  normalization charts are explicitly listed as LinkedIn attachments, so
  they are publishable surfaces, not internal scratch.
- **N3-5 (Minor) — Median flood-share universe unstated and inconsistent.**
  Sensitivity §3: median county flood share 42.7% (scored universe,
  verified 42.74%); normalization findings: 42.1% (all 3,232, verified
  42.08%). Both correct, neither labelled with its universe where quoted;
  sensitivity also says "1,101 of 3,144 scored counties (35.0%)" while
  normalization says "1,101 counties" — same count, different implied
  denominator.
- **N3-6 (Minor) — `maps/geometry_notes.md` still teaches `RISK_SPCTL`**
  (lines 39, 112) and claims the frontend has not merged the patch. Delete
  or quarantine-label the snippet.
- **N3-7 (Minor) — Small text defects.** README: hurricane EAL "rank among
  2,485 counties" with the rank itself missing (#74). Rating chart subtitle:
  "Ratings derive from RISK_SCORE" — ratings are cut from risk *values*, as
  the project's own sensitivity §5 and methodology §4 state; the chart
  teaches the wrong mechanism. `docs/methodology.md` still models
  "97.3rd percentile" / "98.6th percentile" as ✅-approved phrasing (round-2
  N6); national findings "99.9th percentile" likewise. Suffolk split shares
  86.6/12.6/0.9 sum to 100.1% and inland split 96.5/2.9/0.7 to 100.1% with
  no "may not sum" note adjacent in national findings headlines. LinkedIn
  headline "One hazard accounts for more modeled expected loss… than the
  next three combined" is true ($65.3B > $26.5+$14.2+$11.5=$52.2B) but
  "flooding dominates the national risk picture" still slides from EAL
  share to "risk" — keep the dollar framing. Medium/StoryMaps still say
  Suffolk "deep dive" for a county-level screening analysis (round-2 #9
  language; acceptable only if the tract-level limit travels with it, which
  the drafts mostly do).
- **N3-8 (Minor) — Test guard gap.** Grep guards cover `scripts/*.py` and
  app, not `analysis/*.py` (how `fillna(0)` at
  `sensitivity_analysis.py:313` survived) and not chart-footer text, README
  claims, or cross-document denominator consistency. Add guards for the
  combined-flood convention string and attribution presence in chart
  scripts.

## Exact remaining acceptance conditions (all must hold)

1. **One combined-flood convention** chosen and applied identically in
   README, national findings, Suffolk case study, sensitivity findings,
   hero-map footer, app, and drafts; the losing form deleted, not
   footnoted. `fillna(0)` at `sensitivity_analysis.py:313` removed or the
   FEMA-accounting exception explicitly adopted in docs + code comment +
   test guard extended to `analysis/*.py`.
2. **Sensitivity layer reconciled**: §3 "$65.9B" sentence corrected/labelled;
   chart annotations and findings table use one stated universe (or both,
   labelled, on both surfaces); chart right-panel title/series/rank agree
   with findings §4; median flood-share universes labelled. Then drafts
   claim the sensitivity results with figures (in-flight — spot-check the
   filled text against `sensitivity.json`, including that no draft calls it
   validation).
3. **Every chart publishable**: regenerate `norm_concentration_curve.png`,
   `norm_rank_shift.png`, `sensitivity_rank_scatter.png` with denominators,
   component-split or buildings-only labelling, historical-baseline note,
   rounding note, and exact FEMA attribution; add a normalized companion or
   explicit absolute-only warning to `national_flood_eal_map.png`; fix
   rating-chart "derive from RISK_SCORE" subtitle. Add exact attribution to
   `eal_decomposition.md` and `normalization_findings.md`, or mark both
   internal-only and remove them from any publishable claim path.
4. **Rounding rule applied** to normalization/decomposition findings (or
   exact values moved to labelled audit sections); README reproduce block
   lists all scripts in run order and drops the stale pinning/roadmap lines;
   `docs/methodology.md` §8/§9, `maps/geometry_notes.md`, draft checklists,
   and `STATUS.md` updated to current state; README "split shown wherever
   EAL appears" made true or deleted.
5. **Placeholders replaced**: sensitivity slots filled (in-flight),
   publication links inserted and tested at posting time, GitHub
   run/reproduce and license completed; no "[slot", "to be added", or
   "to be completed" remains in any text that will be posted.
6. **Accessibility spot-check after in-flight palette fix**: recomputed
   contrast/CVD results recorded in `docs/methodology.md` §10 for final app
   + chart palettes; tie note present wherever ≥99.9 counties are ranked in
   final draft text; visual browser QA evidence for the app (desktop +
   mobile screenshot, territory insets, patch counties) added to the repo.

Until 1–6 hold, my verdict stands: **reject**. The project is one consistency
pass away from publishable; publishing before that pass would ship a
sensitivity analysis that publicly disagrees with the README it is meant to
defend.
