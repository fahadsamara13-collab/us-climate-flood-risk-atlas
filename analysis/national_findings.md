# U.S. Climate & Flood Risk Atlas — National Findings

> Historical baseline, not a climate forecast: scores are built mainly from past hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not project future climate conditions.

Source: FEMA National Risk Index v1.20 (December 2025), 3,232 county records of which 3,144 are scored and 88 territory counties are "Insufficient Data" with no composite score, across 18 natural hazards. Computed from the county table by `analysis/compute_rankings.py`; machine-readable results (rounded publishable values plus a labelled raw audit section) are in `analysis/top_rankings.json`.

**How to read percentiles.** Scores are national percentile ranks among the 3,144 U.S. counties FEMA could score in the December 2025 National Risk Index (88 territory counties have insufficient data and no score). A score of 97.3 means the county's modeled risk value is higher than about 97.3% of scored counties. It is a rank, not a probability, not a percentage of land or residents affected, and not a forecast. Hazard scores are percentile ranks among the counties scored for that hazard only; the denominator n is stated with every hazard table.

**How to read EAL.** Expected annual loss (EAL) is FEMA's modeled long-run average loss per year, in December 2024 dollars. It sums three unlike things: building damage, agricultural loss, and expected deaths and injuries converted to dollars at $13.7 million per fatality-equivalent (the federal value-of-statistical-life convention; ten injuries count as one fatality-equivalent). It is not a prediction for next year — most years lose far less, and a catastrophic year can lose many times the average. Every EAL figure below is a total unless labelled otherwise, and its buildings / population-equivalence / agriculture split is shown as B/P/A shares.

**Rounding and uncertainty.** Rounding rule: percentiles and shares to one decimal; money and population to three significant figures; per-capita EAL to the nearest dollar; ranks are integers with denominators, ordered by unrounded source values. Components may not sum exactly to totals after rounding. FEMA publishes no confidence intervals in the county table, so small differences between neighbouring ranks are noise. Raw source values are kept only in the labelled audit_raw_values section of top_rankings.json. These are modeled estimates, not measurements; flood-loss research finds absolute expected-annual-damage estimates can plausibly vary several-fold under alternative assumptions, even when relative comparisons are more stable.

## Headline findings

