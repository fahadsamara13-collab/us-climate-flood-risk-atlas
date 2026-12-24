# Red Team Report, Round 13 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 13. Mandate: try to reject.
**Date:** 2026-12-24. **Material:** `STATUS.md`, `README.md`,
`docs/decision_packet_round12.md`, `docs/publish_checklist.md`,
`content/*.md`, `review/red_team_round12.md`,
`review/methodology_round12.md`, plus independent recomputation from
`data/NRI_Table_Counties.csv` (Python 3 stdlib `csv`; rank = 1 + counties
with a strictly greater value), programmatic character counts, hash
verification, and a suite run. Nothing was published; no file other than
this report was edited by me. Maps/data only; no people/feminine imagery
was found in the surfaces checked.

## Verdict: **REJECT — do not publish yet.**

No fatal defect and **no headline-number error**: every headline figure
below recomputes correctly from the CSV, both frozen hashes match, all
three LinkedIn character counts are now correct, and the round-12 manager
fixes (Suffolk split rounding, trimmed draft integration, round-12
decision packet) are real. Publication is still blocked by two majors:
**(R13-1)** real-browser visual QA is still zero, and **(R13-2)** the
LinkedIn form is still undecided, with the checklist's publish step and
the decision packet still not describing the actual choice accurately
enough for an informed approval. Under the standing rule, no claim
passes with a major open. The round-12 claim that "README/checklist round
pointers [were] updated" (`STATUS.md:4`,
`docs/decision_packet_round12.md:19`) is demonstrably overstated (R13-3),
which is itself a reason not to take sync claims at face value.

## Headline numbers: independently recomputed from the CSV, all correct

CSV: 3,232 rows × 465 fields, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
(matches README). Ratings: 17 Very High / 162 Relatively High / 420
Relatively Moderate / 1,200 Relatively Low / 1,345 Very Low + 88
Insufficient Data; 3,144 scored.

- **Suffolk (36103):** RISK_SCORE 97.328 → **97.3, "Relatively High",
  #85 of 3,144**; total EAL $320,508,679 → **~$321M, #68 of 3,232**,
  split buildings $277.47M + population equivalence $40.30M +
  agriculture $2.74M, i.e. the claimed **$277M / $40.3M / $2.74M**
  (three significant figures, now uniform in the publishable drafts I
  checked). Inland flood $193,341,419 → **$193M, #40 of 3,232** (60.3%
  of total); coastal $25,320,023 → $25.3M, EAL #4 of 588, score 98.6
  #8 of 500 score values (but see R13-4 on calling all 500 "scored");
  combined $218,661,442 → **$219M, 68.2%, #33 of 3,232** (also #33
  among the 3,144 scored). Per resident $210.17 → **$210, #3,129 of
  3,232**, vs median $563.60 → **$564/resident/year (n=3,232)**. SOVI
  21.6, RESL 94.1. All as claimed.
- **National:** EAL $153.75B → **$154B** (buildings $108.22B/70.4%,
  population equivalence $40.72B/26.5%, agriculture $4.819B →
  **$4.82B**, 3.1%). Inland flood $65.27B → **$65.3B, 42.5%**
  (n=3,232); coastal $0.993B → $0.99B over 588 published values;
  combined flood (all 3,232) $66.27B → **$66.3B, 43.1%** of $154B,
  split B/P/A 96.4/2.9/0.7%. Spot checks also correct: inland split
  96.5/2.9/0.7%, coastal 92.7/7.3%, tornado population-equivalence
  59.5%, heat-wave 99.2%, top-100 concentration 42.4%, 155 counties to
  50%, ~166M people in Relatively High/Very High counties, Los Angeles
  100.0 with four counties ≥99.9.
- **Character counts (programmatic, stripped body between markers /
  heading and `---`):** long draft **9,618** as now claimed; short post
  **2,955** as claimed (45 headroom, no URL, no link slot); trimmed
  post **2,735** as claimed (265 headroom). R12-4's stale-count half is
  closed.
- **Frozen hashes verified:** `app/index.html` (89,949 B) SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
  `data/processed/counties.json` (11,378,192 B) SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
  Suite: exit code 0 on my own run (`python3 tests/test_atlas.py`),
  consistent with the 45/45 recorded in `tests/qa_report_round12.md`.

## Round-12 objection disposition (verified by me)

- **R12-1 (major, real-browser QA): OPEN → R13-1.** Unchanged; newest
  screenshot is still the round-9 jsdom raster.
- **R12-2 (major, LinkedIn form): PARTIALLY mitigated, still OPEN →
  R13-2.** Trimmed draft is now integrated into README, STATUS,
  checklist, and the decision packet, and counts are correct. Still
  open: no user choice; checklist Step 4 and the packet's option (b)
  still misdescribe the choice (below).
