# Decision Packet, Round 13 — U.S. Climate & Flood Risk Atlas

**Status: NOT published. Nothing approved, posted, sent, or hosted.**
Supersedes `docs/decision_packet_round12.md`. This packet only asks for
decisions; it authorises nothing by itself.

## Verified state (round 13 consistency audit)

- FEMA NRI v1.20 (Dec 2025): 3,232 records, 3,144 scored, 88 territory
  "Insufficient Data", 18 hazards. Headlines recomputed correct by Red
  Team round 13 (REJECT, 0 fatal, 2 major, 4 minor) and data audit
  round 13 (PASS, 12,905 sampled cells, 0 diffs): Suffolk risk percentile 97.3
  (#85/3,144), inland flood EAL ~$193M (#40/3,232), combined flood
  ~$219M (#33/3,232), national combined flood $66.3B = 43.1%.
- Frozen hashes re-verified in round 13 and unchanged:
  `app/index.html` SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
  `data/processed/counties.json` SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
- Test suite re-run in round 13: **45/45 OK**. Static-only
  accessibility audit PASS on declared colours (contrast AA, skip
  link, focus, ARIA) with the documented residual still open
  (R13-6) — not a real-browser pass; no rendered-layout or
  accessibility claim is made.
- LinkedIn character counts re-verified in round 13: trimmed post
  2,735 (265 chars of link headroom), short post 2,955, long draft
  10,326 (over the 3,000-char post limit; article/document form only).
- Open majors: **R13-1** real-browser QA, **R13-2** LinkedIn form.
  Open minors for explicit acceptance: R13-6/R9-5 accessibility
  residual. Manager fixes applied after Red Team round 13: stale
  round pointers in README/checklist corrected to round 13 (R13-3);
  coastal-flood denominator relabelled "500 published score values
  (436 rated + 64 No Rating placeholder zeros)" in publishable text
  (R13-4, verified from CSV); "reverses" titles softened to
  "changes sharply" (R13-5); full GAO-26-107894 disclosure (both
  findings + DHS non-concurrence) inserted into the long LinkedIn
  article, Medium, and StoryMaps Scene 8B, so the linked-article
  route is now satisfiable (long draft recounts to 10,326 chars);
  trimmed-draft internal counts corrected to 2,955/−220.
- No claim publishes while a fatal/major objection is open.

## Decisions needed, in dependency order

### 1. R13-1 (major) — Temporary QA hosting vs. accepting the residual
Options: (a) approve temporary, unlisted, QA-only hosting of the
frozen build (separable from publication, taken down after QA);
(b) provide a browser-reachable URL or desktop + ~390 px screenshots
yourself; (c) explicitly accept the jsdom/static-only residual, with
all rendered-layout claims downgraded.
**Recommendation: (a).** It is the only route that closes the last
evidence gap before employers see the app.
*Immediately after:* (a)/(b) → Tier-A desktop + ~390 px checks run on
the exact frozen hashes; any defect fix creates a new hash and re-runs
suite + Red Team spot-check. (c) → R13-1 is recorded as accepted
residual; publishing may proceed on other gates, but a layout defect
could first become visible in public.

### 2. R13-2 (major) — LinkedIn form
Options: (a) trimmed post (2,735 chars, links fit in-post, territory +
B/P/A caveats carried; no GAO flag in-post — full GAO-26-107894
treatment now in the linked long article, or add the 175-char GAO
flag in-post per `review/methodology_round13.md` §4.3, or record a
waiver) + long text as article;
(b) short post (2,955 chars, links in first comment — omits the
territory-EAL caution, flood B/P/A split, and GAO disclosure; not
recommended);
(c) long text (10,326 chars) as article/document only, no post.
**Recommendation: (a) + long article** — announcement reach plus full
methodological disclosure one click away.
*Immediately after:* chosen text is frozen, recounted with final URLs
inserted, re-audited (numbers, denominators, attribution), and the
unchosen alternatives are marked as such; checklist Gate 5/Step 4 are
rewritten to the chosen link mechanics. Nothing is pasted into
LinkedIn until Decision 6.

### 3. Accessibility residual (minor R9-5)
Options: (a) accept the documented residual and make no accessibility
claim; (b) require Tier-B rendered checks (and any ramp fix) before
publishing.
**Recommendation: (a)**, provided Decision 1(a) supplies rendered
evidence; revisit only if an "accessible/WCAG" claim is wanted.
*Immediately after:* (a) → acceptance recorded at publish approval,
no accessibility wording anywhere. (b) → Tier-B checks join the QA
pass; any code fix unfreezes the hash and re-runs the gates.

### 4. Licence
Options: (a) split — MIT for code + CC BY 4.0 for content/charts;
(b) MIT only; (c) CC BY 4.0 only; (d) no licence / all rights reserved.
FEMA source data is not relicensable either way; FEMA attribution and
non-endorsement wording apply regardless.
**Recommendation: (a)** — each licence fits its material, and CC BY
keeps the author's name attached to reused charts.
*Immediately after:* licence file(s) are prepared for the publish
commit (not created/published before Decision 6); copyright holder
name/year confirmed with you.

### 5. Raw FEMA CSV (~24 MB) in the repo?
Options: (a) link to the FEMA source page + publish the CSV SHA-256
(`f6640493…ab50`) and the processed `counties.json`; (b) commit the raw
CSV; (c) Git LFS.
**Recommendation: (a)** — full reproducibility via pinned hash and
rebuild scripts, without bloating every clone.
*Immediately after:* repo contents list is frozen accordingly; (b)/(c)
additionally require a FEMA redistribution-terms check before push.

### 6. Per-platform publish approval (last; depends on 1–5)
Approve or decline **each platform separately**: GitHub, Medium,
ArcGIS StoryMaps, LinkedIn. (X has no draft in this package and would
need its own draft + approval.) Approval must name the final text,
attachments, licence, and visibility per platform.
**Recommendation:** approve in sequence — GitHub first (canonical
source), then Medium and StoryMaps so their URLs exist, LinkedIn last
as the announcement linking to all three.
*Immediately after:* only the named platforms are published, in that
order, each verified live logged-out before the next links to it;
STATUS and the goal log are updated with the live URLs, and stopping
the hourly manager schedule is proposed. Declining any platform
leaves it unpublished with no effect on the others.
