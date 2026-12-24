# Methodology Round 11 — Acceptance Criteria, Decision Frameworks, and Honest Residuals

**Project:** U.S. Climate & Flood Risk Atlas
**Role:** methodology-repair agent, round 11. This file only; no other
surface was edited and nothing is authorized for external publication.
**Inputs read:** `STATUS.md` (round-10 manager state),
`review/red_team_round10.md` (R10-1…R10-6),
`review/methodology_round10.md`, `docs/publish_checklist.md` (as read
this round — it now names the short LinkedIn draft and both frozen
hashes, but still frames the state as round 9 / R9-1 / R9-2 / R9-5).
**Citation discipline:** every external source in §8 was checked by web
search this round (2026-12-24); URLs are reproduced verbatim from
search results. LinkedIn limits rest on multiple December-2026-checked
secondary sources reporting LinkedIn Help; the primary Help page was
not retrieved directly, so in-composer verification remains an
acceptance step. No citation, number, or URL below was invented.

**Verdict:** concur with Red Team round 10 — **reject, do not publish
yet**. The numerical core is settled (round 10 recomputed every
headline, including the short post, from the CSV; suite 45/45; both
frozen hashes verified). What remains is not more analysis but
*evidence of a different kind* (rendered-browser observation), *two
owner decisions* (LinkedIn form, accessibility residual), and three
small mechanical fixes (R10-3, R10-4, R10-6) that agents can close
without the owner. This note's job is to make each of those closable
honestly: §1 defines what counts as real-browser evidence and what
jsdom can never supply; §2 turns the LinkedIn choice into a scored
decision with veto criteria; §3 defines what "accepting" the
accessibility residual can and cannot mean; §§4–6 give closure
protocols for the minors; §7 is the exact decision sheet for the
owner. The three-outcome rule from round 10 §0.2 still governs:
**closed by evidence**, **owner-accepted residual with downgraded
claims**, or **open**. Nothing below lets an agent move an item from
the third column to either of the first two on the owner's behalf.

A note on post-report manager fixes: `STATUS.md` (round 10) records
that the short post is now 2,956 characters (Suffolk B/P/A split
added, headline softened, $4.82B, median unit+n), draft checklists
updated to rounds 4–10/R10-1, and README/checklist brought toward
round-9/10 truth. These are **claims for the next Red Team round to
re-verify, not closures granted here** — and the checklist as read
this round still says "round 9" throughout, so R10-3 is at most
partially mitigated. Two consequences of the 2,956 figure are flagged
in §2.4: it leaves only 44 characters of headroom, and it exceeds the
≤2,850 safety target by 106 characters.

---

## 1. R10-1 (Major) — Real-browser QA: acceptance criteria vs. jsdom

### 1.1 Why this is an evidence-type problem, not an evidence-quantity problem

jsdom's own documentation is unambiguous: it "does not have the
capability to render visual content", `pretendToBeVisual` is "really
just about *pretending* to be visual, not about implementing the parts
of the platform a real, visual web browser would implement", and
layout — "the ability to calculate where elements will be visually
laid out as a result of CSS" — is listed among the unimplemented
parts of the web platform (§8). This is a *construct-validity*
failure, in the measurement-theory sense: jsdom tests measure DOM
structure and script logic; the R10-1 claim is about rendered layout
and human perception of that layout. No number of additional jsdom
passes, SVG rasterisations, or CSS readings changes the construct
being measured. The round-9/10 jsdom PASS is genuine evidence *for
what it measures* (3,232 paths, 0 console errors, dynamic B/P/A
pointer present in the DOM, RESL 94.1, search/switching handlers,
ARIA attributes present) and must be claimed with its environment
attached; it is zero evidence for overlap, clipping, legibility,
focus visibility, target size, media-query behaviour at 390/320 px,
font rendering, paint order, or CDN runtime behaviour in a browser
engine.

Conversely, a real browser engine — Chromium, Firefox, or WebKit,
the three engines Playwright-class automation drives, including
emulated mobile viewports (§8) — does perform layout, painting, and
compositing. That is the minimum instrument that can observe the
R10-1 phenomena at all. Note the honest limit in the other direction:
an emulated 390 px viewport in a desktop browser engine is *not* a
physical phone (no real touch, safe-area insets, dynamic browser
chrome, or OEM font rendering), and Playwright's WebKit build is not
Safari on iOS. The acceptance criteria below therefore distinguish a
minimum tier that closes R10-1 *as worded* from a stronger tier that
would support broader claims. Moving the goalposts after the owner
funds the minimum tier would be its own methodological fault; so
would claiming physical-device verification from viewport emulation.

