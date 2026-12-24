# Red Team Report, Round 12 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 12. Mandate: try to reject.
**Date:** 2026-12-24. **Material:** `STATUS.md`,
`review/red_team_round11.md`, `review/methodology_round11.md`,
`docs/decision_packet_round11.md`, `README.md`,
`content/linkedin_post_short.md`, `content/linkedin_post.md`,
`docs/publish_checklist.md`, plus independent recomputation from
`data/NRI_Table_Counties.csv` (Python 3 stdlib `csv`; rank = 1 + counties
with a strictly greater value), programmatic character counts, hash
verification, and a suite run. Nothing was published; no file other than
this report was edited by me. Maps/data only; no people/feminine imagery
was found in the surfaces checked.

**Parallel-work note:** during this review a new file
`content/linkedin_post_trimmed_round12.md` appeared (round-12 parallel
workstream). I verified its character count (below) but it is referenced
by **no** status surface, checklist, or decision packet, and the user has
not chosen it; it therefore mitigates nothing until integrated and
chosen (R12-2).

## Verdict: **REJECT — do not publish yet.**

No fatal defect and **no headline-number error**: every headline figure
recomputes correctly from the CSV (below), both frozen hashes still
match, and the suite passes 45/45 on my own run. Several round-11 manager
fixes are real (long draft relabelled article-only, $4.82B fixed in
long/Medium/GitHub, headline softened to "changes sharply",
`counties.json` hash added to all draft checklists). But publication is
still blocked by majors: **(R12-1)** real-browser visual QA is still
zero; **(R12-2)** the LinkedIn form is still undecided and the publish
checklist's own Step 4 still cannot be executed on the 2,956-character
short text; **(R12-3, new)** the decision packet the user is being asked
to answer is a round-10 document wearing a round-11 filename — it uses
superseded objection IDs, omits the round-11 caveat/rounding objections,
and contains at least one now-false statement, so an approval given on it
would not be an informed approval of the current state. Under the
standing rule, no claim passes with a major open. STATUS.md:4's claim
that README/checklist were "synced … to round 11" is demonstrably false
(R12-4), which is itself a reason not to trust the sync claims at face
value this round.

## Headline numbers: independently recomputed from the CSV, all correct

CSV: 3,232 rows × 465 fields, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
(matches README). Ratings 17 Very High / 162 Relatively High / 420 /
1,200 / 1,345 + 88 Insufficient Data; 3,144 scored.

- **Suffolk (36103):** RISK_SCORE 97.328 → **97.3, "Relatively High",
  #85 of 3,144**; total EAL $320,508,679 → **~$321M, #68 of 3,232**,
  split buildings $277.47M + population equivalence $40.30M +
  agriculture $2.74M. Inland flood $193,341,419 → **$193M, #40 of
  3,232** (60.3% of total); coastal $25,320,023 → $25.3M, EAL #4 of
  588, score 98.6 #8 of 500; combined $218,661,442 → **$219M, 68.2%,
  #33 of 3,232**. Per resident $210.17 → **$210, #3,129 of 3,232**, vs
  median $563.60 → **$564/resident/year (n=3,232)**. Top-100
  absolute-EAL vs top-100 per-capita overlap = **0**. SOVI 21.6,
  RESL 94.1. All as claimed.
- **National:** EAL $153.75B → **$154B** (buildings $108.22B/70.4%,
  population equivalence $40.72B/26.5%, agriculture $4.819B →
  **$4.82B**, 3.1%). Inland flood $65.27B → **$65.3B, 42.5%**
  (n=3,232); coastal $0.993B → $0.99B over 588 published values;
  combined flood (all 3,232) $66.27B → **$66.3B, 43.1%** of $154B.
  Earthquake $26.5B + hurricane $14.2B + tornado $11.5B = $52.2B <
  $65.3B, so "more than the next three combined" is true.
- **Character counts (programmatic):** short post **2,956** exactly as
  claimed (44 headroom, no URL, no link slot); parallel trimmed draft
  **2,735** as claimed there (265 headroom) — but unchosen and
  unintegrated. **Long draft body is now 9,609 characters, not 9,618**
  (see R12-4): the round-11 manager edits ($4.8B→$4.82B, softened
  headline/body) changed its length and nobody recounted.
- **Frozen hashes verified:** `app/index.html` (89,949 B) SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
  `data/processed/counties.json` (11,378,192 B) SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
  Suite: **45/45 OK on my own run** (`python3 tests/test_atlas.py`).
  I did not independently reproduce the R10-4 mutation proof; the
  guard-scoping claim rests on STATUS.md:4 plus the green suite.

