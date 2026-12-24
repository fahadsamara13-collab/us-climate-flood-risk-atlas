# Data Audit — Round 14 (independent recomputation)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-24
**Verdict: PASS on every figure checked; no discrepancy found.** Every
headline number below was recomputed directly from the raw
`data/NRI_Table_Counties.csv`; the `counties.json` SHA-256 matches the
stated value exactly, and a deterministic 109-county / 15,805-cell sample
of `counties.json` matches the CSV with 0 differences beyond documented
rounding. This file is the audit's only output; no other project file was
modified and nothing was published externally.

## Method

Independent Python 3 standard-library script (`csv`, `json`, `hashlib`,
`random`, `statistics`), written for this audit; figures were recomputed
from the CSV before comparison with any project claim. Rank = 1 + number
of counties with a strictly greater value (ties share the better rank);
each rank's denominator is the number of counties with a published
(non-blank) value for that quantity, unless stated otherwise. Combined
flood EAL per county = `IFLD_EALT` + `CFLD_EALT` where published,
inland-only where `CFLD_EALT` is blank (2,644 coastal "Not Applicable"
counties). National totals include all 3,232 records (territories
included). Per-resident EAL = `EAL_VALT / POPULATION`; the median over
n = 3,232 is the mean of the 1,616th and 1,617th ordered values.
B/P/A = buildings (`*_VALB` / `*_EALB`) / population-equivalence dollars
(`*_VALPE` / `*_EALPE`, not the persons count `*_VALP` / `*_EALP`) /
agriculture (`*_VALA` / `*_EALA`; coastal flooding has no agriculture
column, so its agriculture component is absent, i.e. 0 in the sums below).

## 1. Source file, record and field counts — PASS

