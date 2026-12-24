# APPROVED FOR PUBLISHING — owner approved 2026-12-24, not yet published

# GitHub Repo Description & Release Notes Draft — U.S. Climate & Flood Risk Atlas

> **Status:** Approved for publishing 2026-12-24. Repo `us-climate-flood-risk-atlas`, description Option A, public, release v1.0.0. Licence: MIT code + CC BY 4.0 content/charts (`LICENSE`, `LICENSE-CONTENT.md`). Raw FEMA CSV not committed (`.gitignore`); link the FEMA source page.
> **Account context:** Existing signed-in GitHub account `fahadsamara13-collab` (per prior project decision — do not create a new account).
> **Visual rule:** Maps and data graphics only (dark navy/teal). No images of people in README, social preview, or release assets.
> **Data source for every figure below:** FEMA National Risk Index, December 2025 release (`data/NRI_Table_Counties.csv`), recomputed directly from the county table.

---

## Repository name (chosen: option 1)

1. `us-climate-flood-risk-atlas` (recommended — matches project title)
2. `climate-flood-risk-atlas`
3. `fema-nri-flood-risk-atlas`

## Repository description (chosen: Option A)

**Option A (recommended):**
> GIS atlas of flood and natural-hazard risk for 3,144 scored counties (of 3,232), on FEMA National Risk Index v1.20 (18 hazards; historical baseline, not a climate forecast), with a Suffolk County, NY county-level screening case study (not neighbourhood flood risk; tract-level analysis needed). Inland flooding: ~$65.3B/yr EAL (42.5% of total).

**Option B:**
> County-level natural-hazard & flood risk atlas for the United States using FEMA National Risk Index data (historical baseline, not a climate forecast) — 18 hazards, expected annual loss, social vulnerability, and community resilience, plus a Suffolk County, NY case study.

**Topics/tags:** `gis` `fema` `national-risk-index` `flood-risk` `climate-risk` `geospatial` `choropleth` `data-visualization` `resilience` `open-data`

---

## README outline (draft structure)

