# Data Audit — Round 13 (independent recomputation)

**Project:** U.S. Climate & Flood Risk Atlas
**Audited:** 2026-12-24
**Verdict: PASS on all data checks; one minor documentation-label FAIL**
(README status line, §6 — no data figure affected). All three SHA-256 hashes
match the values stated in `STATUS.md` / `README.md`; every headline figure
below was recomputed directly from the raw `data/NRI_Table_Counties.csv`;
a deterministic 89-county / 12,905-cell sample of
`data/processed/counties.json` matches the CSV with 0 differences beyond
documented rounding; and all five `analysis/*.json` files are consistent
with the CSV on every field checked. This file is the audit's only output;
no other project file was modified, no data was regenerated, and nothing
was published externally.

## Method

Independent Python 3 standard-library script (`csv`, `json`, `hashlib`,
`random`, `statistics`), written for this audit; figures were recomputed
from the CSV before comparison with any project claim. Rank = 1 + number of
counties with a strictly greater value (ties share the better rank).
Combined flood EAL per county = `IFLD_EALT` + `CFLD_EALT` where published,
inland-only where `CFLD_EALT` is blank (2,644 coastal "Not Applicable"
counties) — the project's single estimand-A convention. National totals
include all 3,232 records (territories included) unless an `n` is stated.
Per-resident EAL = `EAL_VALT / POPULATION`; the median over n = 3,232 is
the mean of the 1,616th and 1,617th ordered values.

Source CSV: 3,232 data rows × 465 columns, 24,639,216 bytes, 0 duplicate
`STCOFIPS`.

## 1. File hashes vs STATUS.md / README.md — PASS

