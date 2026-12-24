# County Geometry — `counties-10m.json`

Geometry layer for the **U.S. Climate & Flood Risk Atlas** choropleth, joinable to
FEMA National Risk Index (NRI) county rows by 5-digit county FIPS (`STCOFIPS`).

## Source

| Item | Detail |
|---|---|
| File | `maps/counties-10m.json` (TopoJSON, unprojected lon/lat, quantized + simplified) |
| Downloaded from | https://cdn.jsdelivr.net/npm/us-atlas@3/counties-10m.json |
| Package | `us-atlas` v3.0.1 (Mike Bostock / topojson), https://github.com/topojson/us-atlas |
| Upstream data | U.S. Census Bureau cartographic boundary shapefiles, **2017 edition** (GENZ2017, 1:10m) — https://www.census.gov/geographies/mapping-files/time-series/geo/carto-boundary-file.html |
| Retrieved | 2026-12-23 |
| Size | 842,143 bytes (~823 KiB) |
| SHA-256 | `145aaf5d1433352a6a1d8e86b5f149c7c653f9171baf14aaf75ee66575def1b0` |

## License / attribution

- `us-atlas` package license: **ISC** (per its `package.json`).
- Underlying Census Bureau cartographic boundaries are U.S. federal government
  works, effectively public domain; attribution is still expected good practice.
- Suggested map credit line:
  > Boundaries: U.S. Census Bureau cartographic boundary files (2017), via us-atlas TopoJSON. Risk data: FEMA National Risk Index.

## Validation results (checked 2026-12-23)

- Valid JSON, `type: "Topology"`, with quantization `transform` and
  `bbox: [-179.147, -14.553, 179.778, 71.353]`.
- Topology objects present: **`counties`, `states`, `nation`** (all `GeometryCollection`).
  - `counties`: **3,231** geometries
  - `states`: **56** geometries (50 states + DC + PR, GU, VI, AS, MP); ids are 2-digit state FIPS strings, `properties.name` present
  - `nation`: 1 geometry
- County ids: all 3,231 are **unique, zero-padded 5-character digit strings**
  (e.g. `"04015"` Mohave, `"22105"` Tangipahoa, `"16063"` Lincoln) — direct string
  join against NRI `STCOFIPS` with no reformatting. First two digits = state FIPS.
  `properties.name` holds the county name (no state name — take it from NRI).
