# Methodology Round 14 — Owner-Accepted Residual Instrument, Claim Downgrades, and Disclosure Placement

**Project:** U.S. Climate & Flood Risk Atlas (FEMA National Risk Index v1.20,
December 2025; 3,232 county records, 3,144 scored, 18 hazards).
**Role:** systematic methodology / fix agent, round 14. This file only; no
other surface was edited and nothing is authorized for external publication.
**Inputs read:** `review/methodology_round13.md`,
`docs/methodology.md`, `docs/decision_packet_round13.md`,
`content/linkedin_post_trimmed_round12.md`, `tests/qa_report_round13.md`,
`STATUS.md`, and a claim-wording grep over `README.md`, `content/`,
`docs/publish_checklist.md`, and `app/index.html`. Citations were verified
against the project files above; the GAO-26-107894 findings and the jsdom
limitations were additionally re-verified by web search on 2026-12-24
(§7). No citation is introduced that is not in §7.

**Binding owner decisions (2026-12-24), applied as given:**

1. The **short LinkedIn post is approved**: the trimmed draft
   (`content/linkedin_post_trimmed_round12.md`, **2,735 characters**,
   recounted programmatically in this round on the exact text between the
   POST TEXT markers, line breaks included, no trailing newline) is the
   approved short form, within the ≤3,000-character limit.
2. **jsdom/static-only QA is accepted; there will be no temporary hosting
   for visual QA.** This decision is final for this instrument. It is not
   re-requested anywhere below, and the gate sequence in §5 contains no
   hosting step.
3. Consequently **R13-1 closes only as a documented owner-accepted
   residual** (§1), with UI claims downgraded to what jsdom/static
   evidence supports (§2). It must never be recorded as "closed by
   evidence," "passed," or "verified."
4. Remaining owner decisions: **accessibility residuals, licence,
   raw-CSV inclusion, and per-platform publish approval** (§4). No claim
   publishes while a fatal/major objection is open, and nothing publishes
   externally without the owner's per-platform approval.

**Verdict:** the numerical core and the short-post form are no longer the
constraint. What remains is an *evidence–claim matching* exercise: every
public sentence about the interface must be downgraded to the evidence
class that actually exists, the two Class-2 disclosures (GAO application
limit; beta/visual-QA status) must travel inside the short post itself
(§3, with exact wording and character arithmetic), and the four remaining
decisions must be taken explicitly (§4). Under those conditions the
package is defensible at master's/PhD scrutiny: not because the missing
evidence stops mattering, but because no public claim asserts more than
the evidence shows, and the residual risk is named, dated, owned, and
reversible (§5 rollback).

**One wording correction to round 13:** the compressed GAO flag proposed
in `review/methodology_round13.md` §4.3 said FEMA "did not consistently
*publish* sensitivity analyses." GAO-26-107894's finding, re-verified
2026-12-24, is that FEMA "did not consistently *use* sensitivity analyses
to verify the model's outputs or inform significant changes to data
sources and methodologies," and did not explain how users should apply
NRI results (including with other FEMA tools); DHS concurred with two
recommendations and did not concur with the sensitivity-analysis
recommendation. The flag in §3.2 uses the accurate verb. A disclosure
that misstates the oversight finding it cites would fail the very audit
it is meant to pass.

---

## 0. Evidence classes (the basis for every downgrade in §2)

A test supports only claims about what it measures, in the environment it
ran in (round 13 §1.2, construct validity). Five classes exist or are
absent here:

| Class | What it is in this project | What it can support | What it cannot support |
|---|---|---|---|
| **E1 — Static source audit** | Reading/grepping `app/index.html` source; ARIA references, handlers, CSS blocks present in source (`tests/qa_report_round12.md`, re-verified round 13) | "Handlers/attributes/skip link are present in source" | That anything renders, moves focus, or is announced |
| **E2 — Computed values** | WCAG relative-luminance contrast from declared hex; ΔE under CVD simulation matrices (`docs/methodology.md` §10) | "Declared text colours compute to ≥5.7:1" | Rendered contrast over map tiles/gradients; perceived legibility |
| **E3 — jsdom DOM execution** | Real app code + data run in jsdom: 3,232 paths, search/metric switching logic, 0 console errors (rounds 4–5; predates current freeze) | DOM/logic behaviour in a non-visual DOM | Layout, overlap, clipping, paint, media queries, focus visibility — jsdom by its own documentation "does not have the capability to render visual content" and does not implement layout (§7) |
| **E4 — Unit/data tests** | Suite 45/45 on frozen hashes (round 13) | Numerical correctness, denominators, rounding, null handling | Anything about the interface as seen |
| **E5 — Rendered / assistive-technology observation** | **Absent.** No real-browser rendering, no screen reader, no device, at any viewport | — | Every rendered-layout, mobile, keyboard-operation, screen-reader, and WCAG-conformance claim |

Frozen build to which all of the above attaches: `app/index.html`
SHA-256 `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
`data/processed/counties.json` SHA-256
`6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`
(round 13, re-verified). Any byte change voids E1–E4 statements about
"the build" until re-run, and voids the §1 acceptance (§1, expiry).

---

## 1. R13-1 residual-acceptance record (exact wording, paste verbatim)

The manager records the following block, unedited except for the bracketed
date confirmation, in `STATUS.md`, the decision packet, and the publish
checklist. The status label in the first line is the only permitted
shorthand for R13-1 from now on.

> **R13-1: OWNER-ACCEPTED RESIDUAL — NOT CLOSED BY EVIDENCE.**
> On 2026-12-24 the owner (sam, publishing as Rana Haddad) accepted
> jsdom/static-only QA for the U.S. Climate & Flood Risk Atlas and
> declined temporary hosting for real-browser visual QA. This acceptance
> applies to exactly one frozen build: `app/index.html` SHA-256
> `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` and
> `data/processed/counties.json` SHA-256
> `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
>
> **What was verified:** the data and numbers (45/45 automated tests;
> every headline recomputed from `data/NRI_Table_Counties.csv`); DOM
> logic under jsdom (county geometry, search, metric/hazard switching,
> report-card values in the DOM); static source structure (ARIA
> references, keyboard handlers, skip link present in source); and
> declared-colour contrast by computation (app text ≥5.7:1).
>
> **What was not verified, because no real browser ever rendered this
> build:** desktop or ~390 px rendered layout; overlap or clipping of
> the map, territory insets, legend, search, or Suffolk report card;
> media-query/responsive behaviour; CDN script behaviour at runtime;
> visible focus, skip-link focus movement (including static-audit items
> D1/D2/D4), or keyboard operation as experienced; screen-reader
> announcement; forced-colors and reduced-motion rendering; and
> behaviour in any named browser or on any physical device.
>
> **Consequence accepted:** a layout or interaction defect may first
> become visible to a public reader, including an employer, under the
> owner's name. In exchange, every public UI claim is downgraded to the
> jsdom/static evidence classes (§2 of
> `review/methodology_round14.md`), the atlas is labelled beta wherever
> it is linked or described as interactive, and the rollback trigger in
> §5 applies. This acceptance expires on any change to the frozen
> bytes; a changed build needs a new acceptance or rendered evidence.
> R13-1 is not "passed," "verified," or "closed" and must not be
> described that way on any surface.

Why this form: residual acceptance is the explicit act of the person who
bears the consequence (round 13 §1.1; NIST RMF analogy, §7). Agents
cannot accept it for the owner, silence cannot substitute for it, and —
critically — acceptance changes the *claims*, not the *evidence*. The
record therefore binds three things together: the named unobserved set,
the downgrade table, and the expiry. Remove any one and the acceptance
is void as a methodological instrument, whatever its status as a
preference.

---

## 2. Claim-downgrade table (binding on every public surface)

Rule: the **Permitted wording** column is paste-ready. Anything in the
**Prohibited** column, or a synonym with the same implication, must be
grep-removed from README, post, article, Medium, GitHub, StoryMaps, app
UI text, chart footers, and image alt text before publication. First
mention of the atlas as interactive in any unit (post, article, repo
README) must carry the beta disclosure in the same unit; later mentions
in the same unit may use the short form only if the disclosure is still
visible in that unit (reshares detach units, so each unit is judged
alone).

