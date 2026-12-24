# Audit Round 12 — Documentation / Consistency Audit

Scope audited (read-only; none of these files was modified by this audit):
`STATUS.md`, `README.md`, `docs/publish_checklist.md`,
`docs/decision_packet_round11.md`, `docs/methodology.md`, `content/*.md`.
Snapshot: 2026-12-24 ~02:56 UTC. Note: `content/linkedin_post_trimmed_round12.md`
appeared in `content/` at 02:58 UTC, mid-audit (parallel round-12 work); it is
covered only in item 3 below. Findings are ranked by severity. Each gives
`file:line` and a literal proposed fix (exact replacement text).

## Verified consistent (no action)

- Frozen hashes agree everywhere they are stated as current and match the
  files on disk (recomputed by this audit): `app/index.html`
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`,
  `data/processed/counties.json`
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`
  (STATUS.md:4, README.md:30-33, publish_checklist.md:41-45 & 71-75,
  decision_packet_round11.md:24-27, all five content checklists).
  The only other app hash, STATUS.md:7 `ea374f6b…`, is inside the labelled
  historical "Round 7" section — correct as history.
- Test count 45/45 is consistent (STATUS.md:4, README.md:24/168/303/324,
  publish_checklist.md:36, decision_packet_round11.md:23, methodology.md:537/545;
  `tests/test_atlas.py` defines 45 tests). Historical 42/42 (STATUS.md:19) is
  labelled round 4 — correct as history.
- Short LinkedIn post length 2,956 chars / 44 spare is exact (recounted by
  this audit between the POST TEXT markers) and consistent everywhere.
