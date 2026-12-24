# Red Team Report, Round 6 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 6. Mandate: try to reject.
**Date:** 2026-12-23. **Material:** `STATUS.md`, `review/red_team_round5.md`,
`README.md`, `docs/publish_checklist.md`, `analysis/suffolk_case_study.md`,
`app/index.html`, `scripts/build_county_dataset.py`, `scripts/make_charts.py`,
`scripts/make_hero_maps.py`, `tests/visual_qa_round5.md`,
`tests/qa_screenshots/`, Suffolk hazard-profile PNG (viewed), and independent
recomputation from `data/NRI_Table_Counties.csv` (3,232 × 465, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`).
I re-ran `python3 tests/test_atlas.py` myself: **45 tests, OK, exit 0**.

## Verdict: **REJECT — narrowly. Do not publish yet.**

The round-5 double-rounding defect (R5-2) is genuinely fixed and I could not
break it (evidence below). Every headline number and estimand A recompute
correctly. What still blocks publication is the other round-5 major, unchanged:
**there is still zero real-browser visual QA**, and the current app build has
not been seen rendered at all — the newest screenshots predate the R5-2 fix.
Under the standing rule, no claim passes with a major open. Three minors
(status staleness, peer-table split, latent analysis rounding) and the
documented accessibility residual also remain.

**Condition score (original 8): 4 closed (1, 2, 5, 6) / 4 open
(3 minor, 4 major, 7 minor, 8 documented).** No fatal defects.

## R5-2 double-rounding fix: verified closed

Independent exhaustive recomputation, not spot-checks:

- All 22 score fields (`RISK_SCORE`, `EAL_SCORE`, `SOVI_SCORE`, `RESL_SCORE`,
  18 × `*_RISKS`) × 3,232 counties = **57,314 non-null scores**, 0 null
  mismatches between CSV and `data/processed/counties.json`.
- `counties.json` stores full source precision (`as_score` in
  `scripts/build_county_dataset.py` returns `float(Decimal(text))`, no
  pre-rounding); max |stored − CSV| = 7×10⁻¹⁵ (float representation only).
- Python path (`score_str` in `make_charts.py` / `make_hero_maps.py`,
  `Decimal(repr(v))` half-up): **0/57,314 mismatches** vs direct
  `Decimal(CSV text)` ROUND_HALF_UP at 1 dp.
- App path: I extracted the actual `fmtScore` from `app/index.html` and ran
  it in Node over all 57,314 stored values: **0 mismatches** vs direct
  half-up from the CSV. Edge cases correct (94.05→94.1, 99.95→100.0,
  0.05→0.1, 100→100.0).
- Old scheme reproduced for contrast: 2-dp intermediate then half-up gives
  exactly **2,817** values +0.1, matching round 5's blast radius — so the
  comparison is apples-to-apples and the fix removes all of them.
- Suffolk pins: tornado raw 74.745547… → **74.7** (stored
  74.74554707379136; chart PNG viewed, prints 74.7; case study 74.7);
  RESL raw 94.052163… → **94.1** everywhere in current surfaces. Remaining
  "74.8"/"94.0" strings are only historical explanations in code comments,
  round-4/5 QA reports, and stale status text (R6-2) — no current display
  surface shows them.
- Regression tests exist and pass (suite 45/45, including
  "half-up(stored) == half-up(raw CSV) for all 57,314 scores").

One latent residual, minor (R6-3): `analysis/*.py` still formats some scores
with Python `f"{v:.1f}"` (half-even). Across all 57,314 scores that differs
from half-up for exactly 4 values — `EAL_SCORE` = 56.25 / 81.25 / 6.25 /
31.25 (FIPS 39015, 42075, 48105, 51175) would print 56.2/81.2/6.2/31.2
instead of …3. None of those four appears in any current analysis/content
surface (grepped), and Suffolk/peer scores are unaffected, so no published
number is wrong; but the pipeline is not yet single-formatter as claimed.

## Headline numbers and estimand A: independently recomputed, all correct

From the CSV alone:

- Ratings: 17 Very High / 162 / 420 / 1,200 / 1,345 + 88 Insufficient Data;
  scored n=3,144.
- Suffolk (36103): `RISK_SCORE` 97.328244… → **97.3, "Relatively High",
  #85 of 3,144**; SOVI 21.628… → 21.6; RESL 94.052… → 94.1.
- Suffolk EAL $320.51M → **$321M, #68 of 3,232**, split 86.6/12.6/0.9%
  (B/P/A); inland flood $193.34M → **$193M, 60.3%, #40 of 3,232**; coastal
  $25.32M → **$25.3M, EAL #4 of 588** published values, score 98.6
  **#8 of 500** scored (500 = 436 rated + 64 No Rating); combined flood
  $218.66M → **$219M, 68.2%, #33 of 3,232** (also #33 of 3,144 scored —
  labelled robustness only); hurricane $42.72M → **$42.7M, #74 of 2,485**
  EAL values (score universe n=2,397, correctly kept separate).
- National: EAL $153.75B → **$154B**; inland $65.27B → **$65.3B, 42.5%**;
  combined flood (estimand A, all 3,232) $66.27B → **$66.3B, 43.1%**,
  component split 96.4/2.9/0.7 B/P/A (coastal has no agriculture column;
  agriculture is inland-only, correctly handled).
- Estimand A integrity: coastal EAL published for 588 = 500 scored + all 88
  territory counties; inland published for all 3,232 including the 88;
  2,644 coastal Not Applicable treated as inland-only and labelled. The 88
  lack only SOVI/RESL/RISK_SCORE. No "unknown/lower bound" phrasing survives
  outside negated corrections/test guards.
- Median county flood share **42.1%** over 3,232 (42.077% exact); Suffolk
  EAL/capita **$210** vs median **$564**, rank #3,129 of 3,232; flood per
  resident $143 vs median $212 (n=3,232). All match STATUS/README/drafts.

I found no arithmetic, denominator, or estimand error to reject on.

## Objections

- **R6-1 (Major, = R5-1) — Still zero real-browser visual QA; current build
  unseen rendered.** Evidence: `tests/qa_screenshots/` holds only jsdom
  rasterisations (round 4 + round 5, newest 20:12), and
  `tests/visual_qa_round5.md` itself states it is "not a real-browser pass"
  (layout/typography/mobile not pixel-verifiable; its B2 check even ran on
  the pre-fix dataset, `reslScore = 94.05`). The app and dataset changed
  after those renders (app 20:15, `counties.json` 20:15, charts 20:16), so
  the exact build that would be published — inset callouts, pre-load guard,
  Suffolk card with tornado 74.7 / RESL 94.1, legend, search, metric/hazard
  switching — has never been observed in any renderer, let alone a real
  browser at desktop and ~390 px. Honest labelling in STATUS/README/
  checklist Gate 4 does not substitute for the evidence.
  **Acceptance:** managed real-browser pass on the frozen build — desktop +
  ~390 px screenshots committed under `tests/qa_screenshots/` showing
  territory inset callouts legible/non-overlapping, legend, Suffolk card
  (74.7/94.1 visible), search, hazard/metric switching, pre-load disabled
  state; defects fixed or explicitly user-accepted; suite still green after
  any fix.
- **R6-2 (Minor, = R5-3) — Status surfaces still one round behind.**
  `README.md` still says suite 42/42, "Red Team round-5 spot-check" pending,
  `methodology_round4.md` latest, and lists inset/RESL/pre-load fixes as
  future work; `docs/publish_checklist.md` Gates 2–4 likewise (42/42,
  round-5 pass pending, RESL 94.0-vs-94.1 as an open bug);
  `STATUS.md` top is current but its lower "Next highest-value steps" still
  lists fixing inset/RESL/pre-load. A GitHub visitor would read a status the
  project itself no longer believes. **Acceptance:** refresh README, STATUS,
  and checklist to the post-round-6 state (45/45, R5-2 closed, R6-1 the
  remaining major, user-decision gates only).
- **R6-3 (Minor, new) — Analysis generators bypass the single half-up
  formatter.** `analysis/compute_rankings.py:154`,
  `analysis/suffolk_case_study.py:122` etc. use `f"{v:.1f}"` for scores;
  4 of 57,314 scores (exact .25 `EAL_SCORE` values, listed above) would
  display 0.1 low if ever rendered. No current surface is wrong.
  **Acceptance:** route analysis score formatting through the same
  Decimal half-up `score_str`, regenerate, confirm byte-identical outputs
  (or diffs only where intended), suite green.
- **R6-4 (Minor, = R5-4) — Peer-table EAL columns lack B/P/A split**
  (`analysis/suffolk_case_study.md` peer table: total and flood EAL paired
  with per-capita/per-resident and inland/coastal split, but no component
  split or pointer). **Acceptance:** add split shares or a one-line pointer;
  no number changes.
- **R6-5 (Minor, documented, = R5-5) — Accessibility residual:** chart ramps
  ~1.2–2.4:1 adjacent contrast, app not colourblind-safe as a standalone
  encoding; documented honestly. **Acceptance:** explicit user acceptance at
  publish approval, plus R6-1 rendered evidence that legend/hatching/
  callouts display as documented.

## Exact remaining acceptance conditions (all must hold)

1. **R6-1 real-browser visual QA** on the frozen build (desktop + mobile)
   as specified; defects fixed or user-accepted.
2. **R6-2 status refresh** (README, STATUS, publish checklist); **R6-3**
   single-formatter analysis pipeline; **R6-4** peer-split pointer.
3. **User approval in main chat** naming each platform, plus license and
   raw-data decisions and explicit acceptance of R6-5 — unchanged gate;
   nothing external before it.

Until 1–2 hold: **reject**. This is now a one-gate finish: the rounding
pipeline agrees with its source on every one of 57,314 digits, the estimand
and headlines are correct, and the drafts/charts are publish-grade. What
blocks is proof that the flagship app, as currently built, actually renders
as documented in a real browser.
