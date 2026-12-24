# Data Audit — Round 11 (independent recomputation of round-10 changes)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-24
**Verdict: PASS.** Every figure in the round-10 revised short LinkedIn post
(`content/linkedin_post_short.md`) — including the newly added Suffolk
buildings/population-equivalence/agriculture split, the national agriculture
figure of $4.82B, and the county median stated with unit and n — reproduces
from `data/NRI_Table_Counties.csv` alone at its stated rounding.
`data/processed/counties.json` matches the CSV cell-for-cell over the full
file (**465,408 cells, 0 diffs beyond documented rounding**), and both
current SHA-256 hashes recorded in `STATUS.md` match the actual files.
No numeric difference requiring a correction was found. This file is the
audit's only output; no other file was modified and nothing was published.

## Method

Python 3 standard library only (`csv`, `json`, `hashlib`, `re`,
`decimal.Decimal` exact decimal arithmetic on the CSV text; no float
summation for money). All post figures were recomputed from
`data/NRI_Table_Counties.csv` before reading any comparator value.
Rank = 1 + number of counties with a strictly greater value.
Combined flood EAL per county = `IFLD_EALT` + `CFLD_EALT` where published,
inland-only where `CFLD_EALT` is blank (2,644 coastal "Not Applicable"
counties). National totals include all 3,232 records (territories included)
unless labelled scored-only. Per-capita EAL = `EAL_VALT / POPULATION`
(population present and > 0 for all 3,232 records; minimum 64).
Median over n = 3,232 = mean of the 1,616th and 1,617th ordered values.

Source CSV: 3,232 data rows × 465 columns, 24,639,216 bytes,
SHA-256 `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`,
`NRI_VER` = "December 2025" on all 3,232 rows, 0 duplicate `STCOFIPS`,
18 hazard prefixes with `*_RISKS` columns.

## 1. Round-10 new/changed figures — PASS

### 1a. Suffolk County, NY (FIPS 36103) B/P/A split

Post text: "68.2% of its ~$321M/year total (split: $277.5M buildings,
$40.3M population equivalence, $2.7M agriculture)".

| Component | CSV column | Exact recomputed (USD/yr) | In $M | Post figure | Correct rounding? |
|---|---|---:|---:|---:|---|
| Total EAL | `EAL_VALT` | 320,508,679.070619404315948 | 320.508679 | ~$321M | ✓ |
| Buildings | `EAL_VALB` | 277,471,031.846606135368347 | 277.471032 | $277.5M | ✓ (277.471 → 277.5 at 0.1M) |
| Population equivalence | `EAL_VALPE` | 40,298,959.064701624214649 | 40.298959 | $40.3M | ✓ (40.299 → 40.3) |
| Agriculture | `EAL_VALA` | 2,738,687.803581023588777 | 2.738688 | $2.7M | ✓ (2.739 → 2.7) |

- Component shares of Suffolk total: buildings 86.5721%, population
  equivalence 12.5734%, agriculture 0.8545%.
- Source residual: total − (B + P + A) = **+$0.355730621144175/yr**
  (sub-dollar FEMA source rounding, not an atlas error).
- The three rounded components sum to $320.5M vs. the rounded total
  ~$321M; the apparent $0.5M gap is pure rounding of the components
  (exact sum $320,508,678.71), not a discrepancy.
- Combined-flood share: ($193,341,418.621928 + $25,320,023.427422) /
  $320,508,679.070619 = **68.2233%** → post "68.2%" ✓.

### 1b. National agriculture $4.82B

Post text: "$4.82B agriculture (3.1%)".

| Quantity | Exact recomputed | Post figure | Correct? |
|---|---:|---:|---|
| `EAL_VALA` sum, n = 3,232 | $4,819,151,628.793499406728986/yr = $4.819152B | $4.82B | ✓ (4.8192 → 4.82 at 0.01B) |
| Share of national total EAL | 3.1343% | 3.1% | ✓ |

