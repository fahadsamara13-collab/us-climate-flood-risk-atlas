# Red Team Report, Round 4 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent A9 (round 4). Mandate: try to reject.
**Date:** 2026-12-23. **Snapshot audited:** a moving target — 9 round-4 fix
agents were landing edits during this audit (files changed 18:59–19:01 UTC
while I read them; e.g. `docs/data_dictionary.md` was corrected mid-audit,
see N4-2). Items are flagged **in-flight** where a fix was visibly landing;
everything else is judged as found at final re-check, 19:03 UTC.
**Material audited:** `STATUS.md`, `review/red_team_round3.md`,
`review/methodology_round3.md`, `README.md`, `app/index.html`, `content/*.md`,
`analysis/*.md`, `docs/*.md`, `maps/geometry_notes.md`, 6 of 9 PNGs in
`assets/charts/` viewed individually (sensitivity scatter, both normalization
charts, flood hero map, rating distribution, Suffolk profile), test suite
re-run by me twice.

## Verdict: **REJECT — narrowly. Do not publish yet.**

Round 4 fixed almost everything round 3 demanded: one combined-flood rank
convention (#33 of 3,144) now holds on every surface I grepped, the three
unattributed charts are regenerated with the exact FEMA package, rounding
violations are gone or audit-labelled, placeholders are out of publishable
text, and the test suite grew guards (36 → 41 tests). The arithmetic is,
again, correct everywhere. What still blocks publishing is short and
concrete: **(1) there is still zero real-browser visual QA evidence for the
app** (`tests/qa_screenshots/` is empty — the app has never been seen
rendered); **(2) the test suite currently FAILS** (1 of 41: a placeholder
remnant in the StoryMaps outline); **(3) the combined-flood *total* still
ships in two universes** ($66.3B/43.1% "lower bound" in all four drafts and
normalization findings vs $65.9B/43.9% scored-universe in the analysis
layer); **(4) `STATUS.md` and README's status/roadmap still describe the
round-3 world** (2/8 conditions, next steps already done). None of these
needs new analysis. All four must close, then this is publishable pending
user approval (links + license remain user decisions by design).

**Condition score (original 8): 3 closed (1, 2, 6) / 5 open (3, 4, 5, 7, 8)**,
with 3 and 8 open only on minor/documented residuals. No fatal defects.

## Independent recomputation (headline numbers — all verified)

Recomputed by me from `data/NRI_Table_Counties.csv` (3,232 × 465, SHA-256
`f6640493…ab50` re-verified). Suffolk (36103): `RISK_SCORE` 97.328,
"Relatively High", **#85 of 3,144 scored**; `EAL_VALT` $320.5M → **$321M,
#68 of 3,232** (#67 of 3,144 — chart/findings now consistently use the
3,232 form); inland flood $193.3M (**60.3%, #40 of 3,232**); coastal
$25.3M (**#4 of 588** with values; score 98.6, **#8 of 500** scored);
combined $218.7M → **$219M, 68.2%, #33 of 3,144 scored** (also #33 of
3,232 arithmetically — the denominator, not the rank, was the fight);
hurricane $42.7M **#74 of 2,485** (README now states the rank). National:
EAL $153.75B → **$154B**; inland $65.27B → **$65.3B, 42.5%**; combined
all-records $66.27B → $66.3B, 43.1%; combined scored-universe $65.93B →
**$65.9B, 43.9% of scored EAL $150B**; inland scored $64.94B → $64.9B.
Per capita: Suffolk **$210** vs median **$564** (all 3,232; scored median
$551 — drafts correctly use $564 with the 3,232 universe); Suffolk
per-capita rank #3,129 of 3,232; buildings-only rank #51 of 3,232
(population-removed #50 — chart and findings now agree); Spearman
absolute-vs-per-capita ρ = −0.233, total-vs-buildings ρ = 0.963 (both
recomputed). Ratings: **17 / 162 / 420 / 1,200 / 1,345 + 88 Insufficient
Data** — matches every surface. Flood per-resident median (scored) $215,
Suffolk $143 — hero map correct. Coastal denominators: 588 published
overall, **500 within the 3,144 scored**, 2,644 Not Applicable scored
(see N4-2). Top-100 EAL share 42.4% verified.

## The 8 acceptance conditions: status and evidence

### 1. Original layer + "FEMA did / I did" surfaced — **CLOSED**
Sensitivity layer exists, is reconciled (chart annotations now #68/#3,129/
#51 of 3,232 matching findings §1; right panel correctly titled
buildings-only with the agriculture drop stated; §3 "$65.9B" sentence now
explicitly labelled combined/scored, `sensitivity_findings.md:169-172`),
and all four drafts surface it with figures and the "interpretive
robustness, not validation" limit (e.g. `content/medium_article.md:79`,
README:131). No draft calls it validation. Residual is the combined-flood
*total* dual framing, counted under condition 5 (N4-1).

### 2. `RISK_SPCTL` eliminated — **CLOSED**
No pipeline reads it; `maps/geometry_notes.md:41,121` now quarantine-labels
it ("NEVER colour by RISK_SPCTL") instead of teaching it — round-3 residual
N3-6 fixed. Remaining mentions are quarantine documentation/history.

### 3. Every percentile defined; rankings paired; EAL split — **OPEN (minor residuals only)**
The three round-3 charts are regenerated and now carry denominators,
splits/component labels, historical-baseline and rounding notes, and exact
attribution (viewed: `norm_concentration_curve.png`, `norm_rank_shift.png`,
`sensitivity_rank_scatter.png`). Flood hero map now has a per-resident
companion panel, hatched 88, convention footer with split and denominators
(viewed). README's false "split wherever EAL appears" claim is replaced by
a true, narrower statement (README:40-44). Residuals: Suffolk peer table
flood-EAL column still has neither split nor per-capita
(`analysis/suffolk_case_study.md:74-78`); national-findings state headline
gives per-capita for California only, Texas/Florida only in the table
(`analysis/national_findings.md:21` vs :219-221). Minor, but "every" is
the condition's word.

### 4. Coverage honesty — **OPEN (visual QA still missing)**
Text/coverage/geometry all correct and consistent (3,144/3,232, 88 hatched,
territory insets on hero maps viewed). But `tests/qa_screenshots/` is
**empty** at 19:03 UTC and README:118 honestly admits "Real-browser visual
QA of the app is still outstanding." The app is the flagship surface an
employer will open; it has never been seen rendered (desktop, mobile,
insets, patch counties, CDN projection load). Code-path confidence is not
evidence. This alone justifies REJECT. (In-flight: a visual-QA agent was
expected this round; nothing had landed by final re-check.)

### 5. `fillna(0)` removed; NA never $0; one combined-flood convention — **OPEN (rank closed, total not)**
No `fillna(0)` call remains in `scripts/` or `analysis/` (grep: only
policy statements and the test guard, now AST-based and extended to
`analysis/*.py`, `tests/test_atlas.py:962-1090` — N3-8 fixed). Suffolk
chart NA/Insufficient hatched "not $0" (viewed). Rank convention: **#33 of
3,144 scored** in README:76, all four drafts, national/Suffolk/sensitivity
findings, hero-map footer, data dictionary, geometry notes; the losing
"#33 of 3,232" survives only in `STATUS.md:22` (stale, N4-3) and the test
guard that bans it. **But the combined-flood total still ships in two
universes** (N4-1): drafts + normalization say "at least $66.3B (at least
43.1%)" over all records; national/sensitivity findings and the hero map
say $65.9B/43.9% scored. Sensitivity §3 itself states the 88 are "excluded
from combined-flood ranking **and totals**" — the drafts then total over
them anyway (as a labelled lower bound). Honest labelling, two conventions.

