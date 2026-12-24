# Suffolk County, New York — Climate & Flood Risk Case Study

> Historical baseline, not a climate forecast: scores are built mainly from past hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not project future climate conditions.

*U.S. Climate & Flood Risk Atlas · Source: FEMA National Risk Index v1.20 (December 2025), 3,232 county records of which 3,144 are scored and 88 territory counties lack SOVI/RESL/RISK_SCORE only (their EAL, including flood EAL, is published). Computed from `data/NRI_Table_Counties.csv` by `analysis/suffolk_case_study.py`; structured data (rounded publishable values plus a labelled raw audit section): `analysis/suffolk.json`. County-level screening only — a county score averages shoreline and inland, floodplain and high ground, and cannot classify a neighbourhood or property.*

Scores are national percentile ranks among scored counties: a score of 97.3 means the modeled risk value is higher than about 97.3% of the 3,144 scored counties. It is a rank, not a probability, not a share of land or residents affected, and not a forecast. Every percentile below carries its FEMA rating and denominator n. Expected annual loss (EAL) is a modeled long-run average in December 2024 dollars summing building damage, agricultural loss, and expected deaths/injuries monetized at $13.7M per fatality-equivalent (ten injuries = one fatality-equivalent); it is not a prediction for next year. Rounding: percentiles/shares to 0.1, money/population to three significant figures, per-capita to the nearest dollar; components may not sum after rounding, and FEMA publishes no confidence intervals, so small rank differences are noise.

## Headline

Suffolk County (STCOFIPS 36103), Long Island's eastern county, sits at percentile **97.3** among U.S. counties in FEMA's modeled composite risk index — **rank #85 of 3,144 scored counties**, rated **Relatively High** (only 17 counties nationally reach Very High) — and #6 of 62 in New York. Its modeled EAL is **$321M/yr** (rank #68 of 3,232; #3 of 62 in New York), split $277M/yr buildings (86.6%), $40.3M/yr population equivalence (12.6%; about 2.94 expected fatality-equivalents/yr monetized — not property damage), and $2.74M/yr agriculture (0.9%). **68.2% of that loss is flooding** under the combined-flood convention stated below. Per resident, however, Suffolk is below typical: $210 per capita/yr versus a $564 county median (rank #3,129 of 3,232) — its absolute rank is exposure-driven.

## County snapshot

