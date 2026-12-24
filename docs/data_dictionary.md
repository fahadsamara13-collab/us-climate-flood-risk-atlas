# Data Dictionary — Fields Used by the U.S. Climate & Flood Risk Atlas

This dictionary documents the fields of FEMA's National Risk Index (NRI) county
table that this project uses. Field names, aliases, and types are transcribed
from **`data/NRIDataDictionary.csv`** (FEMA National Risk Index Data
Dictionary, **version 1.20.0, December 2025**; 479 fields). The county file
itself, **`data/NRI_Table_Counties.csv`**, contains **3,232 records × 465
fields**; the difference is fields that exist in the full NRI schema but not
in the county CSV (geometry `Shape`, `Shape_Length`, `Shape_Area`, census-tract
identifiers `TRACT`/`TRACTFIPS`, and tribal-area fields such as `AIANNHCE`,
`FEDREG2020`, `FEDERAL_ID`, `JURS_*`, `HIFLD_*`), which this project does not
use. `OID_` in the county CSV corresponds to `OBJECTID` in the dictionary.

Conventions used below:

- **Score** = national percentile, 0–100 (higher = higher relative standing).
- **Rating** = qualitative band: "Very Low", "Relatively Low", "Relatively
  Moderate", "Relatively High", "Very High", plus "Insufficient Data" /
  "No Rating" where no score could be computed.
- **State percentile** = percentile within the county's own state. The atlas
  has **no state-percentile view** (verified 2026-12-23); these fields are
  documented as source fields and quoted only where explicitly labelled.
  `RISK_SPCTL` is quarantined — see the anomaly note in §2, which is the same
  note as `methodology.md` §4.
- Dollar values are in December 2024 dollars (per FEMA metadata).
- See [`methodology.md`](methodology.md) for interpretation guidance.

## 1. County identification and exposure base

| Field | FEMA alias | Type | Notes |
|---|---|---|---|
| `OID_` | OBJECTID | Integer | Row identifier in the county CSV |
| `NRI_ID` | National Risk Index ID | String | FEMA's record ID; retained for traceability |
| `STATE` | State Name | String | |
| `STATEABBRV` | State Name Abbreviation | String | |
| `STATEFIPS` | State FIPS Code | String | |
| `COUNTY` | County Name | String | |
| `COUNTYTYPE` | County Type | String | e.g., County, Parish, Borough, Municipio |
| `COUNTYFIPS` | County FIPS Code | String | |
| `STCOFIPS` | State-County FIPS Code | String | **Primary join key** used by this project |
| `POPULATION` | Population (2020) | Integer | 2020 Census population |
| `BUILDVALUE` | Building Value ($) | Double | Total building value in county (Hazus 6.0 basis) |
| `AGRIVALUE` | Agriculture Value ($) | Double | Total agriculture value (USDA 2017 Census of Agriculture basis) |
| `AREA` | Area (sq mi) | Double | County area |
| `NRI_VER` | National Risk Index Version | String | "December 2025" on all 3,232 rows in this release |

## 2. Composite Risk Index (all 18 hazards)

| Field | FEMA alias | Type | Notes |
|---|---|---|---|
| `RISK_VALUE` | National Risk Index – Value – Composite | Double | Underlying risk value (EAL adjusted by Community Risk Factor); basis for the score. Null for "Insufficient Data" counties |
| `RISK_SCORE` | National Risk Index – Score – Composite | Double | National percentile 0–100. Present for 3,144 of 3,232 counties |
| `RISK_RATNG` | National Risk Index – Rating – Composite | String | Rating band; 88 counties are "Insufficient Data" in this release |
| `RISK_SPCTL` | National Risk Index – State Percentile – Composite | Double | ⚠️ **Quarantined — do not use.** The dictionary defines this as the composite *state* percentile, but in the December 2025 county extract its values are **exactly identical to the national `RISK_SCORE` for all 3,144 scored counties** (max difference 0.0), while `EAL_SPCTL`/`RESL_SPCTL` validate exactly as within-state ranks. Suffolk's stored value (97.3) is its national percentile (rank #85 of 3,144); a true New York state percentile would be 91.9 (57th of 62 counties ascending, 6th highest). Use `RISK_SCORE` only. Full proof: `../review/methodology_fixes.md` §0; identical note in `methodology.md` §4. Definition source: FEMA v1.20 data dictionary via <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data> |

## 3. Composite Expected Annual Loss (EAL)

