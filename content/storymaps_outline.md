# APPROVED FOR PUBLISHING — owner approved 2026-12-24, not yet published

# ArcGIS StoryMaps Outline — U.S. Climate & Flood Risk Atlas

> **Status:** Approved for publishing 2026-12-24. Scene 9 links the verified GitHub repository (and Medium article); no app embed claim beyond the beta wording in `docs/publish_approval.md`.
> **Visual rule:** Maps and data graphics only (dark navy/teal). No images of people, no stock photography of people. Cover and dividers: map imagery only.
> **Data source for every figure below:** FEMA National Risk Index, December 2025 release (`data/NRI_Table_Counties.csv`), recomputed directly from the county table.
> **Account context:** ArcGIS public account `rana.haddad.gis` (StoryMaps access confirmed in prior project work).

---

## Story metadata (approved)

- **Title:** U.S. Climate & Flood Risk Atlas
- **Subtitle:** 18 hazards, 3,144 scored counties (of 3,232 in the dataset), and one Long Island case study — mapping America's expected flood losses with FEMA National Risk Index data (historical baseline, not a climate forecast)
- **Cover:** Full-bleed national risk-percentile choropleth — hero map exists (`assets/charts/national_risk_percentile_map.png`; flood alternative `national_flood_eal_map.png`), navy/teal, title overlay. Map/data imagery only; no people imagery.
- **Audience:** Employers, GIS/resilience practitioners, general readers arriving from LinkedIn/Medium.
- **Length target:** 11–13 scenes, ~7–9 minute scroll (includes the sensitivity scene).

---

## Scene-by-scene outline

### Scene 0 — Cover
- **Visual:** National choropleth, overall risk percentile by county (dark navy basemap, navy/teal risk ramp — final palette decided per atlas style guide: navy/teal only).
- **Text:** Title + subtitle + byline "By Rana Haddad · Data: FEMA National Risk Index v1.20, December 2025 · Historical baseline, not a climate forecast".
- **Map state:** Full U.S. extent including AK/HI/PR insets if the atlas supports them.

### Scene 1 — The hook: one hazard dominates modeled expected loss in dollars
- **Visual:** Sidecar — hazard expected-annual-loss bar chart (inland flooding highlighted) beside text; or chart as full-width media block.
- **Text (draft):** "Across 18 natural hazards, U.S. counties carry about **$154 billion/year** in modeled expected annual loss — not property damage alone: about 70.4% buildings, 26.5% population equivalence (expected deaths and injuries monetized at $13.7M per fatality-equivalent; ten injuries count as one), and 3.1% agriculture. One hazard — inland flooding, at roughly **$65.3 billion/year (42.5% of the total; 96.5% buildings, 2.9% population equivalence, 0.7% agriculture)** — exceeds earthquake, hurricane, and tornado combined; adding coastal flooding gives a derived combined-flood sum of **$66.3 billion/year (43.1% of the $154 billion/year total; 96.4% buildings, 2.9% population equivalence, 0.7% agriculture)** — the exact sum of the published values. Combined flood EAL is defined for all 3,232 counties: inland-flood EAL published for all 3,232, coastal-flood EAL published for 588 (500 with published score values (436 rated + 64 No Rating zero values) + 88 territory counties), and the remaining 2,644 counties rated 'Not Applicable' for coastal flooding are inland-only, contributing no coastal component. Two separately modeled hazards summed by the author. Caveat: the 88 territory counties have no composite risk score and their coastal-flood rating is 'Insufficient Data', so their EAL should be treated with extra caution. Historical baseline, not a climate forecast."
- **Map state:** None (chart scene) or faded national flood map behind chart.

### Scene 2 — The national risk map
- **Visual:** Static choropleth: overall risk percentile for the **3,144 scored counties**; the 88 "Insufficient Data" counties shown in a visually distinct no-data style, never blended into the risk ramp.
- **Text (draft):** "Risk scores are national percentiles among scored counties: 97.3 means higher than 97.3% of scored counties — a relative rank, not a probability. Only **179 of 3,144 scored counties** are rated 'Relatively High' (162) or 'Very High' (17) overall — but about **166 million people** live in them. Risk concentrates where people, buildings, and hazardous geography overlap: coastal California, South Florida, the Gulf Coast, and major river metros."
- **Map state:** Static national extent map (no hosted layer/popups in this release); text callouts show county, risk percentile (with "of 3,144 scored"), FEMA rating, expected annual loss. Callouts: Los Angeles County (percentile rank 100.0 among 3,144 scored; tie note — four counties score at or above 99.9, so small differences at the top are rounding-level noise), Cook County IL, Harris County TX — callouts show percentile, rating, and EAL with its three-component split, never a bare dollar total.

