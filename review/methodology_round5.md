# Methodology Round 5 — Defence for the Red Team Spot-Check

**Project:** U.S. Climate & Flood Risk Atlas
**Agent / scope:** A4, methodology-fix (scholarly) agent, round 5. This file
only; no other surface was edited. This note defends — and where defence is
impossible, concedes — the methodology as frozen after the round-4
correction wave. It is not evidence that any condition is closed, and it
authorizes no external publishing. The Red Team spot-check on the frozen
snapshot, plus explicit user approval in the main chat, remain the gates.
**Snapshot read:** `STATUS.md` (hourly manager run #4, post-correction),
`review/methodology_round4.md`, `review/red_team_round4.md`,
`docs/methodology.md` (all 2026-12-23). Headline state taken from
`STATUS.md`: tests 42/42 OK, false-claim grep clean, estimand A adopted
project-wide, Red Team round-4 verdict REJECT-narrowly (3/8 closed) with its
4 blockers then addressed in the correction wave; real-browser visual QA
still outstanding.
**Citation discipline:** every source below was checked with web search in
this round unless explicitly marked **[unverified this round]**. No title,
DOI, or URL is asserted from memory. Where a claim rests on the pinned data
rather than literature, it is stated as a recomputation claim the Red Team
can falsify from `data/NRI_Table_Counties.csv` in minutes — that
falsifiability is the point.

---

## 0. Thesis in one paragraph

The atlas is a *descriptive, screening-level re-presentation* of one pinned
federal dataset (FEMA National Risk Index v1.20, December 2025, 3,232 county
records, 18 hazards), plus a small, labelled layer of atlas-derived
arithmetic (combined flood EAL, ranks, shares, per-resident normalization,
choice-sensitivity). Its methodological soundness therefore does not rest on
the truth of FEMA's hazard models — which this project neither re-runs nor
validates — but on four narrower, checkable properties: (i) every quantity
is defined by an explicit estimand (quantity + universe + basis) before it
is ranked or totalled; (ii) missingness states are never conflated and never
silently converted to zero; (iii) unlike components (buildings, monetized
fatality-equivalents, agriculture) are never summed in prose without their
split; and (iv) uncertainty is communicated by rounding discipline,
robustness reporting, and explicit non-claims, because no sampling-based
confidence interval exists to report. Each section below states the
standard, why it is the correct standard, what would falsify compliance, and
what the atlas must concede.

## 1. Estimand first: why combined flood EAL over all 3,232 records is correct

### 1.1 The estimand, stated formally

An estimand is the target quantity defined independently of the estimator:
population, variable, handling of intercurrent/undefined cases, and summary
measure. For the headline flood claim the atlas estimand is:

> **Population:** all 3,232 county-equivalent records in the pinned NRI
> county table. **Variable:** combined flood Expected Annual Loss,
> `IFLD_EALT + CFLD_EALT` where the coastal component is published, and
> `IFLD_EALT` alone where coastal flooding is rated Not Applicable
> (labelled inland-only). **Summary:** national sum, share of national
> total EAL, county median share, and county rank (descending). **Result:**
> $66.3B/yr = 43.1% of $154B/yr; median county flood share 42.1% over
> 3,232; Suffolk County NY $219M/yr, 68.2% of its total, **#33 of 3,232**.

Three properties make this the correct headline estimand rather than merely
a permissible one. First, *coherence*: every other EAL quantity the atlas
publishes (total EAL #68 of 3,232, inland #40 of 3,232, per-capita #3,129 of
3,232, national $154B/yr) already uses the all-records universe, so the
flood headline is commensurable with its neighbours; a scored-only flood
headline beside all-records totals was precisely the round-4 incoherence
(N4-1). Second, *definability*: the variable is defined for every unit in
the population (see §1.2 — this is an empirical fact about the pinned file,
not an assumption). Third, *non-selectivity*: the universe was not chosen
because it flatters Suffolk — Suffolk is #33 under both universes, so the
choice cannot be outcome-driven rank shopping; what changes is the total
and share ($66.3B/43.1% all-records vs $65.9B/43.9% scored), and the
all-records form is the one whose numerator and denominator describe the
same population as the word "national" claims.

The scored-universe form (#33 of 3,144 scored; $65.9B = 43.9% of
scored-county EAL; median share 42.7%) survives only as a labelled
robustness check. That ordering — headline estimand plus pre-declared
alternative-universe sensitivity — is exactly what the OECD/JRC composite-
indicator handbook prescribes for construction choices that could move
results: subject normalisation, weighting, aggregation, and by extension
universe definition to uncertainty/sensitivity analysis and present results
with their robustness (OECD/European Commission JRC 2008, Step 7 in the
handbook's ten-step sequence; verified this round via the European
Commission Knowledge4Policy composite-indicators toolkit summary of the
handbook's sensitivity step and the handbook's bibliographic record).

### 1.2 Taxonomy: NA vs Insufficient Data vs Not Applicable vs No Rating

The round-4 correction turned on refusing to conflate four states that a
spreadsheet renders identically as blank-or-zero. The taxonomy below is
binding; any surface that collapses two rows is a defect regardless of
whether its arithmetic is right.

| State | Empirical signature in pinned file | Ontology | Correct treatment |
|---|---|---|---|
| **Not Applicable** (coastal, 2,644 counties) | `CFLD_EALT` blank, rating "Not Applicable" | Structural absence: the hazard does not apply (no coast). The coastal component is *undefined-by-design*, not unobserved. | Contributes no coastal term to combined flood; county labelled inland-only. This is a defined absence, **not** an imputed zero — but the label is mandatory because readers cannot distinguish it from missingness unaided. |
| **Insufficient Data** (88 territory counties) | `IFLD_EALT`, `CFLD_EALT`, `EAL_VALT`, `EAL_SCORE` all published (coastal published 588 = 500 scored + 88 territory); `SOVI_SCORE`/`RESL_SCORE`/`RISK_SCORE` absent (0 of 88) | Published value, unpublished composite: the EAL quantity exists; the vulnerability/resilience-adjusted risk quantity does not, because its inputs do not cover these units. | Include in all EAL sums/ranks/shares (with extra-caution flag); hatch as no-data on every risk-*score* surface; never zero, never low-risk. Colouring them by flood EAL on the flood map and hatching them on the risk map is consistent, not contradictory — the two maps display different estimands. |
| **No Rating / placeholder 0.0** (64 scored counties, coastal score exactly 0.0) | Stored score 0.0 with "No Rating" | Sentinel, not measurement. | No-data for score purposes. Ranking 0.0 as lowest risk is an error; counting these in a score denominator without disclosure is an error. Hence coastal score n=500 must always be glossed (436 rated + 64 No Rating) where precision matters. |
| **Blank / not modelled** (component level, e.g. agriculture for hazards that do not model it) | Component field empty; `NRI_HazardInfo.csv` `EAL_*` flags show the consequence type is not modelled for that hazard | Undefined component within a defined total. | `null`/no-data, never $0. A true modelled $0 may be shown as $0 only with its basis stated. |

Two corollaries the spot-check should enforce. (a) The deleted sentence
"territory coastal EAL is unknown, hence a lower bound" must appear
nowhere, in any paraphrase: $66.3B is the *exact sum of published values*
under the stated estimand, not a bound, and any residual "at least"
phrasing reintroduces a false missingness claim. `STATUS.md` reports the
grep guard now bans this phrasing and the suite passes 42/42 — the Red Team
should re-run that grep independently rather than trust the report.
(b) "National" is a universe claim. $154B/yr, $66.3B/yr, and 43.1% are
national only because numerator and denominator both span 3,232 records;
the scored-universe $65.9B/43.9% must never carry the word national
unqualified.

### 1.3 Missing-data theory, and why `fillna(0)` is banned

Rubin's typology (Rubin 1976, "Inference and missing data"; Little & Rubin,
*Statistical Analysis with Missing Data*, 3rd ed. 2019 — both verified this
round) classifies missingness by what the missingness indicator depends on:
MCAR (nothing), MAR (observed data only), MNAR (the missing values
themselves, even conditional on observed data). MAR vs MNAR is untestable
from observed data alone; the mechanism must be argued from the
data-generating process. None of the states in §1.2 is MCAR. Territory
score-missingness is deterministic given an observed variable (territory
status) and plausibly related to the unobserved vulnerability/resilience
levels themselves — a by-design coverage gap with MNAR flavour. Coastal
Not Applicable is not missingness at all in Rubin's sense; it is structural
inapplicability, and forcing it into the MCAR/MAR/MNAR scheme is a category
error the atlas avoids by labelling rather than modelling it.

