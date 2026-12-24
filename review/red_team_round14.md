# Red Team Report, Round 14 — U.S. Climate & Flood Risk Atlas

**Reviewer:** Independent Red Team agent, round 14. Mandate: try to reject.
**Date:** 2026-12-24. **Snapshot audited:** files as they stood during this
run (parallel round-14 edits were landing while I audited; line numbers
below are from the final state I checked, ~04:18 UTC). **Material:**
`STATUS.md`, `README.md`, `review/red_team_round13.md`,
`docs/decision_packet_round13.md`, `docs/decision_packet_round14.md`,
`docs/publish_checklist.md`, `docs/publish_approval.md`, `content/*.md`,
plus independent recomputation from `data/NRI_Table_Counties.csv`
(Python 3 stdlib `csv`; rank = 1 + counties with a strictly greater
value), programmatic character counts, hash verification, and my own
test-suite run. Nothing was published; no file other than this report
was edited by me. Maps/data only; no people/feminine imagery was found
in any surface checked (all nine `assets/charts/*.png` are maps/charts;
every draft carries the maps-only visual rule).

**Binding owner decisions applied (2026-12-24):** (1) short LinkedIn
post approved — best short version within 3,000 chars, on the trimmed
2,735-char basis, which round-13 evidence showed dominates the
2,955-char short post; (2) jsdom/static-only QA accepted **without**
temporary hosting. I do not ask for hosting again. R13-1 is an
**owner-accepted residual**, never "closed by evidence". The only
remaining owner decisions in my mandate are: accessibility residuals,
licence, raw-CSV inclusion, and per-platform publish approval.

## Verdict: **REJECT — do not publish yet. 0 fatal, 2 major, 4 minor.**

The numbers are still impeccable and both owner decisions are now
executable in substance: a GAO-flagged short post fits the limit, and
the UI-claim downgrades are written. Publication is nevertheless
blocked by two majors that are about *which truth the package tells*,
not about arithmetic:

- **R14-1:** the tree currently contains **two contradictory governance
  tracks** — one saying four owner decisions remain and nothing is
  approved, the other saying the owner approved publishing everywhere,
  chose the licence, excluded the raw CSV, and accepted the
  accessibility residual — and **two different "final" LinkedIn texts**.
  An operator cannot tell which track is authoritative, and publishing
  on the second track without verifying it against the main-chat record
  would risk publishing beyond the owner's actual approval.
- **R14-2:** the test suite is **red (44/45)** on my own run, while
  README, checklist, and decision packet still claim 45/45.

With owner decisions (1)–(2) applied, there is **no remaining fatal or
major objection in the data, the disclosure design, or the claim
wording** beyond R14-1/R14-2 (both manager-fixable without new owner
input, except verifying the approval record) and the four pending
owner decisions. Fix R14-1/R14-2, sweep the minors, obtain the four
decisions (or verify from the main chat that they were already given),
and this project is publishable.

## Headline numbers: independently recomputed from the CSV, all correct