- **Modeled national EAL totals $154B/yr** across all 3,232 county records and 18 hazards: buildings $108B/yr (70.4%), population equivalence $40.7B/yr (26.5%, about 2,970 expected fatality-equivalents/yr at $13.7M each), agriculture $4.82B/yr (3.1%). The median county's EAL per capita is $564/yr (median over 3,232 counties) — the normalized companion to every absolute ranking below.
- **Inland Flooding is the costliest hazard nationally** at $65.3B/yr (42.5% of national EAL; published for 3,232 counties), followed by Earthquake ($26.5B/yr, 17.2%) and Hurricane ($14.2B/yr, 9.2%). The top three hazards are 68.9% of modeled EAL. Hazard inputs cover different periods and methods, so cross-hazard ranks compare estimates of unequal vintage and uncertainty.
- **Flooding combined (all 3,232 records):** under the single project convention (combined flood EAL defined for all 3,232 records: inland EAL published for all 3,232, coastal EAL for 588 counties = 500 scored + 88 territory counties, and 2,644 coastal 'Not Applicable' counties inland-only, labelled as such; the 88 territory counties lack SOVI/RESL/RISK scores only -- their flood EAL is published, so they are included with an extra-caution caveat), combined flood EAL is $66.3B/yr -- inland $65.3B/yr plus coastal $993M/yr -- 43.1% of national total EAL ($154B/yr over all 3,232 records; split B/P/A 96.4/2.9/0.7%; not a lower bound). The median county flood share is 42.1% over all 3,232 counties. Inland flooding ranks #1 of 18 hazards by national EAL; coastal flooding ranks #14 of 18. Secondary robustness check only (scored universe): combined flood EAL is $65.9B/yr (43.9% of scored-county EAL) and the median county flood share is 42.7% over the 3,144 scored counties. This atlas-derived sum excludes hurricane-attributed flood damage, and real compound events do not respect hazard silos.
- **Risk is concentrated.** Only 17 of 3,144 scored counties are rated **Very High** overall, yet they hold 52.6M people (15.7% of the dataset population) and $32.9B/yr (21.4%) of national EAL — $625 per capita/yr in those counties. Rating bands are not percentile quintiles: 17 counties are Very High while 1,345 are Very Low, because bands are cut from the skewed distribution of risk values.
- **Los Angeles County, CA ranks #1 of 3,144 scored counties** (percentile 100.0, rating Very High) with total EAL $7.60B/yr ($760 per capita/yr; split B/P/A 78.2/21.8/<0.1%) — about 3.1× the next county by EAL (Cook, IL, $2.42B/yr, $460 per capita/yr). The top 15 counties by absolute EAL hold 20.4% of national EAL; absolute ranks reward exposed population and building value, so read them with the per-capita column.
- **Tie/rounding note at the top:** 4 counties sit at or above the 99.9th percentile (of 3,144 scored). Los Angeles is the only county at exactly 100.0 before rounding; Cook County displays as 100.0 at one-decimal rounding while remaining rank #2. Ranks follow unrounded values, and percentile gaps are not risk ratios.
- **California has the largest state EAL total** at $30.2B/yr (19.6% of national EAL; $765 per capita/yr) across 58 counties, ahead of Texas ($12.3B/yr; $424 per capita/yr across 254 counties) and Florida ($8.79B/yr; $409 per capita/yr across 67 counties). Each per-capita figure divides the state's summed county EAL by its summed county population (2020 Census populations in the NRI table; state denominators: California 39.5M, Texas 29.1M, Florida 21.5M residents), so the absolute state ranking — which rewards population — is paired with its per-resident companion.
- **Case study — Suffolk County, NY:** percentile 97.3 of 3,144 scored counties (rank #85 of 3,144; rating Relatively High), total EAL $321M/yr (rank #68 of 3,232; split B/P/A 86.6/12.6/0.9%), but only $210 per capita/yr versus the $564 county median — exposure-driven, not per-resident extreme. Inland flooding is $193M/yr (rank #40 of 3,232 with inland-flood EAL values); coastal flooding is $25.3M/yr (EAL rank #4 of 588 with coastal-flood EAL values; score percentile 98.6 among 500 scored for coastal flooding, rating Very High). Combined flooding is $219M/yr (68.2% of Suffolk's total EAL), rank #33 of 3,232 under the project convention above (secondary robustness check only: also #33 of 3,144 scored counties).

## Top 25 counties by overall risk score (RISK_SCORE, n=3,144 scored)

| Rank | County | State | Total EAL/yr | EAL/capita/yr | Split B/P/A % | Overall percentile (n=3,144 scored) | Rating | Population |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | Los Angeles | CA | $7.60B | $760 | 78.2/21.8/<0.1 | 100.0 | Very High | 10.0M |
| 2 | Cook | IL | $2.42B | $460 | 52.0/48.0/<0.1 | 100.0 | Very High | 5.27M |
| 3 | Harris | TX | $2.22B | $469 | 71.9/28.0/0.1 | 99.9 | Very High | 4.73M |
| 4 | Riverside | CA | $2.27B | $937 | 89.8/10.1/0.1 | 99.9 | Very High | 2.42M |
| 5 | Maricopa | AZ | $2.20B | $497 | 54.7/45.0/0.3 | 99.9 | Very High | 4.42M |
| 6 | San Bernardino | CA | $2.08B | $952 | 86.1/13.9/<0.1 | 99.8 | Very High | 2.18M |
| 7 | Orange | CA | $1.93B | $605 | 82.8/17.2/<0.1 | 99.8 | Very High | 3.18M |
| 8 | Alameda | CA | $1.88B | $1,123 | 71.9/28.0/0.1 | 99.8 | Very High | 1.68M |
| 9 | Santa Clara | CA | $1.97B | $1,016 | 79.8/19.2/0.9 | 99.7 | Very High | 1.93M |
| 10 | San Diego | CA | $1.54B | $467 | 90.4/9.4/0.1 | 99.7 | Very High | 3.30M |
| 11 | King | WA | $1.68B | $741 | 69.2/30.8/<0.1 | 99.7 | Very High | 2.27M |
| 12 | Dallas | TX | $973M | $373 | 55.4/44.5/<0.1 | 99.7 | Very High | 2.61M |
| 13 | Miami-Dade | FL | $825M | $306 | 71.8/17.2/11.0 | 99.6 | Very High | 2.70M |
| 14 | Philadelphia | PA | $667M | $416 | 46.7/53.3/<0.1 | 99.6 | Very High | 1.60M |
| 15 | Clark | NV | $813M | $359 | 58.2/41.8/<0.1 | 99.6 | Very High | 2.26M |
| 16 | San Francisco | CA | $853M | $977 | 63.2/36.7/0.1 | 99.5 | Very High | 874k |
| 17 | Contra Costa | CA | $971M | $833 | 82.6/17.0/0.4 | 99.5 | Very High | 1.17M |
| 18 | Broward | FL | $648M | $334 | 87.5/12.3/0.1 | 99.5 | Relatively High | 1.94M |
| 19 | Bexar | TX | $619M | $309 | 64.8/34.8/0.5 | 99.4 | Relatively High | 2.01M |
| 20 | Ventura | CA | $762M | $904 | 82.7/16.8/0.5 | 99.4 | Relatively High | 843k |
| 21 | Shelby | TN | $555M | $597 | 56.9/43.1/<0.1 | 99.4 | Relatively High | 930k |
| 22 | St. Louis | MO | $753M | $750 | 49.6/50.3/<0.1 | 99.3 | Relatively High | 1.00M |
| 23 | Fresno | CA | $557M | $553 | 50.7/7.7/41.6 | 99.3 | Relatively High | 1.01M |
| 24 | Kings | NY | $375M | $137 | 66.7/33.3/<0.1 | 99.3 | Relatively High | 2.74M |
| 25 | San Mateo | CA | $740M | $969 | 77.5/22.2/0.4 | 99.2 | Relatively High | 764k |

Percentile = national rank among 3,144 scored counties (88 Insufficient Data counties have no score); rating is FEMA's label. Split B/P/A = buildings / population-equivalence / agriculture shares of total EAL (%); "n/m" = not modeled for that hazard. Four counties are at or above 99.9; see the tie/rounding note above.

## Top 15 counties by total EAL (EAL_VALT, n=3,232 with values)

| Rank | County | State | Total EAL/yr | EAL/capita/yr | Split B/P/A % | Overall percentile (n=3,144 scored) | Rating | Population |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | Los Angeles | CA | $7.60B | $760 | 78.2/21.8/<0.1 | 100.0 | Very High | 10.0M |
| 2 | Cook | IL | $2.42B | $460 | 52.0/48.0/<0.1 | 100.0 | Very High | 5.27M |
| 3 | Riverside | CA | $2.27B | $937 | 89.8/10.1/0.1 | 99.9 | Very High | 2.42M |
| 4 | Harris | TX | $2.22B | $469 | 71.9/28.0/0.1 | 99.9 | Very High | 4.73M |
| 5 | Maricopa | AZ | $2.20B | $497 | 54.7/45.0/0.3 | 99.9 | Very High | 4.42M |
| 6 | San Bernardino | CA | $2.08B | $952 | 86.1/13.9/<0.1 | 99.8 | Very High | 2.18M |
| 7 | Santa Clara | CA | $1.97B | $1,016 | 79.8/19.2/0.9 | 99.7 | Very High | 1.93M |
| 8 | Orange | CA | $1.93B | $605 | 82.8/17.2/<0.1 | 99.8 | Very High | 3.18M |
| 9 | Alameda | CA | $1.88B | $1,123 | 71.9/28.0/0.1 | 99.8 | Very High | 1.68M |
| 10 | King | WA | $1.68B | $741 | 69.2/30.8/<0.1 | 99.7 | Very High | 2.27M |
| 11 | San Diego | CA | $1.54B | $467 | 90.4/9.4/0.1 | 99.7 | Very High | 3.30M |
| 12 | Dallas | TX | $973M | $373 | 55.4/44.5/<0.1 | 99.7 | Very High | 2.61M |
| 13 | Contra Costa | CA | $971M | $833 | 82.6/17.0/0.4 | 99.5 | Very High | 1.17M |
| 14 | San Francisco | CA | $853M | $977 | 63.2/36.7/0.1 | 99.5 | Very High | 874k |
| 15 | Miami-Dade | FL | $825M | $306 | 71.8/17.2/11.0 | 99.6 | Very High | 2.70M |

Absolute EAL ranks are paired with EAL per capita and the B/P/A split in the same table; a high absolute rank largely reflects exposed people and building value.

## Top 15 counties by inland flooding EAL (IFLD_EALT)

Ranked by inland flooding EAL among the 3,232 counties with a published inland flooding EAL value. The hazard percentile is that hazard's own score among the 3,144 counties scored for inland flooding — a different denominator, shown separately and never merged with the EAL rank. Counties where the hazard is Not Applicable have no published EAL value here; a missing hazard score is not missing EAL (the 88 territory counties' EAL values are published), and absence is not low risk.

