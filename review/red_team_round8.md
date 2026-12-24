# Red Team Report, Round 8 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 8. Mandate: try to reject.
**Date:** 2026-12-24. **Material:** `STATUS.md`,
`review/red_team_round7.md`, `README.md`, `content/*.md`,
`app/index.html` (text/code only), `docs/publish_checklist.md`,
`docs/methodology.md` (status lines), screenshot inventory, and
independent recomputation from `data/NRI_Table_Counties.csv`
(SHA-256 `f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`,
3,232 rows × 465 fields). I re-ran the suite myself twice
(`PYTHONDONTWRITEBYTECODE=1 python3 tests/test_atlas.py`): **45 ran, OK,
exit 0** both times. Nothing was published; no file other than this
report was edited by me.

**Snapshot warning (evidence, not excuse):** the tree was being edited
by parallel agents *during* this review. `app/index.html` changed at
least three times under me (79,084 B / SHA-256 `ea374f6b…` at start →
82,415 B → 87,890 B → 89,852 B / SHA-256 `9e6b1cd8…`, 1,677 lines, at
23:01 UTC), and `README.md`/`docs/methodology.md` were refreshed
mid-review (22:58 UTC). Line citations below are to the last-seen
state; the instability itself is objection R8-1.

## Verdict: **REJECT — do not publish yet.**

No fatal defect and **no headline-number error**: every headline
recomputes exactly from the CSV (below), R7-2 is genuinely closed
(suite 45/45, audits now in `review/`), and there is no people/women
imagery anywhere (zero `<img>` in app, drafts, README). Two majors
block publication: **(R8-1)** there is still no frozen build and still
zero real-browser visual QA — the app changed three times during this
review, so the "frozen app SHA-256 `ea374f6b…`" in `STATUS.md:4` is
already false, and the newest screenshot still predates the current
build by ~3 hours; **(R8-2)** R7-4 was declared "fixed" in
`STATUS.md:4` and `README.md:31`, but the fix only touched the static
HTML — the JavaScript that actually renders the case-study box
overwrites it with text carrying no component split or pointer, so
the flagship surface still violates the project's own
"split travels with every total" rule in its live state. Under the
standing rule, no claim passes with a major open.

**Round-7 objection disposition:**

- **R7-1 (major, real-browser QA): OPEN, worsened** → R8-1. Still no
  browser-rendered evidence; the build it must cover no longer exists
  in the form STATUS froze.
- **R7-2 (major, suite red 42/45): CLOSED, verified.** `content/`
  contains only the four drafts; audits live at
  `review/content_audit_round6.md` / `review/content_audit_round7.md`;
  my own runs: 45/45 OK, exit 0. The 45/45 claims in `README.md:31`
  and `STATUS.md:4` are now true. This also completes R6-3's
  acceptance, as `README.md:32-34` states.
