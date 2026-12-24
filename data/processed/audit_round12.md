# Data Audit — Round 12 (independent recomputation)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-24
**Verdict: PASS.** Both expected SHA-256 hashes match byte-for-byte; the CSV
has 3,232 records, 3,144 scored, 88 territory "Insufficient Data" records and
18 hazards; every Suffolk County (FIPS 36103) and national headline figure
below was recomputed directly from `data/NRI_Table_Counties.csv` with an
independent script and reproduces at its stated rounding; and a deterministic
60-county / 8,640-cell sample of `data/processed/counties.json` matches the CSV
with 0 differences beyond documented rounding. This file is the audit's only
output; no other file was modified and nothing was published.

## Method

Python 3 standard library only (`csv`, `json`, `hashlib`, `decimal.Decimal`
exact decimal arithmetic on the CSV text; no float summation for money).
Figures were recomputed from the CSV before comparison with any project claim.
Rank = 1 + number of counties with a strictly greater value. Combined flood
EAL per county = `IFLD_EALT` + `CFLD_EALT` where published, inland-only where
`CFLD_EALT` is blank (2,644 coastal "Not Applicable" counties). National totals
include all 3,232 records (territories included) unless an `n` is stated.
Per-resident EAL = `EAL_VALT / POPULATION`. Medians over n = 3,232 are the
mean of the 1,616th and 1,617th ordered values.