| Rank (of 3,232) | County | State | Inland Flooding EAL/yr | Hazard EAL/capita/yr | Split B/P/A % | Hazard percentile (n=3,144) | Hazard rating | Population |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | Los Angeles | CA | $2.81B | $281 | 99.7/0.2/<0.1 | 100.0 | Very High | 10.0M |
| 2 | Riverside | CA | $1.13B | $466 | 99.3/0.7/<0.1 | 99.9 | Very High | 2.42M |
| 3 | Harris | TX | $1.12B | $237 | 96.9/3.1/<0.1 | 100.0 | Very High | 4.73M |
| 4 | Maricopa | AZ | $1.12B | $253 | 98.8/1.2/<0.1 | 99.9 | Very High | 4.42M |
| 5 | Cook | IL | $1.10B | $208 | 99.5/0.5/<0.1 | 99.9 | Very High | 5.27M |
| 6 | San Bernardino | CA | $960M | $440 | 98.1/1.9/0.1 | 99.8 | Very High | 2.18M |
| 7 | Orange | CA | $820M | $258 | 99.8/0.2/<0.1 | 99.8 | Very High | 3.18M |
| 8 | Santa Clara | CA | $720M | $372 | 98.5/0.5/1.0 | 99.8 | Very High | 1.93M |
| 9 | San Diego | CA | $648M | $196 | 99.1/0.8/0.1 | 99.7 | Very High | 3.30M |
| 10 | Alameda | CA | $491M | $292 | 99.7/0.2/0.1 | 99.7 | Very High | 1.68M |
| 11 | King | WA | $417M | $184 | 100.0/<0.1/<0.1 | 99.5 | Very High | 2.27M |
| 12 | Contra Costa | CA | $412M | $354 | 99.5/0.2/0.2 | 99.5 | Very High | 1.17M |
| 13 | Bexar | TX | $365M | $182 | 82.8/17.2/<0.1 | 99.7 | Very High | 2.01M |
| 14 | Clark | NV | $362M | $160 | 98.7/1.3/<0.1 | 99.6 | Very High | 2.26M |
| 15 | Miami-Dade | FL | $356M | $132 | 75.5/7.6/16.8 | 99.7 | Very High | 2.70M |

