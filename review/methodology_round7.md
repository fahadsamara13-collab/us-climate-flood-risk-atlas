# Methodology Round 7 — Reproducible Visual Acceptance, Causal Ceiling, and Rank Sensitivity

**Project:** U.S. Climate & Flood Risk Atlas
**Scope:** methodology-repair agent, round 7. This file only; no other
surface was edited and nothing is authorized for external publication.
**Relation to prior rounds:** `review/methodology_round6.md` established
*why* jsdom evidence cannot close R6-1 and sketched a WCAG-EM-shaped
evidence package; `docs/methodology.md` already documents the estimand-A
convention, MAUP, EAL construction, and computed contrast values. This
round does not repeat those arguments. It adds three operational pieces
that were missing: (1) a numeric, reproducible real-browser acceptance
protocol whose pass/fail can be checked by a third party, (2) an explicit
causal-inference ceiling with permitted/prohibited claim language, and
(3) a rank-sensitivity design that separates *choice sensitivity* (which
the atlas can compute) from *model uncertainty* (which it cannot).
**Citation discipline:** every external source below was verified by web
search and opened in this round (2026-12-23); URLs are reproduced verbatim
from the search/open results. Project-internal numbers are taken from
`review/red_team_round6.md` and `docs/methodology.md`, read this round.

---

## 0. The governing principle: a protocol is not evidence

Round 6's verdict stands and this note does not soften it: **R6-1 is a
major, open, publish-blocking objection**, because the current build has
never been observed rendered in a real browser. Writing a better protocol
— which is what §1 does — changes the *testability* of the gate, not its
state. The same logic applies throughout this file: methodology can
specify acceptance conditions, claim ceilings, and sensitivity designs;
it cannot close an empirical objection by argument. Section 5 states
exactly which round-6 objections are closed (by Red Team evidence, not by
this note) and which remain open.

## 1. R6-1 — Reproducible visual-inspection protocol with numeric acceptance criteria

### 1.1 Why numeric criteria, not "looks fine"

A screenshot folder without pre-registered criteria is an anecdote: a
reviewer cannot distinguish "checked and passed" from "captured and
glanced at," and a later regression has no baseline to fail against.
The protocol below therefore fixes, *before capture*: the frozen artefact,
the environment, the state × viewport matrix, machine-checkable numeric
gates, and the disposition rule for every defect. It is designed so the
Red Team can re-run it and get the same verdict — that reproducibility,
not the screenshots themselves, is what makes R6-1 closable.

### 1.2 Freeze and environment manifest (all fields mandatory)

Capture is valid only against a recorded freeze. The QA report must
contain a manifest with:

- SHA-256 of `app/index.html`, `data/processed/counties.json`, and the two
  geometry files the app loads; the CSV hash already pinned in
  `docs/methodology.md` §9 (`f6640493…ab50`) for the data layer.
- Browser engine and exact version, OS, device-pixel-ratio fixed at 1,
  colour scheme, and whether headless or headed. (Screenshot assertions
  in Playwright wait until two consecutive captures are identical before
  comparing — the stability property this protocol relies on; see
  Sources.) Any app/data change after capture invalidates the affected
  cells of the matrix, per round 6 §2.2(5).
- Viewports, exactly: **1440 × 900** (desktop), **390 × 844** (mobile,
  the Red Team's ~390 px requirement), and **320 × 800** (WCAG 1.4.10
  reflow width for non-map content, per round 6). No other viewport may
  substitute for these three; additional ones are welcome but additive.
- Determinism controls: animations/transitions disabled during capture,
  caret hidden, network idle or an explicit data-loaded signal awaited
  before every shot, and a clean profile (no extensions, default fonts)
  so font substitution cannot silently differ between runs.

### 1.3 State matrix (minimum 8 states × 3 viewports = 24 captures)

1. Pre-load state (controls disabled/queued, before data resolves).
2. Loaded default view (composite risk score).
3. Suffolk County selected via search — report card visible.
4. Search with a typed query showing results (e.g. "Suffolk").
5. Hazard switched (inland flooding) with legend updated.
6. Metric switched (EAL per capita) with legend updated.
7. Territory inset callouts in frame (PR/VI/GU/MP/AS labels).
8. Error/retry state if reachable by blocking the data request;
   otherwise a written statement of why it is unreachable, which itself
   becomes a reviewable claim.