Source CSV: 3,232 data rows × 465 columns, 24,639,216 bytes, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`,
`NRI_VER` = "December 2025" on all 3,232 rows, 0 duplicate `STCOFIPS`.

## 1. Frozen-file hashes — PASS

| File | Expected SHA-256 | Actual SHA-256 | Size (bytes) | Verdict |
|---|---|---|---:|---|
| `app/index.html` | `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` | `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` | 89,949 | PASS |
| `data/processed/counties.json` | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | 11,378,192 | PASS |

## 2. Record counts, scored/insufficient split, hazards — PASS

| Check | Expected | Recomputed from CSV | Verdict |
|---|---:|---:|---|
| CSV data records | 3,232 | 3,232 (0 duplicate `STCOFIPS`) | PASS |
| Scored (`RISK_SCORE` present) | 3,144 | 3,144 | PASS |
| Territory insufficient (`RISK_SCORE` blank and `RISK_RATNG` = "Insufficient Data") | 88 | 88 blank, 88 rated "Insufficient Data", exact overlap; 3,144 + 88 = 3,232 | PASS |
| Hazards (`*_RISKS` / `*_RISKR` prefixes) | 18 | 18: AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HRCN, HWAV, IFLD, ISTM, LNDS, LTNG, SWND, TRND, TSUN, VLCN, WFIR, WNTW | PASS |

- The 88 insufficient-data records are exactly the territory counties:
  PR 78, AS 3, MP 3, VI 3, GU 1 (78 + 3 + 3 + 3 + 1 = 88). They have
  published EAL values but no composite risk score.
- Overall rating distribution: Very Low 1,345; Relatively Low 1,200;
  Relatively Moderate 420; Relatively High 162; Very High 17;
  Insufficient Data 88 (sum 3,232). The "17 Very High" headline reproduces.
- `counties.json` agrees structurally: `metadata.countyCount` 3,232,
  18 metadata hazards, 3,232 county records, 88 `riskScore: null`,
  88 "Insufficient Data", FIPS set identical to the CSV, 0 duplicate FIPS,
  version "1.20 (December 2025)".

## 3. Suffolk County, NY (FIPS 36103), recomputed from CSV — PASS

Population 1,524,969; building value $391,888,251,724; area 2,397.211163 sq mi
(JSON: 2,397.21, 2 dp).

| Quantity | Exact recomputed | Rank / share | Correct headline rounding | Verdict |
|---|---:|---:|---|---|
| Overall risk score (`RISK_SCORE`), "Relatively High" | 97.328244274809165 | #85 of 3,144 scored | 97.3, #85/3,144 | PASS |
| Total EAL (`EAL_VALT`) | $320,508,679.071/yr | #68 of 3,232 | ~$321M/yr, #68 | PASS |
| EAL buildings (`EAL_VALB`) | $277,471,031.847/yr | 86.5721% of total | $277.5M | PASS |
| EAL population equivalence (`EAL_VALPE`) | $40,298,959.065/yr | 12.5734% of total | $40.3M | PASS |
| EAL agriculture (`EAL_VALA`) | $2,738,687.804/yr | 0.8545% of total | $2.7M | PASS |
| EAL population persons (`EAL_VALP`) | 2.941530 fatality-equivalents/yr | — | 2.94153 | PASS |
| Inland flood EAL (`IFLD_EALT`) | $193,341,418.622/yr | #40 of 3,232; 60.3233% of total | ~$193M/yr, #40, 60.3% | PASS |
| Coastal flood EAL (`CFLD_EALT`) | $25,320,023.427/yr | EAL #4 of 588 published | $25.3M, #4/588 | PASS |
| Coastal flood score (`CFLD_RISKS`), "Very High" | 98.600000 (98.599999999999994 in CSV) | #8 of 500 scored | 98.6, #8/500 | PASS |
| Combined flood EAL (inland + coastal) | $218,661,442.049/yr | #33 of 3,232; 68.2233% of total | ~$219M/yr, #33, 68.2% | PASS |
| Hurricane EAL (`HRCN_EALT`) | $42,720,765.646/yr | #74 of 2,485 published | $42.7M, #74/2,485 | PASS |
| Social vulnerability (`SOVI_SCORE`), "Relatively Low" | 21.62849873 | — | 21.6 | PASS |
| Community resilience (`RESL_SCORE`), "Very High" | 94.052162849872772 | — | 94.1 (94.052 → 94.1 at 1 dp) | PASS |
| EAL per resident | $210.173898/yr | #3,129 of 3,232 | ~$210/yr, #3,129 | PASS |
| Combined flood EAL per resident | $143.387467/yr | — | $143/yr | PASS |
| EAL score (`EAL_SCORE`) | 97.926980198019791 | — | 97.9 | PASS |

Rounding note: Suffolk inland-flood EAL is $193,341,418.62/yr, which rounds to
**$193M**, not $192M; any text stating ~$192M for this figure would be wrong
at whole-million rounding. The audited project headline (~$193M) is correct.

## 4. National headline numbers, recomputed from CSV — PASS

| Quantity | Exact recomputed (n) | Share of national total | Correct headline rounding | Verdict |
|---|---:|---:|---|---|
| Total EAL (`EAL_VALT`) | $153,754,543,988.948/yr (3,232) | 100% | ~$154B/yr | PASS |
| Buildings (`EAL_VALB`) | $108,220,110,646.064/yr (3,232) | 70.3850% | $108B, 70.4% | PASS |
| Population equivalence (`EAL_VALPE`) | $40,715,281,701.814/yr (3,232) | 26.4807% | $40.7B, 26.5% | PASS |
| Agriculture (`EAL_VALA`) | $4,819,151,628.793/yr (3,232) | 3.1343% | $4.82B, 3.1% | PASS |
| Population persons (`EAL_VALP`) | 2,971.918372 fatality-equivalents/yr (3,232) | — | 2,971.92 | PASS |
| Inland flooding (`IFLD_EALT`) | $65,272,047,117.422/yr (3,232) | 42.4521% | ~$65.3B/yr, 42.5% | PASS |
| Coastal flooding (`CFLD_EALT`) | $993,435,874.089/yr (588 published) | 0.6461% | ~$0.99B/yr | PASS |
| Combined flood (inland + coastal where published) | $66,265,482,991.511/yr (3,232) | 43.0982% | $66.3B/yr, 43.1% | PASS |
| Earthquake (`ERQK_EALT`) | $26,480,618,152.151/yr (3,232) | 17.2227% | $26.5B | PASS |
| Hurricane (`HRCN_EALT`) | $14,200,292,594.264/yr (2,485 published) | 9.2357% | $14.2B | PASS |
| Tornado (`TRND_EALT`) | $11,546,535,379.517/yr (3,225 published) | 7.5097% | $11.5B | PASS |

- Hazard-total ordering confirms the headline: inland flooding is #1, and the
  next three are earthquake > hurricane > tornado (4th is cold wave,
  $9,878,061,176.051/yr, n = 3,232). Next three combined =
  $52,227,446,125.932/yr; inland exceeds them by $13,044,600,991.490/yr.
  "Inland flooding exceeds the next three hazards combined" is correct.
- Coastal denominators: `CFLD_EALT` published for 588 records
  (500 scored with `CFLD_RISKS` + 88 territory), `CFLD_RISKR`
  "Not Applicable" / `CFLD_EALT` blank for 2,644; 588 + 2,644 = 3,232.
- Median county EAL per resident = $563.600854/yr (n = 3,232; middle values
  $563.551110 and $563.650599) → $564/resident/year. Suffolk's $210.17 is
  correctly "well below" it.
- Median county combined-flood share of total EAL = 42.0769% (n = 3,232)
  → 42.1%. Median combined flood EAL per resident = $212.401041/yr
  (n = 3,232) → $212/resident/year; Suffolk $143.39 → $143.
- Population: sum 334,721,307, minimum 64, maximum 10,005,712 (n = 3,232;
  population present and > 0 for every record, so all per-resident figures
  are defined).
- Top-100 counties by absolute EAL and top-100 by EAL per resident share
  0 counties.

## 5. `counties.json` vs CSV, sampled cells — PASS

Deterministic sample of 60 counties: every 64th CSV row (51 counties,
indices 0–3,200), plus Suffolk 36103, the first insufficient-data county of
each territory (PR 72001, VI 78010, GU 66010, MP 69100, AS 60010), the maximum
total-EAL county 06037 (also the maximum inland-flood county), the minimum-
population county 48301, and the last CSV row 09190.

Per county, 144 cells were compared: county/state/abbreviation, population,
building value, area, the 12 overall fields, and for all 18 hazards score,
rating, EAL, EAL buildings, EAL agriculture, EAL population equivalence and
EAL population persons (null expected where the CSV cell is blank or the
component column does not exist, e.g. drought buildings/population).

- **8,640 cells compared (60 × 144); diff count = 0** beyond documented
  rounding (money ≤ $0.50 whole-dollar bound, area ≤ 0.005 at 2 dp,
  fatality-equivalents ≤ 5.0e-7 at 6 dp, scores ≤ 1e-9 float64 tolerance).
- Observed max |diff| in sample: money fields $0.49964–$0.50000 (bound
  inclusive), area 0.00497557, fatality-equivalents 5.0e-7, scores 7e-15,
  population and building value exact (max diff 0), strings and nulls exact
  (including territory `riskScore: null` and coastal `eal: null` where the
  CSV is blank).
- Suffolk spot cells: `riskScore` JSON 97.32824427480917 vs CSV
  97.328244274809165 (diff 5e-15); `ealTotal` 320,508,679 vs
  320,508,679.071 (diff $0.071); `ifld.eal` 193,341,419 vs 193,341,418.622
  (diff $0.378); `cfld.eal` 25,320,023 vs 25,320,023.427 (diff $0.427);
  `cfld.score` 98.6 vs 98.599999999999994 (diff 6e-15); `reslScore`
  94.05216284987277 vs 94.052162849872772 (diff 2e-15).

## Conclusion

PASS on every requested check: both frozen hashes match exactly
(`3dee013b…c841`, `6df20208…4720`); 3,232 CSV records = 3,144 scored + 88
territory insufficient-data; 18 hazards; Suffolk risk 97.3 (#85/3,144),
total EAL ~$321M (#68/3,232), inland flood ~$193M (#40, 60.3%), coastal
$25.3M (EAL #4/588, score 98.6 #8/500), combined flood ~$219M (#33, 68.2%);
national total ~$154B/yr, inland ~$65.3B (42.5%), combined flood $66.3B
(43.1% over all 3,232); and 0 diffs in the 8,640-cell `counties.json` sample.
No correction to any audited figure is required. The only caution is the
rounding note in §3: Suffolk inland flood rounds to $193M, not $192M.