## Top 15 counties by coastal flooding EAL (CFLD_EALT)

Ranked by coastal flooding EAL among the 588 counties with a published coastal flooding EAL value. The hazard percentile is that hazard's own score among the 500 counties scored for coastal flooding — a different denominator, shown separately and never merged with the EAL rank. Counties where the hazard is Not Applicable have no published EAL value here; a missing hazard score is not missing EAL (the 88 territory counties' EAL values are published), and absence is not low risk.

| Rank (of 588) | County | State | Coastal Flooding EAL/yr | Hazard EAL/capita/yr | Split B/P/A % | Hazard percentile (n=500) | Hazard rating | Population |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | Charleston | SC | $35.6M | $87 | 89.0/11.0/n/m | 99.8 | Very High | 408k |
| 2 | Bergen | NJ | $34.3M | $36 | 98.7/1.3/n/m | 100.0 | Very High | 955k |
| 3 | Cape May | NJ | $30.7M | $322 | 99.4/0.6/n/m | 99.4 | Very High | 95k |
| 4 | Suffolk | NY | $25.3M | $17 | 97.7/2.3/n/m | 98.6 | Very High | 1.52M |
| 5 | Pinellas | FL | $24.6M | $26 | 84.5/15.5/n/m | 99.2 | Very High | 959k |
| 6 | Nassau | NY | $24.3M | $17 | 96.7/3.3/n/m | 98.4 | Very High | 1.40M |
| 7 | Grays Harbor | WA | $23.8M | $316 | 86.8/13.2/n/m | 99.0 | Very High | 76k |
| 8 | Miami-Dade | FL | $22.8M | $8 | 80.1/19.9/n/m | 99.6 | Very High | 2.70M |
| 9 | Monroe | FL | $21.0M | $255 | 86.7/13.3/n/m | 98.8 | Very High | 82k |
| 10 | Marin | CA | $19.8M | $75 | 99.6/0.4/n/m | 97.2 | Very High | 262k |
| 11 | Essex | MA | $19.2M | $24 | 99.9/0.1/n/m | 97.8 | Very High | 809k |
| 12 | Ocean | NJ | $19.2M | $30 | 98.0/2.0/n/m | 98.2 | Very High | 637k |
| 13 | Manatee | FL | $17.0M | $42 | 88.6/11.4/n/m | 98.0 | Very High | 399k |
| 14 | Plymouth | MA | $14.3M | $27 | 99.8/0.2/n/m | 94.4 | Very High | 530k |
| 15 | Salem | NJ | $14.3M | $220 | 98.9/1.1/n/m | 95.8 | Very High | 65k |

