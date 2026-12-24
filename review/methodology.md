# U.S. Climate & Flood Risk Atlas — Methodology and Scientific Defence

**Status:** working methodology for review before publication  
**Primary dataset:** FEMA National Risk Index (NRI), v1.20.0, December 2025, county table  
**Geography:** 3,232 U.S. counties and county-equivalents in the downloaded county table  
**Case study:** Suffolk County, New York (FIPS 36103)  
**Visual rule:** maps, charts, and abstract data graphics only; no photographs or illustrations of people.

> **Required attribution:** “This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).” The NRI is intended for broad nationwide comparison and planning, not as a substitute for a localized risk assessment. Source and terms are summarized in the dataset metadata and OpenFEMA terms: <https://www.fema.gov/about/openfema/terms-conditions>.

## 1. Research question

### Primary question
How is modeled natural-hazard risk distributed across U.S. counties, which hazards drive expected annual loss in each county, and how do social vulnerability and community resilience modify the interpretation of that physical/economic risk?

### Flood-focused sub-question
Where do inland and coastal flooding dominate modeled expected annual loss, and what additional local evidence is required before county-level flood risk can responsibly be translated into neighborhood, property, insurance, or mitigation decisions?

### Suffolk County case-study question
Why does Suffolk County rank near the top of the national county distribution in FEMA NRI v1.20, which hazards contribute most to its expected annual loss, and how should its comparatively favorable social-vulnerability/resilience profile change — and not change — the public interpretation?

### What this project is not claiming
This atlas does **not** estimate the probability that a particular house will flood, price insurance, certify a property as safe/unsafe, forecast next year's losses, or replace FEMA flood maps, engineering studies, local hazard-mitigation plans, or site surveys. FEMA itself describes the NRI as a baseline for broad nationwide comparison and planning rather than a substitute for localized assessment; that boundary is a design constraint for every map, label, and headline in this project.

## 2. Conceptual model

The project follows the standard disaster-risk decomposition used by FEMA: risk is not hazard alone. It emerges from hazard, exposure, vulnerability, and coping/resilience capacity. In the NRI formulation:

\[
\text{Risk value} = \text{Expected Annual Loss} \times f\left(\frac{\text{Social Vulnerability}}{\text{Community Resilience}}\right)
\]

