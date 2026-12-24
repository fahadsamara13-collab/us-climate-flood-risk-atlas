# Red Team Report, Round 7 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 7. Mandate: try to reject.
**Date:** 2026-12-23. **Material:** `STATUS.md`,
`review/red_team_round6.md`, `review/methodology_round6.md`, `README.md`,
`docs/publish_checklist.md`, `content/*.md`, `app/index.html`,
`analysis/suffolk_case_study.md`, the analysis generators, QA reports and
screenshot inventory, and independent recomputation from
`data/NRI_Table_Counties.csv`. I re-ran the test suite myself
(`PYTHONDONTWRITEBYTECODE=1 python3 tests/test_atlas.py`): **45 ran,
42 passed, 3 failed, exit 1** (see R7-2). Nothing was published or edited
outside this file.

## Verdict: **REJECT — do not publish yet.**

No fatal defect and no headline-number error: every headline recomputes
correctly from the CSV (evidence below), the combined-flood convention is
applied consistently, no draft claims to be published, and there is no
people/women imagery anywhere. Two majors block publication: **(R7-1)**
real-browser visual QA is still zero — the current app build has still
never been seen rendered; and **(R7-2, new)** the test suite is currently
**red (42/45)** while `STATUS.md`, `README.md`, and the publish checklist
all claim 45/45 — a false status claim on the exact surfaces a GitHub
visitor would trust, caused by internal audit files sitting in
`content/`, where the publishable-text guards scan them. Under the
standing rule, no claim passes with a major open.

**Round-6 objection disposition:**

- **R6-1 (major, real-browser QA): OPEN, unchanged** → R7-1.
- **R6-2 (minor, stale status docs): NOT fully closed.** README and the
  checklist were refreshed to round 6 (45/45, R5-2 closed, R6-1 named),
  but the surfaces now contradict each other about R6-3/R6-4 and carry
  stale round-5 remnants → R7-3.
- **R6-3 (minor, analysis half-even formatting): code-closed,
  acceptance incomplete.** `score_str` (Decimal ROUND_HALF_UP) now exists
  and is used for every score display in `analysis/compute_rankings.py:154`,
  `analysis/suffolk_case_study.py:122`, and
  `analysis/eal_decomposition.py:58`; the remaining `f"{v:.1f}"` uses in
  `analysis/` format shares/percentages, not FEMA scores, and
  `normalization_analysis.py` / `sensitivity_analysis.py` never format a
  FEMA score for display. The 4 latent values (EAL_SCORE 56.25/81.25/
  6.25/31.25 at FIPS 39015/42075/48105/51175, recomputed below) can no
  longer be printed 0.1 low by these generators. But R6-3's acceptance
  also required "suite green", and the suite is red (R7-2), and there is
  still no regression test pinning the analysis formatter — so closure
  cannot be certified this round.
- **R6-4 (minor, peer-table B/P/A pointer): CLOSED in the artefact.**
  `analysis/suffolk_case_study.md:86` now carries the component-split
  pointer verbatim ("per-peer B/P/A shares are not repeated in this
  table — Suffolk's total-EAL and flood B/P/A splits are given in the
  summary table and flood section above, and no peer EAL total here
  should be read as building damage alone"). No numbers changed.
- **R6-5 (minor, documented accessibility residual): still open**,
  awaiting explicit user acceptance plus rendered evidence → R7-5.
- Content audit A1–A3: verified fixed in the drafts (Medium now says
  "first of three analyses", `content/medium_article.md:48`; no
  "teal-to-amber" or "Publication-ready" remains outside the audit file
  itself). A4 editorial choices (title/name options, conditional
  StoryMaps notes) remain, correctly gated by internal checklists.

## Headline numbers: independently recomputed from the CSV, all correct

CSV: 3,232 rows × 465 fields, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
(matches `README.md`). Ratings: 17 Very High / 162 / 420 / 1,200 / 1,345
+ 88 Insufficient Data; scored n = 3,144.

- **Suffolk (36103):** `RISK_SCORE` 97.328244… → **97.3, "Relatively
  High", #85 of 3,144**; SOVI 21.628… → 21.6; RESL 94.052… → **94.1**;
  tornado `TRND_RISKS` 74.745547… → **74.7** (not 74.8).
- Suffolk EAL $320,508,679 → **$321M, #68 of 3,232**; inland flood
  $193,341,419 → **$193M, 60.3% of total, #40 of 3,232**; coastal
  $25,320,023 → **$25.3M, EAL #4 of 588**, score 98.6 **#8 of 500**;
  combined flood $218,661,442 → **$219M, 68.2%, #33 of 3,232** (also
  #33 of 3,144 scored — labelled robustness only wherever used);
  hurricane $42,720,766 → **$42.7M, #74 of 2,485** EAL values (score
  universe n = 2,397, kept separate).