## Round-11 objection disposition (post-manager-fix state, verified by me)

- **R11-1 (major, real-browser QA): OPEN → R12-1.** Unchanged. Newest
  file in `tests/qa_screenshots/` is still the round-9 jsdom raster;
  no real-browser evidence exists for the frozen build.
- **R11-2 (major, LinkedIn form/link budget): PARTIALLY mitigated,
  still OPEN → R12-2.** Closed half: `content/linkedin_post.md:11` no
  longer calls the long text "copy-ready" — it now reads "Long-form
  text (… NOT postable as a LinkedIn post; article/document form only,
  pending owner choice R11-2 …)". Still open: no user choice recorded;
  short post still 2,956 chars with no link slot; checklist Step 4
  still instructs inserting three URLs into it; ≤2,850 target still
  exceeded by 106 chars with no recorded waiver. The parallel trimmed
  draft (2,735 chars) would fix the arithmetic but is not referenced
  by README, STATUS, checklist, or decision packet, and is unchosen.
- **R11-3 (minor, status consistency): NOT closed → R12-4.** STATUS
  tail and draft-checklist hashes were fixed, but README and checklist
  still present round 9 as latest in multiple places (evidence in
  R12-4), directly contradicting STATUS.md:4's "synced README/checklist
  to round 11".
- **R11-4/R10-4 (test guard): suite green on my run (45/45)**;
  mutation proof not independently reproduced by me. No objection
  raised, but no Red-Team verification of the mutation claim either.
- **R11-5 (minor, accessibility residual): OPEN → R12-6.** Unchanged;
  still awaiting explicit user acceptance; code still unrendered.
- **R11-6 (minor, rounding): PARTIALLY closed → R12-5.** $4.82B now
  everywhere (grep for "$4.8B" clean in `content/`). Suffolk split
  still mixes precisions: short post "$277.5M / $40.3M / $2.7M"
  (`content/linkedin_post_short.md:23`), other drafts
  "$277M / $40.3M / $2.7M" — neither is the three-significant-figure
  $277M / $40.3M / $2.74M the rule (README "Rounding") requires.
- **R11-7 (minor, short-post caveat omissions): OPEN → R12-7.** The
  2,956-char short post still omits (i) territory-EAL caution,
  (ii) flood-total B/P/A split, (iii) GAO-26-107894 disclosure. The
  parallel trimmed draft covers (i)+(ii) but is unchosen; (iii) is in
  neither short text.

## Objections

- **R12-1 (Major, = R11-1) — Real-browser visual QA is still zero.**
  Evidence: newest screenshot is a round-9 jsdom raster
  (`tests/qa_screenshots/round9_01_map_overall_score_jsdom_raster.png`);
  rounds 9–10 QA are jsdom. Inset callouts, legend, Suffolk card,
  search, switching, pre-load state, CDN behaviour, keyboard/skip-link,
  and the ~390 px layout of the frozen build (hashes verified above)
  remain unobserved in any browser. **Acceptance:** methodology
  round-11 Tier-A real-browser pass on exactly the frozen hashes
  (needs a browser-reachable URL / user-approved hosting), desktop +
  ~390 px screenshots in `tests/qa_screenshots/`, defects fixed (new
  hash, re-QA) or explicitly user-accepted; or a recorded
  owner-accepted residual (Path B/B′) with claim downgrades applied
  everywhere and recorded as accepted, never closed.
- **R12-2 (Major, = R11-2 residual) — LinkedIn form undecided, and the
  checklist's publish step still cannot be executed on the short
  text.** Evidence: (i) no user choice recorded anywhere; short draft
  still "awaiting the user's decision"
  (`content/linkedin_post_short.md:5`). (ii) Short post is 2,956 chars,
  no URL, no link slot, 44 chars headroom, 106 over the ≤2,850 safety
  target with no waiver recorded. (iii) `docs/publish_checklist.md`
  Step 4 (lines 226–231) still says "Insert the three verified URLs
  … at the link slot" — there is no link slot, and three URLs cannot
  fit in 44 characters; the checklist was supposedly synced to round 11
  (STATUS.md:4) but its link mechanics were not updated to the
  links-in-first-comment / trimmed-text alternatives STATUS itself
  names. An operator following the checklist literally at publish time
  fails or improvises. (iv) The parallel trimmed draft
  (`content/linkedin_post_trimmed_round12.md`, verified 2,735 chars,
  265 headroom, R11-6/R11-7(i)(ii) addressed in-text) is referenced by
  no other surface — a third unchosen option now exists that the
  decision packet does not mention. **Acceptance:** user chooses the
  form (short / trimmed / layered / article); the final text
  **including its link mechanics** (in-post URLs counted, or explicit
  first-comment decision) is frozen, counted (≤3,000 hard; ≤2,850
  target or waiver recorded), and re-audited; checklist Step 4 and
  Gate 5 rewritten to match the chosen mechanics and to name the
  chosen file; unchosen alternatives clearly marked as such everywhere
  they are mentioned.
