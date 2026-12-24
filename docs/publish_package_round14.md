# Final Publish Package, Round 14 — U.S. Climate & Flood Risk Atlas

> **STATUS: NOTHING IS PUBLISHED. PREPARATION ONLY.**
> No repository, post, article, or story has been created or published
> from this package, and nothing here authorises publishing, messaging,
> or spending. Publishing may begin only after the four remaining owner
> decisions in `docs/decision_packet_round14.md` are made and the owner
> gives explicit per-platform approval in the main chat naming the final
> text, attachments, licence, and visibility for each platform.
>
> Visual rule for every surface: dark navy/teal maps and data graphics
> only. No images of people, no feminine imagery, no stock photography.
> Language: English. Framing that must survive onto every surface:
> FEMA National Risk Index v1.20 (December 2025) is a historical
> baseline, **not a climate forecast**; denominators on every
> rank/score; buildings / population-equivalence / agriculture split on
> every EAL total; exact FEMA attribution / non-endorsement wording as
> drafted. No FEMA/DHS logos or seals.

This package consolidates `docs/publish_checklist.md` (gated sequence,
attachment matrix, licence options, rollback plan) and
`docs/decision_packet_round13.md`, updated for the two owner decisions
of 2026-12-24 below. Where this package and the round-13 documents
differ on those two points, this package governs; the checklist's
mechanics otherwise stand.

## 1. Owner decisions of 2026-12-24 (decided — do not re-ask)

1. **Short LinkedIn post approved.** The LinkedIn announcement is the
   best short post within the 3,000-character limit, built on the
   trimmed-draft basis (`content/linkedin_post_trimmed_round12.md`,
   2,735 characters, with link headroom). The final text is being
   prepared separately as `content/linkedin_post_final_round14.md`;
   that file, once re-audited and recounted with live URLs inserted
   (§5), is the only LinkedIn post text to use. The 10,326-character
   long draft (`content/linkedin_post.md`) is not a post; it may serve
   only as the linked long-form article/document carrying the full
   GAO-26-107894 disclosure, if the owner approves that surface. The
   2,955-character `content/linkedin_post_short.md` is superseded and
   must not be used (it omits the territory-EAL caution, the flood
   buildings/population-equivalence/agriculture split, and the GAO
   disclosure).
2. **jsdom/static-only QA accepted; no temporary hosting.** The owner
   has accepted the jsdom/static QA evidence (rounds 9–10 jsdom PASS
   on the frozen build: 3,232 paths, 0 console errors, dynamic Suffolk
   buildings/agriculture/population-equivalence pointer confirmed,
   RESL 94.1, search/switching/accessibility DOM checks pass; round-13
   static-only PASS; suite 45/45) **without** any temporary hosting or
   browser-reachable URL for visual QA. **Do not request hosting or a
   QA URL again.** Objection R13-1 is therefore closed as an
   **owner-accepted residual**, not as verified: the frozen build has
   not been seen rendered in a real browser, and all UI claims are
   downgraded accordingly (§2). This acceptance is separable from
   publication approval and does not itself approve any platform.

## 2. Downgraded UI claims (consequence of decision 2)

Because no real-browser render has been checked, no publishable surface
may claim or imply rendered-layout verification. Specifically:

- Do not claim the app is "tested in browsers", "mobile-friendly",
  "responsive-verified", "pixel-checked", or equivalent. The strongest
  permitted wording is that the app was checked with automated
  DOM-level tests (jsdom) and static analysis on the frozen build.
- Do not claim accessibility conformance (no "accessible", "WCAG",
  "screen-reader tested" wording) — see remaining decision (a).
- Territory inset callouts/labels (PR/VI/GU/MP/AS), legend, Suffolk
  card, search, hazard/metric switching, pre-load disabled state, and
  the rendered case-study split are DOM-verified only; if a layout
  defect exists, it may first become visible in public. The rollback /
  correction plan (§8) is the mitigation, and the first live check
  after any approved GitHub publication (§7) is the first real-browser
  look — defects found then are fixed by correction commit, not
  silently.
- Chart PNGs are static files and are unaffected by this downgrade.

## 3. Frozen snapshot

Frozen SHA-256 hashes (unchanged since round 11, re-verified round 13;
recorded in `STATUS.md`):

- `app/index.html` —
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`
- `data/processed/counties.json` —
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`

Verified state carried into this package: FEMA NRI v1.20, 3,232 county
records, 3,144 scored, 88 Insufficient Data, 18 hazards; Red Team
round 13 REJECT with 0 fatal defects and all headline numbers
recomputed correct; data audit round 13 PASS (12,905 sampled
`counties.json` cells, 0 diffs); test suite 45/45. Any edit to a
number, claim, caption, chart footer, or app code unfreezes the
snapshot (new hash) and reopens the affected checks before publishing;
the final LinkedIn text (§1.1) must pass its own re-audit and recount
on the same basis. No claim passes to publication with a fatal or
major objection open, other than R13-1 as owner-accepted residual
under §1.2 and R13-2 as satisfied by owner decision under §1.1.