Each capture is stored under `tests/qa_screenshots/` with a filename
encoding state and viewport, plus its own SHA-256 in the report, so a
swapped or stale image is detectable.

### 1.4 Numeric acceptance gates (pass = all hold; any failure = defect)

**Geometry / layout (measured from the live DOM in the same session, not
eyeballed from the PNG):**

- Horizontal overflow: `document.scrollingElement.scrollWidth −
  clientWidth ≤ 1` CSS px at 390 px and 320 px (1 px tolerance for
  sub-pixel rounding only).
- Callout/legend/card collisions: pairwise bounding-box intersection
  area = **0 px²** among {each territory callout, legend, report card,
  search box, metric/hazard controls} in every state where they co-occur.
- In-frame rule: every callout bounding box lies ≥ **4 px** inside the
  map container on all sides at desktop and 390 px.
- Minimum rendered font size: computed size ≥ **11 px** for map/legend
  labels and ≥ **12 px** for body/card text at 390 px (project gate,
  stricter than legibility folklore; if the design cannot meet it, the
  defect is recorded, not the gate lowered after the fact).
- Interactive targets at 390 px: height and width ≥ **24 × 24 px**
  (project gate) for every control in states 1–6.

**Content correctness in the rendered surface (the R5-2 sentinels):**

- Suffolk card in state 3 visibly shows tornado **74.7** and resilience
  **94.1** at desktop and 390 px; the strings "74.8" and a standalone
  RESL "94.0" appear nowhere in the rendered text of any state.
- DOM census in the loaded states: **3,232** county paths, of which
  **3,144** scored and **88** hatched Insufficient Data — asserted from
  the live DOM, complementing (not replacing) the pixel evidence.
- Legend in states 2/5/6 shows numbered bins with numeric ranges and the
  no-data hatch entry; the denominator text matches the active metric's
  universe (e.g. coastal n = 500 if that hazard is shown).

**Runtime health:**

- Console errors = **0** and failed network requests = **0** across all
  24 captures (excluding the deliberately blocked request in state 8).
- Time to data-loaded state recorded per viewport; no numeric budget is
  imposed this round, but the number must be reported so a future
  regression has a comparator.

**Repeatability (the reproducibility core):**

- The full matrix is captured **twice** in the same frozen environment.
  Corresponding captures must be pixel-identical, or differ only within
  the regression tolerance of §1.5 with the diff image committed and
  explained. A protocol that cannot reproduce its own screenshots cannot
  certify anyone else's build.
- A second operator (or the Red Team) re-running the written steps must
  reach the same pass/fail per gate without asking the author anything.
  Any step that requires tacit knowledge is a protocol defect.

### 1.5 From first-pass acceptance to regression baseline

First-pass QA is human acceptance against §1.4; only after a human
approves those captures do they become baselines. For subsequent runs,
pixel comparison must declare both knobs Playwright exposes — per-pixel
colour-difference `threshold` (YIQ space, 0 strict to 1 lax, default 0.2)
and the count/ratio allowance (`maxDiffPixels` / `maxDiffPixelRatio`) —
because the default threshold alone can absorb real colour changes.
Project settings, to be recorded in the test config rather than chosen
per run: `threshold = 0.1`; full-page `maxDiffPixelRatio ≤ 0.001`
(0.1%); and **zero** differing pixels (`maxDiffPixels = 0`) for cropped
captures of the Suffolk card and legend, where a single changed digit is
exactly the failure mode rounds 4–6 fought. Any non-zero diff, even
within tolerance, requires human sign-off in the QA report; tolerance
absorbs anti-aliasing noise, never a content change.

### 1.6 Defect disposition

Every gate failure is logged with state, viewport, measured value vs.
gate, and screenshot reference, and is either (a) fixed and re-captured
on the re-frozen build, or (b) explicitly accepted by the user at publish
approval — the same disposition the Red Team requires for R6-5. "Minor,
ignore" by the capturing agent is not an available disposition.