- **R12-3 (major, decision packet): MOSTLY closed.** A round-12 packet
  exists with current IDs and counts. Residual: it omits several open
  minors and one caveat trade-off (R13-2, R13-6), so it is not yet a
  complete informed-approval document.
- **R12-4 (minor, status consistency + stale count): count CLOSED,
  consistency NOT closed → R13-3.**
- **R12-5 (minor, Suffolk split rounding): CLOSED.** $277M/$40.3M/
  $2.74M verified in README and all content drafts checked.
- **R12-6 (minor, accessibility residual): OPEN → R13-6.**
- **R12-7 (minor, short-post caveats): OPEN for the short post;
  trimmed post covers (i)+(ii), neither short text carries (iii) GAO
  disclosure → folded into R13-2.**
- **R12-8 (minor, "reverses entirely/completely"): exact phrases gone,
  residual titles remain → R13-5.**

## Objections

- **R13-1 (Major, = R12-1) — Real-browser visual QA is still zero.**
  Evidence: newest file in `tests/qa_screenshots/` is still
  `round9_01_map_overall_score_jsdom_raster.png`; round-12 QA
  (`tests/qa_report_round12.md`) is explicitly static-only ("No real
  browser was run, and no jsdom/DOM execution was performed"). Inset
  callouts, legend, Suffolk card, search, switching, pre-load state,
  CDN behaviour, keyboard/skip-link, and the ~390 px layout of the
  frozen build (hashes verified above) remain unobserved in any
  browser. **Acceptance:** methodology round-12 Tier-A real-browser
  pass on exactly the frozen hashes (needs a browser-reachable URL /
  user-approved hosting), desktop + ~390 px screenshots in
  `tests/qa_screenshots/`, defects fixed (new hash, re-QA) or
  explicitly user-accepted; or a recorded owner-accepted residual with
  claim downgrades applied everywhere and recorded as accepted, never
  closed.
- **R13-2 (Major, = R12-2 residual) — LinkedIn form undecided, and the
  surfaces describing the choice still misdescribe it.** Evidence:
  (i) No user choice recorded; all three drafts still await decision.
  (ii) `docs/publish_checklist.md` Step 4 (lines 229–235) still frames
  the choice as R11-2 long-vs-short and never mentions the trimmed
  draft the packet recommends; an operator following Step 4 cannot
  execute the recommended option. (iii) The decision packet's option
  (b) (short post, 2,955 chars, "links in first comment",
  `docs/decision_packet_round12.md:32`) carries no warning that this
  text omits the territory-EAL caution, the flood-total B/P/A split,
  and the GAO disclosure (R12-7) — the packet warns about GAO only for
  the trimmed option, so the worse-caveated option looks cleaner.
  (iv) The packet/STATUS remedy "GAO disclosure must ride in the
  linked long article" is not currently satisfiable by linking the
  existing long text: `content/linkedin_post.md:30` mentions "GAO and
  OECD/JRC guidance" generically but contains no GAO-26-107894
  sensitivity/application-limit disclosure (that text exists in the
  Medium/GitHub drafts, not the LinkedIn long draft). **Acceptance:**
  user chooses the form; final text including link mechanics frozen,
  counted (≤3,000 hard; ≤2,850 target or waiver recorded), re-audited;
  checklist Step 4/Gate 5 and the packet rewritten to name the chosen
  file and to state each option's caveat omissions; if the layered
  route is chosen, the GAO disclosure is actually inserted into the
  linked long text (new count) or explicitly waived by the user.
- **R13-3 (Minor, = R12-4 residual) — Round pointers still contradict
  each other, falsifying the "pointers updated" claim.** Evidence:
  `README.md:21` "Red Team round 11 review
  (`review/red_team_round12.md`)" and `README.md:302` "Red Team round
  11 rejected publishing" in blocks that otherwise cite round 12;
  `README.md:170` "R8-3/R8-5 fixed in round 11" vs `README.md:27-28`
  "fixed in round 9"; `README.md:157` still calls round-9 jsdom the
  "latest visual QA" despite round-10 jsdom and round-12 static QA;
  `README.md:327-330` roadmap offers only short-vs-article, omitting
  the trimmed option. Checklist: line 30 "Latest review verdict: Red
  Team round 11" and line 32 "data audit round 11 PASS" directly
  under a round-12 summary (lines 28–29); Gate 1 line 71 hashes
  labelled "(round 11)"; §8 lines 394–397 still gates on
  "post-round-9 objections", R11-1, R11-2. Trimmed draft still calls
  the short post "2,956 characters" (lines 5, 49, 54) and the cut
  "2,956 → 2,735, net −221" — now 2,955 and −220. **Acceptance:** one
  consistent current state across STATUS, README, checklist, packet,
  and draft headers/checklists (current verdict/QA/audit named as
  latest, one ID numbering, trimmed option named wherever the choice
  is described, correct 2,955/−220); correct or retract the STATUS/
  packet "pointers updated" claim.
- **R13-4 (Minor, new) — "500 scored" coastal-flood denominator
  mislabels 64 placeholder zeros.** Evidence: recomputation shows the
  500 non-blank `CFLD_RISKS` values comprise 436 rated counties plus
  64 "No Rating" counties carrying a placeholder score of exactly 0.0
  (and `CFLD_EALT` exactly 0); the project's own
  `docs/methodology.md:213-214` says so. Yet publishable surfaces say
  "588 = 500 scored + 88 territory" and "#8 of 500 scored" throughout
  (e.g. `README.md:68,106-107`, `content/linkedin_post.md:20,26`,
  `content/medium_article.md:42,58`, `content/storymaps_outline.md:46,61`).
  Suffolk's rank and every dollar figure are unaffected (the zeros sit
  below), but denominator honesty is this project's core claim, and
  "scored" for a placeholder-zero No Rating county contradicts the
  methodology. **Acceptance:** relabel as "500 with published score
  values (436 rated + 64 No Rating placeholder zeros)" or equivalent
  in publishable text, or document in methodology why "scored" is the
  intended term despite the placeholder; recount/re-audit any edited
  LinkedIn text (R13-2).