| Field | FEMA alias | Type | Notes |
|---|---|---|---|
| `EAL_SCORE` | Expected Annual Loss – Score – Composite | Double | National percentile of total EAL |
| `EAL_RATNG` | Expected Annual Loss – Rating – Composite | String | Rating band |
| `EAL_SPCTL` | Expected Annual Loss – State Percentile – Composite | Double | Percentile within state. Validated: reproduces exactly as within-state rank of `EAL_VALT`. Not displayed as a view in this atlas |
| `EAL_VALT` | Expected Annual Loss – Total – Composite | Double | Total modeled average loss, $/yr, all hazards |
| `EAL_VALB` | Expected Annual Loss – Building Value – Composite | Double | Building component, $/yr |
| `EAL_VALP` | Expected Annual Loss – Population – Composite | Double | Population component: expected population loss in fatality-equivalent persons/yr (national sum 2,970/yr at 3 s.f., 2,972 to the nearest person) |
| `EAL_VALPE` | Expected Annual Loss – Population Equivalence – Composite | Double | Population component monetized at $13.7M per fatality-equivalent person; the form included in `EAL_VALT`. Never present total EAL without disclosing this component (nationally $40.7B, 26.5% of $154B total EAL; buildings $108B, 70.4%; agriculture $4.82B, 3.1%) |
| `EAL_VALA` | Expected Annual Loss – Agriculture Value – Composite | Double | Agriculture component, $/yr |

### Expected Annual Loss Rate (relative to exposed value) — source fields, NOT used

**Status (verified 2026-12-23): no EAL-rate / loss-rate view exists in this
atlas.** The app's map metrics are Risk score, EAL total, and EAL per capita
(atlas-derived, §6); no script or app code reads the `ALR_*` fields below.
They are documented so a future loss-rate view can be built and labelled
correctly — per exposed dollar, not per resident.

| Field | FEMA alias | Type |
|---|---|---|
| `ALR_VALB` | Expected Annual Loss Rate – Building – Composite | Double |
| `ALR_VALP` | Expected Annual Loss Rate – Population – Composite | Double |
| `ALR_VALA` | Expected Annual Loss Rate – Agriculture – Composite | Double |
| `ALR_NPCTL` | Expected Annual Loss Rate – National Percentile – Composite | Double |
| `ALR_VRA_NPCTL` | Social Vulnerability and Community Resilience Adjusted Expected Annual Loss Rate – National Percentile – Composite | Double |

## 4. Social Vulnerability, Community Resilience, Community Risk Factor

| Field | FEMA alias | Type | Notes |
|---|---|---|---|
| `SOVI_SCORE` | Social Vulnerability – Score | Double | Higher = more vulnerable. Source: Census Community Resilience Estimates (v1.20 does **not** use USC SoVI or CDC/ATSDR SVI). Observed range ≈10.6–100, so do not describe it as a clean national percentile; show with its FEMA rating label |
| `SOVI_RATNG` | Social Vulnerability – Rating | String | Rating band |
| `SOVI_SPCTL` | Social Vulnerability – State Percentile | Double | Percentile within state (differs from `SOVI_SCORE`, as documented). Not displayed as a view |
| `RESL_SCORE` | Community Resilience – Score | Double | National percentile; higher = more resilient. Source: Univ. of South Carolina BRIC 2020, FEMA-modified |
| `RESL_RATNG` | Community Resilience – Rating | String | Rating band |
| `RESL_SPCTL` | Community Resilience – State Percentile | Double | Percentile within state. Validated: reproduces exactly as within-state rank. Not displayed as a view |
| `RESL_VALUE` | Community Resilience – Value | Double | Underlying resilience value (range ≈ 1.86–2.88 in this release) |
| `CRF_VALUE` | Community Risk Factor – Value | Double | Combined vulnerability/resilience adjustment applied to EAL (range ≈ 0.52–2.00 in this release) |

## 5. Per-hazard fields — the repeating pattern

Each of the 18 hazards repeats the same field pattern under its prefix
(`AVLN`, `CFLD`, `CWAV`, `DRGT`, `ERQK`, `HAIL`, `HWAV`, `HRCN`, `ISTM`,
`IFLD`, `LNDS`, `LTNG`, `SWND`, `TRND`, `TSUN`, `VLCN`, `WFIR`, `WNTW` — see
`methodology.md` §5 for hazard names and periods of record). Aliases below use
inland flooding (`IFLD`) as the worked example, exactly as given in
`NRIDataDictionary.csv`; substitute the hazard name/prefix for other hazards.

