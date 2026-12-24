# QA Report, Round 5 — R5-2 double-rounding regression test

**Date:** 2026-12-23. **Scope:** Agent D2 — regression test for red-team
objection R5-2 (`review/red_team_round5.md`) only. Files touched:
`tests/test_atlas.py` (edited) and this report (created). No pipeline,
app, chart, or data files were edited by this agent; the pipeline fix
was made by a parallel agent and landed while this work was in flight.

## The defect (R5-2)

`data/processed/counties.json` stored every score pre-rounded to 2 dp.
The app's half-up `fmtScore` and the charts' `score_str` then rounded
that intermediate value half-up to 1 dp for display — rounding twice.
2,817 of 57,314 displayed scores (22 score fields × counties) sat one
tenth above direct half-up rounding from the raw CSV. Checkable case:
Suffolk County tornado, raw `TRND_RISKS` 74.745547073791357 → stored
74.75 → displayed **74.8**, vs **74.7** direct (and in the case study).
The pre-existing 42 tests could not catch it: their score tolerance was
half a 2-dp unit (0.005), i.e. exactly the pre-rounding error.

## Tests added (`TestRound5NoDoubleRounding`, 3 tests; suite 42 → 45)

All three iterate the full population — 4 overall score fields
(`riskScore`, `ealScore`, `soviScore`, `reslScore`) + 18 hazard scores,
57,314 populated values (pinned), 13,790 nulls (CSV blank ⇔ JSON null).
Display rounding is simulated with `Decimal` `ROUND_HALF_UP` to 1 dp:
from the raw CSV *string* (exact source text, no float detour) vs from
the stored JSON number (via `repr`, what was written to the file).

1. `test_stored_scores_retain_at_least_4dp_precision` — every stored
   score within half a 4-dp unit (0.00005) of the raw CSV value, plus a
   population check that not every value sits on the 2-dp grid.
2. `test_display_rounding_stored_scores_matches_direct_from_csv` — the
   R5-2 acceptance test: half-up(stored, 1 dp) == half-up(raw CSV,
   1 dp) for **every** score. Round once, from source.
3. `test_suffolk_tornado_and_resl_display_pinned` — raw CSV text pinned
   (`TRND_RISKS` 74.745547073791357, `RESL_SCORE` 94.052162849872772),
   stored values within 4-dp tolerance and ≠ 74.75, display **74.7**
   and **94.1** via both routes.

Supporting tightening in the same file (no existing test weakened):

- `SCORE_TOL` 0.005 → 0.00005 (+1e-9): every pre-existing score
  cross-validation now asserts ≥ 4-dp storage instead of tolerating
  the 2-dp pre-rounding.
- The two Suffolk pins `riskScore == 97.33` (the 2-dp value, i.e. the
  defect itself) replaced by pinning to the raw value 97.328244274809165
  within the tightened tolerance, plus `!= 97.33`.

## Evidence: the tests would have caught R5-2

Run against the pre-fix dataset (counties.json generated
2026-12-23T20:09:02Z, all scores on the 2-dp grid), all 3 new tests
failed, reproducing the red team's numbers exactly:

- Display test: **2,817 of 57,314** displayed scores differ from direct
  half-up rounding (first: 01003 `hrcn.score` raw 99.249061326658321,
  stored 99.25, direct 99.2, displayed 99.3).
- Precision test: **55,552 of 57,314** stored scores deviate from raw
  by more than half a 4-dp unit; worst 01021 `ealScore` raw
  53.125000000000000 stored 53.13 (off by 0.005000).
- Suffolk pin: tornado stored 74.75, off raw by 0.004453.
- Full suite at that point: 45 tests, failures confined to score
  precision (the 3 new tests plus pre-existing score cross-validations
  under the tightened tolerance) — i.e. red solely because the fix had
  not landed, as expected.

## Finding: exactly 4 dp is not sufficient

R5-2's acceptance text says "≥4 dp or full precision" *and* requires
the display-equality test. Those are not equivalent in this dataset:
storing at exactly 4 dp still double-rounds **7 values** whose raw
value sits just below an x.x5 boundary, because 4-dp rounding pushes
them onto the boundary (verified by recomputation over all 57,314
values; 5 dp and 6 dp both give 0 mismatches):

| FIPS | Field | Raw | At 4 dp | Direct display |
|---|---|---|---|---|
| 01077 | HWAV_RISKS | 84.649967886962102 | 84.6500 | 84.6 (4-dp route: 84.7) |
| 13019 | HRCN_RISKS | 86.649979140592407 | 86.6500 | 86.6 |
| 20035 | WNTW_RISKS | 66.549968173138126 | 66.5500 | 66.5 |
| 21001 | HWAV_RISKS | 34.649967886962109 | 34.6500 | 34.6 |
| 28125 | ISTM_RISKS | 50.149950016661116 | 50.1500 | 50.1 |
| 36009 | ISTM_RISKS | 50.049983338887039 | 50.0500 | 50.0 |
| 48275 | WNTW_RISKS | 16.549968173138129 | 16.5500 | 16.5 |

The display-equality test is therefore coded as the binding acceptance
test; a future "optimisation" to exactly 4 dp will fail it, correctly.
Recommendation: keep full precision (as landed) or ≥ 6 dp; do not
truncate to 4 dp.

## Result after the parallel fix landed

The parallel agent's fix landed during this run: `counties.json`
regenerated (2026-12-23 20:15:52 UTC) with full-precision scores
(Suffolk tornado stored 74.74554707379136, RESL 94.05216284987277,
riskScore 97.32824427480917). Re-run:

```
$ python3 tests/test_atlas.py -v
[qa] R5-2 precision: 57,314 scores within 5.0001e-05 of raw CSV
     (13,790 null), 56,007 off the 2-dp grid, worst diff 0.00e+00
[qa] R5-2 display: half-up(stored, 1dp) == half-up(raw CSV, 1dp)
     for all 57,314 scores
[qa] R5-2 Suffolk pins: tornado stored=74.74554707379136 -> 74.7,
     RESL stored=94.05216284987277 -> 94.1
Ran 45 tests in 13.361s
OK
```

**Final suite: 45/45 passing, exit 0** (42 pre-existing, none weakened
— score tolerances tightened 100× — plus 3 new R5-2 tests).

## Residual / out of scope for this agent

- This test proves the *stored dataset* display-rounds correctly. It
  does not render the app or charts; that the app's `fmtScore` and
  `make_charts.py:score_str` / `make_hero_maps.py` actually implement
  half-up on the now-full-precision values, and that regenerated
  charts read Suffolk tornado 74.7, remains for the pipeline agent /
  R5-1 real-browser QA to evidence.
- R5-1 (real-browser visual QA), R5-3 (status refresh), R5-4, R5-5 are
  untouched by this task.
