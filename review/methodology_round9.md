# Methodology Round 9 — Real-Browser QA and Build Freeze (R8-1), Accessibility Residual (R8-4), and LinkedIn Length as Science Communication

**Project:** U.S. Climate & Flood Risk Atlas
**Scope:** methodology-repair agent, round 9. This file only; no other
surface was edited and nothing is authorized for external publication.
**Inputs read this round:** `STATUS.md`, `review/red_team_round8.md`,
`review/methodology_round8.md`, `docs/methodology.md`.
**Citation discipline:** external sources in §5 were checked by web search
in this round (2026-12-24); URLs are reproduced verbatim from the search
results. Where a primary page could not be retrieved directly (LinkedIn
Help, §3.1), that limitation is stated and the final verification step is
made an acceptance condition rather than assumed. Project-internal facts
are from the four inputs above. No citation, number, or URL below was
invented.

**Verdict:** concur with Red Team round 8 — **reject, do not publish
yet.** The headline numbers are not the problem; they recompute exactly.
What remains is (i) evidence that the flagship app, in one identified
build, actually renders and operates in a real browser, (ii) a recorded
decision on a quantified accessibility residual, and (iii) a LinkedIn
text that fits the channel without amputating the caveats that make the
numbers true. Each is specified below as a method with measurable
acceptance conditions, so closure can be verified rather than asserted.

---

## 0. Governing principles

1. **A QA result is a measurement of an identified artifact.** A
   screenshot, a test run, or an accessibility ratio describes exactly
   one byte sequence. If the bytes change, the measurement describes a
   build that no longer exists. This is the same identity logic as
   release-integrity practice: NIST's Secure Software Development
   Framework (SSDF) practice PS.2 asks producers to provide a mechanism
   for verifying software release integrity — cryptographic hashes are
   the standard mechanism — precisely so a recipient can confirm the
   artifact received is the artifact that was checked (§5). R8-1 is that
   principle applied internally: freeze first, measure second, publish
   only what was measured.
2. **Accessibility is redundant encoding plus honest claim limits, not a
   palette adjective.** WCAG 2.2 success criteria are written as
   testable statements (§5); "accessible" and "colourblind-safe" are
   conformance-flavoured claims that require an evaluation methodology
   (WCAG-EM, §5), not a contrast computation alone. Where a criterion
   cannot be met by construction (adjacent-bin 3:1, §2.2), the
   defensible position is maximum feasible separation + non-colour
   redundancy + disclosed residual + a named decision-maker.
3. **Channel length is a communication-design constraint, not an editing
   inconvenience.** The National Academies' consensus report
   *Communicating Science Effectively* (2017) rejects the "deficit
   model" — the idea that effective communication is simply conveying
   more information — and frames effectiveness as depending on purpose,
   audience, setting, tools, and channel (§5). A 9,618-character draft
   forced into a 3,000-character post by deletion is deficit-model
   thinking; the repair is a layered architecture in which each layer
   is complete for its purpose (§3).

---

## 1. R8-1 — Build freeze and real-browser visual QA

### 1.1 Diagnosis

Per `review/red_team_round8.md`: during round 8, `app/index.html`
changed at least three times under the reviewer (79,084 B →
82,415 B → 87,890 B → 89,852 B), invalidating the frozen hash then in
`STATUS.md` and every line citation made against it;
`tests/qa_screenshots/` contained only round-4/round-5 jsdom
rasterisations predating the current build by hours; the app — including
its new skip-link/ARIA/keyboard code — had never been seen rendered in a
real browser at desktop or ~390 px width. `STATUS.md` (round 8) records
a later candidate freeze, app SHA-256
`3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`,
with the dynamic case-study split pointer fixed and tests 45/45. That
hash is a *candidate* freeze only: this round did not re-hash the tree,
and a hash recorded in a status file is not a freeze until parallel
edits stop and the hash is re-verified at QA time (§1.2).

jsdom evidence does not substitute: it executes DOM logic but does not
perform layout, paint, font rendering, CSS media queries, focus
visibility, touch targets, or CDN runtime behaviour in a browser engine.
A green unit suite (45/45) likewise does not render pixels. Both are
necessary; neither is sufficient for any rendered-layout claim.

