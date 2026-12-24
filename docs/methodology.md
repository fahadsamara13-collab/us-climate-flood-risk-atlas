# Methodology — U.S. Climate & Flood Risk Atlas

This document explains what the FEMA National Risk Index (NRI) numbers used in
this atlas mean, how FEMA constructs them, how this project uses them, and —
just as importantly — how they should **not** be interpreted.

> **Historical baseline, not a climate forecast.** Despite "Climate" in this
> atlas's title, the underlying FEMA National Risk Index is a present-day,
> historically informed baseline. FEMA states that the NRI is built from
> historic event/loss information and probabilistic models of current
> conditions and "does not account for future conditions or anticipated
> impacts due to climate change." Hazard records span very different periods
> (see §5), exposure reflects current building stock and population, and no
> county score here is a climate projection, a trend, or an attribution of
> any single event to climate change. Forward-looking climate context, where
> shown, is a separate labelled scenario layer and is never blended into FEMA
> scores. (Evidence and exact disclaimer wording: `../review/methodology_fixes.md`.)

**Sources.** Everything below is grounded in the files in `../data/`:
`NRI_metadata_December2025.pdf` (FEMA metadata, December 2025 release,
version 1.20.0, last update 2025-12-12), `NRIDataDictionary.csv` (field
definitions, version 1.20.0, December 2025), `NRI_HazardInfo.csv` (per-hazard
periods of record, `NRI_VER` = December 2025), and `NRI_Table_Counties.csv`
(3,232 county records × 465 fields; `NRI_VER` = "December 2025" on every row).
Where a statement describes FEMA's construction rather than something visible
in the tables themselves, it is attributed to the FEMA metadata. Field-level
definitions are in [`data_dictionary.md`](data_dictionary.md).

## 1. What the National Risk Index is

Per FEMA's metadata, the NRI "contains county and Census tract-level data for
the Risk Index, Expected Annual Loss, Social Vulnerability, and Community
Resilience" and "helps to illustrate the communities most at risk for 18
natural hazards across the United States and territories." This project uses
the **county-level** table only.

For each county, FEMA publishes three component measures and one composite:

| Component | What it captures | Key fields |
|---|---|---|
| **Expected Annual Loss (EAL)** | Modeled average economic loss per year from natural hazards | `EAL_VALT` (total $/yr), `EAL_SCORE`, `EAL_RATNG` |
| **Social Vulnerability** | How susceptible the population is to harm from hazards | `SOVI_SCORE`, `SOVI_RATNG` |
| **Community Resilience (RESL)** | Capacity to prepare for, withstand, and recover from hazards | `RESL_SCORE`, `RESL_RATNG`, `RESL_VALUE` |
| **Risk Index** | Composite of the three above | `RISK_VALUE`, `RISK_SCORE`, `RISK_RATNG` |

EAL and the Risk Index are published both as a **composite** across all 18
hazards and **individually for each hazard type** (e.g., `IFLD_EALT`,
`IFLD_RISKS`). Social Vulnerability and Community Resilience are county-level
only — they do not vary by hazard.

## 2. Expected Annual Loss

EAL is the expected (average) loss in a typical year, in dollars, built from
three ingredients that are visible as field families in the county table:

1. **Frequency** — how often damaging events occur: either an *annualized
   frequency* (events per year, from the historic record) or an annual
   *probability*, depending on the hazard (see §5). Fields: `<HAZ>_EVNTS`
   (number of events), `<HAZ>_AFREQ` (annualized frequency).
2. **Exposure** — the value in harm's way: building value, population (and its
   dollar "population equivalence"), and agriculture value within the hazard's
   footprint. Fields: `<HAZ>_EXPB`, `<HAZ>_EXPP`, `<HAZ>_EXPPE`, `<HAZ>_EXPA`,
   `<HAZ>_EXPT`, `<HAZ>_EXP_AREA`.
3. **Historic loss ratio** — the share of exposed value typically lost when an
   event occurs. Fields: `<HAZ>_HLRB`, `<HAZ>_HLRP`, `<HAZ>_HLRA`, `<HAZ>_HLRR`.

Combining these gives per-hazard EAL by consequence type — buildings
(`<HAZ>_EALB`), population (`<HAZ>_EALP`, monetized as `<HAZ>_EALPE`), and
agriculture (`<HAZ>_EALA`) — summed to `<HAZ>_EALT`. Composite fields
`EAL_VALB / EAL_VALP / EAL_VALPE / EAL_VALA / EAL_VALT` sum the same quantities
across all 18 hazards. Not every hazard models every consequence type:
drought, for example, models agriculture only, while only 10 of the 18 hazards
model agriculture at all (see `NRI_HazardInfo.csv` flags `EAL_Building`,
`EAL_Population`, `EAL_Agriculture`).

**Expected Annual Loss Rate** (`ALR_*` composite, `<HAZ>_ALR*` per hazard)
expresses EAL relative to the exposed value rather than in raw dollars. This
matters for fair comparison: a large, wealthy county can top the EAL ranking
simply because more value is exposed, whereas the loss *rate* shows how severe
losses are relative to what is there. **Status in this atlas (verified
2026-12-23 against `app/index.html`): there is no EAL-rate / loss-rate view.**
The app's three map metrics are exactly *Risk score*, *EAL total*, and
*EAL per capita* (atlas-derived, `EAL_VALT / POPULATION`); the `ALR_*` fields
are documented in [`data_dictionary.md`](data_dictionary.md) as source fields
only and are not read by the app or the chart scripts. Any future loss-rate
view must be labelled as such and must not be conflated with EAL per capita,
which normalizes by residents, not by exposed value.

Exposure values rest on FEMA Hazus 6.0 (buildings/population) and the USDA
2017 Census of Agriculture, inflation-adjusted to December 2024 dollars
(FEMA metadata). EAL dollars in this atlas are therefore in **December 2024
dollars**.

