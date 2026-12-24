# Methodology Round 3 — Acceptance-Condition Map (Red Team Round 2, Conditions 1–8)

**Project:** U.S. Climate & Flood Risk Atlas
**Date / snapshot:** 2026-12-23, state verified ~17:03 UTC. Parallel agents
were actively editing `app/`, `scripts/`, `analysis/`, and `content/` during
this review; every status below must be re-verified by the round-3 Red Team
against the final snapshot, not trusted from this document.
**Scope of this agent's edits:** `docs/methodology.md`,
`docs/data_dictionary.md`, `requirements.txt` (new), and this file. Nothing
else was edited; fixes belonging to other files are recorded as pending with
their owner file.
**Overall:** documentation contradictions (N4) are resolved and the
reproducibility/accessibility evidence now exists, but **no acceptance
condition is fully closed yet** — each has a named residual. Publishing
remains blocked until the round-3 Red Team verifies 1–8 on a frozen snapshot.

## What changed in the docs this round (N4)

Verified against `app/index.html` as it stands: the app's map metrics are
exactly **Risk score / EAL total / EAL per capita**. There is **no EAL-rate
(loss-rate) view and no state-percentile view**; `docs/methodology.md` §2/§4
and `docs/data_dictionary.md` §2–§4 previously implied both existed ("the
atlas uses both views", "labels any state-percentile view explicitly") and
now state plainly that neither exists, that `ALR_*`/`*_SPCTL` are documented
source fields only, and that EAL per capita (per resident) must not be
conflated with a loss rate (per exposed dollar). Also corrected: "Social
Vulnerability (SoVI)" label removed (v1.20 uses Census Community Resilience
Estimates, not SoVI/SVI); sensitivity-companion and boundary/geometry claims
rewritten to match what exists (GENZ2024 patch integrated in the app,
`geoAlbersUsaTerritories` with disclosed fallback, hero maps omit
GU/VI/AS/MP on-map); component-split status stated as implemented in
`counties.json` + app report card, not yet in every static chart.

