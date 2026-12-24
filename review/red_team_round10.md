# Red Team Report, Round 10 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 10. Mandate: try to reject.
**Date:** 2026-12-24. **Material:** `STATUS.md`, `README.md`,
`content/*.md` (including new `content/linkedin_post_short.md`),
`app/index.html` text/code, `docs/publish_checklist.md`,
`review/red_team_round9.md`, and independent recomputation from
`data/NRI_Table_Counties.csv`. I ran the suite myself
(`python3 tests/test_atlas.py`): **Ran 45 tests, OK** (~11 s).
Nothing was published; no file other than this report was edited by me.

## Verdict: **REJECT — do not publish yet.**

No fatal defect and **no headline-number error**: every headline,
including every number in the new short LinkedIn draft, recomputes
correctly from the CSV (below). Both frozen hashes in STATUS now match
the files byte-for-byte, and the short LinkedIn option is real and
exactly 2,858 characters. Two majors still block publication:
**(R10-1)** real-browser visual QA is still zero — the newest evidence
is another jsdom raster, not a browser; **(R10-2)** the LinkedIn form
decision is still the user's to make, the 9,618-character long draft is
still labelled "copy-ready", and the publish checklist does not mention
the short option at all. Under the standing rule, no claim passes with
a major open.

## Round-9 objection disposition

- **R9-1 (major, freeze + real-browser QA): PARTIALLY closed → R10-1.**
  Freeze half closed: STATUS.md:4 and README.md:28-33 now record both
  `app/index.html` SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`
  (89,949 B) and `data/processed/counties.json` SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`
  (11,378,192 B); I verified both with `sha256sum` — exact match.
  But `docs/publish_checklist.md` Gate 1 still records only the app
  hash, and there is still no browser-rendered evidence at desktop or
  ~390 px: `tests/qa_screenshots/` newest file is
  `round9_01_map_overall_score_jsdom_raster.png` (2026-12-24 00:00 UTC),
  explicitly jsdom. The current build (app mtime 2026-12-23 23:04 UTC)
  has never been seen rendered in a real browser.
- **R9-2 (major, LinkedIn length): MITIGATED, still OPEN → R10-2.**
  `content/linkedin_post_short.md` exists; I counted the text between
  its POST TEXT markers programmatically: **2,858 characters** exactly
  as claimed, within the 3,000 limit, and every figure in it
  recomputes correct (below). But the user has not chosen short vs.
  long/article/document, `content/linkedin_post.md:11` still labels
  the 9,618-character text "Post text (copy-ready)" with no length
  warning in that file, and `docs/publish_checklist.md` (table row,
  Gate 5, Step 4) never mentions the short draft — an operator
  following the checklist would still try to post the long text.
- **R9-3 (minor, status consistency): PARTIALLY closed → R10-3.**
  README top banner and roadmap and STATUS top now describe round 9
  correctly. But README.md:162-172 still says "seven Red Team rounds",
  "latest verdict: `review/red_team_round7.md`", "blocker R7-1";
  `docs/publish_checklist.md` still presents round 8 as the latest
  verdict, R8-3/R8-4/R8-5 as open minors, and R8-5 as "draft internal
  checklists still say verification is pending" (no longer true);
  STATUS.md:4's claim "R8-3 checklist + README consistency … FIXED
  round 9" is therefore overstated for the checklist.
- **R9-4 (minor, test guard strength): PARTIALLY closed → R10-4.**
  `tests/test_atlas.py:678-682` now also asserts the split pointer
  occurs after the first `renderHeaderStats` — stronger than round 9,
  and the dynamic string itself is correct (`app/index.html:1580`).
  But `dyn = html.split("renderHeaderStats", 1)[-1]` is the entire
  remainder of the file, not the `case-study-text` assignment; a later
  comment containing the phrase would still satisfy the guard while
  the dynamic text regressed.
