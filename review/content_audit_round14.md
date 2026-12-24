# Content Audit — Round 14 (2026-12-24)

Scope: `README.md`, `content/linkedin_post.md` (long, 10,326 chars),
`content/linkedin_post_short.md` (2,955 chars),
`content/linkedin_post_trimmed_round12.md` (2,735 chars — owner-approved
short post), `content/medium_article.md`, `content/storymaps_outline.md`,
`content/github_release_notes.md`, `docs/methodology.md`, checked against
the verified headlines in `STATUS.md` and the owner decisions of
2026-12-24 (short LinkedIn post approved = trimmed 2,735-char draft;
jsdom/static QA accepted, no hosting, UI claims downgraded; remaining
owner decisions: accessibility residuals, licence, raw CSV, per-platform
approval). Character counts re-verified programmatically this round:
trimmed 2,735, short 2,955, long 10,326 — all as stated in the files.
Maps/data only: **no people/feminine imagery is referenced anywhere**;
every mention is a prohibition (e.g. `content/storymaps_outline.md:6`,
`content/github_release_notes.md:7,132`).

## 1. Numbers / denominators vs STATUS.md verified headlines

**Numeric errors: 0** in publishable text across all eight drafts.
Every headline matches STATUS.md: national EAL ~$154B/yr; inland flood
$65.3B (42.5%); derived combined flood $66.3B (43.1%, all 3,232, split
96.4/2.9/0.7); Suffolk 97.3 (#85/3,144, "Relatively High"), total
$321M (#68/3,232; $277M/$40.3M/$2.74M), inland $193M (60.3%, #40/3,232),
coastal $25.3M (EAL #4/588; score 98.6, #8/500 published score values),
combined $219M (68.2%, #33/3,232), SOVI 21.6, RESL 94.1, per-capita $210
(#3,129/3,232) vs median $564, hurricane $42.7M (#74/2,485), 88 territory
counties with published EAL but no composite score, 17 "Very High".
No stale variants found (no 94.0, no $277.5M in publishable text — it
appears only as a "was" note at `content/linkedin_post_trimmed_round12.md:41`;
scored-universe figures $65.9B/43.9%/42.7% appear only as labelled
robustness at `docs/methodology.md:321-324`, never as headlines).

## 2. Mandatory caveats

Present in the approved trimmed post (`content/linkedin_post_trimmed_round12.md:17,19,21,23,25,27`):
historical baseline not forecast, percentile = rank not probability,
national + combined-flood + Suffolk B/P/A splits with the $13.7M
fatality-equivalent rate, territory caution, derived-sum labelling with
hurricane-flood exclusion, exact FEMA attribution. **One conditional
gap:** GAO-26-107894 is not in the post itself; the checklist
(`:42`) requires it be carried by the linked long-form article. Under
the owner decision (long text may serve as linked article, and it does
carry both findings + DHS non-concurrence at `content/linkedin_post.md:30`),
this is satisfiable — but the post must actually link that article (or
the trade-off be explicitly accepted) at publish time; 265 chars of
headroom are budgeted for links (`:8,48`).

Gaps elsewhere:

- `content/linkedin_post_short.md` (superseded alternative): no
  percentile≠probability line, no territory caution, no combined-flood
  B/P/A split, no GAO disclosure. Do not revive without fixes.
- `content/github_release_notes.md:73` claims the sensitivity analysis
  is "per GAO-26-107894" but states neither GAO finding nor DHS
  non-concurrence. Add the full disclosure (as in Medium `:68`,
  StoryMaps `:71`, long LinkedIn `:30`) or drop the GAO claim.
- `docs/methodology.md:382` gives only a partial GAO finding ("did not
  consistently publish sensitivity analyses for such changes"); the
  second finding (no explanation of applying NRI with other tools) and
  DHS non-concurrence are absent. Complete it where GAO is claimed.
- `README.md` never labels the combined-flood sum "derived/atlas-derived"
  (it says "under the single project convention", `:64-66,108-114`).
  Add the derived-sum label; every other draft has it.
- `docs/methodology.md` gives national/Suffolk B/P/A in dollars
  (`:103-108`) but no combined-flood 96.4/2.9/0.7 split; add for parity.
- Exact FEMA attribution is present verbatim in all eight drafts
  (README `:285-288`, methodology `:672-675`, each content draft's
  footer). Historical-baseline and territory-caution caveats are present
  in all except the superseded short post (territory) noted above.

## 3. Stale text contradicting owner decisions — exact lines for manager to fix

LinkedIn form now decided (trimmed post approved; short/long superseded
as post, long may be linked article) and jsdom/static QA accepted with
no hosting — the following still present these as open / ask for hosting:

- `README.md:29,34-39` — R13-1 "needs a browser-reachable URL /
  owner-approved hosting" and R13-2 "awaiting owner choice".
- `README.md:43` — "the round-12 verdict supersedes earlier rounds"
  (round 13 is latest; also update status block `:20-24` framing).
- `README.md:164-166,171` — real-browser QA "still outstanding (major
  R13-1)"; "open majors R13-1 … and R13-2".
- `README.md:302-306,316-317` — "not claimed publishable … open majors
  R13-1/R13-2" roadmap framing.
- `README.md:321-337` — next-steps 1–2 (real-browser QA blocker;
  LinkedIn format decision). Rewrite: jsdom/static accepted by owner,
  residual documented; trimmed post approved, long = linked article.
- `content/linkedin_post_trimmed_round12.md:5` — "does not replace the
  short or long versions unless the user chooses it" → now approved.
- `content/linkedin_post_trimmed_round12.md:44` — `[LINK-ATLAS]` "needs
  hosting decision, R11-1" → delete; no hosting. Links to insert are
  article/GitHub/StoryMaps only, within the 265-char headroom.
- `content/linkedin_post_trimmed_round12.md:49` — "choose this trimmed
  post vs …" → decided; keep only final-text/link approval.
- `content/linkedin_post_short.md:5,41` — "awaiting the user's decision /
  choose this short post vs the long version" → mark superseded.
- `content/linkedin_post.md:11` — "pending owner choice R13-2; short
  option: linkedin_post_short.md, 2,955 chars" → long is linked-article
  form; approved short is the trimmed 2,735-char draft.
- `docs/methodology.md:453-459` (esp. `:457-458`) — "real-browser visual
  QA remains the open major blocker (R7-1 = R6-1)" → owner-accepted
  jsdom/static residual; no rendered-layout claim (that part stays).
- `content/storymaps_outline.md:52,75,94,98` — "hosted layer", atlas
  embed, "County layer published/hosted", mobile preview: reframe as
  ArcGIS-platform build steps under per-platform approval, not as a
  hosting request for QA; Scene 9 embed presupposes a hosted atlas the
  owner declined — replace with static maps/charts or a repository link.
- Internal checklists still gate on "R12-1 (= R11-1) freeze" and cite
  "Red Team-verified in rounds 4-12": `content/github_release_notes.md:127,135`,
  `content/linkedin_post.md:57,63`, `content/linkedin_post_short.md:40,46`,
  `content/linkedin_post_trimmed_round12.md:52`, `content/medium_article.md:100,106`,
  `content/storymaps_outline.md:92,99`. The frozen hashes remain valid;
  update the gating rationale (owner-accepted jsdom/static QA) and round
  pointers to round 13/14. Final spot-check on frozen text still applies.

Not stale (correctly still open): accessibility residual, licence
(`content/github_release_notes.md:130`), raw-CSV inclusion (`:129`),
per-platform approval / "awaiting user approval before publishing"
banners — these remain owner decisions.

## 4. UI / accessibility overclaims (no real-browser pass)

- "Interactive" is claimed unqualified at `README.md:3,230`,
  `content/linkedin_post_trimmed_round12.md:17`,
  `content/linkedin_post_short.md:17`, `content/linkedin_post.md:15`,
  `content/medium_article.md:20`, `content/github_release_notes.md:65,80`.
  Downgrade per owner decision: interactivity is jsdom/static-verified
  only; layout and mobile (~390 px) rendering were never seen in a real
  browser. At minimum the README/GitHub release text (where the app
  ships) must say so next to the claim, not only in a status block.
- `content/storymaps_outline.md:76` — "Toggle all 18 hazards … and search
  any county" promises live-app behaviour never browser-verified; soften
  or tie to the StoryMaps-native layers actually built. `:35,52,75-77`
  interactive/toggle/embed language likewise.
- Attachment checklists (`content/linkedin_post.md:60`,
  `content/linkedin_post_short.md:44`,
  `content/linkedin_post_trimmed_round12.md:50`) require attachments
  "legible at mobile size" — unverified; keep as a pre-publish check on
  the actual PNGs, do not claim it done.
- Accessibility: no WCAG-conformance or colourblind-safe claim anywhere —
  `docs/methodology.md:552-564,607` is honestly scoped (computed contrast
  on declared colours, "not a WCAG conformance claim", "not
  colourblind-safe as a standalone encoding"). README `:159-166`
  correctly limits static checks to declared colours. Residual remains
  an owner decision; do not upgrade this language.

## 5. Coastal denominator wording (500 = 436 rated + 64 No Rating zeros)

Correct full wording is used in most places (e.g. `README.md:106-107,263`,
`content/linkedin_post.md:20,26`, `content/medium_article.md:40,42,64`,
`content/storymaps_outline.md:31,46,81`, `docs/methodology.md:213-215`).
Incomplete instances to fix (bare "500" without the 436+64 split in the
same statement): `README.md:49` ("coastal flooding n=500"), `README.md:68`
("500 with published score values", no split), `README.md:262`
("score n=500"), `content/medium_article.md:58` ("#8 of the 500 counties
with scores"), `content/medium_article.md:72` ("#8 of 500 with coastal
risk scores"), `content/medium_article.md:86` ("500 with risk scores"),
`content/storymaps_outline.md:61` ("#8 of 500 published score values"),
`content/github_release_notes.md:69` ("risk scores for 500"),
`content/github_release_notes.md:74` ("#8 of 500 published score values"),
`content/github_release_notes.md:115` ("risk scores for 500"),
`docs/methodology.md:223` ("#8 of 500 published score values counties"),
`docs/methodology.md:237-238` ("among the 500 counties with a
coastal-flooding score"), `docs/methodology.md:306-307` ("500 with
published score values", no split), `docs/methodology.md:329` ("score
98.6 of 500 counties with published score values"). **14 instances.**
The approved trimmed post and superseded short post make no coastal-500
claim and are clean on this point.

## Verdict per draft

- `content/linkedin_post_trimmed_round12.md` (approved post):
  **publishable-as-is** for the post text itself (2,735/3,000 chars, all
  caveats, 0 numeric errors), conditional only on inserting real links
  within headroom (incl. the GAO-carrying long article), recounting, and
  per-platform owner approval. Fix internal lines `:5,44,49,52` (§3).
- `content/linkedin_post.md` (long): fix-list — header `:11` stale;
  otherwise publishable as linked article (full GAO disclosure present).
- `content/linkedin_post_short.md`: superseded; do not publish (4 caveat
  gaps, §2). Mark superseded at `:5,41`.
- `README.md`: fix-list — stale status/roadmap (§3), derived-sum label,
  coastal wording `:49,68,262`, interactive-claim downgrade.
- `content/medium_article.md`: fix-list (minor) — coastal wording
  `:58,72,86`, checklist pointers `:100,106`; numbers/caveats/GAO clean.
- `content/storymaps_outline.md`: fix-list — Scene 9 embed/hosting
  reframe `:52,75-77,94,98`, coastal `:61`; numbers/caveats/GAO clean.
- `content/github_release_notes.md`: fix-list — GAO disclosure `:73`,
  coastal `:69,74,115`, interactive downgrade `:65,80`; licence/raw-CSV
  correctly left to owner.
- `docs/methodology.md`: fix-list — GAO completion `:382`, stale QA
  blocker `:453-459`, coastal `:223,237-238,306-307,329`, combined-flood
  split; accessibility section honestly scoped, keep as-is.

## Counts

- Numeric/denominator errors vs STATUS.md headlines: **0**.
- Caveat gaps: 4 in superseded short post; 1 conditional (GAO via linked
  article) in approved post; 1 each in GitHub notes, methodology, README
  (derived label).
- Stale-decision lines/blocks listed in §3: **~30 lines** across 7 files
  (README bulk), plus 12 checklist gating/pointer lines.
- Coastal-500 wording instances to complete: **14**.
- People/feminine imagery references: **0** (prohibitions only).
