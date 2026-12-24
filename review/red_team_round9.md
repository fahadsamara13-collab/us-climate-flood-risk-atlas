# Red Team Report, Round 9 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 9. Mandate: try to reject.
**Date:** 2026-12-24. **Material:** `STATUS.md`,
`review/red_team_round8.md`, `README.md`, `content/*.md`,
`app/index.html` (text/code only), `docs/publish_checklist.md`, and
independent recomputation from `data/NRI_Table_Counties.csv`
(SHA-256 `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`,
3,232 rows × 465 fields). I ran the suite myself
(`python3 tests/test_atlas.py`): **45 ran, OK, exit 0** (28.1 s).
Nothing was published; no file other than this report was edited by me.

**Snapshot note:** `app/index.html` was stable throughout this review
(89,949 B, SHA-256 below, mtime 2026-12-23 23:04 UTC), unlike round 8.
But `docs/publish_checklist.md` changed under me (19,370 B at first
read → 22,566 B, mtime 23:58 UTC; its §8/Step-4 wording was updated to
post-round-8 form during the review). Citations to the checklist are
to the last-seen state. The tree as a whole is still not frozen.

## Verdict: **REJECT — do not publish yet.**

No fatal defect and **no headline-number error**: every headline
recomputes exactly from the CSV (below). **R8-2 is genuinely fixed in
code** and the **frozen app hash in STATUS matches the current file**
(both verified below) — real progress. Two majors still block
publication: **(R9-1)** real-browser visual QA is still zero and the
freeze is still incomplete (no `counties.json` hash recorded, newest
screenshot predates the current build by ~4 hours); **(R9-2)** the
LinkedIn copy-ready text is 9,618 characters against a 3,000-character
platform limit — it cannot be posted as drafted, and the
shorten-vs-article/document decision is still the user's to make.
Under the standing rule, no claim passes with a major open.

**Round-8 objection disposition:**

- **R8-1 (major, freeze + real-browser QA): OPEN** → R9-1. App hash
  now matches STATUS and held still during this review, but there is
  still no browser-rendered evidence at desktop or ~390 px, and
  R8-1's acceptance (i) required recording the SHA-256 of
  `app/index.html` **and** `data/processed/counties.json` in STATUS —
  STATUS:4 records only the app hash. The current
  `counties.json` SHA-256 is
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`
  (11,378,192 B); it appears in neither STATUS nor the checklist.
- **R8-2 (major, dynamic case-study B/A/P pointer): CLOSED in code,
  verified; guard weaker than specified** → R9-4 (minor). The dynamic
  string in `renderHeaderStats` now ends with the pointer
  (`app/index.html:1580`: "(buildings/agriculture/population-equivalence
  split in the county report card below)."), matching the static
  placeholder (`app/index.html:304`); the phrase occurs exactly twice
  in the file. The test guard exists (`tests/test_atlas.py:673-677`)
  and the suite passes 45/45 on my own run. Rendered-box verification
  remains part of R9-1, as the checklist itself states
  (`docs/publish_checklist.md:38-39,109`).
- **R8-3 (minor, status consistency): PARTIALLY closed** → R9-3. The
  checklist is now post-round-8 throughout (gates renumbered to
  R8-1/R8-2/LinkedIn/R8-3/R8-4/R8-5, frozen hash quoted, §8 updated
  during this review). But `README.md` still presents round 7 as the
  latest verdict and R7-1 as "the one remaining major blocker"
  (`README.md:22-45,167-172,302-332`) with no mention of round 8,
  R8-1/R8-2, or the LinkedIn-length major; and `STATUS.md:31-34`
  still carries "Next highest-value steps (round 5)" under the
  round-8 summary. `STATUS.md:4` also claims "R7-3 status consistency
  fixed in README", which the README text does not support for the
  round-8 state.
- **R8-4 (minor, accessibility residual + editorial choices): OPEN**
  → R9-5. Unchanged; the round-8 accessibility code is still
  unrendered (R9-1), so STATUS:4's "control borders 3.5:1" etc. are
  code claims, not observed facts.
- **R8-5 (minor, draft checklists claim verification pending): OPEN,
  unchanged** → R9-6. All four drafts still read "(pending Red Team
  verification)" (`content/linkedin_post.md:57`,
  `content/medium_article.md:100`,
  `content/github_release_notes.md:127`,
  `content/storymaps_outline.md:92`).

## Headline numbers: independently recomputed from the CSV, all correct

- **Suffolk (36103):** `RISK_SCORE` 97.328244… → **97.3, "Relatively
  High", #85 of 3,144 scored**; SOVI 21.628… → 21.6; RESL 94.052… →
  **94.1**. Total EAL $320,508,679 → **$321M, #68 of 3,232**
  (buildings $277.5M + agriculture $2.74M + population-equivalence
  $40.3M = 2.9415 fatality-equivalents). Inland flood $193,341,419 →
  **$193M, 60.3% of total, #40 of 3,232**; coastal $25,320,023 →
  **$25.3M, EAL #4 of 588**, score 98.6 **#8 of 500**; combined flood
  $218,661,442 → **$219M, 68.2%, #33 of 3,232**; hurricane
  $42,720,766 → **$42.7M, #74 of 2,485**. EAL/capita $210.17 vs
  median $563.60 → $564, **#3,129 of 3,232**; population 1,524,969.
- **National:** EAL $153.75B → **$154B** (buildings $108.22B/70.4%,
  population-equivalence $40.72B/26.5%, agriculture $4.82B/3.1%);
  inland $65.27B → **$65.3B, 42.5%**; coastal $0.99B over 588
  published values; combined flood (all 3,232) $66.27B → **$66.3B,
  43.1%**, buildings share of combined 96.4%. Ratings
  17/162/420/1,200/1,345 + 88 Insufficient Data.
- **Frozen hash check:** `sha256sum app/index.html` =
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`,
  exactly the hash frozen in `STATUS.md:4` and
  `docs/publish_checklist.md:40,69`. This claim is true.