- **R9-5 (minor, documented): OPEN → R10-5.** Accessibility residual
  (ramp adjacent contrast, non-colourblind-safe standalone encoding)
  and editorial choices unchanged, still awaiting explicit user
  acceptance; app accessibility code still unrendered (R10-1).
- **R9-6 (minor, draft checklists): MOSTLY closed → residual in
  R10-3.** "pending Red Team verification" is gone from all drafts;
  each now cites rounds 4-8 and ties the final spot-check to the app
  SHA-256. Residual: citation stops at round 8 (rounds 9-10 have since
  verified), gate is still named "R8-1 freeze", and only the app hash
  is tied, not `counties.json`.

## Headline numbers: independently recomputed from the CSV, all correct

CSV: 3,232 rows × 465 fields, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
(matches README). Ratings 17/162/420/1,200/1,345 + 88 Insufficient Data;
3,144 scored.

- **National:** EAL $153.75B → **$154B** (buildings $108.22B/70.4%,
  population-equivalence $40.72B/26.5%, agriculture $4.82B/3.1%);
  inland flood $65.27B → **$65.3B, 42.5%**; coastal $0.99B over 588
  published values (500 scored + 88 territory; 2,644 Not Applicable);
  combined flood (all 3,232) $66.27B → **$66.3B, 43.1%**, split
  B/P/A 96.4/2.9/0.7. Next hazards earthquake $26.5B, hurricane
  $14.2B, tornado $11.5B — sum $52.2B < $65.3B, so the short post's
  "more than the next three combined" is true.
- **Suffolk (36103):** RISK_SCORE 97.328… → **97.3, "Relatively High",
  #85 of 3,144**; SOVI 21.6; RESL 94.052… → **94.1**; tornado 74.7.
  Total EAL $320,508,679 → **$321M, #68 of 3,232**
  ($277.5M + $40.3M + $2.74M). Inland flood $193,341,419 → **$193M,
  60.3%, #40 of 3,232**; coastal $25,320,023 → **$25.3M, EAL #4 of
  588**, score 98.6 **#8 of 500**; combined $218,661,442 → **$219M,
  68.2%, #33 of 3,232**; hurricane $42,720,766 → **$42.7M, #74 of
  2,485**. EAL/capita $210.17 vs median $563.60 → $564, **#3,129 of
  3,232**. Top-100 absolute-EAL vs top-100 per-capita overlap = **0**,
  as the short post claims.
- **Spot checks in other drafts:** inland-flood non-zero 3,228/3,232;
  Relatively/Very High inland 212/3,144; coastal non-zero 492/588;
  top-50 coastal share 67.8%; coastal split 92.7/7.3 — all correct.
- **Frozen hashes:** both STATUS hashes match current files exactly
  (above). **Short post length:** 2,858 chars verified. **Suite:**
  45/45 OK on my own run. Zero `<img>`/markdown images in README,
  drafts, app, checklist; external URLs only FEMA source, localhost,
  and 4 pinned jsDelivr scripts. DRAFT banners, historical-baseline
  framing, exact FEMA attribution intact everywhere checked.

## Objections

- **R10-1 (Major, = R9-1 residual) — Real-browser visual QA is still
  zero.** Evidence: newest screenshot is a jsdom raster
  (`round9_01_…_jsdom_raster.png`); no desktop or ~390 px
  browser-rendered evidence exists for the frozen build, so inset
  callouts, legend, Suffolk card (74.7/94.1), search, switching,
  pre-load state, CDN behaviour, and accessibility code remain
  unobserved. The freeze is now recorded in STATUS/README but not in
  checklist Gate 1 (app hash only, no `counties.json` hash).
  **Acceptance:** (i) add both hashes to checklist Gate 1 and stop
  parallel edits to publish surfaces; (ii) managed real-browser pass
  on exactly that snapshot (needs browser-reachable URL /
  user-approved hosting) — desktop + ~390 px screenshots in
  `tests/qa_screenshots/` showing inset callouts legible/
  non-overlapping, legend, Suffolk card, search, hazard/metric
  switching, pre-load disabled state, rendered split pointer,
  keyboard/skip-link behaviour; (iii) defects fixed (new hash, re-QA)
  or explicitly user-accepted; suite green on final hash.
