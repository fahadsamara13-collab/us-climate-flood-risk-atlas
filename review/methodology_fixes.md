# Methodology Fixes — Evidence-Based Response to Red-Team Objections #2, #3, #4, #6, #8, #9, #11

**Project:** U.S. Climate & Flood Risk Atlas
**Dataset pinned:** FEMA National Risk Index (NRI) v1.20, December 2025, county table
(`data/NRI_Table_Counties.csv`, 3,232 rows × 465 fields)
**Date:** 2026-12-23
**Scope of this document:** exact, publishable wording and display rules that close the
methodology objections. It does **not** close red-team #1 (original analysis layer),
#5 (normalization views in the app), #7 (geometry/coverage), #10 (reproducibility
packaging), or #12 (second red-team pass on publishing text). No claim ships externally
until the fatal objections are closed and the user approves publication.

All counts below were recomputed from the pinned CSV on 2026-12-23. External sources
were checked on the web on the same date; URLs are given for every citation. Nothing
here is cited from memory alone.

---

## 0. Resolution of the `RISK_SPCTL` question (red-team #2) — read this first

### Verdict

**The dictionary definition is "state percentile"; the values in the v1.20 county
extract are not state percentiles. They are an exact duplicate of the national
`RISK_SCORE`. The field is quarantined: it must not be displayed, mapped, charted, or
quoted anywhere in this project until FEMA publishes a corrected extract.**

### Evidence

1. **Official definition.** FEMA's v1.20 data dictionary (`data/NRIDataDictionary.csv`,
   Sort = 22) defines `RISK_SPCTL` as "National Risk Index – State Percentile –
   Composite", in the same field family as `EAL_SPCTL`, `SOVI_SPCTL`, and
   `RESL_SPCTL`, each defined as a state percentile. The December 2025 (v1.20) data
   dictionary, glossary, metadata, technical documentation, and FAQ are the documents
   FEMA lists for this release on its dataset page:
   <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>.
   FEMA describes the NRI on that page as "a baseline risk measurement for each United
   States county and U.S. Census tract."

2. **The values cannot be state percentiles.** In the pinned extract,
   `RISK_SPCTL == RISK_SCORE` exactly (maximum absolute difference 0.0) for all
   **3,144** counties that have a composite score. A within-state percentile cannot
   equal the national percentile for every county in every state.

3. **The sibling fields behave as documented, which isolates the anomaly.**
   `EAL_SPCTL` and `RESL_SPCTL` reproduce exactly as (ascending rank of the underlying
   value within the state) / (number of counties in the state) × 100 for every row
   (max deviation < 10⁻¹⁵). `SOVI_SPCTL` likewise differs from `SOVI_SCORE`
   (max difference 62.3 points). Only `RISK_SPCTL` is duplicated. This is consistent
   with a field-population error in the composite-risk state-percentile column of this
   extract, not with a redefinition of the field.

4. **Worked check — Suffolk County, NY.** Suffolk's `RISK_VALUE` ranks 57th of New
   York's 62 counties in ascending order (6th highest), so a state percentile computed
   the same way as `EAL_SPCTL`/`RESL_SPCTL` would be 57/62 × 100 = **91.9**, not the
   97.3 stored in both `RISK_SCORE` and `RISK_SPCTL`. The stored 97.3 is the national
   percentile: Suffolk ranks #85 of 3,144 scored counties nationally
   (3,144 − 85 + 1 = 3,060; 3,060/3,144 × 100 = 97.3).

5. **What we cannot determine from the file alone:** whether the duplication happened
   upstream at FEMA or in a downstream copy. The project therefore makes no accusation;
   it reports the discrepancy, quarantines the field, and (if a state view is ever
   needed) recomputes a clearly labelled atlas-derived state percentile from
   `RISK_VALUE` ranks within state, never presenting it as a FEMA field.

### Binding rules (fix for #2)

- Use **`RISK_SCORE` only** for the national composite percentile; hazard scores are
  `<HAZ>_RISKS`. Every percentile shown is national unless explicitly labelled
  otherwise.
- **`RISK_SPCTL` is banned** from app, charts, maps, tables, tests-as-documentation,
  and prose. (Code/test cleanup is owned by other agents; this document is the
  authority they implement against.)
- If a state comparison is shown, use `EAL_SPCTL` / `SOVI_SPCTL` / `RESL_SPCTL` (which
  validate) or an atlas-derived composite state rank labelled exactly:
  > "State rank derived by this atlas from FEMA `RISK_VALUE` (the published
  > `RISK_SPCTL` field in the December 2025 county extract duplicates the national
  > score and is not used). Suffolk County: 6th highest of 62 New York counties."
- Any future data refresh must re-run the equality check
  `max|RISK_SPCTL − RISK_SCORE|` and the rank-reproduction check for all four
  `*_SPCTL` fields before the field is un-quarantined.

---

## 1. What the literature and authoritative reviews say (basis for the fixes)