**EAL sums three unlike things, and they must always be shown separately:**
building damage (`*_EALB`), agricultural loss (`*_EALA`), and **population
equivalence** (`*_EALPE`) — expected fatalities/injuries (`*_EALP`, in
fatality-equivalents per year) monetized at **$13.7 million per
fatality-equivalent** (per expected fatality, or per ten expected injuries;
the U.S. DOT value-of-statistical-life convention for a 2024 base year,
exactly recoverable from the table as `EAL_VALPE / EAL_VALP`). VSL is a
benefit–cost accounting convention for small reductions in fatality risk,
not a price on any person's life and not money anyone pays or receives.
Nationally, modeled EAL is about $154B/yr, of which buildings ≈ $108B,
population equivalence ≈ $40.7B (≈2,970 fatality-equivalents/yr), and
agriculture ≈ $4.82B — so roughly a quarter of the headline "loss" is
monetized deaths/injuries, never "property damage." Suffolk County: total
EAL ≈ $321M/yr = buildings $277M + population equivalence $40.3M (2.94
fatality-equivalents/yr) + agriculture $2.74M. Its heat-wave EAL ($6.73M/yr)
is $6.71M population equivalence (0.490 fatality-equivalents/yr), about
$20.0K agriculture, and **under $10/yr buildings** — the clearest proof that
unsplit EAL bars compare deaths with roofs. Every EAL figure in this atlas
is labelled total / buildings / population-equivalence / agriculture, with
fatality-equivalents shown alongside their dollar equivalence where space
allows. Implementation status (2026-12-23): `data/processed/counties.json`
carries the three components per county and per hazard
(`ealBuildings`, `ealAgriculture`, `ealPopulationEquiv`,
`ealPopulationPersons`; blank/not-modeled = `null`, never $0) and the app
report card renders the split from those fields. The nine publication
PNGs in `assets/charts/` carry the buildings / population-equivalence /
agriculture split with denominators and the exact FEMA attribution
(§12); this paragraph remains a binding requirement for any future
graphic, which must show the split or explicitly label the single
component it plots.

## 3. Social Vulnerability and Community Resilience

- **Social Vulnerability** data are provided by the U.S. Census Bureau's
  Community Resilience Estimates (FEMA metadata). Higher `SOVI_SCORE` =
  more vulnerable population = higher risk, all else equal. Note: v1.20 does
  **not** use the University of South Carolina SoVI or the CDC/ATSDR SVI, and
  `SOVI_SCORE` (observed range ≈10.6–100) must not be described as a clean
  national percentile; show it with its FEMA rating label. Suffolk:
  `SOVI_SCORE` 21.6, "Relatively Low", state percentile (`SOVI_SPCTL`) 7.3.
- **Community Resilience** data come from the University of South Carolina
  Hazards and Vulnerability Research Institute's 2020 Baseline Resilience
  Indicators for Communities (BRIC), in a FEMA-modified version (FEMA
  metadata). Higher `RESL_SCORE` = more resilient = lower risk, all else
  equal. Suffolk: `RESL_SCORE` 94.1, "Very High", state percentile
  (`RESL_SPCTL`) 91.9.

Both are composite-index constructs, not measurements: the validity
literature (Tate 2012; Spielman et al. 2020) and the OECD/JRC composite-
indicator handbook show such scores move with indicator selection,
normalisation, weighting, and scale. They are presented as relative context
that adjusts EAL — never as a verdict on a community. Kerr, Malone &
Holmes (2025) further show the NRI composite primarily communicates
potential economic loss and can understate public-health vulnerability,
which is why absolute EAL rankings must travel with normalized companions.
What exists today is the app's EAL-per-capita metric (with national county
median) and the normalization analysis in `analysis/normalization_findings.md`;
there is no loss-rate companion (see §2), and some static rankings/charts do
not yet pair a normalized view — a known open item, not a solved one.

FEMA combines the two into a **Community Risk Factor** (`CRF_VALUE`; in this
release it ranges from about 0.52 to 2.00 across counties). Conceptually, the
Risk Index value is EAL adjusted by this factor: vulnerability pushes risk
up, resilience pulls it down. A county can therefore rank higher on risk than
its raw EAL alone would suggest (high losses + high vulnerability + low
resilience), or lower (high losses buffered by low vulnerability and high
resilience — the Suffolk County pattern).

## 4. Scores, ratings, and percentiles — the crucial distinction

Every component is published in up to three forms, and confusing them is the
most common way NRI data get misread:

- **Value** (`RISK_VALUE`, `EAL_VALT`, `RESL_VALUE`, `<HAZ>_RISKV`,
  `<HAZ>_EALT`): the underlying quantity — dollars per year for EAL.
- **Score** (`RISK_SCORE`, `EAL_SCORE`, `SOVI_SCORE`, `RESL_SCORE`,
  `<HAZ>_RISKS`, `<HAZ>_EALS`): a **national percentile from 0 to 100**. A
  Risk Index score of 97.3 (Suffolk County, NY) means Suffolk's risk value is
  higher than that of about 97.3% of the 3,144 scored U.S. counties. It is a rank, not a
  probability, not a percentage of value at risk, and not comparable as a
  ratio ("twice the score" ≠ "twice the risk"). In this release scores span
  roughly 0.03–100.
- **Rating** (`RISK_RATNG`, etc.): a qualitative band — "Very Low",
  "Relatively Low", "Relatively Moderate", "Relatively High", "Very High" —
  plus "Insufficient Data" (and "No Rating" for some hazard fields) where
  FEMA could not compute a score. Ratings are **not** percentile quintiles:
  they are cut from the skewed distribution of risk *values*, so the bands
  concentrate at the top. Composite counts in this release: Very Low 1,345
  counties (scores ≤42.8), Relatively Low 1,200 (42.8–80.9), Relatively
  Moderate 420 (81.0–94.3), Relatively High 162 (94.3–99.5), Very High only
  17 (≥99.5); 88 of 3,232 counties are "Insufficient Data" with no
  `RISK_SCORE`, leaving **3,144 scored counties** as the composite
  denominator. Suffolk at percentile 97.3 is therefore correctly
  "Relatively High," not "Very High," and rating labels must never be
  upgraded in prose. A percentile difference is also not a risk ratio:
  compare dollars, loss rates, or ranks, never percentile ratios.