| Claim type | Prohibited (until E5 evidence exists) | Permitted wording (paste verbatim) | Evidence-class justification |
|---|---|---|---|
| **Interactive** | Bare "interactive atlas/app" as a finished-product claim; "explore the live atlas" with no beta flag | First mention: **"interactive atlas (beta: DOM/static-tested only; real-browser visual QA pending)"**. Thereafter in same unit: "the beta atlas" | Interactivity of logic is E3; interactivity as experienced (click targets, repaint, legibility) is E5 and absent. "Beta" + test class is the honest scope |
| **Responsive** | "responsive", "responsive design", "adapts to any screen" | **"CSS includes responsive breakpoints (present in source; rendered behaviour not yet verified in a real browser)"** — or omit entirely | Media queries in source are E1; jsdom does not implement layout (E3 cannot observe them); rendered reflow is E5 |
| **Mobile** | "works on mobile", "mobile-friendly", "tested on mobile/~390 px", "legible at mobile size" (incl. chart attachments, unless the PNG itself was inspected at that size and the claim names the PNG, not the app) | **"Mobile layout has not been visually verified; the audited numbers and methods are in the linked article"** | No device, no emulated-viewport rendering: zero E5. Static PNG inspection supports claims about that PNG only |
| **Accessible** | "accessible", "accessibility-tested", "inclusive design" as outcome claims | **"Built with accessibility features in source (skip link, ARIA labels, keyboard handlers) and a static audit; not yet verified with a real browser or screen reader, and no accessibility conformance is claimed"** | Features-in-source is E1; accessible-as-experienced is E5 + AT. Presence ≠ operation (D1/D2/D4 are precisely operation questions) |
| **WCAG** | "WCAG compliant / AA compliant / meets WCAG 2.2", any SC pass claim | **"Declared text colours compute to ≥5.7:1 contrast (above the WCAG AA 4.5:1 text threshold, by computation from source hex values); no WCAG conformance is claimed"** | Contrast arithmetic is E2 against WCAG 2.2 SC 1.4.3 thresholds (§7); conformance is an evaluation of the rendered artefact (E5), incl. SC 1.4.1/1.4.11/2.4.7/2.4.11 as rendered |
| **Colourblind-safe** | "colourblind-safe", "colour-blind friendly", "CVD-safe palette" | **"Colour is not the only encoding (numbered legend with numeric ranges, rating words, exact values via search), but the map ramp is not colourblind-safe as a standalone encoding"** | Measured residual (`docs/methodology.md` §10): adjacent contrast 1.41–1.95:1, min adjacent ΔE ≈7.2 protanopia (app) / ≈5 (hero), non-monotonic luminance at amber→red. Redundancy mitigates; it does not make the ramp safe (Crameri et al. 2020, §7) |
| **Works in browser X** | "works in Chrome/Safari/Firefox/Edge", "cross-browser", "best viewed in…" | **"Not yet visually verified in any named browser; if layout looks broken in yours, the linked article carries the same audited numbers"** | No engine was ever run (E5 absent for every X). jsdom is not a browser and licenses no browser name |
| **Visually tested / screenshots** | "visually verified/QA'd", any jsdom raster presented as a browser screenshot, cropped mock presented as the live app | **"DOM/static-tested (jsdom + static audit + 45/45 unit tests); real-browser visual QA pending"**; jsdom rasters, if shown at all, captioned **"jsdom DOM raster — not a browser screenshot"** | E3/E1/E4 named as themselves. An unlabelled raster asserts E5 that does not exist |
| **Keyboard** | "keyboard accessible/navigable" as outcome | **"Keyboard handlers and a skip link are present in source; keyboard operation has not been observed in a real browser"** | Handlers E1; focus visibility/movement (WCAG SC 2.4.7, 2.4.11) is E5; D1 (skip target hidden pre-load/on error) is unresolved as rendered behaviour |
| **Screen reader** | "screen-reader compatible/friendly", "works with NVDA/VoiceOver/JAWS" | **"ARIA labelling is present in source; screen-reader behaviour has not been tested"** | E1 only; D2 (`aria-live` vs `role="alert"`) and D4 (`role="img"` + pan/zoom keys) are open AT questions |
| **Performance / polish** | "fast", "smooth", "polished", "production-ready", "publishable/ready" unqualified | **"Beta"** (as above); performance claims omitted | No rendered timing or paint observation exists in any class |