- **R10-2 (Major, = R9-2 residual) — LinkedIn form still undecided
  and the checklist would post the wrong text.** Evidence: short
  draft verified (2,858 chars, numbers correct) but unchosen; long
  draft still "copy-ready" at 9,618 chars with no in-file warning;
  `docs/publish_checklist.md` table/Gate 5/Step 4 mention only
  `content/linkedin_post.md` and the shorten-vs-article decision,
  never the short file. Additionally the short post gives Suffolk's
  ~$321M total and $219M combined flood with no B/P/A split, against
  the project's own rule that the split accompanies every EAL total
  (checklist §1); it has ~142 characters of headroom to add it.
  **Acceptance:** user chooses short vs. long/article/document; the
  chosen final text is character-counted and re-audited (this report
  covers the short text's numbers; any edit reopens it, including
  adding the Suffolk split); checklist table/Gate 5/Step 4 updated to
  name the chosen file; long draft stops calling itself "copy-ready"
  for a post if not chosen.
- **R10-3 (Minor, = R9-3/R9-6 residual) — Status surfaces still
  describe earlier rounds.** README.md:162-172 (seven rounds, round-7
  verdict, R7-1 blocker), checklist throughout (round 8 latest,
  R8-3/R8-4/R8-5 open, R8-5 description now false, no short draft, no
  counties hash), draft checklists citing rounds 4-8 / "R8-1 freeze"
  with app hash only, and STATUS.md:4 overstating R8-3 as fixed.
  **Acceptance:** one consistent post-round-10 state across STATUS,
  README, checklist, and draft checklists (R10-1/R10-2 majors,
  R10-3–R10-5 minors, both hashes, short-draft status); correct the
  STATUS claim.
- **R10-4 (Minor, = R9-4 residual) — Guard still not scoped to the
  assignment.** `tests/test_atlas.py:680` searches the whole file
  remainder after `renderHeaderStats`. **Acceptance:** scope the
  assertion to the `case-study-text` innerHTML assignment inside
  `renderHeaderStats`, so removing the pointer from the dynamic
  string alone turns the suite red.
- **R10-5 (Minor, documented, = R9-5) — Accessibility residual and
  editorial choices unresolved.** Unchanged; acceptance is explicit
  user acceptance at publish approval plus R10-1 rendered evidence.
- **R10-6 (Minor, new) — Rounding inconsistency in LinkedIn drafts.**
  Both LinkedIn drafts write agriculture as "$4.8B (3.1%)" while
  README/checklist surfaces use $4.82B; 4.819 rounds to 4.8 at two
  significant figures but the drafts' other figures use three.
  Not wrong, but inconsistent with the stated rounding rule.
  **Acceptance:** use $4.82B (short post has headroom) or document
  the exception.

## Exact remaining acceptance conditions (all must hold)

1. **R10-1 real-browser visual QA** on the frozen snapshot (both
   hashes, also recorded in checklist Gate 1), desktop + ~390 px.
2. **R10-2 LinkedIn form decision** by the user, final text
   re-audited and named in the checklist; Suffolk split added if the
   short post is chosen.
3. **R10-3 status consistency**, **R10-4 guard scoping**, **R10-6
   rounding** fixed.
4. **User approval in main chat** naming each platform, plus licence
   and raw-CSV decisions and explicit acceptance of R10-5.

Until 1–2 hold: **reject**. The numbers, hashes, suite, and the new
short draft are all verified correct — what blocks is that the frozen
build has still never been seen in a real browser, and the flagship
announcement's final form is still undecided while the checklist
points at the version that cannot be posted.