- **R13-5 (Minor, = R12-8 residual) — "Reverses" survives in titles
  despite the unqualified softening claim.** Evidence: exact
  "reverses entirely/completely" is gone, but
  `content/medium_article.md:14` is titled "The Ranking That
  Reverses", line 66 "which claims survive … and which reverse", and
  `content/storymaps_outline.md:49` "concentration, then reversal",
  while `STATUS.md:4` and the packet claim the wording was "softened"
  without scope. Verified facts (ρ = −0.233, zero top-100 overlap)
  support "changes sharply", not reversal (ρ = −1). **Acceptance:**
  mirror the short post's wording in titles/headings, or scope the
  STATUS/packet claim to the instances actually changed.
- **R13-6 (Minor, = R12-6 + packet completeness) — Accessibility
  "PASS" shorthand and omitted minors.** Evidence: `STATUS.md:4` "QA
  static accessibility PASS" and packet line 13 "static accessibility
  audit PASS (contrast AA, skip link, focus, ARIA)" sit next to an
  open documented residual (R9-5/R12-6) and a QA report that is
  static-only with no rendered/AT evidence; read alone, "PASS"
  overclaims. The packet also never lists open minors R12-4/R12-7/
  R12-8 (now R13-3/R13-2/R13-5) for explicit acceptance. No
  "accessible/colourblind-safe/WCAG compliant" claim was found in
  publishable drafts. **Acceptance:** qualify every PASS as
  static-only with the residual named, explicit user acceptance of
  the residual (or ramp fix) plus R13-1 rendered evidence, and the
  packet lists all open minors for acceptance before approval is
  solicited.

## Exact remaining acceptance conditions (all must hold)

1. **R13-1 real-browser visual QA** on the frozen snapshot (both
   hashes verified above), desktop + ~390 px, Tier-A criteria — or
   recorded owner-accepted residual with downgrades.
2. **R13-2 LinkedIn form decision** by the user among the actual
   candidate texts with their caveat omissions stated; final text
   including link mechanics frozen, counted, re-audited; GAO
   disclosure actually present in the linked long text or waived;
   checklist Step 4/Gate 5 rewritten to match.
3. **R13-3 status consistency, R13-4 coastal denominator label,
   R13-5 wording, R13-6 accessibility qualification** fixed or
   explicitly accepted and recorded.
4. **User approval in main chat** naming each platform, plus licence,
   raw-CSV, and explicit residual acceptance.

Until 1–2 hold: **reject**. What genuinely closed since round 12:
Suffolk split rounding uniform at three significant figures, all three
LinkedIn counts correct (9,618 / 2,955 / 2,735), trimmed draft
integrated into the status surfaces, round-12 decision packet issued,
hashes unchanged, suite green, every headline number still exact. What
did not: the build is still unseen in a browser, the flagship form is
still undecided with a checklist step that cannot execute the
recommended option, the packet understates the short post's caveat
omissions and promises a GAO disclosure the linked text does not
contain, and the status surfaces still tell a partly round-11 story
while claiming their pointers were updated.

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved
from the Agency's website(s).*