### 6. Reproducibility + rounding + uncertainty — **CLOSED**
README reproduce block lists all 9 scripts in run order, pinning/roadmap
staleness gone (README:147-166); `docs/methodology.md` §8/§9 current
(script inventory, hero-map coverage); normalization/decomposition exact
dollars and 2-dp shares removed from publishable text (grep clean;
remaining exact values sit in a labelled audit section,
`eal_decomposition.md:99-103`); median flood-share universes labelled
(42.1% all / 42.7% scored, `normalization_findings.md:83-90`); rating-chart
subtitle now teaches the correct mechanism (bands cut from risk values,
viewed); "97.3rd percentile" phrasing gone from docs. Uncertainty sections
in all drafts. (One stale example, `$153.8B` in the rounding rule, was
gone by final grep.)

### 7. Exact attribution; placeholders replaced; docs claim only what exists — **OPEN**
Exact attribution now present in README, app, both docs, all four drafts,
all analysis findings (incl. decomposition/normalization, fixed), geometry
notes, and every chart viewed. Publishable draft text is placeholder-free
**except** `content/storymaps_outline.md:75` — "[link/embed to be added at
publish time…]" sits in the scene text, and the suite's own guard fails on
it: **41 tests, 1 failure** (my run, 19:02 UTC). Link/license items in the
internal checklists are honest user decisions, not defects — but they mean
the drafts are not literally postable until the user approves links and
chooses a license. `STATUS.md` is entirely round-3 state (next-steps list
already executed; combined $66.3B/43.1% headline) and README:17-24,238-248
still reports "2 of 8 conditions closed" with a roadmap of done work —
both will mislead any employer reading the repo today (N4-3; STATUS update
is the manager's in-flight job, not yet landed at final re-check).

### 8. Accessibility check + tie note — **OPEN (documented residual; QA missing)**
`docs/methodology.md` §10 now describes the post-fix app palette (text
≥5.7:1, pressed toggle 8.8:1, hatches 4.6–5.7:1, numbered legend bins,
adjacent-3:1 impossibility proof) and honestly retains "not colourblind-
safe as a standalone encoding," with chart/hero ramps unchanged at
1.2–2.4:1 adjacent — documented acceptance, not a hidden defect. Tie note
present in all four drafts wherever Los Angeles is ranked (verified by
grep). Still open because: chart ramps were not improved, and there is no
rendered-app evidence (condition 4) to confirm the palette/legend/hatching
as actually displayed.

## New objections found in round 4

- **N4-1 (Major) — Combined-flood total in two universes.** Drafts
  (`content/linkedin_post.md:20`, `medium_article.md:41`,
  `github_release_notes.md:70`, `storymaps_outline.md:31`) and
  `analysis/normalization_findings.md:78-79`: "at least $66.3B/yr (at
  least 43.1%)". Analysis layer (`national_findings.md:17`,
  `sensitivity_findings.md:169`, hero-map footer): "$65.9B/yr, 43.9% of
  scored-county EAL". Both arithmetically correct and labelled; together
  they are exactly the cross-surface disagreement round 3 rejected, one
  level down. **Acceptance:** pick the scored-universe total as the only
  combined-flood total everywhere (drafts included), or amend the stated
  convention in `docs/methodology.md` §6 + sensitivity §3 to explicitly
  permit the labelled all-records lower bound — then use identical wording
  on every surface. Delete the other form.