| Pattern | Example alias (IFLD) | Type | Meaning |
|---|---|---|---|
| `<HAZ>_EVNTS` | Inland Flooding – Number of Events | Double | Events in the period of record |
| `<HAZ>_AFREQ` | Inland Flooding – Annualized Frequency | Double | Events per year (or annual probability for probability-modeled hazards) |
| `<HAZ>_EXPB` | Inland Flooding – Exposure – Building Value | Double | Building value exposed, $ |
| `<HAZ>_EXPP` | Inland Flooding – Exposure – Population | Double | Population exposed |
| `<HAZ>_EXPPE` | Inland Flooding – Exposure – Population Equivalence | Double | Exposed population in dollar equivalence |
| `<HAZ>_EXPA` | Inland Flooding – Exposure – Agriculture Value | Double | Agriculture value exposed, $ |
| `<HAZ>_EXPT` | Inland Flooding – Exposure – Total | Double | Total exposure |
| `<HAZ>_EXP_AREA` | Inland Flooding – Exposure – Impacted Area (sq mi) | Double | Hazard footprint area in county |
| `<HAZ>_HLRB` | Inland Flooding – Historic Loss Ratio – Buildings | Double | Share of exposed building value typically lost per event |
| `<HAZ>_HLRP` | Inland Flooding – Historic Loss Ratio – Population | Double | Population loss ratio |
| `<HAZ>_HLRA` | Inland Flooding – Historic Loss Ratio – Agriculture | Double | Agriculture loss ratio |
| `<HAZ>_HLRR` | Inland Flooding – Historic Loss Ratio – Total Rating | String | Rating of the total historic loss ratio |
| `<HAZ>_EALB` | Inland Flooding – Expected Annual Loss – Building Value | Double | Building EAL, $/yr |
| `<HAZ>_EALP` | Inland Flooding – Expected Annual Loss – Population | Double | Population EAL |
| `<HAZ>_EALPE` | Inland Flooding – Expected Annual Loss – Population Equivalence | Double | Population EAL in dollar equivalence |
| `<HAZ>_EALA` | Inland Flooding – Expected Annual Loss – Agriculture Value | Double | Agriculture EAL, $/yr |
| `<HAZ>_EALT` | Inland Flooding – Expected Annual Loss – Total | Double | **Total hazard EAL, $/yr** — primary flood/ranking field |
| `<HAZ>_EALS` | Inland Flooding – Expected Annual Loss Score | Double | National percentile of hazard EAL |
| `<HAZ>_EALR` | Inland Flooding – Expected Annual Loss Rating | String | Rating band |
| `<HAZ>_ALRB` | Inland Flooding – Expected Annual Loss Rate – Building | Double | Building loss rate |
| `<HAZ>_ALRP` | Inland Flooding – Expected Annual Loss Rate – Population | Double | Population loss rate |
| `<HAZ>_ALRA` | Inland Flooding – Expected Annual Loss Rate – Agriculture | Double | Agriculture loss rate |
| `<HAZ>_ALR_NPCTL` | Inland Flooding – Expected Annual Loss Rate – National Percentile | Double | National percentile of hazard loss rate |
| `<HAZ>_RISKV` | Inland Flooding – Hazard Type Risk Index Value | Double | Hazard risk value (EAL × Community Risk Factor) |
| `<HAZ>_RISKS` | Inland Flooding – Hazard Type Risk Index Score | Double | National percentile hazard risk score |
| `<HAZ>_RISKR` | Inland Flooding – Hazard Type Risk Index Rating | String | Rating band |

### Exceptions to the pattern (verified against `NRIDataDictionary.csv`)

- **Drought (`DRGT`) is agriculture-only.** It has no building/population
  fields: no `DRGT_EXPB`, `DRGT_EXPP`, `DRGT_EXPPE`, `DRGT_HLRB`, `DRGT_HLRP`,
  `DRGT_EALB`, `DRGT_EALP`, `DRGT_EALPE`, `DRGT_ALRB`, or `DRGT_ALRP`. This
  matches the `EAL_Building`/`EAL_Population` = 0 flags for drought in
  `NRI_HazardInfo.csv`.
- **Agriculture fields exist for only 10 hazards** — cold wave, drought, hail,
  heat wave, hurricane, inland flooding, strong wind, tornado, wildfire, and
  winter weather (`CWAV`, `DRGT`, `HAIL`, `HWAV`, `HRCN`, `IFLD`, `SWND`,
  `TRND`, `WFIR`, `WNTW`). The other eight hazards have no `<HAZ>_EXPA`,
  `<HAZ>_HLRA`, `<HAZ>_EALA`, or `<HAZ>_ALRA`.