## Top 15 counties by heat wave EAL (HWAV_EALT)

Ranked by heat wave EAL among the 3,202 counties with a published heat wave EAL value. The hazard percentile is that hazard's own score among the 3,114 counties scored for heat wave — a different denominator, shown separately and never merged with the EAL rank. Counties where the hazard is Not Applicable have no published EAL value here; a missing hazard score is not missing EAL (the 88 territory counties' EAL values are published), and absence is not low risk.

| Rank (of 3,202) | County | State | Heat Wave EAL/yr | Hazard EAL/capita/yr | Split B/P/A % | Hazard percentile (n=3,114) | Hazard rating | Population |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | Maricopa | AZ | $958M | $217 | <0.1/99.9/0.1 | 100.0 | Very High | 4.42M |
| 2 | Clark | NV | $295M | $130 | <0.1/100.0/<0.1 | 99.9 | Very High | 2.26M |
| 3 | Dallas | TX | $288M | $111 | <0.1/100.0/<0.1 | 99.9 | Very High | 2.61M |
| 4 | Philadelphia | PA | $256M | $160 | <0.1/100.0/<0.1 | 100.0 | Very High | 1.60M |
| 5 | St. Louis | MO | $253M | $252 | <0.1/100.0/<0.1 | 99.9 | Very High | 1.00M |
| 6 | Cook | IL | $193M | $37 | <0.1/100.0/<0.1 | 99.8 | Very High | 5.27M |
| 7 | St. Louis (city) | MO | $172M | $572 | <0.1/100.0/0.0 | 99.8 | Very High | 301k |
| 8 | Pima | AZ | $133M | $128 | <0.1/100.0/<0.1 | 99.8 | Very High | 1.04M |
| 9 | Harris | TX | $80.4M | $17 | <0.1/100.0/<0.1 | 99.7 | Very High | 4.73M |
| 10 | Tulsa | OK | $75.5M | $113 | <0.1/100.0/<0.1 | 99.6 | Relatively High | 668k |
| 11 | Kings | NY | $63.3M | $23 | <0.1/100.0/<0.1 | 99.7 | Very High | 2.74M |
| 12 | Queens | NY | $57.6M | $24 | <0.1/100.0/<0.1 | 99.7 | Very High | 2.40M |
| 13 | Oklahoma | OK | $50.8M | $64 | <0.1/100.0/<0.1 | 99.5 | Relatively High | 795k |
| 14 | Tarrant | TX | $50.2M | $24 | <0.1/100.0/<0.1 | 99.5 | Relatively High | 2.11M |
| 15 | Shelby | TN | $48.6M | $52 | <0.1/100.0/<0.1 | 99.6 | Relatively High | 930k |

Heat-wave EAL is almost entirely monetized mortality (population equivalence), not building damage — see the B/P/A split column before comparing it with flood EAL.

## Top 15 counties by wildfire EAL (WFIR_EALT)

Ranked by wildfire EAL among the 3,144 counties with a published wildfire EAL value. The hazard percentile is that hazard's own score among the 3,144 counties scored for wildfire — a different denominator, shown separately and never merged with the EAL rank. Counties where the hazard is Not Applicable have no published EAL value here; a missing hazard score is not missing EAL (the 88 territory counties' EAL values are published), and absence is not low risk.