- Headline numbers ($66.3B = 43.1%, Suffolk 97.3 #85/3,144, $193M #40/3,232,
  $219M #33/3,232, $321M #68/3,232, 465,408 cells) agree across all files.
- No invented publication URLs; link placeholders live only in internal
  checklists (publish_checklist.md §5, content checklists) — as designed.

## Findings, ranked

### 1. [Major] Decision packet is titled round 11 but its entire body is round 10 state
`docs/decision_packet_round11.md:1` title vs `:9` "Sources: STATUS.md
(round-10 manager state), review/red_team_round10.md…", `:14` "Where the
project stands (verified, round 10)", `:28-29` open majors "(R10-1, R10-2)",
minor items "R10-3/R10-4/R10-6 … will be closed", `:39/:92/:140` Decisions
labelled R10-1/R10-2/R10-5, `:265` "Agent-fixable minors (R10-3, R10-4,
R10-6) … are applied", `:284-292` copy-ready form still says R10-1/R10-2/R10-5.
This contradicts STATUS.md:4 (round 11 done; R10-4 test guard already fixed,
suite 45/45; open majors renamed R11-1/R11-2) and README.md:303 ("R10-4 test
guard fixed in round 11"). The owner answering this packet would be deciding
against superseded objection IDs, and item "R10-4 will be closed" is already
false. Literal fix — either rename/relabel the packet as the round-10 packet,
or apply these replacements throughout: `round-10 manager state` →
`round-11 manager state`; `review/red_team_round10.md` →
`review/red_team_round11.md`; `review/methodology_round10.md` →
`review/methodology_round11.md`; `(verified, round 10)` → `(verified, round 11)`;
`R10-1` → `R11-1 (= R10-1)`; `R10-2` → `R11-2 (= R10-2)`; `R10-5` →
`R9-5 (= R8-4)` (see item 6); and replace the sentence at :29-31 with:
`Minor items R10-3/R10-6 (status-surface consistency, rounding) are agent-fixable and need no owner decision; R10-4 (test-guard scoping) was fixed in round 11 (suite 45/45).`

### 2. [Major] Publish checklist gates still gate on round 9, contradicting its own round-11 header
`docs/publish_checklist.md:79-92` Gate 2 baseline is "Red Team round 9 …
objections still open after round 9 — R9-1 (Gate 4), R9-2 LinkedIn length
(Gate 5)"; `:95-98` Gate 3 cites "45/45 in round 9 … QA round 9 jsdom PASS";
`:109` Gate 4 cites "the round-9 jsdom PASS"; `:133-139` Gate 6 is framed
post-round-9; `:392-393` final reminder: "a Red Team final re-check pass on
the post-round-9 objections". But the same file's header (:30-55) and
STATUS.md:4 say the latest verdict is round 11 with open majors R11-1/R11-2,
and QA rounds 9-10 jsdom PASS (:33). Following the gates literally would
re-check closed R9-1/R9-2 and never check R11-1/R11-2. Literal fix at :79-87:
replace `Baseline: Red Team round 9 (review/red_team_round9.md, 2026-12-24)` →
`Baseline: Red Team round 11 (review/red_team_round11.md, 2026-12-24)`;
`objections still open after round 9 — R9-1 (Gate 4), R9-2 LinkedIn length (Gate 5), and minor R9-5 (Gate 6)` →
`objections still open after round 11 — R11-1 (Gate 4), R11-2 LinkedIn form (Gate 5), and minor R9-5 (Gate 6)`;
`after round 9 reopens` → `after round 11 reopens`; at :95-98 `45/45 in round 9` →
`45/45 in round 11`, `QA round 9 jsdom PASS` → `QA rounds 9-10 jsdom PASS`;
at :109 `the round-9 jsdom PASS` → `the rounds 9-10 jsdom PASS`;
at :392-393 `on the post-round-9 objections` → `on the post-round-11 objections`.

### 3. [Major] New round-12 LinkedIn draft exists but no status surface knows about it
`content/linkedin_post_trimmed_round12.md` (2,735 chars, created 02:58 UTC
during this audit, answering R11-2) is referenced nowhere in STATUS.md,
README.md, docs/publish_checklist.md (LinkedIn row :24 lists only long/short),
or docs/decision_packet_round11.md (Decision 2 options 2A-2D). Until synced,
the owner will be offered a choice set that omits the newest option. Literal
fix in publish_checklist.md:24, append to the LinkedIn cell:
`**or** content/linkedin_post_trimmed_round12.md (trimmed option, 2,735 chars, 265 spare for in-post links, awaiting user choice)` — and add the same
option to decision_packet Decision 2 and STATUS.md next-steps.

### 4. [Major] README "latest" pointers are two rounds stale and self-contradictory
`README.md:42` "the round-9 verdict supersedes earlier rounds" (inside the
round-11 status box, :20-41); `:158` "The latest visual QA is jsdom-based
(tests/qa_report_round9.md…)" vs README.md:34 / publish_checklist.md:33
"jsdom QA (rounds 9-10)"; `:166-170` "eleven Red Team rounds (latest verdict:
review/red_team_round9.md … R8-3/R8-5 fixed in round 11, open majors R11-1…)"
— a round-9 file cannot contain round-11 fixes; `:172` "latest:
review/methodology_round9.md" (round 11 exists); `:308` "rounds 7-9
independently recomputed every headline number" vs :301 round 11 also did.
Literal fixes: :42 `the round-9 verdict` → `the round-11 verdict`;
:158 `tests/qa_report_round9.md` → `tests/qa_report_round10.md` (and "latest
visual QA" wording kept); :167 `review/red_team_round9.md` →
`review/red_team_round11.md`; :172 `review/methodology_round9.md` →
`review/methodology_round11.md`; :308 `rounds 7-9` → `rounds 7-11`.

### 5. [Major] Content checklists still cite rounds 4-10 and the "R10-1 freeze"
All five drafts: `content/github_release_notes.md:127,135`,
`content/linkedin_post.md:57,63`, `content/linkedin_post_short.md:40,46`,
`content/medium_article.md:100,106`, `content/storymaps_outline.md:92,99` —
"Red Team-verified in rounds 4-10, review/red_team_round4.md through
review/red_team_round10.md; final spot-check remains gated on the R10-1
freeze". STATUS.md:4/README.md:29 name the current freeze/objection R11-1
(= R10-1) and round 11 verified the short post. The hashes quoted are
current; only the round/ID labels are stale — but these checklists are what
Gate 2/Gate 6 (publish_checklist.md:136-138) claim "cite the verifying
round". Literal fix in each of the five files: `rounds 4-10` → `rounds 4-11`;
`review/red_team_round10.md` → `review/red_team_round11.md`;
`gated on the R10-1 freeze` → `gated on the R11-1 (= R10-1) freeze`.

### 6. [Minor] One accessibility residual, three different IDs
STATUS.md:32 calls it "(R11-5)"; README.md:39/170/305/335 and
publish_checklist.md:53/133/156/396 call it "R9-5 (= R8-4)";
decision_packet_round11.md:140/292 calls it "R10-5". Same item, three IDs —
the owner cannot cross-reference. Literal fix: pick `R9-5 (= R8-4)` (the ID
with the longest paper trail) everywhere: STATUS.md:32 `(R11-5)` →
`(R9-5, = R8-4)`; decision_packet_round11.md `R10-5` → `R9-5 (= R8-4)`
(3 occurrences: :140, :292, and the Decision 3 heading).

### 7. [Minor] "Publishable" claims contradict each other across surfaces
STATUS.md:4 "Very close to publishable, NOT published" vs README.md:20/300
"not published, and not claimed publishable" and publish_checklist.md:54-55
"not published and not claimed publishable"; publish_checklist.md:18 "All
publishable copy already exists as drafts" vs its own Gate 5 (:123-132) and
STATUS.md:4: LinkedIn form undecided, long draft not postable, short draft
has no room for links. Literal fixes: STATUS.md:4 `Very close to publishable, NOT published.` →
`Not published, and not claimed publishable; two majors open (below).`
publish_checklist.md:18 `All publishable copy already exists as drafts.` →
`All draft copy exists; the LinkedIn form is not yet chosen (Gate 5), so no LinkedIn text is publishable yet.`

### 8. [Minor] Long LinkedIn draft length 9,618 does not recount
Claimed at content/linkedin_post.md:11, README.md:36/327,
publish_checklist.md:24/124/227/394, decision_packet_round11.md:95. This
audit recounts the long-form text (linkedin_post.md lines 13-40, joined with
line breaks) as 9,609 characters — 9 fewer, and unlike the short post no
counting method/markers are stated, so the figure is unverifiable as written
(presumably stale after the round-11 $4.82B/wording edits, STATUS.md:4).
Immaterial to the >3,000 conclusion, but it is a number in five places.
Literal fix: add markers like the short post and restate, e.g.
content/linkedin_post.md:11 `## Long-form text (9,618 characters` →
`## Long-form text (9,609 characters, Python len() on the text below, line breaks included` — then propagate 9,609 to the other four files (or
recompute with the stated method and use that value everywhere).

### 9. [Minor] Suffolk EAL split rounding inconsistent with the stated rounding rule
methodology.md:520-528 / README.md:86-88: money to three significant
figures. README.md:100-102 and methodology.md:107-108 give "$277M …
$2.74M"; content/linkedin_post_short.md:23 gives "$277.5M … $2.7M";
content/medium_article.md:62 gives "$277M … $2.7M". $277.5M (4 s.f.) and
$2.7M (2 s.f.) break the rule the project advertises. Literal fixes:
linkedin_post_short.md:23 `$277.5M buildings, $40.3M population equivalence, $2.7M agriculture` →
`$277M buildings, $40.3M population equivalence, $2.74M agriculture`
(then recount: +0 chars net, still 2,956 — verify before posting);
medium_article.md:62 `$2.7M agriculture` → `$2.74M agriculture`.

### 10. [Minor] publish_checklist.md:28-29 points at a round-9 STATUS summary that no longer exists
"Project state and verified headline numbers: STATUS.md (round-9 summary at
the top is the current truth)" — STATUS.md:3-4 top summary is round 11.
Literal fix: `(round-9 summary at the top is the current truth)` →
`(round-11 summary at the top is the current truth)`.