| Metric | Value |
|---|---|
| Population (2020) | 1.52M |
| Building value (exposure) | $392B |
| Agriculture value (exposure) | $290M |
| Area | 2,400 sq mi |
| Overall risk percentile (n=3,144 scored) | 97.3 — Relatively High |
| National rank by overall risk | #85 of 3,144 scored |
| New York rank by overall risk | #6 of 62 |
| Total EAL | $321M/yr (rank #68 of 3,232; #3 of 62 in NY) |
| EAL split B/P/A | $277M / $40.3M / $2.74M per yr (86.6% / 12.6% / 0.9%) |
| EAL percentile (n=3,232) | 97.9 — Relatively High (FEMA state percentile 96.8 among 62 NY counties) |
| EAL per capita | $210/yr (county median $564/yr) |
| EAL per $1,000 of building value | $0.82/yr |
| Social vulnerability score (n=3,144) | 21.6 — Relatively Low (FEMA state percentile 7.3 among 62 NY counties) |
| Community resilience percentile (n=3,144) | 94.1 — Very High (FEMA state percentile 91.9 among 62 NY counties) |

Social vulnerability in v1.20 comes from the Census Bureau's Community Resilience Estimates and resilience from a FEMA-modified 2020 BRIC; both are relative constructs that adjust EAL via the community risk factor (0.892 for Suffolk), not verdicts on a community.

## The 18-hazard profile, ranked by EAL

Each hazard's EAL rank uses the counties with a published EAL value for that hazard (n in the rank cell); each hazard percentile uses the counties scored for that hazard (n in the percentile cell). These denominators differ and are never merged. Split B/P/A = buildings / population-equivalence / agriculture shares of that hazard's EAL (%); "n/m" = not modeled for that hazard. A hazard rated Not Applicable for Suffolk has no Suffolk value for that hazard (shown n/a, never $0 or low risk); nationally, the 88 territory counties lack SOVI/RESL/RISK_SCORE only and their published EAL values are included in EAL ranks.

| # in Suffolk | Hazard | Hazard percentile (rating) | EAL/yr | EAL/capita/yr | Split B/P/A % | Share | Cumulative | EAL rank |
|---:|---|---|---:|---:|---|---:|---:|---|
| 1 | Inland Flooding (IFLD) | 98.3 (n=3,144; Relatively High) | $193M | $127 | 99.1/0.9/<0.1 | 60.3% | 60.3% | #40 of 3,232 |
| 2 | Hurricane (HRCN) | 96.8 (n=2,397; Relatively High) | $42.7M | $28 | 91.5/2.4/6.1 | 13.3% | 73.7% | #74 of 2,485 |
| 3 | Coastal Flooding (CFLD) | 98.6 (n=500; Very High) | $25.3M | $17 | 97.7/2.3/n/m | 7.9% | 81.6% | #4 of 588 |
| 4 | Earthquake (ERQK) | 95.9 (n=3,144; Relatively Moderate) | $21.2M | $14 | 79.9/20.1/n/m | 6.6% | 88.2% | #123 of 3,232 |
| 5 | Cold Wave (CWAV) | 95.3 (n=3,144; Relatively High) | $13.8M | $9 | <0.1/99.8/0.2 | 4.3% | 92.5% | #133 of 3,232 |
| 6 | Heat Wave (HWAV) | 94.7 (n=3,114; Relatively Moderate) | $6.73M | $4 | <0.1/99.7/0.3 | 2.1% | 94.6% | #135 of 3,202 |
| 7 | Strong Wind (SWND) | 97.7 (n=3,144; Relatively High) | $5.76M | $4 | 18.2/81.8/<0.1 | 1.8% | 96.4% | #61 of 3,225 |
| 8 | Tornado (TRND) | 74.7 (n=3,144; Relatively Moderate) | $3.59M | $2 | 73.4/26.5/0.1 | 1.1% | 97.5% | #641 of 3,225 |
| 9 | Lightning (LTNG) | 97.5 (n=3,144; Very High) | $3.13M | $2 | 6.5/93.5/n/m | 1.0% | 98.5% | #59 of 3,222 |
| 10 | Ice Storm (ISTM) | 96.5 (n=3,001; Very High) | $2.39M | $2 | 30.5/69.5/n/m | 0.7% | 99.2% | #64 of 3,001 |
| 11 | Winter Weather (WNTW) | 98.8 (n=3,142; Very High) | $2.02M | $1 | 8.9/91.1/<0.1 | 0.6% | 99.8% | #31 of 3,230 |
| 12 | Wildfire (WFIR) | 73.4 (n=3,144; Relatively Low) | $265K | <$1 | 90.8/9.2/<0.1 | 0.1% | 99.9% | #734 of 3,144 |
| 13 | Hail (HAIL) | 36.9 (n=3,144; Relatively Low) | $186K | <$1 | 37.2/39.6/23.2 | 0.1% | 100.0% | #1,757 of 3,225 |
| 14 | Landslide (LNDS) | 84.6 (n=3,144; Relatively Low) | $33.2K | <$1 | 99.9/0.1/n/m | <0.1% | 100.0% | #500 of 3,222 |
| 15 | Drought (DRGT) | 14.9 (n=3,144; Very Low) | $686 | <$1 | n/m/n/m/100.0 | <0.1% | 100.0% | #2,666 of 3,225 |
| — | Avalanche (AVLN) | n/a (Not Applicable) | n/a | n/a | — | n/a | n/a | — |
| — | Tsunami (TSUN) | n/a (Insufficient Data) | n/a | n/a | — | n/a | n/a | — |
| — | Volcanic Activity (VLCN) | n/a (Not Applicable) | n/a | n/a | — | n/a | n/a | — |

The 15 hazards with Suffolk EAL values sum to total EAL within $1 (raw reconciliation in the labelled audit section of `suffolk.json`). The top three hazards are 81.6% of EAL. Heat wave proves why splits matter: of Suffolk's $6.73M/yr heat-wave EAL, $6.71M/yr is population equivalence (about 0.490 expected fatality-equivalents/yr) and modeled building loss is $9/yr.

## Flood focus

**Combined-flood convention (used everywhere in this case study):** Combined flood EAL is defined for all 3,232 records: inland-flood EAL is published for all 3,232 and coastal-flood EAL for 588 counties (500 scored + 88 territory); counties rated 'Not Applicable' for coastal flooding (2,644) contribute inland only, labelled as such. The 88 territory counties lack SOVI/RESL/RISK_SCORE only; their flood EAL is published and included in ranking and totals. This atlas-derived sum excludes hurricane-attributed flood damage.

- **Inland flooding** dominates: **$193M/yr**, 60.3% of total EAL (split B/P/A 99.1/0.9/<0.1%), percentile 98.3 among 3,144 scored for inland flooding (Relatively High), EAL rank #40 of 3,232 with inland-flood EAL values and #2 of 62 in New York (99 events in the 1996-2023 (28 years) record).
- **Coastal flooding** adds **$25.3M/yr** (7.9% of total; split B/P/A 97.7/2.3/n/m%), percentile 98.6 among 500 counties scored for coastal flooding (Very High; score rank #8 of 500), with EAL rank #4 of 588 counties with a coastal-flood EAL value and #1 in New York. The score denominator (500) and EAL denominator (588) are different claims; most other counties are inland counties FEMA does not score for this hazard at all.
- **Combined flooding: $219M/yr, 68.2% of total EAL (split B/P/A 98.9/1.0/<0.1%), $143 per resident/yr, rank #33 of 3,232 records under the convention above and #1 of 62 counties in New York.** (Secondary robustness note: the rank is also #33 among the 3,144 scored counties.) Nationally, combined flood EAL is $66.3B/yr, 43.1% of total EAL ($154B/yr, all 3,232 records), split $63.9B/yr buildings, $1.95B/yr population equivalence (about 142 expected fatality-equivalents/yr), and $431M/yr agriculture (inland only; coastal flooding models no agriculture component).
- Next hazards are far smaller: hurricane $42.7M/yr (13.3%), earthquake $21.2M/yr, cold wave $13.8M/yr. Several hazards score high but cost little (winter weather percentile 98.8 among 3,142, Very High; lightning 97.5 among 3,144, Very High) — percentile and dollars tell different stories, so the atlas shows both, with per-capita and split companions.

## Peer comparison: Suffolk vs. downstate New York

Risk percentile denominator n=3,144 scored counties; combined flood uses the convention above (defined for all 3,232 records; all 62 New York counties are scored); SOVI/RESL scores are 0–100 relative scores among 3,144 scored counties, shown with FEMA ratings. Absolute EAL is paired with EAL per capita, and absolute flood EAL is paired with flood EAL per resident. "Flood EAL" is combined inland + coastal flood EAL (all nine counties below have both components published; the inland/coastal split of that combined total is shown).

| County | Population | Risk percentile (n=3,144) | Rating | EAL/yr | EAL/capita/yr | Flood EAL/yr | Flood EAL/resident/yr | Flood share | Flood inland/coastal % | SOVI (rating) | RESL (rating) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|
| **Suffolk** | 1.52M | 97.3 | Relatively High | $321M | $210 | $219M | $143 | 68.2% | 88.4/11.6 | 21.6 (Relatively Low) | 94.1 (Very High) |
| Nassau | 1.40M | 97.1 | Relatively High | $299M | $214 | $208M | $149 | 69.7% | 88.3/11.7 | 25.9 (Relatively Low) | 97.0 (Very High) |
| Queens | 2.40M | 99.2 | Relatively High | $377M | $157 | $195M | $81 | 51.6% | 95.1/4.9 | 93.5 (Very High) | 18.5 (Very Low) |
| Kings (Brooklyn) | 2.74M | 99.3 | Relatively High | $375M | $137 | $184M | $67 | 49.1% | 98.5/1.5 | 96.5 (Very High) | 12.1 (Very Low) |
| Bronx | 1.47M | 98.3 | Relatively High | $212M | $144 | $103M | $70 | 48.4% | 97.8/2.2 | 99.7 (Very High) | 6.0 (Very Low) |
| New York (Manhattan) | 1.69M | 98.8 | Relatively High | $307M | $181 | $188M | $111 | 61.4% | 99.4/0.6 | 96.3 (Very High) | 67.4 (Relatively High) |
| Richmond (Staten Island) | 496k | 91.0 | Relatively Moderate | $82.0M | $166 | $42.6M | $86 | 52.0% | 95.2/4.8 | 61.6 (Relatively High) | 68.1 (Relatively High) |
| Westchester | 1.00M | 96.2 | Relatively High | $210M | $209 | $150M | $150 | 71.5% | 98.6/1.4 | 47.4 (Relatively Moderate) | 77.1 (Relatively High) |
| Erie | 954k | 97.7 | Relatively High | $286M | $300 | $205M | $215 | 71.8% | 100.0/<0.1 | 47.7 (Relatively Moderate) | 95.3 (Very High) |

Component split pointer (B/P/A = buildings / population equivalence / agriculture): per-peer B/P/A shares are not repeated in this table — Suffolk's total-EAL and flood B/P/A splits are given in the summary table and flood section above, and no peer EAL total here should be read as building damage alone (population equivalence is monetized fatality-equivalents, not property damage).

Only Queens ($377M/yr) and Kings/Brooklyn ($375M/yr) exceed Suffolk's absolute EAL in New York, yet Suffolk's EAL per capita ($210/yr) is below the county median — exposure, not per-resident loss, drives its rank. Nassau is the closest analogue ($299M/yr, 69.7% flood). Flood EAL per resident reorders the peers again: Erie is highest at $215/resident/yr and Suffolk ($143) sits near Nassau ($149) and Westchester ($150), while the denser boroughs run $67–$111/resident/yr despite comparable absolute flood EAL. The boroughs pair high social vulnerability (Bronx SOVI 99.7, Very High, n=3,144) with low resilience — the inverse of Suffolk (SOVI 21.6, Relatively Low; RESL 94.1, Very High). Same metro, same storms, different risk anatomy.

## What this case study does and does not claim

1. **Flood-first, at county scale.** Flooding is 68.2% of Suffolk's modeled EAL — a screening finding that justifies tract-level flood analysis, not a site verdict.
2. **Coastal rank with its denominator.** Suffolk's coastal-flood EAL ranks #4 of 588 counties with a published value — shareable only with that denominator attached.
3. **Exposure vs. vulnerability.** Layering EAL, per-capita EAL, SOVI, and RESL separates exposure-driven Long Island from vulnerability-driven boroughs; one EAL choropleth would hide it.
4. **Next step is sub-county.** Tract-level NRI, FEMA flood-hazard (NFHL) zones, elevation, and local drainage data are required before any neighbourhood, property, or capital decision.

## Caveats & methods

- **Historical baseline.** Historical baseline, not a climate forecast: scores are built mainly from past hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not project future climate conditions. Hazard periods of record differ by hazard (see `suffolk.json`); a single storm can exceed many years of EAL and most years will see far less.
- **Ratings are not quintiles.** FEMA rating bands are cut from the skewed distribution of risk values: nationally 17 counties are Very High, 162 Relatively High, 420 Relatively Moderate, 1,200 Relatively Low, and 1,345 Very Low (of 3,144 scored; the 88 territory counties lack SOVI/RESL/RISK_SCORE only, while their EAL is published). Suffolk at 97.3 is Relatively High, not Very High.
- **County averages mask local variation** (modifiable areal unit problem): coast vs. interior, elevation, and drainage vary sharply within Suffolk.
- **Field anomaly (quarantine).** Quarantined field: RISK_SPCTL is defined as a state percentile in FEMA's v1.20 dictionary but duplicates the national RISK_SCORE for all 3,144 scored counties in this extract; it is not read or displayed anywhere in this output. Composite percentile is RISK_SCORE only; NY standing is ranked within the 62 NY counties.
- **FEMA did vs. this atlas did.** FEMA modeled frequency/probability, exposure, loss ratios, EAL, scores, and ratings. This atlas computed Suffolk's ranks and denominators, combined-flood grouping, per-capita companions, component splits, and peer comparison from FEMA's county table; it did not remodel hazard or loss.
- Population is 2020 Census; building/agriculture values are NRI exposure estimates in December 2024 dollars, not market appraisals.

## Reproducibility

```bash
python3 analysis/suffolk_case_study.py   # regenerates suffolk.json + this file
```

Built-in verification: 3,232 county records, 3,144 scored, 62 NY counties, 18 hazards (15 with Suffolk EAL); hazard EALs and the B/P/A split each reconcile to total EAL within $1 (raw values in the labelled audit section of `suffolk.json`).

> This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
