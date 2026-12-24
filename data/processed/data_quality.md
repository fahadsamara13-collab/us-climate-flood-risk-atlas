# Data Quality Report — County Dataset

**Project:** U.S. Climate & Flood Risk Atlas
**Source:** FEMA National Risk Index (NRI), county table, version 1.20 (December 2025)
**Raw inputs:** `data/NRI_Table_Counties.csv`, `data/NRI_HazardInfo.csv`, `data/NRIDataDictionary.csv`
**Output:** `data/processed/counties.json`, built by `scripts/build_county_dataset.py` (Python standard library only)
**Checked:** 2026-12-23

## 1. Shape and coverage

| Item | Value |
|---|---|
| Raw rows (counties / county equivalents) | 3,232 |
| Raw columns | 465 |
| States + DC + territories represented (`STATEABBRV`) | 56 (50 states, DC, AS, GU, MP, PR, VI) |
| Hazards per county in the output | 18 |
| Duplicate `STCOFIPS` values | **0** — all 3,232 FIPS codes are unique |
| Malformed / missing FIPS codes | 0 — every output `fips` is a zero-padded 5-character string |
| `counties.json` size | 10,706,397 bytes (10.2 MiB) minified; ~1.39 MB gzipped |

The 3,232 records include county equivalents: Puerto Rico municipios (78), Alaska
boroughs/census areas, independent cities, DC, and the territories AS (3), GU (1),
MP (3) and VI (3). County names repeat across states, so **FIPS is the only safe join key**
(e.g. for map geometry).

## 2. Missingness — key fields

Missing = blank in the raw CSV. The output converts blank / non-numeric / `-9999`
sentinel values to JSON `null` (no `-9999` sentinels occur in the fields used).

| Raw field | Output field | Missing | % |
|---|---|---:|---:|
| `STCOFIPS` | `fips` | 0 | 0.00 |
| `COUNTY` / `STATE` / `STATEABBRV` | `county` / `state` / `stateAbbr` | 0 | 0.00 |
| `POPULATION` | `population` | 0 | 0.00 |
| `BUILDVALUE` | `buildingValue` | 0 | 0.00 |
| `AREA` | `area` | 0 | 0.00 |
| `RISK_SCORE` | `overall.riskScore` | 88 | 2.72 |
| `RISK_RATNG` | `overall.riskRating` | 0 (88 = "Insufficient Data") | 0.00 |
| `EAL_VALT` | `overall.ealTotal` | 0 | 0.00 |
| `EAL_VALB` | `overall.ealBuildings` | 0 | 0.00 |
| `EAL_VALA` | `overall.ealAgriculture` | 0 | 0.00 |
| `EAL_VALPE` | `overall.ealPopulationEquiv` | 0 | 0.00 |
| `EAL_VALP` | `overall.ealPopulationPersons` | 0 | 0.00 |
| `EAL_SCORE` | `overall.ealScore` | 0 | 0.00 |
| `SOVI_SCORE` | `overall.soviScore` | 88 | 2.72 |
| `RESL_SCORE` | `overall.reslScore` | 88 | 2.72 |

The 88 counties with no composite risk / social-vulnerability / resilience score are
exactly the territory records: PR 78, AS 3, MP 3, VI 3, GU 1. Their rating is
"Insufficient Data", but they **do** have population, building value and expected
annual loss values. The map must render these 88 as a distinct "Insufficient Data"
class, not as zero risk.

### Missingness by hazard

Score present = `<PREFIX>_RISKS` non-blank; EAL present = `<PREFIX>_EALT` non-blank.
A null hazard score usually means the hazard does not apply there ("Not Applicable"),
not that risk is zero.

