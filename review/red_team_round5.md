# Red Team Report, Round 5 (spot-check) — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 5. Mandate: try to reject.
**Date:** 2026-12-23. **Snapshot:** frozen, as handed over (manager-verified
tests 42/42; I re-ran the suite myself, exit 0, 42 tests).
**Material audited:** `README.md`, `STATUS.md`, `review/red_team_round4.md`,
`review/methodology_round5.md`, `content/*.md`, `analysis/*.md`,
`docs/*.md` (incl. new `docs/publish_checklist.md`), `app/index.html`,
`scripts/*.py`, `tests/visual_qa_round4.md` + `tests/qa_screenshots/`, and
5 of 9 PNGs viewed individually (`suffolk_hazard_profile`,
`national_flood_eal_map`, `national_risk_percentile_map`,
`national_eal_by_hazard`, `sensitivity_rank_scatter`). All headline numbers
recomputed independently from `data/NRI_Table_Counties.csv`
(3,232 × 465, SHA-256 `f6640493…ab50` re-verified).

## Verdict: **REJECT — narrowly. Do not publish yet.**

Round 4's correction wave plus the round-5 fixes closed three of its four
blockers outright (suite green, one combined-flood convention, status
surfaces current as of the correction wave) and every minor it listed
("deep dive", peer table, Texas/Florida per-capita, ρ coincidence,
data-dictionary denominator). The headline arithmetic is again correct
everywhere. Two major objections remain, and under the standing rule no
claim passes with a major open:

1. **Still zero real-browser visual QA evidence.** The only rendered-app
   evidence is the round-4 jsdom/rasterised-SVG pass
   (`tests/visual_qa_round4.md`, 4 PNGs, all pre-round-5). The round-5 app
   changes — territory inset callout boxes/labels, RESL half-up display,
   pre-load control guard — are code-reviewed by me below and look right,
   but none of them has ever been seen rendered, on desktop or at ~390 px.
   Inset label placement is exactly the kind of thing that overlaps,
   clamps off-frame, or collides with the legend in a real layout.
2. **NEW (round-5 regression): systematic double rounding of scores.**
   Suffolk tornado reads **74.8** in the chart (viewed) and, by construction,
   in the app, but **74.7** in `analysis/suffolk_case_study.md:47` and
   `analysis/suffolk.json`. The raw CSV value is 74.7455…, which rounds
   directly to 74.7 at one decimal. The 74.8 comes from rounding twice:
   `scripts/build_county_dataset.py` stores scores at 2 dp (74.75), then
   the app's new half-up `fmtScore` and `scripts/make_charts.py:score_str`
   round that intermediate value up to 74.8 — deliberately, per the code
   comments, to make chart and app agree with each other instead of with
   the source. I recomputed the blast radius: **2,817 of 57,314 score
   values** (22 score fields × counties) display one tenth too high under
   this scheme versus direct half-up rounding from the CSV. The RESL fix
   (94.05 → 94.1) is correct for Suffolk, but the mechanism that produced
   it is wrong in general, and it re-opens condition 6 (rounding), which
   round 4 had closed.

Neither needs new analysis. Fix the rounding pipeline, prove the app
renders in a real browser, refresh the status lines, and this is
publishable pending user approval (links/license/raw-data remain user
decisions by design, correctly gated in `docs/publish_checklist.md`).

**Condition score (original 8): 3 closed (1, 2, 5) / 5 open
(3, 4, 6, 7, 8)** — but the composition changed: 5 closed this round,
6 re-opened by the double-rounding regression, 3/7/8 open only on
minor/documented residuals, 4 open on the missing browser evidence.
No fatal defects.

## Independent recomputation (headline numbers — all verified)

From the CSV alone, Suffolk County NY (36103), estimand A throughout:

- Composite `RISK_SCORE` 97.328 → **97.3, "Relatively High", #85 of 3,144
  scored**; ratings 17 / 162 / 420 / 1,200 / 1,345 + 88 Insufficient Data.
- Total EAL $320.51M → **$321M, #68 of 3,232**; split $277M / $40.3M /
  $2.74M (86.6/12.6/0.9%).
- Inland flood $193.34M → **$193M, 60.3%, #40 of 3,232**.
- Coastal flood $25.32M → **$25.3M, #4 of 588** published EAL values
  (500 scored + 88 territory); score 98.6, **#8 of 500** scored
  (500 = 436 rated + 64 No Rating at stored 0.0 — denominators never merged
  on any surface I checked).
- Combined flood $218.66M → **$219M, 68.2%, #33 of 3,232** (also #33 of
  3,144 scored, labelled robustness only wherever it appears).