1. **Title + hero map** — national risk-percentile choropleth (`assets/charts/national_risk_percentile_map.png`, exists, 3200×1920; alternative `national_flood_eal_map.png`, exists; maps/data only, navy/teal).
2. **Overview** — what the atlas is; third portfolio project after Holtsville café site-suitability and EV-charging suitability.
3. **Key findings** — the verified figures from the release notes below.
4. **Data** — FEMA National Risk Index v1.20, December 2025; `NRI_Table_Counties.csv` (3,232 counties in dataset, 3,144 with overall risk score, 88 "Insufficient Data"; 465 fields, 18 hazards, per-hazard denominators); data dictionary and hazard-info files; exact FEMA attribution/non-endorsement wording (below); note on redistribution per FEMA terms — link to the FEMA source page (https://www.fema.gov/about/openfema/data-sets/national-risk-index-data) rather than re-hosting if terms require.
5. **Methods** — recomputation approach, percentile definition (relative rank among scored counties, not probability), EAL components (buildings + agriculture + population equivalence at $13.7M per fatality-equivalent, ten injuries = one), author's normalization/concentration and EAL-decomposition analyses, sensitivity analysis (robust vs. fragile claims under alternative ranking/normalization/composition choices — summary in release notes below), hazard decomposition with denominators, Suffolk county-level screening case study (county averages cannot locate neighbourhood flood risk; that would need tract-level analysis), historical-baseline framing. Full methodology in `docs/methodology.md` in the repository.
6. **Repository structure** — `data/`, `analysis/`, `app/`, `assets/charts/`, `content/`, `docs/`, `maps/`, `scripts/`, `tests/`.
7. **How to run / reproduce** — from the repository root (Python 3; the dataset build, rankings, Suffolk case study, and tests use the standard library only, the remaining analysis/chart scripts use the pinned packages in `requirements.txt`):

   ```bash
   pip install -r requirements.txt
   python3 scripts/build_county_dataset.py    # data/processed/counties.json
   python3 analysis/compute_rankings.py       # analysis/national_findings.md + top_rankings.json
   python3 analysis/suffolk_case_study.py     # analysis/suffolk_case_study.md + suffolk.json
   python3 analysis/normalization_analysis.py # normalization findings
   python3 analysis/eal_decomposition.py      # EAL decomposition findings
   python3 analysis/sensitivity_analysis.py   # sensitivity findings + sensitivity.json
   python3 scripts/make_charts.py             # assets/charts/*.png
   python3 scripts/make_hero_maps.py          # hero maps in assets/charts/
   python3 tests/test_atlas.py                # validation test suite
   python3 -m http.server 8000                # then open http://localhost:8000/app/
   ```

   HTTP serving is required so the static app can load the processed data files; no build step or API key is needed.
8. **Limitations** — historical baseline not a climate forecast; modeled long-run averages; mixed hazard record periods and possible double-counting across overlapping hazards; county aggregation (no neighborhood-level claims); 88 "Insufficient Data" counties; varying hazard denominators; absolute EAL is exposure-driven (show per-capita alongside).
9. **Attribution** — exact FEMA attribution/non-endorsement wording below.
10. **Author** — Rana Haddad.

---

## Release notes draft — v1.0.0

### U.S. Climate & Flood Risk Atlas — v1.0.0

First public release of an interactive GIS atlas mapping natural-hazard and flood risk for the **3,144 scored counties of the 3,232 U.S. counties and county-equivalents** in the **FEMA National Risk Index v1.20 (December 2025)** (88 territory counties are "Insufficient Data" with no overall score). The National Risk Index is a **historical-baseline model, not a climate forecast**.

#### Highlights

- **18 hazards, one atlas:** avalanche, coastal flooding, cold wave, drought, earthquake, hail, heat wave, hurricane, ice storm, inland flooding, landslide, lightning, strong wind, tornado, tsunami, volcanic activity, wildfire, and winter weather — each with expected annual loss, risk score, and rating where FEMA provides them (denominators vary by hazard; e.g. coastal-flood EAL values for 588 counties, risk scores for 500; tsunami risk scores for 65). Risk scores are national percentiles among scored counties — relative ranks, not probabilities.
- **Flooding dominates modeled expected loss in dollars:** inland flooding carries ~**$65.3B/year** in modeled EAL (**42.5%** of the ~**$154B/year** all-hazard total; national split ≈ $108B buildings / 70.4%, $40.7B population equivalence / 26.5%, $4.82B agriculture / 3.1%) — more than earthquake ($26.5B), hurricane ($14.2B), and tornado ($11.5B) combined. With coastal flooding (~$0.99B; 92.7% buildings, 7.3% population equivalence), the derived combined-flood sum totals ~**$66.3B/year (43.1% of the ~$154B/year total; split 96.4% buildings / 2.9% population equivalence / 0.7% agriculture)** — the exact sum of the published values. Combined flood EAL is defined for all 3,232 counties: inland-flood EAL published for all 3,232, coastal-flood EAL published for 588 (500 with published score values (436 rated + 64 No Rating zero values) + 88 territory counties), and the remaining 2,644 counties rated "Not Applicable" for coastal flooding are inland-only, contributing no coastal component. Two separately modeled hazards summed by the author, excluding hurricane-attributed flood damage. Caveat: the 88 territory counties have no composite risk score and their coastal-flood rating is "Insufficient Data", so their EAL should be treated with extra caution.
- **Author's normalization analysis:** the top 100 counties by absolute EAL hold **42.4%** of the national total (155 of 3,232 counties reach 50%; Gini of county EAL ≈ 0.72), yet **none of that top 100 appears in the top 100 by EAL per capita — zero overlap**. Median county EAL is $564/resident/year; per-capita ranks are volatile for very small counties and are always shown with population. Los Angeles County has the highest overall risk score (percentile rank 100.0 among 3,144 scored counties; four counties score ≥99.9, so top-end gaps are rounding-level noise). Only **179 of 3,144 scored counties** rate "Relatively High" (162)/"Very High" (17) overall, but ~**166M people** live in them.
- **Author's EAL decomposition:** national EAL splits ≈70.4% buildings / 26.5% population equivalence / 3.1% agriculture; the population-equivalence rate verifies in the data as a flat $13.7M per fatality-equivalent (ten injuries = one; ≈2,970 expected fatality-equivalents/year nationally). For heat wave, 99.2% of national EAL is population equivalence — dollar rankings across hazards partly rank expected deaths against roof damage.
- **Author's sensitivity analysis:** every county re-ranked under alternative defensible choices (composite vs. EAL-only; absolute vs. per-resident vs. per-building-value; flood-only vs. all-hazard; buildings-only and half/double the $13.7M fatality-equivalence rate), per GAO-26-107894 and OECD/JRC composite-indicator guidance. Robust: composite vs. EAL-only ρ = 0.963 with 91/100 shared top-100 (n = 3,144 scored); Suffolk top-100 in all fatality-equivalence scenarios (#50–#79 of 3,232; flood share 61.2%–77.2%); top-100 concentration ≈42%–44% under all variants. Fragile: the national total swings $113B–$194B/yr across the $0–double rate range with no physical change; absolute vs. per-resident rankings correlate at ρ = −0.233 with 0/100 shared top-100, flipping Suffolk from #68 of 3,232 (absolute EAL) to #3,129 of 3,232 per resident and #3,201 of 3,232 per $1B building value; 90 of the per-resident top 100 have <10,000 residents. This is interpretive robustness only, not validation — no FEMA model uncertainty is available to propagate, and no independent validation data is introduced.
- **Suffolk County, NY case study (FIPS 36103):** overall risk score at percentile rank 97.3 (#85 of 3,144 scored; FEMA rating "Relatively High"), ~**$321M/year** total EAL (#68 of 3,232 counties; ≈$277M buildings + $40.3M population equivalence + $2.74M agriculture), **68.2%** of it the derived flood sum — $193M inland (60.3% of its total; #40 of 3,232 counties) + $25.3M coastal (#4 of 588 counties with coastal-flood EAL values; risk score 98.6, #8 of 500 published score values) — hurricane EAL separately ~$42.7M/year (#74 of 2,485 hurricane EAL values, outside the derived flood sum), with social vulnerability 21.6 ("Relatively Low") and community resilience 94.1 ("Very High"), both among 3,144 scored counties. EAL per capita ~$210/resident/year (#3,129 of 3,232), below the county median of $564: the absolute total is exposure-driven, the composition flood-dominated in modeled-loss dollars. That derived combined-flood total (about $219M/year) ranks Suffolk **#33 of 3,232 counties** for combined flood EAL (robustness check: also #33 among the 3,144 scored counties). County-level screening only: county averages cannot locate neighbourhood flood risk, which would need tract-level analysis.

#### What's included

- County-level dataset documentation and data dictionary references (`data/`)
- Analysis scripts reproducing every headline figure from the FEMA county table (`scripts/build_county_dataset.py`, `scripts/make_charts.py`, `scripts/make_hero_maps.py`, and `analysis/compute_rankings.py`, `analysis/suffolk_case_study.py`, `analysis/normalization_analysis.py`, `analysis/eal_decomposition.py`, `analysis/sensitivity_analysis.py`)
- Interactive atlas app (`app/index.html`, static; serve the repository root over HTTP and open `/app/`)
- Draft charts and maps in dark navy/teal cartographic style (`assets/charts/`, `maps/`)
- Draft publication content: LinkedIn post, Medium article, ArcGIS StoryMaps outline (`content/`)

#### Methods & reproducibility

All figures are recomputed directly from `NRI_Table_Counties.csv` (FEMA National Risk Index v1.20, December 2025; 3,232 records, 3,144 with an overall risk score, 465 fields): hazard totals are sums of county expected annual losses over counties with values for that hazard, rankings use each hazard's own denominator, and the Suffolk County profile is extracted from its county record (FIPS 36103). Expected annual loss sums building damage, agricultural loss, and expected deaths and injuries converted to dollars at $13.7M per fatality-equivalent (ten injuries = one; Suffolk ≈ $277M buildings + $40.3M population equivalence, about 2.9 expected fatality-equivalents/year, + $2.74M agriculture ≈ $321M/year) — it is not property damage alone. **FEMA modeled** the hazard losses, scores, and ratings; **the author's original layer** is the normalization/concentration analysis, the EAL decomposition, and the sensitivity analysis summarized above (`analysis/sensitivity_findings.md`). Rounding: percentiles to one decimal, money to three significant figures, ranks always with denominators; components may not sum exactly due to rounding. Full methodology: `docs/methodology.md` in this repository.

#### How to run / reproduce

From the repository root (Python 3; the dataset build, rankings, Suffolk case study, and tests use the standard library only, the remaining analysis/chart scripts use the pinned packages in `requirements.txt`):

```bash
pip install -r requirements.txt
python3 scripts/build_county_dataset.py    # data/processed/counties.json
python3 analysis/compute_rankings.py       # analysis/national_findings.md + top_rankings.json
python3 analysis/suffolk_case_study.py     # analysis/suffolk_case_study.md + suffolk.json
python3 analysis/normalization_analysis.py # normalization findings
python3 analysis/eal_decomposition.py      # EAL decomposition findings
python3 analysis/sensitivity_analysis.py   # sensitivity findings + sensitivity.json
python3 scripts/make_charts.py             # assets/charts/*.png
python3 scripts/make_hero_maps.py          # hero maps in assets/charts/
python3 tests/test_atlas.py                # validation test suite
python3 -m http.server 8000                # then open http://localhost:8000/app/
```

HTTP serving is required so the static app can load the processed data files; no build step or API key is needed.

#### Known limitations

- Historical baseline, not a climate forecast: scores are built mainly from past hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not project future climate conditions.
- Expected annual loss is a modeled long-run average, not a single-year prediction; it includes population equivalence ($13.7M per fatality-equivalent), so it is not property damage alone.
- **Uncertainty:** These are modeled estimates, not measurements. FEMA publishes no confidence intervals in the county table, and flood-loss modelling research finds absolute expected-annual-damage estimates can plausibly vary several-fold under alternative assumptions, even when relative comparisons are more stable. Treat small differences between neighbouring ranks as noise, prefer broad patterns and orders of magnitude, and check local data before acting on any single county figure.
- Risk scores are percentiles among scored counties (relative ranks, not probabilities); FEMA rating bands are not simple percentile slices.
- Hazards rest on different foundations and record periods (e.g., inland flooding 1996–2023; hurricane 1851–2024; coastal flooding/earthquake probability models) — cross-hazard comparisons are indicative, and overlapping hazards from one storm can double-count.
- Hazard denominators vary (e.g. coastal flooding: EAL published for 588 counties = 500 with published score values (436 rated + 64 No Rating zero values) + 88 territory, risk scores for 500; the 2,644 "Not Applicable" counties are inland-only in combined flood EAL, contributing no coastal component). Combined flood EAL ($66.3B/year nationally, 43.1% of the $154B/year total) is the exact sum of published values over all 3,232 counties; the 88 territory counties have no composite risk score and an "Insufficient Data" coastal rating, so treat their EAL with extra caution.
- County aggregation masks within-county (neighborhood-scale) flood variation; county case studies make no neighborhood-level claims.
- 88 of 3,232 counties carry "Insufficient Data" ratings (no composite risk score, because social-vulnerability/resilience scores are absent) in the source data, although their EAL values are published; absolute EAL rankings are exposure-driven and should be read with per-capita figures.

#### Data attribution

Data: FEMA National Risk Index v1.20, December 2025, recomputed by the author from the county table. This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).

---

## Internal pre-publication checklist — do not publish (separated from the draft text above)

- [x] Combined-flood convention applied in this draft (Red Team-verified in rounds 4-12, `review/red_team_round4.md` through `review/red_team_round12.md`; final spot-check remains gated on the R12-1 (= R11-1) freeze — see final checklist item): combined flood EAL defined for all 3,232 counties (coastal EAL published for 588 = 500 with published score values (436 rated + 64 No Rating zero values) + 88 territory; 2,644 "Not Applicable" counties labelled inland-only); national combined total $66.3B/yr = 43.1% of $154B/yr as the exact sum of published values; Suffolk #33 of 3,232 (secondary robustness: also #33 among 3,144 scored); territory-county EAL caveat stated
- [ ] User approval still required: user approves repo name, description, visibility (public), and release text before any publishing
- [ ] Confirm whether raw FEMA CSV is committed or linked (file size ~24 MB; check FEMA redistribution terms and GitHub limits — Git LFS or source link may be preferable)
- [ ] The repository owner must choose a code license before publishing — no license is stated or invented in this draft, and the repository must not be published until the owner has chosen one
- [ ] Repository website field and LinkedIn / Medium / StoryMaps publication links: [link to be added at publish time — user approval required]; no URL is invented in this draft, and any link added later must be tested before publishing
- [ ] README hero map + social preview image are maps/data only (no people imagery)
- [ ] Verify hero-map and chart footers carry denominators, the historical-baseline note, and exact FEMA attribution before attaching; attach Suffolk/hazard charts only in versions with EAL splits and no $0 for Not Applicable / Insufficient Data
- [ ] No credentials, tokens, or personal data in repo history
- [ ] Final red-team spot-check on the frozen final text before publishing, gated on the R12-1 (= R11-1) freeze: app/index.html SHA-256 `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` and data/processed/counties.json SHA-256 `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` as recorded in `STATUS.md`; any post-freeze edit to the app or to this text requires a new freeze, a newly recorded hash, and a re-run of the spot-check on that hash