### 1.2 Tier A — minimum sufficient evidence to close R10-1

All conditions on the **frozen snapshot** (`app/index.html` SHA-256
`3dee013b…c841`, `data/processed/counties.json` `6df20208…4720`, both
recorded in checklist Gate 1 — done as read this round — and in
STATUS/README), served from a browser-reachable URL the owner has
approved for QA access:

1. **Identity of bytes.** Pre- and post-QA re-hash of both files;
   the QA report records the URL, date/time, browser name+version,
   OS, and whether served bytes were hash-verified or only
   source-verified. Any edit during QA voids the run.
2. **Two viewports, real engine.** Desktop ≥1280 px and mobile
   ~390 px, screenshots committed under `tests/qa_screenshots/`
   with freeze-identifying filenames (not "final", not dated-only).
3. **Named observations, pass/fail each** (the R10-1 list, made
   checkable): territory inset callouts/labels PR/VI/GU/MP/AS
   legible and non-overlapping at both viewports; legend legible
   with numbered/ranged bins; Suffolk card showing tornado 74.7 /
   RESL 94.1 and the B/P/A split pointer *rendered* (not merely in
   DOM); county search returns and selects Suffolk; hazard/metric
   switching repaints map + legend + card consistently; pre-load
   disabled/queued state visible and non-misleading; no horizontal
   scroll or clipped controls at 390 px; console clean in the
   browser (not only in jsdom); CDN scripts load (network panel or
   equivalent) with the page functional.
4. **Keyboard pass.** Tab order reaches skip-link first, skip-link
   visibly appears on focus and moves focus as documented, focus
   indicator visible on every interactive element and not obscured
   (WCAG 2.2 SC 2.4.7/2.4.11 territory), combobox search operable by
   keyboard alone, map navigation alternative operable without a
   pointer. Recorded as observed behaviour, with at least one
   screenshot showing a visible focus state.
5. **Defect handling.** Zero P0/P1 defects open at sign-off. A fix
   creates a new hash and restarts Tier A on the new snapshot
   (suite green on the final hash). A defect the owner chooses to
   keep converts that item to owner-accepted residual (§3 logic),
   recorded by name — it does not silently pass.
6. **Independent confirmation.** The next Red Team round inspects
   the screenshot package against this list; the QA agent's own
   "PASS" is not closure.

### 1.3 Tier B — stronger evidence, required only for stronger claims

Second engine (WebKit or Firefox) at both viewports; 320 px reflow
and 200% zoom (WCAG SC 1.4.10 territory); forced-colors and
prefers-reduced-motion rendering; a screen-reader smoke pass
(e.g. NVDA+Chrome or VoiceOver+Safari — distinct test targets, not
interchangeable); physical-device check if any surface claims
"tested on mobile" rather than "responsive at 390 px". Tier B is
recommended before calling the app "accessible" in any form (§3),
but its absence does not keep R10-1 open if Tier A is met and claims
stay inside Tier A.

### 1.4 The two honest paths (unchanged in structure from round 10)

- **Path A — close by evidence (recommended).** Owner approves a QA
  hosting route (temporary/unlisted is fine; QA access is separable
  from the publication decision and commits to nothing public), Tier
  A runs, Red Team confirms. This is the only path that closes
  R10-1.
- **Path B — owner-accepted residual.** Owner, shown the specific
  unobserved list in §1.1/§1.2, records acceptance with date and
  wording; every surface drops rendered-layout/mobile/keyboard-works
  claims to "implemented and DOM-tested"; the app link is withheld
  or caveated in announcement copy (Path B′: publish static,
  inspected artefacts — article, charts, repo — now, app link after
  Tier A); a post-publication Tier A pass plus the checklist's
  rollback plan are scheduled as first follow-up. R10-1 is then
  recorded as *accepted*, never *closed*.
- **Not a path:** more jsdom, more unit tests, reading the CSS
  harder. Same construct, repeated.

**What agents cannot do:** approve hosting, accept the residual, or
declare Tier A passed without the artefacts in §1.2. The blocker is
genuinely the owner's (hosting/URL decision), and eleven rounds of
agent effort cannot substitute for it — that is the honest statement
to carry into §7.

