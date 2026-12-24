# Data Audit — Round 7 (independent recomputation)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-23
**Verdict: PASS** — every audited figure is reproduced from the source CSV.
The only non-zero differences are (a) binary-float representation in the
`audit_raw_values` sections (largest money difference: $0.0000029),
(b) the documented publishable rounding (percentiles/shares to 0.1, money to
three significant figures), and (c) whole-dollar rounding in
`counties.json`. No figure requires correction.

## Method

All values below were recomputed **from `data/NRI_Table_Counties.csv` only**
(FEMA National Risk Index v1.20; 24,639,216 bytes; SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`),
using the Python standard library (`csv`, `decimal.Decimal` for exact
decimal arithmetic on the CSV text). No analysis script or JSON output was
used as an input to the recomputation; the three comparator files were read
only afterwards, for the comparison table.

Definitions used:

- **Hazards** = distinct prefixes of the `*_RISKS` columns.
- **Combined flood EAL** (per county) = `IFLD_EALT` + `CFLD_EALT` where
  coastal EAL is published; inland-only where `CFLD_EALT` is blank
  (2,644 "Not Applicable" counties). Hurricane-attributed flood damage is
  not included.
- **National combined flood share** = national combined flood EAL ÷
  national total EAL (`EAL_VALT` summed over all 3,232 records, territories
  included), × 100.
- **Median county flood share** = median over all 3,232 counties of
  (combined flood EAL ÷ `EAL_VALT` × 100); with an even count it is the mean
  of the two middle values, 42.0738487970% and 42.0799607556%.
- **Insufficient Data count** = records with `RISK_RATNG` =
  "Insufficient Data".
- **Coastal published count** = records with a non-blank `CFLD_EALT`
  (500 scored counties + 88 territory records whose coastal rating is
  "Insufficient Data" but whose coastal EAL is published).
- **Rank** = 1 + number of counties with a strictly greater value
  (descending; Suffolk's combined flood EAL has no ties).

## Recomputed values (CSV only)

| Quantity | Recomputed value |
|---|---:|
| Data rows × columns | 3,232 × 465 |
| Hazards (`*_RISKS` prefixes) | 18 — AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HWAV, HRCN, ISTM, LNDS, LTNG, IFLD, SWND, TRND, TSUN, VLCN, WFIR, WNTW |
| Suffolk County, NY (FIPS 36103) `RISK_SCORE` | 97.328244274809165 (rating "Relatively High"; 97.3 at 1 dp) |
| Suffolk risk percentile basis | `RISK_SCORE` is itself the national percentile among the 3,144 scored counties; Suffolk ranks 85th of 3,144 descending, with 3,059 scored counties below it* |
| Suffolk inland flood EAL (`IFLD_EALT`) | $193,341,418.621928274631500 /yr |
| Suffolk coastal flood EAL (`CFLD_EALT`) | $25,320,023.427422162145376 /yr |
| Suffolk combined flood EAL | $218,661,442.049350436776876 /yr |
| Suffolk combined-flood rank | 33 of 3,232 |
| National inland flood EAL (supporting) | $65,272,047,117.421976347953618 /yr |
| National coastal flood EAL (supporting, 588 counties) | $993,435,874.089056566922264 /yr |
| National combined flood EAL | $66,265,482,991.511032914875882 /yr |
| National total EAL (`EAL_VALT`, denominator) | $153,754,543,988.947768540594542 /yr |
| National combined flood share of total EAL | 43.09822739045316% (43.1% at 1 dp) |
| Median county flood share (all 3,232) | 42.07690477632976% (42.1% at 1 dp) |
| "Insufficient Data" records (`RISK_RATNG`) | 88 |
| Coastal EAL published (non-blank `CFLD_EALT`) | 588 |

\* Cross-check note: a naive rank percentile, 3,059 ÷ (3,144 − 1) × 100 =
97.3273942094, sits 0.00085 percentage points below FEMA's published
`RISK_SCORE` of 97.3282442748; FEMA's percentile is not exactly reproducible
from the county scores alone by that formula. Both round to 97.3, and the
published field — not the naive formula — is the correct figure to cite.

## Comparison table (number — source — difference)

Difference = independently recomputed value − comparator value.
"n/a" = the quantity is not stored in that source (for `counties.json`,
only the Suffolk record, FIPS 36103, plus file metadata were compared, as
instructed; national aggregates and ranks cannot be read from a single
county record). Publishable-rounded comparators are shown where they exist;
their differences are the expected rounding residuals, and each rounds
correctly from the recomputed value.

| Quantity | Source (file / field) | Comparator | Difference |
|---|---|---:|---:|
| Rows (3,232) | `analysis/suffolk.json` `audit_raw_values.verification.county_records` | 3,232 | 0 |
| Rows (3,232) | `analysis/top_rankings.json` `metadata.county_records` | 3,232 | 0 |
| Rows (3,232) | `data/processed/counties.json` `metadata.countyCount` / record count | 3,232 / 3,232 | 0 / 0 |
| Columns (465) | `analysis/suffolk.json` | not stored | n/a |
| Columns (465) | `analysis/top_rankings.json` | not stored | n/a |
| Columns (465) | `data/processed/counties.json` (Suffolk record) | not stored | n/a |
| Hazards (18) | `analysis/suffolk.json` `audit_raw_values.verification.hazards_in_profile` | 18 | 0 |
| Hazards (18) | `analysis/top_rankings.json` `metadata.hazard_count` | 18 | 0 |
| Hazards (18) | `data/processed/counties.json` `metadata.hazards` (length) | 18 | 0 |
| Suffolk `RISK_SCORE` (97.328244274809165) | `analysis/suffolk.json` `audit_raw_values.suffolk.overall_risk.risk_score_percentile` | 97.32824427480917 | −0.000000000000005 |
| Suffolk `RISK_SCORE` | `analysis/suffolk.json` publishable (1 dp) | 97.3 | +0.028244274809165 |
| Suffolk `RISK_SCORE` | `analysis/top_rankings.json` `audit_raw_values.suffolk_county_ny_case_study.overall_risk_score_percentile` | 97.32824427480917 | −0.000000000000005 |
| Suffolk `RISK_SCORE` | `analysis/top_rankings.json` publishable (1 dp) | 97.3 | +0.028244274809165 |
| Suffolk `RISK_SCORE` | `data/processed/counties.json` Suffolk `overall.riskScore` | 97.32824427480917 | −0.000000000000005 |
| Suffolk inland flood EAL ($193,341,418.621928274631500) | `analysis/suffolk.json` `audit_raw_values.flood_focus.inland_flooding_eal_usd_per_year` | $193,341,418.62192827 | +$0.000000004631500 |
| Suffolk inland flood EAL | `analysis/suffolk.json` publishable (3 s.f.) | $193,000,000 | +$341,418.621928275 |
| Suffolk inland flood EAL | `analysis/top_rankings.json` `audit_raw_values.suffolk_county_ny_case_study.inland_flooding_eal_usd_per_year` | $193,341,418.62192827 | +$0.000000004631500 |
| Suffolk inland flood EAL | `analysis/top_rankings.json` publishable (3 s.f.) | $193,000,000 | +$341,418.621928275 |
| Suffolk inland flood EAL | `data/processed/counties.json` Suffolk `hazards.ifld.eal` (whole $) | $193,341,419 | −$0.378071725368500 |
| Suffolk coastal flood EAL ($25,320,023.427422162145376) | `analysis/suffolk.json` `audit_raw_values.flood_focus.coastal_flooding_eal_usd_per_year` | $25,320,023.427422162 | +$0.000000000145376 |
| Suffolk coastal flood EAL | `analysis/suffolk.json` publishable (3 s.f.) | $25,300,000 | +$20,023.427422162 |
| Suffolk coastal flood EAL | `analysis/top_rankings.json` `audit_raw_values.suffolk_county_ny_case_study.coastal_flooding_eal_usd_per_year` | $25,320,023.427422162 | +$0.000000000145376 |
| Suffolk coastal flood EAL | `analysis/top_rankings.json` publishable (3 s.f.) | $25,300,000 | +$20,023.427422162 |
| Suffolk coastal flood EAL | `data/processed/counties.json` Suffolk `hazards.cfld.eal` (whole $) | $25,320,023 | +$0.427422162145376 |
| Suffolk combined flood EAL ($218,661,442.049350436776876) | `analysis/suffolk.json` `audit_raw_values.flood_focus.combined_flood_eal_usd_per_year` | $218,661,442.04935044 | −$0.000000003223124 |
| Suffolk combined flood EAL | `analysis/suffolk.json` publishable (3 s.f.) | $219,000,000 | −$338,557.950649563 |
| Suffolk combined flood EAL | `analysis/top_rankings.json` `audit_raw_values.suffolk_county_ny_case_study.combined_flood_eal_usd_per_year` | $218,661,442.04935044 | −$0.000000003223124 |
| Suffolk combined flood EAL | `analysis/top_rankings.json` publishable (3 s.f.) | $219,000,000 | −$338,557.950649563 |
| Suffolk combined flood EAL | `data/processed/counties.json` Suffolk `hazards.ifld.eal` + `hazards.cfld.eal` (derived, whole $) | $218,661,442 | +$0.049350436776876 |
| Suffolk combined-flood rank (33 of 3,232) | `analysis/suffolk.json` `flood_focus.combined_national_rank` (+ denominator) | 33 (of 3,232) | 0 (0) |
| Suffolk combined-flood rank | `analysis/top_rankings.json` `suffolk_county_ny_case_study.rank_by_combined_flood_eal` (+ denominator) | 33 (of 3,232) | 0 (0) |
| Suffolk combined-flood rank | `data/processed/counties.json` Suffolk record | not stored | n/a |
| National combined flood EAL ($66,265,482,991.511032914875882) | `analysis/suffolk.json` `audit_raw_values.flood_focus.national_combined_flood_eal_usd_per_year` | $66,265,482,991.51103 | +$0.000002914875882 |
| National combined flood EAL | `analysis/suffolk.json` publishable (3 s.f.) | $66,300,000,000 | −$34,517,008.488967085 |
| National combined flood EAL | `analysis/top_rankings.json` `audit_raw_values.combined_flood_all_records.combined_flood_usd_per_year` | $66,265,482,991.51103 | +$0.000002914875882 |
| National combined flood EAL | `analysis/top_rankings.json` publishable (3 s.f.) | $66,300,000,000 | −$34,517,008.488967085 |
| National combined flood EAL | `data/processed/counties.json` Suffolk record | not stored | n/a |
| National combined flood share (43.09822739045316%) | `analysis/suffolk.json` `audit_raw_values.flood_focus.national_combined_flood_share_of_total_pct` | 43.09822739045316% | −0.0000000000000045 pp |
| National combined flood share | `analysis/suffolk.json` publishable (1 dp) | 43.1% | −0.00177260954684 pp |
| National combined flood share | `analysis/top_rankings.json` `audit_raw_values.combined_flood_all_records.combined_flood_share_of_national_eal_pct` | 43.09822739045316% | −0.0000000000000045 pp |
| National combined flood share | `analysis/top_rankings.json` publishable (1 dp) | 43.1% | −0.00177260954684 pp |
| National combined flood share | `data/processed/counties.json` Suffolk record | not stored | n/a |
| Median county flood share (42.07690477632976%) | `analysis/suffolk.json` | not stored | n/a |
| Median county flood share | `analysis/top_rankings.json` `audit_raw_values.combined_flood_all_records.median_county_flood_share_pct_all_3232` | 42.07690477632976% | +0.0000000000000019 pp |
| Median county flood share | `analysis/top_rankings.json` publishable (1 dp) | 42.1% | −0.02309522367024 pp |
| Median county flood share | `data/processed/counties.json` Suffolk record | not stored | n/a |
| Insufficient Data count (88) | `analysis/suffolk.json` | no numeric field (88 stated in `flood_focus.convention` text only) | 0 (text) |
| Insufficient Data count (88) | `analysis/top_rankings.json` `metadata.counties_insufficient_data_n`; also `county_count_by_risk_rating` | 88; 88 | 0; 0 |
| Insufficient Data count (88) | `data/processed/counties.json` Suffolk record | not stored (Suffolk rating "Relatively High") | n/a |
| Coastal published count (588) | `analysis/suffolk.json` `flood_focus` coastal denominator `coastal_national_rank_denominator_n` | 588 | 0 |
| Coastal published count (588) | `analysis/top_rankings.json` `combined_flood_all_records.coastal_published_n` | 588 | 0 |
| Coastal published count (588) | `data/processed/counties.json` Suffolk record | not stored (Suffolk `hazards.cfld.eal` is present, consistent with being one of the 588) | n/a |

## Conclusion

All 15 audited quantities — 3,232 × 465 shape, 18 hazards, Suffolk
`RISK_SCORE` 97.328244274809165 (97.3rd percentile, rank 85 of 3,144
scored), Suffolk inland/coastal/combined flood EAL of
$193,341,418.62 / $25,320,023.43 / $218,661,442.05 per year, combined-flood
rank 33 of 3,232, national combined flood EAL $66,265,482,991.51 per year
(43.0982273905% of the $153,754,543,988.95 national total), median county
flood share 42.0769047763%, 88 Insufficient Data records, and 588
coastal-published counties — agree with `analysis/suffolk.json`,
`analysis/top_rankings.json`, and the Suffolk record in
`data/processed/counties.json` wherever those files store them. Every
non-zero difference is attributable to documented rounding or float
representation, as itemised above. No data correction is required.
