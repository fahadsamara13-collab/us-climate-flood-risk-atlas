# QA Report — Round 4 (grep guards extended, combined-flood convention, attribution, placeholders)

Date: 2026-12-23 · Suite: `tests/test_atlas.py` (stdlib `unittest`, no deps)
Run: `python3 tests/test_atlas.py -v` from project root (any cwd works).
Scope: red-team round-3 acceptance conditions 1 (one combined-flood
convention), 3/5/6 (attribution package, draft placeholders), and N3-8
(`fillna(0)` hiding in `analysis/`). Only `tests/test_atlas.py` and this
report were touched. 9 other agents were editing project files in
parallel during this session; tests are coded to the correct end state
and were not weakened to match in-flight work.

## Result

**41 tests ran: 40 passed, 1 failed, 0 skipped** (~10–18 s per full run).

Timeline, honestly: the file already contained 3 round-4 tests when
this session started (36 total, all passing on the first full run).
This session added 5 tests and extended 1 (below), reaching 41. The
single failure appeared *during* the session: `content/storymaps_outline.md`
was modified by a parallel agent at 18:59:55 UTC, after the baseline
36/36 pass, and now carries a placeholder bracket in publishable scene
text (details under "Failure attribution"). All 33 round-3 tests still
pass in intent and in fact; none was weakened or removed.

## What was added / extended this session (5 new tests, 1 extended)

### 1. `fillna(0)` / `RISK_SPCTL` grep guards — `analysis/*.py` AND `scripts/*.py`
Pre-existing round-4 work already had AST/tokenize detection: an actual
`.fillna(0)` call (incl. `fillna(value=0)`, dict/list forms) anywhere in
`scripts/` + `analysis/` fails, and an actual `RISK_SPCTL` read (code
identifier `df.RISK_SPCTL`, column-name string `"RISK_SPCTL"`, uppercase
column list) in app/scripts/analysis fails, while prose quarantine
documentation does not false-positive.
Added this session:
- `test_no_literal_fillna_zero_except_explicit_policy` — the literal
  text `fillna(0)` in any pipeline Python file is allowed only inside
  an explicit policy/quarantine statement on the same line. The two
  current literals both qualify and are intentional documentation, not
  calls: `analysis/eal_decomposition.py:140`
  (`"na_policy": "No fillna(0). Aggregates report n_non_na/n_na; ..."`,
  shipped into the JSON metadata) and
  `analysis/normalization_analysis.py:12` (docstring missing-data
  policy, "no silent fillna(0)"). The AST guard independently fails a
  real call even if a policy comment shares its line.
- `test_no_risk_spctl_read_in_analysis` — explicit analysis-only check
  so the round-4 requirement is auditable by name. Current
  `RISK_SPCTL` mentions in `analysis/*.py` are 4 prose quarantine notes
  (`compute_rankings.py:469`, `sensitivity_analysis.py:27,491`,
  `suffolk_case_study.py:413`); zero reads.

### 2. Combined-flood convention: Suffolk #33 of 3,144, everywhere
- Extended `test_combined_flood_convention_string_consistent`: the
  losing form `#33 of 3,232` (incl. uncomma'd/slash variants, line-wrap
  tolerant) is now banned on README.md, `content/*.md`, `analysis/*.md`,
  **and `docs/*.md`** (docs added this session). Verified by grep: zero
  occurrences on all four surface groups. The canonical `#33 of 3,144`
  is required verbatim in README.md, `analysis/sensitivity_findings.md`,
  `analysis/suffolk_case_study.md`, and **each of the four content
  drafts** (pinned by filename; content presence added this session).