| Code | Hazard | Score present | EAL present | "Not Applicable" | "Insufficient Data" | "No Rating" | National EAL sum |
|---|---|---:|---:|---:|---:|---:|---:|
| avln | Avalanche | 684 | 684 | 2,548 | 0 | 0 | $0.42B |
| cfld | Coastal Flooding | 500 | 588 | 2,644 | 88 | 64 | $0.99B |
| cwav | Cold Wave | 3,144 | 3,232 | 0 | 88 | 67 | $9.88B |
| drgt | Drought | 3,144 | 3,225 | 0 | 88 | 384 | $2.68B |
| erqk | Earthquake | 3,144 | 3,232 | 0 | 88 | 7 | $26.48B |
| hail | Hail | 3,144 | 3,225 | 0 | 88 | 18 | $3.20B |
| hwav | Heat Wave | 3,114 | 3,202 | 0 | 118 | 52 | $7.13B |
| hrcn | Hurricane | 2,397 | 2,485 | 747 | 88 | 167 | $14.20B |
| istm | Ice Storm | 3,001 | 3,001 | 231 | 0 | 0 | $1.00B |
| ifld | Inland Flooding | 3,144 | 3,232 | 0 | 88 | 4 | $65.27B |
| lnds | Landslide | 3,144 | 3,222 | 0 | 88 | 0 | $0.54B |
| ltng | Lightning | 3,144 | 3,222 | 0 | 88 | 0 | $1.62B |
| swnd | Strong Wind | 3,144 | 3,225 | 0 | 88 | 23 | $3.18B |
| trnd | Tornado | 3,144 | 3,225 | 0 | 88 | 0 | $11.55B |
| tsun | Tsunami | 65 | 119 | 2,805 | 362 | 0 | $1.10B |
| vlcn | Volcanic Activity | 307 | 360 | 2,872 | 53 | 24 | $0.06B |
| wfir | Wildfire | 3,144 | 3,144 | 0 | 88 | 1 | $3.89B |
| wntw | Winter Weather | 3,142 | 3,230 | 2 | 88 | 34 | $0.55B |

Notes:

- **EAL components per hazard** (`hazards.<code>.ealBuildings` / `.ealAgriculture` /
  `.ealPopulationEquiv` / `.ealPopulationPersons`, from `<PREFIX>_EALB` / `_EALA` /
  `_EALPE` / `_EALP`, verified against `NRIDataDictionary.csv`): a component is
  present exactly where that hazard's EAL total is present, **except** components
  FEMA does not model for the hazard, which have no source column at all and export
  as `null` for every county — never zero-filled. Agriculture is modeled for only
  10 of 18 hazards (cwav, drgt, hail, hwav, hrcn, ifld, swnd, trnd, wfir, wntw);
  avln, cfld, erqk, istm, lnds, ltng, tsun and vlcn have `ealAgriculture: null`
  throughout. Drought is the mirror case: agriculture only, so its
  `ealBuildings`, `ealPopulationEquiv` and `ealPopulationPersons` are `null`
  throughout (present counts: ealAgriculture 3,225; the other three 0).
- EAL is present for slightly more counties than the score for several hazards
  (e.g. coastal flooding: 588 vs 500) because territory counties have EAL values
  but no score. Do not assume score and EAL nulls coincide.
- "No Rating" counties still have a numeric score and EAL (verified for all
  12 hazards where the label occurs); only the categorical rating is withheld.
- Inland flooding is by far the largest single-hazard EAL nationally:
  $65.27B of the $153.75B all-hazard total (42.5%).

## 3. Value ranges (raw values, before output rounding)

| Field | n | Min | Median | Mean | Max | Sum |
|---|---:|---:|---:|---:|---:|---:|
| Population (2020) | 3,232 | 64 (Loving, TX) | 25,792 | 103,565 | 10,005,712 (Los Angeles, CA) | 334,721,307 |
| Building value ($) | 3,232 | $56.9M (Loving, TX) | $6.24B | $21.62B | $1,703.7B (Los Angeles, CA) | $69.89 trillion |
| Area (sq mi) | 3,232 | 2.07 (Falls Church, VA) | 645.83 | 1,190.95 | 149,363.64 (Yukon-Koyukuk, AK) | 3,849,163 |
| Overall risk score | 3,144 | 0.03 | 50.02 | 50.02 | 100.00 (Los Angeles, CA) | — |
| EAL score | 3,232 | 0.03 | 50.02 | 50.02 | 100.00 | — |
| Social vulnerability score | 3,144 | 10.62 | 50.03 | 50.62 | 100.00 | — |
| Community resilience score | 3,144 | 0.03 | 50.02 | 50.02 | 100.00 | — |
| Total expected annual loss ($/yr) | 3,232 | $58,037 (Loving, TX) | $14.76M | $47.57M | $7,601.8M (Los Angeles, CA) | $153.75B |

