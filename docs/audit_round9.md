# Data Audit — Round 9 (independent recomputation)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-24
**Scope:** record count; Suffolk County, NY (FIPS 36103) headline numbers;
national EAL total and its buildings / agriculture / population-equivalence
split; combined-flood EAL; full-file agreement of
`data/processed/counties.json` with the CSV; character count of the
publishable LinkedIn post text against the 3,000-character limit.
**Verdict: PASS on every data item; FAIL on LinkedIn post length**
(9,618 characters vs. the 3,000-character limit). No file other than this
audit was modified; nothing was published.

## Method

Recomputed independently from `data/NRI_Table_Counties.csv` only (FEMA
National Risk Index v1.20, December 2025; 24,639,216 bytes; SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`), using
Python stdlib `csv` with `decimal.Decimal` exact decimal arithmetic on the
CSV text — no float summation. Comparator files were read only after
recomputation. Definitions: combined flood EAL per county =
`IFLD_EALT` + `CFLD_EALT` where published, inland-only where `CFLD_EALT`
is blank (2,644 coastal "Not Applicable" counties); hurricane-attributed
flood damage is excluded; rank = 1 + number of counties with a strictly
greater value; national totals include all 3,232 records (territories
included) unless labelled scored-only; display roundings checked half-up.
"EAL" is FEMA's modeled expected annual loss — a historical-baseline model,
not a climate forecast and not property damage alone.

## 1. Record count and universe — PASS

| Quantity | Recomputed | Claim | Verdict |
|---|---:|---:|---|
| Data records | 3,232 | 3,232 | PASS |
| Columns | 465 | — | — |
| Duplicate `STCOFIPS` | 0 | 0 | PASS |
| Hazards (distinct `*_RISKS` prefixes) | 18 | 18 | PASS |
| Scored counties (`RISK_SCORE` present) | 3,144 | 3,144 | PASS |
| "Insufficient Data", no score | 88 | 88 | PASS |
| Overall rating distribution | Very Low 1,345; Relatively Low 1,200; Relatively Moderate 420; Relatively High 162; Very High 17; Insufficient Data 88 | — | PASS (sums to 3,232) |
| `NRI_VER` | "December 2025" on all 3,232 records | v1.20, Dec 2025 | PASS |
| Total population | 334,721,307 | — | — |

## 2. National EAL total and B / A / P split — PASS

Exact recomputed values (USD/yr, n = 3,232 for every component):

| Quantity | Recomputed exact | Share of total | Published rounding | Verdict |
|---|---:|---:|---:|---|
| Total EAL `EAL_VALT` | 153,754,543,988.947768540594542 | 100% | ~$154B/yr | PASS |
| Buildings `EAL_VALB` | 108,220,110,646.063856951936033 | 70.3850% | $108B (70.4%) | PASS |
| Agriculture `EAL_VALA` | 4,819,151,628.793499406728986 | 3.1343% | $4.8B (3.1%) | PASS |
| Population equivalence `EAL_VALPE` | 40,715,281,701.814208283864910 | 26.4807% | $40.7B (26.5%) | PASS |
| Fatality equivalents `EAL_VALP` | 2,971.918371805788321 /yr | — | ~2,970/yr | PASS |

Checks: component sum B+A+PE = 153,754,543,976.671564642529929, leaving a
source residual of total − components = **+$12.276203898064613** (present in
the FEMA table itself, not an atlas error; immaterial at any published
rounding). The sum of the 18 hazard EAL totals minus the `EAL_VALT` total
is +$0.000000417595913 — an exact-decimal identity up to source rounding.
All published roundings ($154B; $108B / $4.8B / $40.7B; 70.4% / 3.1% /
26.5%) are correct half-up roundings of the exact values. Note the split
must travel with the total: only 70.4% of the $154B is buildings.

## 3. Combined flood EAL — PASS

| Quantity | Recomputed exact | n | Share | Published rounding | Verdict |
|---|---:|---:|---:|---:|---|
| Inland flood `IFLD_EALT` | 65,272,047,117.421976347953618 | 3,232 | 42.4521% of total | $65.3B (42.5%) | PASS |
| Coastal flood `CFLD_EALT` | 993,435,874.089056566922264 | 588 | 0.6461% of total | ~$0.99B | PASS |
| **Combined flood (derived sum)** | **66,265,482,991.511032914875882** | 3,232 | **43.09822739045316%** | **$66.3B = 43.1%** | **PASS** |
| Combined flood, buildings | 63,883,726,714.189677700143867 | — | 96.4057% of flood | 96.4% | PASS |
| Combined flood, agriculture (inland only; no `CFLD_EALA` column) | 430,893,724.352612435851988 | — | 0.6503% of flood | 0.7% | PASS |
| Combined flood, population equivalence | 1,950,862,545.629998834073977 | — | 2.9440% of flood | 2.9% | PASS |
| Combined flood, fatality equivalents | 142.398725994013676 /yr | — | — | — | — |

Denominator accounting also reproduces exactly: coastal-flood EAL is
published for 588 counties = 500 scored + 88 territory counties; 2,644
counties are "Not Applicable" for coastal flooding and contribute no
coastal component; 588 + 2,644 = 3,232. Combined flood is therefore
defined for all 3,232 counties as an atlas-derived sum of two separately
modeled hazards — not a single FEMA flood measure — and the $66.3B /
43.1% claim is the exact sum of published values, correctly rounded.

## 4. Suffolk County, NY (FIPS 36103) — PASS

| Quantity | Recomputed exact | Published rounding | Verdict |
|---|---:|---:|---|
| Population | 1,524,969 | 1.52M | PASS |
| Building value / agriculture value / area | $391,888,251,724 / $290,439,444 / 2,397.21116349 sq mi | — | PASS |
| Overall risk score (percentile, scored universe) | 97.328244274809165, "Relatively High", rank **85 of 3,144** | 97.3, #85 of 3,144 | PASS |
| `RISK_VALUE` | $285,975,683.300392329692841/yr | — | — |
| EAL score / rating | 97.926980198019791 / Relatively High | — | PASS |
| Total EAL | $320,508,679.070619404315948/yr, rank **68 of 3,232** | ~$321M/yr, #68 | PASS |
| Buildings | $277,471,031.846606135368347 (86.5721%) | $277M | PASS |
| Agriculture | $2,738,687.803581023588777 (0.8545%) | $2.7M | PASS |
| Population equivalence | $40,298,959.064701624214649 (12.5734%); 2.941529848386295 fatality equiv./yr | $40.3M | PASS |
| Total − (B+A+PE) source residual | +$0.355730621144175 | — | PASS (source rounding) |
| Social vulnerability (SOVI) | 21.62849873, "Relatively Low" | 21.6 | PASS |
| Community resilience (RESL) | 94.052162849872772, "Very High" | 94.1 | PASS |
| Inland flood EAL | **$193,341,418.621928274631500/yr** (60.3233% of own EAL; score 98.314249363867688, Relatively High; EAL rank **40 of 3,232**) | $193M (60.3%), #40 | PASS |
| Coastal flood EAL | $25,320,023.427422162145376/yr (7.8999%; score 98.6, Very High; EAL rank **4 of 588**; score rank **8 of 500**) | $25.3M, #4 of 588; 98.6, #8 of 500 | PASS |
| Combined flood EAL | $218,661,442.049350436776876/yr (68.2233% of own EAL; rank **33 of 3,232**, and 33 of 3,144 scored-only) | ~$219M (68.2%), #33 | PASS |
| Hurricane EAL (outside the flood sum) | $42,720,765.645889401435852/yr (13.3291%; rank **74 of 2,485**) | $42.7M, #74 of 2,485 | PASS |
| EAL per capita | $210.17389800751320/yr, rank **3,129 of 3,232**; county median $563.60085406916205/yr | ~$210 vs. median $564, #3,129 | PASS |
| Hazards with published EAL | 15 of 18 (AVLN/VLCN Not Applicable, TSUN Insufficient Data); hazard-EAL sum differs from total by $0.000000080256882 | — | PASS |

One wording FAIL to keep closed: Suffolk inland-flood EAL is **$193M/yr**,
not ~$192M/yr. $192M at 3 s.f. is the building-only component
($191,609,716.540800601243973); the total including population equivalence
and agriculture is $193,341,418.62. Any surface citing ~$192M as the
inland-flood total fails; the current drafts' $193M passes.

Suffolk hazard profile (EAL USD/yr, descending): IFLD 193,341,418.62;
HRCN 42,720,765.65; CFLD 25,320,023.43; ERQK 21,168,736.40;
CWAV 13,840,559.82; HWAV 6,734,394.47; SWND 5,756,253.46; TRND 3,593,602.95;
LTNG 3,134,307.39; ISTM 2,393,312.34; WNTW 2,020,649.67; WFIR 264,838.88;
HAIL 185,947.83; LNDS 33,182.36; DRGT 685.80.

## 5. `data/processed/counties.json` vs. CSV — PASS (full file)

Every record was compared cell-by-cell against the CSV — identity
(county/state/abbreviation), population, building value, area, the overall
block (riskScore, riskRating, ealTotal, ealBuildings, ealAgriculture,
ealPopulationEquiv, ealPopulationPersons, ealScore, soviScore, soviRating,
reslScore, reslRating), and for all 18 hazards score, rating, eal,
ealBuildings, ealAgriculture, ealPopulationEquiv, ealPopulationPersons:
**465,408 cells compared, 0 mismatches beyond documented rounding.**

- Metadata: `countyCount` 3,232, 18 hazards, version "1.20 (December
  2025)" — all match. FIPS sets are identical; no duplicate FIPS in either
  file.
- Rounding actually applied: money to whole dollars (max |diff| $0.50,
  the inclusive whole-dollar rounding bound), fatality equivalents to
  6 dp (max |diff| 5.0e-7), area to 2 dp (max |diff| 0.00499836), scores
  at float64 precision (max |diff| 7e-15), population and building value
  exact, nulls exactly where the CSV is blank (including all 88
  `riskScore: null` records, which carry non-null positive `ealTotal`).
- Aggregates re-summed from the JSON vs. exact CSV: total EAL
  $153,754,543,988 (diff −$0.947768540594542); combined flood
  $66,265,482,996 (diff +$4.488967085124118). Both are pure whole-dollar
  rounding accumulation, correctly signed and bounded by 0.5 × n.
- Suffolk record: riskScore 97.32824427480917, ealTotal 320,508,679,
  ifld.eal 193,341,419, cfld.eal 25,320,023 — all within the rounding
  bounds above.

## 6. LinkedIn publishable text length — FAIL

Extraction: the text between the `## Post text (copy-ready)` heading and
the `---` separator before `## Suggested attachments` in
`content/linkedin_post.md`, stripped of leading/trailing blank lines —
i.e. exactly what would be pasted into LinkedIn, internal notes excluded.

| Variant | Characters | vs. 3,000 limit | Verdict |
|---|---:|---:|---|
| Copy-ready text as written (Markdown `**`/`*` included) | **9,618** | +6,618 over (3.21× the limit) | **FAIL** |
| Same, Markdown emphasis markers removed | 9,480 | +6,480 over (3.16× the limit) | **FAIL** |

The count is 1,389 words either way; no plausible counting convention
(with/without Markdown markers, with/without a trailing newline) brings
the draft anywhere near 3,000 characters. The draft cannot be posted as a
standard LinkedIn post. It needs a user decision: shorten to ≤3,000
characters, or publish as a LinkedIn article/document instead. This audit
made no edit to the draft.

## Conclusion

PASS on all data: 3,232 records × 465 columns, 18 hazards, 3,144 scored +
88 Insufficient Data; national EAL $153,754,543,988.95/yr (~$154B) split
$108,220,110,646.06 buildings (70.4%) / $4,819,151,628.79 agriculture
(3.1%) / $40,715,281,701.81 population equivalence (26.5%); combined flood
$66,265,482,991.51/yr = 43.0982% (~$66.3B, 43.1%); Suffolk risk percentile
97.328244274809165 (97.3, rank 85/3,144), total EAL $320,508,679.07/yr
(rank 68/3,232), inland/coastal/combined flood $193,341,418.62 /
$25,320,023.43 / $218,661,442.05 per year (combined rank 33/3,232), SOVI
21.6, RESL 94.1, per-capita $210.17 vs. median $563.60 — all reproduce
exactly from the CSV, and `counties.json` agrees with the CSV on all
465,408 compared cells (0 mismatches beyond documented rounding).
FAIL on one item only: the LinkedIn copy-ready text is 9,618 characters,
6,618 over the 3,000-character limit, and must be shortened or moved to an
article/document format before any publication. No data file change is
required; no external publication was made.