- **R7-3 (minor, status-surface consistency): PARTIALLY closed.**
  README (22:58 UTC refresh) and `docs/methodology.md:537-545` now
  state R6-3/R6-4 closed and R7-1 the remaining major — consistent
  with STATUS's summary. But `docs/publish_checklist.md:28-34,53-61,
  68-71,78` still presents round 6 as the latest verdict ("STATUS.md
  (round-5 state)", "re-run by Red Team round 6", Gate 4 = "blocker
  R6-1"), and `STATUS.md:28-31` still carries the round-5 "Next
  highest-value steps" (fix inset/RESL/pre-load; verify 4 round-4
  blockers) under the current summary, while `STATUS.md:4` still
  lists R7-3 itself as remaining. → R8-3.
- **R7-4 (minor, app wording/denominators): NOT closed in the live
  render** → R8-2. The $13.7M unit is fixed (`app/index.html:382,675,
  688`: "per fatality-equivalent", no "per person" misuse remains)
  and the header stat now carries denominator + split
  (`app/index.html:276`: "across all 3,232 counties — buildings 70.4%
  + agriculture 3.1% + population-equivalence 26.5%"). The case-study
  split pointer exists only in the static placeholder
  (`app/index.html:301-304`) that `renderHeaderStats` replaces.
- **R7-5 (minor, accessibility residual + editorial choices): still
  open**, awaiting explicit user acceptance/resolution → R8-4. (The
  mid-review app edits added skip-link/ARIA/keyboard text — e.g.
  `app/index.html:256,282,316-329,343-348` — but with zero rendered
  evidence this is untested code, not closure.)

## Headline numbers: independently recomputed from the CSV, all correct

- **Suffolk (36103):** `RISK_SCORE` 97.328244… → **97.3, "Relatively
  High", #85 of 3,144 scored**; SOVI 21.628… → 21.6; RESL 94.052… →
  **94.1**. Total EAL $320,508,679 → **$321M, #68 of 3,232**
  (buildings $277.5M + population-equivalence $40.3M + agriculture
  $2.74M). Inland flood $193,341,419 → **$193M, 60.3% of total,
  #40 of 3,232**; coastal $25,320,023 → **$25.3M, EAL #4 of 588**,
  score 98.6 **#8 of 500**; combined flood $218,661,442 → **$219M,
  68.2%, #33 of 3,232**; hurricane $42,720,766 → **$42.7M, #74 of
  2,485**. EAL/capita $210 vs median $564 (563.6), #3,129 of 3,232.
- **National:** EAL $153.75B → **$154B** (B $108.22B/70.4%, PE
  $40.72B/26.5%, A $4.82B/3.1%); inland $65.27B → **$65.3B, 42.5%**;
  coastal $0.99B over 588; combined flood (all 3,232) $66.27B →
  **$66.3B, 43.1%**, split B/P/A 96.4/2.9/0.7%. Ratings 17/162/420/
  1,200/1,345 + 88 Insufficient Data; coastal "Not Applicable" 2,644;
  median county flood share 42.1% over 3,232.
- **Secondary draft claims spot-recomputed, all correct:** earthquake
  $26.5B, hurricane $14.2B, tornado $11.5B (inland exceeds the three
  combined: 65.3 > 52.2); top-100 counties 42.4% of EAL, top-10
  17.1%, 155 counties to 50%; 179 Relatively/Very High counties
  holding 165.9M people; Los Angeles 100.0, four counties ≥99.9;
  inland non-zero 3,228/3,232, 212/3,144 rated high; coastal non-zero
  492/588, top-50 share 67.8%; fatality-equivalence scenarios
  $113B/$133B/$154B/$194B with Suffolk ranks #50/#58/#68/#79 and flood
  shares 77.2%→61.2% (drafts' "#50–#79, 61.2%–77.2%" exact).

I found no arithmetic, denominator, or estimand error to reject on.
Every rank/score in the four drafts and README carries its
denominator; drafts carry line-1 DRAFT banners, historical-baseline
framing, exact FEMA attribution, and no invented URLs (only FEMA
source/localhost/CDN scripts, pinned: `app/index.html:396-402`).

## Objections

- **R8-1 (Major, = R7-1, aggravated) — No frozen build exists and
  real-browser visual QA is still zero.** Evidence: `STATUS.md:4`
  freezes the app at SHA-256 `ea374f6bea7eb6c078d6929fe89c6bc4bb4cdb
  3494b2500c7cacf003459a732e`; during this review the file passed
  through at least `407b52fb…` (82,415 B) to `9e6b1cd8106bc428690e1
  dd617d0f768306218e4775dffcf7b2112d64413a102` (89,852 B, 1,677
  lines) — the frozen hash, and every line citation made against it,
  is stale. `tests/qa_screenshots/` still contains only round-4
  (19:18 UTC) and round-5 (20:12 UTC) jsdom rasterisations; the
  current build (23:01 UTC, incl. new skip-link/ARIA/keyboard code)
  has never been seen rendered in any browser, at desktop or ~390 px.
  Inset callouts, legend, Suffolk card (74.7/94.1), search, metric
  switching, pre-load state, CDN runtime behaviour, and the new
  accessibility code are all unobserved. A green suite (45/45, my
  runs) does not render pixels, and a moving target cannot be
  certified: any QA done now is voided by the next parallel edit.
  **Acceptance:** (i) declare a freeze — record SHA-256 of
  `app/index.html` + `data/processed/counties.json` in STATUS and
  stop parallel edits to them; (ii) managed real-browser pass on
  exactly that hash — desktop + ~390 px screenshots committed under
  `tests/qa_screenshots/` showing territory inset callouts
  legible/non-overlapping, legend, Suffolk card (74.7/94.1), search,
  hazard/metric switching, pre-load disabled state, keyboard/skip-
  link behaviour; (iii) defects fixed (new hash, re-QA) or explicitly
  user-accepted; suite green on the final hash.
- **R8-2 (Major, = R7-4 residual) — "R7-4 fixed" is false for the
  rendered case-study box.** Evidence: the split pointer added for
  R7-4 sits in static HTML (`app/index.html:301-304`), but on data
  load `renderHeaderStats` overwrites `#case-study-text` wholesale
  (`app/index.html:1565-1579`) with inland-flood EAL and total EAL
  and **no component split and no pointer to one** — precisely the
  R7-4(b) defect, in the only state a visitor ever sees. `STATUS.md:4`
  ("R7-4 app wording fixed same run … case-study split pointer") and
  `README.md:31` ("R7-4 … was likewise fixed") therefore overclaim
  closure on the flagship surface — the same failure mode as R7-2's
  green-suite claim. The 45/45 suite does not catch it (no guard on
  the dynamic string), which is itself part of the defect.
  **Acceptance:** add the split or an explicit pointer to the dynamic
  string at `app/index.html:1565-1579` (not only the static
  placeholder); add a test guard asserting the dynamic case-study
  text contains the split/pointer so this cannot regress silently;
  correct the STATUS/README closure wording until both hold; verify
  the rendered box in the R8-1 browser pass.
