# Methodology Round 10 — Honest Closure, User-Accepted Residuals, and the LinkedIn Form Decision

**Project:** U.S. Climate & Flood Risk Atlas
**Role:** methodology-repair agent, round 10. This file only; no other
surface was edited and nothing is authorized for external publication.
**Inputs read:** `review/red_team_round9.md`, `review/methodology_round9.md`,
`STATUS.md` (round-9 manager state).
**Citation discipline:** external sources in §7 were checked by web search
this round (2026-12-24) or carried from round 9 where that round recorded
checking them; URLs are reproduced verbatim from search results. Where a
primary page was not retrieved directly (LinkedIn Help), that limitation is
stated and final in-composer verification is an acceptance condition, not an
assumption. No citation, number, or URL below was invented.

**Verdict:** concur with Red Team round 9 — **reject, do not publish yet**,
but the rejection is now narrow and mostly *decisional*, not numerical.
Round 9 recomputed every headline exactly from the CSV; `STATUS.md` records
that the freeze half of R9-1 is now complete (both hashes recorded:
`app/index.html` `3dee013b…c841`, `data/processed/counties.json`
`6df20208…4720`), a 2,858-character short LinkedIn option exists, and
R9-3/R9-4/R9-6 were fixed by the manager after the Red Team report. Those
post-report fixes are **claims to be re-verified by the next Red Team round,
not closures this note can grant**. What genuinely remains is three owner
decisions (R9-1 evidence level, R9-2 form, R9-5 residual) plus re-verification.
This note gives each a scholarly grounding and a concrete protocol that
distinguishes three outcomes agents habitually conflate: **closed by
evidence**, **accepted as residual risk by the owner with claims downgraded**,
and **still open**. Only the first two can support publication, and the
second only with the downgraded claim set in §1.3/§4.3.

---

## 0. Governing framework

### 0.1 What kind of object is being published, methodologically?

The atlas is a *secondary analysis and visualisation of a composite
indicator*. That classification determines which scholarly standards apply:

1. **FEMA NRI technical documentation** governs what the numbers *are*:
   risk = expected annual loss (EAL) × Community Risk Factor (social
   vulnerability relative to community resilience); scores are national
   percentile ranks (relative, not absolute, not probabilities); EAL sums
   buildings, agriculture, and population equivalence (fatalities/injuries
   monetised, $13.7M per fatality-equivalent in v1.20). FEMA's v1.20
   (December 2025) release overhauled inland flooding to include pluvial as
   well as fluvial hazards — directly relevant to this atlas's flood focus,
   and a reason cross-version comparisons of inland-flood EAL are invalid
   without a bridge analysis (§7).
2. **OECD/JRC composite-indicator handbook** (2008) governs how such an
   index may be *presented and audited*: theoretical framework, data
   selection, missing-data treatment, normalisation, weighting/aggregation,
   **uncertainty and sensitivity analysis**, "back to the data"
   (decomposability), and visualisation that does not distort (§7). The
   atlas did not construct the NRI, so its OECD/JRC obligations are the
   downstream ones: decompose (B/A/P split — done), sensitivity-test its
   own derived quantities (combined flood — done, interpretive robustness),
   disclose missing-data treatment (88 territory counties with published EAL
   but no score — done), and visualise without distortion (the R9-5 ramp
   question).
3. **GAO-26-107894 (September 2026)** is the independent audit of the NRI
   itself: FEMA *partially* followed leading practices for risk assessment
   and information quality; specifically, FEMA did not consistently use
   sensitivity analyses to verify model outputs or inform significant
   data/methodology changes, did not explain how users should apply NRI
   results alongside other FEMA tools, and lacked a systematic user-feedback
   mechanism (§7). Two consequences for the atlas: (a) it may not present
   NRI scores as more settled than GAO found them — the sensitivity and
   application-guidance gaps must be disclosed, not silently inherited;
   (b) the atlas's own sensitivity work is exactly the practice GAO found
   missing upstream, which is a legitimate employability signal *if* framed
   as interpretive robustness, never as validation of FEMA's model.
4. **MAUP / ecological fallacy** (Openshaw 1984; Mennis 2019) governs what
   county choropleths may *claim*: statistics on aggregated areal units
   depend on scale and zoning; a county value describes the county aggregate,
   not any address, neighbourhood, or resident within it (§7). Suffolk
   County's 97.3 percentile is a statement about Suffolk among 3,144 scored
   counties, not about flood risk at any Suffolk property. Every published
   surface must keep the screening-layer framing; this is a claim ceiling,
   not a footnote.