## 4. Package manifest — exact files per platform

Copy publishable text from these files at publish time; do not rewrite
in platform editors. Strip draft banners and internal checklists from
every draft before use. Internal evidence (`review/`, `tests/`,
`experiments/`, QA screenshots, audit files) is never a publish
attachment.

### 4.1 GitHub (canonical source; account `fahadsamara13-collab`)

- Text: root `README.md` (status section updated to the published
  state only as part of the approved publish commit, never before);
  repo name, description, topics, and v1.0.0 release notes from
  `content/github_release_notes.md` (draft recommendation:
  `us-climate-flood-risk-atlas`, description Option A — final choice
  is part of the per-platform approval form).
- Code/app: `app/index.html` (frozen hash, §3) and the project scripts
  as listed in the release notes.
- Data: `data/processed/counties.json` (frozen hash, §3); raw
  `data/NRI_Table_Counties.csv` (~24 MB) only per remaining
  decision (c).
- Licence file(s): created only after remaining decision (b), exactly
  as chosen there.
- Images, in order: (1) `assets/charts/national_risk_percentile_map.png`
  — README hero and social-preview image; (2) the remaining chart PNGs
  in `assets/charts/` in the charts folder (see §4.5), with
  `national_flood_eal_map.png` as alternative hero only, never both
  heroes. `top_counties_eal.png` is never presented alone without a
  normalised counterpart and EAL split.

### 4.2 Medium (account `@ranahaddad2000`)

- Text: `content/medium_article.md` — owner-chosen title (4 options in
  draft), subtitle, tags as drafted (no "Climate Change" tag;
  historical-baseline framing), full body including the GAO-26-107894
  disclosure inserted round 13.
- Images at the five marked slots, in draft order, with drafted
  captions: Slot 1 `national_risk_percentile_map.png` (also preview
  image); Slot 2 `national_eal_by_hazard.png`; Slot 3a
  `norm_concentration_curve.png`; Slot 3b `norm_rank_shift.png`;
  Slot 4 `suffolk_hazard_profile.png`; Slot 5
  `national_flood_eal_map.png`. `sensitivity_rank_scatter.png` only if
  the owner approves adding beyond the drafted slots.
  `risk_rating_distribution.png` and `top_counties_eal.png` are not in
  the draft — do not add without approval.
- Links: `{{GITHUB_REPO_URL}}` inserted where the draft references the
  repository (§5); StoryMaps/LinkedIn links back-filled later only
  with owner approval (§6, Step 5).

### 4.3 ArcGIS StoryMaps (account `rana.haddad.gis`)

- Text/structure: `content/storymaps_outline.md`, Scenes 0–11
  including 8B (sensitivity, with GAO-26-107894 disclosure), scene
  text verbatim; Scene 10 (methods/uncertainty) is not optional or
  truncatable; credits and FEMA attribution exactly as drafted in
  Scene 11.
- Images, in scene order: Scene 0 cover
  `national_risk_percentile_map.png` (repeated Scene 2 and Scene 11);
  Scene 1 sidecar `national_eal_by_hazard.png`; Scene 3/4
  `national_flood_eal_map.png` layer or cover alternative; Scene 5
  `norm_concentration_curve.png` and `norm_rank_shift.png`; Scene 7
  sidecar `suffolk_hazard_profile.png`; Scene 8B
  `sensitivity_rank_scatter.png`. No people imagery anywhere, including
  dividers. `risk_rating_distribution.png` and `top_counties_eal.png`
  are not in the outline — do not add without approval.
- Links: Scene 9 uses `{{GITHUB_REPO_URL}}` (§5). No atlas app URL is
  invented; the app is linked via the repository unless separately
  hosted under a future, explicit owner decision (none is requested
  here).
- County-layer hosting approach (hosted feature layer vs. embedded
  atlas) is confirmed within public-account limits at build time, per
  the outline's open item; popups must show denominators and EAL
  splits, never a bare dollar total.

### 4.4 LinkedIn (account Rana Haddad)

- Text: `content/linkedin_post_final_round14.md` only (short post,
  ≤3,000 characters including inserted live URLs, §5; trimmed-draft
  basis per §1.1), plus the drafted first comment carrying the
  data-source citation and exact FEMA attribution/non-endorsement
  wording. The long draft is article/document form only, if separately
  approved; it is never pasted as a post.