Full national split for context (all n = 3,232):
buildings `EAL_VALB` $108,220,110,646.063857 = $108.220B → post "$108B" ✓,
70.3850% → "70.4%" ✓; population equivalence `EAL_VALPE`
$40,715,281,701.814208 = $40.715B → post "$40.7B" ✓, 26.4807% → "26.5%" ✓;
total `EAL_VALT` $153,754,543,988.947769 = $153.755B → post "$154 billion" ✓.
Rounded shares sum to 70.4 + 26.5 + 3.1 = 100.0%. Source residual
total − (B + A + PE) = +$12.276203898064613/yr (FEMA source rounding).
Implied monetization: $40,715,281,701.814208 / 2,971.918372
fatality-equivalents (`EAL_VALP` sum) = $13,700,000.003 per
fatality-equivalent → post "$13.7M per fatality-equivalent" ✓.

### 1c. County median with unit and n

Post text: "well below the county median of $564/resident/year (n=3,232)".

| Quantity | Exact recomputed | Post figure | Correct? |
|---|---:|---:|---|
| Median county EAL per resident, n = 3,232 | $563.600854069162/yr (mean of middle values $563.551110 and $563.650599) | $564/resident/year (n=3,232) | ✓ (563.60 → 564; unit and n exact) |
| Suffolk EAL per resident | $320,508,679.070619 / 1,524,969 = $210.173898/yr, rank 3,129 of 3,232 | "about $210/year (#3,129 of 3,232)" | ✓ |

## 2. Every other figure in the short post — PASS