5. **WCAG 2.2** governs accessibility *claims*: success criteria are
   testable statements (1.4.1 Use of Color, 1.4.3 Contrast, 1.4.11 Non-text
   Contrast, 2.4.11 Focus Not Obscured, 2.5.7 Dragging, 2.5.8 Target Size);
   conformance is a property of evaluated web content, established by an
   evaluation methodology (WCAG-EM), not by a contrast spreadsheet (§7,
   round 9 §2).
6. **Platform limits** (LinkedIn: post ≤3,000 characters, article
   ≤125,000, per LinkedIn Help as reported by multiple December-2026-checked
   secondary sources, §7) govern channel form; science-communication
   evidence (National Academies 2017; CDC Clear Communication Index, round 9
   §3) governs how content is layered across those forms.

### 0.2 The three-outcome rule (applies to every objection below)

| Outcome | Meaning | Publication consequence |
|---|---|---|
| **Closed by evidence** | Acceptance conditions met and independently re-verified on identified bytes/text | Full claim set for that surface |
| **Owner-accepted residual** | Owner, informed of the quantified gap, records acceptance *and* the corresponding claim downgrades are applied everywhere | Publishable only with downgraded claims; the objection is recorded as accepted, never as closed |
| **Open** | Neither of the above | Blocks publication of the affected surface |

Silence, elapsed time, agent consensus, and a green test suite are none of
the three. An agent cannot accept residual risk on the owner's behalf,
because the reputational cost of a rendered-layout failure or an
inaccessible flagship falls on the owner, not the agent. This mirrors
WCAG-EM's structure (the evaluator reports; conformance is claimed by the
content owner) and GAO's finding pattern (undisclosed sensitivity gaps
undermine perceived utility precisely because users cannot price the risk).

---

## 1. R9-1 (Major) — Real-browser QA still zero; freeze now complete on paper

### 1.1 State

Red Team round 9: app hash frozen and true, but `counties.json` hash missing
and no real-browser evidence at desktop or ~390 px; newest screenshots are
round-4/5 jsdom rasterisations predating the current build. `STATUS.md`
(round-9 manager) now records both hashes and a round-9 jsdom pass on the
frozen build (3,232 paths, 0 console errors, dynamic B/A/P pointer,
RESL 94.1, search/switching/a11y DOM checks). The freeze-recording half is
therefore *claimed* complete; the rendered-evidence half is unchanged: zero.

### 1.2 Why jsdom evidence cannot be upgraded by argument

jsdom's own documentation states it does not do layout or rendering;
`pretendToBeVisual` is explicitly "pretending to be visual, not implementing
the parts of the platform a real, visual web browser would implement", and
layout-dependent APIs (`getBoundingClientRect`, `offsetTop`) are
unimplemented (§7). Concretely, jsdom cannot observe: CSS layout and media
queries at 390/320 px, overlap/clipping of territory inset callouts, legend
legibility, focus-indicator visibility and obscuration (SC 2.4.7/2.4.11),
rendered target sizes (SC 2.5.8), font rendering, paint order, CDN runtime
behaviour in a browser engine, or forced-colors/reduced-motion rendering.
What jsdom *does* establish is real and should be claimed precisely: DOM
structure, text content of dynamically rendered strings (including the R8-2
pointer), event-handler logic for search/switching, ARIA attributes present
in the DOM, and absence of console errors in a DOM environment. The
methodological error to avoid is *evidence laundering*: letting "QA PASS"
in a status line shed its "jsdom" qualifier as it propagates into README,
checklist, and post copy. Every QA claim must carry its environment.

### 1.3 The two honest paths

**Path A — Close by evidence (recommended).** Execute round 9 §1.2–1.5
unchanged: freeze manifest (now including both recorded hashes, plus map
geometry and pinned CDN versions), pre/post re-hash, real-browser pass
(desktop ≥1280 px, 390 px, 320 px reflow; keyboard-only; QA-01…QA-12),
evidence package committed under `tests/qa_screenshots/` with freeze-ID
filenames, zero P0/P1 defects, suite green on the final hash. The only
prerequisite is a browser-reachable URL serving the frozen bytes, which
requires an owner decision on hosting. Note the decision is about *QA
access*, separable from the later publication decision: a temporary,
unlisted, owner-approved hosting route for QA does not commit to public
launch, and the QA report must record the URL and whether served bytes were
hash-verified.