### 1.1 The NRI is a relative baseline, by design

Zuzak et al. (2022), the peer-reviewed description of the NRI by its FEMA authors,
define it as providing "a relative measurement of community-level natural hazard risk"
and "a baseline or minimal standard national level, multihazard, and multicomponent
measurement of natural hazard risk" (*Natural Hazards* 114:2331–2355,
<https://doi.org/10.1007/s11069-022-05474-w>). Expected annual loss (EAL) is built as
exposure × annualized frequency × historic loss ratio across 18 hazards, then combined
with social vulnerability and community resilience. A relative baseline supports
*comparison and screening*; it does not support absolute statements about a place's
danger, a property, or a future year. Every fix below follows from keeping the atlas
inside that design envelope.

### 1.2 Independent audit: sensitivity and application guidance are the weak points

The U.S. Government Accountability Office reviewed the NRI in *Disaster Risk:
Improvements Needed to Enhance FEMA's National Risk Index* (GAO-26-107894, September
2026, <https://www.gao.gov/products/gao-26-107894>). GAO found FEMA only *partially*
followed leading risk-assessment and information-quality practices: it did not explain
how users should apply NRI results (alone or with other FEMA tools) to decisions, did
not consistently use sensitivity analyses to show how methodological choices could over-
or under-estimate risk, and had no systematic user-feedback mechanism. For this atlas
the implication is direct: **we must supply the application guidance and sensitivity
views FEMA omits** — denominators, normalized companions, component splits, and
explicit "do not use for X" language adjacent to every number, not in a distant
footnote.

### 1.3 Dollar EAL dominates the composite and can hide vulnerability

