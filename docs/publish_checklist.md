# Publish Checklist — U.S. Climate & Flood Risk Atlas

> **STATUS: APPROVED FOR PUBLISHING (owner approval 2026-12-24), NOT YET
> PUBLISHED.** Publish in the order below, verify each surface live
> before announcing its URL, and record live URLs in §5 as they exist.
> Decision record and accepted residuals: `docs/publish_approval.md`.
>
> Visual rule: dark navy/teal maps and data graphics only. No images of
> people, no feminine imagery, no stock photography. Language: English.
> Framing on every surface: historical baseline, not a climate
> forecast; denominators on every rank/score; buildings /
> population-equivalence / agriculture split on every EAL total; exact
> FEMA attribution/non-endorsement wording as drafted.

## 1. Approved package (source of truth per channel)

| Order | Channel | Approved source | Account |
|---|---|---|---|
| 1 | GitHub repo + v1.0.0 release | Root `README.md`, `LICENSE` (MIT code), `LICENSE-CONTENT.md` (CC BY 4.0 content/charts), `.gitignore` (raw FEMA downloads excluded), release text in `content/github_release_notes.md`; repo `us-climate-flood-risk-atlas`, description Option A, topics as drafted | `fahadsamara13-collab` (existing account) |
| 2 | Medium article | `content/medium_article.md`, title option 1, subtitle/tags as drafted (no "Climate Change" tag), five image slots with captions | `@ranahaddad2000` |
| 3 | ArcGIS StoryMaps | `content/storymaps_outline.md` Scenes 0-11 incl. 8B, hero-map cover | `rana.haddad.gis` |
| 4 | LinkedIn post | `content/linkedin_post_final.md` — final short post, 2,681 chars, GAO flag in-post, 319 chars headroom for links; long text (`content/linkedin_post.md`) only as linked article if used | Rana Haddad |
| 5 | X post (if account check complete) | `content/x_post.md`, hero map attached with alt text | `@RanaHaddadGIS` |