- **National:** EAL $153.75B → **$154B**; inland $65.27B → **$65.3B,
  42.5%**; combined flood (all 3,232) $66.27B → **$66.3B, 43.1%**,
  B/P/A split 96.4/2.9/0.7% (buildings $63.88B, population equivalence
  $1.95B, agriculture $0.43B inland-only; residual −$7 on $66.3B).
- **Denominators/estimand A:** coastal EAL published for 588 = 500
  scored + all 88 territory counties; inland published for all 3,232;
  2,644 coastal "Not Applicable" treated as inland-only and labelled;
  the 88 lack only SOVI/RESL/RISK_SCORE (0 of 88 have any of the three).
  Median county flood share **42.1%** over 3,232 (42.077% exact);
  Suffolk EAL/capita **$210** vs median **$564**, #3,129 of 3,232;
  flood/resident $143 vs median $212 (n = 3,232).
- **Score universe:** 22 score fields × counties = **57,314** non-null
  scores; half-even `f"{v:.1f}"` would differ from half-up on exactly
  the same 4 values round 6 listed. Suite output confirms
  half-up(stored) == half-up(raw CSV) for all 57,314 (that test passes).
- Spot-checked secondary draft claims also recompute: earthquake
  $26.5B, hurricane $14.2B, tornado $11.5B; top-100 counties 42.4% of
  EAL, Gini 0.719, zero top-100 absolute/per-capita overlap; 179
  Relatively/Very High counties holding 165.9M people; Los Angeles
  100.0 with 4 counties ≥ 99.9; inland non-zero 3,228 of 3,232, 212 of
  3,144 rated high; coastal top-50 share 67.8%, Charleston/Bergen/Cape
  May/Suffolk #1–#4 of 588, Nassau #6; tsunami score n = 65.

I found no arithmetic, denominator, or estimand error to reject on.
Every rank/score in the four drafts and README carries its denominator;
the only denominator-light figures are in the app (R7-4).

## Objections

- **R7-1 (Major, = R6-1/R5-1) — Still zero real-browser visual QA; the
  current build remains unseen rendered.** Evidence:
  `tests/qa_screenshots/` still contains only the round-4 (19:18) and
  round-5 (20:12) jsdom rasterisations; `app/index.html` and
  `data/processed/counties.json` were modified at 20:15, after the
  newest screenshot. `tests/qa_report_round6.md` and
  `tests/qa_report_round7.md` both state explicitly that no browser
  rendering was performed (static inspection only). So inset callout
  legibility/overlap, legend, Suffolk card (74.7/94.1), search,
  hazard/metric switching, pre-load state, CDN runtime behaviour, and
  desktop/~390 px layout of the exact publish candidate are still
  unobserved in any real browser. Honest labelling (README, checklist
  Gate 4) does not substitute for the evidence.
  **Acceptance:** managed real-browser pass on the frozen build —
  desktop + ~390 px screenshots committed under
  `tests/qa_screenshots/` showing territory inset callouts
  legible/non-overlapping, legend, Suffolk card (74.7/94.1 visible),
  search, hazard/metric switching, pre-load disabled state; defects
  fixed or explicitly user-accepted; suite green after any fix.
- **R7-2 (Major, new) — Test suite is red (42/45) while status surfaces
  claim 45/45.** Evidence: my own run, exit 1, 3 failures, all in
  `TestRound4PublishableGuards`, all triggered by internal audit files
  inside `content/`: `content/audit_round6.md` (and now
  `content/audit_round7.md`) quote the banned strings while certifying
  their absence — "#33 of 3,144" (audit_round6), "lower bound" /
  "coastal eal unknown", and "bracket placeholders" / "TODO/TBD" — and
  the guards scan all of `content/` as publishable text. No data,
  geometry, rounding, or app test fails; every numeric guard passes.
  But `STATUS.md:4` ("tests **45/45 manager-verified**"),
  `README.md` (suite "passes (**45/45**)"), and
  `docs/publish_checklist.md` Gate 3 ("45/45 at last manager run")
  are false against the current tree, and checklist Gate 3 cannot pass
  as written. A green-suite claim that is not green is exactly the
  failure mode rounds 2–6 kept catching.
  **Acceptance:** move internal audit files out of `content/` (e.g. to
  `review/`) or scope the three guards to the four publishable drafts
  with the exemption named in the test; re-run the full suite to
  45/45 (or its successor count) on the frozen tree; only then restore
  the 45/45 claims. Do not weaken the banned-string guards themselves.