- **R12-3 (Major, new) — The decision packet is a round-10 document
  and would not produce an informed round-12 approval.** Evidence:
  `docs/decision_packet_round11.md:9-12` sources itself to round-10
  STATUS/Red Team/methodology; its header says "Where the project
  stands (verified, round 10)"; every decision is numbered with
  superseded IDs (R10-1, R10-2, R10-5 at lines 39/92/140 and in both
  copy-ready acceptance forms, lines 285–292), while STATUS/README/
  checklist now use R11-1/R11-2/R11-5 — a user answering the packet
  verbatim creates a record that does not match the objection ledger.
  It states (lines 28–31) that minors R10-3/R10-4/R10-6 "will be closed
  and re-verified before any publication" but never mentions the
  round-11 successors R11-3/R11-6/R11-7, so the user is not asked to
  accept the short-form caveat trade-off (R11-7) or told the status
  surfaces still contradict each other (R11-3/R12-4). Line 136 promises
  as a future consequence that "the long draft stops calling itself
  'copy-ready'" — already done in round 11, proving the packet was not
  refreshed after the fixes it recommends. It also repeats the stale
  9,618-character long-draft length (lines 95, 115; actual 9,609) and
  knows nothing of the trimmed round-12 draft. STATUS.md:4 nevertheless
  presents it as "Decision packet ready". **Acceptance:** reissue the
  packet (round-12) sourced to the current Red Team/methodology
  verdicts, with current objection IDs, the R11-7/R12-7 caveat
  trade-off as an explicit decision or documented acceptance, correct
  character counts for every candidate text (including the trimmed
  draft if offered), and acceptance forms whose IDs match the ledger;
  STATUS must not call a packet "ready" until it passes this check.
- **R12-4 (Minor, = R11-3 residual + new stale count) — Status
  surfaces still tell a round-9 story, and the long-draft length is
  now wrong everywhere.** Evidence: README.md:42 "the round-9 verdict
  supersedes earlier rounds" (in the same block that cites round 11);
  README.md:157 "The latest visual QA is jsdom-based
  (`tests/qa_report_round9.md` …)" despite round-10 QA existing;
  README.md:166–172 "latest verdict: `review/red_team_round9.md`",
  "latest: `review/methodology_round9.md`", and "R8-3/R8-5 fixed in
  round 11" contradicting README.md:27–28 ("fixed in round 9");
  accessibility residual still numbered R9-5 (README.md:39, 170, 305,
  335) vs R11-5 in STATUS. Checklist: line 28 "STATUS.md (round-9
  summary at the top is the current truth)" — false, the top is round
  11; Gate 2 baseline is round 9 with R9-1/R9-2 (lines 80–92); Gate 3
  "45/45 in round 9" (line 95); Gate 6 "post-round-9 state" (line 134);
  line 392 "post-round-9 objections". Draft checklists still cite
  "rounds 4-10" and gate on "the R10-1 freeze"
  (`content/linkedin_post_short.md:40,46`,
  `content/linkedin_post.md:57,63`, likewise Medium/GitHub/StoryMaps)
  although the freeze is recorded and what remains open is QA, not
  freezing. New: long-draft body recounts to **9,609** characters
  (text under the line-11 heading to the `---` before attachments,
  stripped), while 9,618 is claimed in `content/linkedin_post.md:11`,
  README.md:36,327, checklist lines 24/49/124/227/394, and the decision
  packet — the manager's own round-11 edits invalidated the count and
  no surface was recounted, which falsifies STATUS.md:4's "synced
  README/checklist to round 11" in the most checkable way possible.
  **Acceptance:** one consistent current state across STATUS, README,
  checklist, decision packet, and draft checklists (current verdict/
  methodology/QA files named as latest, one ID numbering, correct
  9,609 or a recount after any further edit, draft checklists citing
  the current round and gating on real-browser QA on the frozen
  hashes); correct or retract the STATUS sync claim.
