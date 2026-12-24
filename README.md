# U.S. Climate & Flood Risk Atlas

![National risk percentile map](assets/charts/national_risk_percentile_map.png)

An interactive, county-level atlas of natural-hazard risk across the United
States, built on FEMA's National Risk Index (NRI). The source table holds
**3,232 county records** (including county equivalents in U.S. territories),
of which **3,144 are scored** and **88 territory counties are rated
"Insufficient Data"** with no composite risk score (they lack
social-vulnerability and resilience scores) — on risk-score surfaces the
atlas shows those 88 as no-data, never as low risk. Their expected annual
loss values are published, however, and are included in EAL totals and
rankings, with the extra caution noted below. It covers **18 natural hazards**,
with a flood focus (inland and coastal, which FEMA models separately) and a
county-level case study of **Suffolk County, New York**.

> **Historical baseline, not a climate forecast:** scores are built mainly
> from past hazard records and present-day exposure (FEMA National Risk
> Index, Dec 2025). They do not project future climate conditions, despite
> "Climate" in this project's title.

> **Status: approved for publishing (owner approval 2026-12-24); not yet
> published at package freeze.** Thirteen adversarial Red Team rounds
> recomputed every headline number correct from the CSV (data audit
> round 13 PASS; test suite **45/45**). The owner approved publishing on
> GitHub, Medium, ArcGIS StoryMaps, LinkedIn (short post,
> `content/linkedin_post_final.md`, 2,681 characters with the
> GAO-26-107894 flag in-post), and X if the account check allows;
> accepted the jsdom/static QA evidence with no temporary hosting for
> real-browser visual QA; and accepted the documented accessibility
> residual. Those residuals are accepted, not closed: the interactive
> app is built and DOM-tested (jsdom) with a static accessibility
> audit, real-browser visual QA is still pending, layout on some
> screens may be imperfect, the map ramp is not colourblind-safe as a
> standalone encoding, and no WCAG conformance is claimed. Full record:
> `docs/publish_approval.md`. Frozen build hashes: `app/index.html`
> SHA-256 `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`,
> `data/processed/counties.json` SHA-256
> `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
> Licence: MIT for code (`LICENSE`), CC BY 4.0 for written content,
> charts, and maps (`LICENSE-CONTENT.md`), Copyright (c) 2026 Rana
> Haddad. The raw FEMA table is not redistributed here; download it
> from the FEMA source page below.

## How to read the numbers

- **Percentiles are ranks.** Scores are national percentile ranks among the
  3,144 scored counties (hazard scores: among the counties scored for that
  hazard — coastal flooding n=500, tsunami n=65; the denominator travels
  with every score). A score of 97.3 means the modeled risk value is higher
  than about 97.3% of scored counties. It is not a probability, not a
  percentage of land or residents affected, and not a forecast. FEMA rating
  bands ("Very Low" … "Very High") are not percentile quintiles: only 17
  counties are Very High while 1,345 are Very Low, because bands are cut
  from the skewed distribution of risk values.
- **EAL is a modeled average with three unlike parts.** Expected annual
  loss (December 2024 dollars) sums building damage, agricultural loss, and
  expected deaths/injuries monetized at $13.7 million per
  fatality-equivalent (ten injuries = one fatality-equivalent). Nationally
  that is about $154B/yr: $108B buildings (70.4%), $40.7B population
  equivalence (26.5%), $4.82B agriculture (3.1%). It is not a prediction for
  next year. Flooding is the largest modeled loss: inland flooding alone
  is about $65.3B/yr (42.5% of national EAL, summed over all 3,232
  records), and combined flooding under the single project convention
  below is about $66.3B/yr — 43.1% of the $154B/yr all-hazard total,
  split B/P/A 96.4/2.9/0.7%. Combined flood EAL is defined for **all
  3,232 counties**: inland-flood EAL (published for all 3,232) plus
  coastal-flood EAL where published (588 counties = 500 with published score values + 88
  territory counties); the remaining 2,644 counties are rated
  "Not Applicable" for coastal flooding and are labelled **inland-only**,
  contributing no coastal component. The $66.3B/yr national figure is the
  exact sum of the published values. Honest caveat: the 88 territory
  counties have no composite risk score and their coastal-flood rating is
  "Insufficient Data", so their EAL should be treated with extra
  caution. In the headline findings, case study, and app report cards
  the split accompanies total EAL; a graphic that plots ranks or a single
  component labels that component explicitly instead of implying a total
  (for example, the sensitivity scatter's right panel is buildings-only
  EAL, not total EAL).
- **Absolute dollars reward exposure.** Absolute-EAL rankings in the
  analysis documents are paired with EAL per capita (county median
  $564/yr); some static rankings/charts do not yet pair a normalized
  view — a known open item (`docs/methodology.md` §3), so an
  absolute-dollars chart must never be published alone without a
  normalized counterpart. Suffolk County ranks #68 of 3,232 by absolute
  EAL yet sits below the per-capita median.
- **Rounding.** Percentiles/shares to 0.1; money and population to three
  significant figures; per-capita EAL to the nearest dollar; ranks are
  integers with denominators, ordered by unrounded values. FEMA publishes
  no confidence intervals, so small rank differences are noise. Raw source
  values live only in labelled audit sections of the analysis JSON files.
- **County view is screening only.** A county score averages shoreline and
  inland, floodplain and high ground; it cannot classify a neighbourhood
  or property (modifiable areal unit problem).

## Suffolk County, NY — case study in brief

Suffolk sits at percentile **97.3** among U.S. counties in FEMA's
composite risk index (**rank #85 of 3,144 scored counties**, rated
**"Relatively High"** — only 17 counties reach "Very High"). Modeled EAL is
about **$321M/yr** (rank #68 of 3,232): roughly $277M buildings, $40.3M
population equivalence (about 2.94 expected fatality-equivalents/yr,
monetized — not property damage), and $2.74M agriculture. Inland flooding
alone is about **$193M/yr** (60.3% of the total; EAL rank #40 of 3,232);
coastal flooding adds about **$25.3M/yr** (EAL rank #4 of 588 counties with
a published coastal-flood EAL value — 500 with published score values (436 rated + 64 No Rating zero values) + 88 territory counties;
score percentile 98.6 among the 500 published coastal-flood score values (436 rated + 64 No Rating zero values), rated
"Very High" — different denominators, never merged). Combined flooding is
about $219M/yr (68.2%; split B/P/A 98.9/1.0/<0.1%) under the single
project convention: combined flood EAL = inland + coastal where coastal
EAL is published, defined for all 3,232 counties (2,644 "Not Applicable"
counties are inland-only and contribute no coastal component; the 88
territory counties are included on their published EAL values, with the
extra-caution caveat above), ranking Suffolk **#33 of 3,232 counties**
(robustness check, clearly secondary: also #33 among the 3,144 scored
counties). Hurricane
EAL is about $42.7M/yr (**rank #74 of 2,485** counties with hurricane
EAL values). Per resident Suffolk is below typical
— **$210/yr versus the $564/yr county median** — pairing large exposed
building value with relatively low social vulnerability (score 21.6,
"Relatively Low", n=3,144) and very high community resilience (percentile
94.1, "Very High", n=3,144). Full analysis:
[`analysis/suffolk_case_study.md`](analysis/suffolk_case_study.md).

## What FEMA did vs. what this atlas did

**FEMA did** the hazard and loss modeling: annualized frequency/probability,
exposure, historic loss ratios, EAL by hazard and component, social
vulnerability (Census Community Resilience Estimates), community resilience
(FEMA-modified 2020 BRIC), the community risk factor, composite scores, and
ratings. This atlas does not remodel hazard or loss and claims no credit
for FEMA's model.

**This atlas did** the analysis and communication layer on top of FEMA's
published county table:

- **National rankings with honest denominators**
  (`analysis/compute_rankings.py` → `analysis/national_findings.md`,
  `analysis/top_rankings.json`): per-hazard EAL/score denominators,
  per-capita companions, B/P/A component splits, state medians (not means
  of percentiles), tie/rounding disclosure at the top of the scale.
- **Normalization analysis** (`analysis/normalization_analysis.py` →
  `analysis/normalization_findings.md`): EAL concentration, per-capita and
  per-building-value views, and how absolute vs. normalized leaderboards
  diverge.
- **EAL decomposition** (`analysis/eal_decomposition.py` →
  `analysis/eal_decomposition.md`): buildings/population-equivalence/
  agriculture splits nationally and by hazard, multi-hazard overlap, and
  verification of the $13.7M-per-fatality-equivalent convention.
- **Suffolk County case study** (`analysis/suffolk_case_study.py`):
  18-hazard profile with denominators, combined-flood convention, peer
  comparison across downstate New York.
- **Maps and app** (`assets/charts/`, `app/index.html`, `maps/`): navy/teal
  choropleths and charts with no-data hatching, denominator labels, and
  disclaimers; the geometry patch for the 11 county records missing from
  the base boundary file (`maps/missing_counties.geojson`) is integrated,
  with territory insets, so all 3,232 records are drawn (3,144 scored,
  88 Insufficient Data hatched). The latest QA is static-only
  (`tests/qa_report_round13.md`: suite 45/45, static accessibility
  checks pass on declared colours; earlier jsdom QA rounds 9-10:
  3,232 paths, 0 console errors, dynamic Suffolk B/A/P pointer
  confirmed, resilience 94.1; territory inset callout boxes/labels
  PR/VI/GU/MP/AS were jsdom-verified in round 5) — none of it is a
  real-browser pass. Real-browser visual QA of the full-page layout,
  including mobile (~390 px), is still pending; the owner accepted
  this residual on 2026-12-24 with downgraded claims
  (`docs/publish_approval.md`), so no rendered-layout, mobile,
  keyboard-operation, or screen-reader claim is made.
- **Adversarial review** (`review/`): thirteen Red Team rounds trying to
  reject the project claim-by-claim (latest verdict:
  `review/red_team_round13.md` — no fatal defects, headlines
  recomputed correct, suite 45/45; R8-2 fixed in code, R8-3/R8-5 fixed
  in round 9; R13-1 real-browser QA and the accessibility residual
  owner-accepted 2026-12-24, R13-2 closed by the approved short post),
  plus evidence-based methodology responses
  (latest: `review/methodology_round13.md`; round 4 set the combined-flood
  convention above and round 5 is the scholarly defence) and an earlier
  response
  (`review/methodology_fixes.md`) that resolved a data anomaly — the
  dictionary's state-percentile field duplicates the national score in
  this extract and is quarantined project-wide in favour of `RISK_SCORE`.
- **Sensitivity analysis** (`analysis/sensitivity_analysis.py` →
  `analysis/sensitivity_findings.md`, `analysis/sensitivity.json`,
  `assets/charts/sensitivity_rank_scatter.png`): how ranks and conclusions
  move under alternative views (composite vs. EAL-only, absolute vs.
  per-capita vs. loss-rate, flood-only vs. all-hazard, buildings-only vs.
  population-equivalence-removed), per GAO/OECD guidance. It is
  interpretive robustness checking, not validation against independent
  data.

## Data source and reproducibility

| Item | Detail |
|---|---|
| Dataset | FEMA National Risk Index (NRI), county table |
| Version | December 2025 release, v1.20 |
| Source URL | <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data> |
| Accessed | 2026-12-23 |
| File used | County table download (`NRI_Table_Counties.csv`), 3,232 records × 465 fields; 3,144 scored, 88 Insufficient Data. **Not redistributed in this repository** — download it from the source URL above and place it at `data/NRI_Table_Counties.csv` to reproduce |
| SHA-256 of CSV | `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50` |
| Supporting files | FEMA data dictionary, hazard-info, and metadata downloads from the same source page (also not redistributed) |
| Exposure basis | FEMA Hazus 6.0 building/population values and USDA 2017 Census of Agriculture values, December 2024 dollars |

After downloading the FEMA files into `data/` (see above; verify the
CSV SHA-256 matches), every script in the project, in run order,
regenerates its outputs from `data/` (original FEMA files are never
modified). Dependencies are pinned
in `requirements.txt`; the dataset build, national rankings, and Suffolk
case study use only the Python 3 standard library, while the
normalization, decomposition, and sensitivity analyses and the chart/map
scripts use the pinned packages. The web app loads exact-version
JavaScript from a CDN (see `docs/methodology.md`).

```bash
pip install -r requirements.txt          # pinned Python dependencies
python3 scripts/build_county_dataset.py  # data/processed/counties.json (app + hero maps)
python3 analysis/compute_rankings.py     # national_findings.md + top_rankings.json
python3 analysis/suffolk_case_study.py   # suffolk_case_study.md + suffolk.json
python3 analysis/normalization_analysis.py  # normalization_findings.md/.json + norm charts
python3 analysis/eal_decomposition.py    # eal_decomposition.md/.json
python3 analysis/sensitivity_analysis.py # sensitivity.json + sensitivity_rank_scatter.png
python3 scripts/make_charts.py           # publication charts in assets/charts/
python3 scripts/make_hero_maps.py        # hero choropleths in assets/charts/
python3 tests/test_atlas.py              # validation test suite
```

## Repository structure

```
climate-risk-atlas/
├── STATUS.md    Current project state, verified numbers, next steps
├── data/        Source FEMA files (read-only) + processed extracts
├── analysis/    Rankings, normalization, EAL decomposition, Suffolk case study
├── app/         Interactive atlas web application (static HTML/CSS/JS)
├── assets/      Charts and hero maps (assets/charts/)
├── maps/        Boundary files, geometry patch, geometry notes
├── docs/        Methodology, data dictionary, publish checklist, audits
├── review/      Red Team reports + methodology fixes (adversarial QA)
├── content/     Publication content (published 2026-12-24)
├── tests/       Data and output validation tests + QA reports
└── scripts/     Dataset build, chart, and hero-map scripts
```

## Running locally

The atlas is a static site; no build step or API key is required. From the
repository root:

```bash
python -m http.server 8000
```

Then open <http://localhost:8000/app/> in a browser (HTTP serving is
required so the app can load processed data files).

## Limitations

- **Historical baseline, not a forecast.** Hazard inputs span very
  different periods (hurricane 1851/1949–2024; probability snapshots for
  2023/2024; ice-storm record ending in 2014) and present-day exposure. No
  score here is a climate projection, trend, or event attribution.
- **Modeled, not observed.** EAL is an annualized expectation; any single
  year differs, sometimes dramatically. Absolute flood-damage estimates
  can plausibly vary several-fold under alternative assumptions.
- **Coverage honesty.** 3,144 of 3,232 records are scored; hazard
  denominators vary (coastal flooding score n=500, published EAL n=588 =
  500 with published score values (436 rated + 64 No Rating zero values) + 88 territory; tsunami score n=65). On risk-score surfaces,
  Not Applicable / Insufficient Data / No Rating renders as no-data,
  never as low risk. For combined flood EAL, the 2,644 "Not Applicable"
  counties are labelled inland-only, and the 88 territory counties enter
  on their published EAL values despite having no composite risk score
  and an "Insufficient Data" coastal rating — treat their EAL with extra
  caution.
- **Compound hazards.** Hazard EALs are summed by accounting convention;
  real storms produce surge, rainfall, river flooding, and wind jointly,
  overlap can double-count, and cascading failures sit largely outside the
  accounting. "Combined flood" here excludes hurricane-attributed flood
  damage and follows the single project convention above: defined for
  all 3,232 counties (inland everywhere; coastal where published for 588
  counties; 2,644 "Not Applicable" counties inland-only), totalling
  $66.3B/yr nationally as the exact sum of published values, with extra
  caution for the 88 territory counties (no composite risk score;
  coastal rating "Insufficient Data").
- **County aggregation.** Within-county variation is invisible at this
  resolution; tract-level analysis is the next analytical step.
- **App QA and accessibility residuals (owner-accepted 2026-12-24).**
  The interactive app is DOM-tested (jsdom) with a static accessibility
  audit; real-browser visual QA (desktop and ~390 px) is still pending,
  so rendered layout, keyboard/focus operation, and screen-reader
  behaviour are unverified and layout on some screens may be imperfect.
  Colour is not the only encoding (numbered legend, rating words, exact
  values via search/card), but the map ramp is not colourblind-safe as
  a standalone encoding and no WCAG conformance is claimed; text
  contrast passes AA by computation. Record: `docs/publish_approval.md`.

## Attribution and terms

This product uses the Federal Emergency Management Agency's National Risk Index
dataset API or downloadable datasets but is not endorsed by FEMA. The Federal
Government or FEMA cannot vouch for the data or analyses derived from these data
after the data have been retrieved from the Agency's website(s).

Source citation: Federal Emergency Management Agency (FEMA), *National Risk
Index*, December 2025 release (version 1.20), county table
(`NRI_Table_Counties.csv`, SHA-256 above), accessed 2026-12-23 from
<https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>.
Social Vulnerability data derive from the U.S. Census Bureau's Community
Resilience Estimates; Community Resilience data derive from the University
of South Carolina Hazards and Vulnerability Research Institute's 2020
Baseline Resilience Indicators for Communities (BRIC), in a FEMA-modified
version. FEMA/DHS logos and seals are not used.

## Status and roadmap

Approved for publishing by the owner on 2026-12-24 (GitHub, Medium,
ArcGIS StoryMaps, LinkedIn short post, X if the account check allows);
publication itself happens platform by platform in the order in
`docs/publish_checklist.md`, and live URLs are recorded there as each
surface is verified. Thirteen Red Team rounds recomputed every headline
correct (suite 45/45; round 6 verified the double-rounding fix closed
by exhaustive recomputation, 0/57,314 mismatches). Accepted residuals,
not closed items: no real-browser visual QA yet (jsdom/static evidence
only, claims downgraded accordingly) and the documented accessibility
residual — see `docs/publish_approval.md`. First post-publication task:
real-browser QA (desktop + ~390 px) on the frozen build; any
layout-breaking reader report removes or annotates the app link until
fixed and re-QA'd.

## Licence

Code: MIT (`LICENSE`). Written content, charts, and maps: CC BY 4.0
(`LICENSE-CONTENT.md`). Both Copyright (c) 2026 Rana Haddad. FEMA source
data is not relicensed and the raw table is not redistributed here.