## 2. R6-5 — Accessibility contrast: decision rule, not just residual

`docs/methodology.md` §10 already computes the ratios (app text ≥ 5.7:1;
app ramp adjacent steps 1.41–1.95:1; chart/hero ramps 1.2–2.4:1) and
proves adjacent 3:1 is arithmetically impossible for a 7-bin ramp. What
was missing is the *decision rule* connecting those numbers to the
standard, so the residual is a reasoned position rather than an apology:

1. **Text is non-negotiable:** ≥ 4.5:1 for normal text, ≥ 3:1 for large
   text (WCAG SC 1.4.3), computed **without rounding** — 4.499:1 fails,
   and likewise 2.999:1 fails the 3:1 non-text threshold (W3C
   Understanding 1.4.11, verified this round). Current app/chart text
   passes; any future palette change re-runs the computation, and the
   §1.4 capture matrix must show the text as computed (anti-aliasing can
   make thin strokes render fainter than their CSS colour — W3C notes
   evaluation should use the underlying colours, while §1 exists
   precisely to catch the rendered reality).
2. **Non-text contrast (SC 1.4.11, ≥ 3:1)** applies to visual information
   *required to identify* components, states, and parts of graphics
   needed to understand the content. The atlas's defence for the ramp is
   redundancy: bin identity is also carried by numbered legend bins with
   numeric ranges, rating words, tooltips/search/report cards with exact
   values, and opposite-angle hatching for no-data — i.e. colour is not
   the only means (SC 1.4.1) and the exact value does not depend on
   discriminating adjacent fills. That argument is only as good as its
   rendered proof: §1 states 2/5/6/7 must show the numbered legend and
   hatching legible at 390 px, which is why R6-5 cannot close before
   R6-1 evidence exists.
3. **No conformance claim, ever, on this evidence.** Computed ratios plus
   screenshots do not constitute a WCAG conformance evaluation (no
   assistive-technology pass, no full-criteria audit). Permitted wording:
   "text contrast meets WCAG AA thresholds by computation; choropleth
   ramps are not colourblind-safe as a standalone encoding and are paired
   with numbered legends and exact values." Prohibited: "WCAG compliant,"
   "accessible," "colourblind-safe" without the qualifier.
4. **Closure condition (unchanged from Red Team):** explicit user
   acceptance of the documented residual at publish approval, plus the
   §1 rendered evidence. A perceptually uniform, colourblind-tested ramp
   for the chart/hero scripts remains the recommended substantive fix;
   if adopted, ΔE-under-simulation and adjacent ratios are recomputed
   and §1.5 baselines regenerated.

## 3. Causal-inference ceiling: what this atlas may never claim

The atlas is a **descriptive, model-based screening product**: it
republishes and recombines FEMA's modeled quantities. It estimates no
causal effect, and its design cannot support one. Formally, a causal
claim contrasts potential outcomes under alternative interventions
(Y¹ vs. Y⁰ for the same unit); identification from observational data
requires assumptions — exchangeability (no unmeasured confounding),
positivity, consistency, non-interference — that must be justified by
design and theory, not asserted after looking at a map (Igelström et al.
2022, verified this round). The atlas has no intervention, no exposure
assignment, no counterfactual, and county aggregates that would violate
non-interference for most conceivable treatments (floodwater, commuters,
and insurance markets cross county lines). Therefore:

**Prohibited claim forms** (in app copy, charts, and publish drafts):

- "X causes / drives / leads to / increases risk" for any county
  attribute (resilience, vulnerability, income, development) — including
  the soft forms "because of its low resilience, County A ranks…".
  The Community Risk Factor is an *accounting adjustment inside FEMA's
  formula*, not an estimated effect of changing resilience.