- Attachments, in order: (1) `national_risk_percentile_map.png`
  (hero, with drafted alt text); (2) `national_eal_by_hazard.png`;
  (3) `suffolk_hazard_profile.png`; (4a)
  `norm_concentration_curve.png`; (4b) `norm_rank_shift.png` —
  equivalent alt text on every attachment.
  `national_flood_eal_map.png` is an alternative hero only (not both
  heroes); `sensitivity_rank_scatter.png`,
  `risk_rating_distribution.png`, and `top_counties_eal.png` are not
  attached.

### 4.5 All chart PNGs

Nine publication PNGs in `assets/charts/` (navy/teal, maps/data only):
`national_risk_percentile_map.png`, `national_eal_by_hazard.png`,
`national_flood_eal_map.png`, `norm_concentration_curve.png`,
`norm_rank_shift.png`, `suffolk_hazard_profile.png`,
`sensitivity_rank_scatter.png`, `risk_rating_distribution.png`,
`top_counties_eal.png`. Attach only versions whose footers carry
denominators, the historical-baseline note, and exact FEMA
attribution; hazard/Suffolk charts only in versions showing the EAL
component split and never labelling Not Applicable / Insufficient Data
as $0.

### 4.6 X

No X draft exists in this package. X is **not** covered by any approval
of the four platforms above; it needs its own draft, its own
re-audit/recount, and its own explicit owner approval before anything
is posted there.

## 5. Link placeholders and the recount rule

No URL below exists yet. None may be guessed, pre-filled, or shared
before the corresponding step in §6 is live and verified logged-out.
Placeholders live only in internal documents; no placeholder brackets
may remain in any publishable text.

| Placeholder | Filled at | Value |
|---|---|---|
| `{{GITHUB_REPO_URL}}` | §6 Step 1 | — pending — |
| `{{GITHUB_RELEASE_URL}}` | §6 Step 1 | — pending — |
| `{{MEDIUM_ARTICLE_URL}}` | §6 Step 2 | — pending — |
| `{{STORYMAPS_URL}}` | §6 Step 3 | — pending — |
| `{{LINKEDIN_POST_URL}}` | §6 Step 4 | — pending — |

Mechanics: each placeholder is replaced exactly once, at its step,
with the verified live URL of that step, in every later surface that
references it (Medium ← GitHub; StoryMaps ← GitHub; LinkedIn ← GitHub,
Medium, StoryMaps). A surface is never published pointing at a URL
that has not been opened and verified live. If a platform is declined
or fails verification, its placeholder is removed from later surfaces
(not left dangling), and the dependent text is re-audited before use.

**Recount rule (LinkedIn):** the final post text is counted
character-by-character **after** the three live URLs are inserted,
including line breaks as pasted. The count must be ≤3,000. If it
exceeds 3,000, trim the post text (never the attribution,
non-endorsement, denominator, or EAL-split wording) and recount; the
trimmed text is re-audited (numbers, denominators, attribution)
before posting. The same insert-then-verify rule applies to any
character-limited field on other platforms. Record the final count
with the published URL in `STATUS.md` bookkeeping after publishing.

## 6. Publish sequence (only after §7 gates pass)

Order rationale: GitHub first as the canonical, reproducible source
every other surface links to; Medium and StoryMaps next so their URLs
exist; LinkedIn last as the announcement linking to all three finished
pieces. Only platforms the owner approved are published, in this order;
declining one leaves it unpublished with no effect on the others
(except placeholder removal per §5).

- **Step 1 — GitHub repository + v1.0.0 release.** Create the public
  repo under `fahadsamara13-collab` with the approved name,
  description, and topics (§4.1); push the frozen snapshot with the
  licence file(s) from decision (b) and the raw-data treatment from
  decision (c); README hero and social preview as in §4.1; create
  release `v1.0.0` from the release notes (banner/internal checklist
  stripped). Verify live (§7); record `{{GITHUB_REPO_URL}}` and
  `{{GITHUB_RELEASE_URL}}`.
- **Step 2 — Medium article.** New story on `@ranahaddad2000` from
  `content/medium_article.md` (§4.2), GitHub URL inserted, images and
  captions as drafted, preview desktop + mobile in the editor, publish,
  verify live logged-out, record `{{MEDIUM_ARTICLE_URL}}`.
- **Step 3 — ArcGIS StoryMaps.** Build scene by scene from
  `content/storymaps_outline.md` (§4.3) on `rana.haddad.gis`, GitHub
  URL in Scene 9, preview desktop + mobile, share publicly only on
  approval, verify live logged-out, record `{{STORYMAPS_URL}}`.
- **Step 4 — LinkedIn post.** Final short text (§4.4) with the three
  verified URLs inserted and the §5 recount passed; attachments in
  §4.4 order with alt text; publish; immediately add the drafted first
  comment; verify the live post and attachments at mobile size; record
  `{{LINKEDIN_POST_URL}}`.