### 11. [Minor] methodology.md status pointers frozen at round 7 / round 5
docs/methodology.md:455 "jsdom-verified in ../tests/visual_qa_round5.md",
:458 "real-browser visual QA remains the open major blocker (Red Team round
7, R7-1 = R6-1)". Current ID is R11-1 and jsdom QA ran rounds 9-10; a reader
of the methodology alone gets a four-round-old blocker ID. Literal fix at
:455-458: `(jsdom-verified in ../tests/visual_qa_round5.md, 3,232 paths, 0 console errors); that check predates the current build` →
`(jsdom-verified, most recently QA rounds 9-10, 3,232 paths, 0 console errors); those checks are DOM-level only` and
`(Red Team round 7, R7-1 = R6-1)` → `(Red Team round 11, R11-1 = R10-1)`.

### 12. [Minor] STATUS.md history skips rounds 8-10 entirely
STATUS.md sections run Round 11 (:4), then Round 7 (:6), 6, 5, 4 — no round
8/9/10 entries, although README.md:166 claims "eleven Red Team rounds" and
review/red_team_round8/9/10.md exist. Anyone reconstructing how R8-2/R9-4/
R10-4 were closed from STATUS.md alone cannot. Literal fix: insert after
STATUS.md:4 a stub section:
`## Rounds 8-10 (summary)` + one line each, e.g.
`- Round 8: Red Team REJECT; R8-2/R8-3/R8-5 raised. Round 9: R8-2 fixed in code, guard strengthened (R9-4), R8-3/R8-5 fixed, R9-5 residual documented. Round 10: short LinkedIn post added (2,956 chars); R10-4 test-guard scoping raised (fixed round 11). Detail: review/red_team_round8.md … review/red_team_round10.md.`

### 13. [Minor] "All four drafts" vs five draft files / four channels
publish_checklist.md:152 "final text of all four drafts (including the Gate 5
LinkedIn form)", :249 "all four live URLs"; decision_packet_round11.md:255
"approve all four". There are five files in content/ (six with the round-12
trimmed option) across four channels; "four drafts" is ambiguous at the exact
approval gate. Literal fix publish_checklist.md:152:
`final text of all four drafts (including the Gate 5 LinkedIn form)` →
`final text of the chosen draft for each of the four channels (GitHub, Medium, StoryMaps, and the Gate 5 LinkedIn form)`.

### 14. [Cosmetic] Licence/license spelling split
README.md, publish_checklist.md, decision_packet_round11.md use "licence"
(30 occurrences) but publish_checklist.md also uses "license" (2) and
STATUS.md/content/github_release_notes.md use only "license". Pick one
(US audience: "license") — literal fix: global replace `licence` → `license`,
`Licence` → `License` in README.md, docs/publish_checklist.md,
docs/decision_packet_round11.md. No meaning change; do it in the same edit
pass as items 1-2 to avoid extra freeze churn.

## Bottom line

No headline number, hash, or test count is wrong; the inconsistency is
round-labelling. The decision packet (item 1) and checklist gates (item 2)
are the only findings that could mislead an owner decision or a publish
sequence; items 3-5 are stale "latest" pointers; the rest is ID/rounding/
wording hygiene. All fixes are text-only and should be applied in one pass,
then the snapshot re-frozen and Gates 2-3 re-run per publish_checklist.md:69-78.