Verified headlines: Suffolk 97.3 (#85/3,144 scored); inland flood
~$193M/yr (#40/3,232); combined flood ~$219M/yr (#33/3,232); national
combined flood $66.3B/yr = 43.1% of ~$154B/yr over all 3,232 counties.
Frozen hashes: `app/index.html`
`3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
`data/processed/counties.json`
`6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
Raw FEMA CSV is not committed; README links
<https://www.fema.gov/about/openfema/data-sets/national-risk-index-data>
with version and SHA-256 for reproduction.

## 2. Gates — disposition at approval

- [x] Frozen snapshot (hashes above; any app/data byte change lapses
  the residual acceptance and needs a new freeze + re-check).
- [x] Red Team rounds 1-13: no fatal defects, headlines recomputed
  correct; final freeze check recorded in `review/` at package time.
- [x] Automated checks: `python3 tests/test_atlas.py` 45/45;
  false-claim grep clean; no placeholders in publishable text
  (link slots only, filled with verified live URLs at publish time).
- [x] Real-browser visual QA (R13-1): **owner-accepted residual**
  2026-12-24, jsdom/static evidence only, no hosting; claims
  downgraded per `docs/publish_approval.md`. Not closed.
- [x] LinkedIn form (R13-2): short post approved;
  `content/linkedin_post_final.md` with in-post GAO flag.
- [x] Accessibility residual (R13-6/R9-5, D1-D6): **owner-accepted**
  2026-12-24; no accessible/colourblind-safe/WCAG claim anywhere.
- [x] Licence: split MIT (code) + CC BY 4.0 (content/charts),
  Copyright (c) 2026 Rana Haddad.
- [x] Raw data: not committed/redistributed; FEMA source link instead.
- [x] Owner approval naming every platform (GitHub, Medium, StoryMaps,
  LinkedIn, X if possible), recorded 2026-12-24.

## 3. Publish sequence

### Step 1 — GitHub repository + v1.0.0 release
Create public repo `us-climate-flood-risk-atlas` under
`fahadsamara13-collab`, description Option A, drafted topics. Push exactly: `README.md`, `STATUS.md`, `LICENSE`,
`LICENSE-CONTENT.md`, `.gitignore`, `requirements.txt`, `app/`,
`analysis/`, `assets/`, `content/`, `data/processed/`, `docs/`,
`maps/`, `review/`, `scripts/`, `tests/` — **without** raw FEMA
downloads (`.gitignore` enforces; verify `git status`/file list before
pushing: no `data/NRI_Table_Counties.csv`, no zip, no credentials,
no `experiments/`). README hero =
`assets/charts/national_risk_percentile_map.png`, same as social
preview. Create release `v1.0.0` from
`content/github_release_notes.md` (strip banner/internal checklist).
Verify logged-out: repo, README images, release, reproduce commands.
Record `{{GITHUB_REPO_URL}}` and `{{GITHUB_RELEASE_URL}}` in §5.
Links inserted here: none required; website field back-filled in Step 6.

### Step 2 — Medium article
New story on `@ranahaddad2000` from `content/medium_article.md`
(title option 1). Insert images at the five slots with drafted
captions; hero map as preview image. Insert verified
`{{GITHUB_REPO_URL}}` where the repository is referenced. Preview
desktop + mobile; publish; verify live; record
`{{MEDIUM_ARTICLE_URL}}` in §5.

### Step 3 — ArcGIS StoryMaps
Build on `rana.haddad.gis` scene by scene from
`content/storymaps_outline.md`; cover = hero map; Scene 9 links
verified `{{GITHUB_REPO_URL}}` (and `{{MEDIUM_ARTICLE_URL}}`); app
described only with the beta wording in `docs/publish_approval.md`,
no rendered-layout claim. Credits/FEMA attribution as drafted;
methods/uncertainty scene not truncated. Share publicly; verify live;
record `{{STORYMAPS_URL}}` in §5.

### Step 4 — LinkedIn post
Post `content/linkedin_post_final.md` text exactly. Insert verified
GitHub/Medium/StoryMaps URLs in-post only if the recount stays
<= 3,000 characters (319 headroom before links); otherwise links in
the first comment — caveats never move. Attach hero map first, then
hazard chart, Suffolk profile, two normalization charts, all with alt
text. First comment: any overflow links + FEMA source citation.
Verify live at mobile size; record `{{LINKEDIN_POST_URL}}` in §5.

### Step 5 — X post (only if the phone QR human check is complete)
Post `content/x_post.md` with hero map + alt text; replace [LINK]
with the verified LinkedIn (preferred) or Medium URL; recount with
X's 23-character URL rule. Record `{{X_POST_URL}}` in §5. If the
account check is still pending, skip and record that — do not force it.

### Step 6 — Back-fill cross-links
GitHub website field/README links to Medium, StoryMaps, LinkedIn;
Medium footer to StoryMaps/LinkedIn; StoryMaps closing scene to
Medium/LinkedIn. Update `STATUS.md` with all live URLs, log on the
tracked goal, propose stopping the hourly manager schedule.
First post-publication task: real-browser QA on the frozen build.

## 4. Chart PNG attachment matrix

All nine publication PNGs live in `assets/charts/` (navy/teal, maps/data
only). Attach only versions whose footers carry denominators, the
historical-baseline note, and exact FEMA attribution; hazard/Suffolk
charts only in versions showing the EAL component split and never
labelling Not Applicable / Insufficient Data as $0.

| PNG | GitHub | Medium | StoryMaps | LinkedIn |
|---|---|---|---|---|
| `national_risk_percentile_map.png` (hero) | README hero + social preview | Slot 1 (after intro) + preview image | Scene 0 cover, Scene 2, Scene 11 | Attachment 1 (first) |
| `national_eal_by_hazard.png` | README/charts folder | Slot 2 (Finding 1) | Scene 1 sidecar | Attachment 2 |
| `norm_concentration_curve.png` | charts folder | Slot 3a (Finding 2) | Scene 5 | Attachment 4a |
| `norm_rank_shift.png` | charts folder | Slot 3b (Finding 2) | Scene 5 | Attachment 4b |
| `suffolk_hazard_profile.png` | charts folder | Slot 4 (Finding 3) | Scene 7 sidecar | Attachment 3 |
| `national_flood_eal_map.png` | README alternative hero / charts folder | Slot 5 (Finding 3) | Scene 3/4 layer or cover alternative | Alternative hero only (not both heroes) |
| `sensitivity_rank_scatter.png` | charts folder | Optional (Finding 4) — only if user approves adding beyond drafted slots | Scene 8B | Not attached (post already at 4–5 images) |
| `risk_rating_distribution.png` | charts folder | Not in draft — do not add without approval | Not in outline — do not add without approval | Not attached |
| `top_counties_eal.png` | charts folder | Not in draft | Not in outline | **Never alone**: absolute-dollars chart must not be posted without a normalised counterpart + EAL split (draft rule); default is to omit |

QA screenshots (`tests/qa_screenshots/`) and experiment figures
(`experiments/`) are internal evidence, never publish attachments.

## 5. Link placeholders (filled only when live and verified)

| Placeholder | Filled at | Value |
|---|---|---|
| `{{GITHUB_REPO_URL}}` | Step 1 | — pending publish — |
| `{{GITHUB_RELEASE_URL}}` | Step 1 | — pending publish — |
| `{{MEDIUM_ARTICLE_URL}}` | Step 2 | — pending publish — |
| `{{STORYMAPS_URL}}` | Step 3 | — pending publish — |
| `{{LINKEDIN_POST_URL}}` | Step 4 | — pending publish — |
| `{{X_POST_URL}}` | Step 5, if account allows | — pending publish — |

No URL may be guessed or announced before its step is live and opened
and verified. Medium receives the GitHub URL; StoryMaps receives
GitHub + Medium; LinkedIn receives GitHub + Medium + StoryMaps
(in-post if recount fits, else first comment); X receives LinkedIn
(preferred) or Medium.

## 6. Licence (decided 2026-12-24)

Split licence, Copyright (c) 2026 Rana Haddad: **MIT** for code
(`LICENSE`); **CC BY 4.0** for written content, charts, and maps
(`LICENSE-CONTENT.md`). FEMA source data is not relicensed; raw table
not redistributed; FEMA attribution/non-endorsement applies regardless;
no FEMA/DHS logos or seals.

## 7. Rollback and correction plan

Publishing is reversible per platform, but copies, shares, and
screenshots are not. Prefer correction over silent deletion for anything
already seen; reserve takedown for fatal errors. No correction message
is sent to anyone without user approval in the main chat.

### Severity triage

- **Minor** (typo, formatting, broken non-essential link): fix in place
  (edit post/article/story; commit fix to GitHub), note it in the repo
  changelog/errata if the README or release text changed. No
  announcement needed unless the user wants one.
- **Material** (wrong number, wrong denominator, missing caveat,
  mislabelled chart): correct every affected surface the same day,
  add a visible correction note (LinkedIn: edited post + correction
  comment; Medium: correction note at top of article; StoryMaps:
  correction note in Scene 10/11; GitHub: errata entry + patch release
  `v1.0.1` with corrected notes — never rewrite the `v1.0.0` tag
  silently). Re-run Gates 2–3 on the corrected text before reposting.
- **Fatal** (claim that should not have published, wrong data vintage,
  attribution/licence breach, people imagery slipped in): take the
  affected surface(s) down first (below), then decide with the user
  whether a corrected version is republished. Preserve the local
  project files — rollback never deletes local work.

### Per-platform rollback mechanics

- **GitHub:** make the repository private (fastest full takedown;
  breaks all inbound links) or delete the release / mark it
  pre-release for a release-only problem. Deleting the repo entirely
  is the last resort and needs explicit user approval.
- **Medium:** unlist the story (removes from public surfaces, link
  still works for anyone holding it) or delete it (link dies). Edit in
  place for minor/material fixes.
- **ArcGIS StoryMaps:** change sharing from public to private/owner-only
  (story URL stops resolving publicly) or delete the story as last
  resort. Hosted layers: unshare alongside the story.
- **LinkedIn:** edit the post for fixes (edits are visible as edited);
  delete the post for fatal errors (shares/reactions/screenshots by
  others persist and cannot be recalled). A follow-up correction post
  only with user approval.
- **Cross-links:** after any takedown, remove or update the back-filled
  links from §3 Step 5 so no live surface points at a dead or wrong URL,
  and update `STATUS.md` + the goal log with what happened and why.

## 8. Final reminder

Approved for publishing 2026-12-24; publish in §3 order, verify each
URL live before announcing it, keep every caveat attached to its
claim, and make no app-layout/mobile/accessibility claim beyond
`docs/publish_approval.md`.