- **State percentile** (`EAL_SPCTL`, `SOVI_SPCTL`, `RESL_SPCTL`): the same
  percentile idea computed **within the county's state** instead of
  nationally. Useful for state-level planning; not comparable across states.
  **Status in this atlas (verified 2026-12-23): there is no state-percentile
  view** — no map metric, toggle, or ranking uses these fields. Individual
  state-percentile values are quoted in prose only where explicitly labelled
  (e.g. Suffolk `SOVI_SPCTL` 7.3, `RESL_SPCTL` 91.9 in §3). If a
  state-percentile view is ever added, it must be labelled as within-state
  and never mixed with national scores on one scale.
- ⚠️ **`RISK_SPCTL` is quarantined — do not use it.** FEMA's v1.20 data
  dictionary defines it as the composite *state* percentile, but in the
  December 2025 county extract its values are **exactly identical to the
  national `RISK_SCORE` for all 3,144 scored counties** (max difference
  0.0), while `EAL_SPCTL`/`RESL_SPCTL` validate exactly as within-state
  ranks. Suffolk's stored value (97.3) is its national percentile (rank #85
  of 3,144); a true New York state percentile would be 91.9 (57th of 62
  counties ascending, 6th highest). Use `RISK_SCORE` only for the national
  composite percentile. If a state view is needed, recompute an
  atlas-derived state rank from `RISK_VALUE` and label it as derived, never
  as a FEMA field. Full proof: `../review/methodology_fixes.md` §0.

**Denominators differ by hazard and must be displayed.** Hazard scores are
percentiles only among counties FEMA scored for that hazard: composite
n = 3,144; coastal flooding n = 500 (436 rated + 64 "No Rating" counties
carrying a placeholder score of exactly 0.0); tsunami n = 65; volcanic
activity n = 307; avalanche n = 684; hurricane n = 2,397; ice storm
n = 3,001; most other hazards n ≈ 3,144 (full table in
`../review/methodology_fixes.md` §3). For *scores*, "Not Applicable",
"Insufficient Data", and "No Rating" (including 0.0 placeholder scores) are
**no-data**, rendered in a distinct neutral style — never as low risk.
That score rule must not be read as missing EAL: the 88 "Insufficient Data"
territory counties have published EAL values (including inland and coastal
flood EAL; §6) and lack `SOVI_SCORE`/`RESL_SCORE`/`RISK_SCORE` only. Ranking basis matters too:
Suffolk's coastal-flood score (98.6) ranks #8 of 500 published score values counties, while
its coastal-flood EAL ($25.3M/yr) ranks #4 of the 588 counties with a
coastal-flood loss value.

### How to read these numbers

- ✅ "Suffolk County's inland-flooding EAL is about $193M per year — the
  modeled average annual loss, and about 60% of its $321M all-hazard total."
  (Building-only inland-flood EAL is $192M at the 3-significant-figure
  rounding rule; that figure may only appear labelled buildings-only, never
  as total inland-flood EAL.)
- ✅ "Suffolk County sits at percentile 97.3 among U.S. counties in
  FEMA's modeled composite risk index (rank #85 of 3,144 scored counties),
  which FEMA rates 'Relatively High' — only 17 counties reach 'Very High.'"
