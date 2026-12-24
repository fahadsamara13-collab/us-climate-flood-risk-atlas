# Methodology Round 8 — Status-Surface Consistency (R7-3) and Accessibility/Editorial Residuals (R7-5)

**Project:** U.S. Climate & Flood Risk Atlas
**Scope:** methodology-repair agent, round 8. This file only; no other
surface was edited and nothing is authorized for external publication.
**Inputs read this round:** `STATUS.md`, `review/methodology_round7.md`,
`review/red_team_round7.md`, `docs/methodology.md`, plus the exact stale
lines in `README.md` and `docs/publish_checklist.md` that R7-3 names.
**Citation discipline:** external sources in §5 were verified by web
search in this round (2026-12-24); URLs are reproduced verbatim from the
search results. Project-internal facts are from the files above. No
citation, number, or URL below was invented.

---

## 0. Governing principle: a status claim is a measurement claim

R7-3 and R7-5 look like housekeeping. They are not. A README that says
"R6-3/R6-4 open" after the code and the peer table closed them, and a
checklist that cites a "round-5 state" two rounds later, are false
statements on the exact surfaces a reviewer trusts first — the same
failure class as R7-2's green-suite claim over a red suite, in the
opposite direction (claiming less closure than the evidence supports is
still a false claim, and it invites a reviewer to discount every other
status line). The composite-indicator literature makes the general
point: construction and revision choices must be documented
transparently enough that a third party can reproduce the state of the
work (OECD/JRC handbook, §5). For this atlas that means **one canonical
status block, dated, from which every surface copies** — not four
surfaces each remembering a different round.

The same principle governs R7-5: an accessibility residual that is
documented with computed ratios and a named decision-maker is a
defensible position; the same residual described loosely ("accessible",
"colourblind-safe") is an unsupported claim. Editorial options left
open inside publishable drafts are likewise not neutral — they are
undecided claims. Both need a decision record, not more prose.

---

## 1. R7-3 — Diagnosis

### 1.1 What the evidence actually shows (post-round-7, manager run #7)

Per `review/red_team_round7.md` (independent recomputation and code
inspection) and the same-run fixes recorded in `STATUS.md` line 4:

| Objection | True state | Evidence |
|---|---|---|
| R6-3 analysis half-even formatting | **Closed** | `score_str` (Decimal `ROUND_HALF_UP`) used for every score display in `analysis/compute_rankings.py:154`, `analysis/suffolk_case_study.py:122`, `analysis/eal_decomposition.py:58`; remaining `f"{v:.1f}"` uses format shares/percentages, not FEMA scores; the 4 latent values (EAL_SCORE 56.25/81.25/6.25/31.25 at FIPS 39015/42075/48105/51175) can no longer print 0.1 low. The one acceptance element Red Team round 7 found incomplete — a green suite — was discharged the same run when R7-2 closed (audit files moved to `review/`, guards unweakened, **45/45 manager-verified**). |
| R6-4 peer-table B/P/A split | **Closed** | `analysis/suffolk_case_study.md:86` carries the component-split pointer verbatim; no numbers changed. |
| R7-2 suite red under green claim | **Closed same run** | Audits moved to `review/content_audit_round6.md` + `review/content_audit_round7.md`; tests 45/45. |
| R7-4 app wording/denominators | **Fixed same run** | $13.7M per fatality-equivalent; header EAL denominator 3,232 with B/A/P 70.4/3.1/26.5; case-study split pointer; frozen app SHA-256 `ea374f6bea7eb6c078d6929fe89c6bc4bb4cdb3494b2500c7cacf003459a732e`. Re-verification in a real browser still belongs to R7-1. |
| R7-1 (= R6-1) real-browser QA | **Open, major, publish-blocking** | Managed-browser attempt on the local build refused `http://127.0.0.1:8765/app/index.html` (`invalid_request`, page never loaded); protocol specified in `review/methodology_round7.md` §1. |
| R7-3 status-surface consistency | **Open (this note)** | Surfaces below contradict the table above. |
| R7-5 accessibility + editorial | **Open, documented (this note)** | §3. |