- All other pattern fields (`_EVNTS`, `_AFREQ`, `_EXPT`, `_EXP_AREA`, `_HLRR`,
  `_EALT`, `_EALS`, `_EALR`, `_ALR_NPCTL`, `_RISKV`, `_RISKS`, `_RISKR`) exist
  for all 18 hazards.

## 6. Derived fields created by this project

Any field not listed above is computed by this project from the published
fields and is labeled as derived wherever it appears (e.g., in
`data/processed/` extracts). Current derived quantities include:

| Derived quantity | Definition |
|---|---|
| Flood EAL (combined) | **Defined for all 3,232 records** (binding project convention, `methodology.md` §6): `IFLD_EALT` (published for all 3,232) plus `CFLD_EALT` where published — 588 counties = 500 scored + 88 territory counties. For the 2,644 counties rated "Not Applicable" for coastal flooding, `CFLD_EALT` is blank because the hazard does not apply; they contribute the inland value alone, labelled **inland-only (coastal not applicable)** — a defined absence, not an imputed zero. The 88 territory counties lack `SOVI_SCORE`/`RESL_SCORE`/`RISK_SCORE` only; their flood EAL is published, so they are included in combined-flood totals/shares/ranks with an extra-caution caveat, and remain no-data on risk-score surfaces. National combined flood EAL ≈$66.3B/yr = 43.1% of ≈$154B/yr national total EAL (all 3,232; not a lower bound). Suffolk County combined flood ≈$219M/yr ranks **#33 of 3,232**. Scored-universe values (≈$65.9B/yr = 43.9% of scored-county EAL; Suffolk #33 of 3,144) are secondary robustness checks only, always labelled as such |
| Flood share of total EAL | Combined flood EAL (above) / `EAL_VALT`, computed for all 3,232 records (2,644 inland-only, labelled; 88 territory counties included on published EAL, extra caution). Median county flood share is **42.1% over all 3,232 counties** — always quote it with that universe. The scored-universe median, 42.7% over the 3,144 scored counties, is a secondary robustness figure only |
| EAL per capita | `EAL_VALT / POPULATION` (2020 population). App map metric + normalization analysis; burden intensity, not a cash loss per resident. Suffolk ≈ $210/yr vs. county median ≈ $564/yr |
| Building intensity | `EAL_VALB / BUILDVALUE × 1e9` (building EAL per $1B building value), normalization analysis only |
| Hazard rank within county | Rank of `<HAZ>_EALT` across the 18 hazards for that county |
| Dominant hazard | Hazard with maximum `<HAZ>_EALT` in the county |

No published FEMA score, rating, or EAL value is altered, rescaled, or imputed
by this project. Counties with "Insufficient Data" / "No Rating" are carried
through as missing *for scores* (the 88 territory counties lack
`SOVI_SCORE`/`RESL_SCORE`/`RISK_SCORE` only; their published EAL values are
carried through as values, flagged for extra caution). The processed extract `data/processed/counties.json`
(built by `scripts/build_county_dataset.py`) carries, per county and per
hazard: score, rating, total EAL, and the three EAL components
(`ealBuildings`, `ealAgriculture`, `ealPopulationEquiv` in $/yr, plus
`ealPopulationPersons` in fatality-equivalents/yr; blank/not-modeled
components export as `null`, never 0). It deliberately does **not** export
`RISK_SPCTL`. Source file fingerprint and run order: `methodology.md` §9.

## 7. Sources

- `data/NRIDataDictionary.csv` — FEMA National Risk Index Data Dictionary,
  version 1.20.0, December 2025 (field names, aliases, types).
- `data/NRI_Table_Counties.csv` — FEMA National Risk Index county table,
  December 2025 release, v1.20 (3,232 × 465).
- `data/NRI_HazardInfo.csv` — hazard prefixes, frequency models, periods of
  record, EAL consequence coverage.
- `data/NRI_metadata_December2025.pdf` — FEMA metadata: component sources
  (Census Community Resilience Estimates; BRIC 2020), exposure basis (Hazus
  6.0; USDA 2017 Census of Agriculture; December 2024 dollars), boundaries
  (Census 2021 TIGER/Line; Connecticut 2024), and use terms.

This product uses the Federal Emergency Management Agency's National Risk
Index dataset API or downloadable datasets but is not endorsed by FEMA. The
Federal Government or FEMA cannot vouch for the data or analyses derived from
these data after the data have been retrieved from the Agency's website(s).