CSV: 3,232 rows × 465 fields, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`
(matches README). Ratings: 17 Very High / 162 Relatively High / 420
Relatively Moderate / 1,200 Relatively Low / 1,345 Very Low + 88
Insufficient Data; 3,144 scored.

- **Suffolk (36103):** RISK_SCORE 97.328 → **97.3, "Relatively High",
  #85 of 3,144**; total EAL $320,508,679 → **~$321M, #68 of 3,232**;
  inland flood $193,341,419 → **$193M, #40 of 3,232** (60.3% of total);
  coastal $25,320,023 → $25.3M, EAL #4 of 588, score 98.6 #8 of the 500
  published score values; combined $218,661,442 → **$219M, 68.2%,
  #33 of 3,232**. Per resident $210.17 → **$210, #3,129 of 3,232**, vs
  median $563.60 → **$564 (n=3,232)**. SOVI 21.6, RESL 94.1. All as
  claimed in every draft checked.
- **National:** EAL $153.75B → **$154B**; inland flood $65.27B →
  **$65.3B, 42.5%** (n=3,232); coastal $0.993B → $0.99B over 588
  published values; combined flood (all 3,232) $66.27B → **$66.3B,
  43.1%**. All as claimed.
- **Coastal denominator (recomputed):** 500 non-blank `CFLD_RISKS`
  values = **436 rated + 64 "No Rating" counties with placeholder score
  exactly 0.0**; 588 non-blank `CFLD_EALT` = 500 + 88 territory
  "Insufficient Data". Suffolk's #8/#4 ranks are unaffected.
- **Frozen hashes verified:** `app/index.html` SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
  `data/processed/counties.json` SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
- **Character counts (programmatic, exact text between markers):**
  trimmed base **2,735**; superseded short **2,955**; long draft
  **10,326** (body under heading to `---`, stripped); **two** new
  finals: `content/linkedin_post_final.md` **2,685** and
  `content/linkedin_post_final_round14.md` **2,949** — both contain the
  GAO-26-107894 flag in-post and both are ≤3,000 (see R14-1 on there
  being two). X draft 252 chars with `[LINK]` literal, as claimed.
- **Suite: 44/45, exit code 1 on my run** — see R14-2. (Round 13's
  45/45 no longer holds on the current tree.)

## Round-13 objection disposition (verified by me)

- **R13-1 (major, real-browser QA): OWNER-ACCEPTED RESIDUAL** per owner
  decision (2). Correctly recorded as accepted-not-closed in
  `docs/decision_packet_round14.md` ("Decided 2"), `docs/publish_approval.md`,
  `README.md:27-33`, and `docs/publish_checklist.md` Gate list. No
  hosting is requested anywhere current (stale exceptions: R14-4).
  Claim downgrades are present and adequate (see "UI claims" below).
- **R13-2 (major, LinkedIn form): DECIDED** per owner decision (1) —
  short form on the trimmed basis. But execution produced two competing
  finals (R14-1), so the *form* is closed while the *canonical text* is
  not.
- **R13-3 (minor, round pointers): MOSTLY closed**, residuals in R14-4.
- **R13-4 (minor, coastal denominator): MOSTLY closed** in publishable
  drafts; residuals in `analysis/` and a few bare "n=500" phrasings
  (R14-3). The relabel itself broke the suite (R14-2).
- **R13-5 (minor, "reverses" titles): CLOSED.** No "reverses/reversal"
  wording remains in `content/`, README, or checklist (only
  "reversible" in the rollback plan).
- **R13-6 (minor, accessibility PASS shorthand):** downgraded wording
  is now in place ("static accessibility audit", "no WCAG conformance
  is claimed", "not colourblind-safe as a standalone encoding"); the
  residual itself remains an owner decision in my mandate — although
  one track claims it already accepted (R14-1).

## GAO-26-107894 disclosure completeness (short vs. linked long form)

- **Short post:** both candidate finals now carry the compressed
  Class-2 flag in-post (both findings named: sensitivity analyses not
  consistently used/published; application guidance not explained;
  "treat ranks as screening, not decisions"). This satisfies the
  round-13 methodology §4.2–4.3 standard without cutting any Class-1
  qualifier: territory caution, flood B/P/A split, denominators,
  percentile≠probability, baseline framing, and exact FEMA attribution
  are all still in-post in both finals. No waiver is needed. The
  2,685-char final leaves 315 chars for links; the 2,949-char final
  leaves 51 and puts all links in the first comment with a full
  disclosure paragraph there. Either mechanics is defensible; having
  both is not (R14-1).
- **Linked long forms:** the full disclosure (both findings + DHS
  non-concurrence + atlas response + limits) is present in the long
  LinkedIn text (`content/linkedin_post.md:30`), Medium
  (`content/medium_article.md:68`), and StoryMaps Scene 8B
  (`content/storymaps_outline.md:71`). R13-2's "pointer to a caveat
  that does not exist" defect is closed for those routes.
- **Gap:** GitHub release notes cite GAO-26-107894 by number only
  (`content/github_release_notes.md:73`, no findings, no DHS
  non-concurrence) and the README mentions it only as "flag in-post"
  (`README.md:26`). If GitHub is the first/canonical landing surface,
  its long-form disclosure is incomplete (R14-5, minor).

## UI / rendered-layout / accessibility claims vs. no real browser

No overclaim found in publishable text. Grep of README, `content/*.md`,
checklist, and approval record for responsive / mobile-friendly /
WCAG-compliant / accessible / colourblind-safe / browser-tested /
visually verified returns only negations and downgrades ("not
colourblind-safe as a standalone encoding", "no WCAG conformance is
claimed", "real-browser visual QA is still pending, layout on some
screens may be imperfect", beta wording for the app). The retained word
"interactive" (in the 2,949-char final and README) is justified at DOM
level by the jsdom evidence and claims nothing about rendered layout;
the 2,685-char final drops it, which is the more conservative choice
and one more reason to pick one canonical text deliberately. Internal
code comments in `app/index.html` citing computed WCAG AA contrast
ratios are scoped computations, not conformance claims. Attachment
"legible at mobile size" checklist items are operator checks at
publish time, not claims about the app. **This area passes** under the
owner-accepted residual, provided the downgraded wording survives
unchanged onto every published surface.

## Objections

- **R14-1 (Major, new) — Two contradictory governance tracks and two
  "final" LinkedIn texts; approval state is unverifiable from the
  tree.** Evidence: Track A — `docs/decision_packet_round14.md`
  ("Nothing approved, posted, sent, or hosted"; four decisions remain:
  accessibility, licence, raw CSV, per-platform approval; X not in the
  package) and `content/linkedin_post_final_round14.md` (2,949 chars,
  "awaiting per-platform publish approval", links in first comment).
  Track B — `docs/publish_approval.md`, `STATUS.md:4-22`,
  `README.md:20-40`, `docs/publish_checklist.md:3-60` (all: owner
  approved publishing on GitHub/Medium/StoryMaps/LinkedIn/X, licence
  split chosen, raw CSV excluded, accessibility residual accepted),
  `content/linkedin_post_final.md` (2,685 chars, "APPROVED FOR
  PUBLISHING", links in-post if they fit), `content/x_post.md`
  ("APPROVED FOR PUBLISHING IF ACCOUNT ALLOWS"), plus `LICENSE`,
  `LICENSE-CONTENT.md`, `.gitignore` already created. Track B exceeds
  the mandate given to this review, under which those four decisions
  are still the owner's to make; I cannot verify Track B's approval
  record from the files, and neither can the next operator. The two
  finals also differ materially (length, link mechanics, "interactive",
  café/EV context). **Acceptance:** the manager verifies against the
  main-chat record which track is true and deletes/retracts the other
  everywhere (STATUS, README, checklist, packet, content headers);
  exactly one canonical final LinkedIn text is named in every surface;
  if Track B is genuine, the approval record quotes/dates the owner's
  words per platform; if it is not, every "approved/decided" claim is
  reverted to the four-decision state before anything is published.
  No external publishing on Track B until this is resolved.
- **R14-2 (Major, new) — Test suite is red (44/45) while surfaces claim
  45/45.** Evidence: my run of `python3 tests/test_atlas.py` exits 1;
  `test_no_placeholders_in_content_publishable_text` fails on 20 lines
  because the guard bans the word "placeholder" and the round-13/14
  coastal relabel ("64 No Rating placeholder zeros", now in
  `content/github_release_notes.md:70,115`, `content/linkedin_post.md:20,26`,
  Medium, StoryMaps) plus the new final's first-comment link slots
  (`content/linkedin_post_final_round14.md:94-96`) trip it. Meanwhile
  `README.md`, `docs/publish_checklist.md`, and
  `docs/decision_packet_round14.md` claim "45/45". A red suite with a
  green claim is exactly the evidence–claim mismatch this project
  exists to avoid. **Acceptance:** suite green on the frozen tree by a
  legitimate fix — narrow the guard to real placeholder syntax
  (`[LINK-…]`, `[slot`, "to be added") with an explicit exemption for
  the term "placeholder zeros" and for clearly-marked internal
  first-comment/checklist sections, keeping a test that would still
  catch an unmarked placeholder in publishable text; or reword to
  "No Rating zero values" project-wide. Do not weaken the guard into
  uselessness, and correct every "45/45" claim to the verified count.
- **R14-3 (Minor, = R13-4 residual) — Coastal denominator relabel is
  not yet project-wide.** Publishable drafts are correct ("500
  published score values (436 rated + 64 No Rating placeholder
  zeros)"), but `analysis/` — which ships in the repo — still says
  "500 scored" (`analysis/national_findings.md:17,22,102`,
  `analysis/eal_decomposition.md:67`,
  `analysis/normalization_findings.md:80,291`,
  `analysis/sensitivity_findings.md:73,167,309,340`,
  `analysis/suffolk_case_study.md:63,66`), and bare/ambiguous forms
  remain in publishable text (`README.md:47,264` "coastal flooding
  n=500"; `content/github_release_notes.md:69,115` "risk scores for
  500"; `content/medium_article.md:58,72,86` "500 counties with
  scores / with coastal risk scores"; `content/storymaps_outline.md:61`
  "#8 of 500 published score values" without the parenthetical).
  Numbers and ranks are unaffected; denominator honesty is the claim.
  **Acceptance:** sweep `analysis/` (regenerate from generators where
  applicable) and add the parenthetical or "published score values"
  wording at first use on each publishable surface; retract any
  "project-wide" claim until the grep is clean.
- **R14-4 (Minor, = R13-3 residual) — Stale pointers that re-ask
  decided questions.** Exact locations the manager must remove or
  mark superseded: `STATUS.md:50-51` ("Next highest-value steps (round
  13)… QA hosting/URL… LinkedIn form" — current-facing, contradicts
  both owner decisions); `content/linkedin_post.md:11` ("pending owner
  choice R13-2"); `content/linkedin_post_short.md:41` ("User decision
  still required: choose this short post vs. the long version");
  `content/linkedin_post_trimmed_round12.md:44` ("needs hosting
  decision, R11-1") and `:49` ("choose this trimmed post vs. the
  2,955-char short post…"); `docs/decision_packet_round13.md:44-67`
  (hosting/LinkedIn options — superseded by the round-14 packet, but
  the file itself does not say so). Historical round sections in
  STATUS are fine if the current-state header and next-steps are
  unambiguous. **Acceptance:** one consistent current state; decided
  questions appear only as decided; superseded files carry a
  superseded banner.
- **R14-5 (Minor, new) — GAO disclosure incomplete on the GitHub
  surface.** `content/github_release_notes.md:73` cites the report
  number without either finding or DHS non-concurrence; README has no
  GAO treatment at all. **Acceptance:** insert the same full disclosure
  paragraph used in Medium/long-LinkedIn into the release notes (and a
  short form in README's limitations), or explicitly record that
  GitHub is not a disclosure surface and the post's links point only
  to surfaces that carry it.
- **R14-6 (Minor, new) — X draft is outside the audited package.**
  `content/x_post.md` (252 chars) says Suffolk "ranks near the bottom"
  with no denominator, no EAL split, no FEMA attribution, and it is
  absent from the round-14 decision packet ("X is not in this
  package"). If Track B stands, X would publish the thinnest claim in
  the project. **Acceptance:** either remove X from the package until
  it has its own audited draft + approval, or give it denominators
  (#3,129 of 3,232 per resident), attribution via linked surface, and
  a per-platform decision like the others.

## Exact remaining gates (all must hold before publishing)

1. **R14-1 resolved:** one governance track, verified against the
   main-chat record; one canonical final LinkedIn text named
   everywhere; no publishing on an unverified approval record.
2. **R14-2 resolved:** suite green on the frozen tree; every test-count
   claim matches the verified run.
3. **R14-3/R14-4/R14-5/R14-6** fixed or explicitly accepted and
   recorded (coastal sweep, stale-pointer sweep, GitHub GAO paragraph,
   X in-or-out).
4. **The four owner decisions** — accessibility residuals, licence,
   raw-CSV inclusion, per-platform publish approval naming final text,
   attachments, licence, and visibility per platform — **unless** gate
   1 verifies from the main chat that they were already given, in
   which case the record must say so with dates.
5. At publish time only: live URLs inserted (in-post recount ≤3,000 or
   first comment, per the canonical mechanics), attachments with alt
   text in the drafted order, downgraded UI wording unchanged, each
   platform verified live logged-out before the next links to it.

Until gates 1–2 hold: **reject**. What genuinely closed since round
13: the LinkedIn form is decided and a GAO-flagged short post fits the
limit with every Class-1 caveat intact (twice over); the full GAO
disclosure now exists in the long LinkedIn, Medium, and StoryMaps
texts; R13-1 is correctly recorded as an owner-accepted residual with
adequate claim downgrades and no hosting re-request in current
surfaces; "reverses" wording is gone; every headline number, both
frozen hashes, and all character counts recompute exactly; no UI,
accessibility, or imagery overclaim was found. What did not close: the
package currently tells two different stories about whether the owner
has approved publishing, offers two different "final" posts, and
claims a green suite that is red — three self-inflicted wounds on a
project whose entire value proposition is that its claims match its
evidence. All three are fixable in one manager pass without new owner
input beyond verifying the approval record.

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not
endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data
or analyses derived from these data after the data have been retrieved
from the Agency's website(s).*