| File | Stated SHA-256 (source) | Actual SHA-256 | Size (bytes) | Verdict |
|---|---|---|---:|---|
| `data/NRI_Table_Counties.csv` | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` (README data-source table) | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` | 24,639,216 | PASS |
| `app/index.html` | `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` (STATUS round 12; README status block) | `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` | 89,949 | PASS |
| `data/processed/counties.json` | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` (STATUS round 12; README status block) | `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` | 11,378,192 | PASS |

Note: `STATUS.md` also contains a different app hash
(`ea374f6b…732e`) inside its historical "Round 7" section; it is labelled
as that round's frozen build, not the current one, so it is not a
discrepancy. No other 64-hex hash claims appear in STATUS/README.

## 2. Record counts and coverage — PASS

| Check | Claimed | Recomputed from CSV | Verdict |
|---|---:|---:|---|
| CSV data records | 3,232 | 3,232 (0 duplicate `STCOFIPS`) | PASS |
| Scored (`RISK_SCORE` present) | 3,144 | 3,144 | PASS |
| "Insufficient Data" (`RISK_RATNG`, blank `RISK_SCORE`) | 88 | 88; exact overlap with blank-score set; 3,144 + 88 = 3,232 | PASS |
| Hazards (`*_RISKS` prefixes) | 18 | 18: AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HRCN, HWAV, IFLD, ISTM, LNDS, LTNG, SWND, TRND, TSUN, VLCN, WFIR, WNTW | PASS |
| Coastal EAL published / scored / territory / Not Applicable | 588 / 500 / 88 / 2,644 | 588 / 500 / 88 / 2,644 (588 + 2,644 = 3,232) | PASS |

- The 88 insufficient-data records are exactly the territory counties:
  PR 78, AS 3, MP 3, VI 3, GU 1. They have published EAL but no composite
  risk score.
- Overall rating distribution: Very Low 1,345; Relatively Low 1,200;
  Relatively Moderate 420; Relatively High 162; Very High 17;
  Insufficient Data 88 (sum 3,232). The "17 Very High" headline reproduces.
- `counties.json` structure agrees: `metadata.countyCount` 3,232, version
  "1.20 (December 2025)", 18 metadata hazards, 3,232 county records,
  0 duplicate FIPS, FIPS set identical to the CSV, 88 `riskScore: null`,
  88 rated "Insufficient Data".

## 3. Suffolk County, NY (FIPS 36103), recomputed from CSV — PASS

Population 1,524,969; building value $391,888,251,724; area 2,397.21 sq mi.

| Quantity | Exact recomputed | Rank / share | Claimed headline | Verdict |
|---|---:|---:|---|---|
| Overall risk score (`RISK_SCORE`), "Relatively High" | 97.32824427480917 | #85 of 3,144 scored | 97.3, #85/3,144 | PASS |
| Total EAL (`EAL_VALT`) | $320,508,679.07/yr | #68 of 3,232 | ~$321M/yr, #68/3,232 | PASS |
| Inland flood EAL (`IFLD_EALT`) | $193,341,418.62/yr | #40 of 3,232; 60.3233% of total | ~$193M/yr, #40, 60.3% | PASS |
| Coastal flood EAL (`CFLD_EALT`) | $25,320,023.43/yr | EAL #4 of 588 published | $25.3M, #4/588 | PASS |
| Coastal flood score (`CFLD_RISKS`), "Very High" | 98.6 | #8 of 500 scored | 98.6, #8/500 | PASS |
| Combined flood EAL (inland + coastal) | $218,661,442.05/yr | #33 of 3,232; 68.2233% of total | ~$219M/yr, #33/3,232, 68.2% | PASS |
| Social vulnerability (`SOVI_SCORE`), "Relatively Low" | 21.62849873 | — | 21.6 | PASS |
| Community resilience (`RESL_SCORE`), "Very High" | 94.05216284987277 | — | 94.1 (94.052 → 94.1 at 1 dp) | PASS |
| EAL per resident | $210.173898/yr | #3,129 of 3,232 | $210/yr vs $564 median | PASS |

Rounding caution (unchanged from round 12): Suffolk inland-flood EAL is
$193,341,418.62/yr, which rounds to **$193M**, not $192M. The audited
project headline (~$193M) is correct; any text stating ~$192M for this
figure would be wrong at whole-million rounding.

## 4. National headline numbers, recomputed from CSV — PASS

| Quantity | Exact recomputed (n) | Share of national total | Claimed headline | Verdict |
|---|---:|---:|---|---|
| Total EAL (`EAL_VALT`) | $153,754,543,988.95/yr (3,232) | 100% | ~$154B/yr | PASS |
| Inland flooding (`IFLD_EALT`) | $65,272,047,117.42/yr (3,232) | 42.4521% | ~$65.3B/yr, 42.5% | PASS |
| Coastal flooding (`CFLD_EALT`) | $993,435,874.09/yr (588 published) | 0.6461% | ~$0.99B/yr | PASS |
| Combined flood (inland + coastal where published) | $66,265,482,991.51/yr (3,232) | 43.0982% | $66.3B/yr = 43.1% | PASS |
| Median county EAL per resident | $563.600854/yr (3,232; middle values $563.551110, $563.650599) | — | $564/yr | PASS |
| Total population | 334,721,307 (3,232) | — | — | PASS |

Suffolk's $210.17/resident is correctly well below the $563.60 median.

## 5. `counties.json` vs CSV, sampled cells — PASS

Deterministic sample of **89 counties**: 80 drawn with `random.seed(13)`
from the 3,232 CSV rows, plus 9 forced records — Suffolk 36103, the first
insufficient-data county of each territory (PR 72001, VI 78010, GU 66010,
MP 69100, AS 60010), the maximum total-EAL county 06037, the
minimum-population county 48301, and the last CSV row 09190 (no overlap
with the random draw).

Per county, **145 cells** were compared: FIPS, county, state, state
abbreviation, population, building value, area, the 12 overall fields
(risk score/rating, EAL total/buildings/agriculture/population-equivalence/
population-persons, EAL score, SOVI score/rating, RESL score/rating), and
for all 18 hazards score, rating, EAL, EAL buildings, EAL agriculture,
EAL population equivalence and EAL population persons (null expected where
the CSV cell is blank or the component column does not exist, e.g. drought
buildings/population).

- **12,905 cells compared (89 × 145); diff count = 0** beyond documented
  rounding (money ≤ $0.50 whole-dollar bound, area ≤ 0.005 at 2 dp,
  fatality-equivalents ≤ 5.0e-7 at 6 dp, scores exact at float64).
- Observed max |diff| in sample: money $0.50000 (bound inclusive),
  area 0.004936, fatality-equivalents 5.0e-7, scores 0.0, population and
  building value exact (max diff 0), strings and nulls exact (including
  territory `riskScore: null` and coastal `eal: null` where the CSV is
  blank).

## 6. `analysis/*.json` vs CSV — PASS (one README label FAIL, non-data)

Each file was checked against values recomputed from the CSV in §§2–4
(raw/audit sections compared at float tolerance; counts and ranks exact):

| File | Fields checked | Result | Verdict |
|---|---|---|---|
| `analysis/suffolk.json` | Audit-raw risk score + rank #85, total/inland/coastal/combined EAL, national combined flood, SOVI, RESL, per-resident EAL, median per-resident; all 18 hazard EAL values vs Suffolk CSV row | All exact (diff 0.0 on key fields; 18/18 hazards match) | PASS |
| `analysis/top_rankings.json` | Metadata counts (3,232 / 3,144 / 88 / 18); Suffolk total EAL; combined-flood national total and 43.0982% share; all 18 national per-hazard EAL sums and published-county denominators | All match (18/18 hazards) | PASS |
| `analysis/normalization.json` | Metadata counts; national total EAL; median per-resident $563.600854; Suffolk per-resident, absolute rank #68, combined-flood rank #33; national flood total and share 0.430982 | All match (flood total differs by $0.0000076, float summation order) | PASS |
| `analysis/eal_decomposition.json` | Meta (3,232 rows, 18 hazards); national and Suffolk composite EAL; flood-family combined total; all 18 per-hazard national EAL sums | All match (18/18 hazards; combined differs by $0.0000076) | PASS |
| `analysis/sensitivity.json` | Metadata counts and embedded `source_sha256` (= CSV hash in §1); national total, combined flood and share; Suffolk SOVI/RESL; 7 Suffolk views recomputed (composite #85/3,144, EAL #68/3,232, per-capita #3,129/3,232, combined flood #33/3,232, inland #40/3,232, coastal #4/588, buildings-only #51/3,232) with denominators and values | All match (combined differs by $0.0000076; composite value by 1.4e-14) | PASS |

The only FAIL found anywhere in this audit is not a data value: the README
status block reads "The internal Red Team round 11 review
(`review/red_team_round12.md`)" — the round number in prose (11) disagrees
with the cited file and with the same paragraph's "round-12 verdict
supersedes earlier rounds". **FAIL (minor, documentation label only)**;
no figure, hash, or data file is affected. Suggested fix (not applied —
this audit modifies nothing): change "round 11 review" to "round 12
review" in `README.md`.

## Conclusion

PASS on every data check: all three hashes match STATUS/README exactly
(CSV `f6640493…ab50`, app `3dee013b…c841`, counties.json `6df20208…4720`);
3,232 records = 3,144 scored + 88 territory Insufficient Data; 18 hazards;
Suffolk 97.3 (#85/3,144), total EAL ~$321M (#68/3,232), inland flood
~$193M (#40), coastal $25.3M (EAL #4/588, score 98.6 #8/500), combined
flood ~$219M (#33/3,232), SOVI 21.6, RESL 94.1, $210/resident vs $564
median; national ~$154B/yr with combined flood $66.3B = 43.1%; 0 diffs in
the 12,905-cell `counties.json` sample; and all five `analysis/*.json`
files consistent with the CSV. The single discrepancy is the minor README
"round 11 review" label (§6). No correction to any audited figure is
required.