---

## 2. R10-2 (Major) — LinkedIn form: a decision framework, not a preference poll

### 2.1 Constraints (hard, not negotiable by argument)

LinkedIn posts are capped at 3,000 characters including spaces, line
breaks, hashtags, and links; articles allow 125,000; LinkedIn's own
guidance routes over-length text to articles (multiple
December-2026-checked secondary sources reporting LinkedIn Help;
primary page not retrieved — in-composer counter check is an
acceptance step, §8). Therefore the 9,618-character long draft
**cannot be a post**; calling it "copy-ready" for a post is false
today regardless of the owner's choice, and relabelling it (article
draft / source text) is an agent-closable fix that should not wait
for the decision. The checklist as read this round now names both
drafts (mitigating the "checklist would post the wrong text" half of
R10-2), but still under round-9 framing (R10-3).

### 2.2 Decision framework

Science-communication evidence (National Academies 2017, §8) says
there is no generally-best format: effectiveness depends on purpose,
audience, and channel as a system. So the framework fixes those
first — purpose: demonstrate GIS competence to prospective employers
and peers and get them to inspect the full work; audience: employers
scanning a feed, peers who will check denominators; channel:
LinkedIn feed mechanics plus linked artefacts — then scores options
against weighted criteria with **vetoes** (a veto failure eliminates
an option however it scores elsewhere):

| Criterion (weight) | A. Short post only (2,956) | B. Article only (9,618) | C. Layered: short post + article (recommended) | D. Document/carousel |
|---|---|---|---|---|
| Feed discoverability (high) | High — native feed unit | Lower — different surface | High | Medium |
| Caveat integrity: denominators, B/P/A split, baseline-not-forecast, MAUP ceiling (veto) | Passes only if §2.3 retentions verified in final string | Full | Full (brief in post, complete in article) | **Veto risk:** text-in-images hostile to screen readers and to verification |
| Competence signal depth (high) | Compressed; method mostly asserted | Full method visible | Full, one click from feed | Visual only |
| Verification cost (medium) | New string, full re-audit | Already-audited text, light re-check | Both, article reuse lowers marginal cost | New artefacts, full audit |
| Accessibility of the text (veto) | Plain text ✓ | Headings aid navigation ✓ | ✓ | **Veto** unless full text alternative published alongside |
| Failure mode | Caveats cut under length pressure; link-count surprise (§2.4) | Nobody clicks; signal unseen | Link target must be final before posting | Caveats detach from claims when slides are reshared |

Comment-continuation (post + caveats in first comment) remains
rejected: comments detach from the claim when the post is reshared,
which is precisely when caveats matter. The checklist's existing
first-comment plan (data-source citation + exact FEMA attribution)
is fine as *supplement*, not as the caveats' only home.

**Recommendation: C (layered).** It is the only option that is
simultaneously feed-native and caveat-complete, and it converts the
9,618-character draft from a liability (unpostable "copy-ready"
text) into the depth layer employers who click will judge. If the
owner wants exactly one artefact, A over B for this audience — but
only with §2.3 enforced and §2.4 resolved. This recommendation is
advice; the choice is the owner's, because it trades off the
owner's time (article upkeep, two surfaces to correct if a number
changes) against reach.

### 2.3 Non-negotiable retentions in the chosen form

Whichever option: final string(s) frozen and SHA-256-recorded;
character count by script on the exact paste-ready text *including
final URLs, hashtags, and line breaks*; Red Team re-audit of every
number and denominator (3,144 scored vs 3,232 records; coastal 500
scored vs 588 published; combined flood over 3,232 with 2,644
inland-only), percentile ≠ probability, historical baseline not
forecast, EAL ≠ property damage (population equivalence named),
Suffolk B/P/A split accompanying Suffolk EAL totals (the round-10
manager fix claims this is now in the short post — re-verify),
county screening-layer/MAUP ceiling, exact FEMA attribution, GAO
sensitivity/application limits where scores are presented (round 10
§0.1(3)), and no claim exceeding R10-1/R10-5 evidence. Any edit
after audit — including inserting the real URLs — reopens the audit
for the changed string. That last point is not pedantry: URLs are
characters, and characters are the binding constraint.

### 2.4 The 2,956-character problem (new this round)

