# Red Team Report, Round 11 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 11. Mandate: try to reject.
**Date:** 2026-12-24. **Material:** `STATUS.md`,
`review/red_team_round10.md`, `review/methodology_round10.md`,
`README.md`, `docs/publish_checklist.md`, `content/linkedin_post_short.md`,
`content/linkedin_post.md` and the other draft checklists, plus independent
recomputation from `data/NRI_Table_Counties.csv` (Python 3 stdlib `csv`;
rank = 1 + counties with a strictly greater value) and programmatic
character counts. Nothing was published; no file other than this report
was edited by me. Maps/data only; no people imagery was found in the
surfaces checked (`<img>`/markdown-image grep clean in README, drafts,
checklist).

**Out of scope this round, by instruction:** `tests/test_atlas.py` is being
edited in parallel (R10-4). I did not read, run, or judge that file or the
suite result; every "45/45" claim below is reported as a claim by others,
not verified by me. R10-4 therefore remains **unverified by this round**,
neither closed nor reopened here.

## Verdict: **REJECT — do not publish yet.**

No fatal defect and **no headline-number error**: every number in the new
2,956-character short LinkedIn post recomputes correctly from the CSV
(below), both frozen hashes still match byte-for-byte, and several round-10
manager fixes are real. But two majors still block publication:
**(R11-1)** real-browser visual QA is still zero; **(R11-2)** the LinkedIn
form is still undecided, the long draft still calls itself "copy-ready",
and — new this round — the short post now has only 44 characters of
headroom and no link slot, so the checklist's own publish step (insert
three verified URLs) cannot be executed on the short text as written.
Under the standing rule, no claim passes with a major open.

## Round-10 objection disposition (post-manager-fix state, verified by me)