**Path B — Owner-accepted residual (publish without rendered evidence).**
Legitimate only if all of the following hold, recorded in `STATUS.md` and
the publish checklist with date and owner wording:

1. The owner is shown the specific unobserved list (insets, legend, Suffolk
   card rendering, 390 px layout, keyboard/focus behaviour, CDN runtime,
   accessibility code paths) — acceptance of a *named* risk, not a generic
   "ship it".
2. **Claim downgrades applied everywhere:** no surface states or implies
   the app was visually verified, works on mobile, or that keyboard
   navigation/skip-link/ARIA behaviour *works* (only that it is implemented
   and DOM-tested); accessibility wording drops to the computed-check
   disclosure (round 9 §2.3 Option A text); the LinkedIn/Medium copy does
   not invite readers to an app whose rendering is unverified without that
   caveat, or the app link is withheld until Path A completes and only
   static, inspected artefacts (charts, article, repo) are announced.
3. A post-publication Path A pass is scheduled as the first follow-up, with
   a rollback/correction plan (checklist already has one) if rendering
   defects are found.
4. R9-1 is recorded as "owner-accepted residual", never "closed"; the next
   Red Team round verifies the downgrades are actually present in every
   publishable string.

Path B is methodologically defensible — owners may ship with known,
disclosed verification gaps — but it spends the project's scarcest asset:
an employer clicking the flagship link is the exact moment rendering matters.
A hybrid (publish article/charts/repo now, app link after Path A) captures
most of the announcement value at none of the rendering risk and should be
presented to the owner as Path B′.

**Not a path:** more jsdom, more unit tests, screenshot rasterisation of
SVG in isolation, or agent reading of CSS. These measure the same
non-rendered layer repeatedly; quantity of DOM evidence does not converge
to rendered evidence.

### 1.4 Acceptance

R9-1 closes only via Path A conditions (round 9 §1.5). It becomes
publishable-with-residual only via Path B 1–4. Anything else leaves the
major open and, under the standing rule, blocks publication of the app
surface.

---

## 2. R9-2 (Major) — LinkedIn form: 9,618-character draft vs 3,000-character post

### 2.1 State

Long draft 9,618 characters (9,482 stripped) cannot be a post; `STATUS.md`
records a short option at 2,858 characters awaiting owner choice. Platform
facts (§7): post ≤3,000 characters including spaces/line breaks/hashtags/
links; article ≤125,000; LinkedIn's own guidance routes longer text to
articles. Primary LinkedIn Help pages were again not retrieved directly
this round; multiple independent secondary sources checked in
November–December 2026 converge, and in-composer verification remains an
acceptance step. Note the short option at 2,858 characters sits *above*
round 9's ≤2,850 safety target by 8 characters — within the hard limit,
outside the margin. Either trim ≥8 characters or record why the margin is
waived; do not let the margin erode silently, since its purpose is absorbing
link/mention counting differences at paste time.

### 2.2 Decision framework for the owner

Decide on purpose first (National Academies 2017: match approach to purpose,
audience, channel; CDC: one main message, at the top — round 9 §3.2). The
audience is prospective employers and GIS peers; the objective is
demonstrated competence plus inspection of the full work. Score each form
against five criteria:

| Criterion | Short post (2,858) + link | Article (9,618 as article) | Post + article (layered) |
|---|---|---|---|
| Feed discoverability | High — native feed unit | Lower — surfaces differently | High |
| Caveat integrity (denominators, B/A/P, baseline-not-forecast, MAUP ceiling) | Tight; survives only if §2.3 retentions enforced | Full | Full (post carries retentions in brief, article in full) |
| Verification cost | New text → full re-audit | Already-audited text, light re-check | Both, but article reuse lowers marginal cost |
| Accessibility of the text itself | Plain text, screen-reader friendly | Plain text, headings help navigation | Same |
| Failure mode | Caveats cut under length pressure at edit time | Nobody clicks; competence signal unseen | Link target must exist and be final at post time |

