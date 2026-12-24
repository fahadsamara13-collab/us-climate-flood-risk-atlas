# Methodology Round 4 — Publication-Grade Standards and Acceptance Map

**Project:** U.S. Climate & Flood Risk Atlas
**Agent / scope:** A10, methodology repair. This file only; no surface was
edited. Fix agents own the surfaces named in §8; the Red Team verifies
against the standards below.
**Snapshot read:** `STATUS.md`, `review/red_team_round3.md`,
`review/methodology_round3.md`, `docs/methodology.md` (2026-12-23), plus a
read-only recomputation from `data/NRI_Table_Counties.csv` for §1.
**Status of this note:** a standard to verify against, not evidence that any
condition is closed. Nothing here authorizes external publishing.

## 0. Headline finding: one load-bearing premise is unsupported

The current project convention ranks Suffolk's combined flood EAL
**#33 of 3,144 scored counties** on the stated ground that the 88
"Insufficient Data" territory counties' coastal-flood EAL is *unknown* and
must not be treated as zero (e.g. `docs/methodology.md` §6, all four
`content/*.md` drafts). **That premise is false in the pinned data.**
Recomputed from `data/NRI_Table_Counties.csv` (3,232 rows):

- All 88 unscored counties **have** published `IFLD_EALT` and `CFLD_EALT`
  values (coastal EAL is published for 588 counties = 500 scored + 88
  unscored), a published `EAL_VALT`, and a published `EAL_SCORE`
  (3,232 of 3,232). What they lack is `SOVI_SCORE` and `RESL_SCORE`
  (0 of 88), hence no `RISK_SCORE` (3,144 of 3,232). Their hazard *risk*
  ratings read "Insufficient Data" because the risk value needs the
  vulnerability/resilience adjustment — not because flood EAL is missing.
- Suffolk's combined flood EAL (≈$219M/yr) ranks **#33 under both
  universes**; no territory county displaces it. The choice therefore
  changes totals and shares (combined flood $65.9B/yr = 43.9% of
  scored-county EAL vs $66.3B/yr = 43.1% of all-record EAL), not Suffolk's
  rank.
- A related arithmetic slip to fix wherever it appears: within the 3,144
  scored counties, coastal EAL is published for **500** counties, not 588
  (588 is the all-record count).

§1 gives the defensible decision. Either universe can be published, but
only with a truthful rationale; "coastal EAL unknown" must be deleted
everywhere it appears, because a knowledgeable reviewer can falsify it
from the same CSV in one minute. This is exactly the class of defect the
Red Team exists to catch, and it currently sits in the project's most
repeated sentence.

## 1. Combined-flood rank universe: estimand first, denominator second

### 1.1 Missing-data taxonomy applied to this dataset

Rubin's typology (Rubin 1976; Little & Rubin, *Statistical Analysis with
Missing Data*) classifies missingness by what the probability of being
missing depends on: **MCAR** (nothing, observed or unobserved), **MAR**
(observed data only, conditional on which it is independent of the missing
values), **MNAR** (the missing values themselves, even after conditioning).
MAR vs MNAR is untestable from observed data alone; the mechanism must be
argued from how the data were produced. Three distinct states in the NRI
county table must never be conflated:

| State | Example here | Correct treatment |
|---|---|---|
| **Structural not-applicable** | 2,644 scored counties rated "Not Applicable" for coastal flooding; `CFLD_EALT` blank because the hazard does not apply (no coast) | Contributes no coastal component to a combined-flood sum. This is a *defined* absence, not an imputed zero — but it must be labelled ("inland only; coastal not applicable"), because readers cannot distinguish it from missingness unaided |
| **Published value, unpublished score** | 88 territory counties: flood EAL values present; `SOVI/RESL/RISK` scores absent because the social-vulnerability/resilience inputs do not cover them | The EAL quantity exists and may be ranked/summed as EAL. The composite *risk* quantity does not exist and must be shown as no-data (hatched), never as zero or low risk |
| **Placeholder / no-rating** | 64 scored counties with coastal risk score exactly 0.0 and "No Rating" | No-data for score purposes. A stored 0.0 here is a sentinel, not a measurement; ranking it as lowest risk is an error |