- New `test_combined_flood_rank_33_of_3144_in_analysis_json`: rank 33 /
  denominator 3,144 pinned in `analysis/sensitivity.json`
  (`views.flood_eal_fema_consistent`, `flood_scope`, and
  `suffolk.ranks_by_view`) and in `analysis/suffolk.json` (both
  `publishable_rounded` and `audit_raw_values` flood_focus). That 33 is
  the *correct* rank continues to be recomputed from the raw CSV in
  `test_sensitivity_json_if_present` (rank over the 3,144 scored
  counties; complete-case #21 of 588 also recomputed).

### 3. Exact FEMA attribution presence
Pre-existing: every chart-generating script (discovered by `savefig`,
four known scripts pinned) must carry the exact attribution fragments.
Added `test_exact_attribution_in_readme_methodology_content`: the full
two-sentence non-endorsement phrase, verbatim (whitespace-normalized),
in README.md, `docs/methodology.md`, and each of the four content
drafts. All six surfaces pass. Placement within a draft (body vs.
checklist section) is not asserted — that remains a human/red-team
check; this guard proves the exact wording exists on each surface.

### 4. No `*[slot:` placeholders in `content/`
Added `test_no_slot_placeholders_anywhere_in_content`: absolute ban on
`[slot:` (case-insensitive, incl. the `*[slot:` italic form) in every
file under `content/`, with no checklist/build-notes exemption. Zero
occurrences. The broader pre-existing publishable-text placeholder
guard (`[slot`, "to be added/completed/confirmed", `[link`, TODO/TBD,
placeholder, lorem; checklist sections and `- [ ]` lines excluded)
remains in force unchanged — and is the one failing test (below).

### 5. Round-3 suite intact
All 33 round-3 tests retained unweakened (exact Suffolk pins,
full-population component cross-validation 245,632 cells, geometry
patch 3,232/3,232, analysis-JSON headline recomputation, etc.).
41 total = 33 round-3 + 3 pre-existing round-4 + 5 added this session.

## Failure attribution (1 failure — in-flight parallel work)

`test_no_placeholders_in_content_publishable_text` fails on exactly one
line:

- `content/storymaps_outline.md:75` (Scene 9 visual):
  `[link/embed to be added at publish time — user approval required; no URL is invented in this outline]`

Evidence this is in-flight parallel work, not a test defect: the full
suite passed 36/36 at session start; the file's mtime is
2026-12-23 18:59:55 UTC, during this session and after that baseline;
the same bracket note also exists at line 97 inside the internal
checklist, where the guard correctly exempts it. The note is honest
(no invented URL), but it sits in publishable scene text, so the guard
is right to flag it. Fix belongs to the content owner: move the bracket
to the checklist (where its twin already lives) or reword the Visual
line. If the content agent has already finished, this graduates from
"in-flight" to a real remaining placeholder defect — either way the
test should not be weakened. Re-run at end of session (below) still
showed the line present and the file unmodified since 18:59:55 UTC.

No other failures. In particular, no failure is attributable to the 5
new tests: every surface they guard (fillna literals, RISK_SPCTL reads,
#33/3,144 in JSON + README + sensitivity findings + all content drafts,
losing form absent incl. docs/, exact attribution on six surfaces,
`[slot:` absent) already satisfies the correct end state.

## Remaining gaps (not covered by this suite)

1. **Browser/visual QA** still absent (unchanged from round 3): app
   rendering, territory insets, hatched NA, mobile; chart PNGs not
   pixel-checked. Grep guards prove strings, not pixels.
2. **Attribution/claim placement** inside drafts (body vs. checklist)
   and on chart images themselves is not asserted; only source-text
   presence is.
3. **Content/docs numeric claims** beyond the combined-flood string
   (denominators, splits, rounding) remain human/red-team verified;
   only analysis JSON headlines are recomputed.
4. The storymaps placeholder above must be resolved by the content
   owner before the suite can go fully green.

---

## Correction addendum — combined-flood EAL estimand flip (B5, tests)

Binding convention (`review/methodology_round4.md` §0–1): Suffolk
combined flood is **#33 of 3,232** (EAL estimand, all records; coastal
EAL published for 88 territories / 588 records total — they lack
SOVI/RESL/RISK_SCORE only); national combined flood **$66.3B/yr =
43.1%** of all-record EAL. Independently recomputed from
`data/NRI_Table_Counties.csv` before editing: 3,232 rows; 88 unscored,
all 88 with published `IFLD_EALT` + `CFLD_EALT`, 0/88 with
`SOVI_SCORE`; Suffolk combined $218,661,442 ranks #33 over all 3,232
(and #33 over the 3,144 scored); combined total $66.27B = 43.10% of
all-record EAL. Only `tests/test_atlas.py` and this report were touched;
no other test was weakened (41 → 42 tests: 1 added, 3 flipped/extended).

### What changed in `tests/test_atlas.py`

1. **Convention guard flipped**
   (`test_combined_flood_convention_string_consistent`): canonical
   `#33 of 3,232` now required verbatim in README.md,
   `analysis/sensitivity_findings.md`, `analysis/suffolk_case_study.md`,
   and each of the four content drafts. `#33 of 3,144` is allowed
   **only** in clearly labelled robustness context — pragmatic rule,
   documented in the test docstring: banned outright in `content/`
   drafts; on README / `analysis/*.md` / `docs/*.md` each occurrence
   must sit under a heading containing "robustness" or carry an
   explicit robustness / scored-universe-check / alternative-universe
   label within 260 chars before or 160 chars after it (a bare nearby
   "sensitivity" mention, e.g. the complete-case check, does not
   qualify). Uncomma'd/slash variants and line-wrapped forms are
   caught. This correctly permits e.g. the labelled robustness line in
   `docs/methodology.md` ("robustness check (Suffolk also #33 of 3,144
   scored counties; …)").
2. **False-rationale ban added**
   (`test_no_false_territory_coastal_unknown_or_flood_lower_bound`):
   on README, `content/`, `analysis/*.md`, `docs/` — bans
   coastal(-flood) EAL/component … "unknown", combined-flood …
   "unknown", "flood loss is unknown", flood/coastal "lower bound"
   sentences, and "at least $66.3…" / "at least 43.1%" flood-total
   phrasing. Explicitly negated corrections ("not unknown", "false
   claim", "not a lower bound" — the last occurs in the flipped
   `docs/methodology.md` and initially false-positived before the
   negation strip was added), a general "unknown ≠ zero" principle
   with no coastal/flood subject, and non-flood lower bounds (the
   co-occurrence counts in `eal_decomposition.md`) remain allowed.
   `review/` and `tests/` history are excluded (they quote the
   rejected forms legitimately).
3. **JSON denominators pinned to 3,232**
   (`test_combined_flood_rank_33_of_3232_in_analysis_json`, renamed):
   rank 33 / denominator 3,232 in `analysis/sensitivity.json`
   (combined-flood view, `flood_scope`, `suffolk.ranks_by_view`) and
   `analysis/suffolk.json` (both `publishable_rounded` and
   `audit_raw_values` flood_focus). The combined-flood view is located
   by its historical key `flood_eal_fema_consistent`, or — if the
   correction renames it — the unique non-complete-case flood key;
   ambiguity fails loudly.
4. **Recomputation flipped, not weakened**
   (`test_sensitivity_json_if_present`): Suffolk combined-flood rank
   is now recomputed over **all 3,232 records** (inland everywhere +
   coastal where published; 2,644 coastal "Not Applicable" contribute
   no coastal component) and asserted to be 33, matching the JSON
   view's `n`/rank/value. Complete-case #21 of 588 unchanged.

### Result

Timeline, honestly: the first full run after the flip was **42 tests:
40 passed, 2 failed** — both failures were the same two not-yet-flipped
in-flight surfaces (`analysis/eal_decomposition.md:67` and
`analysis/national_findings.md:22` still carrying unlabelled
"#33 of 3,144", the former also "their coastal component is unknown"
with scored-universe $65.9B/43.9% beside it; mtimes 19:01/18:05 UTC
versus 19:10–19:12 UTC for the flipped README/content/docs/JSON).
Every already-flipped surface passed the new guards, and the earlier
storymaps placeholder failure above was gone.

Those surfaces then landed during this session
(`eal_decomposition.md`/`.json` 19:14 UTC, `national_findings.md`
19:15 UTC). The decomposition JSON also renamed its flood keys to the
corrected schema (`both_observed_subset_ifld_plus_cfld_usd` for the
n=588 subset sum; new `national_combined_flood_eal_usd_per_year`,
`national_combined_share_of_national_eal_pct`,
`suffolk_combined_rank_of_3232`), which briefly errored
`test_decomposition_headlines` with a `KeyError`. That test was
updated to the corrected schema and strengthened, not weakened: it
now pins n=3,232 / coastal-published 588 / territory-no-score 88, the
both-observed subset sum, the national combined total and its 43.1%
share recomputed from the CSV, and Suffolk rank 33 of 3,232.

**Final full run: 42 tests ran, 42 passed, 0 failed, 0 skipped**
(`python3 tests/test_atlas.py -v`, ~14 s, `OK`). No remaining
in-flight failures and no real defects found by this suite at the
final snapshot; the labelled robustness occurrence of "#33 of 3,144"
in `docs/methodology.md` passes by design. This is a frozen-snapshot
result: surfaces still being edited by parallel agents after the
final run are not covered until re-run.