- **LinkedIn length check:** the copy-ready block in
  `content/linkedin_post.md` (between "## Post text (copy-ready)" and
  the attachments section) is **9,618 characters** including markdown
  bold markers, **9,482** with `**` stripped — either way >3.1× the
  3,000-character limit. STATUS:4 and checklist Gate 5 state this
  correctly; the draft itself carries no length warning in its
  header/checklist.

I found no arithmetic, denominator, or estimand error to reject on.
Drafts carry DRAFT banners, historical-baseline framing, exact FEMA
attribution, denominators on ranks/scores, and no invented URLs (only
the FEMA source page, localhost, and 4 pinned jsDelivr scripts in the
app). Zero `<img>` / markdown images in README, drafts, app, and
checklist — no people/women imagery anywhere.

## Objections

- **R9-1 (Major, = R8-1) — Real-browser visual QA is still zero and
  the freeze is incomplete.** Evidence: `tests/qa_screenshots/` still
  contains only round-4 (2026-12-23 19:18 UTC) and round-5 (20:12 UTC)
  jsdom rasterisations; the current build (23:04 UTC, incl. round-8
  keyboard/combobox/ARIA code and the R8-2 dynamic pointer) has never
  been seen rendered in any browser, at desktop or ~390 px. Inset
  callouts, legend, Suffolk card (74.7/94.1), search, metric switching,
  pre-load state, CDN runtime behaviour, and the accessibility code
  are all unobserved; STATUS:4's accessibility claims (e.g. "control
  borders 3.5:1") are therefore unverified. The freeze half of R8-1
  is also incomplete: STATUS:4 records only the app hash, not the
  `data/processed/counties.json` hash R8-1 acceptance (i) and
  checklist Gate 1 (`docs/publish_checklist.md:66-73`) require, and
  the checklist itself was edited during this review, so "frozen
  snapshot" does not yet describe the tree. A green suite (45/45, my
  run) does not render pixels.
  **Acceptance:** (i) record SHA-256 of `app/index.html` **and**
  `data/processed/counties.json` in STATUS and stop parallel edits to
  the publish surfaces; (ii) managed real-browser pass on exactly
  that snapshot (needs a browser-reachable URL / user-approved
  hosting) — desktop + ~390 px screenshots committed under
  `tests/qa_screenshots/` showing territory inset callouts
  legible/non-overlapping, legend, Suffolk card (74.7/94.1), search,
  hazard/metric switching, pre-load disabled state, the rendered
  case-study split pointer (R8-2 verification), and keyboard/skip-link
  behaviour; (iii) defects fixed (new hash, re-QA) or explicitly
  user-accepted; suite green on the final hash.
- **R9-2 (Major, LinkedIn length) — The flagship announcement cannot
  be posted as drafted.** Evidence: copy-ready text is 9,618
  characters (9,482 stripped of markdown) vs. the 3,000-character
  LinkedIn post limit — an overage of ~6,500 characters, not a trim.
  `content/linkedin_post.md` still labels it "Post text (copy-ready)"
  with no length warning; STATUS:4 and checklist Gate 5
  (`docs/publish_checklist.md:115-122`) correctly flag it as needing
  a user decision (shorten vs. article/document), but that decision
  has not been made, and whichever form is chosen changes the text
  every other gate audited (numbers, denominators, attribution must
  be re-audited on the final form). Publishing the other three
  surfaces first and improvising LinkedIn last is exactly how the
  audited caveats get cut.
  **Acceptance:** user chooses shorten-to-≤3,000 vs. article/document;
  the final LinkedIn text is produced, character-counted, and
  re-audited (numbers/denominators/split/attribution/historical-
  baseline framing) with Gates 2–3 re-run on it; the draft header
  stops calling the 9,618-character version "copy-ready" for a post.