- **R12-5 (Minor, = R11-6 residual) — Suffolk split rounding still
  violates the project's own three-significant-figure rule.** Exact:
  $277.47M / $40.30M / $2.74M. Short post prints $277.5M (four s.f.) /
  $40.3M (three) / $2.7M (two) in one parenthesis
  (`content/linkedin_post_short.md:23`); long/Medium/GitHub/StoryMaps
  print $277M / $40.3M / $2.7M. Displayed components sum to $320.5M /
  $320.0M against the ~$321M total. $4.82B is now uniform — that half
  is closed. **Acceptance:** $277M / $40.3M / $2.74M uniformly (as the
  trimmed draft already does) or a documented exception in the
  rounding rule; any short-post edit reopens its count/audit (R12-2).
- **R12-6 (Minor, documented, = R11-5) — Accessibility residual
  unresolved.** Unchanged. **Acceptance:** explicit user acceptance at
  publish approval (or the ramp fix), plus R12-1 rendered evidence; no
  "accessible/colourblind-safe/WCAG compliant" claim anywhere meanwhile
  (none found in the surfaces checked — the packet mentions the terms
  only to forbid them).
- **R12-7 (Minor, = R11-7) — Short post still omits three caveats the
  long form carries.** (i) Territory-county EAL caution (the 88
  counties' published EAL is inside the $66.3B sum; short post says
  only that they have no score). (ii) No B/P/A split for the flood
  totals themselves, against checklist §1's "split on every EAL total".
  (iii) No GAO-26-107894 sensitivity/application-limit disclosure;
  only the generic no-confidence-interval caveat. The trimmed draft
  fixes (i)+(ii) in-text but is unchosen, and (iii) is in neither
  short text; the decision packet never puts this trade-off to the
  user (R12-3). **Acceptance:** layered form chosen so the article
  carries (i)–(iii) and the post points to it (subject to R12-2 link
  mechanics), or the omissions explicitly accepted by the user as a
  documented short-form trade-off in the checklist and decision
  packet; do not ship the short post as caveat-complete by silence.
- **R12-8 (Minor, new) — "Reverses entirely/completely" survives for
  Suffolk despite the claimed softening.** STATUS.md:4 claims the
  manager softened "reverses/turns over completely". The headline/body
  instances were fixed ("changes sharply", verified), but
  `content/linkedin_post.md:30` still says "normalization reverses
  Suffolk entirely", `content/medium_article.md:46` is headed "the
  ranking that reverses when you normalize" and line 72 says
  "Normalization reverses Suffolk completely", and
  `content/storymaps_outline.md:69` is "what survives, what reverses".
  The verified facts (#85/3,144 → #3,129/3,232 per resident; ρ = −0.233;
  zero top-100 overlap) support "changes sharply", not a complete
  reversal (ρ = −1). **Acceptance:** mirror the short post's wording
  in the long drafts, or explicitly scope STATUS's softening claim to
  the headline instances actually changed.

## Exact remaining acceptance conditions (all must hold)

1. **R12-1 real-browser visual QA** on the frozen snapshot (both hashes
   verified above), desktop + ~390 px, Tier-A criteria — or recorded
   owner-accepted residual with downgrades.
2. **R12-2 LinkedIn form decision** by the user among the actual
   candidate texts; final text including link mechanics frozen,
   counted, re-audited; checklist Step 4/Gate 5 rewritten to match.
3. **R12-3 decision packet reissued** at current round with current
   IDs, correct counts, and the caveat trade-off put to the user —
   before any approval is solicited on it.
4. **R12-4 status consistency** (current truth on every surface,
   long-draft count corrected), **R12-5 rounding**, **R12-7 caveat
   trade-off**, **R12-8 wording** fixed or explicitly accepted.
5. **User approval in main chat** naming each platform, plus licence,
   raw-CSV, and explicit R12-6 acceptance.

Until 1–3 hold: **reject**. What genuinely closed since round 11: long
draft no longer "copy-ready", $4.82B uniform, headline softened,
`counties.json` hash in all draft checklists, suite 45/45 re-verified,
every headline number still exact. What did not: the build is still
unseen in a browser, the flagship form is still undecided with a
checklist step that cannot be executed as written, the decision packet
asks the user to approve a round-10 world that no longer exists, and
the status surfaces still tell a round-9 story — including a character
count the project's own edits falsified.

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved
from the Agency's website(s).*
