# Data Audit — Round 6 (independent verification)

**Project:** U.S. Climate & Flood Risk Atlas
**Scope:** `data/processed/counties.json` verified field-by-field against the source
`data/NRI_Table_Counties.csv` (FEMA National Risk Index v1.20, December 2025).
**Audited:** 2026-12-23
**Verdict: PASS** — every exported value matches the CSV under the documented
transformations (0 mismatches in 465,408 values). The headline claims
(3,232 rows; Suffolk County 36103; 88 territory records; ≈$154B total EAL;
≈$66.3B flood EAL) are all confirmed, subject to the labelling caveats in §6.
Two stale statements in the companion `data_quality.md` are flagged in §7 —
they describe an earlier build, not errors in the current JSON.

## 1. Inputs audited

| File | Bytes | SHA-256 |
|---|---:|---|
| `data/NRI_Table_Counties.csv` | 24,639,216 | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` |
| `data/processed/counties.json` | 11,378,192 | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` |

JSON metadata: `version` = "1.20 (December 2025)", `generated` =
2026-12-23T20:15:51Z, `countyCount` = 3,232, 18 hazards listed.

Method: independent re-read of both files (Python standard library, `Decimal`
for raw sums). Every exported field was recomputed from its source column and
compared: text verbatim; money/population rounded to the nearest dollar/person
(Python round-half-even); `area` to 2 dp; `ealPopulationPersons` to 6 dp;
scores compared at full source precision (float equality with the CSV text);
blank/absent source values must export as `null`, never zero. That is
144 values per county × 3,232 counties = **465,408 values, 0 mismatches**,
including null-vs-value agreement for hazard components FEMA does not model
(no source column): agriculture for avln, cfld, erqk, istm, lnds, ltng, tsun,
vlcn; buildings/population for drgt. No `-9999` sentinel appears in the JSON.

## 2. Row count and identity — 3,232 ✓

- CSV: 3,232 data rows × 465 columns. JSON: 3,232 county records;
  `metadata.countyCount` agrees.
- FIPS (`STCOFIPS` → `fips`, zero-padded to 5 characters): 3,232 unique in
  both files, no duplicates, none malformed, and the JSON order is identical
  to the CSV row order.
- Coverage: 56 `STATEABBRV` values (50 states + DC + AS, GU, MP, PR, VI).
  Largest: TX 254; NY 62; PR 78.
- Every record carries the same 18 hazard keys in the same order
  (avln, cfld, cwav, drgt, erqk, hail, hwav, hrcn, istm, ifld, lnds, ltng,
  swnd, trnd, tsun, vlcn, wfir, wntw).

## 3. The 88 territory records ✓

- Exactly 88 records are territory county-equivalents:
  **PR 78, AS 3, MP 3, VI 3, GU 1** (88 = 2.72% of 3,232).
- These 88 — and only these 88 — have `overall.riskScore`,
  `overall.soviScore` and `overall.reslScore` = `null`, with
  `riskRating` = "Insufficient Data" (rating distribution overall:
  Very Low 1,345; Relatively Low 1,200; Relatively Moderate 420;
  Relatively High 162; Very High 17; Insufficient Data 88).
  The scored universe is therefore 3,144 (50 states + DC).
- The 88 are **not** empty: all 88 have population, building value and EAL.
  Their combined EAL is $3,675,334,839/yr (PR alone $3,189,183,287), and
  their combined flood EAL (inland + coastal) is $335,502,362/yr.
  Any national sum that includes them must say so (see §5), and maps must
  render them as "Insufficient Data", never as zero risk.

## 4. Suffolk County, NY (FIPS 36103) ✓

JSON values verified against the raw CSV row (raw → exported):