One honest caveat on R6-3: Red Team round 7 noted there is still no
regression test pinning the analysis formatter itself. That is a
hardening gap, not a reopening — the defect (a score printable 0.1 low)
is gone and the suite is green — but §2.5 recommends the pin so closure
survives future generator edits. Until that pin exists, the permitted
claim is "analysis score formatting routes through the single half-up
formatter (verified by inspection, round 7)", not "guarded by test".

### 1.2 The contradicting lines (exact locations)

1. `README.md:34` — lists "R6-3 analysis score formatting, R6-4
   peer-table component split" among open minors.
2. `README.md:321-323` — roadmap step 2 still instructs closing R6-3,
   R6-4, and R6-2.
3. `README.md:20-40` (status banner) and `README.md:295-310` (Status
   and roadmap) — still framed on the round-6 verdict ("4 of 8
   conditions closed") with no round-7 disposition.
4. `docs/methodology.md:536-541` (§9 rounding rule) — "Known residual
   (R6-3, minor): some `analysis/*.py` generators still format scores
   with Python `f"{v:.1f}"` … routing them through the single half-up
   formatter remains an open fix".
5. `docs/publish_checklist.md:28` — cites "`STATUS.md` (round-5
   state)"; lines 28-34 and Gate 2 (lines ~55-65) still frame the
   baseline as Red Team round 6 and list R6-3/R6-4 among objections to
   verify closed.
6. `STATUS.md:25-28` — "Next highest-value steps (round 5)" still sits
   below the current summary, instructing fixes (insets, RESL display,
   pre-load legend) that were closed in rounds 5-6, undated as history.
7. `STATUS.md:4` itself is current and correct — it is the source the
   other surfaces failed to copy. Note it already names R7-3 as
   remaining; after the §2 edits land, that clause must be deleted or
   R7-3 reopens against STATUS itself.

### 1.3 Why this recurs (root cause)

Each round edits the surface its author owns (code, STATUS) and leaves
derived surfaces (README banner, checklist baseline, methodology §9)
describing the previous round. There is no single status block to copy
and no grep gate that fails when a closed objection is still called
open. §2 fixes the text; §2.6 fixes the process.

---

## 2. R7-3 — Exact textual repairs (apply verbatim; no number changes)

### 2.1 Canonical status block (the single source; date it, copy it)

Insert at the top of `STATUS.md` under the title, and treat every other
surface as a copy of this block. Update the date and the block together
or not at all.

> **Canonical status (2026-12-24, post-round-7): not published, not
> claimed publishable.** Red Team round 7: REJECT, no fatal defects,
> every headline number recomputed correct from the CSV. Closed:
> R5-2 double rounding (0/57,314), R6-3 analysis half-up formatting,
> R6-4 peer-table component split, R7-2 test suite (45/45), R7-4 app
> wording/denominators. Open: **R7-1 real-browser visual QA (major,
> publish-blocking)**, R7-5 documented accessibility residual +
> editorial choices, and the owner's decisions (drafts, licence,
> raw-CSV inclusion, per-platform approval, acceptance of R7-5).
> Nothing has been posted externally.

### 2.2 `README.md` banner (replace lines 20-40 block's stale sentences)

Replace "The internal Red Team round 6 review … 4 of its 8 acceptance
conditions are closed (1, 2, 5, 6) and 4 remain open (3 minor, 4 major,
7 minor, 8 documented)" and the "Minor/documented items also remain
open (R6-3 …, R6-4 …, R6-5 …)" sentence, and the closing "Round-5
state is tracked in `STATUS.md`; the round-6 verdict above supersedes
it", with:

> The internal Red Team round 7 review (`review/red_team_round7.md`)
> verdict was **REJECT — do not publish yet**, with no fatal defects
> and every headline number independently recomputed correct from the
> CSV. Since that verdict, R7-2 (test suite, now **45/45**) and R7-4
> (app wording/denominators) were fixed and manager-verified, joining
> the already-closed R5-2 double-rounding fix (**0/57,314 mismatches**;
> Suffolk tornado 74.7, resilience 94.1), R6-3 (analysis score
> formatting through the single half-up formatter), and R6-4
> (peer-table component-split pointer). The remaining major blocker
> (R7-1, formerly R6-1/R5-1) is unchanged: **real-browser visual QA is
> still zero** — only jsdom checks exist, and the current app build
> has not been seen rendered. Also open: the documented accessibility
> residual and editorial choices (R7-5) and the project owner's
> decisions (drafts, licence, raw-CSV inclusion, per-platform
> approval, acceptance of R7-5). Nothing here has been posted
> externally, and nothing will be without the project owner's
> approval. Current state is tracked in `STATUS.md`.

### 2.3 `README.md` Status and roadmap (replace the round-6 framing and step 2)

Replace the paragraph opening "Red Team round 6 rejected publishing as
not ready yet (**REJECT narrowly: 4 of 8 conditions closed …**)" with
the round-7 equivalent (REJECT; R7-2/R7-4 fixed same run; R6-3/R6-4
closed; R7-1 the open major), keeping the verified-numbers sentences
unchanged. Replace roadmap step 2 ("**Close the round-6 minors** —
R6-3 route …; R6-4 add …; R6-2 refresh …") with:

> 2. **Resolve R7-5** — owner acceptance of the documented
>    accessibility residual (chart-ramp adjacent contrast ~1.2–2.4:1,
>    not colourblind-safe as a standalone encoding; see
>    `docs/methodology.md` §10) and recorded editorial choices
>    (Medium title, GitHub name/description, StoryMaps production
>    notes), before any publish approval.

Renumber nothing else; step 1 (R7-1 browser QA — update its blocker
label from R6-1 to R7-1) and step 3 (owner decisions, update R6-5 →
R7-5) stay.

### 2.4 `docs/methodology.md` §9 (replace the R6-3 residual sentences)

Replace "Known residual (R6-3, minor): some `analysis/*.py` generators
still format scores with Python `f"{v:.1f}"` (half-even), which would
display 4 of the 57,314 scores 0.1 low if rendered; none appears on
any current surface, and routing them through the single half-up
formatter remains an open fix — until then, no claim is made that every
generator uses one formatter." with:

> The analysis generators were routed through the same half-up
> formatter (`score_str`, Decimal `ROUND_HALF_UP`) and the fix was
> verified by inspection in Red Team round 7 (R6-3 closed): the
> remaining `f"{v:.1f}"` uses in `analysis/` format shares and
> percentages, not FEMA scores, so none of the 57,314 scores — including
> the 4 exact-.25 `EAL_SCORE` values half-even formatting would have
> printed 0.1 low — can be displayed low by these generators. A
> regression test pinning the analysis formatter directly is
> recommended hardening; until it exists, this closure rests on
> inspection plus the green suite (45/45), and is claimed in exactly
> those terms.

### 2.5 `docs/publish_checklist.md` and `STATUS.md` remnants

- Checklist line 28: "`STATUS.md` (round-5 state)" →
  "`STATUS.md` (canonical status block, post-round-7)".
- Checklist lines 28-34 and Gate 2: replace the round-6 baseline
  ("4/8 acceptance conditions closed (1, 2, 5, 6)") with the round-7
  baseline (REJECT, no fatal defects; R7-2/R7-4 fixed same run;
  R6-3/R6-4 closed), and Gate 2's verify-list "(R6-1 real-browser QA,
  R6-2 status refresh, R6-3 single-formatter analysis pipeline, R6-4
  peer-table split)" with "(R7-1 real-browser QA on the frozen build,
  R7-5 residual accepted and editorial choices recorded; R6-3/R6-4
  closure spot-checked, not re-litigated)". Gate 4's "(blocker R6-1,
  still open)" → "(blocker R7-1, still open)". Any other R6-5
  reference → R7-5.