### Scene 3 — Inland flooding: near-universal coverage
- **Visual:** Static choropleth: inland-flood expected annual loss / risk score.
- **Text (draft):** "Inland flooding touches almost everywhere: **3,228 of 3,232 counties** have non-zero inland-flood EAL (risk scores for 3,144 of 3,232), and **212 of 3,144 scored counties** rate 'Relatively High' or 'Very High' for this hazard alone. Absolute-dollar leaders are large, high-exposure counties — which is exactly why the normalization scene follows."
- **Map state:** National extent, inland-flood layer; legend in $ expected annual loss.

### Scene 4 — The coastal edge
- **Visual:** Static choropleth: coastal-flood expected annual loss, with Northeast/Florida/Gulf callout insets.
- **Text (draft):** "Coastal flooding is smaller nationally (about **$0.99 billion/year**; 92.7% buildings, 7.3% population equivalence) but highly concentrated: EAL values are published for only **588 of 3,232 counties** (500 with published score values (436 rated + 64 No Rating zero values) + 88 territory counties; 492 of the 588 non-zero; risk scores for the 500 with published score values), and the top 50 of those 588 hold about **67.8%** of it. The top of that list is Charleston County, SC (#1 of 588), Bergen County, NJ (#2 of 588), Cape May County, NJ (#3 of 588)… and fourth, Suffolk County, NY (#4 of 588; about $25.3M/year coastal-flood EAL). The 2,644 counties outside the 588 are rated 'Not Applicable' for coastal flooding: on the combined-flood layer they are labelled inland-only and contribute no coastal component. The 88 territory counties in the 588 have no composite risk score and an 'Insufficient Data' coastal rating, so treat their EAL with extra caution."
- **Map state:** Static national extent with Northeast corridor (NJ/NY) callout inset.

### Scene 5 — My normalization analysis: concentration, then sharp change
- **Visual:** Concentration curve + rank-shift chart (both exist: `assets/charts/norm_concentration_curve.png`, `assets/charts/norm_rank_shift.png`, navy/teal data graphics) beside a map highlighting the top 100 counties by absolute EAL.
- **Text (draft):** "The top 100 of 3,232 counties hold **42.4%** of national modeled EAL; just 155 counties reach 50% (Gini of county EAL ≈ **0.72**). But normalize by population and the leaderboard turns over: **none of the absolute top 100 is in the per-capita top 100 — zero overlap.** The median county carries about **$564/resident/year**; per-capita leaders are mostly very small counties, so those ranks are volatile and always shown with population. Absolute dollars rank exposure; per-capita dollars rank intensity."
- **Map state:** Top-100 counties highlighted, rest muted; paired static per-capita chart beside it.

