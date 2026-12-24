# QA Report — Round 3 (RISK_SPCTL purge, EAL components, geometry patch)

Date: 2026-12-23 · Suite: `tests/test_atlas.py` (stdlib `unittest`, no deps)
Run: `python3 tests/test_atlas.py -v` from project root (any cwd works).
Scope: red-team round-2 acceptance conditions #2 (RISK_SPCTL eliminated),
#3 (EAL component split shipped in `counties.json`), #5 (`fillna(0)` /
"$0"-for-NA removed), plus geometry-patch and analysis-JSON headline
cross-checks. Only `tests/test_atlas.py` and this report were touched.

## Result

**33 tests ran: 33 passed, 0 failed, 0 skipped** (~14–22 s), confirmed on
two consecutive full runs.

Honest timeline: when this round started, the parallel rebuild had **not**
landed — `counties.json` still carried `riskPercentile` and no component
fields, and `scripts/make_charts.py` still had `fillna(0)`, `RISK_SPCTL`,
and the `"$0"` NA label. The new tests were coded to the round-3 schema
anyway and failed exactly there (first full run: 29 pass / 3 fail / 1
skip). During the session the parallel agents landed the rebuild
(`counties.json` regenerated with components, no `riskPercentile`), the
app/hero-map purge, the `make_charts.py` rewrite, and
`analysis/sensitivity.json`; the suite then went green without any test
being weakened. One guard was *refined*, not weakened: the `$0` check now
bans NA-label logic while allowing the documented axis-origin `"$0"` and
explicit "not $0" / "never counted as $0" explanatory text in the fixed
`make_charts.py`.

## What is now asserted (17 new tests; 16 round-2 tests kept, 2 updated)

### 1. No `riskPercentile` anywhere; `riskScore` == CSV `RISK_SCORE`
- Recursive key scan of the whole `counties.json` payload: zero
  `riskPercentile` keys.
- Full population (all 3,232): JSON `overall.riskScore` equals CSV
  `RISK_SCORE` within 2-dp rounding (±0.005); blank ⟺ null (88 nulls).
- Old round-2 assertions that expected `riskPercentile` were inverted to
  assert its absence.

### 2. EAL component fields (overall + per hazard)
Schema: `ealBuildings` / `ealAgriculture` / `ealPopulationEquiv`
(whole dollars) and `ealPopulationPersons` (6 dp), on `overall` and on
every one of the 18 hazard objects.
- Existence on all 3,232 × 19 objects.
- Full-population cross-validation vs CSV (`EAL_VALB/VALA/VALPE/VALP`,
  `<PREFIX>_EALB/EALA/EALPE/EALP`): **245,632 cells checked, 73,395 null**,
  zero mismatches. CSV blank **or column absent** (component not modeled
  for that hazard — e.g. no `CFLD_EALA`; drought models agriculture only)
  ⟺ JSON `null`, never 0.
- Component sums: non-null dollar components sum to the EAL total in
  **49,085 cells** (overall + hazards with a total). Tolerance is the
  county's own raw CSV residual + $2 rounding slack, capped at $15 —
  FEMA's raw components are not perfectly additive (max raw residual
  $10.06, TRND in FIPS 48085; worst JSON |total − sum| observed $11.00,
  same county). Persons are correctly excluded from the dollar sum.
- Null semantics: all **11,849 Not Applicable** hazard cells and all
  **474 Insufficient-Data cells with blank CSV EAL** have `eal` + all
  four components `null`. **Nuance, deliberate:** 1,203
  Insufficient-Data hazard cells *do* carry a real CSV EAL (mostly the 88
  territory counties); the test asserts those values are kept, not nulled
  or zeroed — nulling them would fabricate. "Null for NA/Insufficient"
  therefore means null wherever the source is blank.

### 3. Suffolk exact values incl. components
Overall: riskScore 97.33, ealTotal $320,508,679, buildings $277,471,032,
agriculture $2,738,688, population-equiv $40,298,959, persons 2.94153.
Inland flood: $193,341,419 = $191,609,717 + $26,364 + $1,705,338,
0.124477 persons. Coastal: $25,320,023 = $24,737,192 + null agriculture
(not modeled) + $582,831, 0.042542 persons. Heat wave: $6,734,394 with
$6,714,430 population-equivalence (the ~99.7% case red team flagged).
Avalanche/Volcanic (NA) and Tsunami (Insufficient, blank): eal and all
components null. CSV-side exact values are pinned too, so JSON and CSV
pins cannot drift together.

