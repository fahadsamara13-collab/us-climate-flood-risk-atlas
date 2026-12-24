# Data Audit — Round 8 (independent recomputation)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-24
**Verdict: PASS for every audited file** (`data/processed/counties.json` and
all five `analysis/*.json`). One **FAIL is recorded against a wording, not a
file**: Suffolk inland-flood EAL is **$193.34M/yr**, not ~$192M/yr; $192M is
the building-only component ($191.61M/yr at 3 s.f.). No audited JSON makes
the $192M-as-total error. No data or code was modified by this audit.

## Method

Recomputed from `data/NRI_Table_Counties.csv` only (FEMA National Risk Index
v1.20; 24,639,216 bytes; SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`), with
Python stdlib `csv` + `decimal.Decimal` exact decimal arithmetic on the CSV
text. Comparator files were read only after recomputation. Difference =
recomputed − comparator throughout.

Definitions: hazards = distinct `*_RISKS` prefixes; combined flood EAL per
county = `IFLD_EALT` + `CFLD_EALT` where published, inland-only where
`CFLD_EALT` is blank (2,644 coastal "Not Applicable" counties);
hurricane-attributed flood damage excluded; rank = 1 + counties with a
strictly greater value; national totals include all 3,232 records
(territories included) unless labelled scored-only.

## 1. Shape and universe — PASS

| Quantity | Recomputed | Comparators | Diff |
|---|---:|---|---:|
| Data rows | 3,232 | counties.json `countyCount` and record count 3,232; suffolk/top_rankings/eal_decomposition/normalization/sensitivity all 3,232 | 0 |
| Columns | 465 | not stored in any comparator | n/a |
| Duplicate `STCOFIPS` | 0 | counties.json FIPS set identical to CSV | 0 |
| Hazards | 18 (AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HRCN, HWAV, IFLD, ISTM, LNDS, LTNG, SWND, TRND, TSUN, VLCN, WFIR, WNTW) | counties.json metadata list 18; suffolk/top_rankings/eal_decomposition 18 | 0 |
| Scored counties (`RISK_SCORE` present) | 3,144 | suffolk, top_rankings, normalization, sensitivity: 3,144 | 0 |
| "Insufficient Data" (`RISK_RATNG`, no score) | 88 | top_rankings, normalization, sensitivity: 88 | 0 |
| Rating distribution | Very Low 1,345; Relatively Low 1,200; Relatively Moderate 420; Relatively High 162; Very High 17; Insufficient Data 88 | counties.json overall ratings, full-file check (§5) | 0 mismatches |
| Population (all records) | 334,721,307 | normalization 334,721,307 (diff 0); top_rankings publishable 335,000,000 (3 s.f., residual −278,693) | 0 / rounding |

## 2. National EAL and flood totals — PASS

Exact recomputed values (USD/yr unless noted):

| Quantity | Recomputed | n |
|---|---:|---:|
| Total EAL `EAL_VALT` | 153,754,543,988.947768540594542 | 3,232 |
| Buildings `EAL_VALB` | 108,220,110,646.063856951936033 (70.3850%) | 3,232 |
| Population equivalence `EAL_VALPE` | 40,715,281,701.814208283864910 (26.4807%) | 3,232 |
| Agriculture `EAL_VALA` | 4,819,151,628.793499406728986 (3.1343%) | 3,232 |
| Fatality equivalents `EAL_VALP` | 2,971.918371805788321 /yr | 3,232 |
| Component sum B+PE+A | 153,754,543,976.671564642529929 | — |
| Total − components (source residual) | **+12.276203898064613** | — |
| Inland flood `IFLD_EALT` | 65,272,047,117.421976347953618 (42.4521% of total) | 3,232 |
| Coastal flood `CFLD_EALT` | 993,435,874.089056566922264 (0.6461%) | 588 |
| **Combined flood** | **66,265,482,991.511032914875882 (43.09822739045316%)** | 3,232 |
| Combined flood, buildings | 63,883,726,714.189677700143867 (96.40573618451333% of flood) | — |
| Combined flood, pop. equivalence | 1,950,862,545.629998834073977 (2.94401015062384%) | — |
| Combined flood, agriculture (inland only; no `CFLD_EALA` column) | 430,893,724.352612435851988 (0.65025365378807%) | — |
| Combined flood, fatality equivalents | 142.398725994013676 /yr | — |
| Median county flood share (all 3,232) | 42.07690477632976% (middle pair 42.07384879703417 / 42.07996075562536) | 3,232 |
| Counties with flood share ≥50% / ≥25% | 1,101 / 2,596 | — |
| Median county EAL per capita | $563.60085406916205/yr; population-weighted $459.35093097897042/yr | 3,232 |
| Sum of 18 hazard EAL totals − `EAL_VALT` total | +0.000000417595913 (exact-decimal identity up to source rounding) | — |
| Scored-only (3,144) total EAL / combined flood | 150,079,209,149.951584734262714 / 65,929,980,628.106735429276722 (secondary universe) | 3,144 |

Per-hazard national EAL (each over its own published counties):

| Hazard | EAL USD/yr | n EAL | n score | Share of total |
|---|---:|---:|---:|---:|
| IFLD | 65,272,047,117.421976347953618 | 3,232 | 3,144 | 42.4521% |
| ERQK | 26,480,618,152.151167989820432 | 3,232 | 3,144 | 17.2227% |
| HRCN | 14,200,292,594.263978910246682 | 2,485 | 2,397 | 9.2357% |
| TRND | 11,546,535,379.516842731678202 | 3,225 | 3,144 | 7.5097% |
| CWAV | 9,878,061,176.051291758905516 | 3,232 | 3,144 | 6.4246% |
| HWAV | 7,125,365,075.241327667902807 | 3,202 | 3,114 | 4.6342% |
| WFIR | 3,894,485,335.412795143396324 | 3,144 | 3,144 | 2.5329% |
| HAIL | 3,202,409,653.517348825417023 | 3,225 | 3,144 | 2.0828% |
| SWND | 3,180,653,607.008851786350092 | 3,225 | 3,144 | 2.0687% |
| DRGT | 2,678,231,827.063817504277696 | 3,225 | 3,144 | 1.7419% |
| LTNG | 1,619,246,531.410815466089300 | 3,222 | 3,144 | 1.0531% |
| TSUN | 1,104,826,858.679603034036063 | 119 | 65 | 0.7186% |
| ISTM | 1,002,154,138.527720567773293 | 3,001 | 3,001 | 0.6518% |
| CFLD | 993,435,874.089056566922264 | 588 | 500 | 0.6461% |
| WNTW | 552,014,344.451830687613344 | 3,230 | 3,142 | 0.3590% |
| LNDS | 544,394,263.637853845367096 | 3,222 | 3,144 | 0.3541% |
| AVLN | 419,500,062.974381337980434 | 684 | 684 | 0.2728% |
| VLCN | 60,271,997.527108786460269 | 360 | 307 | 0.0392% |

## 3. Suffolk County, NY (FIPS 36103) — PASS (one wording FAIL, see verdict)

| Quantity | Recomputed exact |
|---|---:|
| Population / building value / agriculture value / area | 1,524,969 / $391,888,251,724 / $290,439,444 / 2,397.211163490000217 sq mi |
| `RISK_VALUE` | $285,975,683.300392329692841/yr |
| `RISK_SCORE` (national percentile, scored universe) | 97.328244274809165 — "Relatively High", rank 85 of 3,144; NY rank 6 of 62 |
| `EAL_SCORE` / rating / state percentile | 97.926980198019791 / Relatively High / 96.774193548387103 |
| Total EAL | $320,508,679.070619404315948/yr — rank 68 of 3,232; NY rank 3 of 62; $210.17389800751320 per capita |
| Buildings | $277,471,031.846606135368347 (86.57208055993686%) |
| Population equivalence | $40,298,959.064701624214649 (12.57343769334319%); 2.941529848386295 fatality equiv./yr |
| Agriculture | $2,738,687.803581023588777 (0.85448163573055%) |
| Total − (B+PE+A) source residual | +$0.355730621144175 |
| SOVI / RESL / CRF | 21.62849873 (Relatively Low) / 94.052162849872772 (Very High) / 0.892255661 |
| Inland flood EAL | **$193,341,418.621928274631500/yr** (60.32330206550454% of own EAL; score 98.314249363867688, Relatively High; EAL rank 40 of 3,232; building-only part $191,609,716.5408006 → $192M at 3 s.f.) |
| Coastal flood EAL | $25,320,023.427422162145376/yr (7.89994938696910%; score 98.6, Very High; EAL rank 4 of 588; score rank 8 of 500) |
| Combined flood EAL | $218,661,442.049350436776876/yr (68.22325145247364% of own EAL; rank 33 of 3,232, and 33 of 3,144 scored-only) |
| Hazards with EAL / sum of hazard EAL | 15 of 18 / $320,508,679.070619324059066 (total − hazard sum = $0.000000080256882) |
| Top-3 hazards (IFLD+HRCN+CFLD) share | 81.55230256265481% |

Suffolk hazard profile (score / rating / EAL USD/yr / share of own EAL / EAL rank of published n):
IFLD 98.314249363867688 Relatively High 193,341,418.621928274631500 60.3233% 40/3,232;
HRCN 96.829370045890698 Relatively High 42,720,765.645889401435852 13.3291% 74/2,485;
CFLD 98.6 Very High 25,320,023.427422162145376 7.8999% 4/588;
ERQK 95.896946564885496 Relatively Moderate 21,168,736.404094427824020 6.6047% 123/3,232;
CWAV 95.292620865139952 Relatively High 13,840,559.819150501862168 4.3183% 133/3,232;
HWAV 94.669235709698143 Relatively Moderate 6,734,394.465224433690310 2.1012% 135/3,202;
SWND 97.709923664122130 Relatively High 5,756,253.460978367365897 1.7960% 61/3,225;
TRND 74.745547073791357 Relatively Moderate 3,593,602.948824623133987 1.1212% 641/3,225;
LTNG 97.455470737913487 Very High 3,134,307.393486856948584 0.9779% 59/3,222;
ISTM 96.501166277907373 Very High 2,393,312.343970288056880 0.7467% 64/3,001;
WNTW 98.822406110757470 Very High 2,020,649.667782598640770 0.6305% 31/3,230;
WFIR 73.377862595419856 Relatively Low 264,838.879718109616078 0.0826% 734/3,144;
HAIL 36.863867684478372 Relatively Low 185,947.827658104768489 0.0580% 1,757/3,225;
LNDS 84.573791348600508 Relatively Low 33,182.362188404404151 0.0104% 500/3,222;
DRGT 14.917302798982188 Very Low 685.802302769535004 0.0002% 2,666/3,225;
AVLN Not Applicable, no score/EAL; TSUN Insufficient Data, no score/EAL;
VLCN Not Applicable, no score/EAL.

## 4. The 88 no-score territory records — PASS

| Check | Recomputed |
|---|---:|
| Count with blank `RISK_SCORE` = `RISK_RATNG` "Insufficient Data" | 88 (Puerto Rico 78, American Samoa 3, Northern Mariana Islands 3, Virgin Islands 3, Guam 1) |
| `SOVI_SCORE` / `RESL_SCORE` present | 0 / 0 of 88 |
| `EAL_SCORE` present | 88 of 88 |
| `EAL_VALT` present and > 0 | 88 of 88; sum $3,675,334,838.996183806331828/yr = 2.39039103732790% of national EAL |
| `IFLD_EALT` present | 88 of 88; sum $332,059,064.565529740131750/yr |
| `CFLD_EALT` present (rating "Insufficient Data", EAL published) | 88 of 88; sum $3,443,298.838767745467410/yr |
| Combined flood, 88 | $335,502,363.404297485599160/yr = 0.50630033655271% of national combined flood; flood > 0 for 88 of 88 |
| Population, 88 | 3,617,734 |
| Largest EAL among the 88 | San Juan, PR $434,520,246.289688229560852/yr |
| Coastal accounting identity | 588 published = 500 scored + 88 territory; 2,644 Not Applicable; 588 + 2,644 = 3,232 ✓ |

So the claim "88 territory counties have no risk score but do have EAL
(including flood EAL)" is exactly correct, and including them in national
flood/EAL totals while excluding them from score percentiles is the
consistent treatment used by every comparator.

## 5. `data/processed/counties.json` — PASS (full-file, not sample)

Every record was compared cell-by-cell against the CSV: identity
(county/state/abbr), population, building value, area, overall
(riskScore, riskRating, ealTotal, ealBuildings, ealAgriculture,
ealPopulationEquiv, ealPopulationPersons, ealScore, soviScore, soviRating,
reslScore, reslRating) and, for all 18 hazards, score, rating, eal,
ealBuildings, ealAgriculture, ealPopulationEquiv, ealPopulationPersons
(~462,000 cells).

- **Mismatches beyond documented rounding: 0.**
- Rounding actually applied: money to whole dollars (max |diff| $0.4999999998),
  fatality equivalents to 6 dp (max |diff| 5.0e-7), area to 2 dp
  (max |diff| 0.00499836), scores float64 (max |diff| 7e-15), population and
  building value exact, nulls exactly where the CSV is blank (including all
  88 `riskScore: null` with non-null positive `ealTotal`).
- Aggregates re-summed from counties.json vs exact CSV: total EAL
  $153,754,543,988 (diff −$0.947768540594542, whole-dollar rounding);
  buildings $108,220,110,631 (diff −$15.063856951936033); combined flood
  $66,265,482,996 (diff +$4.488967085124118); 88-record EAL sum
  $3,675,334,839 (diff +$0.003816193668172). All are pure rounding
  accumulation, correctly signed and bounded by 0.5 × n.
- Suffolk record: riskScore 97.32824427480917 (diff −5e-15), ealTotal
  320,508,679 (diff +$0.070619404315948), ifld.eal 193,341,419
  (diff −$0.378071725368500), cfld.eal 25,320,023 (diff +$0.427422162145376).

## 6. `analysis/*.json` — PASS (all five)

Raw/audit values differ from exact recomputation only by float64
representation; publishable values are correct roundings (percentiles/shares
0.1, money/population 3 s.f.). Largest absolute differences found:

| File | Checked | Largest money diff | Notes |
|---|---|---:|---|
| `suffolk.json` | rows/scored 3,232/3,144; Suffolk core, flood focus, all 18 hazard rows (EAL, score, rating, denominators, national ranks) | national flood +$0.000002914875882; Suffolk hazard EAL max 4.63e-9 | risk score diff −5e-15; top-3 share, hazard-sum and split residuals reproduce (split residual stored 0.35573065280914307 vs exact 0.355730621144175, diff −3.17e-8) |
| `top_rankings.json` | rows/scored/insufficient 3,232/3,144/88; national EAL, inland, coastal, combined, share, median flood share, Suffolk case study | national EAL +$0.000018540594542 | publishable: $154B total, $66.3B flood, 43.1%, median 42.1%, Suffolk 97.3 / $193M / $25.3M / $219M — all correct roundings |
| `eal_decomposition.json` | composite national/Suffolk components, all 18 per-hazard national + Suffolk EAL totals and n, flood family | national EAL +$0.000018540594542; combined flood +$0.000008914875882 | stored reconciliation residual 12.27618408203125 vs exact 12.276203898064613 (diff −0.000019815968533, float) |
| `normalization.json` | counts, insufficient-by-state (78/3/3/3/1), national EAL/components/population, Suffolk block, flood share block | national EAL +$0.000018540594542; combined flood +$0.000008914875882 | Suffolk flood $218,661,442.04935044 (diff −3.22e-9), rank 33, SOVI/RESL exact to float |
| `sensitivity.json` | rows/scored/insufficient, national totals incl. territory-88 flood and scored-only universes, Suffolk ranks-by-view | scored EAL +$0.000014734262714; combined flood +$0.000008914875882 | territory-88 flood stored 335,502,363.4042975 (diff −1.44e-8); Suffolk risk 97.32824427480915 (diff +1.5e-14), flood rank 33/3,232, inland 40, coastal 4/588 |

## Conclusion

PASS. 3,232 records × 465 columns, 18 hazards, 3,144 scored + 88
no-score-but-EAL territory records, national EAL
$153,754,543,988.95/yr, combined flood $66,265,482,991.51/yr (43.1%),
Suffolk risk percentile 97.328244274809165 (97.3, rank 85/3,144), Suffolk
inland/coastal/combined flood EAL $193,341,418.62 / $25,320,023.43 /
$218,661,442.05 per year (combined rank 33/3,232) all reproduce exactly
from the CSV and agree with `counties.json` (full-file, 0 mismatches beyond
rounding) and all five `analysis/*.json` files (float-level diffs only,
largest $0.0000185). The only correction required anywhere is verbal:
never cite Suffolk inland-flood EAL as ~$192M — that is the building-only
component; the total is $193M at 3 s.f. No file change is required.