The short post grew from 2,858 to 2,956 characters when the Suffolk
split and other fixes were added. Consequences the owner must see
before choosing option A or C:

1. Headroom to the hard limit is **44 characters**. If the frozen
   2,956 does not already include the final GitHub/Medium/StoryMaps
   URLs at their real lengths, inserting them will breach 3,000.
   The count that matters is the paste-ready count with real URLs.
2. It exceeds the ≤2,850 safety target (round 9) by 106 characters.
   The target exists to absorb counting differences (link/mention
   handling) at paste time. Either trim ≥106 characters, or the
   owner records a margin waiver *after* seeing the paste-ready
   count with real URLs and the in-composer counter behaviour.
   Silent erosion of the margin is how a "verified" post fails in
   the composer.
3. Trimming must come from prose, not from §2.3 retentions. If
   trimming to ≤2,850 with retentions intact proves impossible,
   that is itself evidence for option C with a shorter Layer-1 post
   (fewer numbers, pointer to article) over a maximal short post.

### 2.5 Acceptance

Owner records A/B/C (D only with text-alternative condition);
long draft relabelled; final string(s) frozen, counted paste-ready,
re-audited; checklist table/Gate 5/Step 4 name the chosen file(s)
under round-10/11 framing; in-composer counter verified at posting
time; Layer-2/3 targets live and final before the post links them;
per-platform approval still separate. Agents can prepare all of
this; agents cannot choose.

---

## 3. R10-5 (Minor, documented) — Accepting the accessibility residual

### 3.1 What the residual is, quantified

From rounds 9–10: chart-ramp adjacent contrast ~1.2–2.4:1, app ramp
1.41–1.95:1 with non-monotonic luminance at the amber→red top end,
minimum adjacent ΔE under colour-vision-deficiency simulation ~7.2
(protanopia, in-app) and ≈5 (hero charts); text ≥5.7:1 by
computation; hatching 4.6–5.7:1; redundant encodings implemented
(numbered/ranged legend, rating words, exact values via
search/card, hatching, alt text) but — until R10-1 Tier A — not
observed rendered. Adjacent-bin 3:1 across 7 bins is mathematically
impossible (3⁶ = 729:1 needed; sRGB maximum ≈21:1), so "just meet
3:1 between bins" is not an available fix; the real choice is
palette/bin redesign vs disclosed residual.

### 3.2 What the standards actually require

WCAG 2.2 SC 1.4.1 (Use of Color, A): colour is not the *only* visual
means of conveying information. SC 1.4.11 (Non-text Contrast, AA):
3:1 against adjacent colours for parts of graphics *required to
understand the content* — with the understanding-document caveat
that where the same information is available in text, the graphic
parts are not the sole carrier (§8). WCAG-EM 2.0 (W3C Group Note,
July 2026) structures conformance evaluation as: define scope,
explore, select representative sample, evaluate, report — and a
conformance claim is a statement by the content owner about
evaluated content, not a by-product of a contrast spreadsheet (§8).
Crameri, Shephard & Heron (2020) supply the cartographic-science
side: non-perceptually-uniform, non-monotonic ramps distort data
order and exclude colour-vision-deficient readers; hazard maps are
their named repeat offenders (§8). Under OECD/JRC visualisation
obligations (round 10 §0.1(2)), a ramp whose greyscale order inverts
at the top bins *misranks the highest-risk counties* for some
readers — a data-integrity issue, not an aesthetic preference.

The defensible methodological position is therefore narrow and must
be stated exactly: redundant encoding + exact-value access may
satisfy the *intent* of 1.4.1 and reduce 1.4.11 exposure, but
**conformance cannot be claimed** without a WCAG-EM-style evaluation
of the rendered artefact (which requires R10-1 Tier A/B), and the
non-monotonic top end remains a known distortion for some readers
however good the redundancy is.

### 3.3 The two honest paths

- **Path A — fix.** Replace app *and* chart/hero ramps together
  with a perceptually uniform, strictly monotonic sequential scheme
  (ColorBrewer colourblind-safe sequential or viridis-family
  discretisation) or reduce bin count with FEMA-meaningful edges;
  publish the measurement table (hex, adjacent contrast,
  vs-background, luminance monotonicity, ΔE under
  protanopia/deuteranopia/tritanopia with named simulation model,
  greyscale check); regenerate PNGs; new freeze; R10-1 Tier A on
  the new build. Cost: delays freeze and invalidates current chart
  QA. Benefit: removes the most criticisable visual-methodological
  flaw before employers — including GIS-literate ones who know
  Crameri et al. — see it. Note the interaction: fixing the palette
  *after* Tier A wastes the Tier A run; palette decision must
  precede freeze (§7 ordering).
