# Data Audit — Round 10 (independent recomputation)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-24
**Verdict: PASS.** Every audited value reproduces from the source CSV;
`data/processed/counties.json` matches the CSV cell-for-cell with
**0 diffs beyond documented rounding**; the two current (round-9) SHA-256
hashes recorded in `STATUS.md` match the actual files. The only hash in
`STATUS.md` that does not match a current file is the explicitly
historical round-7 frozen-app hash, superseded in round 9 (see §6) — that
is expected, not a defect. No data or code was modified by this audit;
this file is its only output.

## Method

Python 3 stdlib only (`csv`, `json`, `hashlib`, `decimal.Decimal` exact
decimal arithmetic on the CSV text). Headlines, totals, ranks and territory
figures were recomputed from `data/NRI_Table_Counties.csv` alone; comparator
files were read only afterwards. Rank = 1 + counties with a strictly
greater value. Combined flood EAL per county = `IFLD_EALT` + `CFLD_EALT`
where published, inland-only where `CFLD_EALT` is blank (2,644 coastal
"Not Applicable" counties). National totals include all 3,232 records
(territories included) unless labelled scored-only.

## 1. Source CSV — PASS

| Quantity | Value |
|---|---|
| File | `data/NRI_Table_Counties.csv`, 24,639,216 bytes |
| SHA-256 | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` |
| Data rows | 3,232 |
| Fields (columns) | 465 |
| Duplicate `STCOFIPS` | 0 |
| Hazards (distinct `*_RISKS` prefixes) | 18 — AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HRCN, HWAV, IFLD, ISTM, LNDS, LTNG, SWND, TRND, TSUN, VLCN, WFIR, WNTW |
| Scored (`RISK_SCORE` present) / no score | 3,144 / 88 |
| Rating distribution | Very Low 1,345; Relatively Low 1,200; Relatively Moderate 420; Relatively High 162; Very High 17; Insufficient Data 88 |
| Population, all records | 334,721,307 |

## 2. `data/processed/counties.json` vs CSV, cell-for-cell — PASS

Every record compared: identity (county/state/abbreviation), population,
building value, area, the overall block (riskScore, riskRating, ealTotal,
ealBuildings, ealAgriculture, ealPopulationEquiv, ealPopulationPersons,
ealScore, soviScore, soviRating, reslScore, reslRating), and for all 18
hazards score, rating, eal, ealBuildings, ealAgriculture,
ealPopulationEquiv, ealPopulationPersons — 144 cells per county
(FIPS used as the join key, verified separately: FIPS sets identical,
0 duplicates in either file).

- **465,408 cells compared, diff count = 0** beyond documented rounding.
- Max |diff| by kind: money $0.50 (whole-dollar rounding bound, inclusive),
  fatality equivalents 5.0e-7 (6 dp), area 0.00499836 (2 dp),
  scores 7e-15 (float64), population and building value exact,
  nulls exactly where the CSV is blank (including all 88
  `riskScore: null` records with non-null positive `ealTotal`).
- Metadata matches: `countyCount` 3,232, 18 hazards, version
  "1.20 (December 2025)".
- Aggregates re-summed from the JSON vs exact CSV: total EAL
  $153,754,543,988 (diff −$0.95); combined flood $66,265,482,996
  (diff +$4.49) — pure whole-dollar rounding accumulation, bounded by
  0.5 × n.

## 3. Suffolk County, NY (FIPS 36103) headlines — PASS

| Quantity | Recomputed exact | Published headline |
|---|---:|---|
| Population | 1,524,969 | — |
| `RISK_SCORE` | 97.328244274809165, "Relatively High", rank 85 of 3,144 scored | 97.3, #85/3,144 ✓ |
| Total EAL | $320,508,679.07/yr, rank 68 of 3,232 | $321M, #68/3,232 ✓ |
| Inland flood EAL | $193,341,418.62/yr (60.3233% of own EAL), rank 40 of 3,232 | $193M, 60.3%, #40/3,232 ✓ |
| Coastal flood EAL | $25,320,023.43/yr, EAL rank 4 of 588; score 98.6, score rank 8 of 500 | $25.3M, #4/588, 98.6 #8/500 ✓ |
| Combined flood EAL | $218,661,442.05/yr (68.2233%), rank 33 of 3,232 | $219M, 68.2%, #33/3,232 ✓ |
| SOVI / RESL | 21.62849873 / 94.052162849872772 | 21.6 / 94.1 ✓ |
| EAL per capita | $210.17 vs median county $563.60, rank 3,129 of 3,232 | $210 vs $564, #3,129 ✓ |
| Hurricane EAL | $42,720,765.65/yr, rank 74 of 2,485 published | $42.7M, #74/2,485 ✓ |

Note (carried from earlier rounds, still true): Suffolk inland-flood
building-only component is $191,609,716.54 (≈$192M at 3 s.f.); the total
is $193M. No audited surface makes the $192M-as-total error.

## 4. National totals — PASS

Exact recomputed values (USD/yr, all 3,232 records unless noted):

| Quantity | Recomputed | Share |
|---|---:|---:|
| Total EAL `EAL_VALT` | 153,754,543,988.947768540594542 | 100% (~$154B ✓) |
| Buildings `EAL_VALB` | 108,220,110,646.063856951936033 | 70.3850% (70.4% ✓) |
| Agriculture `EAL_VALA` | 4,819,151,628.793499406728986 | 3.1343% (3.1% ✓) |
| Population equivalence `EAL_VALPE` | 40,715,281,701.814208283864910 | 26.4807% (26.5% ✓) |
| Fatality equivalents `EAL_VALP` | 2,971.918371805788321 /yr | — |
| Total − (B+A+PE) source residual | +12.276203898064613 | — |
| Inland flood `IFLD_EALT` (n=3,232) | 65,272,047,117.421976347953618 | 42.4521% ($65.3B, 42.5% ✓) |
| Coastal flood `CFLD_EALT` (n=588) | 993,435,874.089056566922264 | 0.6461% |
| **Combined flood** | **66,265,482,991.511032914875882** | **43.0982% ($66.3B, 43.1% ✓)** |
| Median county flood share (n=3,232) | 42.0769% | 42.1% ✓ |
| Median county EAL per capita | $563.60/yr | $564 ✓ |

## 5. The 88 territory records — PASS

| Check | Recomputed |
|---|---:|
| Blank `RISK_SCORE`, `RISK_RATNG` = "Insufficient Data" | 88 (Puerto Rico 78, American Samoa 3, Northern Mariana Islands 3, Virgin Islands 3, Guam 1) |
| `SOVI_SCORE` / `RESL_SCORE` present | 0 / 0 of 88 |
| `EAL_SCORE` present | 88 of 88 |
| `EAL_VALT` present and > 0 | 88 of 88; sum $3,675,334,838.996183806331828/yr |
| `IFLD_EALT` present | 88 of 88; sum $332,059,064.565529740131750/yr |
| `CFLD_EALT` present | 88 of 88; sum $3,443,298.838767745467410/yr |
| Combined flood, 88 | $335,502,363.404297485599160/yr |
| Population, 88 | 3,617,734 |
| Largest EAL among the 88 | San Juan, PR — $434,520,246.29/yr |
| Coastal accounting identity | 588 published = 500 scored + 88 territory; 2,644 Not Applicable; 588 + 2,644 = 3,232 ✓ |

The claim "88 territory counties have published EAL (including flood EAL)
but no composite risk score" is exactly correct.

## 6. Hashes recorded in `STATUS.md` vs actual files — PASS (current)

| Recorded in STATUS.md | File | Actual SHA-256 | Match |
|---|---|---|---|
| Round 9: `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` | `app/index.html` (89,949 bytes) | `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` | ✓ |
| Round 9: `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | `data/processed/counties.json` (11,378,192 bytes) | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | ✓ |
| Round 7 (historical): `ea374f6bea7eb6c078d6929fe89c6bc4bb4cdb3494b2500c7cacf003459a732e` | then-frozen `app/index.html` | current file is `3dee013b…` (above) | superseded, expected |

`STATUS.md` records no SHA-256 for the source CSV; the CSV hash in §1 is
recorded here for future rounds.

## Conclusion

PASS. 3,232 records × 465 fields, 18 hazards, 3,144 scored + 88
no-score-but-EAL territory records; national EAL $153,754,543,988.95/yr,
combined flood $66,265,482,991.51/yr (43.1%); Suffolk risk percentile
97.328244274809165 (97.3, rank 85/3,144), inland/coastal/combined flood
EAL $193,341,418.62 / $25,320,023.43 / $218,661,442.05 per year
(combined rank 33/3,232) — all reproduce exactly from the CSV.
`counties.json` agrees on all 465,408 compared cells (0 diffs beyond
documented rounding), and both current `STATUS.md` hashes match the
actual files. No file change is required.