- **R8-3 (Minor, = R7-3 residual) — Checklist and STATUS tail still
  describe earlier rounds.** `docs/publish_checklist.md:28-34` calls
  STATUS "round-5 state" and round 6 the latest verdict; Gates 2–4
  (`:53-82`) are written against round-6 objections (R6-1…R6-4) with
  no mention of R7-1/R7-2/R8-1/R8-2; `STATUS.md:28-31` retains
  round-5 next steps; `STATUS.md:4` lists R7-3 as remaining although
  README/methodology were refreshed mid-review. A publisher following
  the checklist would gate on the wrong objection set.
  **Acceptance:** one consistent post-round-8 state across STATUS,
  README, checklist, methodology (R7-2 closed, R8-1/R8-2 the open
  majors, R8-3/R8-4 minors); delete or date-stamp round-5/6 remnants;
  checklist gates renumbered to the current objections.
- **R8-4 (Minor, documented, = R7-5) — Accessibility residual and
  editorial choices unresolved.** Chart-ramp adjacent contrast and
  non-colourblind-safe standalone encoding remain documented, not
  fixed; Medium title options, GitHub name/description options, and
  conditional StoryMaps notes remain unresolved outside internal
  checklists (correctly gated). The new app accessibility code is
  unrendered (R8-1), so it cannot yet retire any part of this.
  **Acceptance:** explicit user acceptance of the residual at publish
  approval; editorial choices resolved and recorded before approval;
  R8-1 rendered evidence that legend/hatching/callouts/keyboard paths
  display and operate as documented.
- **R8-5 (Minor, new) — Draft checklists claim verification is still
  pending.** All four drafts' internal checklists still read
  "Combined-flood convention applied … (pending Red Team
  verification)" (`content/linkedin_post.md:57`,
  `content/medium_article.md:100`, `content/github_release_notes.md:
  127`, `content/storymaps_outline.md:92`) although rounds 4–8 have
  verified it repeatedly, and each still demands a "final red-team
  spot-check on the frozen final text" — which cannot be satisfied
  while R8-1's freeze does not exist. Harmless if read as history,
  misleading as a gate.
  **Acceptance:** update the four checklist lines to cite the
  verifying round, and tie the final spot-check explicitly to the
  R8-1 frozen hash.

## Clean checks (no objection)

- **Numbers/estimand:** all headlines and spot-checked secondaries
  recompute exactly (above); combined-flood convention (all 3,232,
  2,644 inland-only, 88 territory on published EAL with caution)
  applied consistently in README, drafts, app header/footer.
- **R7-2 closure:** real — audits out of `content/`, guards
  unweakened, suite 45/45 on my own runs.
- **No false publish claim / no people imagery:** DRAFT banners and
  approval gates intact; "not published, not claimed publishable" on
  README/STATUS; zero `<img>`, only navy/teal map/chart assets; app
  external references are 4 pinned jsDelivr scripts.
- **Framing:** historical-baseline-not-a-forecast, EAL-is-not-property-
  damage (header split now present, `app/index.html:276`),
  author-derived combined flood excluding hurricane-attributed
  flooding, sensitivity as interpretive robustness, exact FEMA
  attribution — consistent wherever I checked.

## Exact remaining acceptance conditions (all must hold)

1. **R8-1 freeze + real-browser visual QA** on the frozen hash
   (desktop + ~390 px) as specified; defects fixed or user-accepted.
2. **R8-2 dynamic case-study split/pointer** plus a regression guard,
   with STATUS/README closure claims corrected until verified in the
   rendered box.
3. **R8-3 status consistency** across STATUS/README/checklist/
   methodology; **R8-5 checklist verification lines** updated.
4. **User approval in main chat** naming each platform, plus licence
   and raw-data decisions and explicit acceptance of R8-4 — unchanged
   gate; nothing external before it.

Until 1–2 hold: **reject**. The numbers remain publish-grade and
R7-2 is genuinely closed. What blocks is process truth on the
flagship surface: the build will not sit still long enough to be
seen, frozen, or honestly described as fixed.