- **N4-2 (Minor, fixed in-flight) — Data-dictionary denominator error.**
  At audit start `docs/data_dictionary.md:160` read "Within the 3,144,
  coastal EAL is published for 588 counties" — wrong (500; 588 includes
  the 88 territories). Corrected mid-audit (19:01 UTC) to the right
  numbers with the trap explained. Recorded so the manager verifies the
  fix survived; no action if the corrected text stands.
- **N4-3 (Major) — Status surfaces describe a project that no longer
  exists.** `STATUS.md` (round-3 state, executed next-steps, $66.3B
  headline) and README status/roadmap ("2 of 8 closed", conditions listed
  as future work) contradict the repo they introduce. An employer reads
  these first. **Acceptance:** STATUS + README status/roadmap updated to
  the round-4 verdict and remaining blockers; no completed item listed as
  pending. (Manager's job; in-flight, not landed at 19:03 UTC.)
- **N4-3b (Major) — Test suite red.** 41 tests, 1 failure:
  `test_no_placeholders_in_content_publishable_text` on
  `content/storymaps_outline.md:75`. A repo whose own guard fails is not
  publishable, full stop. **Acceptance:** placeholder moved to the internal
  checklist (or scene text rewritten to stand without the embed) and suite
  green on a frozen snapshot.
- **N4-4 (Minor) — "Deep dive" survives in the app.** `app/index.html:223`
  subtitle: "with a deep dive on flood risk in Suffolk County" — county-
  level screening language round 2 already flagged; drafts dropped it,
  the flagship surface kept it. **Acceptance:** replace with screening-
  level wording matching the drafts.
- **N4-5 (Minor) — Condition-3 stragglers** (peer-table flood column,
  Texas/Florida headline per-capita; see condition 3). **Acceptance:** add
  split/per-capita or label the column; add per-capita to the state
  headline sentence.
- **N4-6 (Minor, employer-impression) — Sensitivity ρ coincidence
  unexplained.** Total-vs-buildings ρ = 0.963 and composite-vs-EAL ρ =
  0.963 are genuinely both 0.963 (recomputed: 0.96308 and 0.96318) but no
  surface notes the coincidence; a sharp employer will assume a copy-paste
  error. **Acceptance:** one clause in sensitivity findings noting the two
  distinct correlations round to the same value.

## Exact remaining acceptance conditions (all must hold)

1. **Visual QA evidence**: desktop + mobile screenshots of the rendered
   app (territory insets, patch counties, legend, report card) committed
   under `tests/qa_screenshots/`, defects found fixed or documented.
2. **Suite green** on the frozen publishing snapshot (N4-3b), including
   the placeholder guard.
3. **One combined-flood total convention** on every surface (N4-1).
4. **STATUS.md + README status/roadmap** current (N4-3).
5. Minor sweep: app "deep dive" (N4-4), peer/state pairing (N4-5), ρ
   coincidence note (N4-6); verify N4-2 fix stands.
6. User approval in main chat for links, license, and posting — unchanged
   gate; nothing external before it.

Until 1–5 hold: **reject**. This is now a one-pass finish, not a rebuild:
the numbers, charts, attribution, and honesty machinery are publish-grade;
what remains is proof the app renders, a green suite, one total, and
status pages that tell the truth about the project as it stands.