Kerr, Malone & Holmes (2025, *Disaster Medicine and Public Health Preparedness*
23(2):171–182, <https://pubmed.ncbi.nlm.nih.gov/40186467/>) tested rural vs. urban
counties and found population-weighted average NRI scores of 54.9 (rural) vs. 89.1
(urban), driven mainly by far larger urban EAL (about $12M vs. $347M for the
population-weighted average county), while social vulnerability was the strongest
predictor of premature mortality and years of life lost. Their conclusion: the NRI
"primarily communicates the potential economic loss of counties due to natural
disasters and under-estimates public health-related vulnerability and resilience," and
planners unaware of this may overlook rural needs. This is the peer-reviewed basis for
red-team #5/#6 and for this atlas's rule that absolute EAL rankings always travel with
per-capita / loss-rate companions and a visible vulnerability/resilience context.
(Suffolk is the mirror image of the rural case: huge absolute EAL, below-median EAL
per resident — see §4.)

### 1.4 Social vulnerability and resilience indices are constructs, not measurements

The intellectual lineage matters for honest labelling:

- Social vulnerability indexing originates with Cutter, Boruff & Shirley (2003),
  "Social Vulnerability to Environmental Hazards," *Social Science Quarterly*
  84(2):242–261 (<https://doi.org/10.1111/1540-6237.8402002>), who built SoVI from
  county socioeconomic/demographic factors. **But v1.20 does not use SoVI:** FEMA's
  December 2025 metadata (in `data/`) states social vulnerability data are provided by
  the U.S. Census Bureau's **Community Resilience Estimates**, while community
  resilience comes from the University of South Carolina HVRI's 2020 **Baseline
  Resilience Indicators for Communities (BRIC)** in a FEMA-modified version. BRIC
  itself is documented in Cutter, Ash & Emrich (2014), "The geographies of community
  disaster resilience," *Global Environmental Change* 29:65–77
  (<https://doi.org/10.1016/j.gloenvcha.2014.08.005>), as a county metric across six
  capitals (social, economic, housing/infrastructure, institutional, community,
  environmental) measuring *inherent* (pre-event) resilience.
- The validity literature warns against treating any such index as a precise quantity.
  Tate (2012) showed social-vulnerability index outcomes are sensitive to construction
  choices (indicator selection, transformation, normalization, weighting, scale);
  Spielman et al. (2020) found SoVI-type measures can be internally inconsistent, with
  multiple measurements of the same place from the same data yielding strikingly
  different results (<https://ideas.repec.org/a/spr/nathaz/v100y2020i1d10.1007_s11069-019-03820-z.html>).
  The OECD/JRC *Handbook on Constructing Composite Indicators* (2008,
  <https://doi.org/10.1787/9789264043466-en>) makes the general point: normalisation,
  weighting, and aggregation are judgement calls, so uncertainty and sensitivity
  analysis are required to show which scores/ranks survive reasonable alternative
  choices.

Atlas consequence: name the actual v1.20 inputs (Census Community Resilience Estimates;
FEMA-modified BRIC 2020), never call `SOVI_SCORE` "SoVI" or "CDC SVI", present
vulnerability/resilience as relative context that *adjusts* EAL (via the community risk
factor), and never as a verdict on a community's worth or capacity. Note also the
empirical oddity that `SOVI_SCORE` in v1.20 ranges from about 10.6 to 100 rather than
0–100, so it must not be described as a clean national percentile without qualification;
`RESL_SCORE`, by contrast, does reproduce as a national percentile rank over 3,144
counties. Display both with their FEMA rating labels and one decimal at most.

### 1.5 Historical baseline ≠ climate projection

FEMA's own statements in the federal record are unambiguous: NRI data "are derived
from probabilistic data sources or built from historic event and historic loss
information," provide "a baseline risk assessment," consider only primary hazard
occurrences, and "currently, the National Risk Index does not account for future
conditions or anticipated impacts due to climate change" (FEMA, Community Disaster
Resilience Zones / NRI request-for-information response, Federal Register,
<https://www.regulations.gov/document/FEMA-2023-0009-0001>). The v1.20 hazard inputs
confirm this: periods of record in `data/NRI_HazardInfo.csv` range from 1851–2024
(East-coast hurricane) to single-vintage probability datasets (2023/2024) and an
ice-storm record ending in 2014 (full table in §6). A "Climate Atlas" title therefore
requires a prominent historical-baseline disclaimer wherever the title appears, and any
forward-looking climate layer must be a separate, clearly labelled scenario — never
blended into FEMA scores.

### 1.6 County aggregation and the modifiable areal unit problem (MAUP)

Openshaw (1984, *The Modifiable Areal Unit Problem*, CATMOG 38) established that areal
units "are arbitrary, modifiable, and subject to the whims and fancies of whoever is
doing, or did, the aggregating," and that results change with both the scale and the
zoning of units. County choropleths inherit both effects plus the ecological fallacy:
a county value does not describe its neighbourhoods, tracts, or addresses. Flood risk
is especially ill-suited to county averaging because exposure concentrates in
floodplains, surge zones, and drainage paths that occupy small fractions of most
counties. The atlas therefore treats county results as a *screening* layer and bars
local claims until tract/NFHL-level analysis exists (red-team #9, §7 below).

### 1.7 EAL uncertainty is large; false precision is a scientific error

Flood-damage uncertainty studies consistently find order-of-magnitude spreads in
absolute expected annual damage: de Moel, Bouwer & Aerts (2014, *Science of the Total
Environment* 473–474:224–234, <https://doi.org/10.1016/j.scitotenv.2013.12.015>) found
a 90% range for expected annual damage from about 8× below to 4.5× above the median
for a Dutch dike ring, driven by depth–damage curves, flood probability, and flood-wave
duration; de Moel & Aerts (2011, *Natural Hazards* 58:407–425,
<https://doi.org/10.1007/s11069-010-9675-6>) found absolute damage estimates varying by
a factor of 5–6 under plausible assumptions, while *relative* changes were far more
robust. The NRI county table publishes no confidence intervals. The defensible response
is not to invent intervals, but to round aggressively (§8), prefer relative/comparative
statements, and state the uncertainty qualitatively next to the numbers.

### 1.8 Compound hazards: hazard silos vs. real events

Hurricane, coastal flooding, inland flooding, and strong wind are separate NRI hazard
types, but a single landfalling storm produces surge, rainfall flooding, river flooding,
and wind damage jointly, with nonlinear interactions (e.g., Bao, Xue & Warner 2024,
*Water Resources Research* 60, <https://doi.org/10.1029/2023WR036455>, on hurricane
compound flooding; Maduwantha et al. 2024, *Natural Hazards and Earth System Sciences*
24:4091–4107, <https://doi.org/10.5194/nhess-24-4091-2024>, on dependence among flood
drivers). Summing hazard EALs is FEMA's composite accounting convention; the atlas must
warn that (a) real compound events do not respect the silos, (b) overlap can double-
count some losses while cascading failures (power, transport, health) are largely
outside the accounting, and (c) "flood = inland + coastal" is an atlas-derived grouping
that still excludes hurricane-attributed flood damage.

---

## 2. Fix for #3 — Percentiles are ranks, not absolute risk

### Evidence in the pinned data

- Composite: 3,144 of 3,232 counties have a `RISK_SCORE`; 88 territory counties are
  "Insufficient Data" with no score. Ratings are **not** percentile quintiles:
  Very Low 1,345 counties (scores ≤ 42.8), Relatively Low 1,200 (42.8–80.9),
  Relatively Moderate 420 (81.0–94.3), Relatively High 162 (94.3–99.5),
  Very High only 17 (≥ 99.5). Suffolk at 97.3 is therefore correctly
  **"Relatively High," not "Very High"** — the rating bands concentrate at the top
  because they are cut from the skewed distribution of risk *values*, not from equal
  percentile slices.
- A percentile difference is not a risk ratio: the gap between the 97.3rd and 90th
  percentile counties in dollars can be larger than the entire EAL of a median county.
  Compare dollars, loss rates, or ranks — never percentile ratios.

### Exact wording to use (copy-paste)

First use in any output:

> "Scores are national percentile ranks among the 3,144 U.S. counties FEMA could score
> in the December 2025 National Risk Index (88 territory counties have insufficient
> data). A score of 97.3 means the county's modeled risk value is higher than about
> 97.3% of scored counties. It is a rank, not a probability, not a percentage of land
> or residents affected, and not a forecast."

Suffolk sentence:

> "Suffolk County, New York, sits at the 97.3rd percentile of U.S. counties in FEMA's
> modeled composite risk index (rank #85 of 3,144 scored counties), which FEMA rates
> 'Relatively High' — only 17 counties nationally reach 'Very High.'"

Banned phrasings (non-exhaustive): "97.3% risk", "97% chance of disaster",
"among America's most dangerous counties" without the rank/denominator/rating in the
same sentence, "twice as risky" from percentile ratios, upgrading any FEMA rating label.

### Display rule

Every percentile appears with (i) the word "percentile" or "rank #k of n", (ii) its
denominator, and (iii) FEMA's rating label. Map legends read "National percentile rank
(0–100), relative — not a probability."

---

## 3. Fix for #4 — Denominators next to every hazard score

### Recomputed denominators (v1.20 county table, 3,232 rows)

"Score present" counts non-null `<HAZ>_RISKS`. Note the trap: for several hazards,
counties rated **"No Rating" carry a score of exactly 0.0** (e.g., 64 of the 500
coastal-flooding scores). Those zeros are placeholders, not measured lowest risk, and
must render as no-data. "Rated" counts the five FEMA rating classes.

| Hazard | Prefix | Score present | Rated (5 classes) | No Rating (score = 0) | Not Applicable | Insufficient Data |
|---|---|---:|---:|---:|---:|---:|
| Avalanche | AVLN | 684 | 684 | 0 | 2,548 | 0 |
| Coastal Flooding | CFLD | 500 | 436 | 64 | 2,644 | 88 |
| Cold Wave | CWAV | 3,144 | 3,077 | 67 | 0 | 88 |
| Drought | DRGT | 3,144 | 2,760 | 384 | 0 | 88 |
| Earthquake | ERQK | 3,144 | 3,137 | 7 | 0 | 88 |
| Hail | HAIL | 3,144 | 3,126 | 18 | 0 | 88 |
| Heat Wave | HWAV | 3,114 | 3,062 | 52 | 0 | 118 |
| Hurricane | HRCN | 2,397 | 2,230 | 167 | 747 | 88 |
| Ice Storm | ISTM | 3,001 | 3,001 | 0 | 231 | 0 |
| Inland Flooding | IFLD | 3,144 | 3,140 | 4 | 0 | 88 |
| Landslide | LNDS | 3,144 | 3,144 | 0 | 0 | 88 |
| Lightning | LTNG | 3,144 | 3,144 | 0 | 0 | 88 |
| Strong Wind | SWND | 3,144 | 3,121 | 23 | 0 | 88 |
| Tornado | TRND | 3,144 | 3,144 | 0 | 0 | 88 |
| Tsunami | TSUN | 65 | 65 | 0 | 2,805 | 362 |
| Volcanic Activity | VLCN | 307 | 283 | 24 | 2,872 | 53 |
| Wildfire | WFIR | 3,144 | 3,143 | 1 | 0 | 88 |
| Winter Weather | WNTW | 3,142 | 3,108 | 34 | 2 | 88 |
| **Composite** | — | **3,144** | **3,144** | **0** | **0** | **88** |

Two denominators that are routinely confused, using Suffolk coastal flooding:
`CFLD_RISKS = 98.6` is a percentile over the **500** counties with a coastal-flooding
score (rank #8 of 500; 436 rated + 64 zero-score "No Rating"), while Suffolk's
coastal-flood EAL of $25.3M/yr ranks **#4 of the 588** counties that have a
`CFLD_EALT` value. Both statements are true; mixing their denominators is not.

### Exact wording to use

Template for any hazard score:

> "[County] scores at the [x.x]th percentile for [hazard] among the [n] counties FEMA
> scored for that hazard (FEMA rating: '[label]'). Counties where the hazard does not
> apply, or where data are insufficient, have no score and are shown as no-data — not
> as low risk."

Suffolk coastal-flooding sentence:

> "For coastal flooding, Suffolk is at the 98.6th percentile among the 500 counties
> with a coastal-flooding score (rank #8; FEMA rating 'Very High'); its modeled
> coastal-flood expected annual loss, about $25.3M/yr, is the 4th largest among the
> 588 counties with a coastal-flood loss value. The other ~2,700 counties are mostly
> inland counties where FEMA does not score this hazard at all."

### Display rules

- Hazard switcher, legend, tooltip, report card, and chart titles all carry
  "n = [score-present count] scored counties" for the active hazard.
- "Not Applicable", "Insufficient Data", and "No Rating" (including score = 0.0
  placeholders) share one visually distinct no-data treatment (neutral grey/hatch),
  never a colour on the risk ramp, with a legend entry naming all three.
- Rankings state their basis and denominator: "by EAL, #4 of 588 with values" vs.
  "by score, #8 of 500 scored" are different claims and must not be merged.

---

## 4. Fix for #6 — EAL composition and the $13.7M population equivalence

### What EAL actually sums

For each hazard, EAL = exposure × annualized frequency (or annual probability) ×
historic loss ratio, computed separately for three consequence types and summed:

- **Buildings** (`*_EALB`): modeled building-value loss, $/yr.
- **Agriculture** (`*_EALA`): modeled agricultural-value loss, $/yr (only 10 of 18
  hazards model agriculture; drought models agriculture only).
- **Population equivalence** (`*_EALPE`): expected fatalities/injuries
  (`*_EALP`, in fatality-equivalents per year) monetized at **$13.7 million per
  fatality-equivalent** — i.e., per expected fatality or per ten expected injuries —
  in December 2024 dollars. The ratio is exactly recoverable from the pinned table
  (Suffolk: `EAL_VALPE / EAL_VALP` = $13,700,000.05). The $13.7M figure is the U.S.
  Department of Transportation value of a statistical life (VSL) for a 2024 base year
  (DOT VSL guidance: <https://www.transportation.gov/sites/dot.gov/files/2021-03/DOT%20VSL%20Guidance%20-%202021%20Update.pdf>;
  the $13.7M figure for a 2024 base year is also reported in the peer-reviewed VSL
  literature, e.g. *Journal of Benefit-Cost Analysis*:
  <https://www.cambridge.org/core/journals/journal-of-benefit-cost-analysis/article/income-growth-and-the-vsl-evidence-from-three-waves-of-stated-preference-surveys-in-the-czech-republic/325AA4BD722AF06BA4E293B418F2FF4D>).
  VSL is a benefit–cost accounting convention — society's willingness to pay for small
  reductions in fatality risk aggregated to one expected fatality — **not** a price on
  any person's life, not compensation, and not money anyone pays or receives.

Nationally (sum over 3,232 counties), modeled EAL is about **$154B/yr**, of which
buildings ≈ $108B, population equivalence ≈ $40.7B (≈ 2,970 fatality-equivalents/yr),
and agriculture ≈ $4.82B. Roughly a quarter of the headline "loss" is therefore
monetized deaths/injuries, and any chart that labels the total simply "property loss"
or "economic damage" is wrong.

### Suffolk worked example (the numbers that may be published)

| Component | Value | Share of total |
|---|---:|---:|
| Buildings | $277M/yr | 86.6% |
| Population equivalence (2.94 fatality-equivalents/yr × $13.7M) | $40.3M/yr | 12.6% |
| Agriculture | $2.74M/yr | 0.85% |
| **Total EAL** | **$321M/yr** | 100% |

Heat wave is the extreme case that proves why the split matters: Suffolk heat-wave EAL
is $6.73M/yr, of which building loss is **$9/yr**, agriculture about $20,000/yr, and
population equivalence $6.71M/yr (0.490 fatality-equivalents/yr). A bar chart ranking
"heat-wave loss" beside "flood loss" without the split silently compares deaths with
roofs.

Also locked: inland-flooding EAL for Suffolk is **$193M/yr total** ($191.6M buildings
only). "$192M" may only ever appear labelled as building-only. Flood combined
(inland + coastal) is $219M/yr, 68.2% of Suffolk's total EAL — an atlas-derived sum
that excludes hurricane-attributed flood damage (see §1.8).

Exposure context that must accompany Suffolk's absolute numbers (red-team #5 interface):
total EAL $321M/yr ranks #68 of 3,232 counties, but EAL per resident is about
**$210/yr**, below the national county median of about **$564/yr** (mean ≈ $746/yr;
median over all 3,232 counties — state the basis when quoting). Suffolk's rank is
driven by 1.52 million residents and very large exposed building value, buffered by
relatively low social vulnerability (score 21.6, "Relatively Low"; state percentile
7.3) and very high community resilience (score 94.1, "Very High"; state percentile
91.9), which together scale its EAL down by about 11% via the community risk factor
(0.892) to a risk value of about $286M/yr.

### Exact wording to use

First use of any EAL total:

> "Expected annual loss (EAL) is FEMA's modeled long-run average loss per year. It
> sums three unlike things: building damage, agricultural loss, and expected deaths
> and injuries converted to dollars at $13.7 million per fatality-equivalent (the
> federal value-of-statistical-life convention; ten injuries count as one
> fatality-equivalent). It is not a prediction for next year — most years lose far
> less, and a catastrophic year can lose many times the average."

Suffolk sentence:

> "Suffolk County's modeled expected annual loss is about $321M/yr: roughly $277M
> buildings, $40.3M population equivalence (about 2.9 expected fatality-equivalents a
> year, monetized — not property damage), and $2.7M agriculture. Inland flooding
> alone accounts for about $193M/yr of the total."

Heat-wave sentence (use whenever heat EAL is shown):

> "Heat-wave 'loss' in this dataset is almost entirely monetized mortality: in Suffolk
> County, $6.71M of the $6.73M/yr heat-wave EAL is population equivalence (about 0.49
> expected fatality-equivalents a year); modeled building loss is $9 a year."

### Display rules

- Every EAL figure is labelled total / buildings / population-equivalence / agriculture.
  Stacked bars use the three components with a legend that spells out the $13.7M
  convention; population equivalence gets a visually distinct treatment (e.g., hatch or
  separate panel) and is never merged silently into "damage."
- Fatality-equivalents (`*_EALP`) are shown alongside their dollar equivalence wherever
  space allows, so readers see people, not just dollars.
- Dollars are December 2024 dollars (Hazus 6.0 exposure; 2017 Census of Agriculture),
  stated once per output.

---

## 5. Fix for #8 (part 1) — "Climate" in the title, history in the engine

### Exact disclaimer (must appear wherever the project title or a headline claim appears)

Short form (map/app header, chart footers, social posts):

> "Historical baseline, not a climate forecast: scores are built mainly from past
> hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They
> do not project future climate conditions."

Long form (methods page, articles, report cards):

> "Despite 'Climate' in this atlas's title, the underlying FEMA National Risk Index is
> a present-day, historically informed baseline. FEMA states that the NRI is built
> from historic event/loss information and probabilistic models of current conditions
> and 'does not account for future conditions or anticipated impacts due to climate
> change.' Hazard records span very different periods (see table), exposure reflects
> current building stock and population, and no county score here is a climate
> projection, a trend, or an attribution of any single event to climate change.
> Forward-looking climate context, where shown, is a separate labelled scenario layer
> and is never blended into FEMA scores."

### Additional binding language

- Never write "climate risk is rising in county X" from NRI versions alone: version
  changes mix method/input changes with any real change (GAO-26-107894's sensitivity
  critique applies with full force to cross-version comparisons; v1.20 also changed
  the social-vulnerability source to Census Community Resilience Estimates).
- Cross-hazard comparisons carry the vintage warning: "Hazard inputs cover different
  periods and methods (1851–2024 hurricane record vs. 2023/2024 probability snapshots
  vs. an ice-storm record ending in 2014); rankings across hazards compare estimates
  of unequal vintage and uncertainty."
- Compound-hazard warning (from §1.8) accompanies any summed or "combined flood"
  figure.

---

## 6. Fix for #8 (part 2) — Hazard record-period table (from `data/NRI_HazardInfo.csv`)

Transcribed from the pinned `NRI_HazardInfo.csv` (December 2025). "Frequency model"
distinguishes annualized historic frequency from modeled annual probability.
EAL coverage: B = buildings, P = population, A = agriculture.

| Hazard | Prefix | Frequency model | Period of record | EAL coverage |
|---|---|---|---|---|
| Avalanche | AVLN | Annualized frequency | 1994–2023 (30 years) | B, P |
| Coastal Flooding | CFLD | Probability | Various (see FEMA documentation) | B, P |
| Cold Wave | CWAV | Annualized frequency | 2005–2024 (19 years) | B, P, A |
| Drought | DRGT | Annualized frequency | 2000–2025 (25 years) | A only |
| Earthquake | ERQK | Probability | 2024 dataset | B, P |
| Hail | HAIL | Annualized frequency | 1986–2023 (38 years) | B, P, A |
| Heat Wave | HWAV | Annualized frequency | 2005–2024 (19 years) | B, P, A |
| Hurricane | HRCN | Annualized frequency | East 1851–2024 (173 years) / West 1949–2024 (76 years) | B, P, A |
| Ice Storm | ISTM | Annualized frequency | 1946–2014 (67 years) | B, P |
| Inland Flooding | IFLD | Annualized frequency | 1996–2023 (28 years) | B, P, A |
| Landslide | LNDS | Probability | 2023 dataset | B, P |
| Lightning | LTNG | Probability | 2023 dataset | B, P |
| Strong Wind | SWND | Annualized frequency | 1986–2023 (38 years) | B, P, A |
| Tornado | TRND | Annualized frequency | 1986–2023 (38 years) | B, P, A |
| Tsunami | TSUN | Probability | Various (see FEMA documentation) | B, P |
| Volcanic Activity | VLCN | Probability | 2023 dataset | B, P |
| Wildfire | WFIR | Probability | 2024 dataset | B, P, A |
| Winter Weather | WNTW | Annualized frequency | 2005–2024 (19 years) | B, P, A |

Interpretation notes that must travel with this table:

- A 173-year hurricane record and a 19-year heat-wave record do not estimate
  "frequency" with comparable precision, and neither is stationary under climate,
  land-use, and development change.
- Probability-model hazards (earthquake, landslide, lightning, volcanic activity,
  wildfire, coastal flooding, tsunami) are model snapshots, not event counts; their
  EALs inherit the assumptions of the underlying probabilistic models.
- The ice-storm record ending in 2014 is the stalest input in the release and must be
  flagged wherever ice-storm rankings are shown.

---

## 7. Fix for #9 — County aggregation / MAUP

### Exact wording to use

County-level outputs (maps, rankings, report cards):

> "County view — screening only. A county score averages the whole county: shoreline
> and inland, floodplain and high ground, every neighbourhood at once. It cannot say
> whether a particular home, street, or neighbourhood is at risk, and results would
> change at census-tract or block-group scale (the modifiable areal unit problem).
> Use local flood maps, elevation, and site information for any property or
> neighbourhood decision."

Suffolk case-study framing (until tract-level work exists):

> "Suffolk County is presented here as a county-level case study: why a large, wealthy,
> comparatively resilient coastal county ranks near the top of a national county
> index, and which hazards drive its modeled loss. It is not a neighbourhood flood
> study. Within-county variation — which tracts, shorelines, and drainage basins carry
> the exposure — requires tract-level NRI, FEMA flood-hazard (NFHL) zones, elevation,
> and local data, and is the project's next analytical step."

### Binding rules

- No address-, property-, school-, or neighbourhood-level claim may be derived from
  county fields. Search/report-card UI must not return a parcel verdict.
- Environmental-justice or "who bears the risk" claims require sub-county data; county
  vulnerability/resilience averages must not be used to characterize neighbourhoods
  (ecological fallacy).
- Any future tract layer must report how conclusions change between county and tract
  scale (a direct MAUP sensitivity check), per OECD/JRC composite-indicator practice
  and GAO's sensitivity-analysis recommendation.

---

## 8. Fix for #11 — Rounding and uncertainty discipline

### Rounding rules (binding for all public outputs)

| Quantity | Rule | Example |
|---|---|---|
| Percentile scores | 1 decimal maximum; "97.3rd percentile" | 97.328… → 97.3 |
| Ranks | Integer with denominator | #85 of 3,144 |
| Money ≥ $1B | 3 significant figures, $B | $153.8B/yr |
| Money $1M–$1B | 3 significant figures, $M | $193M/yr; $25.3M/yr; $2.74M/yr |
| Money < $1M | 3 significant figures; never imply cent precision | $9/yr (heat building EAL) |
| Per-capita EAL | Nearest dollar, basis stated | $210/yr vs. median $564/yr |
| Fatality-equivalents | 2–3 significant figures, always "expected … per year" | 2.94/yr; 0.490/yr |
| Population | 3 significant figures in prose | 1.52 million |
| Shares/percentages | 1 decimal maximum, denominator named | 68.2% of total EAL |
| Community risk factor | 2–3 significant figures | 0.892 (≈11% downward adjustment) |

Source values such as `97.328244274809165` and `$320,508,679.0706194` may appear only
in audit/reproducibility tables, labelled as raw source values. One formatting function
implements the money rule everywhere (closing red-team minor #14 as a side effect);
components may not sum exactly to totals after rounding, and a "components may not sum
due to rounding" note covers that.

### Exact uncertainty wording

> "These are modeled estimates, not measurements. FEMA publishes no confidence
> intervals in the county table, and flood-loss modelling research finds absolute
> expected-annual-damage estimates can plausibly vary several-fold under alternative
> assumptions, even when relative comparisons are more stable. Treat small differences
> between neighbouring ranks as noise, prefer broad patterns and orders of magnitude,
> and check local data before acting on any single county figure."

Sensitivity companions required before publication (GAO/OECD basis): composite score
vs. EAL-only rank; absolute EAL vs. per-capita EAL vs. loss rate; flood-only vs.
all-hazard; rating class vs. percentile. Where rankings disagree, the disagreement is
shown and explained, not hidden.

---

## 9. Consolidated copy-paste block (methods/footer for any output)

> **How to read this atlas.** Data: FEMA National Risk Index v1.20 (December 2025),
> county level. Scores are national percentile ranks among scored counties (composite
> n = 3,144 of 3,232; hazard denominators vary — coastal flooding n = 500, tsunami
> n = 65) with FEMA rating labels; a percentile is a rank, not a probability.
> Expected annual loss is a modeled long-run average summing building damage,
> agricultural loss, and expected deaths/injuries monetized at $13.7M per
> fatality-equivalent; components are always shown separately. This is a historical,
> present-day baseline, not a climate forecast, and county values are screening-level
> averages that cannot classify a neighbourhood or property. Figures are rounded
> (percentiles to 0.1, money to three significant figures); FEMA publishes no
> confidence intervals, so small rank differences are noise.
>
> This product uses the Federal Emergency Management Agency's National Risk Index
> dataset API or downloadable datasets but is not endorsed by FEMA. The Federal
> Government or FEMA cannot vouch for the data or analyses derived from these data
> after the data have been retrieved from the Agency's website(s).

---

## 10. Acceptance checklist against the red team

- [x] **#2** `RISK_SPCTL` resolved: definition = state percentile; v1.20 values =
  duplicated national score (proof §0); field quarantined; `RISK_SCORE` only.
  *Remaining implementation (other agents): purge field from code/charts/tests/maps.*
- [x] **#3** Percentile definition, rating-band evidence, Suffolk sentence, banned
  phrasings, display rule (§2).
- [x] **#4** Full denominator table recomputed, zero-score "No Rating" trap documented,
  template + Suffolk coastal sentence, no-data display rule (§3).
  *Remaining implementation: app/charts must render denominators and no-data style.*
- [x] **#6** EAL three-component explanation, $13.7M VSL basis, Suffolk + heat-wave
  worked examples, display rules (§4). *Remaining implementation: component splits in
  every chart/card.*
- [x] **#8** Historical-baseline disclaimers (short/long), cross-version and compound-
  hazard warnings, full hazard record-period table (§5–§6).
- [x] **#9** MAUP/county-screening wording, Suffolk framing, sub-county claim ban (§7).
  *Substantive closure still needs tract-level analysis (with #1).*
- [x] **#11** Rounding table, uncertainty wording, sensitivity companions (§8).

## 11. Sources

1. FEMA. *National Risk Index Data* (v1.20, December 2025) — dataset, data dictionary,
   glossary, metadata, technical documentation, FAQ.
   <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
2. FEMA. NRI v1.20 files as pinned in `data/`: `NRIDataDictionary.csv`,
   `NRI_HazardInfo.csv`, `NRI_metadata_December2025.pdf`, `NRI_Table_Counties.csv`.
3. FEMA. Community Disaster Resilience Zones / National Risk Index RFI response
   (Federal Register): historic/probabilistic basis; does not account for future
   climate conditions. <https://www.regulations.gov/document/FEMA-2023-0009-0001>
4. Zuzak, C., et al. (2022). The National Risk Index: Establishing a nationwide
   baseline for natural hazard risk in the US. *Natural Hazards* 114:2331–2355.
   <https://doi.org/10.1007/s11069-022-05474-w>
5. U.S. GAO (2026). *Disaster Risk: Improvements Needed to Enhance FEMA's National
   Risk Index* (GAO-26-107894). <https://www.gao.gov/products/gao-26-107894>
6. Kerr, E., Malone, T. L., & Holmes, G. M. (2025). Differences in FEMA National Risk
   Index scores between rural and urban communities. *Disaster Medicine and Public
   Health Preparedness* 23(2):171–182. <https://pubmed.ncbi.nlm.nih.gov/40186467/>
7. Cutter, S. L., Boruff, B. J., & Shirley, W. L. (2003). Social vulnerability to
   environmental hazards. *Social Science Quarterly* 84(2):242–261.
   <https://doi.org/10.1111/1540-6237.8402002>
8. Cutter, S. L., Ash, K. D., & Emrich, C. T. (2014). The geographies of community
   disaster resilience. *Global Environmental Change* 29:65–77.
   <https://doi.org/10.1016/j.gloenvcha.2014.08.005>
9. Spielman, S. E., et al. (2020). Evaluating social vulnerability indicators.
   *Natural Hazards* 100:417–436.
   <https://ideas.repec.org/a/spr/nathaz/v100y2020i1d10.1007_s11069-019-03820-z.html>
10. OECD/European Commission JRC (2008). *Handbook on Constructing Composite
    Indicators: Methodology and User Guide*. <https://doi.org/10.1787/9789264043466-en>
11. Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. CATMOG 38, Geo Books.
    (Concept summary checked via search results, 2026-12-23.)
12. de Moel, H., Bouwer, L. M., & Aerts, J. C. J. H. (2014). Uncertainty and
    sensitivity of flood risk calculations for a dike ring in the south of the
    Netherlands. *Science of the Total Environment* 473–474:224–234.
    <https://doi.org/10.1016/j.scitotenv.2013.12.015>
13. de Moel, H., & Aerts, J. C. J. H. (2011). Effect of uncertainty in land use, damage
    models and inundation depth on flood damage estimates. *Natural Hazards*
    58:407–425. <https://doi.org/10.1007/s11069-010-9675-6>
14. Bao, D., Xue, Z. G., & Warner, J. C. (2024). Quantifying compound and nonlinear
    effects of hurricane-induced flooding. *Water Resources Research* 60.
    <https://doi.org/10.1029/2023WR036455>
15. Maduwantha, P., et al. (2024). A multivariate statistical framework for mixed storm
    types in compound flood analysis. *Natural Hazards and Earth System Sciences*
    24:4091–4107. <https://doi.org/10.5194/nhess-24-4091-2024>
16. U.S. Department of Transportation (2021). *Departmental Guidance: Treatment of the
    Value of Preventing Fatalities and Injuries in Preparing Economic Analyses* (VSL
    methodology; $13.7M for 2024 base year).
    <https://www.transportation.gov/sites/dot.gov/files/2021-03/DOT%20VSL%20Guidance%20-%202021%20Update.pdf>