| Rank (of 3,144) | County | State | Wildfire EAL/yr | Hazard EAL/capita/yr | Split B/P/A % | Hazard percentile (n=3,144) | Hazard rating | Population |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | San Diego | CA | $430M | $131 | 96.5/3.4/<0.1 | 100.0 | Very High | 3.30M |
| 2 | Riverside | CA | $347M | $143 | 94.5/5.5/<0.1 | 100.0 | Very High | 2.42M |
| 3 | Los Angeles | CA | $155M | $16 | 95.7/4.3/<0.1 | 99.9 | Very High | 10.0M |
| 4 | San Bernardino | CA | $146M | $67 | 95.4/4.6/<0.1 | 99.9 | Very High | 2.18M |
| 5 | Washington | UT | $67.6M | $375 | 95.0/5.0/<0.1 | 99.8 | Relatively High | 180k |
| 6 | Elko | NV | $61.6M | $1,150 | 95.4/4.6/<0.1 | 99.9 | Relatively High | 54k |
| 7 | Orange | CA | $57.6M | $18 | 95.2/4.8/<0.1 | 99.8 | Relatively High | 3.18M |
| 8 | El Dorado | CA | $55.2M | $289 | 95.2/4.8/<0.1 | 99.7 | Relatively High | 191k |
| 9 | Ventura | CA | $50.1M | $59 | 95.7/4.2/0.1 | 99.8 | Relatively High | 843k |
| 10 | Jefferson | CO | $48.7M | $84 | 95.9/4.1/<0.1 | 99.5 | Relatively High | 583k |
| 11 | Maricopa | AZ | $42.2M | $10 | 95.6/4.4/<0.1 | 99.6 | Relatively High | 4.42M |
| 12 | Kittitas | WA | $41.9M | $948 | 96.9/3.1/<0.1 | 99.7 | Relatively High | 44k |
| 13 | El Paso | CO | $41.6M | $57 | 94.2/5.8/<0.1 | 99.3 | Relatively High | 730k |
| 14 | Kern | CA | $38.5M | $42 | 95.5/4.4/0.1 | 99.7 | Relatively High | 909k |
| 15 | Pima | AZ | $37.6M | $36 | 93.7/6.3/<0.1 | 99.7 | Relatively High | 1.04M |

## Top 15 counties by hurricane EAL (HRCN_EALT)

Ranked by hurricane EAL among the 2,485 counties with a published hurricane EAL value. The hazard percentile is that hazard's own score among the 2,397 counties scored for hurricane — a different denominator, shown separately and never merged with the EAL rank. Counties where the hazard is Not Applicable have no published EAL value here; a missing hazard score is not missing EAL (the 88 territory counties' EAL values are published), and absence is not low risk.

| Rank (of 2,485) | County | State | Hurricane EAL/yr | Hazard EAL/capita/yr | Split B/P/A % | Hazard percentile (n=2,397) | Hazard rating | Population |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | Harris | TX | $458M | $97 | 93.5/6.4/0.1 | 100.0 | Very High | 4.73M |
| 2 | Miami-Dade | FL | $331M | $123 | 87.6/8.0/4.4 | 100.0 | Very High | 2.70M |
| 3 | Lee | FL | $300M | $395 | 91.9/7.6/0.5 | 99.9 | Very High | 760k |
| 4 | Palm Beach | FL | $287M | $193 | 88.7/6.0/5.4 | 99.9 | Very High | 1.49M |
| 5 | Brevard | FL | $281M | $464 | 92.4/7.2/0.3 | 99.7 | Very High | 606k |
| 6 | Charleston | SC | $281M | $690 | 93.8/6.0/0.2 | 99.6 | Very High | 408k |
| 7 | Broward | FL | $280M | $144 | 92.6/7.2/0.2 | 99.8 | Very High | 1.94M |
| 8 | Jefferson (parish) | LA | $251M | $569 | 94.3/5.7/<0.1 | 99.8 | Very High | 441k |
| 9 | Orleans (parish) | LA | $223M | $581 | 94.4/5.6/<0.1 | 99.7 | Very High | 384k |
| 10 | Collier | FL | $216M | $575 | 93.0/5.7/1.3 | 99.7 | Very High | 375k |
| 11 | Beaufort | SC | $201M | $1,075 | 95.9/3.9/0.2 | 99.5 | Very High | 187k |
| 12 | Horry | SC | $200M | $575 | 92.7/6.6/0.7 | 99.6 | Very High | 349k |
| 13 | San Juan (municipio) | PR | $193M | $565 | 95.4/4.6/0.0 | — | Insufficient Data | 342k |
| 14 | Chatham | GA | $189M | $644 | 93.3/6.6/0.1 | 99.4 | Very High | 294k |
| 15 | New Hanover | NC | $181M | $805 | 94.3/5.6/0.1 | 99.1 | Very High | 225k |

## National EAL by hazard (all 18, ranked by published-value sum)