- **R9-3 (Minor, = R8-3 residual) — README and STATUS tail still
  describe earlier rounds.** `README.md:22-45` calls round 7 the
  latest verdict and R7-1 the one remaining major, `README.md:167-172`
  and `:302-332` repeat the round-7 state, and none mentions round 8,
  the R8-2 fix, or the LinkedIn major — while STATUS:4 claims R7-3 was
  "fixed in README". `STATUS.md:31-34` retains round-5 next steps.
  The checklist is now consistent; README is the surface a GitHub
  visitor actually reads, so it is the worst one to leave stale.
  **Acceptance:** one consistent post-round-9 state across STATUS,
  README, checklist, methodology (R8-2 closed in code, R9-1/R9-2 the
  open majors, R9-3–R9-6 minors); delete or date-stamp the round-5/7
  remnants; correct the STATUS:4 R7-3 claim.
- **R9-4 (Minor, new) — The R8-2 test guard does not assert what
  R8-2 required.** `tests/test_atlas.py:673-677` asserts only that the
  pointer phrase occurs ≥2 times *anywhere* in `app/index.html`. A
  second static copy or an HTML comment would satisfy it while the
  dynamic string regressed — the exact failure mode R8-2 was raised
  for. The fix itself is present and correct today
  (`app/index.html:1580`), so this is a guard-strength defect, not a
  live-text defect.
  **Acceptance:** scope the guard to the `renderHeaderStats`
  case-study assignment (e.g. assert the phrase occurs within that
  function's `case-study-text` string), so removing it from the
  dynamic text alone turns the suite red.
- **R9-5 (Minor, documented, = R8-4) — Accessibility residual and
  editorial choices unresolved.** Chart-ramp adjacent contrast and
  non-colourblind-safe standalone encoding remain documented, not
  fixed; Medium title / GitHub name-description options remain
  unresolved outside internal checklists (correctly gated); the
  round-8 app accessibility code is unrendered (R9-1).
  **Acceptance:** explicit user acceptance of the residual at publish
  approval; editorial choices resolved and recorded before approval;
  R9-1 rendered evidence that legend/hatching/callouts/keyboard paths
  display and operate as documented.
- **R9-6 (Minor, = R8-5) — Draft checklists still claim verification
  is pending.** All four drafts' internal checklists still read
  "Combined-flood convention applied … (pending Red Team
  verification)" (`content/linkedin_post.md:57`,
  `content/medium_article.md:100`,
  `content/github_release_notes.md:127`,
  `content/storymaps_outline.md:92`) although rounds 4–9 have
  verified it repeatedly, and each still demands a "final red-team
  spot-check on the frozen final text" untied to any recorded hash.
  **Acceptance:** update the four lines to cite the verifying round,
  and tie the final spot-check explicitly to the R9-1 frozen hashes.

## Clean checks (no objection)

- **Numbers/estimand:** all headlines recompute exactly (above);
  combined-flood convention (all 3,232, 2,644 inland-only, 88
  territory on published EAL with caution) applied consistently.
- **R8-2 closure in code:** dynamic pointer present
  (`app/index.html:1580`), static pointer present (`:304`), guard
  present, suite 45/45 on my own run.
- **Frozen app hash:** STATUS/checklist hash matches the current
  file byte-for-byte (SHA-256 above); app unchanged during review.
- **No false publish claim / no people imagery:** DRAFT banners and
  approval gates intact; "not published" on README/STATUS/checklist;
  zero `<img>`, only navy/teal map/chart assets; app external
  references are 4 pinned jsDelivr scripts.
- **Framing:** historical-baseline-not-a-forecast, EAL-is-not-property-
  damage (header split `app/index.html:276`), author-derived combined
  flood excluding hurricane-attributed flooding, sensitivity as
  interpretive robustness, exact FEMA attribution — consistent
  wherever I checked.

## Exact remaining acceptance conditions (all must hold)

1. **R9-1 complete freeze (app + counties.json hashes in STATUS) +
   real-browser visual QA** on that snapshot (desktop + ~390 px) as
   specified; defects fixed or user-accepted.
2. **R9-2 LinkedIn form decision** by the user, final text produced,
   character-counted, and re-audited before approval.
3. **R9-3 status consistency** (README above all), **R9-4 guard
   scoping**, **R9-6 checklist verification lines** updated.
4. **User approval in main chat** naming each platform, plus licence
   and raw-data decisions and explicit acceptance of R9-5 — unchanged
   gate; nothing external before it.

Until 1–2 hold: **reject**. The numbers remain publish-grade, R8-2 is
fixed in code, and the frozen app hash is finally true. What blocks
is that the flagship build has still never been seen rendered, the
freeze still does not cover the data file it renders, and the
flagship announcement still does not fit the platform it announces on.