- ✅ "For coastal flooding, Suffolk is at percentile 98.6 among the 500
  counties with a coastal-flooding score (rank #8; 'Very High')."
  (Approved phrasing is "percentile 97.3" / "percentile 98.6" — the number
  follows the word "percentile", with no ordinal suffix.)
- ❌ "Suffolk has a 97.3% chance of a disaster" — scores are ranks.
- ❌ "Suffolk will lose $193M to flooding next year" — EAL is a long-run
  average; most years lose far less, rare years far more.
- ❌ "County A (score 90) is 50% riskier than County B (score 60)" — percentile
  differences are not risk ratios; compare EAL dollars or loss rates instead.
- ❌ Comparing a state percentile in one state with a national score, or with
  another state's percentile, as if they were the same scale.

## 5. The 18 hazards and their periods of record

Hazard inputs come from many sources (NOAA/NCEI, USGS, U.S. Forest Service,
CoreLogic flood services, and others listed in the FEMA metadata) and — key
limitation — **cover very different periods**. The table below is transcribed
from `NRI_HazardInfo.csv` (December 2025 release). "Frequency model" shows
whether FEMA annualizes a historic event record or uses a modeled annual
probability. EAL consequence coverage (B = building, P = population,
A = agriculture) is from the same file's `EAL_*` flags.

| Hazard | Prefix | Frequency model | Period of record | EAL coverage |
|---|---|---|---|---|
| Avalanche | `AVLN` | Annualized Frequency | 1994–2023 (30 years) | B, P |
| Coastal Flooding | `CFLD` | Probability | Various (see FEMA documentation) | B, P |
| Cold Wave | `CWAV` | Annualized Frequency | 2005–2024 (19 years) | B, P, A |
| Drought | `DRGT` | Annualized Frequency | 2000–2025 (25 years) | A only |
| Earthquake | `ERQK` | Probability | 2024 dataset | B, P |
| Hail | `HAIL` | Annualized Frequency | 1986–2023 (38 years) | B, P, A |
| Heat Wave | `HWAV` | Annualized Frequency | 2005–2024 (19 years) | B, P, A |
| Hurricane | `HRCN` | Annualized Frequency | East 1851–2024 (173 years) / West 1949–2024 (76 years) | B, P, A |
| Ice Storm | `ISTM` | Annualized Frequency | 1946–2014 (67 years) | B, P |
| Inland Flooding | `IFLD` | Annualized Frequency | 1996–2023 (28 years) | B, P, A |
| Landslide | `LNDS` | Probability | 2023 dataset | B, P |
| Lightning | `LTNG` | Probability | 2023 dataset | B, P |
| Strong Wind | `SWND` | Annualized Frequency | 1986–2023 (38 years) | B, P, A |
| Tornado | `TRND` | Annualized Frequency | 1986–2023 (38 years) | B, P, A |
| Tsunami | `TSUN` | Probability | Various (see FEMA documentation) | B, P |
| Volcanic Activity | `VLCN` | Probability | 2023 dataset | B, P |
| Wildfire | `WFIR` | Probability | 2024 dataset | B, P, A |
| Winter Weather | `WNTW` | Annualized Frequency | 2005–2024 (19 years) | B, P, A |

Implications: cross-hazard comparisons (e.g., "flooding vs. wildfire EAL")
compare quantities estimated from records of very different length, recency,
and method. The atlas presents them side by side because that is the NRI's
design, but flags the vintage differences wherever a ranking could mislead.

## 6. Why the flood focus

Flooding is the only peril FEMA splits into two hazard types — **inland
flooding** (`IFLD`: riverine/pluvial flooding away from the coast, annualized
frequency from a 1996–2023 record) and **coastal flooding** (`CFLD`: storm
surge and coastal inundation, probability-based) — and the two behave very
differently geographically. Counties can be extreme on one and unremarkable
on the other, and coastal counties often carry both, on top of hurricane risk
that is modeled separately again. A single "flood" number would hide exactly
the distinction planners need, so the atlas maps `IFLD` and `CFLD` separately
and also shows their combined EAL share of each county's total.

The combined inland+coastal figure and its share of total EAL are
atlas-derived quantities shown in the analysis documents
(`analysis/suffolk_case_study.md`, `analysis/normalization_findings.md`,
`analysis/sensitivity_findings.md`); the app maps inland and coastal
flooding as separate hazards and has no combined-flood metric.

**Combined-flood ranking convention (binding, project-wide).** Combined
flood EAL is **defined for all 3,232 county records** and ranked over that
universe. Inland-flood EAL (`IFLD_EALT`) is published for all 3,232;
coastal-flood EAL (`CFLD_EALT`) is published for 588 counties (500 with published score values
+ 88 territory counties) and blank for 2,644 counties, all rated "Not
Applicable" for coastal flooding — those 2,644 contribute their inland
value alone and are labelled **inland-only (coastal not applicable)**, a
defined absence, not an imputed zero for missing data. The 88 territory
counties lack `SOVI_SCORE`, `RESL_SCORE`, and hence `RISK_SCORE` only;
their inland and coastal flood EAL values are published, so they are
included in combined-flood EAL totals, shares, and ranks — with an
extra-caution caveat, because their hazard models and exposure inputs
warrant it — while remaining hatched no-data on every risk-score surface.
National combined flood EAL is ≈$66.3B/yr, 43.1% of the ≈$154B/yr national
total EAL over all 3,232 records (not a lower bound), and the median county
flood share is 42.1% over all 3,232 counties. Suffolk County's combined
flood EAL (≈$219M/yr, 68.2% of its total EAL) ranks **#33 of 3,232**.
A scored-universe figure may appear only as a clearly labelled secondary
robustness check (Suffolk also #33 of 3,144 scored counties; combined
≈$65.9B/yr = 43.9% of scored-county EAL; median flood share 42.7% over the
3,144 scored counties), never as the headline.

Suffolk County, NY is the case study because it concentrates this story:
composite score 97.3 (rank #85 of 3,144 scored counties, "Relatively High");
inland flooding EAL ≈ $193M/yr total (score 98.3 of 3,144) is its single
largest hazard by expected loss, ahead of hurricane (≈ $42.7M/yr) and
coastal flooding (≈ $25.3M/yr, score 98.6 of 500 counties with published score values, "Very
High") — while social vulnerability is relatively low (21.6) and community
resilience very high (94.1), and EAL per resident (≈$210/yr) is below the
national county median (≈$564/yr). It shows how exposure alone can drive a
county to the top of the national ranking, and why the
vulnerability/resilience adjustment and normalization matter when comparing
it with poorer, less resilient high-risk counties. This is a county-level
case study, not a neighbourhood flood study (see §7.2).

## 7. Limitations and appropriate use

1. **Modeled, not observed.** EAL annualizes historic records and modeled
   probabilities. It is not a ledger of past payouts, not a forecast for any
   given year, and not an insurance premium. Rare catastrophic years dominate
   the average.
2. **County aggregation (MAUP).** Scores average across whole counties:
   shoreline and inland, floodplain and high ground, every neighbourhood at
   once. Within-county variation is invisible at this scale, and results
   would change at census-tract or block-group scale — the modifiable areal
   unit problem (Openshaw 1984). County values are a **screening layer only**:
   they cannot classify a home, street, school, or neighbourhood, and county
   vulnerability/resilience averages must not characterize neighbourhoods
   (ecological fallacy). FEMA also publishes tract-level data, which this
   project does not yet use; the Suffolk case study is explicitly a
   county-level case study, not a neighbourhood flood study. FEMA's terms
   state the NRI "was created for broad nationwide comparisons and is not a
   substitute for localized risk assessment analysis," and that nationwide
   input datasets "are, in many cases, not as accurate as available local
   data."
3. **Relative, exposure-driven rankings.** Scores are percentiles; EAL dollars
   scale with exposed wealth and population. High rank ≠ high per-capita or
   per-dollar risk. This atlas provides EAL per capita for the per-resident
   question; it does **not** yet provide a per-exposed-dollar (loss-rate,
   `ALR_*`) view, so per-dollar comparisons cannot be made from the app.
4. **Mixed vintages and methods.** Periods of record range from 173 years
   (East-coast hurricane) to single-year probability datasets (wildfire 2024,
   earthquake 2024); ice-storm input ends in 2014. Climate non-stationarity is
   not explicitly projected: the NRI is a present-day risk snapshot built
   largely from the historic record, not a future-climate scenario.
5. **Missing data are shown, not filled.** 88 counties have "Insufficient
   Data" composite ratings — they lack `SOVI_SCORE`/`RESL_SCORE`/
   `RISK_SCORE` only, while their EAL values are published (§6); some hazard
   ratings are "No Rating." The atlas renders missing scores distinctly,
   never imputes scores, and flags the 88 for extra caution wherever their
   published EAL is used.
6. **Consequence coverage differs by hazard.** Drought EAL is agriculture-only;
   eight hazards exclude agriculture. Composite EAL therefore mixes slightly
   different consequence baskets across hazards (see §5 table).
7. **Version sensitivity.** FEMA revises the NRI between releases (this atlas
   is pinned to December 2025, v1.20). Numbers here will not exactly match
   other releases or the live NRI website after future updates. Cross-version
   score changes mix method/input changes with any real change (v1.20 changed
   the social-vulnerability source) and must never be read as a climate or
   risk trend. GAO (GAO-26-107894) found FEMA did not consistently publish
   sensitivity analyses for such changes. Sensitivity companions that exist
   today: absolute vs. per-capita EAL (app metric + normalization analysis),
   hazard-by-hazard vs. composite views (app hazard switcher), rating label
   beside every percentile, and a documented sensitivity analysis
   (`analysis/sensitivity_analysis.py` → `analysis/sensitivity.json` +
   rank-scatter chart; ranking basis, hazard scope, EAL composition, and
   rating-vs-percentile views, pairwise-complete; missing values exclude a
   county from a view rather than being filled with zero). Its
   narrative findings document (`analysis/sensitivity_findings.md`) exists
   and the analysis is surfaced in the README and the (still unpublished,
   draft) publication texts, claimed as interpretive choice-sensitivity
   only — not as validation of FEMA's model.
8. **Compound hazards.** Hurricane, coastal flooding, inland flooding, and
   strong wind are separate accounting silos, but one storm produces surge,
   rainfall/river flooding, and wind jointly with nonlinear interactions.
   Summing hazard EALs (including this atlas's derived "flood combined"
   inland + coastal figure, which excludes hurricane-attributed flood damage)
   follows FEMA's composite convention; overlap can double-count some losses
   while cascading failures sit largely outside the accounting.
9. **Uncertainty and rounding.** These are modeled estimates, not
   measurements. FEMA publishes no confidence intervals in the county table,
   and flood-loss research finds absolute expected-annual-damage estimates can
   plausibly vary several-fold under alternative assumptions (de Moel et al.
   2011, 2014), even when relative comparisons are more stable. Public outputs
   therefore round aggressively — percentiles to one decimal, money to three
   significant figures, ranks as integers with denominators, shares to one
   decimal with the denominator named — and treat small differences between
   neighbouring ranks as noise. Raw source values (e.g. `97.328244274809165`)
   appear only in audit tables.

## 8. How this project processes the data

- Source files in `../data/` are treated as read-only; derived extracts go to
  `../data/processed/`.
- County identity is keyed on `STCOFIPS` (state-county FIPS), with `NRI_ID`
  retained for traceability to FEMA's records.
- No scores, ratings, or EAL values are recomputed or rescaled for display;
  derived quantities (e.g., flood share of total EAL, hazard rankings within a
  county) are arithmetic combinations of published fields and are labeled as
  derived wherever they appear.
- Two different boundary bases must not be confused. FEMA's *data* rest on
  the Census TIGER/Line basis stated in the FEMA metadata (2021; Connecticut
  2024). The *map geometry* drawn is `maps/counties-10m.json` (us-atlas
  TopoJSON; see `maps/geometry_notes.md`) merged in the app with the Census
  GENZ2024 patch `maps/missing_counties.geojson` for the 11
  county-equivalents missing from the base (9 Connecticut planning regions
  + 2 Alaska areas), dropping the superseded base polygons; the app uses
  `geoAlbersUsaTerritories` (from `d3-composite-projections@2.0.0`;
  `d3-geo-projection` does not export it) with Puerto Rico/territory insets
  and a disclosed fallback if that projection fails to load. The static
  hero maps (`scripts/make_hero_maps.py`) use the same base geometry plus
  the same GENZ2024 patch, drop the 9 superseded polygons and orphan
  `69085` (Northern Islands, MP — no NRI record), and draw **all 3,232 of
  3,232 NRI county records**, with Alaska, Hawaii, Puerto Rico, U.S. Virgin
  Islands, Guam, Northern Mariana Islands, and American Samoa as labelled
  insets (not to scale); the script asserts 3,232 drawn / 3,144 scored /
  88 Insufficient Data before writing either map. On the risk-score hero
  map the 88 Insufficient Data territory counties are drawn hatched
  (no score — never zero risk); on the flood-EAL hero map every drawn
  county is coloured by its flood EAL value. Drawing is not scoring, and
  colouring a drawn territory county by flood EAL is consistent with the
  combined-flood convention (§6): combined flood EAL is defined for all
  3,232 records (Suffolk #33 of 3,232), because the 88 territory counties'
  flood EAL is published — they lack `SOVI_SCORE`/`RESL_SCORE`/`RISK_SCORE`
  only, so they are hatched on risk-score surfaces, coloured by their
  published EAL on flood-EAL surfaces, and flagged for extra caution. The
  2,644 "Not Applicable" coastal counties are inland-only, labelled as
  such.
  coverage claims must always read "3,144 scored of 3,232 in the dataset
  (3,232 of 3,232 drawn)", never "all 3,232 counties scored". In the
  app, territory inset callout boxes/labels (PR/VI/GU/MP/AS) are visible
  in-frame and pre-load metric/hazard switching is guarded/queued
  (jsdom-verified in `../tests/visual_qa_round5.md`, 3,232 paths,
  0 console errors); that check predates the current build and is not
  a real-browser pass — real-browser visual QA remains the open major
  blocker (Red Team round 7, R7-1 = R6-1), so no rendered-layout claim
  is made here.

## 9. Reproducibility

**Source.** Federal Emergency Management Agency (FEMA), *National Risk Index
Data*, v1.20 (December 2025) — dataset, data dictionary, glossary, metadata,
technical documentation and FAQ:
<https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>.
Files pinned in `data/`: `NRI_Table_Counties.csv` (3,232 × 465),
`NRIDataDictionary.csv`, `NRI_HazardInfo.csv`,
`NRI_metadata_December2025.pdf`, `NRI_Table_Counties.zip`. The pinned copies
were verified in this repository on **2026-12-23**; the original download
date was not recorded, so 2026-12-23 is the verification/access date for
this atlas, not a claim about when FEMA published the release (December
2025; metadata last update 2025-12-12).

**File fingerprints (SHA-256, computed 2026-12-23):**

| File | SHA-256 |
|---|---|
| `data/NRI_Table_Counties.csv` | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` |
| `data/NRI_Table_Counties.zip` | `b99dae90a317b16630d7f9b1faa4a2784d5ca458761c1d3ab9646f046df9d072` |
| `data/NRIDataDictionary.csv` | `fd613c89e547b852666ab8fe5c64fc7980c5da7654a90a305f6f40af31236311` |
| `data/NRI_HazardInfo.csv` | `fbba67340188be42bdb9c6738d9f2376c52d019a51ce2cf2b48daa2786069bc6` |

Any refresh must re-verify these hashes (or record new ones), re-run the
`RISK_SPCTL` equality check in §4, and re-check every headline number before
anything is republished.

**Environment.** Python 3.12.3. Direct Python dependencies are pinned in
`../requirements.txt` to the versions verified installed in the build
environment on 2026-12-23 (`matplotlib==3.6.3`, `numpy==1.26.4`,
`pandas==2.1.4`, `scipy==1.11.4`; the local pandas build reports `2.1.4+dfsg`). Everything
else is standard library. The app loads its JavaScript from a CDN at exact
versions (`d3@7.9.0`, `topojson-client@3.1.0`, `d3-geo-projection@4.0.0`,
`d3-composite-projections@2.0.0` in `app/index.html`); vendoring those files
for offline reproducibility remains optional future work.

**Script inventory and run order** (from the project root). Step 1 builds
the processed dataset the app and hero maps consume; steps 2–4 read the raw
CSVs (and, for the hero maps, step 1's output) and are independent of each
other within a step; step 5 verifies everything. This is every script in
`scripts/`, `analysis/`, and `tests/` as of 2026-12-23:

| Order | Script | Inputs → outputs | Deps | Status 2026-12-23 |
|---|---|---|---|---|
| 1 | `scripts/build_county_dataset.py` | `data/NRI_Table_Counties.csv` + `data/NRI_HazardInfo.csv` → `data/processed/counties.json` | stdlib | Current; exports `RISK_SCORE` only (no `RISK_SPCTL`) plus overall and per-hazard EAL components (`null`, never 0, where not modelled); scores stored at full source precision, never pre-rounded (see rounding rule below) |
| 2 | `analysis/compute_rankings.py` | raw CSVs → `analysis/top_rankings.json`, `analysis/national_findings.md` | stdlib | Current and regenerated: national findings are headed "Top 25 counties by overall risk score (RISK_SCORE, n=3,144 scored)", with denominators, component splits, and per-capita companions |
| 2 | `analysis/suffolk_case_study.py` | raw CSVs → `analysis/suffolk.json`, `analysis/suffolk_case_study.md` | stdlib | Current and regenerated: Suffolk rank #85 of 3,144 scored, "ratings are not quintiles", per-hazard denominators, component split, per-capita companion |
| 3 | `analysis/normalization_analysis.py` | raw CSV → `analysis/normalization.json`, `analysis/normalization_findings.md`, `assets/charts/norm_concentration_curve.png`, `assets/charts/norm_rank_shift.png` | pandas, numpy, matplotlib | Current |
| 3 | `analysis/eal_decomposition.py` | raw CSVs → `analysis/eal_decomposition.json`, `analysis/eal_decomposition.md` | pandas, numpy | Current |
| 3 | `analysis/sensitivity_analysis.py` | raw CSV → `analysis/sensitivity.json`, `assets/charts/sensitivity_rank_scatter.png` | pandas, numpy, scipy, matplotlib | Current; narrative findings exist at `analysis/sensitivity_findings.md` (hand-maintained from this script's outputs — the script writes the JSON and chart, not the Markdown, so re-check the narrative against `sensitivity.json` after any rerun) |
| 4 | `scripts/make_charts.py` | raw CSVs → `assets/charts/national_eal_by_hazard.png`, `suffolk_hazard_profile.png`, `risk_rating_distribution.png`, `top_counties_eal.png` | pandas, numpy, matplotlib | Current; no `RISK_SPCTL`, no `fillna(0)` — Not Applicable/Insufficient Data render as hatched no-data, never $0 |
| 4 | `scripts/make_hero_maps.py` | `maps/counties-10m.json` + `maps/missing_counties.geojson` + `data/processed/counties.json` (+ raw CSV for the flood component split) → `assets/charts/national_risk_percentile_map.png`, `assets/charts/national_flood_eal_map.png` | matplotlib | Current; reads `riskScore` (no `RISK_SPCTL`); asserts 3,232 drawn / 3,144 scored / 88 Insufficient Data (see §8) |
| 5 | `tests/test_atlas.py` | raw CSV + processed artifacts → pass/fail | stdlib | `python3 -m unittest tests.test_atlas -v`; must be updated when schemas change |

The app (`app/index.html`) is not generated by a script: it loads
`data/processed/counties.json`, `maps/counties-10m.json`, and
`maps/missing_counties.geojson` at runtime, so step 1 must be rerun before
the app or hero maps can reflect any source-data refresh.

**Rounding rule (binding for all public outputs).** Percentiles: 1 decimal
maximum. Ranks: integer with denominator (`#85 of 3,144`). Money: 3
significant figures (`$154B/yr`, `$193M/yr`, `$25.3M/yr`); exact-dollar
values only in audit tables labelled as raw source values. Per-capita EAL:
nearest dollar with basis stated. Fatality-equivalents: 2–3 significant
figures, always "expected … per year". Shares: 1 decimal maximum with the
denominator named. Population in prose: 3 significant figures. Components
may not sum to totals after rounding. One formatting function must implement
the money rule everywhere; chart labels that round differently from the text
are defects. **Score-rounding implementation rule:** scores are stored at
full source precision and rounded exactly once, half-up, at display (app,
charts, hero maps); rounding via a 2-decimal-place intermediate is
prohibited — it shifted 2,817 of 57,314 displayed scores by +0.1
(Red Team round 5, R5-2). Post-fix, exhaustive recomputation gives
0/57,314 mismatches against direct half-up rounding of the source CSV,
verified closed by Red Team round 6; Suffolk tornado 74.7 and
resilience (RESL) 94.1 are the regression examples, and the test suite
(45/45) guards the rule. The former residual (R6-3, minor) is closed:
the `analysis/*.py` generators that format FEMA scores for display now
route them through the single half-up formatter (`score_str`, Decimal
ROUND_HALF_UP), so the 4 of 57,314 scores that Python half-even
`f"{v:.1f}"` formatting would have displayed 0.1 low can no longer be
printed low by those generators; remaining `f"{v:.1f}"` uses format
shares/percentages, not FEMA scores. Round 7 found R6-3 code-closed with
acceptance then incomplete only because the suite was red (R7-2); R7-2
is now closed and the suite is green at 45/45, completing that
acceptance. **Tie note:** 4 counties score ≥ 99.9 (raw audit values: Los Angeles, CA
exactly 100.0; Cook, IL 99.97; Harris, TX 99.94; Riverside, CA 99.90), so at the
1-decimal display rule Los Angeles and Cook both read "100.0" and Harris and
Riverside both read "99.9" — displayed equality at the top is a rounding
artifact, and no "clean highest county" claim may be made without this note.

## 10. Accessibility check (colour) — method and honest results

Checked 2026-12-23 by computation from the hex palettes in `app/index.html`
(post-fix palette, re-verified against the file the same day; full
before/after table in `../review/methodology_round3.md`, round-3 follow-up),
`scripts/make_charts.py`, `scripts/make_hero_maps.py`, and
`analysis/normalization_analysis.py`. Method: WCAG 2.x relative-luminance
contrast ratios, `(L1+0.05)/(L2+0.05)`; AA thresholds 4.5:1 for normal text,
3:1 for large text and for graphical objects needed to understand content
(SC 1.4.11). Colour-vision deficiency was assessed by simulating
protanopia/deuteranopia/tritanopia with standard 3×3 sRGB simulation
matrices and measuring CIE76 ΔE between adjacent ramp steps. This is a
computed check, not a user test and not a WCAG conformance claim.

**Text: passes (app palette fixed 2026-12-23).** App body text `#e8f1f8`
on `#0a1628` = 15.9:1; muted `#9db4c8` = 8.5:1 (7.7:1 on panel `#101f3a`);
faint text was lightened from `#6e87a0` (4.4:1 on panels, below AA) to
`#8aa3ba` = **5.7:1 on the worst panel** (`#132747`; 6.3:1 on panel,
6.9:1 on page background), so all app text is now **≥5.7:1**, above the
4.5:1 AA threshold for normal text. The pressed metric toggle (and pressed
hazard/flood chips) changed from `#eafffa` on `#15917b` (3.8:1) to dark
`#04241f` on teal `#2dd4bf` = **8.8:1**, with bold weight and an inset ring
as a non-colour state cue; small chip `n=` text is full opacity rather than
75%. Chart/hero text (`#f8fafc` 17.3:1, `#94a3b8` 7.1:1, `#a8bdd4` 9.4:1,
`#7d93ad` 5.7:1) and rating badges (5.7–8.6:1) pass as before.

**Choropleth ramps: improved in the app, still not contrast-clean, and the
chart/hero ramps are unchanged.** The app's 7-step ramp is now
`#1b3358 → #0b5563 → #0d8a6a → #57a773 → #c9b458 → #e07a3f → #d62828`
(navy/teal identity kept). Adjacent-step contrast improved to 1.41–1.95:1
(**minimum adjacent step 1.41:1**, up from 1.23:1), steps against the map
background are 1.37/2.06/4.02/5.94/8.40/5.81/3.47:1, and the minimum
adjacent ΔE under simulation improved where it was weakest (protanopia
4.6 → 7.2, deuteranopia 7.0 → 8.2; tritanopia 10.4). Legend swatch borders
were strengthened (white 18% → 45%) and county borders are now light
(30%, 0.4px) so they remain visible on dark bins. **Why adjacent 3:1 is
not claimed:** six adjacent steps at ≥3:1 each would require an end-to-end
luminance ratio of 3⁶ = 729:1, while the maximum contrast available in
sRGB is ≈21:1 — no 7-bin (indeed no more-than-3-bin) ramp can meet
adjacent 3:1 throughout. The feasible fix is maximum separation plus
non-colour encoding: app legend bins are **numbered 1 (lowest) to 7
(highest) with numeric ranges** and an explicit "colour alone does not
identify a bin" note, and tooltips, search, report cards, and the ranking
list give the exact value plus the FEMA rating word. Residuals, stated
honestly: no adjacent pair meets 3:1; the darkest two app steps are only
1.37:1 and 2.06:1 against the map background (county/state borders carry
the separation); app-ramp luminance still peaks at the amber step
`#c9b458` and falls to red `#d62828`, so greyscale order of the top bins
is not monotonic. **Chart-ramp residual:** the static chart and hero-map
ramps (`scripts/make_charts.py` 5-step rating ramp, `scripts/make_hero_maps.py`
7/8-step teal ramps, normalization charts) were **not** changed by the app
palette fix — their adjacent steps remain 1.2–2.4:1, darkest steps
1.4–2.5:1 against the navy background, smallest hero steps ΔE ≈5 under
simulation, so neighbouring bins there will be hard to tell apart for many
colour-blind readers; their legends carry numeric ranges and rating words.
Honest verdict, unchanged: **not colourblind-safe as a standalone
encoding** anywhere in the atlas; mitigations are numbered/ranged legends,
rating words, exact values on hover/search/report cards, and opposite-angle
hatching for no-data. A perceptually uniform, colourblind-tested ramp
(e.g. a ColorBrewer sequential scheme validated the same way) remains the
recommended further fix for the chart/hero scripts.

**Hatching (no-data): now contrast-passing in the app, pattern-distinguished
as before.** App hatches were strengthened 2026-12-23: Insufficient-Data
stripes `#f0abfc`/`#701a75` = **5.7:1** between stripes (was 2.3:1; light
stripe 9.9:1 vs map background), Not-Applicable stripes `#c3cad4`/`#4b5563`
= **4.6:1** (was 3.0:1; light stripe 10.5:1 vs background) — i.e. app
hatches now span **4.6–5.7:1**, above the 3:1 graphical-object threshold.
The flood-bar gradient dark end was likewise raised (`#0369a1` 2.9:1 →
`#0284c7` 4.2:1 vs track). The two hatches still differ in angle (+45° vs
−45°), hue, and legend wording, so they are not colour-only encodings.
Hero-map hatch edging `#8fa5bd` is 7.2:1 vs background (good); hero no-data
`#3d4c63` (2.1:1) and no-match `#232f42` (1.3:1) fills are deliberately
recessive and rely on the coverage footer, which must therefore always
accompany those maps.

## 11. References

- FEMA. *National Risk Index Data* (v1.20, December 2025): dataset, data
  dictionary, glossary, metadata, technical documentation, FAQ.
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
- FEMA. Community Disaster Resilience Zones / NRI RFI response (Federal
  Register): historic/probabilistic basis; does not account for future
  climate conditions. <https://www.regulations.gov/document/FEMA-2023-0009-0001>
- Zuzak, C., et al. (2022). The National Risk Index: Establishing a nationwide
  baseline for natural hazard risk in the US. *Natural Hazards* 114:2331–2355.
  <https://doi.org/10.1007/s11069-022-05474-w>
- U.S. GAO (2026). *Disaster Risk: Improvements Needed to Enhance FEMA's
  National Risk Index* (GAO-26-107894). <https://www.gao.gov/products/gao-26-107894>
- Kerr, E., Malone, T. L., & Holmes, G. M. (2025). Differences in FEMA
  National Risk Index scores between rural and urban communities. *Disaster
  Medicine and Public Health Preparedness* 23(2):171–182.
  <https://pubmed.ncbi.nlm.nih.gov/40186467/>
- Cutter, S. L., Boruff, B. J., & Shirley, W. L. (2003). Social vulnerability
  to environmental hazards. *Social Science Quarterly* 84(2):242–261.
  <https://doi.org/10.1111/1540-6237.8402002>
- Cutter, S. L., Ash, K. D., & Emrich, C. T. (2014). The geographies of
  community disaster resilience. *Global Environmental Change* 29:65–77.
  <https://doi.org/10.1016/j.gloenvcha.2014.08.005>
- Spielman, S. E., et al. (2020). Evaluating social vulnerability indicators.
  *Natural Hazards* 100:417–436.
  <https://ideas.repec.org/a/spr/nathaz/v100y2020i1d10.1007_s11069-019-03820-z.html>
- OECD/European Commission JRC (2008). *Handbook on Constructing Composite
  Indicators*. <https://doi.org/10.1787/9789264043466-en>
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. CATMOG 38.
- de Moel, H., Bouwer, L. M., & Aerts, J. C. J. H. (2014). Uncertainty and
  sensitivity of flood risk calculations. *Science of the Total Environment*
  473–474:224–234. <https://doi.org/10.1016/j.scitotenv.2013.12.015>
- de Moel, H., & Aerts, J. C. J. H. (2011). Effect of uncertainty in land use,
  damage models and inundation depth on flood damage estimates. *Natural
  Hazards* 58:407–425. <https://doi.org/10.1007/s11069-010-9675-6>
- Bao, D., Xue, Z. G., & Warner, J. C. (2024). Quantifying compound and
  nonlinear effects of hurricane-induced flooding. *Water Resources Research*
  60. <https://doi.org/10.1029/2023WR036455>
- U.S. DOT (2021). *Departmental Guidance: Treatment of the Value of
  Preventing Fatalities and Injuries* (VSL methodology; $13.7M, 2024 base
  year). <https://www.transportation.gov/sites/dot.gov/files/2021-03/DOT%20VSL%20Guidance%20-%202021%20Update.pdf>

## 12. Attribution

This product uses the Federal Emergency Management Agency's National Risk
Index dataset API or downloadable datasets but is not endorsed by FEMA. The
Federal Government or FEMA cannot vouch for the data or analyses derived from
these data after the data have been retrieved from the Agency's website(s).

Dataset: Federal Emergency Management Agency (FEMA), *National Risk Index*,
December 2025 release (version 1.20); county table, data dictionary v1.20.0,
hazard information table, and metadata as stored in `../data/`. Contact per
FEMA metadata: FEMA-NRI@fema.dhs.gov.
