# Methodology Round 13 — Executable Acceptance Protocols for R12-1 and R12-2

**Project:** U.S. Climate & Flood Risk Atlas
**Role:** methodology-repair agent, round 13. This file only; no other
surface was edited and nothing is authorized for external publication.
**Inputs read:** `STATUS.md` (round-12 manager state),
`review/red_team_round12.md` (R12-1…R12-8),
`review/methodology_round12.md`, `review/methodology_round5.md`,
`docs/methodology.md`, `docs/decision_packet_round12.md`,
`content/linkedin_post_trimmed_round12.md`, `tests/qa_report_round12.md`.
**Citation discipline:** no new external reference is introduced in this
round. Every source cited was already verified and recorded inside this
project (`docs/methodology.md` §11, `review/methodology_round5.md` §11,
`review/methodology_round12.md` §7, the last checked by web search on
2026-12-24). URLs are reproduced verbatim from those files. Where this
note proposes wording, it is labelled *proposed wording*, not attributed
to any source.

**Verdict:** concur with Red Team round 12 — **reject, do not publish
yet**. The numerical core is not in dispute: round 12 recomputed every
headline from `data/NRI_Table_Counties.csv` and found no error, both
frozen hashes match (`app/index.html` SHA-256
`3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
`data/processed/counties.json` SHA-256
`6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`),
and the suite passes 45/45. The two open majors are not arithmetic
failures; they are *evidence–claim mismatches* awaiting owner decisions:
(R12-1) a rendered artefact that has never been observed rendered, and
(R12-2) a communication form not yet chosen, whose short text cannot
carry everything the publish plan assigns to it. Round 12 pre-registered
the acceptance tests. This round converts those tests into (a) a
runbook that can be executed the same hour the owner approves QA
hosting, with binary pass/fail criteria fixed in advance (§2); (b) a
residual-acceptance instrument with exact claim-downgrade wording for
the path where QA hosting is refused (§3); (c) a disclosure-completeness
standard that decides, on methodological grounds rather than taste,
where the GAO disclosure and each warning must live in a short post
versus a linked article (§4); and (d) disposition of the accessibility
residuals, including the six static-audit items D1–D6 from
`tests/qa_report_round12.md` (§5). §6 is the integrated gate sequence.

One factual correction to the working assumption in the round-12
materials, established by grep in this round: the GAO disclosure is
**not** absent from the long forms. `content/linkedin_post.md` (long)
states the sensitivity work follows "GAO and OECD/JRC guidance";
`content/medium_article.md` states the GAO finding that FEMA did not
consistently publish sensitivity analyses; `content/github_release_notes.md`
cites GAO-26-107894 by number. What is missing everywhere in
publishable drafts is the second half of the GAO finding as recorded in
`review/methodology_round12.md` §1.4 — that FEMA did not explain how
users should apply NRI results with other tools, and that DHS did not
concur with the sensitivity-analysis recommendation. §4.3 treats this
as a completeness defect in the long form, not only the short form.

---

## 1. Governing principles (inherited, restated only where load-bearing)

1. **Three terminal states** (round 12 §1.1): *closed by evidence*,
   *owner-accepted residual* (named, dated, claims downgraded, never
   recorded as closed), or *open*. Silence, elapsed time, and agent
   consensus are not states. The NIST Risk Management Framework analogy
   recorded in round 12 §7 is retained for one purpose only: residual
   acceptance is the explicit act of the person who bears the
   consequence. Agents cannot accept R12-1 or R12-2 residuals for the
   owner, because the reputational cost of a broken first employer
   click and the exclusion cost of an unreadable ramp fall on the owner
   and on readers.
2. **Construct validity of evidence** (round 12 §1.2). A test supports
   only claims about what it measures, in the environment it ran in.
   jsdom, by its own documentation, "does not have the capability to
   render visual content" and does not implement layout
   (`review/methodology_round12.md` §7). The round-12 static audit
   (`tests/qa_report_round12.md`) is explicit that it ran no browser
   and no DOM execution at all: it verified source structure, ARIA
   references, keyboard handlers *in source*, and contrast *by
   computation*. Both are legitimate evidence for DOM/logic/declared-
   colour claims and zero evidence for overlap, clipping, focus
   visibility, media-query behaviour, paint order, or CDN runtime
   behaviour. Symmetrically, a real browser engine at an emulated
   ~390 px viewport closes R12-1 *as worded* but does not license
   "tested on mobile devices" or "works in Safari" (Playwright's
   WebKit is derived from WebKit sources, not iOS Safari; round 12 §7).
3. **Pre-registration.** The runbook in §2, the defect severities, and
   the disclosure standard in §4 are frozen *before* the evidence
   exists. Redefining a defect after seeing screenshots, or deciding
   which caveats were "essential" after seeing a character count, is
   post-hoc rationalisation. If the owner wants a different test, it
   changes now, on the record.
4. **The data-claim ceiling** (round 12 §1.4; `docs/methodology.md`
   §§2–7; round 5 §§1–6) binds every path: scores are national
   percentiles among scored counties, not probabilities or ratios
   (Suffolk percentile 97.3, #85 of 3,144 scored, "Relatively High");
   EAL sums buildings, agriculture, and population equivalence
   (fatality-equivalents at $13.7M) and must travel split; denominators
   are part of the number (3,144 scored vs 3,232 records; coastal
   score n=500 vs coastal EAL n=588 published; combined flood over all
   3,232 with 2,644 inland-only labelled); the NRI is a historical
   baseline, not a forecast or attribution; county values are a
   screening layer under the modifiable areal unit problem (Openshaw
   1984, cited in `docs/methodology.md` §11); sensitivity analysis is
   interpretive choice-robustness in the OECD/JRC sense, never
   validation of FEMA's model; and GAO-26-107894's application limit
   (§4.3) caps how decision-ready any score may be presented as being.

---

## 2. R12-1 (Major) — Tier-A real-browser QA runbook

This section is written so that, the moment the owner approves QA
hosting, an operator can execute it without further design decisions.
It refines round 12 §2.1 (conditions A1–A6) into ordered steps with
expected observations and stop rules. Nothing here authorizes hosting;
hosting remains the owner's decision (`docs/decision_packet_round12.md`
decision 1).

### 2.1 Preconditions (all must hold before the browser is opened)

- **P1 — Owner approval recorded** for QA-only hosting of the frozen
  build, naming the host/URL class. The approval record must state
  that an unlisted URL is *not private*: anyone holding the link can
  view it. QA hosting is separable from publication and commits to
  nothing public, but it is not secrecy.
- **P2 — Freeze verified.** SHA-256 of `app/index.html` and
  `data/processed/counties.json` recomputed and equal to the frozen
  values in the header of this note. Any mismatch stops the run: the
  artefact to be QA'd no longer exists as audited, and the correct
  action is a new freeze plus Red Team re-verification, not QA on
  drifted bytes.
- **P3 — Served-bytes identity.** The QA report must state whether the
  bytes actually served at the QA URL were hash-verified (downloaded
  and hashed) or only source-verified. Source-verification alone
  leaves a deployment-transform gap (minification, injection, stale
  cache) that must be named as such; served-byte verification is the
  standard for closing R12-1.
- **P4 — Palette decision already taken** (§5). Fixing the ramp after
  Tier A invalidates the run and wastes it; the dependency order is
  palette → freeze → Tier A.
- **P5 — Evidence destination ready:** `tests/qa_screenshots/` with
  freeze-identifying filenames (hash prefix + viewport + step), and a
  QA report file named for the round, created before observations
  begin so that failures are recorded with the same diligence as
  passes.

### 2.2 Test matrix

Minimum matrix (Tier A): one named real browser engine (name +
version + OS recorded), two viewports — desktop ≥1280 px and mobile
~390 px (emulated viewport in that engine is acceptable for Tier A as
worded; the report must say "emulated ~390 px viewport in [engine]",
never "mobile device"). Each step below is executed at both viewports
unless marked desktop-only or mobile-only. A second engine, 320 px /
200% zoom, forced-colors and reduced-motion rendering, a
screen-reader smoke pass, and a physical device are Tier B (§5.3):
required only for the stronger claims listed there, not for closing
R12-1.

### 2.3 Steps and expected observations (pass/fail per step)

| # | Step | Pass criterion (observable, binary) |
|---|---|---|
| S1 | Cold load, cache disabled | Page reaches interactive state; map paints 3,232 counties (3,144 coloured + 88 hatched on the risk-score view); no blank/partial map; browser console shows 0 errors. Any console error is recorded verbatim, not paraphrased. |
| S2 | CDN behaviour | All four CDN scripts (`d3@7.9.0`, `topojson-client@3.1.0`, `d3-geo-projection@4.0.0`, `d3-composite-projections@2.0.0`, per `docs/methodology.md` §9) load and the page is functional; if the projection fallback engages, the fallback notice is visible and the map is still interpretable — silent fallback is a fail. |
| S3 | Territory insets | Callout boxes/labels PR/VI/GU/MP/AS are legible and non-overlapping at both viewports; the 88 Insufficient-Data counties read as hatched no-data, never as low risk. |
| S4 | Legend | Numbered bins 1–7 with numeric ranges legible; "colour alone does not identify a bin" note (or its frozen equivalent) visible; no-data hatches distinguished in legend wording as well as pattern. |
| S5 | Suffolk report card (rendered, not DOM) | Card displays percentile 97.3 with denominator and "Relatively High", tornado 74.7, RESL 94.1 (the half-up rounding regression examples, `docs/methodology.md` §9), and the buildings/population-equivalence/agriculture split pointer visibly present. A value present in DOM but clipped/overlapped on screen is a fail. |
| S6 | Search | Typing/selecting Suffolk returns and selects it; card updates; result count/status text updates. Keyboard-only completion of this step is S10. |
| S7 | Metric/hazard switching | Each metric and a sample of hazards (at minimum: overall risk, inland flooding, coastal flooding, one small-n hazard such as tsunami n=65) repaint map + legend + card consistently; denominators shown change correctly (e.g. coastal n=500 scored); no stale legend from the previous view. |
| S8 | Pre-load state | Before data load completes, controls are visibly disabled/queued and non-misleading (no "—" legend presenting as data); the skip link's behaviour before load is observed specifically (static-audit defect D1, §5.2). |
| S9 | Mobile layout (~390 px) | No horizontal scroll; no clipped controls; legend, search, and card reachable and legible; tap targets operable. Desktop: no overlap of insets/legend/card at ≥1280 px. |
| S10 | Keyboard pass | Tab order reaches the skip link first; it visibly appears on focus and moves focus as documented; focus indicator visible and not entirely obscured on every interactive element (WCAG 2.2 SC 2.4.7, SC 2.4.11, as cited in round 12 §7); combobox search and map pan/zoom operable by keyboard alone; ≥1 screenshot showing a visible focus state. |
| S11 | Error path (if safely triggerable, e.g. blocking the data fetch in devtools) | Error state is visible, honest, and does not present partial data as complete; skip-link behaviour on the error state observed (D1). If not triggerable in the QA environment, record as *not observed*, not as pass. |

Screenshots: at minimum one per viewport at S1, one per viewport at
S5, one focus-state shot (S10), plus one per defect found. Screenshots
are evidence; the operator's prose "looks fine" is not.

### 2.4 Defect severities and stop rules

- **P0** — blocks a named observation in §2.3 (map does not paint,
  search dead, card unreadable, keyboard trap, console error breaking
  function).
- **P1** — misleads a reader about a number, denominator, rating, or
  data/no-data distinction (clipped denominator, hatch reading as low
  risk, stale legend after switching, silent projection fallback).
- **P2** — degrades use without misleading (awkward overlap not
  hiding content, minor spacing, D3-type undocumented convenience
  behaviour).
- **P3** — cosmetic.

**Pass rule:** zero P0/P1 open at sign-off. **Fix rule:** any fix
creates new bytes → new hash → suite green on the new hash → Tier A
re-run on the new snapshot (full matrix, not only the failed step,
because layout fixes have non-local effects). **Keep rule:** a P0/P1
the owner elects to keep converts, by name, to an owner-accepted
residual under §3; it does not become a pass. P2/P3 may be logged and
deferred with owner knowledge. **Abort rule:** if P2/P3 precondition
fails mid-run (bytes change, URL serves different content), the run
is void and recorded as void, with reason — a void run is information,
not a failure to hide.

### 2.5 Evidence package and closure

Closure requires the package, not the operator's verdict: (i) QA
report with URL, date/time, engine+version, OS, viewport definitions,
pre/post hashes, served-vs-source verification statement, per-step
pass/fail against §2.3, defect log with severities; (ii) screenshots
as in §2.3; (iii) console log capture; (iv) independent confirmation
by the next Red Team round inspecting the package against §2.1–2.4
(round 12 condition A6). The QA agent's own "PASS" is a claim, not
closure.

**Claims Tier A then licenses** (scoped, dated): "visually QA'd in
[browser+version] at desktop ≥1280 px and emulated ~390 px viewport
on [date], frozen build [hash prefix]"; rendered-legibility and
keyboard-operation statements scoped to that engine/viewport/date.
**Claims it does not license:** physical-device testing, Safari/iOS,
other engines, 320 px reflow, screen-reader compatibility, WCAG
conformance. Inflating Tier A into any of those reopens R12-1 as a
new major, because the claim would again exceed the evidence.

---

## 3. R12-1 alternative — residual acceptance and exact claim downgrades

If the owner refuses QA hosting, two sub-paths exist (round 12 §2.2–2.3).
Both require a written acceptance record; neither closes R12-1.

### 3.1 Path B′ (recommended fallback): publish static artefacts, withhold the app link

Publish only already-inspected static surfaces (article, charts, repo,
story); add the live app link only after Tier A. Acceptance conditions:
owner records the choice; every announcement surface is grepped clean
of rendered-layout/mobile/keyboard claims about the app and of any
implication it was visually verified; Tier A is scheduled as the first
post-publication task with the checklist rollback plan intact.
Permitted app wording, *proposed*: "The interactive atlas is
implemented and DOM-tested (jsdom) with a static accessibility audit;
visual QA in a real browser is pending, so the live link follows once
that pass is complete." R12-1 is recorded as *accepted residual (app
link withheld)*.

### 3.2 Path B: publish the app link on jsdom/static evidence only

This is the weakest publishable position: the first employer click
lands exactly where an unobserved layout failure would appear, under
the owner's name. It is legitimate only as an informed owner decision.
Required acceptance record, all fields mandatory:

1. **Named unobserved set**, copied into the record: desktop and
   ~390 px rendered layout; territory inset legibility; legend
   legibility; Suffolk card rendering; search/switching repaint;
   pre-load state; CDN runtime behaviour; keyboard/focus/skip-link
   operation (including D1/D2/D4, §5.2); forced-colors and
   reduced-motion rendering; screen-reader behaviour.
2. **Claim downgrades applied on every surface** (grep-verified, list
   of surfaces checked attached to the record). Prohibited until
   Tier A: "visually verified/tested", "works on mobile", "keyboard
   accessible", "accessible", "colourblind-safe", "WCAG compliant",
   and any screenshot of the app presented as a browser capture
   (jsdom rasters must be labelled as jsdom rasters wherever shown).
3. **Replacement disclosure wording** wherever the app is linked or
   described. *Proposed wording* (short form, for a post):
   "Interactive atlas (beta): built and DOM-tested; real-browser
   visual QA is still pending, so layout on some screens may be
   imperfect — the audited numbers and methods are in the linked
   article." Long form (article/repo): the same, plus the named
   unobserved set from field 1 and the static-audit summary
   (45/45 tests; computed text contrast ≥5.7:1; ARIA/keyboard
   handlers present in source — `tests/qa_report_round12.md`),
   explicitly labelled as static/computed evidence, not rendered
   verification.
4. **Post-publication Tier A scheduled** with rollback ready, and a
   named trigger for link removal (any reader-reported P0/P1, or
   Tier A failure, removes or annotates the link until fixed and
   re-QA'd on the new hash).
5. **Expiry:** acceptance lapses on any app/data byte change; a new
   hash needs a new acceptance or Tier A. Acceptance does not
   transfer across builds.

**Not a path:** more jsdom, more unit tests, harder CSS reading.
Same construct, repeated (§1.2). Additional static audits may find
defects (round 12 found D1–D6) and are welcome as defect-hunting,
but they cannot accumulate into rendered evidence.

---

## 4. R12-2 (Major) — Where disclosures must live: completeness standard

### 4.1 The constraint is arithmetic; the standard must be methodological

Secondary sources reporting LinkedIn Help converge on ≤3,000
characters for posts (spaces, line breaks, hashtags, links included)
and ≤125,000 for articles; the primary Help page was not retrieved
directly, so the in-composer counter at posting time is ground truth
(round 12 §3.1, §7). Current candidate texts: trimmed post 2,735
characters (265 headroom to 3,000; 115 under the ≤2,850 safety
target), short post ~2,955–2,956 (over the safety target, no link
slot), long text ~9,609–9,618 depending on counting method — the
disagreement between Red Team round 12's 9,609 (defined method:
body under the heading to the `---` separator, stripped) and the
9,618 claimed on status surfaces is itself the lesson: **a character
count without a stated counting method is not a measurement.**
Acceptance therefore requires, for the frozen final string: SHA-256,
scripted count on the exact paste-ready text including final URLs,
hashtags, and line breaks, counting method stated (Unicode code
points; line breaks counted; trailing newline handling stated), and
in-composer verification at posting time. The ≤2,850 target exists to
absorb counting differences between script and composer; exceeding it
requires a recorded margin waiver *after* the owner sees the
paste-ready count with real URLs, never a silent erosion.

### 4.2 Disclosure taxonomy: three classes, three homes

The question "can the caveat live in the linked article?" has no
single answer; it depends on what work the caveat does. Three classes:

- **Class 1 — Claim-adjacent qualifiers.** Without these, the
  adjacent claim is *false or materially misleading as read*.
  Examples: percentile ≠ probability beside percentile 97.3;
  denominator beside every rank (3,144 vs 3,232; coastal 500 vs 588);
  "Relatively High" not upgraded; EAL split (or honest
  total-including-monetized-fatality-equivalents label) beside every
  EAL headline; $13.7M rate at first population-equivalence use;
  inland-only labelling of the 2,644 coastal Not-Applicable counties
  beside the combined-flood total; territory-EAL extra-caution flag
  where territory EAL enters a sum; historical-baseline-not-forecast
  where "Climate" in the title could imply projection.
  **Rule: Class 1 lives in the same unit as the claim** — same post,
  same chart image, same paragraph. A link does not cure a Class-1
  omission, because the detached unit (reshared post, screenshotted
  chart) is precisely how most readers will meet the claim. This is
  the round-5 rule that detached PNGs must carry title, universe,
  legend, no-data wording, and attribution in-image
  (`review/methodology_round5.md` §7), generalised to text.
- **Class 2 — Interpretive frame.** Limits on what the whole body of
  numbers may be used for: county = screening layer / MAUP ceiling;
  no confidence intervals, small rank gaps are noise; sensitivity =
  interpretive robustness, not validation; and the GAO application
  limit (§4.3). Without Class 2, no single sentence is false, but the
  *impression* — decision-ready, validated, precise — overstates the
  source. **Rule: Class 2 requires a compressed flag in the short
  unit plus full treatment in the linked long unit.** The flag must
  name the limit, not gesture at it ("limitations apply" is not a
  flag; it is a disclaimer-shaped absence). The long unit must be
  live, final, and actually contain the full treatment before the
  short unit links to it — a pointer to a caveat that does not exist
  yet is a Class-1 defect in the pointer.
- **Class 3 — Provenance and audit.** Exact FEMA attribution/
  non-endorsement wording, dataset version and pinning, hashes,
  reproducibility, "FEMA did / atlas did" separation, full reference
  list. **Rule: Class 3 lives in the long unit and repo; the short
  unit carries the attribution line itself** (it is short, it is a
  condition of use recorded in `docs/methodology.md` §12, and the
  trimmed draft already carries it) **plus a working pointer** to the
  rest. First-comment placement is acceptable for Class-3 supplements
  and for links, never as the only home of Class 1 or of the Class-2
  flag, because comments detach on reshare exactly when caveats
  matter (round 12 §3.2).

**Completeness criterion (the test Red Team applies):** a short post
is disclosure-complete iff (i) every claim in it carries its Class-1
qualifiers in-post; (ii) every Class-2 limit that the post's claims
engage is flagged in-post in compressed form and treated in full in a
live linked long unit; (iii) attribution is in-post and provenance is
one working link away; and (iv) nothing in the post asserts or implies
a stronger epistemic status than the long unit defends. A post
failing (i) is defective at any length. A post failing (ii)–(iv) may
publish only under explicit owner acceptance of the named omissions
as a documented short-form trade-off, recorded in the checklist and
decision packet — silence is not acceptance (R12-7).

### 4.3 The GAO disclosure: what it is and where it must live

GAO-26-107894 (September 2026), as recorded in this project
(`docs/methodology.md` §§7, 11; round 5 §5; round 12 §§1.4, 7): FEMA
partially followed leading practices; did not consistently use
sensitivity analyses to verify outputs or inform significant
methodology changes; did not explain how users should apply NRI
results with other tools; DHS did not concur with the
sensitivity-analysis recommendation. Methodologically this is a
Class-2 disclosure with Class-1 force at one specific point: any
sentence presenting ranks/scores as a basis for decisions ("where to
invest", "which county should act") engages the application limit
directly, and then the flag must sit beside that sentence. For a
descriptive/screening post, the compressed flag may sit in the
limitations passage.

Current state against the standard: the trimmed post (2,735 chars)
carries Class 1 in full (territory caution, combined-flood B/P/A
split 96.4/2.9/0.7, denominators, baseline, percentile≠probability,
attribution) and part of Class 2 (no confidence intervals; county
averages cannot classify a neighbourhood) but **no GAO flag**.
The long LinkedIn text and Medium article carry the sensitivity half
of GAO but not the application-guidance half or DHS non-concurrence
(header note above) — so "the article carries it" is currently false
as a completeness claim and must be fixed in the long unit before it
can serve as the Class-2 home. GitHub release notes cite the report
number and the robustness-not-validation limit; they likewise omit
the application limit.

**Feasibility, quantified.** *Proposed compressed flag* (175
characters, counted programmatically in this round):

> GAO (GAO-26-107894) found FEMA did not consistently publish
> sensitivity analyses or explain how to apply NRI results with
> other tools; treat ranks as screening, not decisions.

Inserted into the trimmed post with a paragraph break (+2), the post
becomes 2,912 characters: within the 3,000 hard limit with 88 to
spare, but 62 over the ≤2,850 safety target and leaving almost no
room for in-body URLs. Three honest ways to pay, in preference order:
(a) trim ≥62 characters of *prose* (never Class-1 qualifiers) to
restore the safety target, links in first comment by recorded
decision; (b) trim prose further to fit one article URL in-body as
well, restoring target; (c) owner-recorded margin waiver with links
in first comment, accepting composer-count risk. What is not honest
is the current framing that there is "no room" for GAO: there is room
under the hard limit; the choice is which budget — prose, margin, or
link placement — pays for it. That is an owner-visible trade-off, and
presenting it as impossibility would itself mislead.

**Full GAO treatment required in the long unit** (article/Medium/
repo methods), acceptance-checkable: report number and date; both
findings (sensitivity inconsistency; application-guidance gap); DHS
non-concurrence; what this atlas does in response (author's
choice-sensitivity analysis, screening-only language, denominators,
splits) and what it cannot do (propagate FEMA model uncertainty that
FEMA does not publish; validate against independent loss data);
OECD/JRC framing of sensitivity as robustness (round 5 §5). The
words "validated/confirmed" remain banned for model outputs
everywhere.

### 4.4 Form options under the standard

- **Layered: trimmed post + long article (recommended).** Only option
  simultaneously feed-native and disclosure-complete under §4.2,
  provided the GAO flag is added per §4.3, the long unit's GAO
  treatment is completed, the article is live and final before the
  post links it, and both strings are frozen, counted by stated
  method, and re-audited. Any edit after audit — including inserting
  real URLs — reopens the audit for the changed string.
- **Trimmed/short post only.** Acceptable only if §4.2(i)–(iv) hold
  with deep method living on Medium/GitHub and linked; GAO flag still
  required in-post (it is Class 2 engaged by any ranking claim), or
  its omission explicitly owner-accepted as a documented trade-off.
  The 2,955–2,956-char short post additionally needs trim or waiver
  and a link-mechanics decision; as it stands it fails §4.1.
- **Article only.** Disclosure-complete but a different feed surface;
  legitimate owner choice, no methodological objection.
- **Document/carousel.** Vetoed unless a full text alternative is
  published alongside: text-in-images defeats screen readers and
  verification, and caveats detach from claims on reshare (round 12
  §3.2). Under §4.2 this is a Class-1 failure by construction.
- **Caveats in first comment only.** Rejected as sole home (§4.2,
  Class 3 rule). Acceptable for links and supplements with the
  reshare-detachment risk recorded.

**Checklist consequence (R12-2 acceptance):** publish-checklist
Step 4/Gate 5 must be rewritten to name the chosen file, the chosen
link mechanics, the frozen count and method, and the GAO flag's home;
unchosen alternatives marked as unchosen everywhere mentioned. An
operator following the checklist literally must succeed without
improvisation — that, not elegance, is the acceptance test.

---

## 5. Accessibility residuals (R12-6, plus D1–D6)

### 5.1 The ramp residual: impossibility proof and what remains owed

Quantified residual (unchanged since round 11; `docs/methodology.md`
§10; round 12 §4): app ramp adjacent contrast 1.41–1.95:1, chart/hero
ramps ~1.2–2.4:1, minimum adjacent ΔE under colour-vision-deficiency
simulation ~7.2 (protanopia, app) and ≈5 (hero charts), luminance
non-monotonic at the amber→red top end so greyscale order of the
highest bins is not preserved; text ≥5.7:1 by computation; hatching
4.6–5.7:1. Adjacent-bin 3:1 across 7 bins requires an end-to-end
luminance ratio of 3⁶ = 729:1 against an sRGB maximum of ≈21:1, so
adjacent 3:1 is mathematically unavailable to any ramp with more than
3 bins (round 5 §7). The impossibility excuses adjacent-step 3:1; it
does not excuse non-monotonic luminance. Crameri, Shephard & Heron
(2020), as recorded in round 12 §7, establish that a
non-perceptually-uniform, non-monotonic colour map distorts data
order and excludes colour-vision-deficient readers — for some readers
the highest-risk bins misrank. That is a data-integrity defect with
an accessibility face, and it is why "accept the residual" must be an
informed owner decision rather than a default.

Standards position, narrowly (WCAG 2.2, W3C Recommendation, current
edition 12 December 2024, round 12 §7): SC 1.4.1 requires colour not
be the only visual means; SC 1.4.11 requires 3:1 for graphical parts
required to understand content; SC 1.4.3 requires 4.5:1/3:1 text
contrast; SC 2.4.7/2.4.11 govern focus; SC 1.4.10 (reflow, 320 CSS px)
has a two-dimensional-layout exception relevant to maps. Redundant
encoding (numbered/ranged legend, rating words, exact values via
search/card/ranking, opposite-angle hatching, alt text) may satisfy
the intent of SC 1.4.1 and reduce SC 1.4.11 exposure, but
**conformance cannot be claimed** without evaluation of the rendered
artefact, and the redundancy itself is unobserved until Tier A.

Two paths, dependency-ordered before freeze (§2.1 P4):
**Path A — fix first:** replace app *and* chart/hero ramps together
with a perceptually uniform, strictly monotonic sequential scheme;
publish the measurement table (hex values, adjacent contrast,
vs-background, luminance monotonicity, ΔE under
protanopia/deuteranopia/tritanopia with named simulation model,
greyscale check — recomputed from final hex, since stale §10 numbers
after a palette change convert an honest limitation into a false
measurement claim, round 5 §7); regenerate PNGs; new freeze; Tier A
on the new build. **Path B — owner-accepted residual:** disclosure
wherever accessibility is mentioned, *proposed wording*: "Colour is
not the only encoding (numbered legend, rating words, exact values
via search), but the map ramp is not colourblind-safe as a standalone
encoding and no WCAG conformance is claimed; text contrast passes AA
by computation." No "accessible/colourblind-safe/WCAG compliant"
claim anywhere (grep-verified); redundancy verified surface by
surface in Tier A; decision recorded with date. Path B combined with
R12-1 Path B (no rendered evidence) is the weakest publishable
position, because the redundancy the disclosure relies on is itself
unobserved, and the disclosure must say so.

### 5.2 Static-audit items D1–D6: disposition

From `tests/qa_report_round12.md` §3 (static analysis; runtime
behaviour unverified). Each needs a disposition before publication;
none is closed by this note.

- **D1 (minor):** skip-link target `#app` is `hidden` until data load
  succeeds and re-hidden on error — activating the skip link pre-load
  or on error points at a hidden element. *Disposition:* observe in
  Tier A steps S8/S11; if focus goes nowhere visible, that is P1
  under §2.4 for keyboard users (the skip link's promise is broken)
  and must be fixed (new hash, re-QA) or owner-accepted by name with
  the §3.2 downgrade. It cannot be waved through as "minor" without
  the rendered observation, because severity here is an empirical
  question about focus behaviour.
- **D2 (minor):** `#status` keeps `aria-live="polite"` while JS
  switches role to `alert` on error; explicit polite setting may
  downgrade assertiveness in some screen readers. *Disposition:*
  Tier B screen-reader smoke pass, or fix in source before freeze
  (cheap, static-verifiable) — fixing before freeze is preferable
  because it avoids spending Tier B on a known suspect.
- **D3 (minor):** Enter with no active combobox option silently
  chooses the first match, undocumented in the hint. *Disposition:*
  document in hint text or change behaviour, before freeze; observe
  in S6/S10. P2 at worst, but undocumented behaviour in the flagship
  search is exactly what an employer probing the app will find.
- **D4 (observation):** county shapes mouse-only (keyboard via search
  + Top 10 + card, stated in UI); focusable SVG has `role="img"`
  while handling pan/zoom keys — unusual combination. *Disposition:*
  Tier A S10 confirms keyboard operability as documented; screen-
  reader treatment is Tier B. No claim about screen-reader
  compatibility until Tier B.
- **D5 (observation):** suite log mislabels character count as bytes.
  *Disposition:* cosmetic; fix opportunistically, never let it into
  publishable text.
- **D6 (observation):** disabled-state opacity yields ≈3.4–3.7:1
  effective contrast pre-load; WCAG-exempt (inactive components),
  usability only. *Disposition:* observe in S8 that pre-load state
  reads as disabled, not as broken; no conformance implication.

### 5.3 Tier B (only for stronger claims)

Second engine; 320 px / 200% zoom (SC 1.4.10 territory, map
exception noted); forced-colors and reduced-motion *rendering* (the
CSS blocks exist statically — round-12 audit §2.1 — but presence in
source is not rendered behaviour); screen-reader smoke pass (D2, D4);
physical device if "tested on mobile" is ever claimed. Tier B is not
required to close R12-1/R12-6 as worded; it is required the moment
any claim reaches for its territory.

---

## 6. Integrated gate sequence and permitted claims

Dependency order: palette decision (§5.1) → D2/D3 source fixes if
chosen (§5.2) → freeze (new hashes if anything changed) → Tier A
runbook (§2) or recorded residual path (§3) → LinkedIn form + GAO
flag + completed long-unit GAO treatment (§4) → frozen strings
counted by stated method and re-audited → checklist Step 4/Gate 5
rewritten to the chosen mechanics → per-platform owner approval
naming each platform, plus licence and raw-CSV decisions. No claim
publishes while a fatal/major objection is open; R12-3 (decision
packet currency), R12-4 (status consistency), R12-5 (rounding),
R12-8 (wording) remain governed by Red Team round 12's acceptance
conditions and are not re-litigated here.

**Permitted now:** headline numbers with denominators as recomputed
in round 12; "45/45 tests" dated and tied to frozen hashes; jsdom and
static-audit evidence described *as* jsdom/static; computed text
contrast with §5.1 disclosure; the GAO finding stated with report
number. **Prohibited until the named evidence/decision exists:**
"publishable/ready to post" unqualified; "accessible/
colourblind-safe/WCAG compliant"; rendered-layout, mobile, Safari,
device, keyboard-operation, or screen-reader claims; causal/
forecast/attribution language for NRI scores; address/person-level
inference from county values; "the article carries the GAO
disclosure" until §4.3's full treatment actually exists in the long
unit; presenting NRI scores as more settled than GAO-26-107894 found
them.

---

## 7. Sources (all previously verified inside this project; none new)

- FEMA. *National Risk Index Data* (v1.20, December 2025): dataset,
  data dictionary, glossary, metadata, technical documentation, FAQ.
  <https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
  Methodology/hazards overview (December 2025):
  <https://www.fema.gov/sites/default/files/documents/fema_national-risk-index_methodology-hazards-overview.pdf>
- U.S. GAO (September 2026). *Disaster Risk: Improvements Needed to
  Enhance FEMA's National Risk Index* (GAO-26-107894): partially
  followed leading practices; inconsistent sensitivity analysis;
  insufficient application guidance; DHS did not concur with the
  sensitivity-analysis recommendation.
  <https://www.gao.gov/products/gao-26-107894>
  <https://files.gao.gov/reports/GAO-26-107894/index.html>
- OECD/European Commission JRC (2008). *Handbook on Constructing
  Composite Indicators*: uncertainty/sensitivity analysis gauges
  whether composite values, ranks, and messages survive judgement
  calls. <https://doi.org/10.1787/9789264043466-en>
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. CATMOG 38.
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2* — W3C
  Recommendation, current edition 12 December 2024 (SC 1.4.1, 1.4.3,
  1.4.10, 1.4.11, 2.4.7, 2.4.11 as discussed).
  <https://www.w3.org/TR/wcag/>
- Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of
  colour in science communication. *Nature Communications* 11:5444.
  DOI 10.1038/s41467-020-19160-7.
  <https://www.nature.com/articles/s41467-020-19160-7>
- jsdom project documentation — no visual rendering; layout
  unimplemented. <https://github.com/jsdom/jsdom>
- Playwright documentation — Chromium/WebKit/Firefox engines,
  emulated devices; WebKit build derived from WebKit sources.
  <https://playwright.dev/python/docs/browsers>
- NIST SP 800-37 Rev. 2 (Risk Management Framework), via NIST CSRC
  glossary — named-official residual-risk acceptance; analogy only
  (§1.1). <http://csrc.nist.gov/glossary/term/authorization_to_use>
- LinkedIn limits (secondary, converging; LinkedIn Help not retrieved
  directly — §4.1): post ≤3,000 characters, article ≤125,000;
  in-composer verification required.
  <https://www.feedhive.com/blog/linkedin-post-character-limit>
  <https://personeur.com/blog/linkedin-post-character-limit/>
- Project-internal: `STATUS.md` (round-12 state, frozen hashes),
  `review/red_team_round12.md` (R12-1…R12-8, recomputed headlines,
  2,735/2,956/9,609 counts), `review/methodology_round12.md` (Tier-A
  conditions A1–A6, Paths B′/B, layered recommendation),
  `review/methodology_round5.md` (estimand taxonomy, MAUP, GAO/OECD
  robustness, contrast impossibility, detached-image rule),
  `docs/methodology.md` (NRI construction, denominators, rounding
  rule, §10 colour audit, §12 attribution),
  `docs/decision_packet_round12.md` (owner decisions),
  `content/linkedin_post_trimmed_round12.md` (2,735-char candidate;
  GAO flag absent), `content/linkedin_post.md`,
  `content/medium_article.md`, `content/github_release_notes.md`
  (GAO grep, this round), `tests/qa_report_round12.md` (45/45, static
  audit, D1–D6).

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