**`RISK_SPCTL` anomaly note is now identical in both docs**
(`docs/methodology.md` §4, `docs/data_dictionary.md` §2): dictionary defines
it as composite state percentile; v1.20 values duplicate national
`RISK_SCORE` exactly for all 3,144 scored counties; Suffolk stored 97.3 =
national percentile (rank #85 of 3,144), true NY state percentile would be
91.9; field quarantined, use `RISK_SCORE` only; proof in
`review/methodology_fixes.md` §0; definition source cited to FEMA's dataset
page <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>.

**Reproducibility added** (`docs/methodology.md` §9 + `requirements.txt`):
source URL (FEMA dataset page above); access/verification date 2026-12-23
with the honest caveat that the original download date was not recorded;
SHA-256 of `data/NRI_Table_Counties.csv` computed this round —
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
(plus zip/dictionary/hazard-info hashes); pinned direct dependencies verified
installed (Python 3.12.3; `matplotlib==3.6.3`, `numpy==1.26.4`,
`pandas==2.1.4` — local build reports `2.1.4+dfsg` — `scipy==1.11.4`; app JS
exact-version CDN: `d3@7.9.0`, `topojson-client@3.1.0`,
`d3-geo-projection@4.0.0`, `d3-composite-projections@2.0.0`); script
inventory with inputs/outputs/run order and per-script status; binding
rounding rule (percentiles ≤1 dp, money 3 s.f., ranks with denominator,
shares ≤1 dp with denominator, exact dollars only in labelled audit tables)
including the ≥99.9 tie note (4 counties; Los Angeles exactly 100.0, Cook
99.97 → both display "100.0" at 1 dp).

**Accessibility check added** (`docs/methodology.md` §10): WCAG 2.x contrast
ratios computed from the actual hex palettes in `app/index.html`,
`scripts/make_charts.py`, `scripts/make_hero_maps.py`,
`analysis/normalization_analysis.py`, plus protanopia/deuteranopia/
tritanopia simulation (3×3 sRGB matrices, CIE76 ΔE between adjacent ramp
steps). Headline results, honestly stated: text mostly passes (app ink
15.9:1, muted 8.5:1, chart/hero text 5.7–17.3:1, rating badges 5.7–8.6:1);
failures — faint text on panels 4.4:1 (< AA 4.5:1), pressed metric toggle
3.8:1, every choropleth ramp's adjacent steps 1.2–2.4:1 (< 3:1 non-text),
darkest ramp steps 1.4–2.5:1 vs background, app ramp luminance
non-monotonic (peaks at yellow, falls to red) with the green→yellow→orange
segment weakest under red–green simulation (adjacent ΔE ≈5–7), purple
Insufficient-Data hatch stripes 2.3:1 (dark stripe 1.7:1 vs background) vs
grey Not-Applicable hatch 3.0:1. Verdict recorded in the docs: **not
colourblind-safe as a standalone encoding**; legends with numeric ranges,
rating words, search/report cards, and angled hatching are the mitigations;
a validated perceptually uniform ramp is the recommended fix (owners:
`app/index.html`, chart scripts). This is a computed check, not a user test
or a conformance claim.

## Condition-by-condition map

| # | Condition (round 2) | Status | Evidence | Residual / owner |
|---|---|---|---|---|
| 1 | Original layer (tract overlay, independent comparison, or documented sensitivity) + Methods separating "FEMA did" from "I did", surfaced in README + drafts | **OPEN** (substance largely built) | Sensitivity route taken: `analysis/sensitivity_analysis.py` → `analysis/sensitivity.json` + `assets/charts/sensitivity_rank_scatter.png` (ranking basis, hazard scope, EAL composition, rating-vs-percentile; pairwise-complete, no `fillna(0)`, `RISK_SPCTL` never read), on top of `analysis/normalization_*` and `analysis/eal_decomposition.*`. Drafts in `content/*.md` now surface sensitivity/normalization/components. Rationale: GAO-26-107894 found FEMA did not consistently publish sensitivity analyses (<https://www.gao.gov/products/gao-26-107894>); OECD/JRC composite-indicator handbook requires uncertainty/sensitivity analysis (<https://doi.org/10.1787/9789264043466-en>); NRI is by design a relative baseline (Zuzak et al. 2022, <https://doi.org/10.1007/s11069-022-05474-w>) | `analysis/sensitivity_findings.md` narrative does not exist yet (script references it); README surfaces none of it (0 mentions of sensitivity/per-capita/components at snapshot); explicit "FEMA did / I did" Methods split still to be written into README + findings. Owners: `README.md`, `analysis/sensitivity_findings.md` (new). No tract/NFHL or independent-source layer — sensitivity is the chosen route and must be claimed as such, not as validation |
| 2 | `RISK_SPCTL` eliminated from every output/pipeline; docs contradiction resolved with cited FEMA source or anomaly note in both | **OPEN** (docs closed; one stale output) | Identical anomaly note in `docs/methodology.md` §4 + `docs/data_dictionary.md` §2 with FEMA citation (above). Pipeline purged at snapshot: `scripts/build_county_dataset.py` exports `RISK_SCORE` only + EAL components; `app/index.html`, `scripts/make_charts.py`, `scripts/make_hero_maps.py`, `analysis/compute_rankings.py`, `analysis/sensitivity_analysis.py` no longer read it (remaining mentions are quarantine documentation / equality audit in `analysis/suffolk_case_study.py`) | `analysis/national_findings.md` is a pre-fix output still headed "Top 25 counties by overall risk percentile (RISK_SPCTL)" — regenerate from the fixed script before quoting. Owner: `analysis/compute_rankings.py` rerun → `analysis/national_findings.md` (+ `analysis/top_rankings.json` check) |
| 3 | Every percentile carries definition + rating + denominator; every absolute-EAL ranking paired with a normalized view; every EAL display shows the 3-component split or is labelled buildings-only (incl. app cards + all charts) | **OPEN** | App: runtime denominators per hazard, percentile definition, rating words, EAL-per-capita metric with county median, report-card component split from `counties.json` (`ealBuildings`/`ealAgriculture`/`ealPopulationEquiv`/`ealPopulationPersons`, nulls never $0). Drafts carry definitions/denominators/splits. Charts regenerated 2026-12-23 ~17:02 UTC from fixed `make_charts.py` | "Every" not yet verifiable: README percentile/coverage wording still pre-fix; `analysis/national_findings.md` + Suffolk tables still unpaired/undefined in places; regenerated charts not visually audited by this agent for split/denominator presence. Owners: `README.md`, `analysis/*.md`, chart visual QA |
| 4 | Coverage honesty: README/meta 3,144/3,232; app renders territories or states they are not shown; 11 unmapped / 10 orphan geometries flagged or patched | **OPEN** (app closed; README open) | App: subtitle + coverage note "3,144 of 3,232 scored"; GENZ2024 patch merged (`maps/missing_counties.geojson`, superseded polygons dropped); `geoAlbersUsaTerritories` insets with disclosed fallback message; hero maps state GU/VI/AS/MP omission on-map. Docs §8 rewritten to match | README still claims hazard risk "for all 3,232 counties" and "97th percentile" without adjacent definition/denominator. Owner: `README.md`. Visual browser QA of insets/patch still required (no screenshot evidence in repo) |
| 5 | `fillna(0)` removed; NA/Insufficient never $0; Suffolk chart regenerated; combined-flood rank under one stated denominator; Suffolk case study corrected (#85 of 3,144, delete "quintile-style") | **OPEN** | `scripts/make_charts.py` no longer contains `fillna(0)` or `RISK_SPCTL`; charts incl. `suffolk_hazard_profile.png` regenerated ~17:02 UTC. Denominator convention documented in `docs/data_dictionary.md` §6 (blank coastal = inland-only + flagged, never silent $0) | `analysis/suffolk_case_study.md` still contains "#85 of 3,232" (×2), "quintile", and the "#33" combined-flood rank at snapshot. Owners: `analysis/suffolk_case_study.py` → `.md`/`.json`. Regenerated Suffolk chart needs visual confirmation that NA/Insufficient no longer read $0 |
| 6 | Reproducibility: README source URL, access date, SHA-256, pinned requirements; rounding rule applied (no exact-dollar / 2-dp-percentile publishable tables); uncertainty section in each draft | **OPEN** (docs closed; README open) | `docs/methodology.md` §9 (source URL, access date with caveat, SHA-256 `f6640493…ab50`, script inventory/run order, rounding + tie rule) and `requirements.txt` (pinned, verified installed) now exist. Drafts contain uncertainty language; app rounds and states no intervals are published. Basis: flood-EAL uncertainty literature cited in `review/methodology_fixes.md` §1.7/§8 | README still has no source URL/access date/SHA-256/requirements pointer; analysis tables still contain exact-dollar and 2-dp values that must be labelled audit-only or rounded before any publishable reuse. Owners: `README.md`, `analysis/*.md` |
| 7 | Exact FEMA attribution + non-endorsement on every publishable surface; placeholders replaced; stale checklists/README updated; docs claim only features that exist | **OPEN** (docs/drafts/app largely closed) | Exact wording ("This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA…") present in `docs/methodology.md` §12, `docs/data_dictionary.md` §7, `README.md`, all four `content/*.md`, and `app/index.html` at snapshot; `[INSERT …]` placeholders and "TO PRODUCE" gone from drafts; docs feature claims corrected this round (N4) | Chart-image attribution lines not verified by this agent (regenerated PNGs need visual check); README roadmap/structure still stale. Owners: chart visual QA, `README.md` |
| 8 | Documented contrast/colourblind check of chart ramps + app hatching; tie note where ≥99.9 counties are ranked | **OPEN** (check documented; fixes + surfacing pending) | Full computed check in `docs/methodology.md` §10 (ratios + CVD simulation above, failures stated, "not colourblind-safe standalone" verdict). Tie note in `docs/methodology.md` §9: 4 counties ≥99.9, Los Angeles exactly 100.0, Cook 99.97, Harris 99.94, Riverside 99.90; 1-dp display creates apparent ties | Palette fixes not yet made (faint-on-panel 4.4:1, toggle 3.8:1, adjacent ramp steps <3:1, purple hatch 2.3:1) — owners `app/index.html`, `scripts/make_charts.py`, `scripts/make_hero_maps.py`; tie note must travel to README/drafts/rankings wherever top counties are ranked — owners `README.md`, `content/*.md`, `analysis/*.md` |

## Pending fixes by owner file (not edited by this agent)

- `README.md` — coverage/percentile wording (3,144/3,232 + definition +
  rating), surface original analyses, reproducibility block (source URL,
  access date, SHA-256, requirements), exact-attribution already present,
  roadmap refresh, tie note. (Conditions 1, 3, 4, 6, 7, 8)
- `analysis/sensitivity_findings.md` (new) — narrative Methods with
  "FEMA did / I did" separation. (Condition 1)
- `analysis/national_findings.md` (+ `top_rankings.json`) — regenerate from
  fixed `compute_rankings.py`; remove `RISK_SPCTL` heading/wording, add
  denominators + normalized companions or label audit-only. (2, 3, 6)
- `analysis/suffolk_case_study.py` → `.md`/`.json` — #85 of 3,144, delete
  "quintile-style", one stated combined-flood denominator, hazard-table
  denominators. (3, 5)
- `app/index.html` — palette fixes (faint text, pressed toggle, ramp,
  purple hatch) or documented acceptance; visual QA evidence. (8, 4)
- `scripts/make_charts.py` / `scripts/make_hero_maps.py` — ramp contrast;
  confirm attribution/denominator/split text on regenerated PNGs visually.
  (3, 7, 8)
- `content/*.md` — tie note where top counties ranked; final Red Team pass
  on frozen text before any posting. (8, 7)

## Sources (only citations already established in `review/methodology_fixes.md`)

- FEMA. *National Risk Index Data* (v1.20, December 2025).
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
- FEMA. NRI RFI response (Federal Register): historic/probabilistic basis;
  does not account for future climate conditions.
  <https://www.regulations.gov/document/FEMA-2023-0009-0001>
- Zuzak, C., et al. (2022). The National Risk Index. *Natural Hazards*
  114:2331–2355. <https://doi.org/10.1007/s11069-022-05474-w>
- U.S. GAO (2026). *Disaster Risk: Improvements Needed to Enhance FEMA's
  National Risk Index* (GAO-26-107894).
  <https://www.gao.gov/products/gao-26-107894>
- OECD/European Commission JRC (2008). *Handbook on Constructing Composite
  Indicators*. <https://doi.org/10.1787/9789264043466-en>
- Full bibliography (Cutter, Kerr et al., de Moel et al., DOT VSL, compound
  flooding): `review/methodology_fixes.md` §11; `docs/methodology.md` §11.

---

## Round-3 follow-up (2026-12-23, later snapshot) — accessibility fix + sensitivity slots

**Scope of this follow-up agent's edits:** `app/index.html`, the four
`content/*.md` drafts, and this file only. Statuses below were re-verified
against the actual files at this snapshot; "ready for Red Team verification"
is deliberately not "closed" — only the round-3 Red Team on a frozen
snapshot closes a condition. The condition table above is superseded by the
revised table in this section. `docs/methodology.md` §10 still describes the
pre-fix app palette and is now stale for the app (owner: `docs/`).

### Accessibility fix in `app/index.html` (computed, WCAG 2.x ratios)

Method as in `docs/methodology.md` §10: relative-luminance contrast
`(L1+0.05)/(L2+0.05)`, AA 4.5:1 normal text, 3:1 large text / meaningful
graphical elements; CVD by 3×3 sRGB simulation matrices + CIE76 ΔE between
adjacent ramp steps. Computed check, not a user test or conformance claim.

| Element | Before | After | Verdict |
|---|---:|---:|---|
| Faint text `--faint` on panel2 `#132747` (worst panel) | `#6e87a0` = 4.0:1 (4.4:1 on panel `#101f3a`) | `#8aa3ba` = **5.7:1** (6.3:1 panel, 6.9:1 page bg, 6.5:1 chip bg) | AA pass |
| Pressed metric toggle | `#eafffa` on `#15917b` = 3.8:1 | `#04241f` on `--teal #2dd4bf` = **8.8:1**, bold + inset ring (non-colour state cue; same treatment on pressed hazard/flood chips) | AA pass |
| Chip `n=` small text | 75% opacity (contrast diluted) | full opacity | AA pass |
| Insufficient-Data hatch stripes | `#c026d3`/`#581c87` = 2.3:1 (dark stripe 1.6:1 vs map bg) | `#f0abfc`/`#701a75` = **5.7:1** (light stripe 9.9:1 vs map bg), −45° angle kept | ≥3:1 pass |
| Not-Applicable hatch stripes | `#aeb6c2`/`#596273` = 3.0:1 | `#c3cad4`/`#4b5563` = **4.6:1** (light stripe 10.5:1 vs map bg), +45° angle kept | ≥3:1 pass |
| Flood bar gradient dark end vs track | `#0369a1` = 2.9:1 | `#0284c7` = **4.2:1** | ≥3:1 pass |
| Choropleth ramp adjacent steps | 1.23–2.43:1, min 1.23:1 | 1.41–1.95:1, **min 1.41:1**; steps vs map bg 1.37/2.06/4.02/5.94/8.40/5.81/3.47:1 | Improved; still <3:1 (see impossibility note) |
| Ramp adjacent ΔE under CVD simulation (min) | protanopia 4.6, deuteranopia 7.0, tritanopia 11.8 | protanopia **7.2**, deuteranopia **8.2**, tritanopia 10.4 | Improved where it was weakest (red–green) |
| Legend swatch borders | white 18% | white 45% | Stronger graphical separation |
| County borders | dark navy 55% (invisible on dark bins) | light 30%, 0.4px; hover/selected white | Visible on dark and light bins |

New ramp: `#1b3358 → #0b5563 → #0d8a6a → #57a773 → #c9b458 → #e07a3f →
#d62828` (navy/teal identity kept; luminance still peaks at the amber step
and falls to red, so greyscale order of the top bins is not monotonic —
stated honestly, not hidden).

**Why adjacent 3:1 is not claimed:** six adjacent steps at ≥3:1 each would
require an end-to-end luminance ratio of 3⁶ = 729:1; the maximum contrast
available in sRGB is ~21:1. No 7-bin (indeed no >3-bin) ramp can meet
adjacent 3:1 throughout, so the feasible fix is maximum separation plus
non-colour encoding, which is now: legend bins **numbered 1 (lowest) to 7
(highest) with numeric ranges** and an explicit "colour alone does not
identify a bin" note; tooltips, search, report cards and the ranking list
give exact value + FEMA rating word; Not-Applicable/Insufficient-Data use
opposite-angle hatching plus legend wording; pressed states use bold +
inset ring, not colour alone; focus outline unchanged. Remaining graphical
residuals: darkest two ramp steps are 1.37:1 and 2.06:1 against the map
background (county/state borders carry separation), and chart/hero-map
ramps in `scripts/make_charts.py` / `scripts/make_hero_maps.py` were not
changed by this agent (not its files) — their adjacent steps remain
1.2–2.4:1 per §10.

Also fixed in the app while verifying: the "Social Vulnerability Index
(SoVI)" mislabel (footer, report card, JS source line) now reads social
vulnerability from Census Community Resilience Estimates in v1.20, not
SoVI/SVI, matching `docs/`. JS verified: extracted inline script passes
`node --check`; `grep riskPercentile app/index.html` = no matches.

### Sensitivity slots filled in all four drafts

All `*[slot: …]*` placeholders in `content/linkedin_post.md`,
`content/medium_article.md` (new Finding 4), `content/github_release_notes.md`,
and `content/storymaps_outline.md` (new Scene 8B + Scene 10) now carry real
numbers from `analysis/sensitivity_findings.md`, with DRAFT status,
denominators, and the exact FEMA attribution/non-endorsement wording
retained in each file. Robust: composite vs EAL-only ρ = 0.963, 91/100
shared top-100 (n = 3,144 scored); Suffolk top-100 in all
fatality-equivalence scenarios (#50–#79 of 3,232; flood share 61.2%–77.2%);
top-100 concentration ≈42%–44% under all variants. Fragile: national total
$113B–$194B/yr across the $0–double $13.7M-rate range; Suffolk rank flip
#85 of 3,144 / #68 of 3,232 (absolute) → #3,129 of 3,232 per resident →
#3,201 of 3,232 per $1B building value; per-resident leaderboard
small-denominator fragility (90/100 leaders <10,000 residents). Each draft
states this is choice sensitivity only, not FEMA model uncertainty and not
independent validation. Drafts also normalised `$153.8B` → `$154B`
(3 s.f. rounding rule).

**New conflict flagged (not resolved — owners outside this agent's files):**
combined-flood rank denominator. Sensitivity primary convention excludes
the 88 Insufficient-Data territories (coastal unknown, not zero): Suffolk
**#33 of 3,144 scored**. `README.md` and `analysis/suffolk_case_study.md`
use a different stated convention (defined for all 3,232, coastal added
only where published): **#33 of 3,232**. Same rank, incompatible
denominators — exactly the trap `sensitivity_findings.md` §3 warns about.
One convention must win project-wide before publishing; each draft's
checklist now carries this item. Sensitivity script's single
`CFLD_EALT.fillna(0)` (line 313) is the explicitly-labelled rejected
convention computed to demonstrate the trap, not a pipeline leak.

### Revised condition table (supersedes the table above)

| # | Status at this snapshot | Evidence verified | Residual / owner |
|---|---|---|---|
| 1 | **Ready for Red Team verification** | `analysis/sensitivity_findings.md` exists with "FEMA did / I did" Methods (§7), robust-vs-fragile audit (§6); README surfaces sensitivity + normalization + decomposition with FEMA/atlas split; all four drafts now surface sensitivity with real numbers (above). Basis unchanged: GAO-26-107894, OECD/JRC handbook, Zuzak et al. 2022 | No tract/NFHL or independent-source layer — sensitivity route must be claimed as such, not validation. Combined-flood denominator conflict (above) touches one headline rank |
| 2 | **Ready for Red Team verification** | `analysis/national_findings.md` regenerated: heading "Top 25 counties by overall risk score (RISK_SCORE, n=3,144 scored)"; grep of `scripts/`, `app/`, `analysis/*.py` finds `RISK_SPCTL` only in quarantine documentation, never read; identical anomaly note in both docs with FEMA citation | Red Team to confirm no stale output (e.g. `top_rankings.json` audit section labelling) on frozen snapshot |
| 3 | **OPEN** (substance built) | App: runtime denominators, percentile definition, rating words, EAL-per-capita with median, report-card 3-component split from `counties.json` (verified fields present, Suffolk components sum to total); national/Suffolk findings carry denominators, per-capita companions, B/P/A splits; drafts carry definitions/denominators/splits; charts regenerated 2026-12-23 17:02–17:05 UTC | "Every" still not visually audited: regenerated chart PNGs need visual check for split/denominator presence on-image. Owner: chart visual QA |
| 4 | **OPEN** (coverage built; QA + stale text) | README: 3,144 of 3,232 + definition + rating; app: GENZ2024 patch merged, `geoAlbersUsaTerritories` insets with disclosed fallback, coverage note; hero maps draw 3,232/3,232 with on-map coverage footer (script-verified) | No visual browser QA evidence (insets/patch/mobile); README still says geometry-patch "integration into the app still pending" and roadmap repeats completed purge/sensitivity work — stale. Owners: browser QA, `README.md` |
| 5 | **OPEN** (one convention conflict) | No pipeline `fillna(0)` (only labelled rejected-convention demo + policy statements); Suffolk case study corrected: #85 of 3,144, "ratings are not quintiles", hazard denominators; charts regenerated | Combined-flood rank under two incompatible stated denominators (#33 of 3,144 sensitivity vs #33 of 3,232 README/Suffolk) — condition requires one. Owners: `README.md`, `analysis/suffolk_case_study.py`, `analysis/sensitivity_analysis.py` (agree one convention, regenerate). Suffolk chart NA/Insufficient ≠ $0 still needs visual confirmation |
| 6 | **Ready for Red Team verification** (minor stale text) | README reproducibility table: source URL, accessed 2026-12-23, SHA-256 `f6640493…ab50`; `requirements.txt` pinned; rounding rule applied in app/drafts/findings (raw values only in labelled audit sections); uncertainty section in every draft | README sentence "Pinning the remaining build/chart dependencies is on the roadmap" is stale now that `requirements.txt` exists. Owner: `README.md` |
| 7 | **OPEN** (two residuals) | Exact FEMA attribution/non-endorsement verified in app, README, both docs, all four drafts; chart/hero/sensitivity scripts embed it; placeholders are honest link placeholders only; app SoVI mislabel fixed this follow-up | Normalization charts (`norm_concentration_curve.png`, `norm_rank_shift.png`, older 16:01 UTC) come from a script with no attribution string — regenerate with exact wording or do not attach. README roadmap/structure stale (condition 4). Owners: `analysis/normalization_analysis.py`, `README.md` |
| 8 | **OPEN** (app fixed; chart ramps + QA pending) | App accessibility fixed and recomputed (table above): all text ≥4.5:1, hatches/bars/pressed states ≥3:1, ramp separation and red–green CVD ΔE improved, non-colour encoding strengthened (numbered legend bins); adjacent-3:1 impossibility for 7 bins documented in code + here. Tie note (4 counties ≥99.9, Los Angeles exactly 100.0) present in README, drafts, national findings | Chart/hero ramps unchanged (adjacent 1.2–2.4:1, owners `scripts/make_charts.py`, `scripts/make_hero_maps.py`); `docs/methodology.md` §10 stale for app palette; no visual/user accessibility test. Honest verdict unchanged: not colourblind-safe as a standalone encoding anywhere; mitigations are labels/patterns/exact values |

### Pending fixes by owner file (updated)

- `README.md` — remove stale "integration still pending" / roadmap /
  pinning sentences; adopt the single combined-flood convention. (4, 5, 6, 7)
- `analysis/suffolk_case_study.py` + `analysis/sensitivity_analysis.py` —
  agree one combined-flood denominator, regenerate outputs. (5)
- `analysis/normalization_analysis.py` — exact FEMA attribution on both
  normalization charts; regenerate PNGs. (7)
- `scripts/make_charts.py` / `scripts/make_hero_maps.py` — ramp contrast
  improvement mirroring the app fix, or documented acceptance; visual QA
  of all regenerated PNGs (split/denominator/attribution on-image, NA ≠ $0). (3, 5, 7, 8)
- `docs/methodology.md` §10 — refresh app palette numbers to post-fix values. (8)
- Browser visual QA of app (territory insets, patch, mobile, legend) with
  screenshot evidence. (4, 8)
- Round-3 Red Team on frozen snapshot before any posting; user approval
  still required for all external publishing.