- **Path B — owner-accepted residual.** Publish with disclosure
  wording (below) wherever accessibility is mentioned; no
  "accessible" / "colourblind-safe" / "WCAG compliant" claim
  anywhere, in any draft, README, alt text, or post copy; redundancy
  audit verified surface-by-surface (each map/chart/app view: is
  every colour-carried distinction also carried by number, word,
  pattern, or exact value?); decision recorded with date in STATUS
  and checklist. Suggested disclosure, to be adapted only with
  owner approval:

  > Colour ramps in this atlas do not meet a 3:1 contrast ratio
  > between adjacent bins, and the highest bins are not monotonic
  > in lightness, so bin order may be hard to distinguish for some
  > readers, including readers with colour-vision deficiency.
  > Every mapped value is also available as an exact number with
  > its denominator (search, county card, legend ranges, and data
  > tables), and no finding in the text depends on colour alone.
  > This atlas does not claim WCAG conformance.

  Under R10-1 Path B (no rendered evidence), R10-5 Path B compounds:
  the redundancy itself would be unobserved, and the disclosure must
  add "redundant encodings are implemented and DOM/computation-
  checked, not visually confirmed". Accepting both residuals at once
  is the weakest publishable position and must be presented as such.

### 3.4 What acceptance cannot do

Owner acceptance — the NIST RMF pattern in miniature: a named
accountable official explicitly accepts residual risk for a defined
boundary; acceptance is a recorded act by the risk-bearer, not the
absence of objection (§8) — authorises *publishing with the
disclosure*. It does not convert the residual into conformance,
does not bind future readers' experience, and does not survive a
palette/app change (new artefact, new decision). Agents cannot
accept it, because the reputational and ethical cost lands on the
owner and on excluded readers, not on agents. Editorial choices
bundled in R10-5 (Medium title, GitHub name/description) likewise
need owner resolution with unchosen options removed from publishable
text.

---

## 4. R10-3 (Minor) — Status-surface consistency: make drift structurally hard