The peer-reviewed description of the NRI states that expected annual loss is derived by multiplying exposure, annualized frequency, and historic loss ratio for 18 hazard types, then combining that metric with social vulnerability and community resilience to generate tract and county scores (Zuzak et al., 2022, <https://doi.org/10.1007/s11069-022-05474-w>). FEMA's December 2025 methodology overview is the controlling documentation for the version used here: <https://www.fema.gov/sites/default/files/documents/fema_national-risk-index_methodology-hazards-overview.pdf>.

Three interpretive consequences follow:

1. **A high score can mean high exposed value, not only frequent hazards.** A dense, high-value county can outrank a sparsely populated county with more frequent events.
2. **The composite is partly economic.** Buildings, population equivalence, and agriculture are monetized; therefore dollar loss is not a complete measure of suffering, displacement, health burden, cultural loss, or ecological damage.
3. **Social context modifies, but does not erase, physical exposure.** A resilient county can still contain highly exposed neighborhoods and households.

## 3. Data sources, provenance, licensing, and attribution

| Layer | Source and version | Use in atlas | Licence / attribution rule |
|---|---|---|---|
| County risk table | FEMA National Risk Index v1.20.0 (December 2025), `NRI_Table_Counties.csv`; download: <https://www.fema.gov/about/reports-and-data/openfema/nri/v120/NRI_Table_Counties.zip>; dataset page: <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data> | Composite and hazard-specific scores, ratings, expected annual loss, social vulnerability, community resilience, population | U.S. Government/OpenFEMA data. Cite FEMA, version, and access date; include the non-endorsement statement above; do not present derived analysis as FEMA's own analysis; do not use FEMA/DHS logos without permission. Terms: <https://www.fema.gov/about/openfema/terms-conditions> |
| NRI documentation | FEMA Methodology and Hazards Overview, December 2025: <https://www.fema.gov/sites/default/files/documents/fema_national-risk-index_methodology-hazards-overview.pdf> | Definitions, hazard list, equations, interpretation | Cite as methodology source; quote sparingly and paraphrase with citation |
| Peer-reviewed NRI baseline paper | Zuzak et al. (2022), *Natural Hazards* 114:2331–2355, <https://doi.org/10.1007/s11069-022-05474-w> | Scientific framing and validation that NRI is a relative baseline | Article is open access under CC BY 4.0 according to the publisher page; still cite authors and DOI |
| Independent audit | U.S. GAO, *Disaster Risk: Improvements Needed to Enhance FEMA's National Risk Index*, GAO-26-107894 (September 2026): <https://files.gao.gov/reports/GAO-26-107894/index.html> | Limitations, sensitivity-analysis and user-guidance critique | Public U.S. Government report; cite GAO and report number |
| Rural–urban critique | Kerr, Malone & Holmes (2025), *Disaster Medicine and Public Health Preparedness* 23(2):171–182; PubMed: <https://pubmed.ncbi.nlm.nih.gov/40186467/> | Evidence that dollar-driven EAL can obscure rural/public-health vulnerability | Cite journal article; do not reproduce text beyond fair-use quotation |
| Planned flood-zone layer | FEMA National Flood Hazard Layer (NFHL), effective flood hazard data and Flood Insurance Rate Maps | Suffolk/Long Island floodplain extent, Special Flood Hazard Areas, base flood elevations where available | Attribute FEMA; label as reference visualization, not an official flood determination or insurance product |
| Planned elevation layer | USGS 3D Elevation Program (3DEP) DEM/lidar products: <https://www.usgs.gov/3dep-product-news> and FAQ: <https://www.usgs.gov/3d-elevation-program/science/faqs> | Terrain context, low-lying land screening, elevation relative to floodplain | USGS states 3DEP products are free of charge and without use restrictions; cite USGS and product/resolution/date |
| Planned demographic layer | U.S. Census Bureau ACS 5-year estimates and TIGER/Line or cartographic boundaries | Population exposed, age, disability, income, vehicle access, housing characteristics; tract/block-group context | Cite Census Bureau, ACS vintage and table IDs; publish margins of error for small-area estimates; Census-derived products must not imply Census endorsement |

### Reproducibility record for the current download
- File: `data/NRI_Table_Counties.zip`
- SHA-256: `b99dae90a317b16630d7f9b1faa4a2784d5ca458761c1d3ab9646f046df9d072`
- Extracted CSV: `data/NRI_Table_Counties.csv`
- CSV SHA-256: `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
- CSV rows including header: 3,233, i.e. 3,232 county/county-equivalent records.
- Fields in the county table: 465.

Every future refresh must record source URL, version, retrieval date, file hash, row count, field count, and a diff summary. A silent data swap is prohibited because NRI revisions can change methodology as well as values.

## 4. Indicator definitions

### 4.1 Expected Annual Loss (EAL)
For each hazard and consequence type, the NRI conceptually estimates:

\[
\text{EAL} = \text{Exposure} \times \text{Annualized Frequency} \times \text{Historic Loss Ratio}
\]

- **Exposure** is the value in harm's way: building replacement value, population/population equivalence, and agricultural value.
- **Annualized frequency** is the expected number/probability of hazard occurrence per year, estimated from historical records for some hazards and probabilistic models for rare/high-consequence hazards.
- **Historic loss ratio** is the share of exposed value historically lost in a typical event, stabilized where local event counts are sparse.

This formulation is described in Zuzak et al. (2022) and FEMA's methodology overview. NOAA's summary likewise defines EAL as expected loss of building value, population, and/or agricultural value each year and identifies social vulnerability as consequence-enhancing and community resilience as consequence-reducing: <https://www.ncei.noaa.gov/access/billions/section/risk>.

**Atlas rule:** always state whether a dollar figure is total EAL (`EAL_VALT` or hazard `*_EALT`), building-only EAL (`*_EALB`), population-equivalence EAL (`*_EALPE`), or agriculture EAL (`*_EALA`). Never label building-only loss as total loss.

### 4.2 Risk value, score, and rating
- **Risk value** is EAL adjusted by the community risk factor. It remains in dollar-like units but is not a predicted cash loss for a specific year.
- **Risk score** (`RISK_SCORE`, hazard `*_RISKS`) is a national percentile from 0 to 100 among counties. It is relative position, not probability, not percentage of land affected, and not percentage of residents affected.
- **Risk rating** (`RISK_RATNG`, hazard `*_RISKR`) is a five-class label from Very Low to Very High. Ratings are derived from the distribution of risk values and must not be described as equal quintiles unless verified for the exact field/version.

**Atlas rule:** percentile scores are displayed with one decimal place at most in public graphics. Fifteen-decimal source values imply false precision. Example wording: “Suffolk County is at the 97.3rd percentile of U.S. counties in FEMA's modeled composite risk index,” not “Suffolk has a 97.3% risk.”

### 4.3 Social vulnerability
Social vulnerability represents susceptibility of population groups to adverse hazard impacts. In earlier NRI versions it drew on the University of South Carolina Hazards and Vulnerability Research Institute's SoVI tradition; version changes must be checked against the v1.20 documentation before naming the exact input vintage in publication. The atlas must not casually equate the NRI social-vulnerability field with CDC/ATSDR SVI, Census Community Resilience Estimates, or SoVI unless the v1.20 technical documentation confirms the source and transformation.

**Atlas rule:** distinguish three different fields that are easy to confuse:
- `SOVI_SCORE`: social-vulnerability score as stored in the table.
- `SOVI_SPCTL`: state percentile field.
- `SOVI_RATNG`: categorical rating.

For Suffolk County in the current file: `SOVI_SCORE = 21.63`, `SOVI_SPCTL = 7.26`, rating = Relatively Low. The public text must say which one is being shown. It must not call 21.63 a national percentile unless independently verified from the v1.20 documentation/data dictionary.

### 4.4 Community resilience
Community resilience represents capacity to prepare for, adapt to, withstand, and recover from hazard impacts. The NRI resilience component is rooted in the Baseline Resilience Indicators for Communities (BRIC) tradition, with FEMA modifications by version. Higher resilience reduces the community risk factor; it does not reduce the physical hazard itself.

For Suffolk County: `RESL_SCORE = 94.05`, `RESL_SPCTL = 91.94`, rating = Very High, `RESL_VALUE = 2.6503`, and `CRF_VALUE = 0.8923`. The defensible interpretation is narrow: FEMA's community-risk adjustment scales Suffolk's EAL downward by about 10.8% to produce its risk value. It is not defensible to say Suffolk is “safe because resilient.”

### 4.5 Hazard-specific indicators
The NRI covers 18 hazards: avalanche, coastal flooding, cold wave, drought, earthquake, hail, heat wave, hurricane, ice storm, inland flooding, landslide, lightning, strong wind, tornado, tsunami, volcanic activity, wildfire, and winter weather. The atlas may foreground flooding, but it must preserve the full hazard profile in county report cards so a flood headline does not hide hurricane, winter-weather, lightning, earthquake, or heat contributions.

Flood terms must remain separate:
- **Coastal flooding (`CFLD`)**: flooding associated with coastal processes such as storm surge/high water, as defined by FEMA's hazard methodology.
- **Inland flooding (`IFLD`)**: riverine/flash/pluvial inland flood processes as defined by FEMA's hazard methodology.
- **Hurricane (`HRCN`)**: a separate hazard whose losses can overlap in real events with coastal/inland flooding and strong wind. Summing hazard EALs is FEMA's composite accounting approach, but the atlas must warn that real compound events do not respect independent hazard silos.

### 4.6 Population and normalization
County EAL totals favor populous, high-value counties. Therefore every ranking view must offer at least one normalized companion view:
- EAL per resident (total EAL / NRI population), labelled as a derived atlas metric, not a FEMA field.
- Building EAL per resident or per housing unit if a defensible denominator is added.
- Percentile score for relative national position.
- Rating class for broad communication.

Kerr et al. (2025) found population-weighted average NRI scores of 54.9 for rural counties versus 89.1 for urban counties, driven mainly by much larger urban EAL, and concluded that the NRI primarily communicates potential economic loss while under-representing public-health vulnerability. That finding is the scientific justification for per-capita and vulnerability-forward views in this atlas.

## 5. Suffolk County worked example — numbers that may be published

All values below were read directly from `NRI_Table_Counties.csv`, FIPS 36103, NRI v1.20.0.

| Indicator | Value | Defensible wording |
|---|---:|---|
| Population in NRI table | 1,524,969 | “The NRI county table lists about 1.52 million residents.” |
| Composite risk score | 97.3 | “97.3rd percentile among U.S. counties in FEMA's modeled composite index.” |
| Composite rating | Relatively High | Use FEMA's label exactly; do not upgrade to “Very High.” |
| Total EAL | $320.5 million/year | “Modeled expected annual loss averages about $321 million per year over the long run.” |
| Building EAL | $277.5 million/year | Building component only. |
| Population-equivalence EAL | $40.3 million/year | Monetized fatality/injury equivalence; explain carefully and never present as property damage. |
| Agriculture EAL | $2.74 million/year | Small relative to building/population components. |
| Community risk factor | 0.892 | “FEMA's vulnerability/resilience adjustment scales EAL down by about 11%.” |
| Risk value | $286.0 million/year | Adjusted index value, not a budget forecast. |
| Inland flooding EAL, total | $193.3 million/year | Largest single hazard EAL component in Suffolk. |
| Inland flooding EAL, buildings only | $191.6 million/year | Must not be rounded into “$192M total” without saying buildings only. |
| Inland flooding score/rating | 98.3 / Relatively High | Percentile is national and relative. |
| Coastal flooding EAL, total | $25.3 million/year | Smaller than inland flooding in modeled EAL despite very high percentile. |
| Coastal flooding score/rating | 98.6 / Very High | High relative rank does not mean largest dollar component. |
| Hurricane EAL, total | $42.7 million/year | Separate hazard accounting; real hurricane events can overlap with flood/wind losses. |
| Hurricane score/rating | 96.8 / Relatively High | National relative percentile, not landfall probability. |

**Correction locked into methodology:** earlier shorthand “inland flooding ≈ $192M/year” is acceptable only if explicitly labelled **building EAL**. The publishable total inland-flooding EAL is **$193.3M/year**.

## 6. Interpretation rules to prevent exaggeration

1. **Percentile ≠ probability.** A score of 98.6 does not mean a 98.6% chance of flooding.
2. **EAL ≠ next year's bill.** EAL is a long-run modeled average. Most years may be far below it; a catastrophic year may exceed it many times over.
3. **County ≠ address.** A county percentile cannot classify a house, school, business, or neighborhood.
4. **Rating ≠ safety.** “Relatively Low” is relative to other U.S. counties in a modeled index; it is not a promise of no damaging event.
5. **Dollar loss ≠ human impact.** Monetized population equivalence is an accounting convention. It must never be phrased as the value of residents' lives in a moral sense.
6. **Historical frequency ≠ stationary future.** Climate change, sea-level rise, land-use change, development, drainage modification, and adaptation can make future losses diverge from historically informed estimates.
7. **Composite rank ≠ priority rank.** Ethical prioritization also needs local vulnerability, repeated-loss history, critical facilities, renters, disability, language access, insurance burden, and community-defined priorities.
8. **No causal climate claim from NRI alone.** The atlas may say the index is climate-relevant; it may not attribute a county score or a single flood to climate change without a separate attribution study.
9. **No “safest county” marketing.** Low modeled risk can reflect low exposed value or sparse data. Any low-risk list must carry the same caveats as high-risk lists.
10. **Rounding discipline:** public dollar values to three significant figures; percentiles to one decimal; population to three significant figures unless exact audit tables are shown.

## 7. Validation and quality assurance

### 7.1 Ingest checks
- Verify file hash, row count, field count, version field, and FIPS uniqueness.
- Treat FIPS/GEOID as text to preserve leading zeros.
- Confirm 3,232 records and document any territory/county-equivalent rows with missing scores. Missing is never recoded to zero.
- Check score ranges: percentiles within [0,100] where present; ratings within the documented label set plus explicit missing/insufficient-data labels.
- Check non-negative EAL components and reconcile total EAL against building + population-equivalence + agriculture within rounding tolerance.
- Recompute derived metrics from source fields in code; never hand-type county values into charts or prose.

### 7.2 Analytical checks
- Reproduce Suffolk County values from raw CSV in an automated test.
- Verify top-county lists under three lenses: composite score, total EAL, and EAL per resident. If rankings differ, show why.
- Run sensitivity views: composite score vs EAL-only rank; total vs per-capita; flood-only vs all-hazard; rating class vs percentile. GAO found FEMA did not consistently use sensitivity analyses to show how methodological choices could over- or under-estimate risk; this atlas will make sensitivity a visible feature rather than a footnote.
- Compare county patterns with at least one independent source before strong claims: e.g. NOAA billion-dollar disaster data, NFIP claims aggregates where legally/technically appropriate, state hazard-mitigation plans, or peer-reviewed flood-exposure studies. Divergence is reported, not hidden.
- For Suffolk flood claims, cross-check NRI flood EAL against NFHL floodplain extent, tract-level NRI, elevation distribution, and known local flood history. County EAL alone cannot identify where in Suffolk the risk concentrates.

### 7.3 Cartographic checks
- Use an equal-area projection for national choropleths; do not calculate area/density in Web Mercator.
- Use colorblind-safe sequential palettes; avoid red/green risk encoding.
- Show missing/insufficient data with a distinct neutral hatch/grey and legend entry.
- Avoid implying precision at county borders: no address search result may return a parcel verdict from county data.
- Every map carries dataset version, geography level, metric definition, and “relative modeled index” language in the legend or subtitle.

### 7.4 Editorial checks
Before publication, a reviewer must be able to answer for every headline number: source field, version, geography, denominator, rounding, and caveat. If any answer is missing, the number does not ship.

## 8. Limitations and uncertainty

1. **Modelled, not observed.** NRI values combine exposure inventories, historical frequencies, loss ratios, and probabilistic models. They are estimates with structural uncertainty, and the county table does not provide confidence intervals for EAL.
2. **Backward-looking frequencies.** Many hazard frequencies are historically informed. Under nonstationary climate and development, the past is an imperfect guide to the future.
3. **Exposure dominance.** Dollar EAL is strongly influenced by building value and population. Wealthy/urban counties can rank high even where hazard frequency is moderate; rural health/social impacts can be understated, as shown by Kerr et al. (2025).
4. **Aggregation and MAUP.** County aggregation hides within-county inequality. Tract-level analysis is necessary for environmental-justice or neighborhood claims. Results can change with geography scale and boundaries.
5. **Compound and cascading hazards.** Hurricane, coastal flooding, inland flooding, strong wind, power outage, and infrastructure failure co-occur. Independent hazard accounting can double-count some losses and miss cascading consequences.
6. **Historic loss data bias.** Loss records reflect reporting, insurance penetration, disaster declarations, media attention, and past development patterns. Absence of recorded loss is not absence of hazard.
7. **Rare-event uncertainty.** Earthquake, tsunami, volcanic activity, major hurricane landfall, and extreme flood estimates depend heavily on probabilistic assumptions and long return periods.
8. **Social indices are proxies.** Vulnerability and resilience composites compress many variables into one number. They can guide questions but cannot describe a community's lived capacity or needs.
9. **Version instability.** Annual NRI updates may change inputs and methods. Scores across versions are not automatically a time series of changing physical risk.
10. **Flood-map limits.** NFHL/FIRM zones are regulatory/insurance products with study dates, scale limits, levee assumptions, and incomplete coverage. Land outside the Special Flood Hazard Area is not “safe”; heavy rain, poor drainage, groundwater, and future development can still flood it.
11. **Elevation is not destiny.** DEM screening identifies low-lying land, but flood depth also depends on hydrology, hydraulics, drainage, tide, waves, defenses, building elevation, and first-floor height.
12. **No uncertainty interval, no false certainty.** Where FEMA provides no interval, the atlas will use qualitative uncertainty language and sensitivity comparisons rather than inventing confidence bounds.

The GAO audit strengthens this stance: FEMA partially followed leading risk-assessment and information-quality practices, but GAO found gaps in explaining how users should apply NRI results with other tools, inconsistent sensitivity analysis, and no systematic ongoing user-feedback mechanism. This atlas treats those gaps as product requirements: application guidance, sensitivity views, and a public corrections/feedback log.

## 9. Ethics of risk communication

- **Do not stigmatize places or people.** Avoid labels such as “doomed,” “uninsurable,” “bad neighborhood,” or “climate loser.” Use precise, non-sensational language.
- **Show assets and capacity alongside risk.** A vulnerability map without resilience, adaptation investment, and community strengths can become deficit pornography.
- **Protect against discriminatory use.** County scores must not be marketed for redlining, insurance denial, lending discrimination, or tenant screening. The atlas is for public understanding, planning, education, and portfolio demonstration.
- **Center affected communities.** For local case studies, seek local plans, community organizations, and resident knowledge before recommending interventions. Data extraction without local voice is not engagement.
- **Accessibility.** Provide text alternatives for maps, keyboard-navigable controls, sufficient contrast, and plain-language summaries. Color is never the only encoding.
- **Language access.** Suffolk/Long Island publication should consider Spanish-language summary materials; national publication should avoid jargon and define percentile/EAL at first use.
- **Corrections culture.** Publish a changelog and correction policy. If a number is wrong, correct it visibly with date and reason.
- **No people imagery.** Consistent with the project owner's instruction, visuals are maps, diagrams, charts, and abstract GIS graphics only.

## 10. Improvement plan

### Phase A — defensible national atlas (current)
- County choropleths for composite risk, flood hazards, EAL, EAL per resident, vulnerability, and resilience.
- County report cards with hazard decomposition and exact field provenance.
- Compare-two-counties tool with normalized and unnormalized views.
- Methods page implementing this document in plain language.
- Automated tests reproducing headline values from raw data.

### Phase B — flood deep dive
- Add FEMA NFHL effective flood zones for Suffolk County/Long Island: SFHA, 0.2% annual-chance area, floodway, base flood elevation where available, map panel/effective dates.
- Add USGS 3DEP elevation: distribution of land/population by elevation bands; screening of low-lying developed land. State DEM resolution, vertical datum, acquisition vintage, and accuracy.
- Add Census tract/block-group population and ACS vulnerability variables inside/outside floodplain. Publish ACS margins of error and suppress unstable small-area claims.
- Estimate **population exposed** as a range using at least two methods: areal interpolation and dasymetric/block-weighted allocation. Report method spread as uncertainty, not a single false-precise count.
- Distinguish riverine, coastal, pluvial/urban drainage, and groundwater flooding where data allow; do not force every flood mechanism into the NFHL polygon.

### Phase C — climate-forward context
- Add sea-level-rise scenarios and precipitation-intensity context from authoritative sources, clearly separated from the historical NRI baseline.
- Show scenario maps as “what-if” layers, never blended silently into FEMA scores.
- Compare historical EAL with forward-looking exposure under development/land-use scenarios.

### Phase D — decision usefulness
- Mitigation opportunity layer: repetitive-loss areas in aggregate, critical facilities, evacuation constraints, cooling centers, hospitals, schools, wastewater/power infrastructure, and nature-based flood storage opportunities.
- Equity screen: where high physical risk overlaps high social vulnerability and low resilience at tract level.
- Downloadable county/tract tables with data dictionary, version, hash, and citation.
- Public feedback and correction log, responding directly to GAO's user-engagement critique.

## 11. Publication checklist

A claim may ship only if all boxes pass:

- [ ] Source field and dataset version named.
- [ ] Geography level named; no county-to-address leap.
- [ ] Percentile/EAL/rating defined in plain language.
- [ ] Total vs building-only vs population-equivalence EAL distinguished.
- [ ] Normalized companion metric available for rankings.
- [ ] Missing/insufficient data shown as missing, not zero.
- [ ] Uncertainty/limitations adjacent to the claim, not buried.
- [ ] FEMA non-endorsement attribution present.
- [ ] No sensational or stigmatizing language.
- [ ] Automated reproduction from raw data passes.

## 12. References

1. Federal Emergency Management Agency. *National Risk Index Data*. Dataset page and v1.20 downloads. <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
2. Federal Emergency Management Agency. *National Risk Index Data: Methodology and Hazards Overview*. December 2025. <https://www.fema.gov/sites/default/files/documents/fema_national-risk-index_methodology-hazards-overview.pdf>
3. Federal Emergency Management Agency. *OpenFEMA Terms and Conditions*. <https://www.fema.gov/about/openfema/terms-conditions>
4. Zuzak, C., Mowrer, M., Goodenough, E., Burns, J., Ranalli, N., & Rozelle, J. (2022). The National Risk Index: Establishing a nationwide baseline for natural hazard risk in the US. *Natural Hazards*, 114, 2331–2355. <https://doi.org/10.1007/s11069-022-05474-w>
5. U.S. Government Accountability Office. (2026). *Disaster Risk: Improvements Needed to Enhance FEMA's National Risk Index* (GAO-26-107894). <https://files.gao.gov/reports/GAO-26-107894/index.html>
6. Kerr, E., Malone, T. L., & Holmes, G. M. (2025). Differences in FEMA National Risk Index scores between rural and urban communities. *Disaster Medicine and Public Health Preparedness*, 23(2), 171–182. <https://pubmed.ncbi.nlm.nih.gov/40186467/>
7. National Oceanic and Atmospheric Administration, National Centers for Environmental Information. *Billion-Dollar Weather and Climate Disasters: Risk*. <https://www.ncei.noaa.gov/access/billions/section/risk>
8. U.S. Geological Survey. *3D Elevation Program product news*. <https://www.usgs.gov/3dep-product-news>
9. U.S. Geological Survey. *3D Elevation Program FAQs*. <https://www.usgs.gov/3d-elevation-program/science/faqs>
10. de Moel, H., et al. Uncertainty and sensitivity of flood risk calculations for a dike ring in the south of the Netherlands. *Science of the Total Environment* (2014). DOI: <https://doi.org/10.1016/j.scitotenv.2013.12.015>

## 13. Reviewer’s bottom line

The atlas is scientifically defensible if it presents itself as a transparent, relative, county-level baseline built on FEMA's published model — with normalized views, hazard decomposition, sensitivity checks, and explicit uncertainty. It becomes indefensible the moment it turns percentiles into probabilities, EAL into a forecast, county ranks into property verdicts, or dollar loss into a complete measure of human risk. This methodology is designed to keep the project on the right side of that line.