- Case-study check: **`36103` (Suffolk County, NY) is present** as a `MultiPolygon`
  with `properties.name = "Suffolk"`, matching the NRI row (`RISK_SCORE`
  percentile 97.3, rank #85 of 3,144 scored). Colour by `RISK_SCORE` only:
  `RISK_SPCTL` is quarantined (it duplicates the national score in v1.20 —
  see `docs/methodology.md` §4) and must never be used as a fill field.
- Geometry state/territory prefixes cover all 50 states + DC (11) + AS (60),
  GU (66), MP (69), PR (72), VI (78).

## Join coverage vs. NRI (`data/NRI_Table_Counties.csv`, 3,232 rows)

| | Count |
|---|---|
| NRI counties with matching geometry | **3,221 / 3,232 (99.7%)** |
| NRI rows with no geometry | 11 |
| Geometries with no NRI row | 10 |

The mismatches are entirely explained by boundary-vintage differences
(geometry = 2017; NRI uses current county-equivalents):

**NRI rows without geometry (11)**
- Connecticut planning regions (9): `09110` Capitol, `09120` Greater Bridgeport,
  `09130` Lower Connecticut River Valley, `09140` Naugatuck Valley, `09150`
  Northeastern Connecticut, `09160` Northwest Hills, `09170` South Central
  Connecticut, `09180` Southeastern Connecticut, `09190` Western Connecticut.
  Connecticut replaced its 8 historic counties with 9 planning regions as
  county-equivalents (Census, 2022+); NRI follows the new scheme.
- Alaska (2): `02063` Chugach Census Area and `02066` Copper River Census Area,
  created by the 2019 split of Valdez-Cordova Census Area.

**Geometries without an NRI row (10)**
- Connecticut historic counties (8): `09001` Fairfield, `09003` Hartford,
  `09005` Litchfield, `09007` Middlesex, `09009` New Haven, `09011` New London,
  `09013` Tolland, `09015` Windham.
- Alaska (1): `02261` Valdez-Cordova (pre-split).
- Northern Mariana Islands (1): `69085` Northern Islands (NRI covers only
  `69100`, `69110`, `69120` in MP).

**Fully matched, notably:** Puerto Rico — all 78 municipios match; Hawaii — all
5 counties match (`15001`–`15009`); Guam `66010`, U.S. Virgin Islands
`78010/78020/78030`, American Samoa `60010/60020/60050` all match.

### Join caveats / recommended handling

1. **Do not fabricate values** for the 10 unmatched polygons (e.g. do not split a
   CT planning-region value across historic counties, or copy Valdez-Cordova).
   The implemented handling (app and hero maps) is stronger: the 9 superseded
   polygons and orphan `69085` are dropped entirely (see Patch section below).
2. ~~The 11 unmatched NRI rows will not appear on the map~~ — **superseded
   2026-12-23**: the GENZ2024 patch below supplies geometry for all 11, and
   both the app and the hero maps merge it, so all 3,232 NRI counties are
   drawn (3,144 scored + 88 Insufficient Data territory counties). No
   "not shown on map" flag is needed or used.
3. ~~Patch in current Census boundaries in a later iteration~~ — **done
   2026-12-23** (patch below). A full rebuild from GENZ2024 remains the clean
   long-term option, which would also retire the patch file.
4. Join key is a **string**: keep `STCOFIPS` zero-padded (`"01001"`, not `1001`)
   in every processed dataset the frontend consumes.
5. `properties.name` is county name only and repeats across states
   (e.g. many "Washington" counties) — always label via the joined NRI row.

## How the frontend loads it (implemented in `app/index.html`, verified 2026-12-23)

This file is **unprojected** (lon/lat), so the app projects at render time:
`topojson-client@3.1.0` converts TopoJSON → GeoJSON, the GENZ2024 patch
(`maps/missing_counties.geojson`) is merged in, the 9 superseded polygons
plus orphan `69085` are dropped, and `geoAlbersUsaTerritories` (from
**`d3-composite-projections@2.0.0`** — `d3-geo-projection@4.0.0` does *not*
export it; the app checks for the function and shows a disclosed fallback
message if it is unavailable) provides CONUS + Alaska/Hawaii/Puerto
Rico/territory insets. Result: 3,232 geometries drawn = 3,144 scored + 88
Insufficient Data territory counties (hatched). The static hero maps
(`scripts/make_hero_maps.py`) apply the same merge/drop rules and likewise
draw 3,232 of 3,232, with AK/HI/PR/VI/GU/MP/AS insets and the 88 hatched on
the risk-score map. (Drawing all 3,232 matches the combined-flood
convention: combined flood EAL is defined for all 3,232 records — Suffolk
#33 of 3,232 — because the 88 territory counties' flood EAL is published;
they lack `SOVI_SCORE`/`RESL_SCORE`/`RISK_SCORE` only, so they are hatched
on risk-score maps, coloured by published EAL on flood-EAL maps, and
flagged for extra caution. The 2,644 coastal "Not Applicable" counties are
inland-only, labelled as such; see `docs/methodology.md` §6.)

```js
// Sketch of the implemented join (see app/index.html for the real code).
// Data: data/processed/counties.json, keyed by zero-padded STCOFIPS string.
const byFips = new Map(payload.counties.map(d => [String(d.fips).padStart(5, "0"), d]));
// Fill by overall.riskScore (FEMA RISK_SCORE, national percentile among the
// 3,144 scored counties). NEVER colour by RISK_SPCTL — that field is
// quarantined (docs/methodology.md §4). riskScore === null (the 88
// Insufficient Data territory counties) renders as the hatched no-data
// pattern, never as zero/low risk.
const row = byFips.get(feature.id);
const fillValue = row?.overall.riskScore ?? null; // null (Insufficient Data) → hatch, never 0
const rating = row?.overall.riskRating ?? "Insufficient Data"; // rating word travels with the score
```

Notes for the frontend:

- **Territories:** plain `d3.geoAlbersUsa()` only frames CONUS + AK + HI;
  Puerto Rico and the island territories project outside/null and will not be
  visible. The app therefore uses `geoAlbersUsaTerritories` from
  `d3-composite-projections@2.0.0` (adds PR/VI/GU/AS/MP insets), with a
  disclosed on-page fallback message if that projection fails to load —
  territories are never silently dropped.
- Draw order: county fills → state border mesh (thin, lighter) → nation outline.
  County stroke should be very light/none at national zoom for a clean choropleth.
- 823 KiB TopoJSON is fine to ship as a static asset; serve gzip/brotli if the
  host supports it. No need to convert to GeoJSON at build time (that would be
  several MB) — `topojson-client` conversion in the browser is fast.
- The pre-projected sibling file `counties-albers-10m.json` exists upstream if a
  fixed 975×610 Albers layout is ever wanted, but the unprojected file kept
  here is more flexible (responsive sizing, zoom, territory insets).

## Patch: `missing_counties.geojson` (added 2026-12-23, closes red-team fatal #7)

Authoritative geometry for all **11 NRI counties missing from
`counties-10m.json`** was obtained and built — no fallback plan needed.

| Item | Detail |
|---|---|
| File | `maps/missing_counties.geojson` (GeoJSON `FeatureCollection`, unprojected lon/lat) |
| Source | U.S. Census Bureau cartographic boundary file **`cb_2024_us_county_5m`** (GENZ2024, 1:5,000,000) |
| Source URL | https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_5m.zip |
| Source zip SHA-256 | `a867f8734059b45d1d54a0ba56189dd7e73c42eb451418fa56de44c35232614b` |
| Retrieved | 2026-12-23 |
| Size | 46,106 bytes; 11 features; 1,964 vertices total |
| Patch SHA-256 | `483f5a42945f0a3d52dcbcda6bc426cddad1ee80520ec8f28c54e649bd0a01c7` |
| CRS / processing | EPSG:4269 (NAD83) as published; no reprojection, no extra simplification beyond Census 1:5m cartographic generalization; coordinates rounded to 5 decimal places (~1 m) and consecutive duplicates removed. The 1:20m file (`cb_2024_us_county_20m.zip`) was rejected as too coarse for Connecticut (only 18–34 vertices per planning region vs. 60–190 at 1:5m). |
| License | Census Bureau federal government work (public domain); attribution expected. Update the credit line to "...cartographic boundary files (2017 base; 2024 for CT planning regions and AK Chugach/Copper River), via us-atlas TopoJSON + Census GENZ2024." |

Features (feature `id` and `properties.FIPS`/`GEOID` = zero-padded 5-digit
FIPS joining NRI `STCOFIPS`; properties also carry `NAME`, `NAMELSAD`,
`STATEFP`, `STUSPS`, `STATE_NAME`, `LSAD`, `ALAND`, `AWATER`):

- Alaska: `02063` Chugach Census Area (MultiPolygon, 8 parts incl. coastal
  islands), `02066` Copper River Census Area.
- Connecticut planning regions: `09110` Capitol, `09120` Greater Bridgeport,
  `09130` Lower Connecticut River Valley, `09140` Naugatuck Valley, `09150`
  Northeastern Connecticut, `09160` Northwest Hills, `09170` South Central
  Connecticut, `09180` Southeastern Connecticut, `09190` Western Connecticut
  (all `NAMELSAD` = "… Planning Region", `LSAD = PL`).

Verification (2026-12-23, re-parsed from the written file): valid JSON
`FeatureCollection`, 11/11 features, every geometry valid (Shapely
`is_valid`) before and after coordinate rounding, names match the NRI
`COUNTY` + `COUNTYTYPE` values exactly. **Existing + patch now cover
3,232 / 3,232 NRI counties (100%)**, up from 3,221 / 3,232. Cross-check: the
full GENZ2024 1:5m county file has 3,235 records and contains every NRI
county; its only non-NRI records are `60030` Rose Island (AS), `60040`
Swains Island (AS), and `69085` Northern Islands (MP) — i.e. NRI simply
does not score those three, confirming the orphan list above.

### Integration rules (frontend must follow)

1. **Drop the 9 superseded geometries** from `counties-10m.json` when drawing
   the patch, or they overlap/double-draw the same land: historic CT
   counties `09001, 09003, 09005, 09007, 09009, 09011, 09013, 09015` and
   `02261` Valdez-Cordova. After dropping: 3,233 drawn geometries =
   3,221 previously matched + 11 patch + `69085`.
2. `69085` Northern Islands (MP) still has no NRI row: exclude it from the
   choropleth or render neutral "no data" — never fabricate a value. (If
   excluded, drawn = exactly the 3,232 NRI counties.)
3. This supersedes join caveats 2–3 above, and integration is **done**
   (verified 2026-12-23): the frontend (`app/index.html`) merges the patch,
   drops the superseded polygons and orphan `69085`, and draws all 3,232
   NRI counties; the hero maps do the same. There is no "not shown on map"
   flag anywhere. Boundary-vintage mixing (2017 base vs. 2024 patch) is
   acceptable at national scale but should be credited (see credit line
   above); a full rebuild from GENZ2024 remains the clean long-term option,
   which would also retire this patch file.

## Territories-projection decision (2026-12-23)

**Decision (implemented in `app/index.html`): use `geoAlbersUsaTerritories`
from `d3-composite-projections@2.0.0`** (verified: `d3-geo-projection@4.0.0`
does not export it), **not plain `d3.geoAlbersUsa()`**. Rationale: plain
`geoAlbersUsa` frames only CONUS +
AK + HI, silently dropping Puerto Rico (all 78 municipios have NRI data),
Guam (`66010`), U.S. Virgin Islands (`78010/78020/78030`), American Samoa
(`60010/60020/60050`), and the Northern Mariana Islands
(`69100/69110/69120`) — exactly the 88 Insufficient Data territory counties
(PR 78 + AS 3 + MP 3 + VI 3 + GU 1; verified against the county table),
~2.7% of the dataset, including an entire state-equivalent. They have no
composite score, but dropping them would hide that fact.
`geoAlbersUsaTerritories` adds PR/VI/GU/AS/MP insets in the same composite
style, so all 3,232 records are drawn (3,144 scored + 88 hatched
Insufficient Data) and the coverage claim is visually true. The patch
counties are
unaffected (CT in CONUS frame, Chugach/Copper River in the AK inset).
Conditions: (a) verify at the chosen aspect ratio that territory insets do
not collide with the legend/tooltip and remain hoverable (they are small —
consider a minimum hit-area or a territory zoom/list fallback); (b) label
the insets (PR, GU, VI, AS, MP) so placement is not mistaken for geography;
(c) apply the `69085` no-data rule above inside the MP inset. Fallback if
the dependency is rejected: plain `geoAlbersUsa` **plus** a dedicated Puerto
Rico inset and an explicit on-map note that GU/VI/AS/MP are in tables only —
never silently drop them.

## Attribution

Boundaries: U.S. Census Bureau cartographic boundary files (2017 base; 2024
for Connecticut planning regions and Alaska Chugach/Copper River), via
us-atlas TopoJSON + Census GENZ2024. Risk data: FEMA National Risk Index
v1.20 (December 2025).

This product uses the Federal Emergency Management Agency's National Risk
Index dataset API or downloadable datasets but is not endorsed by FEMA. The
Federal Government or FEMA cannot vouch for the data or analyses derived from
these data after the data have been retrieved from the Agency's website(s).
