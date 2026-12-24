# Docs Consistency Audit — Round 7

Audited 2026-12-23, read-only except for this file. Files compared against
each other and against the disk: `README.md`, `STATUS.md`,
`docs/publish_checklist.md`, `docs/methodology.md`, `docs/data_dictionary.md`.
Ground truth used: `review/red_team_round6.md` (latest Red Team report on
disk; no `review/red_team_round7.md` existed at audit time), the code and
outputs on disk, and a fresh test-suite run by this auditor
(`python3 tests/test_atlas.py` exited 0; `tests/test_atlas.py` contains
exactly 45 `def test` methods). Round-7 parallel work was landing during the
audit (`content/audit_round7.md`, `review/methodology_round7.md`,
`tests/qa_report_round7.md`); anything below that depends on "latest" must be
re-checked when round 7 is integrated. No fix below has been applied; every
correction is proposed verbatim for the manager/owner to apply.

## Verdict: NOT CLEAN — one real contradiction cluster, rest minor

Headline numbers, test count, latest Red Team round, and the R6-1 blocker
agree everywhere. The defect is the status of R6-2/R6-3/R6-4: `STATUS.md`
says they were fixed in the round-6 run, while `README.md`,
`docs/methodology.md`, and `docs/publish_checklist.md` still describe them
as open — which means R6-2 (status surfaces one round behind,
`review/red_team_round6.md:114-123`) is not in fact closed, because the
surfaces still disagree with each other. No file claims the project is
published; one file (`STATUS.md`) uses publishable-adjacent wording the
others explicitly disclaim.

## Ground truth on disk (verified by this audit)

- Tests: 45 test methods in `tests/test_atlas.py`; suite exited 0 in this
  audit's run. `review/red_team_round6.md:11` and
  `tests/qa_report_round6.md` §1 independently record "45 tests, OK".
- Latest Red Team round: 6 (`review/red_team_round6.md`, verdict REJECT
  narrowly, 4/8 conditions closed — 1, 2, 5, 6 — no fatal defects,
  `review/red_team_round6.md:13,24-25`). Latest methodology response at
  audit start: `review/methodology_round6.md` (a round-7 file landed during
  the audit; see Finding 5).
- R6-1 (major, real-browser visual QA): still open. Latest visual QA is
  `tests/visual_qa_round5.md`; `tests/qa_screenshots/` holds only round-4/5
  jsdom rasterisations; no real-browser screenshots exist.
- R6-3 fix present in code: half-up `score_str` now exists in
  `analysis/compute_rankings.py:154`, `analysis/suffolk_case_study.py:122`,
  and `analysis/eal_decomposition.py:58`, and score callers route through
  it (e.g. `analysis/compute_rankings.py:165-167`,
  `analysis/suffolk_case_study.py:133-135`). The two remaining analysis
  generators (`analysis/normalization_analysis.py`,
  `analysis/sensitivity_analysis.py`) contain no score-display formatting
  (their `:.1f` uses are shares/percentages), so no half-even score path was
  found. Whether regeneration was byte-identical (the Red Team acceptance
  test, `review/red_team_round6.md:129-131`) is not documented in any of the
  five audited files.
- R6-4 fix present in output: the B/P/A component-split pointer exists at
  `analysis/suffolk_case_study.md:86`.
- R6-5 (accessibility residual): documented in `docs/methodology.md` §10
  (lines 547-621), not yet user-accepted; no acceptance is recorded anywhere.
- Data: `data/NRI_Table_Counties.csv` is 3,232 records × 465 fields;
  SHA-256 `f6640493…ab50` recomputed by this audit matches `README.md:192`
  and `docs/methodology.md:478`; the other three hashes in
  `docs/methodology.md:479-481` also match disk. All nine PNGs named in
  `docs/publish_checklist.md:207-215` exist in `assets/charts/`. No
  `LICENSE` file exists, consistent with the undecided licence.

## Finding 1 (major for status truthfulness) — R6-2/R6-3/R6-4: "fixed" vs "open"

