# QA Report — U.S. Climate & Flood Risk Atlas

Date: 2026-12-23 · Suite: `tests/test_atlas.py` (Python stdlib `unittest`, no dependencies)
Run: `python3 tests/test_atlas.py -v` from the project root (works from any cwd).

## Result

**11 tests ran: 10 passed, 1 skipped, 0 failures** (3.3 s).

| Area | Status | Notes |
|---|---|---|
| Raw counties CSV (`data/NRI_Table_Counties.csv`) | ✅ Pass | 3,232 rows; `STCOFIPS` unique, all 5-digit (318 keep a leading zero — never parse FIPS as int); all 23 required overall columns present; no negative or blank `EAL_VALT`; 168,236 percentile/score cells (overall + per-hazard `_RISKS`/`_EALS`/`_ALR_NPCTL`) all within 0–100 where populated |
| Hazard info (`data/NRI_HazardInfo.csv`) | ✅ Pass | Exactly 18 hazards, unique prefixes: AVLN, CFLD, CWAV, DRGT, ERQK, HAIL, HWAV, HRCN, ISTM, IFLD, LNDS, LTNG, SWND, TRND, TSUN, VLCN, WFIR, WNTW; every hazard has `_EALT`/`_RISKS`/`_RISKR` columns in the county CSV |
| Suffolk County case study (36103) | ✅ Pass | Exact values below, inside asserted ranges |
| `data/processed/counties.json` | ✅ Pass | Present at run time: 3,232 records, unique FIPS, Suffolk record sane (`overall.riskScore` 97.33, `ealTotal` 320,508,679), 18 hazard keys per record (lowercase prefixes) |
| `maps/counties-10m.json` | ✅ Pass (per spec) ⚠️ see defect | Valid TopoJSON, `objects.counties` present with 3,231 geometries, Suffolk `36103` included — but geometry↔data join is imperfect, see Defects |
| `app/index.html` | ⏭️ Skipped | Absent at run time (UI agent still working). Test skips with a clear message; when present it asserts: no "lorem" placeholder, references `counties.json` and `counties-10m.json`, contains the `36103` Suffolk hook. **Re-run the suite once the UI lands.** |

## Suffolk County, NY (36103) — exact values from raw CSV

- `RISK_SCORE` = **97.32824427480917** (≈ 97.3rd percentile; `RISK_SPCTL` identical), `RISK_RATNG` = "Relatively High"
- `IFLD_EALT` (inland flooding expected annual loss) = **$193,341,418.62** (≈ $193M)
- `IFLD_RISKS` = 98.31424936386769, `IFLD_RISKR` = "Relatively High"
- `EAL_VALT` (all-hazard EAL) = $320,508,679.07; `EAL_SCORE` = 97.93
- `SOVI_SCORE` = 21.63 ("Relatively Low"); `RESL_SCORE` = 94.05 ("Very High")
- Population 1,524,969; building value $391,888,251,724
- Ranks among counties with a score: **#85** by overall risk score, **#40** by inland-flood EAL (top is Los Angeles 06037 at ~$2.81B)

These match the brief (97.3 percentile, ~$193M inland-flood EAL) and the processed `counties.json` record.

## Defects / mismatches found (reported, not fixed — other agents' files)

1. **TopoJSON ↔ CSV join mismatch (maps).** `counties-10m.json` has 3,231 geometries vs 3,232 CSV rows, and the sets differ by more than the count:
   - 11 CSV counties have **no geometry**: Chugach AK `02063`, Copper River AK `02066`, and Connecticut's 9 planning regions `09110`–`09190` (Capitol, Greater Bridgeport, Lower Connecticut River Valley, Naugatuck Valley, Northeastern Connecticut, Northwest Hills, South Central Connecticut, Southeastern Connecticut, Western Connecticut).
   - 10 geometries have **no CSV data**: old Valdez-Cordova AK `02261`, Connecticut's 8 legacy counties `09001`–`09015`, and `69085`.
   - Net effect if joined naively on FIPS: Connecticut and parts of Alaska render blank/grey and 10 shapes show no data. Needs a FIPS crosswalk (CT planning regions, AK split) or a geometry source matching NRI v1.20 county definitions. The current test only asserts Suffolk's presence (per spec); add a strict join-coverage test once the crosswalk decision is made.

## Data anomalies noticed (raw NRI v1.20, December 2025)

- **88 counties have "Insufficient Data" overall rating** and blank `RISK_SCORE`/`SOVI_SCORE`/`RESL_SCORE`: Puerto Rico 78, American Samoa 3, Northern Mariana Islands 3, U.S. Virgin Islands 3, Guam 1. UI must render these as "no data", not zero. (They still carry an `EAL_VALT`.)
- **No zero-EAL counties**: minimum `EAL_VALT` is $58,036.69 (Loving County, TX `48301`); maximum $7,601,846,373.16 (Los Angeles, CA `06037`) — a ~131,000× spread, so EAL color scales need log/quantile breaks, not linear.
- Overall rating distribution: Very Low 1,345 · Relatively Low 1,200 · Relatively Moderate 420 · Relatively High 162 · Very High 17 · Insufficient Data 88.
- **"Not Applicable" hazards are the norm, not an exception**: tsunami NA in 2,805 counties, volcanic 2,872, coastal flooding 2,644, avalanche 2,548, hurricane 747, ice storm 231. Per-hazard blank `*_EALT` mirrors this (e.g. TSUN blank in 3,113, VLCN 2,872). Hazard views must distinguish NA / Insufficient Data / No Rating from a true zero.
- **"No Rating" pockets**: drought 384 counties, hurricane 167, cold wave 67, coastal flooding 64, heat wave 52 — these have EAL values but no risk rating.
- Heat wave is the only hazard with more "Insufficient Data" (118) than the 88 baseline; volcanic has fewer (53).
- Inland flooding: 4 counties have `IFLD_EALT` exactly 0; 88 insufficient-data; rating split Very High 26 / Relatively High 186.
- Coverage: 56 state/territory codes (50 states + DC, PR, GU, AS, MP, VI); `NRI_VER` = "December 2025" on all 3,232 rows.

## Recommended next QA steps

1. Re-run the full suite after `app/index.html` lands; the skipped UI test must turn green (no lorem, both data references, `36103` hook).
2. Add a strict geometry↔data join test (every CSV FIPS has a geometry or an explicit crosswalk entry; no orphan geometries) once the maps agent resolves the CT/AK mismatch above.
3. Cross-validate `counties.json` numerically against the CSV for a random sample (not just Suffolk): risk score, EAL, and each hazard's EAL/rating within rounding tolerance; verify null handling for the 88 insufficient-data counties and NA hazards (null, not 0).
4. Browser-level checks: page loads with no console errors, map renders all states incl. AK/HI/PR insets, Suffolk panel shows 97.3 / $193M, hazard switcher covers all 18 hazards, NA counties render as "Not applicable".
5. Accessibility/responsive pass: keyboard-focusable county search, colorblind-safe check of the navy/teal ramp, mobile layout.
6. Content guardrail check before any publishing: no placeholder text, no images of people (maps/data/abstract only, per project rule), English copy proofread, FEMA NRI v1.20 attribution present.