- Policy-effect claims: "investing in levees/resilience would cut
  Suffolk's EAL by…" — no dose-response or counterfactual model exists
  here. Scenario arithmetic ("if EAL were halved, the percentile would
  be…") is permitted only if labelled as arithmetic on the formula, not
  as a predicted outcome.
- Climate attribution: "climate change has raised County A's flood
  risk" — the NRI is a present-day, historically informed baseline that
  does not project future climate conditions (`docs/methodology.md`
  header), and version-to-version score changes mix method changes with
  any real change.
- Individual/neighbourhood inference from county values (ecological
  fallacy; §4) and any "your home/street" risk statement.

**Permitted claim forms** (descriptive, with denominator and vintage):

- "In FEMA's December 2025 (v1.20) model, Suffolk County's inland-flood
  EAL is ≈ $193M/yr, 60.3% of its ≈ $321M all-hazard total" — a statement
  about the model's output, recomputed and denominator-labelled.
- Decomposition as accounting identity: "of the $321M, buildings are
  $277M, population equivalence $40.3M, agriculture $2.74M" — shares of a
  defined total, not causal contributions.
- Associational comparison with the basis named: "counties with higher
  EAL per capita tend to…" only if actually computed, with n and the
  normalisation stated, and never upgraded to a mechanism.

Review rule: any publish-draft sentence containing a causal verb
(cause, drive, reduce, prevent, protect, due to, because) applied to a
county attribute or intervention must be rewritten descriptively or
deleted. This is a grep-able gate, and the Red Team should grep it.

## 4. Estimand A, MAUP, and EAL uncertainty — the three honesty constraints, tightened

**Estimand A (formal restatement, new notation only).** For county i,
combined flood EAL is F_i = IFLD_EALT_i + CFLD_EALT_i · 1[CFLD published],
over the universe of all **3,232** records, where the indicator is 1 for
the 588 counties with published coastal EAL (500 scored + 88 territory)
and 0 for the 2,644 "Not Applicable" counties, which are labelled
*inland-only (coastal not applicable)* — a defined absence, not an
imputed zero for missing data and not a lower bound. The Red Team
recomputed this estimand independently in round 6 (national ≈ $66.3B/yr,
43.1%; Suffolk ≈ $219M/yr, 68.2%, #33 of 3,232; median county flood share
42.1%) and found no denominator error. The remaining methodological duty
is presentational: every combined-flood figure must carry its universe
("of 3,232") and the inland-only label where county-level; the
scored-universe variant (#33 of 3,144) may appear only as a labelled
robustness check. An estimand that is correct but unlabelled will be
misread as the other universe — that misreading is a defect of the
publication, not of the reader.

**MAUP (what would actually reduce it, and the claim ceiling until
then).** County aggregation has both a scale effect (results change at
tract/block-group level) and a zoning effect (results change under
different boundaries at the same scale); no re-analysis of county data
escapes it. The only substantive mitigations are (a) publishing a
within-county dispersion companion from FEMA's tract-level table (e.g.
tract IQR / population-weighted spread for Suffolk) so readers see what
the county mean hides, or (b) explicitly capping claims at screening
level. Until (a) exists, (b) is binding: county scores screen and
compare counties; they do not classify neighbourhoods, properties, or
people, and Suffolk is a county-level case study. Any future tract layer
must be labelled with its own denominator and never averaged back into a
pseudo-county score without stating the weighting (population vs. area
weighting answer different questions and will disagree).

**EAL uncertainty (no fabricated intervals).** FEMA publishes no
confidence intervals in the county table, so the atlas must not invent
"±" figures. The flood-damage literature shows why restraint matters and
also why its numbers cannot be transplanted: de Moel, Bouwer & Aerts
(2014; abstract verified this round) found, for one Dutch dike ring
under a full Monte Carlo over hydraulic, breach, inundation, and damage
uncertainty, a 90% range for expected annual damage from ~8× below to
4.5× above the median, driven mainly by depth–damage curves, flood
probability, and wave duration. That is evidence that *absolute* EAL-type
quantities can be uncertain by multiples under alternative assumptions —
it is **not** a confidence interval for Suffolk's $193M, and quoting
"8×–4.5×" next to Suffolk would be a category error. Permitted uses:
(i) justify aggressive rounding (3 significant figures, percentile to
0.1) and treating neighbouring ranks as noise; (ii) motivate the
stress-test design in §5, labelled as scenarios, not intervals;
(iii) support the sentence "FEMA publishes no uncertainty interval for
these modeled estimates; absolute values should be read as
order-of-magnitude screening quantities, relative comparisons as more
stable than absolute levels" — with the last clause itself flagged as a
literature-informed judgement, not a result computed here.

## 5. Rank sensitivity: design that separates choice from uncertainty

Composite-indicator practice distinguishes *uncertainty analysis* (how
much ranks move when inputs/choices vary) from *sensitivity analysis*
(which choices drive the movement); the JRC guidance verified this round
frames exactly these questions — ranks vs. most-likely ranks across
scenarios, most volatile units, largest influences — and warns that no
single scenario is a priori better, so a plurality must be shown. The
atlas already has choice-sensitivity material (absolute vs. per-capita,
hazard vs. composite, rating vs. percentile). What round 7 adds is a
pre-registered design with numeric reporting standards, so "robust" is a
measured claim:

**Scenario set (all recomputed from the pinned CSV; pairwise-complete,
missing never zero-filled):**

1. Universe: estimand A (3,232) vs. scored-only (3,144) for flood ranks.
2. Normalisation: total EAL vs. per-capita vs. loss-rate (`ALR_*`) —
   noting the app currently lacks the loss-rate view, so this scenario
   is analysis-only until shipped and labelled.
3. Composition: total EAL vs. buildings-only vs. excluding population
   equivalence (the VSL component), since ~a quarter of national EAL is
   monetised fatality-equivalents and rankings can hinge on it.
4. Adjustment: Risk Index as published vs. EAL-only ranking (CRF = 1
   counterfactual *arithmetic*, labelled per §3), isolating how much of
   Suffolk's #85 is exposure vs. the vulnerability/resilience adjustment.
5. Hazard scope: composite vs. flood-only vs. leave-one-hazard-out for
   the top hazards.
6. Multiplicative stress test (scenario, **not** a confidence interval):
   independent lognormal perturbations of county flood EAL at
   σ ∈ {0.25, 0.5, 1.0} on the log scale, ≥ 1,000 draws, fixed seed
   recorded; plus a perfectly-correlated variant (common factor) to show
   that shared model error moves levels more than ranks. σ values are
   stress magnitudes chosen to span "modest" to "several-fold" per §4's
   literature, and must be described that way.

**Reporting standard for every scenario pair:** Spearman ρ over the
common universe; top-25 and top-100 overlap (count and Jaccard); median
and 90th-percentile absolute rank shift; Suffolk's rank in each scenario
(and, for scenario 6, its median rank and 5th–95th percentile rank range
across draws, labelled a *stress-test rank range*); and the share of
counties crossing a rating-band boundary. A headline rank may be called
"robust" in publish copy only if it stays within a pre-stated band
across scenarios 1–5 (suggested: Suffolk flood rank within ±10 places;
top-25 membership unchanged for any county named in prose) — otherwise
the copy must report the range, not the point rank. Sensitivity results
validate *interpretive choices*, never FEMA's model; that sentence must
accompany any published sensitivity claim (consistent with
`docs/methodology.md` §7.7).

## 6. Disposition of round-6 objections

**Closed, with evidence (by the Red Team's independent recomputation in
round 6 — not by this note):**

- **R5-2 double rounding** (the round-5 major): closed. Exhaustive
  recomputation over all 57,314 non-null scores, app formatter extracted
  and run in Node, 0 mismatches vs. direct half-up from the CSV; old
  scheme reproduces exactly the 2,817-value blast radius. Suffolk
  tornado 74.7 / RESL 94.1 verified on current surfaces.
- **Headline numbers and estimand A**: no objection sustained — ratings
  distribution, Suffolk percentile/rank/EAL splits, national flood
  totals, median shares, and per-capita figures all recomputed correctly
  from the CSV alone. The estimand-A definition in §4 is therefore a
  labelling duty, not a repair.

**Open — this note specifies conditions but does not close them:**

- **R6-1 (Major) — real-browser visual QA:** open and publish-blocking.
  §1 makes it closable (24-capture matrix, numeric gates, repeatability,
  baselines), but closure requires the captures themselves on the frozen
  build, defects fixed or user-accepted, suite green after any fix.
- **R6-5 (Minor, documented) — accessibility residual:** open. §2 gives
  the decision rule and permitted wording; closure still requires the
  R6-1 rendered evidence plus explicit user acceptance at publish
  approval. No WCAG-conformance claim is supportable meanwhile.
- **R6-2 (Minor) — status surfaces one round behind:** open; a
  documentation-refresh task for the manager, unaffected by methodology.
  (This file becoming the latest methodology round is one more line that
  refresh must reflect.)
- **R6-3 (Minor) — analysis generators bypass the single half-up
  formatter:** open; 4 of 57,314 scores (exact .25 `EAL_SCORE` values)
  would render 0.1 low via `f"{v:.1f}"`. No current surface is wrong;
  closure is routing analysis formatting through the shared `score_str`,
  regenerating, and confirming byte-identical outputs. Until then, no
  "single formatter everywhere" claim.
- **R6-4 (Minor) — peer-table EAL columns lack B/P/A split:** open;
  closure is adding split shares or a one-line pointer, no number
  changes. §3's accounting-identity rule is the reason this matters:
  unsplit EAL silently compares deaths with roofs.
- **User gate (unchanged):** explicit approval in the main chat naming
  each platform, plus license/raw-data decisions and R6-5 acceptance.
  Nothing external before it; if published with approval, propose
  stopping the hourly schedule.

**Verdict:** concur with the Red Team — **reject, narrowly, do not
publish yet.** The numerical core is verified to the last digit and the
estimand is sound; the single major that remains is evidentiary, and §1
now defines exactly what evidence would discharge it. No claim passes
while R6-1 is open.

## 7. Sources

Verified by web search and opened in this round (2026-12-23); URLs
verbatim from results. Project-internal claims are from
`review/red_team_round6.md`, `review/methodology_round6.md`, and
`docs/methodology.md`, read this round.

- W3C WAI. *Understanding Success Criterion 1.4.11: Non-text Contrast*:
  ≥ 3:1 for component/state identification and graphical parts needed to
  understand content; ratios not rounded (2.999:1 fails); anti-aliasing
  caution for thin lines.
  <https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html>
- W3C WAI. *What's New in WCAG 2.1*: SC 1.4.10 Reflow (320 CSS px,
  two-dimensional-layout exception) and SC 1.4.11 text.
  <https://www.w3.org/WAI/standards-guidelines/wcag/new-in-21/>