- `STATUS.md:4`: "Minors R6-2 stale docs, R6-3 analysis half-even
  formatting, R6-4 peer B/P/A pointer — all fixed same run".
- `README.md:33-38`: "Minor/documented items also remain open (R6-3 analysis
  score formatting, R6-4 peer-table component split, R6-5 accessibility
  residual). Still pending before any publication: … closure of those
  minors".
- `README.md:321-324`: roadmap item 2, "Close the round-6 minors — R6-3 …;
  R6-4 …; R6-2 refresh any status surface still describing an earlier
  round."
- `docs/methodology.md:536-541`: "Known residual (R6-3, minor): some
  `analysis/*.py` generators still format scores with Python `f\"{v:.1f}\""
  … routing them through the single half-up formatter remains an open fix".
  This is now factually wrong about the code (see ground truth above).
- `docs/publish_checklist.md:59-61`: Gate 2 will verify "the remaining
  round-6 objections are closed (R6-1 …, R6-2 status refresh, R6-3
  single-formatter analysis pipeline, R6-4 peer-table split)" — future
  verification, which is the correct posture, but it contradicts
  `STATUS.md:4`'s unqualified "all fixed".

The code/output fixes for R6-3 and R6-4 are on disk; what is missing is (a)
documented regeneration evidence and (b) independent Red Team re-check.
Until then the only wording true on every surface is "fixed in code/output,
pending final Red Team re-check" — and R6-2 cannot be called closed while
this finding stands. Proposed verbatim replacements:

- `STATUS.md:4`, replace "Minors R6-2 stale docs, R6-3 analysis half-even
  formatting, R6-4 peer B/P/A pointer — all fixed same run" with:
  "Minors R6-3 (analysis half-even formatting) and R6-4 (peer B/P/A pointer)
  were fixed in code/output in the same run and await the final Red Team
  re-check; R6-2 (stale status surfaces) remains open until every surface
  states this same status; R6-5 (accessibility residual) awaits explicit
  user acceptance."
- `README.md:33-38`, replace "Minor/documented items also remain open
  (R6-3 analysis score formatting, R6-4 peer-table component split, R6-5
  accessibility residual). Still pending before any publication:
  real-browser QA of the frozen build (desktop and ~390 px mobile),
  closure of those minors, and the project owner's decisions" with:
  "R6-3 (analysis score formatting) and R6-4 (peer-table component split)
  were fixed in code/output after round 6 and await the final Red Team
  re-check; R6-2 (status refresh) closes only when all status surfaces
  agree; R6-5 (accessibility residual) awaits explicit owner acceptance.
  Still pending before any publication: real-browser QA of the frozen build
  (desktop and ~390 px mobile), that re-check, and the project owner's
  decisions".
- `README.md:321-324`, replace roadmap item 2 with: "2. **Final Red Team
  re-check of the round-6 minors** — verify R6-3 (single half-up formatter
  in the analysis generators, regeneration diff clean) and R6-4 (peer-table
  component-split pointer) on the frozen snapshot, and confirm R6-2 by
  checking every status surface states the same post-round-6 status."
- `docs/methodology.md:536-541`, replace the "Known residual (R6-3, minor)"
  sentences with: "The R6-3 residual found by Red Team round 6 — some
  `analysis/*.py` generators formatting scores with Python `f\"{v:.1f}\"`
  (half-even), which would display 4 of the 57,314 scores 0.1 low if
  rendered — was fixed after round 6 by routing analysis score formatting
  through the same half-up `score_str`; closure is pending the final Red
  Team re-check on the frozen snapshot, including a clean regeneration
  diff."
- `docs/publish_checklist.md:59-61` needs no change; it already states the
  correct gate. Optionally append after "R6-4 peer-table split)":
  "— R6-3 and R6-4 fixes are already in code/output; this gate verifies
  them, it does not implement them".

## Finding 2 — `STATUS.md` lower block is two rounds stale

`STATUS.md:25-28` ("Next highest-value steps (round 5)") still instructs:
"Red Team spot-check … verify 4 round-4 blockers closed", "fix inset
visibility + RESL 94.0/94.1 display + pre-load legend bug". All of that was
done in rounds 5-6 and contradicts `STATUS.md:4` in the same file. The
round-5 "Next:" line at `STATUS.md:11` is similarly superseded but sits
under a labelled round-5 heading, so it reads as history; lines 25-28 do
not. Proposed verbatim replacement for `STATUS.md:25-28`:

> ## Next highest-value steps (post-round-6)
> 1. **Real-browser visual QA** via managed browser (desktop + ~390 px
>    mobile) on the frozen build — blocker R6-1, the sole remaining major.
> 2. **Final Red Team re-check** on the frozen snapshot — verify R6-1
>    evidence, R6-3/R6-4 fixes, and R6-2 status consistency; no claim
>    passes with a fatal or major objection open.
> 3. User decisions: approve drafts, licence, raw-CSV inclusion, explicit
>    acceptance of the R6-5 accessibility residual, and publish approval
>    per platform; if published, propose stopping the hourly schedule.

## Finding 3 — Two files describe `STATUS.md` as round-5 state

- `docs/publish_checklist.md:28-29`: "Project state and verified headline
  numbers: `STATUS.md` (round-5 state)." The top of `STATUS.md` is round 6
  (`STATUS.md:3-4`).
- `README.md:41-42`: "Round-5 state is tracked in `STATUS.md`; the round-6
  verdict above supersedes it." Same problem.

Proposed verbatim replacements:

- `docs/publish_checklist.md:28-29`: "Project state and verified headline
  numbers: `STATUS.md` (post-round-6 state; its round-4/5 sections are
  history)."
- `README.md:41-42`: "Current state is tracked in `STATUS.md`; its round-4/5
  sections are history and are superseded by the round-6 verdict above."

## Finding 4 — Publishable wording: `STATUS.md` vs the other four

`STATUS.md:4` opens "Very close to publishable, NOT published."
`README.md:20` and `README.md:296` say "not published, and not claimed
publishable"; `docs/publish_checklist.md:34-35` says "not published and not
claimed publishable". `docs/methodology.md` and `docs/data_dictionary.md`
make no publishable claim at all (clean). "Very close to publishable" is
exactly the claim the other surfaces disclaim, and `STATUS.md:4` also omits
R6-5 from its remaining-items list. Related ambiguity:
`docs/publish_checklist.md:18` "All publishable copy already exists as
drafts" can be misread as a publishable claim despite the gates below it.

Proposed verbatim replacements:

- `STATUS.md:4`, replace "State: **Very close to publishable, NOT
  published.**" with "State: **Not published, and not claimed publishable;
  one major blocker (R6-1) remains.**"
- `docs/publish_checklist.md:18`, replace "All publishable copy already
  exists as drafts." with "All publication copy already exists as drafts
  (drafts only — nothing is publishable until the §2 gates pass)."

## Finding 5 — "Latest evidence" omits round-6/7 QA; round-7 files landing

All five files correctly name `tests/visual_qa_round5.md` as the latest
*visual* QA (`README.md:157-163`, `STATUS.md:4,7`,
`docs/publish_checklist.md:78-82`, `docs/methodology.md:453-458`), and that
remains true on disk. But `tests/qa_report_round6.md` (static QA, 45/45,
explicitly no browser rendering) exists and is mentioned by none of the
five, so `docs/publish_checklist.md:80` "the latest evidence" is imprecise.
During this audit `tests/qa_report_round7.md` and
`review/methodology_round7.md` also appeared, which will stale
`README.md:168` ("latest: `review/methodology_round6.md`") the moment round
7 is integrated — while "six Red Team rounds … latest verdict round 6"
(`README.md:164-166`) stays true until a `red_team_round7.md` exists.

Proposed verbatim replacement for `docs/publish_checklist.md:79-82`:
"Managed real browser on the frozen build (the jsdom/rasterised-SVG check
in `tests/visual_qa_round5.md` is the latest *visual* evidence and is not a
substitute; `tests/qa_report_round6.md` is static inspection only, also not
a substitute; both predate the current build, which has not been seen
rendered at all)". And a standing instruction, not text: when round 7 is
integrated, update `README.md:164-169` round counts/latest files and
`STATUS.md:3` in the same commit as the round-7 verdict, or R6-2 reopens.

## Finding 6 — Repository structure omits `experiments/`; "every script" overclaims

`README.md:219-232` (repository tree) lists nine directories and omits
`experiments/`, which exists on disk (`experiments/sentinel2_compression/`,
including `scripts/run_experiment.py`, `scripts/make_figures.py`, and a
`.venv/`), and omits `requirements.txt`. `docs/publish_checklist.md:217-218`
acknowledges `experiments/` as internal evidence, so the two files disagree
about the tree. `README.md:196` "Every script in the project, in run order"
is therefore false as written; `docs/methodology.md:499-500` scopes the
same inventory correctly ("every script in `scripts/`, `analysis/`, and
`tests/`"), and that scoped list matches disk exactly (3 + 5 + 1 scripts).
There is also no `.gitignore` on disk and no checklist instruction to
exclude `experiments/**/.venv/` from the publish push
(`docs/publish_checklist.md:122` "Push the frozen snapshot").

Proposed verbatim replacements:

- `README.md:196`, replace "Every script in the project, in run order,
  regenerates its outputs from `data/`" with "Every atlas script
  (`scripts/`, `analysis/`, `tests/`), in run order, regenerates its
  outputs from `data/`; `experiments/` is internal and not part of the
  atlas pipeline".
- `README.md` tree: add two lines after the `scripts/` line:
  "├── experiments/ Internal experiments (not publish attachments)" and
  "└── requirements.txt  Pinned Python dependencies" (adjusting the tree
  glyphs so `scripts/` is no longer last).
- `docs/publish_checklist.md:122`, replace "Push the frozen snapshot."
  with "Push the frozen snapshot, excluding `experiments/` (including its
  `.venv/`) and all `__pycache__/` directories; confirm the exclusion with
  a tracked-file listing before the first push."

## Finding 7 (minor) — Path convention unstated in `docs/`

Every named file exists, but the two `docs/` files mix root-relative and
file-relative paths without stating the convention, so literal relative
resolution from `docs/` fails for the root-relative ones:
`docs/methodology.md:19` (`../data/`) vs `docs/methodology.md:114`
(`data/processed/counties.json`), `:299-300` (`analysis/…`), `:425`
(`maps/…`), `:466` (`data/`), `:493` (`app/index.html`);
`docs/data_dictionary.md:5,7` (`data/…`) vs `:54` (`../review/…`).
Bare filenames are fine where context supplies the directory
(`docs/methodology.md:20-23` under `../data/`;
`docs/publish_checklist.md:207-215` under the `assets/charts/` statement at
line 199; `docs/data_dictionary.md:105,136,142`).
`docs/publish_checklist.md:94,122` name a future `LICENSE` that correctly
does not exist yet. All Markdown links in the five files resolve.

Proposed verbatim addition as the first line after the title of both
`docs/methodology.md` and `docs/data_dictionary.md`: "Paths are
repository-root-relative unless they start with `../` (relative to this
file) or are bare filenames whose directory is named in the same sentence."

## Finding 8 (minor) — R6-5 never named in `docs/methodology.md` §10

`README.md:35,328` and `docs/publish_checklist.md:65-67` name R6-5 and
require explicit user acceptance; the evidence section itself,
`docs/methodology.md:547-621`, never uses the label R6-5, so a reader
cannot tie the residual to the gate. Proposed verbatim replacement for the
`docs/methodology.md:547` heading: "## 10. Accessibility check (colour) —
method and honest results (residual R6-5: documented, awaiting explicit
user acceptance at publish approval)".

## Confirmed clean (no action)

- Test count: 45/45 current in `STATUS.md:4`, `README.md:30,303`,
  `docs/publish_checklist.md:33,69-71`, `docs/methodology.md:536`; the
  42/42 figures at `STATUS.md:13,15` are explicitly labelled round-4
  history. Matches disk (45 methods, suite exit 0).
- Latest Red Team round (6), verdict (REJECT narrowly), condition score
  (4/8 closed: 1, 2, 5, 6), no fatal defects, R5-2 verified closed
  (0/57,314, tornado 74.7, RESL 94.1): identical in `STATUS.md:4`,
  `README.md:22-30,297-303`, `docs/publish_checklist.md:29-34,53-58`,
  `docs/methodology.md:532-536`.
- R6-1 open everywhere; no file claims real-browser QA exists.
- Headline numbers identical across all five files and `STATUS.md:20-23`:
  3,232 / 3,144 / 88 / 18 hazards; $154B, inland $65.3B (42.5%), combined
  flood $66.3B (43.1%, all 3,232, Suffolk #33 of 3,232); Suffolk 97.3
  (#85 of 3,144, "Relatively High"), $321M, inland $193M (60.3%, #40),
  coastal $25.3M (#4 of 588; score 98.6, #8 of 500), combined $219M (68.2%),
  hurricane $42.7M (#74 of 2,485), $210 vs $564 median, SOVI 21.6, RESL
  94.1, 17 "Very High". The $192M at `docs/methodology.md:231` is correctly
  labelled buildings-only and does not contradict the $193M total.
- Estimand-A combined-flood convention, territory-county treatment,
  `RISK_SPCTL` quarantine, denominators, B/P/A split, historical-baseline
  framing, exact FEMA attribution: consistent across `README.md`,
  `docs/methodology.md`, `docs/data_dictionary.md`, and
  `docs/publish_checklist.md`.
- `docs/data_dictionary.md` contains no status, round, test-count, or
  publishable claim that could go stale, and its numbers (479 dictionary
  fields vs 465 county fields, combined-flood and median-share figures)
  agree with `docs/methodology.md` §6 and disk.
- Licence: undecided in `README.md:38,326`, `STATUS.md:4`,
  `docs/publish_checklist.md:93-95,235-283`; no `LICENSE` file on disk.
  Spelling varies ("licence" in README/checklist, "license" in STATUS) —
  cosmetic only.
- Script inventory and run order (`README.md:204-215`,
  `docs/methodology.md:502-512`) match the nine atlas scripts on disk,
  subject to Finding 6's scoping fix.

## Summary

| # | Finding | Files | Severity |
|---|---|---|---|
| 1 | R6-2/R6-3/R6-4 "fixed" vs "open"; methodology R6-3 text now false about code | STATUS, README, methodology, checklist | Major (status truth) |
| 2 | STATUS "next steps (round 5)" block superseded | STATUS:25-28 | Minor |
| 3 | STATUS described as round-5 state | checklist:28-29, README:41-42 | Minor |
| 4 | "Very close to publishable" vs "not claimed publishable"; R6-5 omitted in STATUS | STATUS:4, checklist:18 | Minor |
| 5 | Latest-evidence wording omits qa_report_round6; round-7 files landing | checklist:80, README:168 | Minor |
| 6 | Tree omits experiments/ + requirements.txt; "every script" overclaims; no venv exclusion | README:196,219-232, checklist:122 | Minor |
| 7 | Root- vs file-relative path convention unstated | methodology, data_dictionary | Minor |
| 8 | R6-5 label absent from methodology §10 | methodology:547 | Minor |

Applying Findings 1-4 verbatim makes all five surfaces state one identical
post-round-6 status — which is precisely the R6-2 acceptance test — without
changing any number and without softening the shared position: not
published, not claimed publishable, R6-1 the sole remaining major, R6-3/R6-4
fixed pending re-check, R6-5 awaiting explicit user acceptance, and nothing
external without user approval per platform.