| Check | Claimed | Recomputed | Verdict |
|---|---:|---:|---|
| CSV data rows | 3,232 | 3,232 (0 duplicate `STCOFIPS`) | PASS |
| CSV fields (columns) | 465 | 465 | PASS |
| CSV size | — | 24,639,216 bytes | PASS |
| CSV SHA-256 | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` | PASS |
| Hazards (`*_RISKS` prefixes) | 18 | 18: AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HRCN, HWAV, IFLD, ISTM, LNDS, LTNG, SWND, TRND, TSUN, VLCN, WFIR, WNTW | PASS |
| Scored (`RISK_SCORE` present) | 3,144 | 3,144 | PASS |
| "Insufficient Data" (`RISK_RATNG`, blank `RISK_SCORE`) | 88 | 88; exact overlap with the blank-score set; 3,144 + 88 = 3,232 | PASS |

The 88 insufficient-data records are exactly the territory counties:
PR 78, AS 3, MP 3, VI 3, GU 1. They have published EAL but no composite
risk score.

Overall rating distribution (`RISK_RATNG`, sums to 3,232) — **PASS**:
Very Low 1,345; Relatively Low 1,200; Relatively Moderate 420;
Relatively High 162; Very High 17; Insufficient Data 88.

## 2. Suffolk County, NY (FIPS 36103), recomputed from CSV — PASS

Population 1,524,969; building value $391,888,251,724; area 2,397.21 sq mi.

| Quantity | Exact recomputed | Rank / share | Claimed headline | Verdict |
|---|---:|---:|---|---|
| Overall risk score (`RISK_SCORE`), "Relatively High" | 97.32824427480917 | #85 of 3,144 scored | 97.3, #85/3,144 | PASS |
| Total EAL (`EAL_VALT`) | $320,508,679.07/yr | #68 of 3,232 | ~$321M/yr, #68/3,232 | PASS |
| Buildings EAL (`EAL_VALB`) | $277,471,031.85/yr | 86.5721% of total | B/P/A split (below) | PASS |
| Population-equivalence EAL (`EAL_VALPE`) | $40,298,959.06/yr (2.941530 persons) | 12.5734% of total | B/P/A split (below) | PASS |
| Agriculture EAL (`EAL_VALA`) | $2,738,687.80/yr | 0.8545% of total | B/P/A split (below) | PASS |
| Inland flood EAL (`IFLD_EALT`) | $193,341,418.62/yr | #40 of 3,232; 60.3233% of total | $193M/yr, #40/3,232 | PASS |
| Coastal flood EAL (`CFLD_EALT`) | $25,320,023.43/yr | #4 of 588 published | $25.3M/yr, #4/588 | PASS |
| Coastal flood score (`CFLD_RISKS`), "Very High" | 98.6 | #8 of 500 published score values (see §3) | 98.6, #8/500 | PASS |
| Combined flood EAL (inland + coastal) | $218,661,442.05/yr | #33 of 3,232; 68.2233% of total | $219M/yr, #33/3,232 | PASS |
| EAL per resident | $210.173898/yr | #3,129 of 3,232 | $210/yr, #3,129, vs $564 median | PASS |
| Social vulnerability (`SOVI_SCORE`), "Relatively Low" | 21.62849873 | — | 21.6 | PASS |
| Community resilience (`RESL_SCORE`), "Very High" | 94.05216284987277 | — | 94.1 (94.052 → 94.1 at 1 dp) | PASS |
| Hurricane EAL (`HRCN_EALT`) | $42,720,765.65/yr | #74 of 2,485 published | $42.7M/yr, #74/2,485 | PASS |

- **Suffolk B/P/A split: 86.6% / 12.6% / 0.9%** at 1 dp (exact
  86.5721 / 12.5734 / 0.8545). The three components sum to
  $320,508,678.71, i.e. $0.36 below the published total — source-level
  rounding, immaterial. **PASS.**
- Hurricane denominator verified: `HRCN_EALT` is published for exactly
  2,485 counties (747 "Not Applicable" have no value); Suffolk's
  $42,720,765.65 ranks #74 among those 2,485. **PASS.**
- Rounding caution (unchanged): inland flood EAL $193,341,418.62 rounds
  to **$193M**, not $192M; combined $218,661,442.05 rounds to $219M;
  total $320,508,679.07 rounds to $321M. All audited headlines use the
  correct rounding.

## 3. Coastal-flood denominators — PASS (with required wording)

| Quantity | Recomputed | Verdict |
|---|---:|---|
| `CFLD_EALT` published | 588 (= 436 rated + 64 No Rating + 88 territory Insufficient Data) | PASS |
| `CFLD_RISKS` published (non-blank) | 500 | PASS |
| Rated counties among the 500 | 436 (Very Low 152, Relatively Low 86, Relatively Moderate 109, Relatively High 60, Very High 29), all with score > 0 | PASS |
| "No Rating" among the 500 | 64, every one with `CFLD_RISKS` exactly 0.000000000000000 (placeholder zero) and a published EAL | PASS |
| `CFLD_RISKR` = "Not Applicable" | 2,644 (no score, no EAL) | PASS |
| `CFLD_RISKR` = "Insufficient Data" | 88 territories (published EAL, blank score) | PASS |
| Blank `CFLD_RISKS` total | 2,732 = 2,644 + 88; 500 + 2,732 = 3,232 | PASS |

So the claim "score 98.6, #8 of 500 published score values (436 rated +
64 No Rating placeholder zeros)" is **exactly correct — PASS**. The
seven counties above Suffolk are Bergen NJ 100.0, Charleston SC 99.8,
Miami-Dade FL 99.6, Cape May NJ 99.4, Pinellas FL 99.2, Grays Harbor WA
99.0, Monroe FL 98.8; because the 64 placeholder zeros sit below 98.6,
Suffolk is also #8 of the 436 rated counties. Wording requirement: the
500 must be called "published score values" (or equivalent), never
"500 scored/rated counties" without the 436 + 64 qualification, and the
64 zeros must never be averaged or mapped as real zero risk.

## 4. National headline numbers, recomputed from CSV — PASS

| Quantity | Exact recomputed (n) | Share of national total | Claimed headline | Verdict |
|---|---:|---:|---|---|
| Total EAL (`EAL_VALT`) | $153,754,543,988.95/yr (3,232) | 100% | $154B/yr | PASS |
| Inland flooding (`IFLD_EALT`) | $65,272,047,117.42/yr (3,232) | 42.4521% | $65.3B/yr, 42.5% | PASS |
| Coastal flooding (`CFLD_EALT`) | $993,435,874.09/yr (588 published) | 0.6461% | $0.99B/yr, /588 | PASS |
| Combined flood (inland + coastal where published) | $66,265,482,991.51/yr (3,232) | 43.0982% | $66.3B/yr, 43.1% | PASS |
| Combined flood, buildings | $63,883,726,714.19/yr | 96.4057% of combined flood | split 96.4 | PASS |
| Combined flood, population equivalence | $1,950,862,545.63/yr | 2.9440% of combined flood | split 2.9 | PASS |
| Combined flood, agriculture | $430,893,724.35/yr | 0.6503% of combined flood | split 0.7 | PASS |
| Coastal "Not Applicable" | 2,644 counties | — | 2,644 | PASS |
| Median county EAL per resident | $563.600854/yr (3,232; middle values $563.551110, $563.650599) | — | $564/yr | PASS |
| Total population | 334,721,307 (3,232) | — | — | PASS |

- **Combined-flood B/P/A split 96.4 / 2.9 / 0.7 — PASS** (exact
  96.4057 / 2.9440 / 0.6503; agriculture 0.6503% rounds to 0.7 at 1 dp).
  The three components sum to $66,265,482,984.17, i.e. $7.34 below the
  combined total — accumulated source-level rounding, immaterial.
- Inland + coastal sums exactly to the combined total
  ($65,272,047,117.42 + $993,435,874.09 = $66,265,482,991.51); inland is
  98.5008% and coastal 1.4992% of combined flood EAL.
- Suffolk's $210.17/resident is correctly well below the $563.60 median.

## 5. `data/processed/counties.json` consistency — PASS

| Check | Claimed | Recomputed | Verdict |
|---|---|---:|---|
| SHA-256 | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` (11,378,192 bytes) | PASS |
| `metadata.countyCount` / version / hazards | 3,232 / "1.20 (December 2025)" / 18 | 3,232 / "1.20 (December 2025)" / 18 | PASS |
| County records, duplicate FIPS | 3,232, 0 duplicates | 3,232, 0 duplicates; FIPS set identical to CSV | PASS |
| `riskScore: null` / "Insufficient Data" | 88 / 88 | 88 / 88 | PASS |