None of these is MCAR. Territory missingness is deterministic given
geography (missingness depends on an observed variable, territory status,
and plausibly on unobserved vulnerability/resilience levels — an
MNAR-flavoured, by-design coverage gap). That is precisely why
**unknown ≠ zero** as a general rule: substituting zero asserts the
strongest possible value claim (no loss, no risk) for the units about
which least is known, biases totals downward, manufactures bottom ranks,
and — for a screening product — systematically deprioritizes exactly the
places the data system failed to cover. `fillna(0)` on a genuinely missing
component is therefore banned in this project (Red Team condition 5), and
any exception must be a labelled demonstration of the rejected convention,
never a pipeline step.

### 1.2 The decision

A rank is meaningless without its **estimand**: the quantity ranked and
the universe over which the ordering is defined. Denominator discipline
means (i) the universe is chosen *before* looking at which form flatters
the headline, (ii) it is named in the same breath as every rank
("#33 of N", never a bare "#33"), (iii) totals/shares quoted beside the
rank use the *same* universe, and (iv) one convention holds on every
surface, including chart footers and map colouring.

Applied here, there are two coherent estimands and one incoherent one:

- **(A) EAL estimand — recommended.** Combined flood *EAL* is defined for
  all 3,232 records (inland value everywhere; coastal value where
  applicable/published). Rank: **#33 of 3,232**. This is consistent with
  every other EAL rank the project already publishes over 3,232 (total EAL
  #68, inland #40, per-capita #3,129), and with the national totals
  ($154B/yr, combined flood $66.3B/yr = 43.1%) computed over all records.
  Territories are included in an EAL ranking because their EAL is known;
  they remain hatched no-data on any *risk-score* surface.
- **(B) Scored-universe estimand — publishable if honestly framed.**
  Restrict to the 3,144 counties with a composite score, e.g. for
  comparability with percentile statements. Rank: **#33 of 3,144 scored
  counties**, totals $65.9B/yr = 43.9% of *scored-county* EAL. The
  rationale must be stated as a universe restriction ("ranked among
  counties FEMA scores"), **not** as missing coastal data. Every
  "national" total beside it must be re-labelled scored-universe, and the
  flood hero map must not colour the 88 excluded counties by the very
  quantity the convention excludes them from.
- **(C) Incoherent — current state, must not publish.** 3,144 denominator
  justified by a false missingness claim, mixed with 3,232 totals and a
  flood map that colours all 3,232. This fails on truthfulness before it
  fails on consistency.

**Recommendation: adopt (A)** and delete the unknown-coastal rationale
project-wide; it is the estimand the rest of the atlas already uses, it
needs no special pleading, and the sensitivity analysis can then report
(B) as a robustness check (rank unchanged at #33; share moves 43.1% →
43.9%) instead of as the headline. If the manager instead freezes (B) to
preserve round-4 surface work, §8 condition 5 evidence must include the
corrected rationale and re-labelled totals — the Red Team should reject
(B)-with-false-rationale exactly as firmly as (C). What is not negotiable
under either choice: no surface may state or imply that territory flood
EAL is unknown/zero, and no rank may appear without its denominator.

## 2. EAL composition and fatality-equivalence (VSL)

EAL sums three unlike quantities: building damage, agricultural loss, and
**population equivalence** — expected fatalities/injuries
(fatality-equivalents/yr) monetized at $13.7M per fatality-equivalent
(2024 base year; recoverable in-table as `EAL_VALPE / EAL_VALP`).
Nationally ≈$154B/yr = buildings ≈$108B (70.4%) + population equivalence
≈$40.7B (26.5%, ≈2,970 fatality-equivalents/yr) + agriculture ≈$4.82B
(3.1%). A quarter of the headline "loss" is therefore monetized
deaths/injuries, and for some hazard-county cells it is essentially all of
it (Suffolk heat wave: $6.73M/yr, of which buildings $9/yr).

**Interpretation and ethics.** The value of a statistical life is a
benefit–cost accounting convention: the aggregate willingness to pay for
small reductions in fatality risk that sum to one expected fatality
prevented. U.S. DOT guidance is explicit that this is "not the valuation
of life as such, but the valuation of reductions in risks," applies a
single nationwide value regardless of age/income, and warns the constant
rate breaks down for large (non-marginal) risks; OMB Circular A-4 frames
the same quantity for regulatory analysis. Three consequences bind this
atlas:

1. Population-equivalence dollars are **not** property damage, not cash
   anyone pays or receives, and not a price on any person's life. Any
   sentence that lets a reader take total EAL as "damage" is a defect.
2. Because one rate is applied to all counties, cross-county differences
   in population equivalence reflect modeled fatality-equivalents, not
   differing valuations of residents — say so where the split is shown,
   so the map cannot be read as valuing some communities' lives above
   others'.
3. The rate is a policy parameter, not a measurement: the national total
   is fragile to it ($113B–$194B/yr across the $0–double scenarios in the
   sensitivity analysis) while ranks are comparatively robust. Totals
   must therefore never be quoted without the split, and scenario ranges
   must be labelled as parameter sensitivity, not confidence intervals.

**Component-split reporting standard (binding).** Every EAL figure on a
publishable surface shows, or is immediately accompanied by: total;
buildings; population equivalence **with fatality-equivalents/yr beside
the dollars**; agriculture; the universe/denominator; and the rate
("$13.7M per fatality-equivalent, 2024$") at first use per surface. Where
space genuinely prevents the split (e.g. a choropleth fill), the surface
must label the quantity honestly ("total EAL incl. monetized
fatality-equivalents; 96.4% buildings nationally for combined flood" —
with the correct universe) and point to the split. A claim like "the
split is shown wherever EAL appears" may only be made when it is
literally true on every surface, charts included. Blank/not-modelled
components are `null`/no-data, never $0; a true modeled $0 (e.g. 64
coastal counties) is shown as $0 only with its basis stated.

## 3. Normalization: absolute vs per-capita vs per-building-value

These are different questions, not better/worse versions of one ranking:

- **Absolute EAL ($/yr)** answers "where is the modeled loss concentrated?"
  — the right basis for national totals, mitigation-portfolio scale, and
  concentration statements (top-100 counties ≈42% of EAL). It mechanically
  favours large, wealthy, populous counties.
- **EAL per capita ($/resident/yr)** answers "how large is modeled loss
  relative to population?" It mechanically favours small counties:
  90 of the top 100 per-capita counties have <10,000 residents, so the
  leaderboard is small-denominator fragile and must carry that warning.
- **EAL per building value ($ per $1B exposed)** answers "how loss-prone
  is the exposed stock?" — closest to a loss rate, but it is *not* FEMA's
  `ALR_*` loss rate (which uses hazard-specific exposed value), and must
  never be labelled as such. The app has no loss-rate view; prose must
  not imply one exists.

**Rank-instability reporting standard.** The sensitivity result is the
finding: absolute vs per-capita Spearman ρ = −0.233 with **zero** top-100
overlap; Suffolk moves #68 of 3,232 (absolute) → #3,129 of 3,232
(per-capita) → ≈#3,201 of 3,232 (per building value). Therefore: (i) no
absolute ranking is published without a normalized companion or an
explicit absolute-only warning on the same surface; (ii) every rank names
its basis and denominator ("#68 of 3,232 by total EAL; #3,129 of 3,232 per
resident"); (iii) instability statistics (ρ, top-k overlap, rank ranges
across VSL scenarios) are reported with n and universe, and the
interpretation is stated — disagreement between bases is information
about exposure vs intensity, not an error to be averaged away; (iv) no
single basis is called "the" risk ranking. This follows the OECD/JRC
composite-indicator handbook's requirement that normalisation, weighting,
and aggregation choices be subjected to uncertainty/sensitivity analysis
and that results be presented with their robustness, and it is the gap
GAO-26-107894 identified in FEMA's own practice (sensitivity analyses not
consistently conducted/disclosed for significant methodology changes).
Our sensitivity layer is *choice* sensitivity on published outputs; it is
not a re-run of FEMA's model and must never be described as validating it
(see §7).

## 4. Rounding and significant figures

Modeled EAL has no published confidence intervals in the county table,
and flood-loss research finds absolute expected-annual-damage estimates
can vary several-fold under alternative assumptions even when relative
comparisons are stabler (de Moel et al., cited in `docs/methodology.md`
§11). Displayed precision must not exceed defensible precision:

- Percentiles/scores: **1 decimal maximum**, phrased "percentile 97.3"
  (no ordinal suffix: never "97.3rd percentile"), always with rating word
  and denominator. Tie note travels wherever ≥99.9 counties are ranked:
  4 counties ≥99.9 (Los Angeles exactly 100.0; Cook 99.97; Harris 99.94;
  Riverside 99.90), so 1-dp display manufactures apparent ties at "100.0"
  and "99.9" — no clean "highest county" claim without the note.
- Money: **3 significant figures** ($154B/yr, $193M/yr, $25.3M/yr);
  per-capita to the nearest dollar with basis; population 3 s.f. in prose.
- Shares: **1 decimal maximum with the denominator named** ("68.2% of
  Suffolk's total EAL"); component shares that sum to 100.1% after
  rounding carry a "may not sum due to rounding" note adjacent, not in a
  distant footnote.
- Fatality-equivalents: 2–3 s.f., always "expected … per year."
- Correlations/Gini/concentration shares in publishable text: 2–3 s.f.
  maximum (ρ = −0.233 is acceptable as a computed statistic with n;
  Gini 0.7190 and shares to 2 dp are not).
- Exact dollars / raw floats appear **only** in tables labelled
  audit/raw-source, never in headlines, chart labels, or drafts. One
  formatting function implements the money rule everywhere; a chart that
  rounds differently from the text is a defect. Contrast ratios are not
  rounded up across a threshold (4.499:1 fails 4.5:1, per W3C guidance).

## 5. Accessibility standard for choropleths

Reference points: WCAG 2.2 — SC 1.4.1 Use of Color (colour never the only
means of conveying information), SC 1.4.3 Contrast (Minimum) (4.5:1 normal
text, 3:1 large text), SC 1.4.11 Non-text Contrast (3:1 for graphical
objects needed to understand content, against adjacent colours);
ColorBrewer's tested sequential schemes and colourblind-safe filtering
(Brewer & Harrower) as the cartographic baseline. Binding standard:

1. **Text** ≥4.5:1 everywhere including footers, legends, annotations on
   exported PNGs (not only the app). Current app state (≥5.7:1 text,
   8.8:1 pressed toggle, hatches 4.6–5.7:1) meets this; chart/hero text
   must be recomputed from final hex values after any regeneration.
2. **Non-colour encoding is mandatory**, because adjacent-step 3:1 is
   mathematically impossible for a 7-bin ramp (six steps × 3:1 needs
   729:1 end-to-end; sRGB offers ≈21:1). Required mitigations: legend bins
   numbered with numeric ranges; rating words beside percentiles; exact
   values via tooltip/search/report card/table; no-data distinguished by
   pattern angle + wording, not hue alone; pressed/selected states by
   weight/ring, not colour alone. The impossibility argument excuses
   adjacent-step 3:1; it does not excuse failing to maximize separation
   or to provide the redundant encodings.
3. **CVD honesty.** Report simulated protanopia/deuteranopia/tritanopia
   adjacent-step ΔE (CIE76 or better) for every ramp, app and static
   charts alike, with the weakest pair named. A multi-hue navy→teal→
   amber→red ramp whose luminance peaks mid-scale is not greyscale-ordered
   and is **not colourblind-safe as a standalone encoding**; that verdict
   stays in the docs until a perceptually uniform, CVD-tested sequential
   ramp (e.g. a ColorBrewer sequential scheme validated the same way)
   replaces it. Never claim "colourblind-safe" or "WCAG compliant" from a
   computed check: this is not a user test and not a conformance claim.
4. **Static images** carry their accessibility burden in-image or in
   adjacent alt text/caption: title, universe/denominator, legend ranges,
   no-data meaning, attribution. A PNG detached from its caption (the
   normal fate of a LinkedIn attachment) must still be interpretable.

## 6. Attribution, non-endorsement, reproducibility

**Attribution (exact wording, every publishable surface, including chart
images and analysis docs that leave the repo):**

> This product uses the Federal Emergency Management Agency's National
> Risk Index dataset API or downloadable datasets but is not endorsed by
> FEMA. The Federal Government or FEMA cannot vouch for the data or
> analyses derived from these data after the data have been retrieved
> from the Agency's website(s).

Paraphrases ("not endorsed by FEMA" alone) do not close the condition.
Beside it, each surface separates **"FEMA did"** (hazard frequency/
probability, exposure, loss ratios, EAL, vulnerability/resilience
adjustment, scores, ratings) from **"this atlas did"** (rankings,
denominators, combined-flood grouping, normalization, sensitivity,
visualization) — derived quantities are labelled derived, and no atlas
number is dressed as a FEMA field (the quarantined `RISK_SPCTL` must
never reappear as a colour-by field, including in contributor-facing
notes/snippets).

**Reproducibility checklist (all items evidenced, not asserted):**

- [ ] Source: FEMA NRI v1.20 (December 2025), dataset URL, access/
  verification date (2026-12-23; original download date not recorded —
  stated as such), SHA-256 of every pinned input file.
- [ ] Environment: Python version; `requirements.txt` exact pins matching
  the build environment; app CDN libraries at exact versions.
- [ ] Run order: every script in `scripts/`, `analysis/`, `tests/` listed
  with inputs → outputs, in an order a reader can actually execute to
  rebuild every published number, chart, and map; hand-maintained
  narrative docs flagged as such with the JSON they must be re-checked
  against after any rerun.
- [ ] Determinism/guards: tests assert coverage (3,232 drawn / 3,144
  scored / 88 no-score), component sums, denominator strings, attribution
  presence, and grep guards covering `analysis/*.py` as well as
  `scripts/*.py` and the app (no `RISK_SPCTL` reads, no unlabelled
  `fillna(0)`).
- [ ] Frozen snapshot for Red Team verification: the exact file set
  audited is identifiable; fixes after the freeze restart verification of
  affected conditions.
- [ ] Visual QA evidence: real-browser screenshots (desktop + mobile,
  territory insets, patch counties, legend) stored in the repo. Code
  inspection and jsdom checks are not visual QA.

## 7. What must NOT be claimed

- **Not validation.** Sensitivity/normalization analysis on FEMA's
  published outputs tests interpretive choices; it does not validate
  FEMA's hazard, exposure, or loss models, and no independent data source
  has been compared. Never "validated", "verified against reality", or
  "confirmed" for model outputs — only for arithmetic recomputation.
- **Not prediction / not a climate forecast.** The NRI is a present-day,
  historically informed baseline; FEMA states it does not account for
  future climate conditions, and its technical documentation (per
  GAO-26-107894) warns against using it to predict future outcomes.
  Despite "Climate" in the atlas title, no score is a projection, trend,
  or event attribution; EAL is a long-run modeled average, not next
  year's expected bill, not a premium, not a payout ledger. Cross-version
  score changes mix method/input changes (v1.20 changed the
  social-vulnerability source) and are never a risk trend.
- **Not quintiles.** Risk/EAL ratings are cut from the skewed distribution
  of values (composite: 17 Very High / 162 Relatively High / 420 / 1,200 /
  1,345 Very Low + 88 Insufficient Data), not percentile quintiles; only
  the vulnerability/resilience bands use fixed percentile ranges. Never
  "top quintile", never upgrade Suffolk's "Relatively High" (percentile
  97.3, #85 of 3,144) to "Very High", never read a percentile as a
  probability or a ratio ("twice the score" ≠ twice the risk).
- **Not SoVI/SVI.** v1.20 social vulnerability comes from the Census
  Bureau's Community Resilience Estimates; community resilience from a
  FEMA-modified BRIC. `SOVI_SCORE` must not be labelled SoVI or SVI, nor
  described as a clean national percentile without its rating.
- **Not neighbourhood risk.** County values are a screening layer (MAUP;
  ecological fallacy). No home/street/school/neighbourhood classification,
  no "deep dive" language for a county-level case study unless the
  tract-level limit travels in the same sentence.
- **Not property damage** for total EAL (§2); **not** a loss rate for
  per-capita/per-building-value views (§3); **not** "all 3,232 counties
  scored" (3,144 scored, 3,232 drawn); **not** colourblind-safe/WCAG-
  compliant (§5); **not** FEMA-endorsed (§6).

## 8. Acceptance map: the 8 Red Team conditions

Round-3 verdict: conditions 2 and 4 closed, 1/3/5/6/7/8 open, restated as
six remaining conditions. The table maps all eight originals; "evidence
that closes" is the standard the Red Team should hold on a frozen
snapshot. Owners are functional (round-4 fix agents by surface); A10 owns
this standard, the Red Team owns closure.

| # | Condition | Evidence that closes it | Owner (surface) |
|---|---|---|---|
| 1 | Original layer + "FEMA did / I did", surfaced in README + drafts | Sensitivity findings with Methods split (§7 of that doc), robust-vs-fragile audit, honest limits; README + all drafts quote real sensitivity figures traceable to `sensitivity.json`, claimed as choice sensitivity, never validation (§7 above); no placeholder slots | Analysis/sensitivity agent; content agent (drafts); README agent |
| 2 | `RISK_SPCTL` eliminated; docs contradiction resolved | Grep over app/scripts/analysis/data shows quarantine documentation only, never a read or colour-by field — **including `maps/geometry_notes.md` snippet**; identical anomaly note with FEMA citation in both docs; regenerated outputs use `RISK_SCORE` (n=3,144) | Data/pipeline agent; docs agent (geometry notes) |
| 3 | Every percentile defined; every absolute ranking paired; every EAL split | Surface-by-surface audit against §2–§3: denominators + rating words, normalized companion or absolute-only warning, B/P/A split or honest label — explicitly including `norm_concentration_curve.png`, `norm_rank_shift.png`, `sensitivity_rank_scatter.png`, flood hero map, normalization/decomposition tables, state rankings, peer tables. Any "split wherever EAL appears" claim literally true or deleted | Charts agent; hero-maps agent; analysis agent; README agent |
| 4 | Coverage honesty 3,144/3,232; territories; geometry | 3,232 drawn / 3,144 scored / 88 hatched on app + hero maps with on-surface coverage statement; patch + insets labelled; fallback disclosed; **real-browser visual QA evidence** (desktop/mobile screenshots) in repo; no stale "integration pending" text | App agent; hero-maps agent; QA agent |
| 5 | `fillna(0)` removed; NA never $0; **one combined-flood convention**; Suffolk case fixed | One convention per §1.2 (A recommended; B only with corrected rationale + re-labelled totals) applied identically in README, findings, case study, sensitivity, hero-map footer/colouring, app, drafts; **"coastal EAL unknown" deleted everywhere**; sensitivity §3 quantities named ($65.9B = combined, scored universe; inland scored $64.9B); chart/findings rank universes reconciled on both surfaces; right-panel title/series/rank agree; median flood-share universes labelled (42.7% scored vs 42.1% all-record); no unlabelled `fillna(0)` anywhere incl. `analysis/*.py`, test guard extended to prove it | Sensitivity agent; rankings/case-study agent; charts agent; tests agent; content agent |
| 6 | Reproducibility + rounding + uncertainty in drafts | §6 checklist evidenced: README reproduce block lists **all** scripts in run order, stale pinning/roadmap lines gone; §4 rounding applied to normalization/decomposition (exact dollars/Gini 0.7190/2-dp shares rounded or moved to labelled audit sections); docs §8/§9 + STATUS current; uncertainty section in every draft | README/docs agent; analysis agent |
| 7 | Exact attribution everywhere; placeholders replaced; docs claim only what exists | §6 exact wording on every publishable surface incl. the three deficient charts + `eal_decomposition.md` + `normalization_findings.md` (or those docs marked internal-only and removed from the publishable path); zero "[slot", "to be added", "to be completed" in postable text; links inserted/tested at posting time; license + run/reproduce completed; stale roadmap/checklists purged | Charts agent; analysis agent; content agent; README/docs agent |
| 8 | Accessibility check + tie note | §5 standard: recomputed contrast/CVD for **final** app + chart + hero palettes recorded in `docs/methodology.md` §10 (post-fix values, weakest pairs named, honest not-standalone verdict); numbered/ranged legends + non-colour encodings present; tie note wherever ≥99.9 counties are ranked in final text; visual QA evidence (shared with #4) | App agent; charts/hero agent; docs agent; content agent |

**Closure rule.** A condition closes only when its evidence is present on
the frozen snapshot and independently recomputed/visually checked by the
Red Team — not when a fix agent reports it done, and not by this note.
Fatal/major objections (false rationale in §0, cross-surface denominator
contradiction, missing attribution on publishable charts, placeholder
text) block publishing until closed; minor defects are logged with owners
but do not block once the majors close. Publishing additionally requires
explicit user approval in the main chat; this note authorizes nothing
external.

## 9. Sources

All web sources accessed 2026-12-23. Only sources verified against the
project docs or by search this round are cited; no citation is asserted
from memory alone.

- FEMA. *National Risk Index Data* (v1.20, December 2025): dataset, data
  dictionary, glossary, metadata, technical documentation, FAQ.
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
- FEMA. NRI RFI response (Federal Register): historic/probabilistic basis;
  does not account for future climate conditions.
  <https://www.regulations.gov/document/FEMA-2023-0009-0001>
- Zuzak, C., Mowrer, M., Goodenough, E., Burns, J., Ranalli, N., &
  Rozelle, J. (2022). The National Risk Index: Establishing a nationwide
  baseline for natural hazard risk in the US. *Natural Hazards*
  114:2331–2355. <https://doi.org/10.1007/s11069-022-05474-w>
- U.S. GAO (2026). *Disaster Risk: Improvements Needed to Enhance FEMA's
  National Risk Index* (GAO-26-107894): FEMA did not consistently conduct
  / disclose sensitivity analyses for significant data/methodology
  changes. <https://www.gao.gov/products/gao-26-107894>
- OECD/European Commission JRC (2008). *Handbook on Constructing Composite
  Indicators*: missing-data treatment, normalisation, weighting/
  aggregation, and uncertainty/sensitivity analysis as required steps.
  <https://doi.org/10.1787/9789264043466-en>
- Rubin, D. B. (1976). Inference and missing data (MCAR/MAR typology);
  Little, R. J. A., & Rubin, D. B. *Statistical Analysis with Missing
  Data* (mechanisms, ignorability, MNAR sensitivity). Bibliographic
  details as established in the missing-data literature; no URL asserted.
- U.S. DOT (2021). *Departmental Guidance: Treatment of the Value of
  Preventing Fatalities and Injuries* (VSL as valuation of risk
  reductions, not of life; $13.7M, 2024 base year).
  <https://www.transportation.gov/sites/dot.gov/files/2021-03/DOT%20VSL%20Guidance%20-%202021%20Update.pdf>
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2* — SC 1.4.1,
  1.4.3, 1.4.11. <https://www.w3.org/WAI/WCAG22/quickref/>
- Brewer, C. A., & Harrower, M. *ColorBrewer*: tested sequential/
  diverging/qualitative schemes with colourblind-safe filtering.
  <https://colorbrewer2.org/>
- Flood-loss uncertainty (de Moel et al. 2011, 2014), composite-validity
  literature (Cutter et al.; Spielman et al.; Kerr et al. 2025), MAUP
  (Openshaw 1984): full citations in `docs/methodology.md` §11, not
  repeated here to avoid transcription drift.

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the
data or analyses derived from these data after the data have been
retrieved from the Agency's website(s).*