The practical consequence is the project's hardest rule: **unknown ≠ zero**.
Substituting zero for a genuinely missing component asserts the strongest
possible value claim (no loss, no risk) for exactly the units about which
least is known, biases totals downward, manufactures bottom ranks, and —
for a screening product whose purpose is to direct attention — systematically
deprioritizes the places the data system failed to cover. `fillna(0)` on a
missing component is therefore banned in pipeline code, permitted only as a
labelled demonstration of the rejected convention. Note the asymmetry the
Red Team should not let blur: inland-only treatment of Not Applicable
counties *looks* like zero-filling but is definitionally different (the
component does not exist), which is why the inland-only label, not the
arithmetic, carries the methodological weight. If any surface drops the
label, the defence collapses even though the number is unchanged.

## 2. Percentile and rank semantics

FEMA publishes each component as value, score, and rating. The score is a
national percentile rank (0–100) of the value among scored units at the same
geography level; FEMA's December 2025 methodology/hazards overview and
technical documentation describe composite and hazard-type EAL scores in
exactly these percentile terms, and the peer-reviewed description of the
index (Zuzak et al. 2022, *Natural Hazards* 114:2331–2355,
doi:10.1007/s11069-022-05474-w — verified this round) likewise defines the
index as a *relative* measurement combining EAL with social vulnerability
and community resilience. Five semantic rules follow, each falsifiable on
any surface:

1. **A percentile is an order statistic, not a magnitude.** Suffolk at
   percentile 97.3, #85 of 3,144 scored, "Relatively High," is higher than
   about 97.3% of scored counties. It is not a 97.3% probability, not 97.3%
   of value at risk, and percentile differences/ratios are not risk
   ratios ("twice the score" ≠ twice the risk). Magnitude comparisons must
   use dollars, loss rates, or ranks.
2. **Every percentile/rank carries its denominator and basis in the same
   breath.** Denominators differ by quantity and the differences are
   substantive, not pedantic: composite score n=3,144; coastal score
   n=500; coastal EAL n=588; hurricane score n=2,397 vs hurricane EAL
   n=2,485 (Suffolk #74 of 2,485 by EAL — both numbers correct, different
   universes, both must be labelled; `STATUS.md` confirms this is now the
   documented reading). A bare "#33" or bare "97.3" anywhere is a defect.
3. **Ratings are not quintiles.** Risk/EAL ratings are cut from the skewed
   distribution of *values* (composite: 17 Very High / 162 Relatively High
   / 420 / 1,200 / 1,345 Very Low + 88 Insufficient Data), concentrating
   bands at the top; only vulnerability/resilience bands use fixed
   percentile ranges. "Top quintile" language, and any upgrade of
   Suffolk's "Relatively High" to "Very High," are fatal-class errors
   because they misstate FEMA's classification, not merely the atlas's
   arithmetic. (The cube-root/k-means clustering mechanism behind the
   rating cuts is described in secondary summaries of FEMA's December 2025
   FAQ found this round; the atlas need not assert the mechanism — only
   the empirically checkable band counts and the not-quintiles warning —
   unless it cites FEMA's own documentation directly.)
4. **Display precision must not manufacture ties or false order.** Scores
   to 1 decimal maximum, phrased "percentile 97.3" (never an ordinal
   suffix). The tie note travels wherever ≥99.9 counties are ranked: 4
   counties ≥99.9 (Los Angeles exactly 100.0; Cook 99.97; Harris 99.94;
   Riverside 99.90), so 1-dp display makes distinct values read as ties at
   "100.0"/"99.9" — no clean "highest county" claim without the note.
   The same discipline catches the known minor display defect: Suffolk
   RESL renders 94.0 in the app vs 94.1 in docs (JS `toFixed` on 94.05).
   That is a rounding-mode inconsistency, minor in isolation, but the
   spot-check should require one formatting rule everywhere, because a
   chart that rounds differently from the text is exactly how employer-
   facing contradictions are born.
5. **State percentiles are a different scale.** Within-state percentiles
   (`EAL_SPCTL` etc.) are never mixed with national scores; the quarantined
   `RISK_SPCTL` — byte-identical to national `RISK_SCORE` for all 3,144
   scored counties in this extract, hence not a state percentile despite
   its dictionary definition — must never reappear as a colour-by field or
   contributor snippet. Quarantine documentation is the only permitted
   mention.

## 3. EAL component monetization: the ethics of summing deaths with roofs

EAL sums three unlike quantities: building damage, agricultural loss, and
population equivalence — expected fatalities/injuries
(fatality-equivalents/yr) monetized at $13.7M per fatality-equivalent
(2024 base year; recoverable in-table as `EAL_VALPE / EAL_VALP`).
Nationally ≈$154B/yr ≈ buildings $108B (70.4%) + population equivalence
$40.7B (26.5%, ≈2,970 fatality-equivalents/yr) + agriculture $4.82B (3.1%).
For combined flood the split is 96.4/2.9/0.7 (B/P/A) — flood EAL is
overwhelmingly buildings, which is itself a finding that must be shown, not
assumed. For some hazard-county cells population equivalence is essentially
the whole number (Suffolk heat wave $6.73M/yr, buildings under $10/yr):
unsplit EAL bars literally compare deaths with roofs.

The value of a statistical life is a benefit–cost accounting convention:
aggregate willingness to pay for small fatality-risk reductions summing to
one expected fatality prevented. U.S. DOT departmental guidance (March 2021
update; $13.7M at 2024 base year, $14.2M at 2025 — verified this round) is
explicit that what is involved "is not the valuation of life as such, but
the valuation of reductions in risks," that a single nationwide value
applies, and that the constant-rate (linear WTP) assumption breaks down for
large, non-marginal risks. OMB Circular A-4 frames the same quantity for
regulatory analysis **[existence verified this round via DOT/CRS
references; A-4's current text not independently read this round]**.
Binding consequences for every publishable surface:

1. Population-equivalence dollars are not property damage, not cash paid
   or received, and not a price on any person's life. Any sentence letting
   a reader take total EAL as "damage" is a defect — including Suffolk
   inland flood, where $193M/yr total vs $192M buildings-only at 3 s.f.
   means the buildings-only figure may appear only labelled as such.
2. One rate for all counties means cross-county population-equivalence
   differences reflect modelled fatality-equivalents, not differing
   valuations of residents. Say so where the split is shown, so no map
   can be read as valuing some communities' lives above others'. This is
   the ethical core: the uniform rate is an *egalitarian* convention, and
   the atlas must not let its presentation imply the opposite.
3. The rate is a policy parameter, not a measurement. National totals are
   fragile to it (sensitivity scenarios $113B–$194B/yr across $0-to-double
   VSL) while ranks are comparatively robust. Totals therefore never
   appear without the split; scenario ranges are labelled parameter
   sensitivity, never confidence intervals (§6).
4. **Reporting standard:** every EAL figure shows or is immediately
   accompanied by total; buildings; population equivalence *with
   fatality-equivalents/yr beside the dollars*; agriculture; universe/
   denominator; and the rate at first use per surface. Where space
   genuinely prevents the split (a choropleth fill), the surface labels
   the quantity honestly ("total EAL incl. monetized
   fatality-equivalents") and points to the split. A claim like "the split
   is shown wherever EAL appears" may be made only when literally true on
   every surface, charts included — round 4 already forced this narrowing
   once; the spot-check should treat any re-widening as a major objection.

## 4. MAUP, ecological fallacy, and screening-level limits

County values average shoreline and inland, floodplain and high ground,
every neighbourhood at once. The modifiable areal unit problem (Openshaw
1984, *The Modifiable Areal Unit Problem*, CATMOG 38 — verified this
round) names the two mechanisms: the *scale effect* (results change with
unit size) and the *zoning effect* (results change with boundary placement
at fixed scale). Counties are arbitrary, historically inherited areal units
for hazard processes that follow watersheds and coastlines, so both effects
are live: tract-level analysis would reorder places, and the atlas — which
uses the county table only — cannot bound that reordering from its own
data. The related ecological fallacy forbids reading county vulnerability/
resilience averages as neighbourhood or household attributes.

Therefore the atlas is a **screening layer**: fit for broad nationwide
comparison and for deciding where to look closer, unfit for classifying a
home, street, school, or neighbourhood, and unfit as a substitute for
localized risk assessment — which is also FEMA's own stated terms of use
as recorded in `docs/methodology.md` §7.2. Language discipline follows:
no "deep dive" for a county-level case study unless the tract-level limit
travels in the same sentence (round-4 minor N4-4; `STATUS.md` implies the
sweep was done — the spot-check must verify the app subtitle, the flagship
surface, specifically). Suffolk is a county-level case study demonstrating
how exposure can drive national rank while per-resident EAL ($210 vs median
$564, #3,129 of 3,232) sits below the county median; it is not evidence
about any Suffolk neighbourhood, and no sentence may let it be read as such.

Normalization is part of this section, not a cosmetic extra. Absolute EAL,
EAL per resident, and EAL per building value answer different questions
(concentration vs population-relative burden vs loss-proneness of exposed
stock), and the sensitivity result is the finding: absolute-vs-per-capita
Spearman ρ = −0.233 with zero top-100 overlap; Suffolk #68 of 3,232
absolute → #3,129 per-capita. No absolute ranking publishes without a
normalized companion or an explicit absolute-only warning on the same
surface; per-building-value is never labelled FEMA's `ALR_*` loss rate
(which uses hazard-specific exposed value), and prose must not imply a
loss-rate view exists in the app when it does not. The two distinct
correlations that both round to ρ = 0.963 (total-vs-buildings 0.96308;
composite-vs-EAL 0.96318, per round-4 recomputation) need their one-clause
coincidence note wherever both appear, or a sharp reader will correctly
suspect a copy-paste error (N4-6).

## 5. Sensitivity as robustness, not validation (GAO / OECD)

GAO's review of the NRI (GAO-26-107894, *Disaster Risk: Improvements Needed
to Enhance FEMA's National Risk Index*, September 2026 — verified this
round from GAO's highlights and full report) found FEMA "did not
consistently use sensitivity analyses to verify the model's outputs or
inform significant changes to data sources and methodologies," recommended
conducting and disclosing such analyses for significant changes, and
maintained that recommendation over DHS non-concurrence. The OECD/JRC
handbook independently makes uncertainty/sensitivity analysis a required
construction step for composite indicators: sensitivity analysis apportions
output variation to assumptions; uncertainty analysis quantifies overall
variation in scores/ranks; together they gauge robustness and transparency
(verified this round via the EC Knowledge4Policy toolkit).

The atlas's sensitivity layer (ranking basis, hazard scope, EAL
composition/VSL scenarios, universe choice, rating-vs-percentile views;
pairwise-complete, missing excludes rather than zero-fills) is *choice
sensitivity on published outputs*. It demonstrates which atlas conclusions
survive reasonable alternative choices (Suffolk flood rank #33 under both
universes; ranks robust to VSL) and which do not (national totals fragile
to VSL; absolute vs per-capita rankings near-orthogonal). That is
interpretive robustness. It is **not validation**: no independent data
source has been compared, FEMA's hazard/exposure/loss models have not been
re-run, and sensitivity of *derived* quantities says nothing about the
accuracy of *inputs*. The words "validated," "verified against reality,"
and "confirmed" are therefore banned for model outputs and permitted only
for arithmetic recomputation. Equally banned: prediction language. The NRI
is a present-day, historically informed baseline that does not account for
future climate conditions (FEMA's stated position, recorded in
`docs/methodology.md`); despite "Climate" in the atlas title, no score is a
projection, trend, or event attribution, EAL is a long-run modelled average
(not next year's bill, not a premium, not a payout ledger), and
cross-version score changes mix method/input changes (v1.20 changed the
social-vulnerability source to Census Community Resilience Estimates;
resilience is FEMA-modified BRIC — hence `SOVI_SCORE` is never labelled
SoVI or SVI) and are never a risk trend. A spot-check finding of
validation/prediction/trend language in any draft is a major objection even
if every number beside it is right, because it misstates the epistemic
status of the whole product. Drafts currently claim "interpretive
robustness, not validation" (`STATUS.md`); verify, don't trust.

## 6. Uncertainty without confidence intervals

FEMA publishes no confidence intervals in the county table, and none can be
manufactured downstream: there is no sampling distribution to bootstrap,
because the inputs are modelled surfaces and historic-loss ratios, not a
probability sample of counties. Inventing intervals (e.g. ±x% bands dressed
as 95% CIs) would be fabrication. The honest uncertainty apparatus is
therefore fourfold:

1. **External magnitude context.** Flood-loss research shows absolute
   expected-annual-damage estimates can vary several-fold under alternative
   assumptions while relative comparisons are stabler: de Moel, Bouwer &
   Aerts (2014, *Science of the Total Environment* 473–474:224–234,
   doi:10.1016/j.scitotenv.2013.12.015 — verified this round) found a 90%
   percentile range from ~8× below to ~4.5× above the median EAD in a
   Dutch dike-ring Monte Carlo, driven mainly by depth–damage curves,
   flood probability, and flood-wave duration. This is cited as *context
   for humility about absolute dollars*, never as an interval for any NRI
   county — transferring a Dutch dike-ring uncertainty range onto Suffolk
   would itself be a methodological error, and the spot-check should
   reject any such transfer.
2. **Rounding as precision discipline.** Percentiles 1 dp; money 3
   significant figures; shares 1 dp with denominator named (components
   summing to 100.1% carry an adjacent rounding note); fatality-equivalents
   2–3 s.f. as "expected … per year"; correlations/Gini/concentration
   2–3 s.f. maximum. Exact dollars/raw floats only in labelled audit
   tables. Displayed precision exceeding defensible precision is a defect
   even when the extra digits are arithmetically exact.
3. **Robust-vs-fragile reporting.** Every headline states, or points to,
   what it is robust to and what it is fragile to (§5): ranks robust to
   universe and VSL choice; totals fragile to VSL; absolute rankings
   fragile to normalization basis. Neighbouring-rank differences are noise
   and must be described as such.
4. **Structural uncertainty disclosure.** Mixed periods of record (173-year
   East-coast hurricane record to single-year probability datasets;
   ice-storm input ending 2014), differing consequence coverage by hazard
   (drought agriculture-only; 8 of 18 hazards exclude agriculture),
   compound-hazard double-counting/cascading-failure gaps (hurricane +
   coastal + inland + wind silos; combined flood excludes
   hurricane-attributed flood damage), and version sensitivity are stated
   where a ranking could mislead, not buried in a single limitations page
   no draft reader reaches. Uncertainty sections in every draft (round-4
   condition 6, closed) must survive into publishable text.

## 7. Accessibility: the contrast impossibility, stated honestly

Reference standard: WCAG 2.2 — SC 1.4.1 Use of Color (colour never the only
means of conveying information), SC 1.4.3 Contrast (Minimum) (4.5:1 normal
text, 3:1 large text), SC 1.4.11 Non-text Contrast (3:1 against adjacent
colours for graphical objects needed to understand content) — verified this
round from W3C's Understanding document for SC 1.4.11. Cartographic
baseline: ColorBrewer's tested sequential schemes with colourblind-safe
filtering (Brewer & Harrower; Harrower & Brewer 2003, *The Cartographic
Journal* — existence verified this round; full bibliographic details
**[unverified this round]** beyond that).

The impossibility argument is arithmetic, not excuse-making: adjacent-step
3:1 across a k-bin ramp requires end-to-end luminance ratio 3^(k−1); for
7 bins that is 3^6 = 729:1, while sRGB offers at most ≈21:1. No ramp with
more than 3 bins can meet adjacent 3:1 throughout. Current state per
`STATUS.md`/`docs/methodology.md` §10: app text ≥5.7:1, pressed toggle
8.8:1, hatches 4.6–5.7:1 (all passing their thresholds); ramp adjacent
contrast improved to min ~1.36–1.54:1 across surfaces (documented, weakest
pairs named). The impossibility excuses adjacent-step 3:1; it does not
excuse failing to maximize separation or to provide redundant encodings,
which are therefore mandatory: numbered legend bins with numeric ranges,
rating words beside percentiles, exact values via tooltip/search/report
card/table, no-data distinguished by pattern angle + wording (not hue
alone), selected states by weight/ring (not colour alone), and in-image
title/universe/legend/no-data/attribution on static PNGs, because a
detached LinkedIn attachment must remain interpretable without its caption.

Honest verdict that must stay in the docs until a perceptually uniform,
CVD-tested sequential ramp replaces the current navy→teal→amber→red ramp
(whose luminance peaks mid-scale, so greyscale order of top bins is not
monotonic): **not colourblind-safe as a standalone encoding**, and never
"WCAG compliant" — a computed check is not a user test and not a
conformance claim. Contrast ratios are never rounded up across a threshold
(4.499:1 fails 4.5:1). CVD simulation ΔE values (protanopia/deuteranopia/
tritanopia, weakest pair named) must be recomputed from final hex values
after any regeneration; stale §10 numbers after a palette change are a
major objection because they convert an honest limitation into a false
measurement claim.

**Concession:** none of this substitutes for seeing the app rendered.
`STATUS.md` records jsdom execution of the real app code+data (3,232
geometries exact: 3,144 coloured + 88 hatched; legend, Suffolk card/search/
metric-switch working; 0 console errors) but full-page layout and mobile
390px remain *not* visually verified, territory insets (PR/VI/GU/MP/AS) are
near-invisible dots at default zoom, and the pre-load metric click shows a
"—" legend. Code-path confidence is not visual QA evidence. Until
managed-browser desktop + mobile screenshots are committed and defects
fixed or documented, condition 4/8 closure claims must not be made — this
is the single largest remaining evidence gap and the defence does not
paper over it.

## 8. Reproducibility and attribution

Reproducibility standard (evidenced, not asserted): pinned source (FEMA NRI
v1.20, December 2025; dataset URL; verification date 2026-12-23 with
original download date honestly recorded as not recorded; SHA-256 of every
pinned input, e.g. county CSV `f6640493…ab50` as re-verified in round 4);
environment (Python 3.12.3; exact dependency pins; app CDN libraries at
exact versions — vendoring for offline reproducibility remains optional
future work and must be described as such); run order listing every script
in `scripts/`, `analysis/`, `tests/` with inputs → outputs in executable
order, hand-maintained narrative docs flagged with the JSON they must be
re-checked against after any rerun; determinism guards (tests asserting
3,232 drawn / 3,144 scored / 88 no-score, component sums, denominator
strings, attribution presence, grep guards over `analysis/*.py` as well as
`scripts/*.py` and the app — no `RISK_SPCTL` reads, no unlabelled
`fillna(0)`, no false unknown/lower-bound phrasing); and a frozen snapshot
identifiable as the exact file set audited, with post-freeze fixes
restarting verification of affected conditions. Suite state 42/42
(`STATUS.md`) closes round-4's red-suite blocker (N4-3b) *only if* the
spot-check re-runs it green on the frozen snapshot; a reported pass is not
a pass.

Attribution, exact wording, every publishable surface including chart
images and analysis docs that leave the repo — paraphrase does not close
the condition:

> This product uses the Federal Emergency Management Agency's National
> Risk Index dataset API or downloadable datasets but is not endorsed by
> FEMA. The Federal Government or FEMA cannot vouch for the data or
> analyses derived from these data after the data have been retrieved
> from the Agency's website(s).

Beside it, each surface separates "FEMA did" (frequency/probability,
exposure, loss ratios, EAL, vulnerability/resilience adjustment, scores,
ratings) from "this atlas did" (rankings, denominators, combined-flood
grouping, normalization, sensitivity, visualization). Derived quantities
are labelled derived; no atlas number is dressed as a FEMA field. Drafts
carry DRAFT banners and placeholders only in internal checklists
(approval-gated); any placeholder in publishable text, and any stale
status/roadmap describing a project that no longer exists (N4-3), remain
reject-worthy because an employer reads those surfaces first.

## 9. Pre-emptive answers to likely fatal/major objections

**F1. "You zero-filled missing coastal data to rank inland counties."**
No. 2,644 Not Applicable counties are inland-only by definition (§1.2),
labelled as such; genuinely missing components are `null` and
`fillna(0)` is banned and test-guarded. Falsifier: produce one pipeline
zero-fill of a missing (non-NA) component, or one surface dropping the
inland-only label. Either is fatal and conceded in advance.

**F2. "Territory counties have no risk score, so including them anywhere
is inconsistent."** It would be inconsistent to include them in a *score*
ranking; they are hatched there. Their flood EAL is published, so excluding
them from an *EAL* ranking would require the false premise round 4 deleted.
Different estimands, different universes, each labelled (§1). Falsifier:
one surface colouring/ranking the 88 by risk score, or excluding them from
an EAL total while calling it national.

**F3. "$66.3B is a lower bound / understated because coastal is missing."**
False in the pinned data: coastal EAL is published for all 588 counties
where it applies (500 scored + 88 territory); the remaining 2,644 are Not
Applicable. $66.3B/43.1% is the exact sum/share under estimand A.
Falsifier: name one county with applicable-but-unpublished coastal EAL.

**F4. "Two flood totals ($66.3B and $65.9B) = the round-4 dual-universe
defect persists."** Only if both appear as headlines. $66.3B/43.1% (3,232)
is the sole headline; $65.9B/43.9% may appear only as labelled
scored-universe robustness. Falsifier: one unlabelled or headline use of
the scored form, or one "national" attached to it. That is major, conceded.

**F5. "Percentile 97.3 / #85 / Relatively High is cherry-picked framing."**
All three are FEMA's own representations, shown together with denominator;
rating bands are value-cut, not quintiles (§2); Suffolk is not upgraded to
Very High (17 counties). Falsifier: one surface with percentile but no
denominator/rating, quintile language, or upgraded rating.

**F6. "EAL dollars imply property damage / price lives."** Split shown,
fatality-equivalents beside dollars, $13.7M rate and DOT risk-reduction
meaning stated, uniform-rate egalitarian note present (§3). Falsifier: one
publishable EAL figure without split-or-honest-label, or "damage" language
for total EAL. Major, conceded — including chart PNGs detached from text.

**F7. "Sensitivity analysis is being sold as validation."** Claimed only
as interpretive/choice robustness, per GAO-26-107894's framing of what
sensitivity analysis is for and OECD/JRC Step 7 (§5). Falsifier: one
"validated/confirmed/predicts/trend" claim for model outputs in publishable
text. Major, conceded.

**F8. "County ranks imply neighbourhood/home risk."** Screening-layer
language, MAUP/ecological-fallacy limits travelling with the case study, no
"deep dive" (§4). Falsifier: one neighbourhood classification or unqualified
deep-dive claim, app subtitle included. Major if in headline surfaces.

**F9. "No confidence intervals = uncertainty hidden."** No CI exists to
report; fabricating one would be worse. Uncertainty is carried by rounding
discipline, robust/fragile statements, de Moel et al. magnitude context
(not transferred as an interval), and structural disclosure (§6).
Falsifier: one scenario range labelled as a CI, or one exact-dollar headline.

**F10. "Ramp fails 3:1, so accessibility claim is false."** No compliance
claim is made; adjacent 3:1 is mathematically impossible for 5–8 bins
(§7), separation is maximized and documented, redundant non-colour
encodings are present, verdict "not colourblind-safe as standalone" stays.
Falsifier: one "colourblind-safe"/"WCAG compliant" claim, stale contrast
numbers after regeneration, or a legend without numbers/ranges. The
*visual-QA* gap (desktop/mobile rendering, inset visibility, RESL display,
pre-load legend) is separately conceded as open — it blocks a clean
publish verdict until evidenced, and no methodology argument closes it.

**F11. "Attribution paraphrased / placeholders / stale status."** Exact
FEMA wording everywhere, placeholders checklist-only, STATUS/README current
(§8). Falsifier: one deficient chart/doc, one publishable placeholder, one
completed item listed as pending. Major, conceded.

**F12. "Climate title implies forecast."** Historical-baseline disclaimer
travels with the title's implication; no projection/trend/attribution
claim (§5). Falsifier: one forward-looking claim blended into FEMA scores.

## 10. Acceptance checklist for the spot-check

No claim passes with a fatal/major objection open. The spot-check should
verify each item on the frozen snapshot by recomputation, grep, or visual
inspection — not by accepting this note or `STATUS.md` as evidence.

- [ ] Estimand A everywhere: combined flood $66.3B/yr = 43.1%, median share
  42.1%, Suffolk #33 of 3,232; scored form only as labelled robustness;
  "unknown coastal / lower bound / at least" grep clean project-wide.
- [ ] Taxonomy intact: 2,644 inland-only labelled; 88 territory in EAL,
  hatched on score surfaces, extra-caution flagged; 64 No-Rating 0.0 never
  ranked as low risk; blank components `null`, no unlabelled `fillna(0)`
  in `scripts/`, `analysis/`, app (AST/grep guard re-run).
- [ ] Every rank/percentile with denominator + basis + rating word;
  hurricane score n=2,397 vs EAL n=2,485 both labelled; tie note wherever
  ≥99.9 ranked; no quintile/upgrade/probability/ratio language;
  `RISK_SPCTL` quarantine-only.
- [ ] Every EAL figure split (B/P-with-fatality-equivalents/A) or honestly
  labelled with pointer; $13.7M rate at first use; no "damage" for total
  EAL; Suffolk $193M total vs $192M buildings-only never conflated.
- [ ] Absolute rankings paired with normalized companion or absolute-only
  warning; ρ = −0.233 / zero top-100 overlap / small-denominator warning
  present; ρ = 0.963 coincidence clause present; no loss-rate view implied.
- [ ] Sensitivity claimed as robustness only; no validation/prediction/
  trend/SoVI/SVI language; historical-baseline disclaimer present.
- [ ] Rounding rule uniform (incl. RESL 94.1 display fix or documented
  rounding mode); exact dollars audit-only; scenario ranges never CIs.
- [ ] Accessibility: text ≥4.5:1, hatches/toggles as documented, ramp
  adjacent minima + CVD weakest pairs recomputed from final hex, numbered/
  ranged legends, no colourblind-safe/WCAG-compliant claim.
- [ ] **Visual QA evidence committed** (managed-browser desktop + mobile,
  territory insets, patch counties, legend, report card); inset visibility,
  RESL display, pre-load legend defects fixed or documented. *Until this
  box is ticked with screenshots, the correct verdict remains
  reject-narrowly regardless of all boxes above.*
- [ ] Exact FEMA attribution on every publishable surface incl. all 9 PNGs;
  "FEMA did / atlas did" split present; zero publishable placeholders;
  STATUS/README current; suite re-run green on frozen snapshot (42/42 or
  successor count stated).
- [ ] Reproducibility: hashes, pins, run order, hand-maintained-doc flags
  current; frozen snapshot identifiable.
- [ ] User approval in main chat for drafts, links, license, and posting —
  unchanged gate; nothing external before it. If published with approval,
  propose stopping the hourly schedule.

## 11. Sources

Verified by web search in this round (2026-12-23) unless marked otherwise.
URLs are given only where returned verbatim by search or already pinned in
project docs; no DOI is asserted beyond those verified.

- FEMA. *National Risk Index Data* (v1.20, December 2025) — dataset, data
  dictionary, glossary, metadata, technical documentation, FAQ; and
  *National Risk Index Data: Methodology and Hazards Overview* (December
  2025), EAL/percentile-score definitions.
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
- Zuzak, C., Mowrer, M., Goodenough, E., Burns, J., Ranalli, N., &
  Rozelle, J. (2022). The National Risk Index: Establishing a nationwide
  baseline for natural hazard risk in the US. *Natural Hazards*
  114:2331–2355. <https://doi.org/10.1007/s11069-022-05474-w>
- U.S. GAO (2026). *Disaster Risk: Improvements Needed to Enhance FEMA's
  National Risk Index* (GAO-26-107894, September 2026): sensitivity
  analyses not consistently conducted/disclosed for significant changes;
  recommendation maintained over DHS non-concurrence.
  <https://www.gao.gov/products/gao-26-107894>
- OECD/European Commission JRC (2008). *Handbook on Constructing Composite
  Indicators: Methodology and User Guide*: ten-step construction incl.
  missing-data treatment, normalisation, weighting/aggregation, and
  uncertainty/sensitivity analysis (Step 7). DOI as pinned in project docs:
  <https://doi.org/10.1787/9789264043466-en> **[handbook existence and
  step structure verified this round; DOI taken from `docs/methodology.md`,
  not re-resolved this round]**
- Rubin, D. B. (1976). Inference and missing data (MCAR/MAR/MNAR typology);
  Little, R. J. A., & Rubin, D. B. (2019). *Statistical Analysis with
  Missing Data* (3rd ed.). **[verified this round as to existence,
  typology, and MAR/MNAR untestability; no URL asserted]**
- U.S. DOT (2021). *Departmental Guidance: Treatment of the Value of
  Preventing Fatalities and Injuries* (VSL as valuation of risk reductions,
  not of life; $13.7M 2024 base year, $14.2M 2025). OMB Circular A-4
  referenced therein **[A-4 current text unverified this round]**.
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. CATMOG 38,
  Geo Books. **[verified this round]**
- de Moel, H., Bouwer, L. M., & Aerts, J. C. J. H. (2014). Uncertainty and
  sensitivity of flood risk calculations for a dike ring in the south of
  the Netherlands. *Science of the Total Environment* 473–474:224–234.
  <https://doi.org/10.1016/j.scitotenv.2013.12.015>
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2* — SC 1.4.1,
  1.4.3, 1.4.11; Understanding SC 1.4.11 Non-text Contrast.
  <https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html>
- Brewer, C. A., & Harrower, M. *ColorBrewer* (tested sequential/diverging/
  qualitative schemes, colourblind-safe filtering); Harrower & Brewer
  (2003), *The Cartographic Journal*. **[existence verified this round;
  full bibliographic details unverified this round]**
- Composite-validity / vulnerability literature cited in
  `docs/methodology.md` §11 (Cutter et al. 2003, 2014; Spielman et al.
  2020; Kerr, Malone & Holmes 2025; de Moel & Aerts 2011; Bao et al. 2024):
  **[unverified this round — not re-checked; rely on `docs/methodology.md`
  citations or re-verify before quoting in publishable text]**

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