- Playwright. *PageAssertions* API: `toHaveScreenshot` waits for two
  consecutive identical captures; `threshold` = acceptable perceived
  colour difference in YIQ space, 0–1, default 0.2;
  `maxDiffPixels`/`maxDiffPixelRatio` allowances; animations disabled
  and caret hidden by default.
  <https://playwright.dev/docs/api/class-pageassertions>
- European Commission Knowledge4Policy / JRC. *Step 8: Sensitivity
  analysis* (composite-indicator toolkit): uncertainty vs. sensitivity
  analysis, rank-robustness questions, plurality of scenarios.
  <https://knowledge-for-policy.ec.europa.eu/composite-indicators/toolkit_en/navigation-page/10-step-guide_en/step-8-sensitivity-analysis_en>
- Igelström, E., Craig, P., Lewsey, J., Lynch, J., Pearce, A., &
  Katikireddi, S. V. (2022). Causal inference and effect estimation using
  observational data. *Journal of Epidemiology & Community Health*
  76:960–964: counterfactual/potential-outcomes framework; identifying
  assumptions (exchangeability, positivity, consistency,
  non-interference); confounding and other biases.
  <https://jech.bmj.com/content/76/11/960.full.txt>
- de Moel, H., Bouwer, L. M., & Aerts, J. C. J. H. (2014). Uncertainty
  and sensitivity of flood risk calculations for a dike ring in the
  south of the Netherlands. *Science of the Total Environment*
  473–474:224–234: Monte Carlo EAD 90% range ~8× below to 4.5× above the
  median for that dike ring. <https://pubmed.ncbi.nlm.nih.gov/24370697/>
- Prior-round methodology and citations (rounding, jsdom evidence class,
  WCAG-EM, MAUP/Openshaw, OECD/JRC handbook, GAO-26-107894, VSL) stand as
  documented in `review/methodology_round6.md` and `docs/methodology.md`
  and are not re-litigated here.

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