| Field | Raw CSV | `counties.json` |
|---|---|---|
| County / state | Suffolk / New York (NY) | same |
| Population | 1,524,969 | 1,524,969 (25th of 3,232) |
| Building value | $391,888,251,724.00 | $391,888,251,724 (14th) |
| Area | 2,397.211163… sq mi | 2,397.21 |
| `RISK_SCORE` / rating | 97.328244274809165 / Relatively High | 97.32824427480917 / Relatively High (85th of 3,144 scored) |
| `EAL_SCORE` | 97.926980198019791 | 97.92698019801979 |
| Total EAL (`EAL_VALT`) | $320,508,679.07 | $320,508,679 (68th of 3,232) |
| EAL buildings / agriculture / population-equiv. | $277,471,031.85 / $2,738,687.80 / $40,298,959.06 | $277,471,032 + $2,738,688 + $40,298,959 = $320,508,679 (exact) |
| EAL population | 2.941529848… fatality-equiv./yr | 2.94153 |
| Social vulnerability | 21.62849873 / Relatively Low | same |
| Community resilience | 94.052162849872772 / Very High | 94.05216284987277 / Very High |
| Inland flooding (ifld) | score 98.314249363867688, Relatively High; EAL $193,341,418.62 | score 98.31424936386769; EAL **$193,341,419** (40th of 3,232; 60.3% of Suffolk's total EAL) |
| Coastal flooding (cfld) | score 98.599999999999994, Very High; EAL $25,320,023.43 | score 98.6; EAL $25,320,023 (4th of 588 with a value) |
| Hurricane (hrcn) | EAL $42,720,765.65 | $42,720,766 |
| Winter weather (wntw) | score 98.82240611075747, Very High; EAL $2,020,650 | same score; $2,020,650 |
| Avalanche / volcanic | Not Applicable | `null` score and EAL |
| Tsunami | Insufficient Data | `null` score and EAL |

Derived: Suffolk flood EAL (inland + coastal) = $218,661,442/yr,
68.2% of its total EAL. Display values at 1 dp (risk 97.3, inland-flood
98.3, coastal 98.6) round correctly from the full-precision stored scores.
Note for copy: inland-flood EAL is **$193M**, not $192M; total EAL is
$321M at 3 significant figures ($320.5M).

## 5. National sums — ≈$154B and ≈$66.3B ✓

| Sum | Raw CSV (Decimal) | JSON (sum of $-rounded counties) | Headline |
|---|---:|---:|---|
| Total EAL, all 18 hazards (`EAL_VALT`), 3,232 counties | $153,754,543,988.95 | $153,754,543,988 | **≈ $154B ✓** (153.75B) |
| Inland flooding EAL (`IFLD_EALT`), 3,232 counties | $65,272,047,117.42 | $65,272,047,120 | $65.27B |
| Coastal flooding EAL (`CFLD_EALT`), 588 counties with a value | $993,435,874.09 | $993,435,876 | $0.99B |
| **Flood EAL (inland + coastal)** | **$66,265,482,991.51** | **$66,265,482,996** | **≈ $66.3B ✓** (66.27B) |

- Flood is 43.1% of total EAL (inland 42.5%, coastal 0.6%).
- Reconciliation: the raw sum of the 18 hazard EAL columns equals raw
  `EAL_VALT` to within $0.0000004 — arithmetically exact in the source.
  In the JSON, per-county dollar rounding makes the 18-hazard sum
  $153,754,543,929, i.e. $59 below the JSON `ealTotal` sum; per-county
  hazard-vs-total residuals range −$3…+$4. This is rounding noise, but it
  means "hazard EALs sum exactly to the total" is true of the raw CSV,
  not of the rounded JSON.
- Components (JSON, 3,232 counties): buildings $108,220,110,631 (70.4%),
  agriculture $4,819,151,618 (3.1%), population equivalence
  $40,715,281,729 (26.5%). They sum to $153,754,543,978 — $10 below the
  total; per-county residuals −$11…+$7, inherited from the source
  (raw components fall $12.28 short of raw `EAL_VALT` nationally).
- Universe sensitivity: excluding the 88 territory records, total EAL is
  $150,079,209,149 (≈$150.1B) and flood EAL $65,929,980,634 (≈$65.9B).
  The $154B / $66.3B headlines are correct **only** for the full
  3,232-county universe including territories, and copy must state that
  universe (or use the 50-states+DC figures).

## 6. Labelling caveats (claims that would fail review if worded loosely)

1. **$154B is not property loss.** 26.5% ($40.7B) is monetised population
   equivalence (2,971.92 fatality-equivalents/yr nationally); buildings are
   $108.2B. Say "expected annual loss (buildings, agriculture and
   monetised population impact)".
2. **$66.3B flood = inland + coastal**, but coastal EAL exists for only
   588 counties (2,644 "Not Applicable", 88 of them territory
   "Insufficient Data" for the score yet with EAL values). Do not present
   $66.3B as if both components cover all 3,232 counties.
3. **Scores are percentile ranks, not probabilities.** Suffolk's 97.3 is
   its national percentile position among 3,144 scored counties.
4. **Null ≠ zero** for the 88 territory records and for not-applicable
   hazards (§3).
5. EAL is a modelled expectation over differing hazard periods of record,
   with 2020 population / fixed building inventory — not observed losses.

## 7. Stale statements in `data_quality.md` (fix before citing it)

The JSON itself passes; its companion report describes an earlier build:

- Size: report says 10,706,397 bytes; current file is 11,378,192 bytes.
- §4/§5 say scores are stored rounded to 2 dp; the current build stores
  full source precision (correctly — this avoids double-rounding at
  display). The report's 2-dp Suffolk values (97.33, 98.31) are display
  roundings of the stored full-precision values, not the stored values.
- §3/§7 say the 18 hazard EALs equal the composite total "exactly
  ($153,754,543,989; difference $0)": that is the rounded raw-CSV total;
  the JSON sums differ by $59 (§5). Wording should distinguish raw from
  exported.
- §7 says 248,864 values were cross-checked; this audit checked all
  465,408 exported values (the earlier figure covered a subset).

## 8. Conclusion

`counties.json` is a faithful, lossless-under-documented-rounding export of
`NRI_Table_Counties.csv`: 3,232/3,232 rows, Suffolk 36103 exact, 88
territory records correctly null-scored but EAL-bearing, total EAL
$153.75B (≈$154B) and flood EAL $66.27B (≈$66.3B) for the full
3,232-county universe. No data correction is required. Before publication,
apply the §6 labelling caveats and refresh `data_quality.md` per §7.