**Recommendation (unchanged from round 9, now with both texts in hand):**
layered post + article. The short post is Layer 1 (one main message, 2–3
denominator-carrying numbers, one-sentence limitation, pointer); the
9,618-character text becomes the article (Layer 2), where its caveats are
an asset rather than overflow; atlas/repo/methodology are Layer 3. Document/
carousel and comment-continuation remain rejected (round 9 §3.3: image-text
is hostile to screen readers and verification; comments detach caveats from
claims). If the owner prefers a single artefact, the short post alone is
preferable to the article alone for the stated employer audience — but only
with §2.3 enforced.

### 2.3 Non-negotiable retentions in whichever form is chosen

Compression is a new error surface: round 4–9 verification of the long draft
does not transfer to the short text. Before approval, the chosen final
string(s) must be frozen (character count by script on the exact
paste-ready text, SHA-256 recorded), and Red-Team re-audited for: every
number and denominator (3,144 scored vs 3,232 records; coastal 500 vs 588;
combined flood over 3,232 with 2,644 inland-only); percentile ≠ probability;
historical baseline, not a forecast; EAL ≠ property damage (population
equivalence named); county screening layer / MAUP ceiling; exact FEMA
attribution; no claim exceeding R9-1/R9-5 evidence (no "accessible", no
rendered-layout claim under Path B). The long draft's header must stop
calling the 9,618-character version "copy-ready" for a post regardless of
the decision — that label is false today.

### 2.4 Acceptance

Owner records the form decision; final string(s) frozen, counted (post
≤3,000 hard, ≤2,850 target or waiver recorded), re-audited; composer counter
verified at posting time; Layer 2/3 link targets exist and are final;
per-platform approval still required before anything is posted.

---

## 3. R9-3, R9-4, R9-6 (Minors) — Claimed fixed; verification protocol

`STATUS.md` records all three fixed in round 9 (README/checklist consistency,
test guard strengthened to a dynamic-JS assertion, draft checklist lines
updated). Methodologically these are now *regression risks*, not open
defects, and the next Red Team round should verify rather than trust:

- **R9-3:** one consistent post-round-9 state across STATUS, README,
  checklist, methodology; no surface calls an earlier round "latest"; the
  STATUS R7-3 claim matches README text. Grounding: OECD/JRC presentation
  step — inconsistent status surfaces are a visualisation-of-record failure;
  the README is the surface a GitHub visitor actually reads.
- **R9-4:** guard must fail if the pointer is removed from the
  `renderHeaderStats` dynamic string alone (mutation check: temporarily
  delete it in a scratch copy, suite must go red; restore). A guard that
  cannot fail is documentation, not a test.
- **R9-6:** four draft checklists cite the verifying round and tie the final
  spot-check to the frozen hashes (`3dee013b…c841`, `6df20208…4720`), so
  "final text" denotes identified bytes.

Acceptance for each: Red Team re-verification on the frozen tree; any
regression reopens the minor.

---

## 4. R9-5 (Minor, documented) — Accessibility residual and editorial choices

### 4.1 State

Unchanged in substance: chart-ramp adjacent contrast ~1.2–2.4:1, app ramp
1.41–1.95:1 with non-monotonic luminance at the amber→red top end, minimum
adjacent ΔE under simulation 7.2 (protanopia) in-app and ≈5 in hero charts;
text ≥5.7:1 by computation; hatching 4.6–5.7:1; round-8 accessibility code
unrendered (R9-1). Editorial options (Medium title, GitHub name/description)
unresolved outside internal checklists, correctly gated.

### 4.2 Scholarly grounding

WCAG 2.2 SC 1.4.1 prohibits colour as the *only* visual means of conveying
information; SC 1.4.11 requires 3:1 for graphical parts *required to
understand the content*. Adjacent-bin 3:1 across 7 bins is mathematically
impossible (3⁶ = 729:1 needed; sRGB maximum ≈21:1 — round 9 §2.2), so the
defensible position is redundant encoding (numbered/ranged legend, rating
words, exact values via search/card/table, opposite-angle hatching, alt
text) plus disclosed residual. Crameri, Shephard & Heron (2020) and
Harrower & Brewer (2003) establish that non-monotonic, red-involving ramps
distort perceived order and fail under colour-vision deficiency — the
current top-end structure is the textbook case (round 9 §2.2). OECD/JRC's
visualisation step adds the composite-indicator angle: a ramp whose
greyscale order inverts at the top bins *misranks* the highest-risk
counties for some readers, which is a data-integrity issue, not merely an
aesthetic one.