- **R7-3 (Minor, = R6-2 residual) — Status surfaces contradict each
  other on R6-3/R6-4 closure.** `STATUS.md:4` says R6-2/R6-3/R6-4 were
  "all fixed same run", and the code/peer table agree (above); but
  `README.md:34` still lists "R6-3 analysis score formatting, R6-4
  peer-table component split" as open minors and `README.md:321-323`
  still instructs closing them; `docs/methodology.md:536-541` still
  calls R6-3 "an open fix"; `docs/publish_checklist.md:28` still cites
  "`STATUS.md` (round-5 state)"; `STATUS.md:25-28` still carries the
  round-5 "Next highest-value steps" (fix inset/RESL/pre-load) below
  the current summary. A reader cannot tell which surface to believe.
  **Acceptance:** one consistent post-round-7 state across STATUS,
  README, checklist, and methodology (R6-3 code-closed pending green
  suite, R6-4 closed, R7-1/R7-2 the open majors); delete or clearly
  date-stamp the round-5 remnants.
- **R7-4 (Minor, new) — App wording/denominator slips.**
  (a) `app/index.html:341` says population equivalence is valued at
  "$13.7M **per person**", and lines 619/632 say "per
  fatality-equivalent **person**"; the correct unit, used everywhere
  else in the project, is per fatality-equivalent (ten injuries = one
  fatality-equivalent) — "per person" misstates the convention on the
  flagship surface. (b) The header EAL stat (`app/index.html:246`,
  rendered ~$154B) names the components but carries no denominator
  (3,232 counties) and no B/P/A shares, and the case-study box
  (lines 270-272 static, 1383-1395 dynamic) prints Suffolk inland
  $193M and total EAL without the component split — weaker than the
  project's own "split travels with every total" rule, though the
  report card below does show the split.
  **Acceptance:** fix the $13.7M unit wording; add denominator/shares
  to the header stat and a split or pointer in the case-study box;
  re-verify in the R7-1 browser pass.
- **R7-5 (Minor, documented, = R6-5 + content A4) — Accessibility
  residual and unresolved editorial choices.** Chart-ramp adjacent
  contrast ~1.2–2.4:1 and non-colourblind-safe standalone encoding
  remain documented, not fixed; Medium title options, GitHub
  name/description options, and conditional StoryMaps production notes
  remain unresolved outside the internal checklists (correctly gated,
  not publishable as-is).
  **Acceptance:** explicit user acceptance of the accessibility
  residual at publish approval; editorial choices resolved and recorded
  before Gate 7 approval; R7-1 rendered evidence that legend/hatching/
  callouts display as documented.

## Clean checks (no objection)

- **No false publish claim:** all four drafts carry the line-1 DRAFT
  banner and approval gate; README/STATUS/checklist state "not
  published, not claimed publishable"; no invented URLs (only the FEMA
  source page and localhost); placeholders confined to internal
  checklists (the R7-2 failures are audit files quoting banned strings,
  not publishable text containing them).
- **No people/women imagery:** zero `<img>`/embedded images in drafts or
  app; `assets/charts/` holds only the 9 navy/teal map/chart PNGs; the
  app's only external references are 4 pinned jsDelivr D3/topojson
  scripts; every surface states the maps-and-data-only rule.
- **Framing:** historical-baseline-not-a-forecast, EAL-is-not-property-
  damage with B/P/A splits, combined flood as author-derived sum
  excluding hurricane-attributed flooding, territory-county caution,
  sensitivity as interpretive robustness, exact FEMA attribution —
  present and consistent in README, drafts, and app footer.

## Exact remaining acceptance conditions (all must hold)

1. **R7-1 real-browser visual QA** on the frozen build (desktop +
   ~390 px) as specified; defects fixed or user-accepted.
2. **R7-2 suite back to green** on the frozen tree (audit files moved
   or guards scoped, banned-string guards unweakened), with the 45/45
   claims true again; this also completes R6-3's acceptance.
3. **R7-3 status consistency** across STATUS/README/checklist/
   methodology; **R7-4 app wording/denominator fixes**.
4. **User approval in main chat** naming each platform, plus licence
   and raw-data decisions and explicit acceptance of R7-5 — unchanged
   gate; nothing external before it.

Until 1–2 hold: **reject**. The numbers, estimand, drafts, and charts
remain publish-grade, and R6-4 is genuinely closed with R6-3 fixed in
code. What blocks is unchanged in kind: no proof the flagship app
renders as documented in a real browser — now joined by a red test
suite underneath a green-suite claim.
