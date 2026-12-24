# Methodology Round 6 — Rounding Repair and the Real-Browser Evidence Gap

**Project:** U.S. Climate & Flood Risk Atlas
**Agent / scope:** methodology-repair (scholarly) agent, round 6. This file
only; no other surface was edited. This note addresses the two remaining
major objections from `review/red_team_round5.md` — R5-1 (no real-browser
visual QA) and R5-2 (systematic double rounding of scores) — in light of
`STATUS.md` (hourly manager run #5) and `review/methodology_round5.md`.
It authorizes no external publishing. Explicit user approval in the main
chat remains the gate, and no claim passes while a fatal or major
objection is open.
**Citation discipline:** every external source cited below was checked by
web search in this round; URLs are reproduced verbatim from search
results. Project-internal numbers are taken from the three files named
above and are stated as claims the Red Team can falsify by recomputation
or inspection — a manager-reported fix is not independent closure.

---

## 0. Verdict in one paragraph

The two majors are of different epistemic kinds, and conflating them is
how projects like this fail review. R5-2 (rounding) is a *numerical
correctness* defect with a complete, decidable repair: `STATUS.md`
reports it fixed in the same run (full-precision score storage, single
half-up rounding in app/charts/hero maps, Suffolk tornado 74.7 and RESL
94.1 on every surface, 0 of 57,314 mismatches, regression tests added,
suite 45/45 manager-verified). That repair is methodologically sound in
design (§1), but it is **closable, not closed**, until an independent
re-spot-check re-runs the exhaustive test on the re-frozen snapshot.
R5-1 (real-browser QA) is an *evidence-class* defect: no amount of
correct arithmetic, code inspection, or jsdom execution can substitute
for seeing the flagship surface rendered, because the tool used so far
does not perform layout or rendering at all (§2). It remains **open and
publish-blocking**. The honest round-6 position is therefore: one major
repaired pending independent verification, one major conceded in full,
plus the round-5 minors (R5-3 status refresh, R5-4 peer-table split
pointer, R5-5 accessibility residual acceptance) still to discharge.

## 1. R5-2 — Double rounding: formal defect, correct repair, one caveat

### 1.1 Why the round-5 pipeline was wrong, formally

Let R₁ be rounding to one decimal place (the display precision for
percentile scores) and R₂ rounding to two decimal places (the precision
at which `scripts/build_county_dataset.py` formerly stored scores in the
app dataset). The published value was R₁(R₂(x)); the stated rule
("percentiles to 0.1", ranks "ordered by unrounded values") requires
R₁(x). These differ whenever x lies in the half-open interval just below
a one-decimal tie point: for Suffolk tornado, raw `TRND_RISKS` =
74.7455… satisfies R₁(x) = 74.7 (since x < 74.75) but R₂(x) = 74.75,
an exact tie at one decimal, which the half-up display rule then pushed
to 74.8. The intermediate rounding *manufactured* a tie that did not
exist in the source, and the tie-break then resolved it upward. This is
why the error is systematic rather than random: the Red Team recomputed
2,817 of 57,314 score values (22 score fields × counties; ≈4.9%)
displaying exactly +0.1 versus direct rounding, never −0.1. A one-sided
error affecting one value in twenty, including a value an employer can
cross-check against the case study in seconds (chart/app 74.8 vs
`analysis/suffolk_case_study.md` 74.7), is correctly classed major
despite its small magnitude: it breaks the project's core promise that
every displayed digit is a faithful function of the pinned source.

The governing metrological principle is unambiguous and was verified
this round from NIST's official guidance: "Do not round any quantities
used within the calculation. Only round the final calculated quantity"
(NIST, *Unit Conversion*, metric/SI guidance page). Rounding is a
presentation-boundary operation; any rounding applied to an intermediate
representation that later feeds a further rounding is a defect by
construction, regardless of how carefully each step is implemented.
Note the subtlety the round-5 code comments missed: the former
`fmtScore` was verified correct *against the dataset*, but the dataset
was itself a rounded artefact. Correctness must be asserted against the
source of truth (the pinned CSV), not against an intermediate — the
classic test-oracle error of validating a pipeline against its own
output.

### 1.2 Why the reported repair is the right repair

Per `STATUS.md`, the fix stores scores at full precision, rounds exactly
once (half-up) at display in app, charts, and hero maps, regenerates
the affected artefacts, and adds regression tests, with 0/57,314
mismatches against direct rounding from the CSV and suite 45/45. Each
element maps to a methodological requirement:

1. **Full-precision storage** removes the intermediate rounding
   entirely rather than mitigating it with guard digits. Guard digits
   (carrying extra precision through intermediate steps) are the
   standard remedy when intermediates must be stored; storing the
   source value itself is strictly stronger and is feasible here
   because the dataset is small.
2. **Single rounding at the presentation boundary** implements the NIST
   rule literally: one rounding operation, applied to the source value,
   at the moment of display, identically in every renderer (app,
   `make_charts.py`, hero maps). Cross-surface agreement is then a
   theorem of the architecture, not a coincidence to be re-checked by
   eye — provided all renderers genuinely share the rule, which is
   what the re-spot-check must grep and test, not assume.
3. **Exhaustive, not sampled, regression test.** The score universe is
   finite and small (57,314 values). Asserting *every* displayed score
   equals direct rounding from the CSV converts the claim from
   statistical ("we spot-checked") to decidable ("the test enumerates
   the universe"). This is the correct standard whenever enumeration is
   cheap, and it is precisely the guard whose absence let R5-2 ship
   under a green 42-test suite. The two sentinel values — tornado 74.7
   (the former double-rounding victim) and RESL 94.1 (the former
   float-`toFixed` victim, raw 94.052) — must appear as named cases so
   a future failure message identifies the historical defect.
4. **Decimal, not binary-float, rounding from source.** Display
   rounding must be computed on the decimal source value (e.g. Python
   `Decimal` with an explicit rounding mode, and an equivalent
   decimal-string implementation in JavaScript), because binary
   floating point cannot represent most decimal ties exactly and
   language-default formatters (`toFixed`, `round`) embed their own
   tie rules. The RESL 94.0/94.1 incident in round 4 was exactly this
   failure mode. The re-spot-check should confirm the JS implementation
   operates on the full-precision stored value with the declared mode,
   not on a binary approximation of a decimal tie.

### 1.3 The one caveat: half-up is a declared convention, not a metrology default

Honesty requires flagging what the repair does *not* establish. The
project's tie rule is round-half-up. That is a legitimate, widely
understood presentation convention for non-negative percentile scores,
and — critically — it affects only exact ties at the display precision
(x.x5000…), which neither sentinel value is (74.7455… and 94.052 are
both decided before the tie rule is ever consulted). But half-up is not
the default of measurement science: ties-to-even is the convention
designed to avoid systematic upward bias across many exact ties, and
secondary summaries of ASTM E29 / ISO 80000-1 rounding practice found
this round describe ties-to-even as those standards' rule (the search
results were not fully consistent with each other, and the standards'
primary texts were not read this round, so no clause-level claim is
asserted here). Two consequences:

- The atlas must **declare** its rule as a presentation convention
  ("scores rounded once, half-up, from full-precision source values")
  wherever rounding is documented, and must not claim ASTM/ISO
  conformance for it unless the rule is changed to match.
- Either rule is defensible if declared and applied uniformly; what is
  not defensible is an undeclared rule, or different rules in different
  renderers. If the project prefers standards alignment over
  schoolbook familiarity, switching the single rounding function to
  ties-to-even and regenerating is a small, fully testable change —
  the exhaustive test's oracle changes, nothing else does. That choice
  belongs to the manager/user; methodology requires only that it be
  explicit, singular, and tested. The Red Team should also enumerate
  how many of the 57,314 values are exact display-precision ties, so
  the practical stakes of the choice are known rather than speculated
  about. (If the count is zero, the debate is purely documentary.)

### 1.4 Acceptance condition for R5-2 closure

R5-2 closes when, on the re-frozen snapshot, an independent checker
confirms: (i) no intermediate score rounding anywhere in the pipeline
(grep for rounding calls on stored score fields outside the single
display function per renderer); (ii) the exhaustive test passes —
every one of 57,314 displayed scores equals direct single rounding
from `data/NRI_Table_Counties.csv` under the declared tie rule;
(iii) tornado reads 74.7 and RESL 94.1 on app, chart, and case study;
(iv) suite green at its successor count (45/45 as reported, or the
count current at freeze). Until then the correct status is "fixed,
pending independent verification" — `STATUS.md` already states it this
way, and no surface may upgrade it to "verified" on the manager's word
alone. That restraint is not bureaucracy; round 5's regression shipped
under exactly such an assurance.

## 2. R5-1 — Real-browser QA: why jsdom evidence cannot close it, and what can

### 2.1 The evidence-class argument

The atlas makes three distinct kinds of claim: numerical (digits match
the pinned source), structural (the DOM contains 3,232 county paths,
3,144 coloured + 88 hatched, controls behave), and rendered (a human
opening the app sees legible inset callouts, a non-overlapping legend,
a readable Suffolk card, at desktop and ~390 px widths). The first two
are now well evidenced. The third has, as the Red Team states, zero
real-browser evidence: the only rendered artefacts are round-4/5 jsdom
executions with rasterised SVG.

This is not a pedantic distinction, because jsdom by design cannot
produce rendered evidence. Its own documentation, verified this round,
states that layout — "the ability to calculate where elements will be
visually laid out as a result of CSS" — is outside its scope, that
layout-dependent properties return zeros, and that even its
pretend-to-be-visual mode "does not do any layout or rendering"
(jsdom project README). A jsdom pass therefore proves the code runs and
the geometry data is complete; it is logically incapable of detecting
the exact failure modes R5-1 names — inset labels (PR/VI/GU/MP/AS)
overlapping each other, clamping off-frame, or colliding with the
legend; the disabled pre-load control state rendering illegibly; the
Suffolk card overflowing at mobile width. Code inspection of the inset
positioning (bounds-derived, minimum size, clamped in-frame) raises
prior confidence but is not observation. In evaluation terms: the
instrument does not measure the construct. No methodology argument,
including this one, closes R5-1; only screenshots from a real browser
engine do. The defence concedes the objection in full and opposes any
publish decision that treats jsdom evidence as visual QA.

### 2.2 What sufficient evidence looks like (WCAG-EM-shaped protocol)

The W3C's *WCAG Evaluation Methodology (WCAG-EM) 2.0*, verified this
round, structures credible evaluation as five steps: define the scope,
explore the target product, select a representative sample, evaluate
the sample, and report the findings. Adapted to this single-page app,
a sufficient R5-1 evidence package is:

1. **Scope, declared in advance:** the frozen snapshot (identifiable
   file set / commit), browser engine and version, operating system,
   and viewports — at minimum a desktop viewport and ~390 px mobile,
   plus a 320 CSS-pixel-wide check. The 320 px figure is not arbitrary:
   WCAG 2.2 Success Criterion 1.4.10 (Reflow, AA) requires content to
   be presentable at 320 CSS pixels width without loss of information
   or two-dimensional scrolling, excepting parts that require
   two-dimensional layout for usage or meaning — maps being the
   canonical example, which covers the choropleth itself but not the
   surrounding controls, legend, and report card (W3C, *WCAG 2.2*,
   SC 1.4.10, verified this round). Testing at 390 px alone would miss
   the standard's actual threshold; testing the map for reflow would
   over-apply it. Both errors are avoidable by stating the scope this
   precisely.
2. **Representative sample of states, not just the landing view:**
   pre-load disabled state; loaded default view; Suffolk selected
   (report card showing RESL 94.1 and tornado 74.7 — doubling as R5-2
   rendered evidence); search used; hazard and metric switched;
   territory inset callouts visible; legend with numbered bins and
   no-data hatch; error/retry state if reachable. Each state at each
   viewport, or an explicit reason a combination is excluded.
3. **Evaluation by human inspection of committed screenshots**, stored
   under `tests/qa_screenshots/` with a short report naming, per
   screenshot, what was checked (inset legibility/overlap, legend
   collision, card overflow, control state, console errors) and the
   verdict. Pixel-diff visual regression against approved baselines is
   a valuable *future* guard once these first screenshots are approved
   as baselines, but it cannot substitute for the first human
   inspection: a diff tool detects change from a baseline, and until a
   human approves a baseline as correct, there is nothing to diff
   against. First-pass QA is acceptance evidence; regression baselines
   are its by-product, in that order.
4. **Report with defects dispositioned:** every defect found is either
   fixed (with re-screenshot of the affected state) or explicitly
   accepted by the user at publish approval — the same disposition the
   Red Team requires for the R5-5 accessibility residual (chart-ramp
   adjacent contrast 1.2–2.4:1; app not colourblind-safe as a
   standalone encoding; no "WCAG compliant" claim, per methodology
   round 5 §7, whose contrast-impossibility argument stands unchanged).
5. **Freeze discipline:** screenshots must depict the exact snapshot
   proposed for publishing. Any app change after the QA pass —
   including a tie-rule switch under §1.3 if it touches the app —
   invalidates the affected screenshots and restarts that part of the
   check. This is the same rule round 5 applied to numeric verification,
   and it is what makes the evidence worth committing.

### 2.3 What this does not require

Proportionality matters for a portfolio project. R5-1 does not require
a multi-browser matrix, assistive-technology user testing, or a formal
WCAG conformance claim — and the project must continue to make no such
claim. One real browser engine, two-to-three viewports, the state
sample above, human-inspected and committed, discharges the major. If
the managed-browser route is unavailable in a given run, the correct
action is to record the blocker and keep the gate closed, not to
downgrade the standard to whatever evidence is at hand. The gate's
value is precisely that it does not move.

## 3. Interaction of the two majors, and the minors

The majors interact at exactly one point, and it is worth exploiting:
the R5-1 screenshot of the Suffolk report card is also the rendered
proof of R5-2's sentinel values (tornado 74.7, RESL 94.1) in the
flagship surface. Sequence the work accordingly — freeze after the
rounding fix, run the exhaustive numeric test, then capture browser QA
on that same frozen snapshot — so one freeze serves both verifications
and neither invalidates the other.

The round-5 minors remain conditions of a clean verdict and must not be
lost behind the majors: **R5-3**, refresh README/`STATUS.md`/publish
checklist so no surface describes landed fixes as pending or
`methodology_round4.md` as the latest methodology response (this file
supersedes round 5 as the latest, without retracting it); **R5-4**, add
the B/P/A split or an explicit pointer to the peer table's EAL columns,
so "every EAL figure split or honestly labelled" is literally true;
**R5-5**, explicit user acceptance of the documented accessibility
residual at publish approval. None requires new analysis; all are the
kind of residual that, left stale, converts an honest limitation into a
false statement — the recurring failure mode of rounds 2–5.

## 4. Acceptance checklist (round 6)

No claim passes with a fatal/major objection open. Each item is to be
verified on the frozen snapshot by recomputation, grep, test execution,
or visual inspection — not by accepting this note or `STATUS.md`.

- [ ] **R5-2:** exhaustive displayed-score test passes on re-frozen
  snapshot (57,314 values, direct single rounding from CSV, declared
  tie rule); no intermediate rounding in pipeline; tornado 74.7 /
  RESL 94.1 on every surface; exact-tie count enumerated; rounding
  rule declared as presentation convention (no unsubstantiated
  standards-conformance claim); suite green at stated count.
- [ ] **R5-1:** real-browser screenshots committed (desktop, ~390 px,
  320 px reflow check for non-map content) covering pre-load, default,
  Suffolk card, search, hazard/metric switch, territory insets,
  legend/hatching; human-inspection report with browser/version/
  viewport/snapshot recorded; defects fixed-and-re-shot or
  user-accepted; screenshots depict the exact publish candidate.
- [ ] **R5-3/R5-4:** status surfaces and checklist current to the
  post-fix state; peer-table split pointer present.
- [ ] **R5-5 + user gate:** explicit user acceptance of accessibility
  residual; user approval in main chat naming each platform, plus
  license and raw-data decisions. Nothing external before it. If
  published with approval, propose stopping the hourly schedule.

Until the first two boxes are ticked with evidence, the correct verdict
remains **reject — narrowly**, for the reason the Red Team gave: the
numbers, estimand, drafts, and charts are publish-grade; what is
missing is independent proof that the rounding pipeline agrees with its
source on the nearest digit, and any proof at all that the flagship app
renders as documented.

## 5. Sources

Verified by web search in this round (2026-12-23); URLs verbatim from
search results. Project-internal claims are from
`review/red_team_round5.md`, `review/methodology_round5.md`, and
`STATUS.md` (run #5), read this round.

- NIST. *Unit Conversion* (metric/SI guidance): multi-step conversion
  and rounding procedure; "Do not round any quantities used within the
  calculation. Only round the final calculated quantity"; NIST SP 811
  Appendix B as the rounding-guidance source.
  <https://www.nist.gov/pml/owm/metric-si/unit-conversion>
- jsdom project. *jsdom* README: pure-JavaScript DOM/HTML
  implementation for Node.js; navigation and layout outside scope;
  layout properties return zeros; pretend-to-be-visual mode does not
  perform layout or rendering. <https://github.com/jsdom/jsdom>
- W3C. *WCAG Evaluation Methodology (WCAG-EM) 2.0*: five-step
  evaluation process — define scope, explore target, select
  representative sample, evaluate sample, report findings.
  <https://www.w3.org/TR/WCAG-EM/>
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2*: SC 1.4.10
  Reflow (AA) — presentable at 320 CSS pixels width without loss or
  two-dimensional scrolling, excepting content requiring
  two-dimensional layout (e.g. maps). <https://www.w3.org/TR/wcag/>
- Rounding-standard background (ASTM E29 / ISO 80000-1 ties-to-even,
  double-rounding prohibition): secondary summaries only this round,
  not mutually consistent in every detail; **no clause-level claim
  asserted** — see §1.3. Primary texts to be read before any
  standards-conformance claim is made in publishable text.
- Prior-round methodology and citations (estimand taxonomy, MAUP,
  GAO-26-107894, OECD/JRC sensitivity, VSL, contrast impossibility)
  stand as documented in `review/methodology_round5.md` and are not
  re-litigated here.

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