### 1.2 The freeze protocol (method)

1. **Declare the freeze in writing** (in `STATUS.md`, by the manager):
   freeze ID (date + short hash), UTC timestamp, freeze owner, and the
   list of frozen paths. Minimum frozen set: `app/index.html`,
   `data/processed/counties.json`, the map geometry files the app loads
   at runtime (`maps/counties-10m.json`, `maps/missing_counties.geojson`
   per `docs/methodology.md` §8), and the pinned CDN script versions
   named in the HTML (`d3@7.9.0`, `topojson-client@3.1.0`,
   `d3-geo-projection@4.0.0`, `d3-composite-projections@2.0.0`).
   Static chart/hero PNGs destined for publication are frozen by the
   same manifest if they will be published from this build.
2. **Record SHA-256 for every frozen file** in the freeze declaration
   (SSDF PS.2 logic, §0). One hash for the HTML alone is insufficient:
   the app is HTML + JSON data + geometry + CDN code, and a change to
   any one changes what renders.
3. **Stop parallel edits to frozen paths.** Other agents may work on
   non-frozen surfaces (drafts, review, docs) during QA. Any edit to a
   frozen path — however small, however obviously correct — voids the
   freeze, increments the freeze ID, and restarts QA at §1.3 (delta
   re-QA per §1.4 is allowed only *after* a completed pass, for
   defect fixes).
4. **Re-hash immediately before and after the QA session** and record
   both values in the QA report. Identical pre/post hashes are the
   evidence that the measured build is the frozen build.
5. **Serve the frozen bytes, not a working copy.** QA runs against a
   browser-reachable URL serving exactly the frozen files (hosting
   choice requires user approval; nothing in this note authorizes
   external hosting or publication). Record the URL, and verify the
   served `app/index.html` hashes to the manifest value where the
   serving route permits it; where it does not, record that limitation.

### 1.3 The QA matrix (method)

Adapted from WCAG-EM's five steps — define scope, explore, select a
representative sample, evaluate, report (§5) — with the "sample" here
being complete user processes on a single-page app, evaluated in full
rather than sampled.

**Environments (minimum):**

| Axis | Required values |
|---|---|
| Viewport | Desktop ≥1280 CSS px wide; mobile 390 CSS px wide; reflow check at 320 CSS px (WCAG SC 1.4.10) |
| Browser | Name + version + OS recorded for each pass; at least one Chromium-family and, if available, one non-Chromium engine |
| Network | Cold cache, CDN reachable (the published condition); one reload with cache warm |
| Input | Mouse/touch **and** keyboard-only full pass |
| Display settings | Default; 200% zoom (SC 1.4.4); `prefers-reduced-motion`; forced-colors mode where the browser supports it |

**Test cases (each: action → expected observable → screenshot/log):**

- **QA-01 Load:** page loads with 0 console errors and 0 failed network
  requests; map renders with all territory inset callouts (PR/VI/GU/MP/AS)
  visible in-frame, legible, and non-overlapping at both viewports.
- **QA-02 Pre-load state:** metric/hazard controls are disabled or
  queued before data load; no "—" legend or half-rendered state is
  reachable by fast clicking (the round-4 defect class).
- **QA-03 Legend:** bins numbered 1–7 with numeric ranges; the
  "colour alone does not identify a bin" note present; hatching for
  Insufficient Data / Not Applicable distinguishable and labelled.
