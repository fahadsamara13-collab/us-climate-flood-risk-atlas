# QA Report — Round 2 (tightened suite)

Date: 2026-12-23 · Suite: `tests/test_atlas.py` (stdlib `unittest`, no deps)
Run: `python3 tests/test_atlas.py -v` from project root (any cwd works).
Scope: red-team #13–#16 items that belong to QA (#15, #16), plus the
round-1 report's recommended next steps #1–#3. Only `tests/test_atlas.py`
and this report were touched.

## Result

**16 tests ran: 16 passed, 0 failed, 0 skipped** (5.3 s), twice in a row.
The UI test **ran and passed** both times (it skipped in round 1 because
`app/index.html` did not exist yet). Note: another agent was actively
editing `app/index.html` during these runs — the file grew from 46,223 →
52,375 → 54,897 bytes across the session — and the UI assertions passed
on both runs, so no transient-failure re-run was needed beyond the
confirming second run. Missing artifacts now **fail loudly** instead of
skipping: all three processed artifacts (`counties.json`,
`counties-10m.json`, `app/index.html`) are required deliverables.

## What changed vs round 1 (11 tests: 10 pass, 1 skip)

### 1. Suffolk assertions pinned to exact values (red-team #15)
The old ranges (risk 96–98.5, IFLD EAL $180–210M) are gone. Now asserted
exactly against the raw CSV, and the rounded processed values against
`counties.json`:

- `RISK_SCORE` = 97.328244274809165 (Δ ≤ 1e-9), rating "Relatively High",
  **rank #85 of 3,144 scored counties**, no tie at that value
- `IFLD_EALT` = $193,341,418.62 → $193,341,419, **rank #40**, no tie
- `EAL_VALT` = $320,508,679.07 → $320,508,679
- `IFLD_RISKS` = 98.314249363867688, population 1,524,969
- Processed: `riskScore` 97.33, `ealTotal` 320508679, `ifld.eal` 193341419
- New: scored/insufficient split pinned — 3,144 scored, 88 Insufficient
  Data, and blank `RISK_SCORE` ⟺ Insufficient Data rating, exactly.

### 2. Cross-validation: `counties.json` vs raw CSV (deterministic sample)
41 counties: every 97th row of the CSV (no RNG — same sample every run)
+ Suffolk 36103 + top-5 EAL counties (pinned: 06037 Los Angeles, 17031
Cook, 06065 Riverside, 48201 Harris, 04013 Maricopa) + first
Insufficient Data county in CSV order (60010 Eastern, AS; the sample
also lands on 72117 in Puerto Rico via the every-97th stride).

Per county, checked against the CSV: county/state names, population
(exact), `riskScore`/`ealScore`/`soviScore`/`reslScore` (±0.005, half the
2-decimal rounding unit), `ealTotal` (±$0.50, whole-dollar rounding),
`riskRating` (exact string), and for all 18 hazards: rating (exact),
score (±0.005), EAL (±$0.50). **CSV blank ⟺ JSON null** is enforced for
every numeric field — a blank turned into 0 fails, and so does a value
turned into null. All 41 counties passed every field.
(An ad-hoc full-population sweep during development also found zero
mismatches across all 3,232 counties; the committed test keeps the
deterministic sample per spec, plus the full-population null checks
below.)

### 3. Null handling, full population
- All **88 Insufficient Data** counties: `riskScore` and
  `riskPercentile` are JSON `null` (not 0), rating is "Insufficient
  Data", and `ealTotal` is still a real positive number.
- All **11,849 Not Applicable hazard cells** (county × hazard): both
  `score` and `eal` are `null`, never 0. ✅

### 4. Geometry join coverage pinned exactly
`maps/counties-10m.json`: 3,231 geometries, unique ids, Suffolk present,
**3,221 matched** to CSV rows. The known gaps are now asserted as exact
sets — any change (a crosswalk fix *or* new breakage) fails with a diff
until the pinned lists in the test are consciously updated:

- 11 unmapped CSV FIPS: `02063` Chugach AK, `02066` Copper River AK,
  CT planning regions `09110, 09120, 09130, 09140, 09150, 09160, 09170,
  09180, 09190`
- 10 orphan geometries: `02261` Valdez-Cordova AK, legacy CT counties
  `09001, 09003, 09005, 09007, 09009, 09011, 09013, 09015`, and `69085`

This defect itself is unchanged from round 1 (maps agent's crosswalk
decision still pending) — it is now regression-proofed, not fixed.

### 5. Duplicate-FIPS and score-range checks on processed output (red-team #16)
- `counties.json`: 3,232 records, all FIPS 5-digit strings, **no
  duplicates**, FIPS set identical to the CSV set.
- Every overall score (`riskScore`, `riskPercentile`, `ealScore`,
  `soviScore`, `reslScore`) and all **58,176 hazard cells** (3,232 × 18):
  score ∈ [0, 100] or null; EAL ≥ 0 or null. Null `riskScore` count is
  exactly 88.
- Top-of-scale tie check: exactly **4 counties ≥ 99.9** (06065: 99.90,
  48201: 99.94, 17031: 99.97, 06037 Los Angeles: 100.0) — any "most at
  risk" display must handle that cluster, not imply a unique #1 gap.
- Geometry ids: no duplicates.

## Still open (not QA's files / next steps)

1. **CT/AK geometry crosswalk** (defect above): when fixed, update
   `KNOWN_UNMAPPED_CSV_FIPS` / `KNOWN_ORPHAN_GEOMETRY_FIPS` in
   `tests/test_atlas.py` — the test will fail first, by design.
2. **Browser-level checks** still not covered by this stdlib suite:
   console errors, map render incl. AK/HI/PR, Suffolk panel values,
   18-hazard switcher, NA rendering. Needs a browser pass.
3. **Red-team #13/#14** (chart titles "all 3,232 counties", `money()`
   rounding rule) live in `scripts/make_charts.py` — not verified here.
4. Accessibility/contrast (red-team #17) and content guardrails
   (no people imagery, FEMA attribution) remain pre-publish checks.