### 4.3 The two honest paths (owner decides)

**Path A — Fix:** replace app *and* chart/hero ramps together with a
perceptually uniform, strictly monotonic sequential scheme (ColorBrewer
colourblind-safe sequential or viridis-family discretisation), or reduce
bin count with FEMA-meaningful edges (round 9 §2.3 B/C); publish the §2.4
measurement table (hex, adjacent contrast, vs-background, luminance,
ΔE under protanopia/deuteranopia/tritanopia with named simulation model,
e.g. Machado et al. 2009, and greyscale); regenerate PNGs; new freeze;
Path A of R9-1 re-run on the new build. Cost: delays freeze; benefit:
removes the single most criticisable visual-methodological flaw before
employers see it.

**Path B — Owner-accepted residual:** publish with the round 9 §2.3
Option A disclosure wording wherever accessibility is mentioned, no
"accessible"/"colourblind-safe"/"WCAG compliant" claim anywhere, redundancy
audit (round 9 §2.4 gate 4) verified surface by surface, and the decision
recorded with date in STATUS and checklist. Under R9-1 Path B (no rendered
evidence), R9-5 Path B compounds: the redundancy itself (legend numbering,
hatching, callouts) would be unobserved, so the disclosure must say the
redundant encodings are implemented and DOM/computation-checked, not
visually confirmed. Accepting both residuals simultaneously is the weakest
publishable position and should be presented to the owner as such.

Editorial choices bundled in R9-5 must be resolved and recorded before
approval, with unchosen options removed from publishable text — an
unresolved title option in a draft is how placeholder text ships.

### 4.4 Acceptance

Owner decision recorded (A implemented with measurement table, or B with
disclosure wording in place); criterion-level evaluation per round 9 §2.5
exists for the frozen build once R9-1 Path A runs; no claim exceeds the
evidence. Until then R9-5 remains an open minor that must be explicitly
accepted at publish approval — it cannot be closed by agents.

---

## 5. Integrated decision sheet for the owner

Four decisions, in dependency order (palette before freeze; form before
final-text audit; all before per-platform approval):

1. **R9-5:** fix ramps (delays freeze, strongest artefact) vs accept residual
   with disclosure.
2. **R9-1:** approve a QA hosting route for real-browser evidence (Path A,
   recommended), accept jsdom-only residual with claim downgrades (Path B),
   or publish static surfaces first and withhold the app link (Path B′).
3. **R9-2:** layered post + article (recommended), short post only, or
   article only; approve trimming the short post to ≤2,850 or waive margin.
4. **Standing gates:** licence, raw-CSV inclusion, per-platform approval
   naming each platform. Nothing external before this.

Permitted claims now: headline numbers with denominators as recomputed in
round 9; "45/45 tests" dated and tied to the frozen hashes; jsdom DOM-level
QA described *as* jsdom; text contrast by computation with disclosure.
Prohibited until the named evidence exists: "publishable" unqualified;
"accessible"/"colourblind-safe"/"WCAG compliant"; any rendered-layout,
mobile, or keyboard-operation claim; causal/forecast/climate-attribution
language for NRI scores; address- or person-level risk inference from
county values (MAUP ceiling).

---

## 6. What the next Red Team round must re-verify

1. Both frozen hashes still match the tree; no parallel edits to publish
   surfaces since freeze.
2. R9-3/R9-4/R9-6 fixes as specified in §3, including the R9-4 mutation
   check.
3. Short LinkedIn text (2,858 chars): full number/denominator/retention
   audit per §2.3; long draft no longer labelled copy-ready for a post.
4. Whichever R9-1/R9-5 path the owner chose: evidence package (Path A) or
   downgrade/disclosure wording present in *every* publishable string
   (Path B), with no surviving overclaim.
5. GAO-disclosure presence: sensitivity/application limits of the NRI
   itself stated where scores are presented, per §0.1(3).

---

## 7. Sources (checked by web search this round, 2026-12-24, unless noted)