- **R10-1 (major, real-browser QA): OPEN → R11-1.** Freeze half now fully
  recorded: STATUS, README, and checklist Gate 1 all carry both hashes,
  and I verified them — `app/index.html` (89,949 B) SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`,
  `data/processed/counties.json` (11,378,192 B) SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
  Rendered-evidence half unchanged: newest file in
  `tests/qa_screenshots/` is still
  `round9_01_map_overall_score_jsdom_raster.png` (2026-12-24 00:00 UTC),
  explicitly jsdom. Round-10 QA is another jsdom pass
  (`tests/qa_report_round10.md`, honestly labelled "not a real-browser
  pass"). The frozen build has still never been seen in a real browser,
  desktop or ~390 px.
- **R10-2 (major, LinkedIn form): PARTIALLY mitigated, still OPEN → R11-2.**
  Real progress, verified: the short post is now exactly **2,956
  characters** between its markers (my `len()` count, line breaks
  included; 44 under the 3,000 limit), the Suffolk B/P/A split is present,
  the headline is softened ("changes sharply", supported by the zero
  top-100 overlap), and the checklist now names the short option in its
  table, Gate 5, and Step 4 — the "checklist would post the wrong text"
  half is closed. Still open: the user has not chosen short vs.
  long/article/document; `content/linkedin_post.md:11` still labels the
  9,618-character text "Post text (copy-ready)" with no in-file length
  warning; and the link-budget problem in R11-2 below.
- **R10-3 (minor, status consistency): PARTIALLY closed → R11-3.** Closed
  parts: draft checklists in all five `content/*.md` files now cite
  "rounds 4-10" and gate on the "R10-1 freeze"; README and checklist now
  give the short post as 2,956 chars; checklist Gate 1 records both
  hashes. Not closed: README and checklist still present **round 9** as
  the latest verdict (details in R11-3), draft checklists still tie the
  final spot-check to the app hash only (no `counties.json` hash in any
  draft checklist), and STATUS's own tail still describes round 9.
  STATUS.md:4's "README+publish checklist brought to round-9/10 truth
  (closes most of R10-3)" is therefore overstated: they were brought to
  round-9 truth plus the new short-post length, not to round-10 truth.
- **R10-4 (minor, test guard scoping): NOT ASSESSED this round** (parallel
  edit in progress; see scope note). No verdict from me.
- **R10-5 (minor, documented, accessibility residual): OPEN → R11-5.**
  Unchanged; still awaiting explicit user acceptance, and the
  accessibility code remains unrendered (R11-1).
- **R10-6 (minor, rounding $4.8B vs $4.82B): PARTIALLY closed → R11-6.**
  The short post now reads "$4.82B agriculture (3.1%)" — closed there.
  The long LinkedIn draft (`content/linkedin_post.md:20`) still reads
  "$4.8B agriculture (3.1%)", as do `content/medium_article.md:40` and
  `content/github_release_notes.md:70`. The acceptance condition ("use
  $4.82B or document the exception") is met on one of the surfaces it
  named, not all.

## Headline numbers: independently recomputed from the CSV, all correct

CSV: 3,232 rows × 465 fields, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
(matches README). Ratings 17 Very High / 162 Relatively High / 420 /
1,200 / 1,345 + 88 Insufficient Data; 3,144 scored; 18 hazard EAL
prefixes present.

- **National:** EAL $153.75B → **$154B** (buildings $108.22B/70.4%,
  population equivalence $40.72B/26.5%, agriculture $4.819B → **$4.82B**,
  3.1%; components sum to the total exactly). Inland flood $65.27B →
  **$65.3B, 42.5%** (n=3,232); coastal $0.993B → $0.99B over 588
  published values (500 scored + 88 territory; 2,644 Not Applicable);
  combined flood (all 3,232) $66.27B → **$66.3B, 43.1%**. Earthquake
  $26.5B + hurricane $14.2B + tornado $11.5B = $52.2B < $65.3B, so
  "more than the next three combined" is true.
- **Suffolk (36103):** RISK_SCORE 97.328 → **97.3, "Relatively High",
  #85 of 3,144**; total EAL $320,508,679 → **~$321M, #68 of 3,232**,
  split buildings $277.47M + population equivalence $40.30M +
  agriculture $2.74M. Inland flood $193,341,419 → **$193M, #40 of
  3,232**; coastal $25,320,023 → $25.3M, EAL #4 of 588, score 98.6
  #8 of 500; combined $218,661,442 → **$219M, 68.2% of total, #33 of
  3,232**. Per resident $210.17 → **$210, #3,129 of 3,232**, vs median
  $563.60 → **$564/resident/year (n=3,232)** — the short post's median
  unit+n fix is correct. Top-100 absolute-EAL vs top-100 per-capita
  overlap = **0**, as claimed. SOVI 21.6, RESL 94.1.
- **Character counts (programmatic):** short post **2,956** exactly as
  claimed (44 headroom); long post body **9,618** stripped, as claimed
  in README/checklist — still 3.2× the post limit.
- **Short-post text audit:** historical-baseline framing, derived-sum
  labelling, inland-only denominator, hurricane-flood exclusion,
  population-equivalence naming with $13.7M rate, no-confidence-interval
  and county-average caveats, and exact FEMA attribution all present.
  No URL, no link slot, no markdown, no imagery in the publishable text.

## Objections

- **R11-1 (Major, = R10-1) — Real-browser visual QA is still zero.**
  Evidence above: newest screenshot is a round-9 jsdom raster; round-10
  QA is jsdom again. Inset callouts, legend, Suffolk card, search,
  switching, pre-load state, CDN behaviour, keyboard/skip-link, and the
  390 px layout of the frozen build remain unobserved in any browser.
  **Acceptance:** unchanged from R10-1 — managed real-browser pass on
  exactly the frozen hashes (needs a browser-reachable URL /
  user-approved hosting), desktop + ~390 px screenshots in
  `tests/qa_screenshots/`, defects fixed (new hash, re-QA) or explicitly
  user-accepted; or the methodology round-10 Path B/B′ owner-accepted
  residual with claim downgrades applied everywhere and recorded as
  accepted, never closed.
- **R11-2 (Major, = R10-2 residual + new link-budget defect) — LinkedIn
  form undecided, long draft still "copy-ready", and the short post
  cannot carry the publish links.** Evidence: (i) no user choice recorded
  anywhere; short draft itself says "awaiting the user's decision".
  (ii) `content/linkedin_post.md:11` "Post text (copy-ready)" on a
  9,618-character text, no length warning in that file — an operator
  opening that file alone is still misled, even though the checklist is
  now correct. (iii) New: the short post is 2,956 chars with **no URL
  and no link slot**, while `docs/publish_checklist.md` Step 4 requires
  inserting three verified URLs (GitHub, Medium, StoryMaps) into the
  LinkedIn text; three real URLs cannot fit in 44 characters, and the
  methodology round-10 layered post+article recommendation depends on a
  link. The manager fixes consumed the headroom (142 → 44 chars) that
  links and the ≤2,850 safety margin (methodology round 10 §2.1/§2.4,
  now exceeded by 106 chars with no recorded waiver) were supposed to
  use. **Acceptance:** user chooses the form; if short/layered, the final
  text **including its links** (or an explicit links-in-first-comment /
  no-links decision recorded in the checklist) is frozen, counted
  (≤3,000 hard; ≤2,850 target or waiver recorded), and re-audited;
  long draft stops calling itself "copy-ready" for a post if not chosen
  (relabel as article text); checklist Step 4 updated to match the
  chosen link mechanics.
- **R11-3 (Minor, = R10-3 residual) — Status surfaces still describe
  round 9 as latest, and two STATUS claims overstate.** Evidence:
  README.md:21-42 (round-9 verdict, "round-9 verdict supersedes earlier
  rounds", R9-1/R9-2), README.md:157-172 ("latest visual QA …
  `tests/qa_report_round9.md`", "**nine** Red Team rounds", latest
  verdict round 9, latest methodology round 9), README.md:301-328
  (round-9 roadmap, R9-1/R9-2) — despite round-10 QA/data/content audits
  and methodology existing. Checklist likewise: round 9 as latest
  verdict, R9-1/R9-2/R9-5 numbering, Gate 2 baseline round 9
  (checklist §1, Gates 1-6, §8). STATUS.md:31-33 "Next highest-value
  steps (round 9)" still lists the short post as **2,858 chars** under
  R9-1/R9-2. STATUS.md:4 "content audit PASS on short LinkedIn post"
  cites an audit of the **old** 2,858-char text
  (`review/content_audit_round10.md` audited file SHA-256 `fe0f540a…`;
  current short file SHA-256 `1d5b3b6d…`) — the current 2,956-char text
  had not been content-audited before this report. STATUS.md:4
  "Remaining: user decisions only" is also inaccurate while R11-3/R11-6
  (agent-fixable) and the R10-4 verification remain. Draft checklists
  tie the final spot-check to the app hash only, not `counties.json`.
  **Acceptance:** one consistent post-round-11 state across STATUS
  (including its tail), README, checklist, and draft checklists
  (R11-1/R11-2 majors, R11-3/R11-5/R11-6 minors, both hashes in draft
  checklists, current short-post length and audit status); correct the
  two STATUS overstatements.
- **R11-4 (Not assessed) — R10-4 test-guard scoping.** Parallel edit in
  progress; excluded from this round by instruction. **Acceptance:**
  whoever verifies it must show the guard fails when the pointer is
  removed from the dynamic string alone (mutation check), on the final
  frozen tree. Until then the suite/guard state is unverified by Red
  Team, and no "45/45" claim should be presented as Red-Team-verified
  for round 11.
- **R11-5 (Minor, documented, = R10-5) — Accessibility residual and
  editorial choices unresolved.** Unchanged. **Acceptance:** explicit
  user acceptance at publish approval (or the ramp fix), plus R11-1
  rendered evidence; no "accessible/colourblind-safe/WCAG compliant"
  claim anywhere meanwhile (none found in the surfaces checked).
- **R11-6 (Minor, = R10-6 residual + new split rounding) — Rounding rule
  still applied inconsistently.** The project's rule (README "Rounding",
  GitHub draft) is money to three significant figures. Violations:
  long LinkedIn/Medium/GitHub drafts still "$4.8B" (two s.f.) where
  README/short use $4.82B; and the newly added Suffolk split in the
  short post mixes precisions in one parenthesis — "$277.5M buildings
  (four s.f.), $40.3M population equivalence (three), $2.7M agriculture
  (two)" — where the rule gives $277M / $40.3M / $2.74M (exact:
  277.47 / 40.30 / 2.74; displayed components sum to 320.5 against the
  ~$321M total). None of these is numerically wrong; all contradict the
  stated rule an employer-facing methods claim rests on.
  **Acceptance:** apply three s.f. uniformly ($4.82B everywhere;
  Suffolk split $277M/$40.3M/$2.74M) or document the exception in the
  rounding rule itself; any short-post edit reopens its count/audit
  (R11-2) — note $277.5M→$277M and $2.7M→$2.74M net −1 character.
- **R11-7 (Minor, new) — Short post omits three caveats the long form
  carries.** (i) Territory-county EAL caution: the short post says the
  88 territory counties have no score, but not that their published EAL
  (coastal rating "Insufficient Data") is included in the $66.3B sum
  and should be treated with extra caution — stated in every other
  draft. (ii) No B/P/A split for the flood totals themselves
  ($65.3B/$66.3B/$193M/$219M); the national and Suffolk *total* splits
  are now present, but checklist §1's "split on every EAL total" is
  still not literally met for the flood figures (combined split
  96.4/2.9/0.7 appears only in the long form). (iii) No GAO-26-107894
  sensitivity/application-limit disclosure (methodology round 10 §6.5
  asked this round to verify it): present in Medium/GitHub/
  `docs/methodology.md`, absent from the short post, which offers only
  the generic no-confidence-interval caveat. With 44 characters of
  headroom these cannot all be added by accretion. **Acceptance:**
  either the layered form is chosen so the article carries (i)-(iii)
  and the post points to it (subject to R11-2 link budget), or the
  omissions are explicitly accepted by the user as a documented
  short-form trade-off in the checklist; do not silently ship the
  short post as caveat-complete.

## Exact remaining acceptance conditions (all must hold)

1. **R11-1 real-browser visual QA** on the frozen snapshot (both hashes
   verified above), desktop + ~390 px — or recorded owner-accepted
   residual with downgrades (methodology round 10 Path B/B′).
2. **R11-2 LinkedIn form decision** by the user; final text including
   link mechanics frozen, counted, re-audited; long draft relabelled.
3. **R11-3 status consistency** (round-11 truth on every surface),
   **R11-6 rounding** fixed or exception documented, **R11-7**
   short-form caveat trade-off resolved or explicitly accepted.
4. **R11-4/R10-4 verification** by the parallel workstream, with
   mutation evidence, before any suite claim is relied on.
5. **User approval in main chat** naming each platform, plus licence,
   raw-CSV, and explicit R11-5 acceptance.

Until 1–2 hold: **reject**. What genuinely closed since round 10: both
hashes recorded everywhere including checklist Gate 1 and still matching;
checklist names the short option; short post at a verified 2,956 chars
with Suffolk split, $4.82B, median unit+n, softened headline — every
number correct; draft checklists at rounds 4-10/R10-1. What did not:
the build is still unseen in a browser, the flagship form is still
undecided and now has no room for its own links, and the status
surfaces still tell a round-9 story.

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved
from the Agency's website(s).*