Sampled-cell verification: deterministic sample of **109 counties** —
100 drawn with `random.seed(14)` from the 3,232 CSV rows, plus 9 forced
records with no overlap with the draw: Suffolk 36103, the first
insufficient-data county of each territory (PR 72001, VI 78010, GU 66010,
MP 69100, AS 60010), the maximum total-EAL county 06037, the
minimum-population county 48301, and the last CSV row 09190.

Per county, **145 cells** were compared against the CSV: FIPS, county,
state, state abbreviation, population, building value, area, the 12
overall fields (risk score/rating, EAL total/buildings/agriculture/
population-equivalence/population-persons, EAL score, SOVI score/rating,
RESL score/rating), and for all 18 hazards score, rating, EAL, EAL
buildings, EAL agriculture, EAL population equivalence and EAL
population persons (null expected where the CSV cell is blank or the
component column does not exist, e.g. coastal/drought agriculture).

- **15,805 cells compared (109 × 145); diff count = 0** beyond documented
  rounding (money ≤ $0.50 whole-dollar bound, area ≤ 0.005 at 2 dp,
  fatality-equivalents ≤ 5.0e-7 at 6 dp, scores exact at float64).
- Observed max |diff| in sample: money $0.50000 (bound inclusive),
  area 0.004960, fatality-equivalents 5.0e-7, scores 0.0, population and
  building value exact (max diff 0), strings and nulls exact (including
  territory `riskScore: null` and coastal `eal: null` where the CSV is
  blank).

## Conclusion

**PASS on every figure; no discrepancy and no correction required.**
3,232 rows × 465 fields, CSV SHA-256 `f6640493…ab50`; rating distribution
1,345 / 1,200 / 420 / 162 / 17 / 88; 3,144 scored + 88 Insufficient Data.
Suffolk 36103: score 97.3 (#85/3,144), total EAL $320,508,679.07 ≈ $321M
(#68/3,232), B/P/A 86.6/12.6/0.9, inland flood $193,341,418.62 ≈ $193M
(#40/3,232), coastal $25,320,023.43 ≈ $25.3M (EAL #4/588; score 98.6,
#8/500 published score values = 436 rated + 64 No Rating placeholder
zeros, verified exactly), combined flood $218,661,442.05 ≈ $219M
(#33/3,232), per-resident $210.17 ≈ $210 (#3,129/3,232) vs $563.60 ≈
$564 median, SOVI 21.6, RESL 94.1, hurricane $42,720,765.65 ≈ $42.7M
(#74/2,485). National: $153,754,543,988.95 ≈ $154B; inland
$65,272,047,117.42 ≈ $65.3B = 42.5%; coastal $993,435,874.09 ≈ $0.99B
over 588; combined $66,265,482,991.51 ≈ $66.3B = 43.1%, B/P/A split
96.4/2.9/0.7; 2,644 coastal Not Applicable. `counties.json` SHA-256
matches `6df20208…4720` exactly and its 15,805-cell sample has 0 diffs.
The only standing requirement is wording, not data: keep the coastal
score denominator phrased as "500 published score values (436 rated +
64 No Rating placeholder zeros)".