- FEMA. *National Risk Index* — December 2025 v1.20 data now available
  (RAPT); update includes inland-flooding overhaul (pluvial + fluvial),
  tsunami and landslide overhauls; technical documentation, data dictionary,
  glossary, FAQ linked. <https://www.fema.gov/flood-maps/products-tools/national-risk-index>
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
  Methodology/hazards overview (December 2025):
  <https://www.fema.gov/sites/default/files/documents/fema_national-risk-index_methodology-hazards-overview.pdf>
  Risk equation (Risk = EAL × Community Risk Factor), values/scores/ratings
  structure, and percentile definition per the NRI Technical Documentation
  as reproduced in search results this round.
- U.S. Government Accountability Office (September 2026). *Disaster Risk:
  Improvements Needed to Enhance FEMA's National Risk Index*, GAO-26-107894
  — FEMA partially followed leading practices; inconsistent sensitivity
  analysis; insufficient guidance on applying results with other tools; no
  systematic user-feedback mechanism; three recommendations, DHS concurred
  in part. <https://files.gao.gov/reports/GAO-26-107894/index.html>
  <https://www.gao.gov/assets/890/889905.pdf>
- OECD / European Commission JRC (2008). *Handbook on Constructing Composite
  Indicators: Methodology and User Guide*. ISBN 978-92-64-04345-9. Ten steps
  including uncertainty/sensitivity analysis, back-to-the-data, and
  presentation/visualisation.
  <https://knowledge4policy.ec.europa.eu/sites/default/files/jrc47008_handbook_final.pdf>
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. CATMOG 38, Geo
  Books. Scale and zoning effects; areal units as arbitrary/modifiable.
  See also Mennis, J. (2019), Problems of Scale and Zoning, *GIS&T Body of
  Knowledge*. <https://gistbok-ltb.ucgis.org/current/concept/FC-07-026>
  <https://en.wikipedia.org/wiki/Modifiable_areal_unit_problem>
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2* — Recommendation
  (first published 5 October 2023; current edition 12 December 2024):
  SC 1.4.1 Use of Color, 1.4.3 Contrast (Minimum) 4.5:1/3:1, 1.4.11 Non-text
  Contrast 3:1, 2.4.11 Focus Not Obscured, 2.5.7 Dragging Movements, 2.5.8
  Target Size (Minimum) 24×24 CSS px. (Carried from round 9 §5, checked
  there; criteria values re-confirmed by search this round.)
  <https://www.w3.org/TR/wcag/>
- jsdom project documentation — pure-JavaScript DOM/HTML implementation;
  "does not do any layout or rendering"; `pretendToBeVisual` does not
  implement visual-browser platform parts; layout APIs unimplemented.
  <https://github.com/jsdom/jsdom>
- LinkedIn limits (secondary, converging; LinkedIn Help not retrieved
  directly — see §2.1): post ≤3,000 characters, article ≤125,000, per
  LinkedIn Help "Post and share updates" / "Posts vs articles", checked
  November–December 2026 by the sources below.
  <https://www.feedhive.com/blog/linkedin-post-character-limit>
  <https://tomba.io/blog/linkedin-character-limit>
  <https://www.charcounts.com/blog/linkedin-character-limits>
- Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of colour
  in science communication. *Nature Communications* 11:5444.
  DOI 10.1038/s41467-020-19160-7. (Carried from round 9 §5.)
  <https://pmc.ncbi.nlm.nih.gov:443/articles/PMC7595127/>
- Harrower, M., & Brewer, C. A. (2003). ColorBrewer.org. *The Cartographic
  Journal* 40(1):27–37. DOI 10.1179/000870403235002042. (Carried from
  round 9 §5.)
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A
  physiologically-based model for simulation of color vision deficiency.
  *IEEE TVCG* 15(6):1291–1298. DOI 10.1109/TVCG.2009.113. (Carried from
  round 9 §5.) <https://pubmed.ncbi.nlm.nih.gov/19834201/>
- National Academies (2017). *Communicating Science Effectively*; CDC Clear
  Communication Index; CDC Plain Language guidance. (Carried from round 9
  §5, checked there.)
- Project-internal: `review/red_team_round9.md` (R9-1…R9-6, recomputed
  headlines, hashes), `review/methodology_round9.md` (freeze/QA matrix,
  ramp quantification, LinkedIn budget), `STATUS.md` (round-9 manager state:
  both hashes recorded, short post 2,858 chars, R9-3/4/6 claimed fixed).

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