- `STATUS.md`: retitle "## Next highest-value steps (round 5)" to
  "## Historical: next steps as of round 5 (superseded — see canonical
  status above)" and add the same "(historical)" dating to the Round
  5/Round 4 sections if not already unambiguous. Delete "R7-3
  status-surface consistency (README/methodology still call R6-3/R6-4
  open)" from the Remaining list in line 4 once §2.2-2.5 land and §4's
  grep passes; until then it stays, because it is true.
- Recommended hardening (code, separate agent): one test asserting
  `score_str` half-up behaviour on the 4 latent values
  (56.25→"56.3", 81.25→"81.3", 6.25→"6.3", 31.25→"31.3") imported from
  the analysis module, so R6-3 closure is test-pinned, not
  inspection-only. (Values are the Red Team round-7 recomputation;
  the implementing agent must re-verify against the CSV before
  committing the test.)

### 2.6 Process fix (so R7-3 does not recur as R8-x)

1. **One block, copied:** the §2.1 canonical block is the only place
   status is authored. README banner, checklist baseline, and
   methodology status sentences are copies; editing one without the
   others is a defect.
2. **Grep gate:** add to the suite (or the manager's run checklist) a
   check that no surface outside `review/` and dated historical
   sections matches `R6-3.*open|R6-4.*open|round-5 state|4 of 8`
   (case-insensitive) once this round's edits land. Audit/review files
   quoting stale strings belong in `review/`, per the R7-2 lesson —
   never weaken the guard to accommodate a misplaced file.
3. **Date every status sentence** that can go stale ("45/45",
   "not yet rendered") with the round or date it was verified.

---

## 3. R7-5 — Accessibility residual and editorial choices

### 3.1 Diagnosis: what is actually residual

From `docs/methodology.md` §10 (computed 2026-12-23, palettes
re-verified against the files) and Red Team round 7:

- **Text passes by computation:** all app text ≥ 5.7:1; chart/hero
  text 5.7–17.3:1 — above the WCAG AA 4.5:1 normal-text threshold
  (SC 1.4.3), computed without rounding.
- **App ramp improved, not clean:** adjacent steps 1.41–1.95:1;
  darkest steps 1.37:1 and 2.06:1 against the map background;
  luminance non-monotonic at the top bins (amber peak, then red), so
  greyscale order of the top bins is not monotonic.
- **Chart/hero ramps unchanged:** adjacent steps ~1.2–2.4:1, darkest
  steps 1.4–2.5:1 against navy, smallest hero steps ΔE ≈ 5 under
  colour-vision simulation. Neighbouring bins will be hard to tell
  apart for many colour-blind readers.
- **Hatching passes in the app:** 4.6–5.7:1 between stripes, above
  the 3:1 graphical-object threshold (SC 1.4.11), and the two hatches
  differ in angle and wording, not colour alone.
- **Redundancy exists:** numbered legend bins with numeric ranges,
  FEMA rating words, exact values via tooltip/search/report card,
  opposite-angle hatching — colour is not the only means of
  identification (the SC 1.4.1 Use of Color requirement).
- **Adjacent 3:1 is arithmetically impossible** for a 7-bin ramp
  (6 steps × 3:1 ⇒ 729:1 end-to-end; sRGB maximum ≈ 21:1), so
  "just raise adjacent contrast to 3:1" is not an available fix and
  must never be promised. SC 1.4.11 requires 3:1 for parts of graphics
  *required to understand the content* (W3C Understanding, §5); the
  atlas's position is that bin identity is carried redundantly, so
  the fill-to-fill step is not the sole required cue. That is a
  reasoned interpretation, not a conformance finding — and it is only
  as good as its rendered proof, which does not exist until R7-1.
- **Editorial residue:** Medium title options
  (`content/medium_article.md:11`, 4 options), GitHub repo-name and
  description options (`content/github_release_notes.md`, checklist
  table), conditional StoryMaps production notes
  (`content/storymaps_outline.md`, e.g. hosted-layer check). All are
  correctly gated inside internal checklists today; none may reach a
  publishable surface undecided.

### 3.2 The two honest options (owner chooses; agents do not)

**Option A — Accept the residual with disclosure (no palette change).**
Permitted wording, verbatim, wherever accessibility is mentioned:

> Text contrast meets WCAG AA thresholds by computation (all app text
> ≥ 5.7:1). Choropleth ramps are not colourblind-safe as a standalone
> encoding (adjacent-bin contrast ~1.2–2.4:1 in static charts,
> 1.41–1.95:1 in the app); bins are therefore numbered with numeric
> ranges in every legend, FEMA rating words accompany scores, exact
> values are available via search and report cards, and no-data is
> hatched. This is a computed check, not a WCAG conformance claim.

**Option B — Replace chart/hero ramps with a perceptually uniform,
colourblind-tested sequential scheme** (e.g. a ColorBrewer sequential
scheme validated by the same §10 method), then: recompute adjacent
ratios and ΔE under protanopia/deuteranopia/tritanopia simulation,
regenerate all 9 PNGs, re-run the suite, and re-do R7-1 captures on
the new freeze. Option B improves the residual; it does not eliminate
it (adjacent 3:1 remains impossible) and does not by itself support
any conformance claim.

Either way, the decision, the date, and the chosen wording are
recorded in the canonical status block and the publish checklist
before Gate 7 approval. Silence is not acceptance.

### 3.3 Editorial decision record (fill once, then freeze)

Add to `docs/publish_checklist.md` a table the owner completes; drafts
are then edited to the chosen option and the unchosen options deleted
from publishable text (they may remain in `review/` history):

| Decision | Options live in | Chosen (owner, date) |
|---|---|---|
| Medium title | `content/medium_article.md:11` | — pending — |
| GitHub repo name + description | `content/github_release_notes.md` | — pending — |
| StoryMaps production route (hosted layer vs embedded atlas) | `content/storymaps_outline.md` | — pending — |
| Accessibility residual: Option A or B (§3.2) | this note §3.2 | — pending — |

Rule: no draft containing "options (pick one)", conditional production
notes, or bracket placeholders is publishable; the existing
placeholder guards already enforce the last of these and must not be
weakened.

### 3.4 What R7-5 closure requires (all four)

1. Owner decision recorded (Option A acceptance with the §3.2 wording,
   or Option B implemented + recomputed + regenerated).
2. Editorial table (§3.3) completed and drafts conformed to it.
3. R7-1 rendered evidence that legend numbering, hatching, and
   callouts display as documented at desktop and ~390 px (including
   the WCAG 2.2 SC 2.5.8 target-size floor of 24×24 CSS px already in
   the round-7 protocol gates, and SC 1.4.10 reflow at 320 px for
   non-map content).
4. No surface claims more than §4 permits.

---

## 4. Claim limits (binding until the evidence changes)

**Permitted now:**
- "R6-3 and R6-4 are closed" (with the §1.1 inspection caveat for
  R6-3 until the pin test lands).
- "Test suite 45/45" — dated, and only while true on the frozen tree.
- "Text contrast meets WCAG AA thresholds by computation; ramps are
  not colourblind-safe standalone and are paired with numbered
  legends and exact values" (§3.2 wording).
- All headline numbers as recomputed in Red Team round 7, with
  denominators (Suffolk 97.3 #85/3,144; inland flood $193M #40/3,232;
  combined flood $219M #33/3,232; national combined flood $66.3B =
  43.1% of $154B over 3,232).

**Prohibited until the named evidence exists:**
- "Publishable" / "ready to publish" — until R7-1 closes and the owner
  approves per platform.
- "WCAG compliant", "accessible", "colourblind-safe" (unqualified) —
  no conformance evaluation (assistive-technology pass, full-criteria
  audit) has been performed; computed ratios plus screenshots do not
  constitute one.
- "Single formatter everywhere, guarded by test" — until the §2.5 pin
  test exists.
- Any rendered-layout claim (legible callouts, no overlap, mobile
  layout) — until R7-1 captures exist on the frozen build.
- Causal, forecast, or climate-attribution language for NRI scores —
  the NRI is a present-day, historically informed baseline (FEMA
  technical documentation, §5; `docs/methodology.md` header), and
  round-7 §3's causal ceiling stands unchanged.

---

## 5. Sources (verified by web search this round, 2026-12-24)

- FEMA. *National Risk Index Data* (December 2025, v1.20): dataset,
  data dictionary, glossary, metadata, **technical documentation**,
  FAQ — the authoritative construction reference for every score,
  rating, and EAL figure the status surfaces describe.
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
- FEMA. *National Risk Index for Natural Hazards* (v1.20 release page;
  technical documentation download).
  <https://www.fema.gov/flood-maps/products-tools/national-risk-index>
- W3C WAI. *Understanding Success Criterion 1.4.11: Non-text
  Contrast* (WCAG 2.2): ≥ 3:1 against adjacent colours for visual
  information required to identify components/states and parts of
  graphics required to understand the content; anti-aliasing caution
  for thin lines (evaluate underlying colours).
  <https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html>
- OECD / European Commission JRC (2008). *Handbook on Constructing
  Composite Indicators: Methodology and User Guide* — transparency of
  construction/revision choices so third parties can reproduce the
  state of the work; uncertainty/sensitivity analysis and
  presentation steps. JRC PDF:
  <https://knowledge4policy.ec.europa.eu/sites/default/files/jrc47008_handbook_final.pdf>
  OECD PDF:
  <https://www.oecd.org/content/dam/oecd/en/publications/reports/2005/08/handbook-on-constructing-composite-indicators_g17a16e3/533411815016.pdf>
- Prior-round methodology and citations (rounding, estimand A, MAUP,
  causal ceiling, contrast proof, visual-QA protocol) stand as
  documented in `review/methodology_round7.md` and
  `docs/methodology.md` and are not re-litigated here.

---

## 6. Acceptance conditions

**R7-3 closes when all hold:**
1. §2.1 canonical block present in `STATUS.md`, dated; README banner,
   README roadmap, checklist baseline/Gates 2+4, and methodology §9
   carry the §2.2-2.5 replacement text (or text the Red Team verifies
   as equivalent in every claim).
2. Grep over `README.md`, `STATUS.md`, `docs/` (excluding dated
   historical sections) finds no "R6-3/R6-4 … open", no "round-5
   state", no "4 of 8" framing; STATUS line 4 no longer lists R7-3
   as remaining.
3. Suite still green (45/45 or successor) after the edits; no number,
   denominator, or headline changed by the status refresh.
4. (Hardening, may lag closure by one round if recorded as such:)
   analysis-formatter pin test from §2.5 in the suite.

**R7-5 closes when all hold:** §3.4 items 1-4 — owner decision
recorded, editorial table completed and drafts conformed, R7-1
rendered evidence in hand, claim limits (§4) respected on every
surface.

**Overall verdict:** concur with Red Team round 7 — **reject, do not
publish yet.** R7-3 is a text-and-process repair fully specified above;
R7-5 needs an owner decision plus R7-1 evidence. Neither requires new
analysis, and neither may be closed by assertion. The single major
blocker remains R7-1: the flagship app has still never been seen
rendered in a real browser.

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