- Hurricane $42.72M → **$42.7M, #74 of 2,485** EAL values (score n=2,397 —
  different universe, correctly labelled in app/chart; round-4 QA item B3
  is not a defect).
- National EAL $153.75B → **$154B**; inland $65.27B → **$65.3B, 42.5%**;
  combined flood (all 3,232) $66.27B → **$66.3B, 43.1%**, split
  96.4/2.9/0.7 B/P/A; scored-universe $65.9B/43.9% appears only as a
  labelled robustness figure in analysis/docs, never in drafts/README/app.
- Median county flood share **42.1%** over 3,232 (42.7% scored, labelled).
- Per capita: Suffolk **$210** vs median **$564** (all 3,232; scored
  median $551), rank #3,129 of 3,232. Flood per resident $143 vs median
  $212 (n=3,232) — hero map and Suffolk chart correct.
- SOVI 21.628 → **21.6**; RESL 94.052 → **94.1** (direct rounding; the app
  now also shows 94.1 — see objection R5-2 for why the mechanism still
  fails elsewhere).
- Tornado score raw **74.7455 → 74.7** direct; chart/app show **74.8**
  (double rounding, R5-2). Tornado EAL $3.59M, #641 of 3,225 — analysis
  table correct.
- State per-capita (new): CA $30.2B/**$765**, TX $12.3B/**$424**,
  FL $8.79B/**$409** — all recomputed exactly; headline sentence and
  table now agree (`analysis/national_findings.md:21` vs :219-221).
- Peer table (new): all nine downstate-NY rows recomputed — risk
  percentile, EAL, EAL/capita, flood EAL, flood/resident, flood share,
  inland/coastal split, SOVI, RESL all match the CSV at displayed
  precision, incl. Erie flood $215/resident and 100.0/<0.1 split.
- Spearman: absolute-vs-per-capita ρ = −0.233; total-vs-buildings
  ρ = 0.96308; composite-vs-EAL ρ = 0.96318 — the new coincidence note
  (`analysis/sensitivity_findings.md:253-259`) is accurate.

## Round-4 blockers: status now

1. **Visual QA evidence — OPEN (major).** `tests/qa_screenshots/` still
   holds only the four round-4 jsdom rasterisations; README:118-120 and
   `STATUS.md` honestly state real-browser QA is outstanding, and
   `docs/publish_checklist.md` Gate 4 correctly blocks on it. Honest
   labelling does not substitute for the evidence: the flagship surface
   an employer opens has still never been seen rendered, and the three
   round-5 app changes are precisely layout-sensitive (see R5-1).
2. **Test suite red — CLOSED.** I re-ran `python3 tests/test_atlas.py`:
   42/42, exit 0, including the placeholder guard that failed in round 4.
   The StoryMaps placeholder now lives only in the internal checklist
   (`content/storymaps_outline.md:97`), as do all link slots in the four
   drafts; publishable text is placeholder-free. (Caveat: the suite has
   no guard that would catch R5-2 — see acceptance condition 2.)
3. **Combined-flood total in two universes — CLOSED.** Estimand A is now
   the single headline convention on every surface I grepped and viewed:
   $66.3B/43.1% over all 3,232, Suffolk #33 of 3,232, median share 42.1%,
   2,644 coastal-NA counties labelled inland-only, 88 territory counties
   included on published EAL with the extra-caution caveat. The
   scored-universe figures survive only as explicitly labelled robustness
   checks in analysis/docs. The falsified "coastal EAL unknown / lower
   bound" rationale appears nowhere except negated corrections and the
   test guard that bans it. Note this closes the blocker by the route
   round 4 did not foresee — the methodology round-4 catch that the 88
   *do* have published flood EAL — which I independently verified
   (coastal published 588 = 500 + 88; inland published for all 3,232).
   The convention is documented in `docs/methodology.md` §6,
   `docs/data_dictionary.md:160-161`, and every draft.
4. **Stale STATUS/README — CLOSED as of the correction wave, minor
   staleness since.** Both now describe the round-4 verdict, the
   correction wave, estimand A, 42/42, and the outstanding gates
   truthfully; no completed item is listed as pending *from that wave*.
   Residual: neither mentions the round-5 fixes, so both still list
   "fix inset visibility + RESL display + pre-load legend" as future
   work (README roadmap item 2, `STATUS.md` next-step 2) and README
   still calls `methodology_round4.md` the latest methodology response.
   Minor (R5-3); refresh after R5-1/R5-2 close.

Round-4 minors: N4-2 data-dictionary denominator — fix stands (500/588
correct with the trap explained). N4-4 app "deep dive" — gone; subtitle
now says "county-level screening case study" (`app/index.html:232`).
N4-5 peer/state pairing — fixed and verified above. N4-6 ρ coincidence —
note added, accurate.

## The 8 acceptance conditions: status and evidence

1. **Original layer + "FEMA did / I did" — CLOSED.** Unchanged from
   round 4; all four drafts and README surface normalization,
   decomposition, and sensitivity as interpretive robustness, never
   validation.
2. **`RISK_SPCTL` eliminated — CLOSED.** No pipeline reads it; remaining
   mentions are quarantine documentation and test guards. (Suffolk's
   EAL/SOVI/RESL *state* percentiles in the case study are the legitimate
   `*_SPCTL` fields, verified against the 62 NY counties.)
3. **Every percentile defined; rankings paired; EAL split — OPEN (minor
   residual).** Peer table now pairs absolute flood EAL with
   flood-per-resident and the inland/coastal split, and the state
   headline pairs TX/FL absolutes with per-capita. Residual: the peer
   table's total-EAL and flood-EAL columns still carry no B/P/A component
   split (`analysis/suffolk_case_study.md:74-78`), so "every" is still
   not literally met. Add the split or a one-line pointer to where each
   peer's split lives.
4. **Coverage honesty — OPEN (major; = blocker 1).** Text, geometry,
   hatching, denominators, and territory treatment are correct and
   consistent everywhere, including the flood hero map colouring the 88
   by published flood EAL while the risk hero hatches them (viewed,
   correct estimand separation). What is missing is rendered evidence
   for the app itself.
5. **`fillna(0)` removed; NA never $0; one combined-flood convention —
   CLOSED.** No `fillna(0)` call in `scripts/` or `analysis/` (grep:
   policy statements + AST guard only); NA/Insufficient hatched "not $0"
   on the Suffolk chart (viewed); estimand A single convention (blocker
   3 above).
6. **Reproducibility + rounding + uncertainty — OPEN (major; re-opened
   by R5-2).** Reproduce block, script inventory, uncertainty sections,
   and money/share rounding remain publish-grade. But score rounding now
   double-rounds through the 2-dp app dataset: 2,817 displayed scores
   are one tenth above direct rounding from source, and the one case an
   employer can cross-check in seconds — Suffolk tornado, 74.8 chart/app
   vs 74.7 case study — disagrees across surfaces. A rounding rule that
   is documented in code comments but contradicts the stated rule
   ("percentiles to 0.1", ranks "ordered by unrounded values",
   README:76-79) is a defect, not a convention.
7. **Exact attribution; placeholders replaced; docs claim only what
   exists — OPEN (minor residual).** Exact FEMA attribution present in
   README, app footer, both docs, all four drafts, all analysis
   findings, and every chart viewed; placeholders confined to internal
   checklists (drafts + `docs/publish_checklist.md` §5, all
   approval-gated, no invented URLs). Residual is the R5-3 status
   staleness. Link/license/raw-data items are honest user decisions,
   correctly gated, not defects.
8. **Accessibility check + tie note — OPEN (documented residual).** Tie
   note present wherever Los Angeles is ranked. Palette/legend/hatching
   documented with contrast ratios and the honest "not colourblind-safe
   as a standalone encoding" retention; chart ramps unchanged. Still
   open because there is no rendered-app evidence (condition 4) that
   the documented palette, numbered legend, hatches, and new inset
   callouts actually display as described. User acceptance of the
   documented residual should be explicit at publish approval.

## Round-5 changes: verification

- **App inset callouts** (`app/index.html:867-937`): code is sound on
  inspection — boxes positioned from drawn geometry bounds (not
  hard-coded), minimum size 38×22, clamped in-frame, `pointer-events`
  untouched, labels state inset placement is not geography, coverage
  note updated to match. **Not visually verified** — label offsets
  (e.g. VI `dx:7, dy:-20`, GU `dx:26`) could collide with each other,
  the legend, or the map edge in a real render. This is R5-1, not a
  code objection.
- **RESL half-up** (`app/index.html:488-512`): Suffolk RESL now displays
  94.1, matching every other surface. But `fmtScore` operates on the
  2-dp dataset value, so it faithfully half-ups an already-rounded
  number — correct here, wrong for the 2,817 R5-2 cases. The comment
  "Verified against Decimal ROUND_HALF_UP for every score in the
  dataset" is true of the dataset and false of the source.
- **Pre-load guard** (`app/index.html:262-273, 737-770, 1382-1435`):
  metric/hazard/Suffolk controls disabled in markup, `setMetric`/
  `setHazard` queue instead of rendering placeholder legends, controls
  re-enable only after successful load, stay disabled on error with
  retry. Correct on inspection; the disabled state and queued-switch
  behaviour still need one real-browser pass (R5-1).
- **Peer table / TX-FL per-capita / ρ note:** verified numerically
  above; all three round-4 minors genuinely fixed.
- **Publish checklist** (`docs/publish_checklist.md`): sound and honest.
  Gates in the right order (freeze → this spot-check → suite → real-
  browser QA → license → raw-data → user approval naming each
  platform), sequence GitHub → Medium → StoryMaps → LinkedIn with
  back-fill only on approval, attachment matrix consistent with the
  drafts (incl. "top_counties_eal never alone"), placeholders internal
  only, license options presented without choosing, rollback plan
  proportionate. Two nits: Gate 4 still frames RESL/pre-load as "known
  minor bugs … must be fixed" when the code fixes have landed and what
  remains is verification; and Gate 2 should now also name the R5-2
  rounding fix. Both are R5-3 refresh items, not gate defects.

## Objections

- **R5-1 (Major) — No real-browser visual QA; round-5 app changes
  unseen rendered.** Evidence: `tests/qa_screenshots/` contains only
  round-4 jsdom rasterisations; `tests/visual_qa_round4.md` itself
  states layout/typography/mobile could not be pixel-verified; README
  and STATUS concur. The inset callouts, disabled-control state, and
  Suffolk card (RESL 94.1, tornado score) have never been observed in a
  browser at any viewport. **Acceptance:** managed real-browser pass —
  desktop + ~390 px screenshots committed under `tests/qa_screenshots/`
  showing territory inset callouts legible and non-overlapping, legend,
  Suffolk report card, search, hazard/metric switching, and the
  pre-load disabled state; defects found fixed or explicitly accepted
  by the user.
- **R5-2 (Major) — Double rounding of scores (74.8 vs 74.7; 2,817
  values).** Evidence: raw `TRND_RISKS` 74.7455… → 74.7 direct
  (`analysis/suffolk_case_study.md:47`, `suffolk.json`); chart prints
  74.8 (viewed) via `scripts/make_charts.py:184-201` rounding the 2-dp
  intermediate 74.75; app does the same via `data/processed/
  counties.json` (74.75) + `fmtScore`. My recomputation: 2,817 of
  57,314 score values display +0.1 versus direct Decimal half-up from
  the CSV. Cross-surface disagreement on a checkable number is exactly
  what rounds 2–4 rejected. **Acceptance:** store scores at sufficient
  precision (≥4 dp or full precision) in `counties.json`, round once,
  half-up, from source in app + `make_charts.py` + `make_hero_maps.py`;
  regenerate dataset and charts; Suffolk tornado reads 74.7 and RESL
  94.1 on every surface; add a test asserting every displayed score
  equals direct half-up rounding from the CSV (the current 42 tests
  cannot catch this); suite green on the re-frozen snapshot.
- **R5-3 (Minor) — Status surfaces one round behind.** README roadmap,
  `STATUS.md` next steps, and checklist Gate 4 describe the inset/
  RESL/pre-load fixes as pending and `methodology_round4.md` as latest.
  **Acceptance:** refresh all three after R5-1/R5-2 close, recording
  this verdict and the remaining user-decision gates only.
- **R5-4 (Minor) — Peer-table EAL columns lack B/P/A split**
  (condition 3 residual). **Acceptance:** add split shares or an
  explicit pointer; no number changes needed.
- **R5-5 (Minor, documented) — Accessibility residual** (condition 8):
  chart ramps 1.2–2.4:1 adjacent, app not colourblind-safe standalone.
  **Acceptance:** explicit user acceptance at publish approval, plus
  R5-1 rendered evidence that legend/hatching/callouts display as
  documented.

## Exact remaining acceptance conditions (all must hold)

1. **R5-2 rounding fix** as specified, with the new regression test and
   suite green on the re-frozen snapshot (tornado 74.7, RESL 94.1,
   everywhere).
2. **R5-1 real-browser visual QA** evidence (desktop + mobile) covering
   inset callouts, legend, Suffolk card, search, metric/hazard
   switching, pre-load state; defects fixed or user-accepted.
3. **R5-3 status refresh** (README, STATUS, publish checklist) to the
   post-fix state; R5-4 peer-split pointer.
4. **User approval in main chat** naming each platform, plus license
   and raw-data decisions and explicit acceptance of R5-5 — unchanged
   gate; nothing external before it.

Until 1–3 hold: **reject**. This remains a one-pass finish: every
headline number, the estimand, the drafts, the charts, and the publish
package are publish-grade. What blocks is proof the flagship app renders
as documented, and a rounding pipeline that agrees with its own source
on the nearest digit.