| Rank (of 18) | Hazard | National EAL/yr | Share of national EAL | Counties with EAL value (n) | Counties scored for hazard (n) | Split B/P/A % |
|---:|---|---:|---:|---:|---:|---|
| 1 | Inland Flooding | $65.3B | 42.5% | 3,232 | 3,144 | 96.5/2.9/0.7 |
| 2 | Earthquake | $26.5B | 17.2% | 3,232 | 3,144 | 65.8/34.2/n/m |
| 3 | Hurricane | $14.2B | 9.2% | 2,485 | 2,397 | 91.3/5.5/3.2 |
| 4 | Tornado | $11.5B | 7.5% | 3,225 | 3,144 | 40.4/59.5/0.1 |
| 5 | Cold Wave | $9.88B | 6.4% | 3,232 | 3,144 | 0.3/94.5/5.2 |
| 6 | Heat Wave | $7.13B | 4.6% | 3,202 | 3,114 | 0.1/99.2/0.8 |
| 7 | Wildfire | $3.89B | 2.5% | 3,144 | 3,144 | 94.4/5.6/0.1 |
| 8 | Hail | $3.20B | 2.1% | 3,225 | 3,144 | 78.6/6.2/15.1 |
| 9 | Strong Wind | $3.18B | 2.1% | 3,225 | 3,144 | 43.3/51.0/5.7 |
| 10 | Drought | $2.68B | 1.7% | 3,225 | 3,144 | n/m/n/m/100.0 |
| 11 | Lightning | $1.62B | 1.1% | 3,222 | 3,144 | 6.1/93.9/n/m |
| 12 | Tsunami | $1.10B | 0.7% | 119 | 65 | 21.2/78.8/n/m |
| 13 | Ice Storm | $1.00B | 0.7% | 3,001 | 3,001 | 77.5/22.5/n/m |
| 14 | Coastal Flooding | $993M | 0.6% | 588 | 500 | 92.7/7.3/n/m |
| 15 | Winter Weather | $552M | 0.4% | 3,230 | 3,142 | 28.1/71.6/0.3 |
| 16 | Landslide | $544M | 0.4% | 3,222 | 3,144 | 65.9/34.1/n/m |
| 17 | Avalanche | $420M | 0.3% | 684 | 684 | 0.1/99.9/n/m |
| 18 | Volcanic Activity | $60.3M | <0.1% | 360 | 307 | 64.7/35.3/n/m |

Totals sum published county values only. A blank source cell contributes no published amount; that is a coverage limit, not evidence of zero risk -- except coastal flooding, where the 2,644 blank cells are all 'Not Applicable' (inland-only, labelled; see the combined-flood convention above), while the 88 territory counties' coastal EAL is published. EAL-value counts and score counts differ by hazard and are both shown. Not every hazard models all three components (drought is agriculture-only; "n/m" = not modeled).

## Top 15 states by total EAL

| Rank | State | Total EAL/yr | Share of national EAL | EAL/capita/yr | Median county percentile (of 3,144 scored) | Counties Relatively/Very High (of scored) | Counties (scored) | Population |
|---:|---|---:|---:|---:|---:|---|---:|---:|
| 1 | California (CA) | $30.2B | 19.6% | $765 | 94.8 | 31 (53.4%) | 58 (58) | 39.5M |
| 2 | Texas (TX) | $12.3B | 8.0% | $424 | 54.6 | 16 (6.3%) | 254 (254) | 29.1M |
| 3 | Florida (FL) | $8.79B | 5.7% | $409 | 88.0 | 21 (31.3%) | 67 (67) | 21.5M |
| 4 | Illinois (IL) | $6.41B | 4.2% | $501 | 54.8 | 6 (5.9%) | 102 (102) | 12.8M |
| 5 | Washington (WA) | $4.72B | 3.1% | $613 | 85.3 | 5 (12.8%) | 39 (39) | 7.70M |
| 6 | North Carolina (NC) | $4.43B | 2.9% | $425 | 71.9 | 5 (5.0%) | 100 (100) | 10.4M |
| 7 | New York (NY) | $4.27B | 2.8% | $212 | 70.5 | 8 (12.9%) | 62 (62) | 20.2M |
| 8 | Pennsylvania (PA) | $4.07B | 2.6% | $313 | 69.3 | 5 (7.5%) | 67 (67) | 13.0M |
| 9 | Missouri (MO) | $3.94B | 2.6% | $641 | 52.5 | 3 (2.6%) | 115 (115) | 6.15M |
| 10 | Arizona (AZ) | $3.60B | 2.3% | $504 | 92.6 | 3 (20.0%) | 15 (15) | 7.14M |
| 11 | Louisiana (LA) | $3.35B | 2.2% | $720 | 69.9 | 7 (10.9%) | 64 (64) | 4.65M |
| 12 | Georgia (GA) | $3.35B | 2.2% | $313 | 36.5 | 4 (2.5%) | 159 (159) | 10.7M |
| 13 | New Jersey (NJ) | $3.22B | 2.1% | $346 | 93.2 | 9 (42.9%) | 21 (21) | 9.28M |
| 14 | Puerto Rico (PR) | $3.19B | 2.1% | $972 | — | — | 78 (0) | 3.28M |
| 15 | Ohio (OH) | $3.06B | 2.0% | $259 | 58.0 | 3 (3.4%) | 88 (88) | 11.8M |