**Current-surface consequences (from this round's grep):** "interactive"
appears unflagged in `README.md`, `content/linkedin_post.md`,
`content/linkedin_post_short.md`, `content/linkedin_post_trimmed_round12.md`,
`content/medium_article.md` (subtitle), and `content/github_release_notes.md`;
"Embedded interactive atlas" in `content/storymaps_outline.md`; "legible
at mobile size" in three content checklists. Each must take the permitted
wording above (or deletion) before its platform's approval gate (§5,
Gate 2). Internal review/status files may keep historical wording only
where clearly framed as history, never as current claim.

---

## 3. Disclosure placement for the approved short post

### 3.1 The standard (round 13 §4.2, applied — not re-litigated)

- **Class 1 — claim-adjacent qualifiers** (without which the adjacent
  claim misleads as read): live in the same unit as the claim. A link or
  comment never cures a Class-1 omission, because the reshared post /
  screenshotted chart is how most readers meet the claim.
- **Class 2 — interpretive frame** (limits on what the whole body of
  numbers may be used for): compressed flag **in the short unit** + full
  treatment in a live linked long unit. "Limitations apply" is not a
  flag.
- **Class 3 — provenance/audit**: attribution line in-post; the rest one
  working link away. First comment is acceptable for Class-3 supplements
  and links, never as sole home of Class 1 or the Class-2 flag (comments
  detach on reshare).

Completeness test: (i) every in-post claim carries its Class-1 qualifiers
in-post; (ii) every engaged Class-2 limit is flagged in-post and treated
in full in a live linked long unit; (iii) attribution in-post, provenance
one link away; (iv) nothing asserts a stronger epistemic status than the
long unit defends.

### 3.2 What must be in the ≤3,000-character post itself

The trimmed 2,735-character draft already carries Class 1 in full
(denominators 3,144/3,232 and territory caution; historical-baseline-not-
forecast; percentile = rank, not probability; EAL split national and
combined-flood 96.4/2.9/0.7 with the $13.7M fatality-equivalent rate;
2,644 inland-only labelling; derived-sum + hurricane-exclusion; no
confidence intervals; county averages cannot classify a neighbourhood;
exact FEMA attribution/non-endorsement) and part of Class 2. Two Class-2
flags are missing and both are engaged by the post's own claims
(rankings → GAO application limit; "interactive … Atlas" → beta status).
Both must be added in-post. Exact wording, counted programmatically in
this round (Unicode code points, as Python `len()`):

**GAO flag (160 characters):**

> GAO-26-107894: FEMA did not consistently use sensitivity analyses or explain how to apply NRI results with other tools; treat ranks as screening, not decisions.

**Beta flag (67 characters):**

> Atlas beta: DOM/static-tested only; real-browser visual QA pending.

**Combined limits paragraph (228 characters = 160 + 1 space + 67),
inserted as its own
paragraph immediately after the "Modeled estimates, not measurements…"
paragraph and before the "Data: FEMA…" attribution paragraph:**

> GAO-26-107894: FEMA did not consistently use sensitivity analyses or explain how to apply NRI results with other tools; treat ranks as screening, not decisions. Atlas beta: DOM/static-tested only; real-browser visual QA pending.

**Arithmetic:** 2,735 (approved draft) + 2 (paragraph break) + 228 =
**2,965 characters** — within the owner's ≤3,000 limit with **35
characters spare**. Consequences, all binding:

1. **No URLs in the post body.** 35 characters cannot carry a labelled
   link; links go in the first comment (§3.3) by recorded decision.
   Hashtags are already inside the 2,735 count; nothing may be added
   (no extra hashtag, emoji, or "link in comments 👇" — that sentence
   alone would consume the margin and must instead be the first
   comment's opening line).
2. The ≤2,850 safety target from earlier rounds is **superseded for this
   text** by the owner's ≤3,000 approval plus the two mandatory flags;
   the margin risk is managed instead by: scripted recount of the exact
   frozen paste-ready string (SHA-256 recorded), and in-composer counter
   verification at posting time (the composer is ground truth; LinkedIn
   Help was not retrieved directly — round 13 §4.1). If the composer
   counts >3,000, the pre-agreed trim is prose only (never a Class-1
   qualifier or either flag), re-audited before posting.
3. Inserting the paragraph is an edit to owner-approved text, so the
   resulting 2,965-character string is a **new frozen string**: it needs
   the final Red Team spot-check and is the exact text named in the
   LinkedIn per-platform approval (§4.4). Approval of the 2,735 draft
   does not silently extend to any other string.

If the owner prefers the GAO flag alone in-post (2,735 + 2 + 160 =
2,897) and the beta disclosure only where the app is linked, that is
defensible **only if** "interactive" is simultaneously removed from the
post's second paragraph (leaving "a GIS analysis"), so the post makes no
UI claim needing the flag. Keeping "interactive" while exiling the beta
flag to a comment fails §3.1(ii) and §2. The combined-paragraph version
above is the recommendation because it keeps the employer's-eye claim
and its qualifier in the same detached unit.

### 3.3 First comment (supplements and links only)

Paste-ready structure; URLs inserted only once live and verified
logged-out (§5, Gate 6):

> Links: [Medium article] · [GitHub repo] · [ArcGIS StoryMaps] · [atlas, beta].
> Full methods and limitations: [article link]. GAO-26-107894
> (September 2026) also found DHS did not concur with GAO's
> sensitivity-analysis recommendation; the article treats both findings
> in full. Atlas status: DOM/static-tested only, real-browser visual QA
> pending — layout may be imperfect on some screens; every number in the
> post is audited in the article/repo. Accessibility: no WCAG conformance
> is claimed; the colour ramp is not colourblind-safe standalone
> (numbered legend + exact values are the redundant encoding).

The first comment may *repeat* Class-2 material; it may never be its
only home. Record the reshare-detachment risk in the checklist.

### 3.4 Linked long units (Medium article / GitHub / StoryMaps / long LinkedIn text)

Must be live, final, and actually contain the full treatment **before**
the post links to them (a pointer to a caveat that does not yet exist is
a Class-1 defect in the pointer). Acceptance-checkable contents:

- **Full GAO treatment:** report number + date (GAO-26-107894, September
  2026); both findings (inconsistent sensitivity analysis; no guidance
  on applying NRI results, including with other tools); DHS
  non-concurrence with the sensitivity recommendation; atlas response
  (author's choice-sensitivity analysis in the OECD/JRC sense —
  robustness of ranks/messages to judgement calls, never validation of
  FEMA's model, §7); what the atlas cannot do (propagate unpublished
  FEMA model uncertainty; validate against independent loss data).
  Round-13 manager fixes inserted this into the long LinkedIn text,
  Medium, and StoryMaps Scene 8B; GitHub release notes cite the report
  and robustness-not-validation. Gate 3 (§5) re-greps all four for both
  findings + DHS before any link is published. "Validated/confirmed"
  remains banned for model outputs everywhere.
- **Full beta/residual disclosure:** the §1 unobserved set, E1–E4
  evidence named as itself (45/45; jsdom DOM; static audit; computed
  contrast ≥5.7:1), D1–D6 disposition (§4.1), rollback trigger.
- **Full accessibility residual:** §4.1 numbers and permitted wording.
- **Provenance (Class 3):** exact FEMA attribution/non-endorsement,
  v1.20 pinning, dataset + processed-file SHA-256 hashes, "FEMA did /
  atlas did" separation, reproducibility (scripts, run order), licence
  (§4.2), raw-CSV position (§4.3), reference list (`docs/methodology.md`
  §11).
- **Data-claim ceiling** (round 13 §1.4; `docs/methodology.md` §§2–7):
  percentiles are ranks among scored counties, not probabilities/ratios;
  EAL travels split (buildings / population equivalence at $13.7M /
  agriculture); denominators travel (3,144 vs 3,232; coastal score
  n=500 published values = 436 rated + 64 No Rating placeholder zeros,
  vs coastal EAL n=588; combined flood over 3,232 with 2,644 inland-only
  labelled); historical baseline, not forecast/attribution; county =
  screening layer under MAUP (Openshaw 1984, §7).

---

## 4. Acceptance conditions for the four remaining owner decisions

Each decision is taken explicitly, named, and dated; silence, elapsed
time, and agent consensus are not decisions. Options are the owner's;
conditions are methodological — they state what must be true for either
choice to be defensible.

### 4.1 Accessibility residuals (R13-6 / R9-5, incl. D1–D6)

**The residual, quantified** (`docs/methodology.md` §10; round 13 §5):
app ramp adjacent contrast 1.41–1.95:1 (no adjacent pair ≥3:1; adjacent
3:1 across 7 bins would require 3⁶ = 729:1 end-to-end against an sRGB
maximum ≈21:1, so it is mathematically unavailable beyond 3 bins — the
impossibility excuses adjacent-step 3:1, not non-monotonic luminance);
chart/hero ramps ~1.2–2.4:1; minimum adjacent ΔE under CVD simulation
≈7.2 (protanopia, app), ≈5 (hero); luminance peaks at amber `#c9b458`
and falls to red `#d62828`, so greyscale order of the top bins is not
preserved and some colour-vision-deficient readers will misrank the
highest-risk bins (Crameri et al. 2020, §7) — a data-integrity defect
with an accessibility face. Text ≥5.7:1 by computation (E2); hatches
4.6–5.7:1. Static items: D1 skip target hidden pre-load/on error, D2
`aria-live`/`role="alert"` conflict, D3 undocumented Enter-chooses-first,
D4 mouse-only county shapes + `role="img"` pan/zoom, D5 suite log
mislabels chars as bytes, D6 disabled-state ≈3.4–3.7:1 (WCAG-exempt,
usability only).

**Options:** (a) accept residual + no accessibility claim; (b) fix first
(perceptually uniform monotonic ramp app + charts together, measurement
table recomputed from final hex, PNGs regenerated, new freeze); (c)
source-fix D2/D3 only (cheap, static-verifiable) + accept the rest.

**Acceptance conditions:**
- (a) is defensible only with: §2 permitted wording on every surface
  (grep-verified); the colourblind/WCAG disclosure in every long unit
  and in the first comment (§3.3); D1/D2/D4 named as unobserved
  operation questions inside the §1 residual (they are, above); decision
  recorded with date alongside §1. Note the compounding: accepting this
  residual *together with* R13-1 means the redundant encoding the
  disclosure relies on (numbered legend, exact values) is itself
  unobserved rendered — the long-unit disclosure must say so in those
  words.
- (b)/(c) change bytes → §1 acceptance expires → new hash, suite green,
  §2 table re-applied, Red Team re-verification of changed surfaces.
  Stale §10 numbers after a palette change would convert an honest
  limitation into a false measurement claim; recomputation from final
  hex (adjacent contrast, vs-background, monotonicity, ΔE under
  protanopia/deuteranopia/tritanopia with named simulation model,
  greyscale check) is part of the fix, not an afterthought.
- No option licenses "accessible / colourblind-safe / WCAG compliant"
  (§2). Those claims require E5 + AT evaluation that this package does
  not contain and, per the owner's decision, will not seek via hosting.

### 4.2 Licence

**Options:** (a) split MIT (code) + CC BY 4.0 (content/charts);
(b) MIT only; (c) CC BY 4.0 only; (d) no licence / all rights reserved.
**Conditions:** copyright holder name and year confirmed by the owner
before any licence file is created; licence files prepared for the
publish commit only, not published before §4.4 approval; FEMA source
data is not the author's to relicense under any option — exact FEMA
attribution/non-endorsement (`docs/methodology.md` §12) applies
regardless and must not be contradicted by licence text; third-party
components (CDN libraries at pinned versions, us-atlas geometry,
GENZ2024 patch) keep their own terms and are listed as such in the repo;
if (d), the repo/README must not contain wording implying reuse rights
("feel free to use") that the absence of a licence contradicts.

### 4.3 Raw FEMA CSV (~24 MB) in the repo

**Options:** (a) link to FEMA source + publish CSV SHA-256
(`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`) +
processed `counties.json`; (b) commit raw CSV; (c) Git LFS.
**Conditions:** (a) requires the hash, exact FEMA source URL, dataset
version (v1.20, December 2025), and rebuild scripts/run order
(`docs/methodology.md` §9) in the repo, so reproducibility does not
depend on the author's copy; (b)/(c) additionally require a FEMA
redistribution-terms check recorded before push, and the committed file
must hash-match the pinned SHA-256 (a re-downloaded or line-ending-
converted CSV is a different artefact and reopens headline verification);
whichever option, `data/processed/counties.json` hash in §1 must match
what the repo actually contains at publish time.

### 4.4 Per-platform publish approval

**Platforms, each approved or declined separately:** GitHub, Medium,
ArcGIS StoryMaps, LinkedIn. X has no draft in this package and would
need its own draft, downgrade pass (§2), and approval; approval of the
four named platforms implies nothing about X.
**Conditions:** approval names, per platform, the final frozen text
(for LinkedIn: the exact 2,965-character string of §3.2, SHA-256
recorded), attachments, licence position, and visibility; sequence
GitHub → Medium → StoryMaps → LinkedIn last, so every link in the post's
first comment points at a live, logged-out-verified URL; declining any
platform leaves it unpublished with no effect on the others and no
dangling links to it in approved texts (link removal = new frozen
string = re-audit); approval is the last gate (§5, Gate 6) and cannot
be given "in principle" before Gates 1–5 evidence exists.

---

## 5. Final gate sequence (no hosting step)

Dependency order; a gate is passed only on its stated evidence, and any
byte/string change returns the package to the gate that froze it.

1. **Freeze verified.** Recompute SHA-256 of `app/index.html` and
   `data/processed/counties.json`; equal to §1 values or stop (new
   freeze + re-verification, not publication on drifted bytes). Suite
   45/45 on those bytes.
2. **Downgrades applied.** §2 table applied to every public surface
   (list in §2, current-surface consequences); grep-verified clean of
   prohibited wording; beta disclosure at first interactive mention per
   unit; §1 record pasted into STATUS/decision packet/checklist with
   R13-1 labelled owner-accepted residual everywhere it appears.
3. **Disclosure completeness.** §3.2 limits paragraph inserted; final
   post string frozen, scripted count + SHA-256 recorded (expected
   2,965 chars); long units grepped for full GAO treatment (both
   findings + DHS), beta/residual disclosure, accessibility residual,
   attribution, hashes; first-comment text frozen with link slots.
4. **Remaining decisions taken.** §4.1–4.3 recorded (named, dated);
   licence files / repo contents prepared to match; any byte change
   from §4.1(b)/(c) loops back to Gate 1 with a new §1 acceptance.
5. **Final Red Team pass** on the exact frozen strings, attachments, and
   repo contents (numbers, denominators, downgrades, disclosure
   placement against §3.1 test). No fatal/major open; minors either fixed
   (loop to Gate 1/3) or owner-accepted by name.
6. **Per-platform approval + publish in sequence** (§4.4): GitHub,
   Medium, StoryMaps, then LinkedIn post (in-composer count verified
   ≤3,000 before posting) + first comment with live links. Each surface
   verified live logged-out before the next links to it.
7. **Post-publication monitoring and rollback.** Named trigger: any
   reader-reported or owner-observed rendered-layout/interaction defect
   (P0/P1 in round-13 severity terms: blocks use, or misleads about a
   number/denominator/no-data distinction) → annotate or remove the app
   link and beta-flag wording is strengthened until fixed; a fix is new
   bytes → Gates 1–5 on the new hash before the link returns. STATUS and
   goal log updated with live URLs; stopping the hourly manager schedule
   is proposed to the owner once publication is complete.

Explicitly absent, by owner decision: temporary QA hosting, any
request for it, and any gate conditioned on rendered evidence. If the
owner later volunteers rendered evidence, it upgrades E5 and §2 wording
may be revisited then — as a new decision, not a reopened request.

**Permitted now** (with §2/§3 wording): headline numbers with
denominators; "45/45 tests" dated and hash-tied; jsdom/static evidence
named as itself; computed text contrast with the §2 disclosure; GAO
finding with report number. **Prohibited until the named gate/decision:**
unqualified "publishable/ready"; every §2 prohibited claim; causal/
forecast/attribution language for NRI scores; address/person-level
inference from county values; presenting scores as more settled than
GAO-26-107894 found them; any external publication before Gate 6.

---

## 6. What this instrument does and does not claim

It does not claim the atlas renders correctly, is accessible, or is
colourblind-safe; the evidence for those does not exist and, by owner
decision, will not be gathered via hosting. It claims something narrower
and defensible: that the numbers are audited, the interface logic is
DOM/static-tested, every public sentence is scoped to the evidence class
behind it, the two interpretive limits (GAO; beta status) travel inside
the shortest public unit, the residual risk is owned in writing with an
expiry and a rollback, and the remaining choices are the owner's to take
explicitly. That is the difference between an unverified claim and an
honest beta.

---

## 7. Sources (verified in project files; GAO + jsdom re-verified by web search 2026-12-24)

- FEMA. *National Risk Index Data* (v1.20, December 2025): dataset, data
  dictionary, glossary, metadata, technical documentation, FAQ.
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
  Methodology/hazards overview (December 2025):
  <https://www.fema.gov/sites/default/files/documents/fema_national-risk-index_methodology-hazards-overview.pdf>
- U.S. GAO (September 2026). *Disaster Risk: Improvements Needed to
  Enhance FEMA's National Risk Index* (GAO-26-107894): partially followed
  leading practices; did not consistently use sensitivity analyses to
  verify outputs or inform significant methodology changes; did not
  explain how users should apply NRI results, including with other
  tools; DHS concurred with two recommendations, did not concur with
  the sensitivity-analysis recommendation.
  <https://www.gao.gov/products/gao-26-107894>
  <https://files.gao.gov/reports/GAO-26-107894/index.html>
- OECD/European Commission JRC (2008). *Handbook on Constructing
  Composite Indicators*: uncertainty/sensitivity analysis gauges whether
  composite values, ranks, and messages survive judgement calls.
  <https://doi.org/10.1787/9789264043466-en>
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. CATMOG 38.
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2* — W3C
  Recommendation, current edition 12 December 2024 (SC 1.4.1, 1.4.3,
  1.4.10, 1.4.11, 2.4.7, 2.4.11 as discussed).
  <https://www.w3.org/TR/wcag/>
- Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of
  colour in science communication. *Nature Communications* 11:5444.
  DOI 10.1038/s41467-020-19160-7.
  <https://www.nature.com/articles/s41467-020-19160-7>
- jsdom project documentation — "does not have the capability to render
  visual content"; layout unimplemented.
  <https://github.com/jsdom/jsdom>
- NIST SP 800-37 Rev. 2 (Risk Management Framework), via NIST CSRC
  glossary — named-official residual-risk acceptance; analogy only (§1).
  <http://csrc.nist.gov/glossary/term/authorization_to_use>
- LinkedIn limits (secondary, converging; LinkedIn Help not retrieved
  directly): post ≤3,000 characters; in-composer verification required.
  <https://www.feedhive.com/blog/linkedin-post-character-limit>
  <https://personeur.com/blog/linkedin-post-character-limit/>
- Project-internal: `review/methodology_round13.md` (Tier-A protocol,
  residual paths, disclosure standard, D1–D6), `docs/methodology.md`
  (NRI construction, denominators, rounding, §9 reproducibility/hashes,
  §10 colour audit, §12 attribution),
  `docs/decision_packet_round13.md` (owner decisions as of round 13),
  `content/linkedin_post_trimmed_round12.md` (2,735-char approved short
  draft, recounted this round), `tests/qa_report_round13.md` (45/45,
  static audit, frozen hashes), `STATUS.md` (round-13 state).

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
