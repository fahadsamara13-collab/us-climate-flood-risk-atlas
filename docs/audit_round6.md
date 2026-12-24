# Docs Audit — Round 6

Audited 2026-12-23 against the round-5 state in `STATUS.md` (its
"State" paragraph, "Round 5" section, and "Verified headline numbers";
the older round-4 history and the stale "Next highest-value steps
(round 5)" block in `STATUS.md` were treated as history, not as the
current benchmark). Files audited, read-only: `docs/publish_checklist.md`,
`docs/methodology.md`, `README.md`. This audit edited none of them.

## Verdict: NOT CLEAN — exact fixes required below

No headline number in any of the three files contradicts `STATUS.md`
round 5, and none claims the project is published or publishable.
The defects are stale status: `README.md` and `docs/publish_checklist.md`
still describe the pre-round-5 world (round 4 verdict, 42/42 tests,
round-5 spot-check and three app bugs still pending), when round 5 has
already happened. `docs/methodology.md` is numerically clean but has
one statement contradicted by `STATUS.md` and one omission of the
round-5 rounding fix. All fixes are text updates; no number changes.

Round-5 benchmark facts the fixes must reflect (`STATUS.md`):
Red Team round 5 = **REJECT narrowly**, 3/8 conditions closed
(1, 2, 5), no fatal defects, all headline numbers independently
recomputed correct; majors R5-1 (real-browser visual QA still zero,
jsdom only — still open) and R5-2 (double-rounding: 2,817/57,314
scores +0.1 via a 2dp intermediate — fixed same run: full-precision
score storage, single half-up rounding in app/charts/hero, tornado
74.7 and RESL 94.1 everywhere, 0/57,314 mismatches, regression tests
added, **45/45 OK** manager-verified); territory inset callout
boxes/labels PR/VI/GU/MP/AS visible in-frame (jsdom-verified,
`tests/visual_qa_round5.md`, 3,232 paths, 0 console errors); pre-load
switching guarded/queued; remaining before publishing: real-browser
desktop + ~390px QA, Red Team re-spot-check of the R5-2 fix on a
frozen snapshot, and user decisions (drafts, licence, raw-CSV
inclusion, per-platform publish approval). Nothing published.

## 1. `README.md` — stale (fix required)

Correct and unchanged: every headline number (3,232 / 3,144 / 88 /
18 hazards; $66.3B/yr = 43.1% of $154B/yr; Suffolk 97.3, #85 of
3,144, "Relatively High", $321M, $193M inland 60.3% #40 of 3,232,
$25.3M coastal #4 of 588 / score 98.6, $219M combined 68.2%
#33 of 3,232, hurricane $42.7M #74 of 2,485, $210 vs $564 median,
SOVI 21.6, RESL 94.1, 17 "Very High"), the estimand-A combined-flood
convention, and "not published / not claimed publishable".

Fixes:

1. **Status box, lines 20–34 — replace the round-4 narrative.**
   It currently says the round-4 verdict stands un-re-verified,
   tests pass 42/42, and a "Red Team round-5 spot-check" is pending.
   All three are superseded. Replacement must state: round 5
   rejected narrowly (3/8 closed: 1, 2, 5; no fatal defects;
   headline numbers independently recomputed correct); R5-2
   double-rounding fixed same run (full-precision storage, single
   half-up rounding, 0/57,314 mismatches, tests 45/45); R5-1
   real-browser QA still open; still pending are the Red Team
   re-spot-check of the R5-2 fix and real-browser QA; still not
   published and not claimed publishable.
2. **Maps/app bullet, lines 143–147 — update the QA reference.**
   "A first jsdom-based visual QA … (`tests/visual_qa_round4.md`)"
   is no longer the latest evidence. Change to cite
   `tests/visual_qa_round5.md` (territory inset callouts/labels
   PR/VI/GU/MP/AS visible in-frame, 3,232 paths, 0 console errors,
   pre-load switching guarded/queued, RESL 94.1), keeping
   "real-browser visual QA … still outstanding" — that part is
   still true.
3. **Adversarial-review bullet, lines 148–154 — counts and latest
   file are wrong.** "four Red Team rounds" → five;
   "latest: `review/methodology_round4.md`" → latest is
   `review/methodology_round5.md` (round 4 set the combined-flood
   convention; round 5 is the scholarly defence). Add
   `review/red_team_round5.md` as the latest verdict.
4. **"Status and roadmap", lines 277–303 — rewrite to round 5.**
   Lines 277–290 repeat the round-4 verdict, 42/42, and "None of
   that closes a condition … until the Red Team verifies it" —
   superseded by the round-5 verdict above. Roadmap item 1
   (lines 294–296) must change from "Red Team round-5 spot-check"
   to "Red Team re-spot-check of the R5-2 double-rounding fix on a
   frozen snapshot". Roadmap item 2 (lines 297–300) must drop
   "fix the minor issues already logged (inset visibility, a
   resilience-score display rounding difference, and a pre-load
   legend state)" — all three were fixed in round 5; the item is
   now only to verify them (and desktop/mobile layout) in a real
   browser. Item 3 (owner decisions) should also name raw-CSV
   inclusion, per `STATUS.md`.
5. **Minor, optional:** repository-structure line 208 describes
   `docs/` as "Methodology and data dictionary" — it now also
   holds `publish_checklist.md` (and this audit). Update the
   comment for completeness; not a truthfulness defect.

## 2. `docs/publish_checklist.md` — stale gates (fix required)