- **QA-04 Search + report card:** searching Suffolk County, NY returns
  the card showing risk score 97.3 (#85 of 3,144), RESL 94.1, tornado
  74.7, inland flood $193M, combined flood $219M (#33 of 3,232), with
  denominators and the B/A/P component split or an explicit pointer to
  it **in the dynamically rendered text** (the R8-2 surface).
- **QA-05 Metric/hazard switching:** every metric and a representative
  set of hazards (at minimum inland flood, coastal flood, hurricane)
  switch without error; each view's denominator/n= updates correctly
  (e.g. coastal score n=500 vs coastal EAL n=588 are not conflated).
- **QA-06 Keyboard-only:** skip link is first focusable element and
  works; tab order is logical; focus indicator visible on every
  control and never entirely obscured (SC 2.4.7, 2.4.11); combobox
  search operable with arrow keys + Enter + Escape; map keyboard
  navigation (added round 8) moves/identifies counties and exposes
  exact values without a pointer.
- **QA-07 Target size:** every pointer target measures ≥24×24 CSS px
  or meets a stated SC 2.5.8 exception (spacing/inline/equivalent
  control), measured in the rendered layout at 390 px, not from source.
- **QA-08 Reflow/zoom:** at 320 CSS px and at 200% zoom, non-map
  content reflows without two-dimensional scrolling and without loss of
  content or function (SC 1.4.10, 1.4.4); the map itself may pan/zoom
  as the excepted complex graphic, but its controls and legend may not
  be clipped.
- **QA-09 Motion/forced colours:** reduced-motion setting suppresses
  non-essential animation; forced-colors mode keeps controls, focus,
  legend, and hatching identifiable.
- **QA-10 Dragging alternative:** any function operable by dragging
  (map pan) is also achievable by single-pointer/keyboard controls
  without dragging (SC 2.5.7), or the exception is documented.
- **QA-11 Text alternatives:** the map and each chart have a text
  alternative conveying the same headline values (SC 1.1.1); static
  PNGs destined for posts carry alt text with the key numbers, not
  "map of flood risk".
- **QA-12 Automated scan (supplementary):** an automated accessibility
  checker run on the frozen build, report committed. Automated results
  support, and never replace, QA-01…QA-11: WCAG criteria are designed
  to be tested by a combination of automated testing and human
  evaluation (§5).

**Evidence package:** screenshots (viewport + full-page) for QA-01,
QA-03, QA-04, QA-06 at desktop and 390 px, committed under
`tests/qa_screenshots/` with filenames encoding freeze ID + case +
viewport; console/network log; the environment table as actually run;
pre/post hashes; defect list with severity. Screenshots from jsdom or
from any earlier build do not count toward this package and must not be
presented as if they do.

### 1.4 Defect handling and delta re-QA

- **Severity gate:** zero open defects that misstate a number, hide a
  control, break keyboard operation, or clip content at 390/320 px
  (call these P0/P1). Cosmetic defects (P2) may remain only with
  explicit written user acceptance recorded in the QA report.
- **Any fix creates a new freeze ID.** Re-QA then covers: every case
  touching the changed surface **plus** a smoke pass of QA-01, QA-04,
  QA-05, QA-06 at both viewports, **plus** the full test suite green on
  the new hash. A fix verified only by reading the diff does not close
  a QA defect — that is the R8-2 failure mode.
- **Suite on the frozen tree:** the 45/45 claim must be re-run against
  the frozen bytes and dated; a suite result from a different tree
  state is not evidence about this build.

### 1.5 Acceptance conditions — R8-1 closes when all hold

1. Freeze declared with SHA-256 manifest for all frozen paths (§1.2),
   and pre/post QA hashes identical to the manifest.
2. QA-01…QA-12 executed in a real browser on exactly that build, at
   desktop and 390 px (plus 320 px reflow), evidence package committed
   as specified.
3. Zero P0/P1 defects open; P2 defects fixed or user-accepted in
   writing; any fix re-QA'd per §1.4 under a new freeze ID.
4. Test suite green on the final frozen hash, dated in `STATUS.md`.
5. No rendered-layout claim anywhere ("legible callouts", "mobile
   layout verified", "keyboard navigation works") predates or exceeds
   this evidence.

---

## 2. R8-4 — Accessibility residual: ramp contrast, colour-vision deficiency, WCAG 2.2

### 2.1 Diagnosis (quantified, from `docs/methodology.md` §10)

- **Text passes by computation:** all app text ≥5.7:1; chart/hero text
  5.7–17.3:1 — above SC 1.4.3 AA (4.5:1 normal text, 3:1 large text).
- **App ramp:** 7 steps, adjacent contrast 1.41–1.95:1; darkest two
  steps 1.37:1 and 2.06:1 against the map background; luminance
  non-monotonic at the top (amber `#c9b458` peaks, then red `#d62828`),
  so greyscale order of the top bins is not monotonic; minimum adjacent
  ΔE under colour-vision simulation: protanopia 7.2, deuteranopia 8.2,
  tritanopia 10.4 (CIE76, 3×3 simulation matrices).
- **Chart/hero ramps (unchanged by the app fix):** adjacent steps
  ~1.2–2.4:1, darkest steps 1.4–2.5:1 against navy, smallest hero steps
  ΔE ≈5 under simulation.
- **Hatching passes in the app:** 4.6–5.7:1 between stripes (above the
  SC 1.4.11 3:1 graphical-object threshold), distinguished by angle and
  wording, not colour alone.
- **Round-8 additions** (keyboard map navigation, combobox search, text
  alternatives, control borders 3.5:1, reduced-motion/forced-colors per
  `STATUS.md`) are **unrendered code** until §1.3 passes; they retire
  nothing yet.

### 2.2 Why adjacent 3:1 is not the target — and what is

Six adjacent steps at ≥3:1 each require an end-to-end luminance ratio
of 3⁶ = 729:1; the maximum contrast available in sRGB is ≈21:1. No
7-bin ramp — indeed no ramp with more than 3 bins — can meet adjacent
3:1 throughout. Promising it would be a false claim. SC 1.4.11 requires
3:1 for parts of graphics *required to understand the content*; the
atlas's position is that bin identity is carried redundantly (numbered
legend with numeric ranges, FEMA rating words, exact values via
search/report card/table, opposite-angle hatching), so the fill-to-fill
step is not the sole required cue, satisfying SC 1.4.1 (Use of Color:
colour is not the only visual means of conveying information). That is
a reasoned interpretation, not a conformance finding.

The scientific-colour literature sharpens what "better" means beyond
contrast ratios. Crameri, Shephard & Heron (2020, *Nature
Communications*) show that colour maps with uneven gradients or
red–green structure visually distort data and are unreadable to readers
with colour-vision deficiency, and that scientifically derived maps
report true data variations and remain accessible under deficiency
(§5). The current app ramp's amber→red top end is exactly the
non-monotonic-luminance, red-involving structure that literature warns
against: in greyscale or under protanopia the highest bin can read as
*less* intense than the bin below it. Harrower & Brewer (2003) provide
the cartographic counterpart: sequential schemes matched to data type
and class count, with colourblind-safe filtering as an explicit design
constraint (§5). Perceptually uniform sequential maps in the viridis
family are designed to be perceptually uniform in colour and in
greyscale and robust to common colour-vision deficiencies (§5). None of
these sources licenses the word "colourblind-safe" for a specific
7-bin discretisation on a navy background without measuring that
discretisation — which is the protocol in §2.4.

### 2.3 The decision the owner must record (agents do not choose)

- **Option A — Accept the residual with disclosure.** No palette
  change. Permitted wording wherever accessibility is mentioned:

  > Text contrast meets WCAG AA thresholds by computation (all app text
  > ≥5.7:1). Choropleth ramps are not colourblind-safe as a standalone
  > encoding (adjacent-bin contrast 1.41–1.95:1 in the app, ~1.2–2.4:1
  > in static charts; greyscale order of the top app bins is not
  > monotonic); bins are therefore numbered with numeric ranges in
  > every legend, FEMA rating words accompany scores, exact values are
  > available via search and report cards, and no-data is hatched.
  > This is a computed check, not a WCAG conformance claim.

- **Option B — Replace ramps with a perceptually uniform, monotonic
  sequential scheme** (ColorBrewer sequential colourblind-safe scheme
  or a viridis-family discretisation, adapted to the navy/teal identity
  only insofar as the measurements in §2.4 still pass), applied to app
  **and** chart/hero scripts together — fixing the app alone while
  static charts keep the old ramp recreates the R7-5 split. Then:
  recompute §2.4 metrics, regenerate all 9 PNGs, re-run the suite, and
  redo §1.3 captures on the new freeze. Option B improves the residual;
  it does not eliminate it (adjacent 3:1 remains impossible) and does
  not by itself support any conformance claim.
- **Option C — Reduce bin count** (e.g. 7 → 5) with either palette.
  Fewer, wider bins increase adjacent separation at the cost of
  resolution; legitimate only if bin edges remain FEMA-meaningful
  (rating bands) and every legend/range/denominator updates together.
  C may be combined with B; it is not a shortcut around measurement.

Whichever option: the decision, date, and chosen wording are recorded
in `STATUS.md` and the publish checklist before publish approval.
Silence is not acceptance (round-8 position, retained).

### 2.4 Measurement protocol (applies to the current ramp under A, and
to any candidate under B/C)

For **every** ramp that will be published (app, each chart script, hero
maps), publish a table with: hex values in order; adjacent-step WCAG
contrast ratios; each step vs its actual background; relative luminance
per step; adjacent ΔE under protanopia, deuteranopia, and tritanopia
simulation and in greyscale. Simulation method must be named and
reproducible — Machado, Oliveira & Fernandes (2009) is the reference
physiologically based model, validated with colour-vision-deficient
participants and handling normal vision, anomalous trichromacy, and
dichromacy in one framework (§5); whichever model is used, severity
(dichromacy = 1.0) and colour space of application must be stated, since
ΔE values are not comparable across methods.

**Project gates (explicitly project gates, not WCAG thresholds):**

1. Relative luminance **strictly monotonic** across the ramp in the
   direction of increasing value (this alone fails the current app
   ramp's amber→red top end and is the single highest-value fix).
2. Minimum adjacent ΔE (CIE76, named simulation) **≥8 under each of
   protanopia/deuteranopia/tritanopia and ≥5 in greyscale**, i.e.
   strictly better than the current hero minimum (≈5) and at least the
   current app minimum under protanopia (7.2) with margin. If a
   candidate ramp cannot meet this at 7 bins, that is evidence for
   Option C, not for lowering the gate silently; any gate change is
   recorded with its reason.
3. Text ≥4.5:1 (normal) / ≥3:1 (large) per SC 1.4.3, computed without
   rounding; UI component boundaries, focus indicators, and hatching
   ≥3:1 per SC 1.4.11 (round-8 control borders at 3.5:1 and hatches at
   4.6–5.7:1 already meet this by computation — to be confirmed
   rendered, §1.3).
4. Redundancy audit passes: every coloured encoding has a non-colour
   path to the same value (numbered/ranged legend + rating word +
   exact value via search, card, or table + alt text for static
   images), checked surface by surface, not asserted globally.

### 2.5 WCAG 2.2 criteria beyond colour (the round-8 code must be
evaluated against these, rendered)

WCAG 2.2 (W3C Recommendation, current edition 12 December 2024) adds
nine criteria to 2.1, of which the ones live for this app are:
**2.4.11 Focus Not Obscured (Minimum), AA** — focused component not
entirely hidden by author-created content; **2.5.7 Dragging Movements,
AA** — dragging functions have a single-pointer alternative;
**2.5.8 Target Size (Minimum), AA** — targets ≥24×24 CSS px or a stated
exception. (3.2.6 Consistent Help, 3.3.7 Redundant Entry, and 3.3.8
Accessible Authentication have no surface in this app — no help
mechanism repeated across pages, no multi-step entry, no sign-in — and
should be recorded as not applicable with that reason, not silently
omitted.) Together with the carried-over criteria exercised in §1.3
(1.1.1, 1.4.1, 1.4.3, 1.4.4, 1.4.10, 1.4.11, 2.1.1 Keyboard, 2.4.7 Focus
Visible), these form the evaluation set. Following WCAG-EM, the report
states scope, target level (AA), sample (the §1.3 processes), and
findings per criterion — and, per WCAG-EM's own caution, a sample-based
evaluation alone does not support a whole-product conformance claim
(§5). The permitted claim after §1.3 + §2.4 is therefore criterion-level
("evaluated against the listed WCAG 2.2 AA criteria on build
`<freeze ID>`; residual as disclosed"), never "WCAG compliant" or
"accessible" unqualified, unless a full conformance evaluation
including assistive-technology testing is actually performed.

### 2.6 Acceptance conditions — R8-4 closes when all hold

1. Owner decision recorded (Option A with §2.3 wording, or B/C
   implemented) with date, in `STATUS.md` and the publish checklist.
2. §2.4 measurement table published for every published ramp; gates
   1–4 pass, or each failing gate is named in the disclosed residual
   the owner accepted under Option A.
3. §1.3 rendered evidence (QA-03, QA-06…QA-11) shows legend numbering,
   hatching, callouts, keyboard paths, focus, target size, and reflow
   operating as documented, on the frozen build.
4. Criterion-level evaluation report per §2.5 exists; no surface claims
   more than §2.5 permits; editorial choices bundled into R8-4
   (Medium title, GitHub name/description, StoryMaps notes) are
   resolved and recorded, with unchosen options removed from
   publishable text.

---

## 3. LinkedIn length (9,618 characters vs 3,000 limit) as science communication

### 3.1 Diagnosis

`STATUS.md` (round 8) records the LinkedIn draft at 9,618 characters
against a 3,000-character post limit, flagged as a new major needing a
user choice (shorten vs article/document). Arithmetic: the draft is
3.21× the limit; fitting it into a post requires deleting 6,618
characters, i.e. 68.8% of the text. Compression of that magnitude is not
editing; it is a different document, and the parts most easily deleted
(denominators, component splits, baseline-not-forecast framing) are
precisely the parts that keep the remaining numbers from misleading.
Secondary sources checked this round, all citing LinkedIn Help's "Post
and share updates" page and checked in December 2026, converge on:
posts ≤3,000 characters including spaces and line breaks, with
LinkedIn's own advice being to write an article instead for longer
text; article bodies are reported at up to 125,000 characters (§5).
**Honest limitation:** the LinkedIn Help page itself was not retrieved
directly in this round, so 3,000 is treated as the working constraint
(it is also the figure in `STATUS.md`) and final verification in the
composer is an acceptance condition (§3.5), not an assumption.

### 3.2 Method: layered communication, one main message per layer

The National Academies (2017) frame effective science communication as
matching approach to purpose, audience, and channel, and reject the
deficit model (§5). The CDC Clear Communication Index operationalises
the same point for a single material: identify the primary audience and
communication objective, state **one main message** (1–3 short
sentences), place it at the top/beginning, use words the audience uses,
explain unfamiliar terms where used, and chunk information (§5). CDC
plain-language guidance adds: put the most important message first,
present the rest in order of importance, one idea per sentence (§5).

Applied here, the audience is prospective employers and GIS peers
scanning a feed; the objective is to demonstrate competence and invite
inspection of the full work — not to transfer the full methodology in
the feed. The architecture is therefore three layers, each complete for
its purpose, none a mutilated version of another:

- **Layer 1 — the post (≤3,000 characters):** one main message, the
  two or three strongest numbers with denominators, the one-sentence
  limitation that prevents misreading, and a pointer to Layer 2/3.
- **Layer 2 — the long form (LinkedIn article and/or Medium, already
  drafted):** full findings, Suffolk case study, sensitivity,
  limitations, reproducibility. The existing 9,618-character text
  belongs here, edited as an article, not deleted down to a post.
- **Layer 3 — the evidence (atlas app, GitHub, methodology doc):**
  inspectable data and code; the post and article link to it and say
  what the reader will find there.

### 3.3 Options matrix (owner chooses; recommendation stated)

| Option | Form | Assessment |
|---|---|---|
| **A (recommended)** | Short post (Layer 1) + link to article/Medium (Layer 2) + atlas/GitHub (Layer 3) | Matches channel to purpose; caveats survive in the layer built for them; post remains true standalone |
| B | LinkedIn article only, no teaser post | Fits length, but articles surface differently in feed; loses the scannable main message |
| C | Document/carousel post (PDF pages) | Length fits, but text in page images is hostile to screen readers and search unless every page's content is duplicated in alt text/post text; numbers become unquotable and unverifiable by copy |
| D | Post + continuation in comments | Rejected: fragments the argument, comment limits and ordering are outside author control, caveats detach from claims |
| E | Multi-post series | Legitimate later (one hazard/county per post); does not solve the launch post and multiplies approval/verification load |

### 3.4 Character budget for Layer 1 (measurable)

Target **≤2,850 characters** for the final post string — a 5% safety
margin under 3,000 for link/hashtag/mention counting differences and
last edits — counted on the exact string to be pasted, including
spaces, line breaks, hashtags, mentions, and the URL, with no emoji or
Unicode-styled letters (their counting is inconsistent across counters
and they add nothing for this audience).

| Block | Budget (chars) | Content rule |
|---|---:|---|
| Main message | 240 | One claim, first lines, no preamble (CDC: main message at top) |
| National finding | 450 | $154B/yr, combined flood $66.3B = 43.1%, denominator 3,232, B/A/P split named |
| Suffolk case | 550 | 97.3 percentile #85 of 3,144 "Relatively High"; inland $193M; combined flood $219M #33 of 3,232 |
| Method in brief | 550 | FEMA NRI v1.20, 18 hazards, 3,232 counties; percentile ≠ probability; historical baseline, not a forecast |
| What was built | 400 | Interactive atlas, reproducible pipeline, tests — the employability signal |
| Limits + accessibility | 300 | County screening layer (MAUP), EAL includes population equivalence, ramp residual one line |
| Pointer + hashtags | 200 | Link to Layer 2/3 with what is there; ≤3 hashtags |
| Buffer | 160 | Absorbs counting differences |
| **Total** | **2,850** | |

**Non-negotiable retentions** (deleting any one to fit length reopens a
major objection): historical-baseline-not-a-forecast; percentile is a
rank, not a probability; every rank/score carries its denominator
(3,144 scored vs 3,232 records; combined flood defined over 3,232 with
2,644 inland-only); EAL is not property damage (population equivalence
named); exact FEMA attribution. If the budget cannot hold these, the
post carries fewer findings — never fewer caveats per finding.

**Compression creates new error surface.** A shortened post is a new
text: every number, denominator, and rating word in it must be
re-verified against the CSV by the Red Team on the frozen final string
(hash-recorded like §1.2), because round 4–8 verification of the long
draft does not transfer to a rewrite. The image attached to the post
carries alt text with its key numbers (§1.3 QA-11), and the post text
must remain true and complete if the image is never seen.

### 3.5 Acceptance conditions — the LinkedIn-length major closes when
all hold

1. Owner records the chosen option (§3.3) before any posting; nothing
   is posted without per-platform user approval (standing rule).
2. Final Layer-1 string counted by script on the exact paste-ready
   text: **≤2,850 characters** (hard limit 3,000), count and SHA-256
   of the string recorded; composer counter verified against the
   script count at posting time (discharging the §3.1 limitation).
3. Budget blocks (§3.4) respected in substance; all non-negotiable
   retentions present verbatim in meaning; one main message in the
   opening lines.
4. Red Team spot-check of the frozen final string: every number,
   denominator, and rating recomputes; no claim exceeds the evidence
   gates in §1.5/§2.6 (e.g. no "accessible", no rendered-layout claim
   before QA passes).
5. Layer 2/3 targets exist and are linked accurately at posting time —
   no placeholder links, no "link in comments" workaround (Option D).

---

## 4. Integrated gate sequence and claim limits

Order matters because each gate freezes the artifact the next one
measures:

1. **Decide** R8-4 option (§2.3) and LinkedIn option (§3.3) — owner
   decisions, recorded. (Palette change under B/C must precede freeze.)
2. **Freeze** (§1.2) → **real-browser QA** (§1.3) → defect loop (§1.4).
3. **Measure** ramps on the frozen build (§2.4) and write the
   criterion-level evaluation (§2.5).
4. **Write Layer 1 to budget** (§3.4), freeze the string, Red Team
   spot-check (§3.5.4).
5. **Owner approval per platform**, including licence, raw-CSV
   inclusion, and explicit acceptance of any disclosed residual.
   Nothing external before this step.

**Permitted claims now:** headline numbers with denominators as
recomputed in round 8; "test suite 45/45" dated and tied to a tree
state; text-contrast-by-computation with the §2.3 disclosure wording.
**Prohibited until the named evidence exists:** "publishable";
"WCAG compliant" / "accessible" / "colourblind-safe" unqualified; any
rendered-layout or keyboard-operation claim (until §1.5); any LinkedIn
text over the §3.5 count or stripped of §3.4 retentions; causal,
forecast, or climate-attribution language for NRI scores (standing
ceiling from `docs/methodology.md`).

---

## 5. Sources (checked by web search this round, 2026-12-24)

- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2* — W3C
  Recommendation (first published 5 October 2023; current edition
  12 December 2024); success criteria as testable statements; new
  criteria include 2.4.11 Focus Not Obscured (Minimum), 2.5.7 Dragging
  Movements, 2.5.8 Target Size (Minimum). <https://www.w3.org/TR/wcag/>
- W3C WAI. *WCAG Evaluation Methodology (WCAG-EM)* overview — five
  steps (define scope, explore, select representative sample, evaluate,
  report); supporting resource, defines no additional requirements.
  <https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/>
- Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of
  colour in science communication. *Nature Communications* 11:5444.
  DOI 10.1038/s41467-020-19160-7.
  <https://pmc.ncbi.nlm.nih.gov:443/articles/PMC7595127/>
- Harrower, M., & Brewer, C. A. (2003). ColorBrewer.org: An online tool
  for selecting colour schemes for maps. *The Cartographic Journal*
  40(1):27–37. DOI 10.1179/000870403235002042. See also Brewer,
  Hatchard & Harrower (2003), ColorBrewer in print, *Cartography and
  Geographic Information Science* 30(1):5–32,
  DOI 10.1559/152304003100010929.
  <https://pure.psu.edu/en/publications/colorbrewer-in-print-a-catalog-of-color-schemes-for-maps>
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A
  physiologically-based model for simulation of color vision
  deficiency. *IEEE Transactions on Visualization and Computer
  Graphics* 15(6):1291–1298. DOI 10.1109/TVCG.2009.113.
  <https://pubmed.ncbi.nlm.nih.gov/19834201/>
- Viridis colour maps (van der Walt & Smith): perceptually uniform in
  colour and greyscale, robust to common colour-vision deficiencies —
  package documentation. <https://cran.rstudio.com/web/packages/viridis/vignettes/intro-to-viridis.Rmd>
- NIST. *Secure Software Development Framework (SSDF)*, SP 800-218 —
  practice PS.2, provide a mechanism for verifying software release
  integrity (PS.2.1: make integrity verification information available
  to acquirers). <https://www.nist.gov/document/eo-14028-presentation-nist-secure-software-development-framework-ssdf>
- National Academies of Sciences, Engineering, and Medicine (2017).
  *Communicating Science Effectively: A Research Agenda*. The National
  Academies Press. Deficit model rejected; effectiveness depends on
  purpose, audience, setting, tools, and channel.
  <https://nap.nationalacademies.org/catalog/23674>
  Summary: <https://www.nationalacademies.org/news/new-report-recommends-research-agenda-for-effective-science-communication>
- CDC. *Clear Communication Index* score sheet (revised July 2014) —
  identify primary audience, objective, and one main message (1–3 short
  sentences) placed at the top; explain unfamiliar terms where used.
  <https://www.cdc.gov/ccindex/pdf/full-index-score-sheet.pdf>
- CDC. *Plain Language Materials & Resources* — most important message
  first, order by importance, chunking, one idea per sentence.
  <https://www.cdc.gov/health-literacy/php/develop-materials/plain-language.html>
- LinkedIn post limit (secondary, converging; LinkedIn Help page not
  retrieved directly this round — see §3.1): posts ≤3,000 characters
  including spaces/line breaks per LinkedIn Help "Post and share
  updates", longer text directed to articles; article body reported up
  to 125,000 characters. Checked December 2026 by the sources below.
  <https://www.feedhive.com/blog/linkedin-post-character-limit>
  <https://www.exeedin.com/post/linkedin-character-limits>
- Project-internal: `STATUS.md` (round-8 state, candidate freeze hash,
  9,618-character LinkedIn draft), `review/red_team_round8.md` (R8-1,
  R8-4 evidence and acceptance), `review/methodology_round8.md`
  (canonical-status and residual framework), `docs/methodology.md`
  (§8 runtime files, §10 computed accessibility results).

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