State context uses the **median** county percentile (the middle scored county in the state) and the count/share of counties rated Relatively High or Very High — not a mean of percentiles, which would average ranks as if they were quantities. Puerto Rico appears on EAL alone: its 78 municipios carry modeled EAL but no composite score ("Insufficient Data"), so it has no median percentile. State EAL totals are paired with EAL per capita.

## Counties by overall risk rating (RISK_RATNG, n=3,232 records)

| Rating | Counties | Share of 3,232 records | Population | Share of population |
|---|---:|---:|---:|---:|
| Very High | 17 | 0.5% | 52.6M | 15.7% |
| Relatively High | 162 | 5.0% | 113M | 33.9% |
| Relatively Moderate | 420 | 13.0% | 85.2M | 25.4% |
| Relatively Low | 1,200 | 37.1% | 62.4M | 18.7% |
| Very Low | 1,345 | 41.6% | 17.6M | 5.3% |
| Insufficient Data | 88 | 2.7% | 3.62M | 1.1% |

52.6M people (15.7% of the dataset population) live in the 17 Very High counties: Los Angeles, CA, Cook, IL, Harris, TX, Riverside, CA, Maricopa, AZ, San Bernardino, CA, Orange, CA, Alameda, CA, Santa Clara, CA, San Diego, CA, King, WA, Dallas, TX, Miami-Dade, FL, Philadelphia, PA, Clark, NV, San Francisco, CA, Contra Costa, CA. Most counties are Very Low or Relatively Low; the national story is concentration, not uniform exposure.

## Interpretation

- **Exposure follows people and property.** The highest-EAL counties are large metropolitan counties; EAL scales with building value and population in harm's way, so absolute rankings map concentrated assets as much as hazard intensity. Per-capita companions are in every table.
- **Different hazards, different geographies and denominators.** Inland flooding reaches riverine and urban counties far from any coast (EAL n=3,232); coastal flooding is confined to shoreline counties (EAL n=588, score n=500); heat-wave EAL is driven largely by monetized mortality; wildfire concentrates in the West; hurricane EAL clusters on the Gulf and Atlantic coasts.
- **Percentiles compress the top.** The difference between rank #1 and #25 looks small in percentile terms while representing a large absolute EAL gap. Always pair percentile maps with dollar EAL and per-capita EAL.
- **Suffolk County, NY** is flood-first: percentile 97.3 (rank #85 of 3,144 scored; Relatively High), inland flooding $193M/yr of $321M/yr total EAL, coastal flooding $25.3M/yr, and below-median EAL per capita.

## Caveats and methods

- **Historical baseline.** Historical baseline, not a climate forecast: scores are built mainly from past hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not project future climate conditions. Hazard records span very different periods (e.g. hurricane 1851/1949–2024 vs. probability snapshots for 2023/2024 vs. an ice-storm record ending in 2014).
- **County view — screening only.** A county score averages the whole county and cannot classify a neighbourhood or property; results would change at census-tract scale (modifiable areal unit problem).
- **Coverage.** 3,144 of 3,232 records are scored; 88 territory counties are Insufficient Data for scores (they lack SOVI/RESL/RISK scores only; their EAL values are published and flagged for extra caution). Hazard denominators vary and are stated per table; a missing score (Not Applicable / Insufficient Data / No Rating) is no-data, never low risk and never $0.
- **Field anomaly (quarantine).** Quarantined field: RISK_SPCTL is defined as a state percentile in FEMA's v1.20 dictionary but duplicates the national RISK_SCORE for all 3,144 scored counties in this extract; it is not read or displayed anywhere in this output. Composite percentile is RISK_SCORE only.
- **FEMA did vs. this atlas did.** FEMA modeled hazard frequency/probability, exposure, loss ratios, EAL, vulnerability/resilience adjustment, scores, and ratings. This atlas computed the rankings, denominators, per-capita companions, component splits, state medians/shares, combined-flood grouping, and Suffolk comparisons from FEMA's published county table; it did not remodel hazard or loss.
- Reproduce with `python3 analysis/compute_rankings.py` (stdlib only). Spot checks verify 3,232 records / 3,144 scored and that the 18 hazard published-value sums reconcile to the EAL_VALT sum within $1 (raw values in the labelled audit section of the JSON).

> This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