### 4. Geometry patch
`maps/missing_counties.geojson`: exactly 11 features, FIPS set identical
to the 11 NRI counties missing from base geometry (9 CT planning regions
+ AK 02063/02066), every FIPS joins to an NRI row, Polygon/MultiPolygon
with in-range lon/lat. Base − 9 superseded (historic CT
09001–09015 odd + 02261 Valdez-Cordova) + patch = **3,232/3,232** NRI
counties; only drawn non-NRI geometry is 69085. Superseded list asserted
present in both the patch file's `metadata` and `maps/geometry_notes.md`.

### 5. Grep guards
- No `riskPercentile` in `app/index.html`, `scripts/*.py`, or
  `analysis/*.py`.
- No `RISK_SPCTL` use in `app/index.html` or `scripts/*.py` (a line may
  mention it only as an explicit quarantine/do-not-use note).
  Quarantine mentions in `docs/` and `review/` remain allowed — they
  document the anomaly.
- No `fillna(0)` in any `scripts/*.py`.
- No `"$0"` NA-label logic in `scripts/make_charts.py` (see refinement
  note above); app must not map `null` to `"$0"` (`"$0"` for a real
  numeric zero in the money formatter is fine).

### 6. Analysis-JSON headlines recomputed from the raw CSV
- `normalization.json`: national EAL $153,754,543,989, median EAL/capita
  $563.60, counties-for-50% = 155, Gini 0.7190, Suffolk $210.17/capita
  rank #3,129 / absolute #68, inland $65.27B + coastal-applicable $0.99B,
  scored-only sensitivity median $551.45.
- `eal_decomposition.json`: national components (buildings/agriculture/
  population-equiv/persons 2,971.9/yr) vs CSV sums, $13.7M/person rate,
  Suffolk components, IFLD/CFLD national totals, co-occurrence headline
  (845 counties with ≥2 hazards ≥25% of EAL) recomputed county by
  county. Also pinned: `flood_family.national_ifld_plus_cfld`
  ($28.24B) is the **both-observed subset (n=588)**, not national flood
  EAL ($66.27B) — the test recomputes it as the subset so the label
  cannot be misread silently.
- `sensitivity.json` (landed mid-session; schema now pinned): metadata
  counts, component-residual $10.06, VSL median $13.7M, Suffolk values/
  ranks across views, flood rank under both denominator conventions
  recomputed — **#33 of 3,144** FEMA-consistent vs **#21 of 588**
  complete-case — coastal EAL #4/588, coastal score #8/500, inland EAL
  #40/3,232. If the file disappears, the test skips with a stated
  reason rather than passing silently.

## Remaining gaps (not covered by this suite)

1. **Browser/visual QA** still absent: app rendering of the component
   split, geometry-patch integration and territory insets in the live
   app, hatched NA rendering, mobile. Grep guards prove strings are
   gone, not that pixels are right. Chart PNGs are likewise not
   pixel-checked (regenerated charts should be eyeballed once).
2. **`analysis/*.py` RISK_SPCTL mentions are not grep-guarded** (only
   `riskPercentile` is): `compute_rankings.py` and
   `suffolk_case_study.py` still reference `RISK_SPCTL` (2 lines each at
   last check — anomaly documentation vs. load-bearing use needs the
   methodology agent's call; red-team acceptance #2 says eliminated
   from every pipeline).
3. **Content/docs surfaces** (`content/*.md`, `README.md`, `docs/*.md`)
   have no automated claim checks — percentile definitions, denominators,
   component splits, and exact FEMA attribution there are still
   human/red-team verified only.
4. **Sensitivity schema** is pinned only at headline level; per-view
   medians/thresholds beyond Suffolk are not recomputed.
5. Accessibility/contrast (red-team #17) and tie-note rendering remain
   manual checks.