### Scene 6 — Zoom to Long Island (transition)
- **Visual:** Static national map beside a Suffolk County, NY inset; Holtsville marker tying back to prior projects.
- **Text (draft):** "My first two GIS projects mapped café sites and EV chargers in Holtsville, NY. This project asks what risks surround those decisions. The answer for Suffolk County is flood-dominated modeled expected loss (Scene 7)."
- **Map state:** Suffolk County extent; neighboring Nassau County visible (coastal-flood EAL rank #6 of 588 counties with values).

### Scene 7 — Suffolk County: county-level screening case study
- **Visual:** Sidecar — Suffolk hazard-decomposition chart beside text; small locator map.
- **Text (draft):** "Suffolk County, NY (FIPS 36103; population ~**1.52 million**) has an overall risk score at percentile rank **97.3** — higher than 97.3% of scored counties, **#85 of 3,144 scored**, FEMA rating 'Relatively High' — with total EAL of about **$321 million/year (#68 of 3,232 counties)**, split roughly $277M buildings + $40.3M population equivalence + $2.74M agriculture. The derived flood sum is **68.2%** of that total: **$193M** inland (60.3% of its total; #40 of 3,232 counties) plus **$25.3M** coastal (#4 of 588 counties with coastal-flood EAL values; risk score 98.6, #8 of 500 published score values) — two separately modeled hazards, summed by the author, excluding hurricane-attributed flood damage. Hurricane EAL is separately about $42.7M/year (#74 of 2,485 hurricane EAL values), outside the derived flood sum. Per resident, Suffolk's EAL is ~**$210/year (#3,129 of 3,232), well below the county median of $564** — the big absolute number is mainly exposure; what is exceptional is the flood-dominated composition in modeled-loss dollars. That derived combined-flood total (about $219M/year) ranks Suffolk **#33 of 3,232 counties** for combined flood EAL (robustness check: also #33 among the 3,144 scored counties). County figures are a screening-level overview, not a neighborhood-level flood statement; locating risk within Suffolk would need tract-level analysis, which this county-level screening does not do."
- **Map state:** Suffolk County highlighted within NY State; any NY ranking shown carries its denominator (counties in NY State in the dataset) and EAL split, or is omitted.

### Scene 8 — The resilience counterpoint
- **Visual:** Bivariate or paired maps: risk percentile vs. community resilience / social vulnerability (national, then Suffolk callout).
- **Text (draft):** "Exposure is only half the story. Suffolk has a **community resilience score of 94.1** ('Very High') and a social vulnerability score of **21.6** ('Relatively Low') — relative, percentile-style composite scores among 3,144 scored counties, not absolute measures. Places where high risk meets high vulnerability and low resilience face a harder recovery problem; the atlas lets you find them county by county."
- **Map state:** Static national resilience map; Suffolk text callout with resilience 94.1, social vulnerability score 21.6 ("Relatively Low").

### Scene 8B — Sensitivity: what survives, what changes sharply
- **Visual:** Sensitivity rank-scatter chart (`assets/charts/sensitivity_rank_scatter.png`, exists, navy/teal data graphic) beside a small robust-vs-fragile table; no people imagery.
- **Text (draft):** "Every ranking hides choices — GAO (GAO-26-107894, September 2026) found FEMA did not consistently use sensitivity analyses to verify NRI outputs or explain how to apply NRI results with other tools (DHS did not concur with the sensitivity recommendation), so treat ranks as screening, not decisions — so I re-ranked all counties under the alternatives: composite vs. expected-loss-only, absolute vs. per-resident, flood-only vs. all-hazard, and half/double the $13.7M fatality-equivalence rate. **Robust:** composite vs. expected-loss-only rankings correlate at Spearman ρ = 0.963 (n = 3,144 scored); Suffolk stays top-100 in every fatality-equivalence scenario (#50–#79 of 3,232), flooding stays 61.2%–77.2% of its loss, and the top 100 counties hold about 42%–44% of national modeled loss under every variant. **Fragile:** the national total itself swings from $113B to $194B a year purely by accounting convention, absolute vs. per-resident rankings correlate at ρ = −0.233 (n = 3,232), and per resident Suffolk flips from #68 of 3,232 to #3,129 of 3,232. Absolute dollars rank exposure; per-resident dollars rank intensity — this atlas shows both, with denominators, every time."
- **Map state:** None (chart scene) or Suffolk locator inset.

### Scene 9 — Explore it yourself (repository link, static maps)
- **Visual:** Static hero/flood maps from `assets/charts/` plus a link button to the verified GitHub repository. No interactive embed and no hosted county layer in this release (no app hosting was approved).
- **Text (draft):** "Explore the code, charts, and methods in the project repository. Interactive atlas (beta): built and DOM-tested; real-browser visual QA is still pending, so layout on some screens may be imperfect — the audited numbers and methods are in the linked article. Every figure in this story is reproducible from the FEMA county table downloaded from FEMA (source link and SHA-256 in the repository README; the raw table is not redistributed) using the repository scripts."
- **Map state:** Static national risk-percentile map; no popups or layer toggles claimed.

### Scene 10 — Methods, uncertainty & limitations
- **Visual:** Text block with small data-flow diagram (FEMA table → author's analyses → atlas) — diagram only, no people imagery.
- **Text (draft):** "Source: FEMA National Risk Index v1.20, December 2025 (3,232 counties in the dataset, 3,144 with an overall risk score, 465 fields, 18 hazards). **What FEMA did:** model hazard losses, scores, and ratings. **What I did:** normalization/concentration analysis, EAL decomposition, and a sensitivity analysis (Scene 8B) re-ranking all counties under alternative ranking, normalization, hazard-scope, and fatality-equivalence choices, reporting robust vs. fragile claims — interpretive robustness only, not validation of FEMA's hazard models, and no independent validation data. Historical baseline, not a climate forecast: scores are built mainly from past hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not project future climate conditions. Expected annual loss is a modeled long-run average, not a prediction for any single year, and it sums building damage, agricultural loss, and expected deaths and injuries monetized at $13.7M per fatality-equivalent (ten injuries = one) — components are always shown separately. Risk scores are percentile ranks among scored counties (composite n = 3,144 of 3,232; hazard denominators vary — coastal flooding published EAL n = 588 = 500 with published score values (436 rated + 64 No Rating zero values) + 88 territory counties, scores n = 500 (436 rated + 64 No Rating zero values); tsunami scores n = 65). Combined flood EAL is defined for all 3,232 counties (inland everywhere; coastal where published; 2,644 'Not Applicable' counties inland-only) and totals $66.3 billion/year nationally (43.1% of $154 billion/year), the exact sum of published values; the 88 territory counties have no composite risk score and an 'Insufficient Data' coastal rating, so their EAL should be treated with extra caution. Hazards rest on different record periods (inland flooding 1996–2023; hurricane 1851–2024; coastal flooding and earthquake: probability models), composite EAL assumes hazard losses are additive so single-storm overlap could bias totals upward by an unquantifiable amount, county averages hide neighborhood-level flood variation, per-capita ranks are volatile for very small counties, and 88 counties carry 'Insufficient Data' ratings. **Uncertainty:** These are modeled estimates, not measurements. FEMA publishes no confidence intervals in the county table, and flood-loss modelling research finds absolute expected-annual-damage estimates can plausibly vary several-fold under alternative assumptions, even when relative comparisons are more stable. Treat small differences between neighbouring ranks as noise, prefer broad patterns and orders of magnitude, and check local data before acting on any single county figure."

### Scene 11 — Closing / call to action
- **Visual:** Return to cover-style national map, Suffolk County highlighted.
- **Text (draft):** "From a café site in Holtsville to a national flood atlas — good GIS connects local decisions to the risks around them. Which county or hazard should I profile next?"
- **Credits line:** "Analysis and cartography by Rana Haddad. Data: FEMA National Risk Index v1.20, December 2025, recomputed by the author from the county table. This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s). Historical baseline, not a climate forecast: scores are built mainly from past hazard records and present-day exposure (FEMA National Risk Index, Dec 2025). They do not project future climate conditions."

---

## Internal pre-publication checklist — do not publish (separated from the scene text above)

- [x] Combined-flood convention applied in this outline (Red Team-verified in rounds 4-12, `review/red_team_round4.md` through `review/red_team_round12.md`; final spot-check remains gated on the R12-1 (= R11-1) freeze — see final checklist item): combined flood EAL defined for all 3,232 counties (coastal EAL published for 588 = 500 with published score values (436 rated + 64 No Rating zero values) + 88 territory; 2,644 "Not Applicable" counties labelled inland-only); national combined total $66.3B/yr = 43.1% of $154B/yr as the exact sum of published values; Suffolk #33 of 3,232 (secondary robustness: also #33 among 3,144 scored); territory-county EAL caveat stated in Scenes 1, 4, and 10
- [ ] User approval still required: user approves scene order, text, and figures before any publishing
- [x] No hosted county layer or interactive embed in this release (static maps + repository link; owner accepted jsdom/no-hosting 2026-12-24)
- [ ] Hero maps and normalization charts in navy/teal style (`national_risk_percentile_map.png`, `national_flood_eal_map.png`, `norm_concentration_curve.png`, `norm_rank_shift.png`); attach hazard bar and Suffolk decomposition only in versions with EAL splits, denominators, exact FEMA attribution, and no $0 for Not Applicable / Insufficient Data
- [ ] All media verified maps/data only — no people imagery anywhere, including cover
- [ ] Scene 9 repository/article links inserted only with verified live GitHub/Medium URLs; no interactive embed in this release
- [ ] Mobile preview checked (sidecars collapse gracefully)
- [ ] Final red-team spot-check on the frozen final story text before publishing, gated on the R12-1 (= R11-1) freeze: app/index.html SHA-256 `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` and data/processed/counties.json SHA-256 `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` as recorded in `STATUS.md`; any post-freeze edit to the app or to this text requires a new freeze, a newly recorded hash, and a re-run of the spot-check on that hash
