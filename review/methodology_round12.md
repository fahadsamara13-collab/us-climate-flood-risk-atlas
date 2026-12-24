# Methodology Round 12 — Closing R11-1 and R11-2 Without Overclaiming

**Project:** U.S. Climate & Flood Risk Atlas
**Role:** methodology-repair agent, round 12. This file only; no other
surface was edited and nothing is authorized for external publication.
**Inputs read:** `STATUS.md` (round-11 manager state),
`review/red_team_round11.md` (R11-1…R11-7),
`review/methodology_round11.md`, `docs/decision_packet_round11.md`,
`docs/methodology.md`.
**Citation discipline:** every external source in §7 was checked by web
search on 2026-12-24; URLs are reproduced verbatim from search results.
LinkedIn limits still rest on converging secondary sources reporting
LinkedIn Help (the primary Help page was not retrieved directly), so
in-composer verification remains a hard acceptance step, not a formality.
No citation, number, or URL below was invented.

**Verdict:** concur with Red Team round 11 — **reject, do not publish
yet**. The numerical core is settled: round 11 recomputed every headline
in the 2,956-character short post from the CSV and found no error, and
both frozen hashes match (`app/index.html` SHA-256
`3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
`data/processed/counties.json` SHA-256
`6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`).
What blocks publication is not arithmetic. It is (R11-1) a claim about a
rendered artefact that has never been observed rendered, and (R11-2) an
undecided communication form whose current short text cannot physically
carry the links and caveats the publish plan assigns to it. Both are
solvable, but only by the owner choosing a path; agents can pre-register
the acceptance test for each path so that whichever path is chosen, the
result is checkable and the claims match the evidence. That
pre-registration is this note's contribution. It extends round 11 rather
than repeating it: §1 states the governing principles, §2–§3 give
measurable acceptance conditions and exact claim boundaries per path,
§4–§5 dispose of the residuals, §6 is the decision sheet.

A note on post-report manager fixes: `STATUS.md` (round 11) records that
the long draft was relabelled long-form/article-only, "$4.82B" was fixed
in the long/Medium/GitHub drafts, "reverses/turns over completely" was
softened, the `counties.json` hash was added to all draft checklists,
README/checklist were synced to round 11, and the R10-4 test guard was
scoped with mutation proof (suite 45/45). These are **claims for the next
Red Team round to re-verify, not closures granted here**. If verified,
they close most of R11-3, R11-4, and R11-6; they do not touch R11-1,
R11-2, R11-5, or R11-7, which are the subject of this note.

---

## 1. Governing principles

### 1.1 Three outcomes, and only three

Every objection ends in exactly one state:

1. **Closed by evidence** — the acceptance test in this note was run on
   the frozen artefact and passed, and an independent Red Team round
   confirmed the artefacts.
2. **Owner-accepted residual** — the owner, shown the specific
   unobserved/unfixed list, records acceptance with date and wording,
   and every public claim is downgraded to what the remaining evidence
   supports. The item is recorded as *accepted*, never *closed*.
3. **Open** — everything else, including "probably fine", elapsed time,
   agent consensus, and silence.

This mirrors, by analogy only, the NIST Risk Management Framework
pattern: residual-risk acceptance is the explicit act of a named
accountable official who bears the consequence, recorded with its terms
— not the absence of objection (§7). The analogy confers no compliance
status; it disciplines *who* may accept and *how* it is recorded. Agents
cannot accept residuals on the owner's behalf, because the reputational
cost of a broken first employer click, and the exclusion cost of an
unreadable ramp, land on the owner and on readers, not on agents.

### 1.2 Evidence must match the claim's construct and scope

A test only supports claims about what it actually measures, in the
environment it actually ran in. jsdom is explicit in its own
documentation: it "does not have the capability to render visual
content", `pretendToBeVisual` is "really just about *pretending* to be
visual", and layout — calculating where elements are visually laid out
as a result of CSS — is unimplemented (§7). Therefore jsdom evidence
supports DOM-structure and script-logic claims (3,232 paths, handlers,
ARIA attributes present, 0 console errors *in jsdom*) and is zero
evidence for overlap, clipping, legibility, focus visibility, media
queries, paint order, or CDN behaviour in a browser engine. Repeating a
jsdom pass adds precision to the wrong construct; it cannot close
R11-1 at any sample size.

The same scope rule cuts the other way. A real browser engine
(Chromium, Firefox, or WebKit — the engines Playwright-class automation
drives, including emulated mobile viewports, §7) does perform layout and
painting, so it can observe the R11-1 phenomena. But an emulated ~390 px
viewport is not a physical phone (no real touch, safe-area insets,
dynamic browser chrome, OEM font rendering), and Playwright's WebKit is
derived from WebKit sources, not Safari on iOS (§7). Tier A below closes
R11-1 *as worded*; it does not license "tested on mobile devices" or
"works in Safari". Moving the goalposts after the owner funds Tier A
would be a methodological fault; so would inflating Tier A into device
verification.

### 1.3 Pre-register the acceptance test before the evidence exists

The QA checklist, defect-severity definitions, viewports, and pass/fail
rules in §2 must be frozen *before* the browser pass runs, and the
LinkedIn character/caveat budget in §3 frozen *before* the final text is
written. Deciding what counts as a defect after seeing the screenshots,
or what caveats are "essential" after seeing the character count, is
post-hoc rationalisation — the publication analogue of HARKing. If the
owner wants a different test, change it now, on the record, not after a
failure.

### 1.4 The data-claim ceiling (applies to every path and platform)

Whatever form is chosen, no surface may exceed what FEMA NRI v1.20 and
the audit literature support:

- **Scores are national percentiles, not probabilities or ratios.**
  FEMA's technical documentation defines scores as national percentile
  rankings and ratings as qualitative bands; EAL is a modelled average
  annual loss, and risk = EAL × Community Risk Factor (§7; project
  detail in `docs/methodology.md` §4). Suffolk 97.3 = percentile among
  3,144 scored counties, "Relatively High", #85 of 3,144 — never a
  disaster probability, never "twice as risky" than a 48.7 county.
- **EAL is three unlike quantities.** Buildings, agriculture, and
  population equivalence (fatality-equivalents monetised at $13.7M) must
  travel split wherever an EAL total is a headline; unsplit EAL is never
  "property damage" (`docs/methodology.md` §2).
- **Denominators are part of the number.** 3,144 scored vs 3,232
  records; coastal score n=500 vs coastal EAL n=588 published; combined
  flood over all 3,232 with 2,644 inland-only labelled. A number without
  its denominator is an unfinished claim.
- **Historical baseline, not forecast or attribution.** The NRI is built
  from historic records and current-condition models; no score here is a
  climate projection or single-event attribution.
- **County = screening layer (MAUP ceiling).** Aggregated areal results
  depend on scale and zoning (Openshaw's modifiable areal unit problem,
  §7); county values cannot classify a home, street, or neighbourhood,
  and county vulnerability/resilience averages must not characterise
  neighbourhoods (ecological fallacy).
- **Composite-index humility.** OECD/JRC guidance treats uncertainty and
  sensitivity analysis as the way to gauge whether composite ranks and
  their policy messages are robust to judgement calls (indicator
  selection, normalisation, weighting, aggregation) (§7). This project's
  sensitivity work is therefore claimed as *interpretive
  choice-sensitivity* — how rankings move under defensible alternative
  views — never as validation of FEMA's model.
- **GAO application limit.** GAO-26-107894 (September 2026) found FEMA
  partially followed leading practices, did not consistently use
  sensitivity analyses to verify outputs or inform significant
  methodology changes, and did not explain how users should apply NRI
  results with other tools; DHS did not concur with the
  sensitivity-analysis recommendation (§7). Any surface presenting NRI
  scores as decision-ready without this limit overstates the source.
  This is R11-7(iii); §3.4 assigns it a home.

---

## 2. R11-1 (Major) — Real-browser QA

### 2.1 Path A: close by evidence (recommended)

Owner approves a browser-reachable URL for the frozen build (temporary /
unlisted QA hosting is separable from publication and commits to nothing
public; "unlisted" is not "private" — anyone with the link could view
it). Tier A acceptance, all conditions on the frozen snapshot above:

| # | Condition | Measurable test |
|---|---|---|
| A1 | Byte identity | SHA-256 of both frozen files re-computed immediately before and after QA and recorded in the QA report with URL, date/time, browser name+version, OS. Any edit during QA voids the run. State whether served bytes were hash-verified or only source-verified. |
| A2 | Two viewports, real engine | Desktop ≥1280 px and mobile ~390 px in a named real browser engine; screenshots committed under `tests/qa_screenshots/` with freeze-identifying filenames. |
| A3 | Named observations | Pass/fail recorded for each: territory inset callouts/labels PR/VI/GU/MP/AS legible and non-overlapping at both viewports; legend legible with numbered/ranged bins; Suffolk card *rendered* with tornado 74.7, RESL 94.1, and the B/P/A split pointer visible (not merely in DOM); search returns and selects Suffolk; metric/hazard switching repaints map + legend + card consistently; pre-load disabled/queued state visible and non-misleading; no horizontal scroll or clipped controls at 390 px; browser console clean; CDN scripts load and page is functional. |
| A4 | Keyboard pass | Tab order reaches skip-link first; skip-link visibly appears on focus and moves focus as documented; focus indicator visible and not entirely obscured on every interactive element (WCAG 2.2 SC 2.4.7 Focus Visible, SC 2.4.11 Focus Not Obscured (Minimum), §7); combobox search and map alternative operable by keyboard alone; ≥1 screenshot showing a visible focus state. |
| A5 | Defect rule | Zero P0/P1 defects open at sign-off (P0 = blocks a named observation in A3/A4; P1 = misleads a reader about a number, denominator, or rating). A fix creates a new hash and restarts Tier A on the new snapshot with the suite green on that hash. A defect the owner keeps converts to owner-accepted residual by name (§1.1). |
| A6 | Independent confirmation | Next Red Team round inspects the screenshot package against A1–A5. The QA agent's own "PASS" is not closure. |

**Claims Tier A licenses:** "visually QA'd in [browser+version] at
desktop and ~390 px viewport on [date], frozen build [hash prefix]";
rendered-layout, legend/inset legibility, and keyboard-operation
statements scoped to that engine/viewport/date.
**Claims it does not license:** physical-device testing, Safari/iOS,
other engines, 320 px reflow, screen-reader compatibility, or WCAG
conformance (see §4). Those need Tier B: second engine, 320 px / 200%
zoom (SC 1.4.10 territory, noting the two-dimensional-layout exception
for maps), forced-colors and reduced-motion rendering, a screen-reader
smoke pass, and a physical device if "tested on mobile" is ever claimed.

### 2.2 Path B′: publish static artefacts, withhold the app link

Publish only already-inspected static surfaces (article, charts, repo,
story) now; add the live app link only after Tier A.
**Acceptance:** owner records the choice; every announcement surface is
grepped clean of rendered-layout/mobile/keyboard claims about the app
and of any implication the app was visually verified; the follow-up
Tier A pass is scheduled as the first post-publication task with the
checklist rollback plan intact. **Claim boundary:** numbers, methods,
and static visuals may be claimed as audited; the app may be described
only as "implemented and DOM-tested (jsdom), visual QA pending".
R11-1 is recorded as *accepted residual (app link withheld)*, not closed.

### 2.3 Path B: accept jsdom-only evidence and publish the app link

Fastest and weakest: the first employer click lands exactly where an
unobserved layout failure would appear, under the owner's name.
**Acceptance (all required):** owner records named-risk acceptance
listing the unobserved set (desktop/390 px layout, insets, legend,
Suffolk card rendering, keyboard/focus/skip-link, CDN runtime); claim
downgrades applied on *every* surface (no "visually verified", no
mobile/keyboard-works claims, accessibility wording reduced to the §4
computed-check disclosure); post-publication Tier A scheduled with
rollback ready; R11-1 recorded as *owner-accepted residual*, never
closed. **Not a path:** more jsdom, more unit tests, reading CSS harder
— same construct, repeated (§1.2).

---

## 3. R11-2 (Major) — LinkedIn form and the link/caveat budget

### 3.1 The constraint is arithmetic, not taste

Secondary sources checked in December 2026, reporting LinkedIn Help,
converge: posts ≤3,000 characters including spaces, line breaks,
hashtags, and links; articles ≤125,000; over-length text is routed to
articles (§7). Primary Help was not retrieved, so the in-composer
counter at posting time is the ground truth and a required check.
Consequences already established by round 11: the 9,618-character long
draft cannot be a post (manager relabelling to article-only is claimed
in STATUS; Red Team to verify); the short post is 2,956 characters with
**44 characters of headroom**, no URL, and no link slot, while the
publish checklist requires three verified URLs (GitHub, Medium,
StoryMaps); and 2,956 exceeds the ≤2,850 safety target by **106
characters** with no recorded waiver. The safety target exists to absorb
counting differences (link/mention handling, Unicode counting) between
a scripted count and LinkedIn's counter; eroding it silently is how a
"verified" post fails in the composer.

Formally: final length = 2,956 − trim + Σ(link lengths) + separators.
With links in the body, trim must exceed Σ(links) + separators − 44
merely to fit, and Σ(links) + separators + 106 to restore the safety
target. Three real URLs cannot fit in 44 characters, so the current
text plus body links is infeasible; something must give — prose, link
placement, or the margin — and the owner must see which.

### 3.2 Options, with vetoes

Purpose (demonstrate GIS competence to employers/peers and get the full
work inspected), audience (feed-scanning employers; peers who check
denominators), and channel (feed mechanics + linked artefacts) are
fixed first; options are then scored, with vetoes that eliminate an
option however it scores elsewhere. Caveat integrity (§1.4) and
text accessibility are vetoes.

| Option | Verdict |
|---|---|
| **C. Layered: short post + long text as article (recommended)** | Only option simultaneously feed-native and caveat-complete. Converts the 9,618-char draft from liability to depth layer. Requires a *shorter* Layer-1 post than 2,956 chars if it must point to the article and/or carry links (§3.3), article live and final before the post links it, both texts frozen and re-audited. |
| A. Short post only | Acceptable only if §3.4 retentions fit after trim and R11-7 omissions are explicitly owner-accepted as a documented short-form trade-off. Deep method then lives only on Medium/GitHub. |
| B. Article only | Caveat-complete but different feed surface; easier for employers to miss. Legitimate owner choice. |
| D. Document/carousel | **Vetoed** unless a full text alternative is published alongside: text-in-images is hostile to screen readers and to verification, and caveats detach from claims when slides are reshared. |
| Post + caveats in first comment | **Rejected as caveats' only home:** comments detach on reshare, precisely when caveats matter. First comment is acceptable for *links* and as supplement (data-source citation, exact FEMA attribution) if the owner explicitly chooses that link mechanics — with the recorded understanding that reshares may not carry it, so the post body must still be self-sufficient on §1.4 essentials. Note: a 1,250-character comment limit is reported by secondary sources (§7); verify in-composer before relying on it. |

### 3.3 The layered post must be rewritten shorter, not appended to

Round 11's R11-7 shows the current 2,956-char post already omits three
caveats the long form carries (territory-EAL caution; flood-total B/P/A
split; GAO disclosure). A layered post additionally needs a pointer to
the article. Appending a pointer and/or links to 2,956 characters is
arithmetically impossible within the safety target. Therefore option C
implies a deliberately shorter Layer-1 text — fewer numbers, each with
denominator and split, one limitation line, pointer — with depth
delegated to the article. Trimming must come from prose and number
count, never from §3.4 retentions. If a ≤2,850-char paste-ready text
with retentions intact proves impossible, that is itself evidence for
the shorter-pointer design over a maximal short post.

### 3.4 Non-negotiable retentions and measurable acceptance

Whichever option the owner records:

1. **Frozen final string(s)** with SHA-256 recorded; character count by
   script on the exact paste-ready text *including final URLs,
   hashtags, and line breaks*, with the counting method stated (Unicode
   code points; line breaks counted). ≤3,000 hard; ≤2,850 target, or a
   margin waiver recorded *after* the owner sees the paste-ready count
   with real URLs. In-composer counter verified at posting time.
2. **Link mechanics recorded** in the checklist (body / first comment /
   none) and checklist Step 4 updated to match; Layer-2/3 targets live
   and final before anything links to them.
3. **Caveat placement:** territory-EAL caution, flood B/P/A split
   (combined 96.4/2.9/0.7 B/P/A in long form), and GAO-26-107894
   sensitivity/application limit each have a named home (post, article,
   or explicitly owner-accepted omission). The short post must never be
   shipped as silently caveat-complete.
4. **Re-audit:** Red Team re-checks every number/denominator in the
   final string(s) (3,144 vs 3,232; coastal 500 vs 588; combined flood
   3,232 with 2,644 inland-only; percentile ≠ probability; baseline ≠
   forecast; population equivalence named with $13.7M rate; Suffolk
   split with Suffolk totals; MAUP ceiling; exact FEMA attribution).
   Any edit after audit — including inserting real URLs — reopens the
   audit for the changed string.
5. Long draft never labelled "copy-ready" for a post; per-platform
   approval remains separate (§6).

**Claim boundary:** until 1–5 hold, no surface may call any LinkedIn
text "ready to post". After they hold, the claim is scoped to the frozen
string and count method; it does not transfer to edited variants.

---

## 4. R11-5 (Minor, documented) — Accessibility residual

Quantified residual (rounds 9–11): chart-ramp adjacent contrast
~1.2–2.4:1, app ramp 1.41–1.95:1 with non-monotonic luminance at the
amber→red top end, minimum adjacent ΔE under colour-vision-deficiency
simulation ~7.2 (protanopia, app) and ≈5 (hero charts); text ≥5.7:1 by
computation; hatching 4.6–5.7:1; redundant encodings implemented
(numbered/ranged legend, rating words, exact values via search/card,
hatching, alt text) but unrendered until R11-1 Tier A. Adjacent-bin 3:1
across 7 bins is mathematically impossible (3⁶ = 729:1 needed; sRGB
maximum ≈21:1), so the choice is palette/bin redesign vs disclosed
residual — not "just meet 3:1".

Standards position, stated narrowly: WCAG 2.2 is a W3C Recommendation
(current edition 12 December 2024) whose success criteria are testable
statements (§7). SC 1.4.1 (Use of Color, A) requires colour not be the
only visual means; SC 1.4.11 (Non-text Contrast, AA) requires 3:1 for
graphical parts required to understand content; SC 1.4.3 requires
4.5:1/3:1 text contrast; SC 2.4.7/2.4.11 govern focus visibility;
SC 1.4.10 (Reflow, AA) is the 320 CSS px criterion with a
two-dimensional-layout exception relevant to maps. Redundant encoding
plus exact-value access may satisfy the *intent* of 1.4.1 and reduce
1.4.11 exposure, but **conformance cannot be claimed** without an
evaluation of the rendered artefact, and Crameri, Shephard & Heron
(2020) establish why a non-perceptually-uniform, non-monotonic ramp
distorts data order and excludes colour-vision-deficient readers (§7):
for some readers the highest-risk bins misrank. That is a
data-integrity issue, not an aesthetic preference.

- **Path A — fix first (strongest, interacts with R11-1):** replace app
  *and* chart/hero ramps together with a perceptually uniform, strictly
  monotonic sequential scheme; publish the measurement table (hex,
  adjacent contrast, vs-background, luminance monotonicity, ΔE under
  protanopia/deuteranopia/tritanopia with named simulation model,
  greyscale check); regenerate PNGs; new freeze; Tier A on the new
  build. Palette decision must precede freeze — fixing after Tier A
  wastes the Tier A run.
- **Path B — owner-accepted residual:** disclosure wording (round 11
  §3.3) wherever accessibility is mentioned; no "accessible" /
  "colourblind-safe" / "WCAG compliant" claim anywhere; redundancy
  verified surface-by-surface; decision recorded with date. Combined
  with R11-1 Path B (no rendered evidence) this is the weakest
  publishable position, because the redundancy itself is unobserved,
  and the disclosure must say so.

Acceptance authorises publishing *with the disclosure*; it does not
create conformance, bind future readers' experience, or survive a
palette/app change.

---

## 5. Remaining residuals (R11-3, R11-4, R11-6, R11-7)

- **R11-3 status consistency.** STATUS claims README/checklist synced to
  round 11 and both hashes in all draft checklists. Acceptance: next
  Red Team finds one consistent post-round-11 state across STATUS
  (including tail), README, checklist, and draft checklists, with
  R11-1/R11-2 as the open majors. Structural fix: one canonical status
  block owned by `STATUS.md`, quoted verbatim or linked elsewhere, plus
  a mechanical drift guard (no surface calls an earlier round "latest";
  current objection IDs and both hashes present; checklist short-post
  count equals scripted count) that demonstrably fails on a seeded
  stale string in a scratch copy. No parallel edits to publish surfaces
  while a Red Team round is reading them.
- **R11-4 test-guard scoping.** STATUS claims the guard is scoped to the
  dynamic case-study `innerHTML` assignment with mutation proof, suite
  45/45. Acceptance: Red Team verifies the mutation evidence on the
  final frozen tree — pointer deleted from the dynamic string alone →
  suite red; phrase added in a trailing comment with pointer deleted →
  still red; restored → green. Until then no "45/45" claim is
  Red-Team-verified. The same mutation standard applies to the R11-3
  drift guard: a guard that cannot fail is documentation.
- **R11-6 rounding.** Project rule: money to three significant figures
  ($154B, $65.3B, $66.3B, $4.82B; Suffolk split $277M / $40.3M /
  $2.74M), percentages and percentiles to one decimal, counts exact;
  rounding once at reporting, never on intermediates. STATUS claims
  $4.82B fixed in long/Medium/GitHub. Acceptance: grep-level check that
  no publishable surface carries "$4.8B" for agriculture or mixed
  precision in the Suffolk split, or the exception is documented in the
  rounding rule itself. Any short-post edit reopens its count/audit
  (§3.4) — batch all short-post edits into one audited revision.
- **R11-7 short-form caveats.** Resolved only via §3.2/§3.4: layered
  form with article carrying (i) territory-EAL caution, (ii) flood-total
  B/P/A split, (iii) GAO disclosure, and the post pointing to it; or
  explicit owner acceptance of the omissions as a documented trade-off
  in the checklist. Silence is not acceptance.

---

## 6. Integrated decision sheet (dependency order)

Palette before freeze; freeze before Tier A; form before final-text
audit; all before per-platform approval. The decision packet
(`docs/decision_packet_round11.md`) already presents these with
copy-ready acceptance text; round 12 adds only the pre-registered tests
above. Owner decisions that agents cannot make:

1. **R11-5 palette:** fix ramps first (Path A) or accept residual with
   disclosure (Path B). Plus editorial choices (Medium title, GitHub
   name/description).
2. **R11-1 evidence:** approve QA hosting for Tier A (recommended) or
   Path B′ (static first, app link later) or Path B (accept jsdom
   residual, publish app link, downgraded claims).
3. **R11-2 LinkedIn form:** layered (recommended, with shorter Layer-1
   rewrite per §3.3) or short-only or article-only; link mechanics;
   trim to ≤2,850 paste-ready or recorded margin waiver.
4. **Standing gates:** licence, raw-CSV inclusion, per-platform publish
   approval naming each platform. Nothing external before 1–4.

**Permitted claims now:** headline numbers with denominators as
recomputed in round 11; "45/45 tests" dated and tied to frozen hashes
(as a manager claim pending R11-4 verification); jsdom DOM-level QA
described *as* jsdom; text contrast by computation with §4 disclosure.
**Prohibited until the named evidence/decision exists:** "publishable"
or "ready to post" unqualified; "accessible" / "colourblind-safe" /
"WCAG compliant"; rendered-layout, mobile, Safari, device, or
keyboard-operation claims; causal/forecast/attribution language for NRI
scores; address/person-level inference from county values; presenting
NRI scores as more settled than GAO-26-107894 found them.

---

## 7. Sources (checked by web search, 2026-12-24)

- FEMA. *National Risk Index Data* (v1.20, December 2025): dataset, data
  dictionary, glossary, metadata, technical documentation, FAQ listed
  as the December 2025 v1.20 documentation set.
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
  FEMA. *National Risk Index for Natural Hazards* — December 2025 v1.20
  data availability and technical-documentation entry point.
  <https://www.fema.gov/flood-maps/products-tools/national-risk-index>
  FEMA. *National Risk Index Data: Methodology and Hazards Overview*
  (December 2025).
  <https://www.fema.gov/sites/default/files/documents/fema_national-risk-index_methodology-hazards-overview.pdf>
- U.S. Government Accountability Office (September 2026). *Disaster
  Risk: Improvements Needed to Enhance FEMA's National Risk Index*,
  GAO-26-107894 — partially followed leading practices; inconsistent
  sensitivity analysis; insufficient application guidance; DHS did not
  concur with the sensitivity-analysis recommendation.
  <https://www.gao.gov/products/gao-26-107894>
  <https://files.gao.gov/reports/GAO-26-107894/index.html>
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2* — W3C
  Recommendation, current edition 12 December 2024; success criteria as
  testable statements (SC 1.4.1, 1.4.3, 1.4.10, 1.4.11, 2.4.7, 2.4.11
  as discussed in §2/§4).
  <https://www.w3.org/TR/wcag/>
- jsdom project documentation — pure-JavaScript DOM/HTML
  implementation; "does not have the capability to render visual
  content"; `pretendToBeVisual` is pretending, not implementing a
  visual browser; layout listed as unimplemented.
  <https://github.com/jsdom/jsdom>
- Playwright documentation — runs tests on Chromium, WebKit, and
  Firefox (plus branded Chrome/Edge) and emulated tablet/mobile
  devices; WebKit build derived from WebKit sources.
  <https://playwright.dev/python/docs/browsers>
  <https://playwright.dev/dotnet/docs/browsers>
- OECD/JRC. *Handbook on Constructing Composite Indicators:
  Methodology and User Guide* — robustness and sensitivity step:
  uncertainty/sensitivity analysis gauges whether composite values,
  ranks, and messages survive judgement calls.
  <https://www.oecd.org/content/dam/oecd/en/publications/reports/2005/08/handbook-on-constructing-composite-indicators_g17a16e3/533411815016.pdf>
  European Commission Knowledge4Policy, composite-indicators toolkit,
  Step 8: Sensitivity analysis.
  <https://knowledge-for-policy.ec.europa.eu/composite-indicators/toolkit_en/navigation-page/10-step-guide_en/step-8-sensitivity-analysis_en>
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. CATMOG 38 —
  scale and zoning effects of areal aggregation; see also the
  peer-reviewed summary of MAUP scale/zone effects in *American Journal
  of Epidemiology* (2022).
  <https://academic.oup.com/aje/article/191/12/2109/6679383>
- Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of
  colour in science communication. *Nature Communications* 11:5444.
  DOI 10.1038/s41467-020-19160-7. Non-uniform/non-monotonic colour maps
  distort data and exclude colour-vision-deficient readers.
  <https://www.nature.com/articles/s41467-020-19160-7>
- NIST SP 800-37 Rev. 2 (Risk Management Framework), via NIST CSRC
  glossary — authorization decisions explicitly accept risk by a named
  authorizing official; used here by analogy for owner-accepted
  residuals (§1.1), not as a compliance claim.
  <http://csrc.nist.gov/glossary/term/authorization_to_use>
- LinkedIn limits (secondary, converging; LinkedIn Help not retrieved
  directly — see §3.1): post ≤3,000 characters including
  spaces/line breaks/hashtags/links, article ≤125,000, comment 1,250
  reported; checked December 2026 by these sources reporting LinkedIn
  Help. In-composer verification remains required.
  <https://www.feedhive.com/blog/linkedin-post-character-limit>
  <https://personeur.com/blog/linkedin-post-character-limit/>
- Project-internal: `STATUS.md` (round-11 manager state and claimed
  fixes), `review/red_team_round11.md` (R11-1…R11-7, recomputed
  headlines, 2,956-char count), `review/methodology_round11.md` (Tier A
  criteria, layered recommendation, disclosure wording),
  `docs/decision_packet_round11.md` (six owner decisions),
  `docs/methodology.md` (NRI construction, denominators, MAUP and
  uncertainty ceilings, rounding rule).

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