State as read this round: checklist names the short draft and both
hashes (progress since Red Team round 10 read it mid-edit) but still
frames everything as round 9 (R9-1/R9-2/R9-5, "round-9 summary is
the current truth", Gates 2/4/5/6, §8); STATUS top describes round
10 and 2,956 characters; draft checklists reportedly cite rounds
4–10. This is the recurring failure mode of rounds 7–10: parallel
edits to publish surfaces during review, each surface locally true
at a different time.

Closure protocol (agent-closable, no owner decision needed):

1. **Single source of truth.** One canonical status block (round,
   verdict, open objections with IDs, both hashes, short-post
   character count, suite result) owned by `STATUS.md`; README,
   checklist, and draft checklists either quote it verbatim with a
   date or link to it — they do not paraphrase it into divergence.
2. **Mechanical drift check.** A test/grep guard asserting: no
   surface calls an earlier round "latest"; current objection IDs
   (R10-1…R10-6 or successor) appear in checklist gates; both hashes
   appear in STATUS, README, and checklist Gate 1; short-post count
   in checklist equals scripted count of the draft. A guard that
   cannot fail is documentation (see §5).
3. **Freeze discipline.** No parallel edits to publish surfaces
   while a Red Team round is reading them; edits land, then review
   reads. Mid-edit reads produced two rounds of "partially closed"
   ambiguity.
4. **Acceptance:** next Red Team round finds one consistent
   post-round-11 state across STATUS, README, checklist, and draft
   checklists, and the drift guard demonstrably fails on a seeded
   stale string in a scratch copy.

## 5. R10-4 (Minor) — Guard scoping: a mutation-test standard

The guard at `tests/test_atlas.py:680` searches the whole file
remainder after `renderHeaderStats`, so a later comment containing
the split-pointer phrase would keep the suite green while the
dynamic string regressed. Mutation testing is the established
framework for exactly this question — does the suite detect a small
deliberate fault? (Jia & Harman 2011 survey; empirical work shows
mutant detection correlates with real-fault detection, with known
limits — §8). Closure: scope the assertion to the `case-study-text`
innerHTML assignment inside `renderHeaderStats`, then prove it by
mutation: in a scratch copy, (i) delete the pointer from the dynamic
string only → suite must go red; (ii) add the phrase in a trailing
comment with the pointer deleted → suite must still go red;
(iii) restore → 45/45 green. Record the mutation check in the QA
notes. Agent-closable; no owner decision. The same mutation standard
should apply to the §4 drift guard and any future string guard.

## 6. R10-6 (Minor) — Rounding consistency

Both LinkedIn drafts wrote agriculture as "$4.8B (3.1%)" against
$4.82B elsewhere; STATUS round 10 claims the short post now uses
$4.82B (re-verify; long draft status unknown to this note). The
principle: reported precision is a claim about the quantity, digits
should be consistent with a stated rule, rounding happens once at
reporting, never on intermediates (NIST rounding guidance, §8).
Project rule, stated explicitly so future drafts inherit it:
**three significant figures for headline EAL components** ($154B,
$65.3B, $66.3B, $4.82B), percentages to one decimal, counts exact,
percentile scores to one decimal; any exception (e.g. a two-figure
value forced by character budget) is documented in the draft's
internal checklist with the reason, not silently varied. Acceptance:
grep-level check that no publishable surface carries "$4.8B" for
agriculture, or the exception is documented. Agent-closable; note
that editing the short post for this reopens its audit and recount
(§2.3–2.4) — batch all short-post edits into one audited revision.

---

## 7. Integrated decision sheet for the owner (dependency order)

Palette before freeze; freeze before Tier A; form before final-text
audit; all before per-platform approval. Agents have prepared
everything preparable; these five items genuinely cannot be closed
without the owner:

1. **R10-5 palette:** fix ramps (Path A — delays freeze, strongest
   artefact, invalidates current chart QA) **or** accept residual
   with §3.3 disclosure and no conformance claim (Path B).
   Plus editorial choices (Medium title, GitHub name/description).
2. **R10-1 evidence:** approve a QA hosting route for Tier A
   real-browser QA (recommended; QA-only, unlisted is fine)
   **or** accept jsdom-only residual with claim downgrades
   (Path B) **or** publish static surfaces first, app link after
   Tier A (Path B′).
3. **R10-2 LinkedIn form:** layered post+article (recommended)
   **or** short post only **or** article only; and, if the short
   post is used, trim to ≤2,850 paste-ready characters (with real
   URLs) **or** record a margin waiver after seeing the paste-ready
   count. Note the current 2,956 leaves 44 characters of headroom.
4. **Standing gates:** licence choice, raw-CSV inclusion,
   per-platform publish approval naming each platform.
5. **Nothing external** before 1–4. No agent action in this round
   changes that.

Agent-closable without the owner (next round, then Red Team
re-verification): R10-3 consistency + drift guard, R10-4 guard
scoping + mutation proof, R10-6 rounding sweep, long-draft
"copy-ready" relabel, batched short-post revision + recount.

**Permitted claims now:** headline numbers with denominators as
recomputed in round 10; "45/45 tests" dated and tied to the frozen
hashes; jsdom DOM-level QA described *as* jsdom; text contrast by
computation with the §3 disclosure. **Prohibited until the named
evidence/decision exists:** "publishable" unqualified;
"accessible"/"colourblind-safe"/"WCAG compliant"; rendered-layout,
mobile, or keyboard-operation claims; causal/forecast/climate-
attribution language for NRI scores; address- or person-level risk
inference from county values (MAUP ceiling); presenting NRI scores
as more settled than GAO-26-107894 found them.

## 8. Sources (checked by web search this round, 2026-12-24)

- jsdom project documentation — pure-JavaScript DOM/HTML
  implementation; "does not have the capability to render visual
  content"; `pretendToBeVisual` is pretending, not implementing a
  visual browser; layout listed as unimplemented.
  <https://github.com/jsdom/jsdom>
- Playwright documentation — runs tests on Chromium, WebKit, and
  Firefox (plus branded Chrome/Edge) and emulated tablet/mobile
  devices; new headless Chromium is the real Chrome browser.
  <https://playwright.dev/java/docs/browsers>
  <https://playwright.dev/dotnet/docs/browsers>
- W3C. *WCAG Evaluation Methodology (WCAG-EM) 2.0* (Group Note,
  23 July 2026) — define scope, explore, select representative
  sample, evaluate, report; does not add requirements to WCAG 2.
  Overview: <https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/>
  Spec: <https://www.w3.org/TR/WCAG-EM/>
- WCAG 2.2 criteria as summarised in checked secondary sources:
  SC 1.4.1 Use of Color (A) — colour not the only visual means;
  SC 1.4.3 Contrast (Minimum) 4.5:1 / 3:1 large text;
  SC 1.4.11 Non-text Contrast 3:1 for graphical parts required to
  understand content. WCAG 2.2 is a W3C Recommendation (5 Oct 2023;
  current edition 12 Dec 2024).
  <https://less-code.com/blog/color-accessibility-in-web-design-wcag-ada-the-eaa/>
  <https://www.inspireca.design/blog/the-complete-ui-design-accessibility-checklist>
- Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of
  colour in science communication. *Nature Communications* 11:5444.
  DOI 10.1038/s41467-020-19160-7. Non-uniform/non-monotonic and
  red–green colour maps distort data and exclude colour-vision-
  deficient readers; hazard maps named as repeat offenders.
  <https://www.nature.com/articles/s41467-020-19160-7>
  <https://pmc.ncbi.nlm.nih.gov:443/articles/PMC7595127/>
- LinkedIn limits (secondary, converging; LinkedIn Help not
  retrieved directly — see §2.1): post ≤3,000 characters including
  spaces/line breaks/hashtags/links, article ≤125,000, longer text
  routed to articles; checked December 2026 by these sources.
  <https://www.feedhive.com/blog/linkedin-post-character-limit>
  <https://tomba.io/blog/linkedin-character-limit>
  <https://www.charcounts.com/blog/linkedin-character-limits>
- National Academies of Sciences, Engineering, and Medicine (2017).
  *Communicating Science Effectively: A Research Agenda* — no single
  approach is generally effective; match approach to purpose,
  audience, channel/system.
  <https://nap.nationalacademies.org/catalog/23674>
  <https://www.nationalacademies.org/news/new-report-recommends-research-agenda-for-effective-science-communication>
- NIST SP 800-37 Rev. 2 (Risk Management Framework) as summarised in
  checked sources: residual-risk acceptance is the explicit act of a
  named authorizing official for a defined boundary, recorded with
  terms — the model for §3.4/§1.4 owner-accepted residuals.
  <https://complytrain.net/standards/nist-sp-800-37>
  <https://www.nodrius.com/knowledge/cybersecurity-governance/risk-management/risk-acceptance-and-delegated-decisions/>
- Jia, Y. & Harman, M. (2011). An Analysis and Survey of the
  Development of Mutation Testing. *IEEE TSE* 37(5):649–678.
  DOI 10.1109/TSE.2010.62. And: Are mutants a valid substitute for
  real faults in software testing? (2014) — mutant detection
  correlates with real-fault detection independently of coverage.
  <https://dl.acm.org/doi/10.1145/2635868.2635929>
- NIST rounding guidance (GLP 9, rounding expanded uncertainties and
  calibration values): document the rounding method, do not round
  intermediate calculations, report result and uncertainty to
  consistent significance — basis for the §6 stated-rule approach.
  <https://www.nist.gov/document/glp-9-rounding-20190506docx>
- U.S. Government Accountability Office (September 2026). *Disaster
  Risk: Improvements Needed to Enhance FEMA's National Risk Index*,
  GAO-26-107894 — FEMA partially followed leading practices;
  inconsistent sensitivity analysis; insufficient application
  guidance; DHS did not concur with the sensitivity-analysis
  recommendation.
  <https://files.gao.gov/reports/GAO-26-107894/index.html>
  <https://www.gao.gov/assets/gao-26-107894-highlights.pdf>
- Project-internal: `review/red_team_round10.md` (R10-1…R10-6,
  recomputed headlines, hashes, 2,858-char short post as reviewed),
  `review/methodology_round10.md` (three-outcome rule, Paths A/B/B′),
  `STATUS.md` (round-10 manager state: short post now 2,956 chars,
  checklist/README fixes claimed), `docs/publish_checklist.md` (as
  read this round: short draft + both hashes named, round-9 framing
  retained).

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved from
the Agency's website(s).*