Overall risk rating distribution: Very Low 1,345; Relatively Low 1,200;
Relatively Moderate 420; Relatively High 162; Very High 17; Insufficient Data 88.

Consistency check: the sum of the 18 hazard EALs equals the composite `EAL_VALT`
total exactly ($153,754,543,989; difference $0), so hazard shares of a county's
total are arithmetically meaningful.

EAL component sums (exported values, all 3,232 counties): buildings
$108,220,110,631 (70.4% of total EAL), agriculture $4,819,151,618 (3.1%),
population equivalence $40,715,281,729 (26.5%), underlying population
2,971.92 fatality-equivalents/year. The three dollar components sum to each
county's `ealTotal` within $11 in the exported rounded dollars; the residual is
in the source itself (raw `EAL_VALB + EAL_VALA + EAL_VALPE − EAL_VALT` differs
from zero by up to $10.06, e.g. Collin County, TX), not introduced by rounding.

## 4. Spot-check — Suffolk County, NY (FIPS 36103)

Values as stored in `counties.json` (scores 2 dp, money rounded to $1):

| Field | Value |
|---|---|
| County / State | Suffolk, New York (NY) |
| Population (2020) | 1,524,969 (25th of 3,232) |
| Building value | $391,888,251,724 (14th) |
| Area | 2,397.21 sq mi |
| Overall risk score (`RISK_SCORE`, national percentile rank) | 97.33 — "Relatively High" (85th of 3,144 scored) |
| Total expected annual loss | $320,508,679/yr (68th of 3,232); EAL score 97.93 |
| EAL components | buildings $277,471,032 + agriculture $2,738,688 + population equivalence $40,298,959 = $320,508,679 (exact); population 2.94153 fatality-equivalents/yr |
| Social vulnerability | 21.63 — "Relatively Low" |
| Community resilience | 94.05 — "Very High" |
| Inland flooding | score 98.31 "Relatively High"; EAL $193,341,419/yr (40th nationally; 60.3% of Suffolk's total EAL) = buildings $191,609,717 + agriculture $26,364 + population equivalence $1,705,338; population 0.124477 fatality-equivalents/yr |
| Coastal flooding | score 98.60 "Very High"; EAL $25,320,023/yr (4th of 588 counties with a value) |
| Hurricane | score 96.83; EAL $42,720,766/yr |
| Winter weather | score 98.82 "Very High"; EAL $2,020,650/yr |
| Avalanche / volcanic activity | null score & EAL — "Not Applicable" |
| Tsunami | null score & EAL — "Insufficient Data" |

## 5. Transformations applied by the build script

- `fips` zero-padded to 5 characters (raw values such as Alabama's `1001` become `01001`).
- Scores and area rounded to 2 decimal places; money (`buildingValue`,
  `ealTotal`, `ealBuildings`, `ealAgriculture`, `ealPopulationEquiv`, hazard
  `eal` and its three dollar components) rounded to the nearest dollar;
  population stored as an integer; `ealPopulationPersons` (overall and
  per-hazard) rounded to 6 decimal places, since typical values are far below 1.
- The composite risk measure exported is `RISK_SCORE` only (`overall.riskScore`).
- Blank, non-numeric or `-9999` values become `null`, as do EAL components FEMA
  does not model for a hazard (no source column) — components are never
  zero-filled. Rating strings are passed through verbatim, including
  "Not Applicable", "Insufficient Data" and "No Rating".
- Hazard display names are read from `data/NRI_HazardInfo.csv` at build time.
- No rows are dropped, imputed or re-ordered beyond the raw file order.

## 6. Caveats for analysis and display

1. **Quarantined field (anomaly note).** The source column `RISK_SPCTL` —
   defined in the v1.20 data dictionary as the composite *state* percentile —
   duplicates the national `RISK_SCORE` exactly for all 3,144 scored counties in
   this extract (Suffolk's true within-New-York percentile would be 91.9, not
   the stored 97.3), so it cannot be a state percentile. It is quarantined: the
   former `riskPercentile` export has been purged from the build script and
   `counties.json`, and only `RISK_SCORE` is used. Do not reintroduce it unless
   a future FEMA extract passes the equality check against `RISK_SCORE`.
2. **Scores are relative, not absolute.** A score of 97.33 places a county near
   the top of the national distribution; it is not a probability, a return period,
   or a percentage of value at risk. Ratings ("Relatively High", etc.) are
   categorical bands of the same relative scale.
3. **Null ≠ zero.** "Not Applicable" (e.g. avalanche in Florida, tsunami inland),
   "Insufficient Data" (the 88 territory records; tsunami in 362 counties) and
   "No Rating" are three different states and should get distinct legend treatment
   or, at minimum, a single clearly-labelled "No data / not applicable" class.
4. **EAL is a modelled expectation, not observed loss.** Expected annual loss
   combines hazard frequency/probability, exposed building/population/agriculture
   value and historic loss ratios. Hazard models use different periods of record
   (e.g. hurricane 1851–2024, inland flooding 1996–2023, wildfire a 2024
   probability model — see `NRI_HazardInfo.csv`), so cross-hazard EAL comparisons
   inherit those modelling differences. EAL totals include a monetised population
   component, not just property damage: nationally 26.5% of EAL is population
   equivalence (expected fatality-equivalents at $13.7M each). The exported
   `ealBuildings` / `ealAgriculture` / `ealPopulationEquiv` /
   `ealPopulationPersons` fields (overall and per hazard) exist so every display
   can show that split instead of labelling the total as property loss.
5. **Extreme right skew.** County EAL spans $58k to $7.60B (median $14.8M);
   Los Angeles County alone is $7.60B/yr, ~5% of the national total. Use a log or
   quantile colour scale for EAL maps, and per-capita or per-building-value
   normalisation when the story is about relative burden rather than absolute dollars.
6. **Exposure is a snapshot.** Population is the 2020 Census count and building
   value is a fixed inventory; neither reflects post-2020 growth, so fast-growing
   counties' current exposure is understated.
7. **County geography varies enormously** (2.07 to 149,363.64 sq mi). Choropleth
   area is not population or risk; consider a population cartogram or dot-density
   companion view for national maps, and always label Alaska/Hawaii/territory insets.

## 7. Verification performed

- Re-read `counties.json` after generation: valid JSON, `metadata.countyCount`
  = 3,232, 3,232 county records, 3,232 unique 5-character FIPS codes, all 18
  hazard keys present in the same order on every record, 88 null overall risk scores.
- Every exported risk score and EAL component field (overall + 18 hazards ×
  3,232 counties = 248,864 values) cross-checked against the raw CSV, including
  null-vs-value agreement for unmodeled components: 0 mismatches.
- The quarantined field named in caveat 1 appears nowhere in
  `scripts/build_county_dataset.py` or `counties.json` (grep-verified, 0 hits);
  it is mentioned only in that caveat.
- Suffolk County record (36103) verified in full against the raw row (Section 4),
  including the exact component sum $277,471,032 + $2,738,688 + $40,298,959
  = $320,508,679.
- Hazard EAL sums reconcile exactly with the composite EAL total (Section 3);
  dollar components reconcile with their totals within the source's own
  ≤$10.06 residual (Section 3).