- **Step 5 — Back-fill cross-links (only with owner approval).**
  GitHub website field/README → Medium, StoryMaps, LinkedIn; Medium
  footer → StoryMaps, LinkedIn; StoryMaps closing scene → Medium,
  LinkedIn. Then update `STATUS.md` with all live URLs, log the result
  on the tracked goal, and propose stopping the hourly manager
  schedule. Bookkeeping after publishing, not part of the publish
  action itself.

## 7. Gates

Satisfied by owner decision (2026-12-24) — closed, do not re-ask:

- [x] **Hosting / real-browser QA gate (R13-1)** — satisfied by owner
  acceptance of jsdom/static-only QA with no temporary hosting;
  recorded as owner-accepted residual with downgraded UI claims (§§1.2,
  2). No hosting or QA URL will be requested again.
- [x] **LinkedIn-form gate (R13-2)** — satisfied by owner approval of
  the short post (best short ≤3,000 characters, trimmed-draft basis;
  final text `content/linkedin_post_final_round14.md`, subject to the
  §5 recount/re-audit with live URLs).

Standing technical gates (re-run on any change to the frozen snapshot):

- [ ] Frozen hashes (§3) match the files to be published; suite
  `python3 tests/test_atlas.py` passes in full (45/45 at round 13);
  false-claim grep clean; no placeholder brackets, credentials,
  tokens, or personal data in publishable text or repo history.
- [ ] Red Team final spot-check on the exact publishable texts
  (including the final LinkedIn text) with no fatal/major objection
  open other than the two owner-decided items above; minor residuals
  listed explicitly, not silently carried.

Remaining gates — the only four owner decisions left
(`docs/decision_packet_round14.md`):

- [ ] **(a) Accessibility residuals** — accept the documented residual
  with no accessibility claim, or require further checks first.
- [ ] **(b) Licence** — choose licence(s) before any `LICENSE` file is
  created or the repo is published.
- [ ] **(c) Raw CSV inclusion** — commit, link + hash, or Git LFS.
- [ ] **(d) Per-platform publish approval** — approve/decline GitHub,
  Medium, StoryMaps, and LinkedIn separately, naming final text,
  attachments, licence, and visibility (X excluded; own draft needed).

## 8. Verification and rollback summary

Verification, per platform, immediately after publishing and before
the next surface links to it: open the live URL logged-out; confirm
text, numbers, denominators, EAL splits, attribution/non-endorsement
wording, image order, captions/alt text, and (GitHub) README rendering,
release page, reproduce commands, and no secrets in history; confirm
no placeholder text remains. The GitHub live check is also the first
real-browser look at the app (§2): any layout defect found is triaged
below. Do not announce a URL that has not passed this check.

Rollback/correction (full plan in `docs/publish_checklist.md` §7):
publishing is reversible per platform, but copies, shares, and
screenshots are not; prefer correction over silent deletion for
anything already seen, reserve takedown for fatal errors, and send no
correction message to anyone without owner approval.

- **Minor** (typo, formatting, broken non-essential link): fix in
  place; changelog/errata note if README or release text changed.
- **Material** (wrong number/denominator, missing caveat, mislabelled
  chart, visible layout defect): correct every affected surface the
  same day with a visible correction note (LinkedIn edited post +
  correction comment; Medium correction note at top; StoryMaps
  correction note in Scene 10/11; GitHub errata + patch release
  `v1.0.1` — never rewrite the `v1.0.0` tag silently); re-run the
  standing technical gates on the corrected text before reposting.
- **Fatal** (claim that should not have published, wrong data vintage,
  attribution/licence breach, people imagery slipped in): take the
  affected surface(s) down first, then decide with the owner whether a
  corrected version is republished. Local project files are preserved;
  rollback never deletes local work.
- **Mechanics:** GitHub — make repo private (fastest full takedown) or
  delete/mark the release pre-release; repo deletion is last resort
  with explicit owner approval. Medium — unlist or delete. StoryMaps —
  change sharing to private/owner-only (unshare hosted layers
  alongside) or delete as last resort. LinkedIn — edit for fixes,
  delete for fatal errors (others' shares/screenshots persist). After
  any takedown, remove/update back-filled cross-links so no live
  surface points at a dead or wrong URL, and update `STATUS.md` and
  the goal log with what happened and why.

## 9. Final reminder

**NOTHING IS PUBLISHED.** This package is the final preparation: two
owner decisions are recorded as decided (short LinkedIn post;
jsdom/static-only QA with no hosting, R13-1 as owner-accepted residual
with downgraded UI claims), and exactly four decisions remain —
accessibility residuals, licence, raw CSV inclusion, and per-platform
publish approval. Until those are made in the main chat: no external
posting, no messaging, no spending, and no hosting request.