Correct and unchanged: "NOTHING IS PUBLISHED" framing, approval
gating, data facts in §1 (3,232 / 3,144 / 88 / 18 hazards, estimand-A
figures in Gate 3), licence = no decision (§6), raw-CSV decision
open (Gate 6), per-platform approval (Gate 7), sequence, chart
matrix (all nine named PNGs exist in `assets/charts/`), rollback
plan. Account names in §1 are not stated in `STATUS.md` and were
not verified by this audit.

Fixes:

1. **Gate 2, lines 47–52 — rename and re-scope.** "Gate 2 — Red
   Team round 5 pass" describes a review that has already run and
   rejected narrowly. Change to "Gate 2 — Red Team re-spot-check
   pass": on the frozen snapshot, verify the R5-2 double-rounding
   fix (full-precision storage, single half-up rounding,
   0/57,314 mismatches, tornado 74.7 / RESL 94.1) and re-score the
   acceptance conditions from the round-5 baseline (reject
   narrowly, 3/8 closed — 1, 2, 5 — no fatal defects, R5-1 and
   R5-2 the two majors). Keep the "no fatal or major objection
   open" rule verbatim.
2. **Gate 3, line 54 — test count.** "(42/42 at last manager run)"
   → "(45/45 at last manager run, including the R5-2
   double-rounding regression tests)".
3. **Gate 4, lines 61–68 — evidence reference and bug list.**
   `tests/visual_qa_round4.md` → `tests/visual_qa_round5.md` as
   the latest jsdom evidence. Territory-inset visibility, the
   pre-load metric-click state, and RESL 94.0-vs-94.1 are no
   longer "known minor bugs … must be fixed": they were fixed in
   round 5 (inset callouts visible in-frame, pre-load switching
   guarded/queued, RESL 94.1 everywhere). Reword Gate 4 to require
   *verifying* those fixes plus desktop/~390px layout in the
   managed real browser; the gate itself (real-browser QA, R5-1)
   remains open and correctly blocking.
4. **§8 final reminder, lines 308–311 — match Gate 2.** "requires
   a Red Team round-5 pass" → "requires a Red Team re-spot-check
   pass on the R5-2 fix". The rest of §8 is accurate.
5. **Minor:** §3 Step 1.3 (line 103) quotes the README status as
   "not published / reject yet", which is not verbatim README
   wording. After fix 1 in §1 above, quote the new README status
   line exactly or drop the quotation marks.

## 3. `docs/methodology.md` — numerically clean, two fixes

Clean against `STATUS.md`: historical-baseline framing, EAL
component split and $13.7M fatality-equivalent, SOVI 21.6 / RESL
94.1, score/rating/denominator rules (composite n=3,144, coastal
score n=500, coastal EAL #4 of 588, score 98.6 #8 of 500),
`RISK_SPCTL` quarantine, estimand-A combined-flood convention
($66.3B/yr, 43.1%, median share 42.1%, Suffolk #33 of 3,232),
territory-county treatment, limitations, reproducibility and
attribution. The buildings-only $192M (line 228) is correctly
labelled and does not contradict the $193M total.

Fixes:

1. **§2, lines 118–120 — contradicted by `STATUS.md`.** "Static
   charts do not yet all show the split, so this paragraph remains
   a requirement for chart regeneration, not a description of
   every existing graphic." `STATUS.md` (round 4, carried into
   round 5) records component splits on all 9 PNGs. Replace with
   a statement that the nine publication PNGs carry the
   buildings / population-equivalence / agriculture split (with
   denominators and exact FEMA attribution), keeping the
   requirement sentence for any future graphic.
2. **§9 rounding rule, lines 511–517 — omission of the R5-2 fix.**
   The binding rule states display precision but not the
   implementation rule round 5 established. Add: scores are
   stored at full precision and rounded exactly once, half-up,
   at display (app, charts, hero maps); rounding via a 2dp
   intermediate is prohibited (it shifted 2,817/57,314 displayed
   scores by +0.1; post-fix 0/57,314 mismatches; Suffolk tornado
   74.7 and RESL 94.1 are the regression examples). Also note
   full-precision storage in the `build_county_dataset.py` row of
   the §9 script inventory (line 497).
3. **Unresolved cross-document tension (not settled by
   `STATUS.md`, verify before publishing):** §3, lines 148–149,
   says "some static rankings/charts do not yet pair a normalized
   view — a known open item", while `README.md` line 72 claims
   "Every absolute-EAL ranking is paired with EAL per capita".
   One of the two must be qualified once the surfaces are checked;
   this audit cannot determine which from `STATUS.md` alone.
4. **Optional:** §8 (lines 427–429) could note the round-5 app
   territory inset callout boxes/labels and
   `tests/visual_qa_round5.md`; current text is not false.

## Summary

| File | Verdict | Required fixes |
|---|---|---|
| `README.md` | Stale status, numbers clean | Status box, QA reference, review counts/latest, roadmap (§1.1–1.4) |
| `docs/publish_checklist.md` | Stale gates, structure clean | Gate 2 re-scope, Gate 3 count, Gate 4 evidence/bugs, §8 wording (§2.1–2.4) |
| `docs/methodology.md` | Numbers clean | Static-chart split statement, rounding implementation rule (§3.1–3.2); one cross-doc tension to resolve (§3.3) |

No fix above changes a headline number, and none may soften the
shared position of all three files, which matches `STATUS.md`:
very close to publishable, **not published**, Red Team round 5
reject-narrowly standing until the R5-2 re-spot-check and
real-browser QA (R5-1) pass and the user approves per platform.