| Post claim | Exact recomputed | Verdict |
|---|---|---|
| 18 natural hazards | 18 `*_RISKS` prefixes (AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HRCN, HWAV, IFLD, ISTM, LNDS, LTNG, SWND, TRND, TSUN, VLCN, WFIR, WNTW) | ✓ |
| 3,144 scored of 3,232; 88 territory "Insufficient Data" | `RISK_SCORE` present 3,144 / blank 88; `RISK_RATNG` "Insufficient Data" = 88 | ✓ |
| Inland flooding ~$65.3B/yr, 42.5% of $154B | `IFLD_EALT` sum (n=3,232) $65,272,047,117.421976 = $65.272B; 42.4521% of $153.755B | ✓ |
| Earthquake $26.5B | `ERQK_EALT` sum (n=3,232) $26,480,618,152.151168 = $26.481B | ✓ |
| Hurricane $14.2B | `HRCN_EALT` sum (n=2,485 published) $14,200,292,594.263979 = $14.200B | ✓ |
| Tornado $11.5B | `TRND_EALT` sum (n=3,225 published) $11,546,535,379.516843 = $11.547B | ✓ |
| Headline: inland > next three combined | Next three are indeed ERQK > HRCN > TRND (4th is CWAV $9.878B); combined $52,227,446,125.931989 = $52.227B; inland exceeds it by $13,044,600,991.490987 = $13.045B | ✓ |
| Coastal flooding ~$0.99B | `CFLD_EALT` sum (n=588) $993,435,874.089057 = $0.993B | ✓ |
| Combined flood $66.3B/yr, 43.1% of $154B, exact sum over all 3,232 | $66,265,482,991.511033 = $66.265B; 43.0982% | ✓ |
| 2,644 coastal "Not Applicable" (inland-only) | `CFLD_RISKR` = "Not Applicable" 2,644; `CFLD_EALT` blank 2,644; published 588 = 500 scored (`CFLD_RISKS` n=500) + 88 territory; 588 + 2,644 = 3,232 | ✓ |
| Suffolk percentile 97.3, #85 of 3,144 scored, "Relatively High" | `RISK_SCORE` 97.328244274809165, rank 85 of 3,144, rating "Relatively High" | ✓ |
| Suffolk inland-flood EAL ~$193M/yr, #40 of 3,232 | $193,341,418.621928, rank 40 of 3,232 | ✓ |
| Suffolk combined flood ~$219M/yr, #33 of 3,232 | $218,661,442.049350, rank 33 of 3,232 | ✓ |
| Top-100 absolute-EAL and per-capita lists share zero counties | Overlap = 0 counties (no boundary ties: absolute #100 $262,366,896.16 vs #101 $259,614,003.31; per-capita #100 $2,197.96 vs #101 $2,192.90) | ✓ |
| Post length 2,956 characters, within 3,000 limit | Python `len()` on exact text between the START/END markers = 2,956 (no trailing newline) | ✓ |

No other numeric claim appears in the post text. Qualitative framing
(historical-baseline model, not a forecast; derived sum of two separately
modeled hazards; no published confidence intervals) carries no auditable
figure and was not re-litigated here.

## 3. `data/processed/counties.json` vs CSV, full file — PASS

Compared every record (joined on FIPS; FIPS sets identical, 0 duplicates in
either file): county/state/abbreviation, population, building value, area,
the overall block (riskScore, riskRating, ealTotal, ealBuildings,
ealAgriculture, ealPopulationEquiv, ealPopulationPersons, ealScore,
soviScore, soviRating, reslScore, reslRating), and for all 18 hazards
score, rating, eal, ealBuildings, ealAgriculture, ealPopulationEquiv,
ealPopulationPersons (null expected where the CSV has no such component
column, e.g. drought buildings/population, or the cell is blank) —
144 cells per county.

- **465,408 cells compared (3,232 × 144); diff count = 0** beyond
  documented rounding.
- Max |diff| by kind: money $0.50 (whole-dollar rounding bound, inclusive),
  fatality equivalents 5.0e-7 (6 dp), area 0.00499836 (2 dp),
  scores 7e-15 (float64), population and building value exact,
  nulls exactly where the CSV is blank (including all 88
  `riskScore: null` and all 2,644 coastal `eal: null` records).
- Metadata matches: `countyCount` 3,232, 18 hazards,
  version "1.20 (December 2025)".
- Aggregates re-summed from the JSON vs exact CSV: total EAL
  $153,754,543,988 (diff −$0.95); combined flood $66,265,482,996
  (diff +$4.49) — pure whole-dollar rounding accumulation, bounded by
  0.5 × n.

## 4. Hashes recorded in `STATUS.md` vs actual files — PASS (current)

| Recorded in STATUS.md | File | Actual SHA-256 | Match |
|---|---|---|---|
| Round 10 (frozen): `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` | `app/index.html` (89,949 bytes) | `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` | ✓ |
| Round 10: `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | `data/processed/counties.json` (11,378,192 bytes) | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | ✓ |
| Round 7 (historical): `ea374f6bea7eb6c078d6929fe89c6bc4bb4cdb3494b2500c7cacf003459a732e` | then-frozen `app/index.html` | current file is `3dee013b…` (above) | superseded, expected |

`STATUS.md` contains exactly these three SHA-256 strings; the two current
ones match byte-for-byte. It records no hash for the source CSV; the CSV
hash in the Method section above is recorded here for future rounds.

## Conclusion

PASS. The round-10 additions are numerically exact at their stated
rounding: Suffolk split $277.471M / $40.299M / $2.739M → $277.5M / $40.3M /
$2.7M of a $320.509M (~$321M) total; national agriculture
$4,819,151,628.79/yr → $4.82B (3.1343% → 3.1%); median county EAL
$563.600854/resident/year over n = 3,232 → $564/resident/year (n=3,232).
All remaining short-post figures, the full 465,408-cell `counties.json`
comparison (0 diffs beyond documented rounding), and both current
`STATUS.md` hashes also pass. No correction to any audited figure is
required; the only residuals are sub-dollar/$12.28 FEMA source-rounding
terms and the expected superseded round-7 hash, neither of which is a
defect.
