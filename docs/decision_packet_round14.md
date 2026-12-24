# Decision Packet, Round 14 — U.S. Climate & Flood Risk Atlas

**Status: NOT published. Nothing approved, posted, sent, or hosted.**
Supersedes `docs/decision_packet_round13.md`. This packet records two
owner decisions as decided and asks only the four decisions that
remain; it authorises nothing by itself. Final package manifest:
`docs/publish_package_round14.md`.

## Verified state (carried from round 13)

- FEMA NRI v1.20 (Dec 2025): 3,232 records, 3,144 scored, 88 territory
  "Insufficient Data", 18 hazards. Headlines recomputed correct by Red
  Team round 13 (REJECT, 0 fatal) and data audit round 13 (PASS,
  12,905 sampled cells, 0 diffs): Suffolk risk percentile 97.3
  (#85/3,144), inland flood EAL ~$193M (#40/3,232), combined flood
  ~$219M (#33/3,232), national combined flood $66.3B = 43.1%.
- Frozen hashes unchanged: `app/index.html` SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
  `data/processed/counties.json` SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
- Test suite 45/45. jsdom (rounds 9–10) and static-only (round 13)
  checks pass on the frozen build; no real-browser render has been
  checked (see Decided 2).
- No claim publishes while a fatal/major objection is open, other than
  the two items the owner has now decided below.

## Decided by the owner, 2026-12-24 (recorded — not re-asked)

### Decided 1 — LinkedIn form (closes major R13-2)

**Decision:** the short LinkedIn post is approved — the best short
post within the 3,000-character limit, on the trimmed-draft basis
(`content/linkedin_post_trimmed_round12.md`, 2,735 characters). The
final text is prepared separately as
`content/linkedin_post_final_round14.md` and is the only post text to
use, after re-audit and a character recount with the live GitHub /
Medium / StoryMaps URLs inserted (must remain ≤3,000; trim text, never
attribution/denominators/EAL split, if over). The 10,326-character
long draft is article/document form only (carrying the full
GAO-26-107894 disclosure), never a post; the 2,955-character short
draft is superseded and will not be used.
*Immediately after (already in motion):* final text prepared and
re-audited; nothing is pasted into LinkedIn until Decision (d).

### Decided 2 — QA evidence (closes major R13-1 as accepted residual)

**Decision:** jsdom/static-only QA is accepted, with **no temporary
hosting** and no browser-reachable QA URL. This will not be requested
again. R13-1 is recorded as an **owner-accepted residual**: the frozen
build has not been seen rendered in a real browser, so all UI claims
are downgraded — no "tested in browsers", "mobile-friendly",
"responsive-verified", or accessibility-conformance wording on any
surface; the strongest permitted claim is automated DOM-level
(jsdom) and static checks on the frozen build. A layout defect, if
one exists, may first become visible in public; the correction /
rollback plan in `docs/publish_package_round14.md` §8 is the
mitigation, and the first live check after any approved publication
is the first real-browser look.
*Immediately after (done in this packet/package):* hosting and
LinkedIn-choice gates marked satisfied-by-owner-decision; remaining
gates are exactly Decisions (a)–(d) below.

## Remaining decisions — only these four

### (a) Accessibility residuals (minor R13-6/R9-5)

The static audit passes on declared colours (contrast AA, skip link,
focus, ARIA), but rendered accessibility has not been checked in a
real browser, and per Decided 2 no hosting will be arranged for it.
Options: (i) accept the documented residual and make **no**
accessibility claim anywhere; (ii) require further rendered checks
before publishing — noting these would need a route the owner
provides (e.g. owner-supplied screenshots), since hosting is decided
against.
**Recommendation: (i).** It matches the downgraded-claims posture of
Decided 2; revisit only if an "accessible/WCAG" claim is ever wanted.
*Immediately after:* (i) → acceptance recorded with the publish
approval, no accessibility wording on any surface, package proceeds
to (b)–(d). (ii) → publishing waits on the owner-provided evidence;
any code fix unfreezes the hash and re-runs suite + Red Team
spot-check.

### (b) Licence

Options: (i) split — MIT for code + CC BY 4.0 for content/charts;
(ii) MIT only; (iii) CC BY 4.0 only; (iv) no licence / all rights
reserved. The FEMA source data is not the author's to relicence under
any option; FEMA attribution and non-endorsement wording apply
regardless, and FEMA/DHS logos/seals are never used. (Pros/cons in
`docs/publish_checklist.md` §6.)
**Recommendation: (i)** — each licence fits its material, and CC BY
keeps the author's name attached to reused charts.
*Immediately after:* licence file(s) are prepared for the publish
commit (not created/published before Decision (d)); copyright holder
name and year confirmed with the owner, including whether
Medium/LinkedIn/StoryMaps copies carry the same licence note
(platform terms still apply there).

### (c) Raw FEMA CSV (~24 MB) in the repo?

Options: (i) link to the FEMA source page + publish the CSV SHA-256
(`f6640493…ab50`) and the processed `counties.json`; (ii) commit the
raw CSV; (iii) Git LFS.
**Recommendation: (i)** — full reproducibility via pinned hash and
rebuild scripts, without bloating every clone.
*Immediately after:* the repo contents list is frozen accordingly;
(ii)/(iii) additionally require a FEMA redistribution-terms check
before any push.

### (d) Per-platform publish approval (last; depends on (a)–(c))

Approve or decline **each platform separately** using the form below.
Approval for one platform does not imply approval for the others, and
each approval must name the final text, attachments, licence, and
visibility. X is not in this package: it has no draft and would need
its own draft, re-audit, and separate approval.
**Recommendation:** approve in sequence — GitHub first (canonical
source), then Medium and StoryMaps so their URLs exist, LinkedIn last
as the announcement linking to all three (sequence, placeholder
mechanics, recount rule, verification, and rollback in
`docs/publish_package_round14.md` §§5–8).
*Immediately after:* only the approved platforms are published, in
that order, each verified live logged-out before the next links to
it; placeholders for declined platforms are removed from later
surfaces and the dependent text re-audited; `STATUS.md` and the goal
log are updated with the live URLs, and stopping the hourly manager
schedule is proposed. Declining any platform leaves it unpublished
with no effect on the others.

#### Per-platform approval form (owner completes in the main chat)

For each platform: **Approve / Decline**, and confirm or amend the
named final text, attachments, licence, and visibility. Licence for
all rows is the choice made in Decision (b); raw-data treatment is
Decision (c); accessibility residual acceptance is Decision (a).

| Platform (account) | Final text | Attachments (in order) | Licence | Visibility | Approve / Decline |
|---|---|---|---|---|---|
| GitHub (`fahadsamara13-collab`) | Root `README.md` + name/description/topics and v1.0.0 release notes from `content/github_release_notes.md` (recommended name `us-climate-flood-risk-atlas`, description Option A — confirm or amend); frozen `app/index.html` + `data/processed/counties.json` (hashes above) | README hero + social preview: `national_risk_percentile_map.png`; remaining `assets/charts/` PNGs in charts folder (flood map alternative hero only; `top_counties_eal.png` never alone) | Per (b) | Public | ☐ Approve ☐ Decline |
| Medium (`@ranahaddad2000`) | `content/medium_article.md` (confirm title choice among the 4 drafted options, subtitle, tags; GAO-26-107894 disclosure included) | Slots 1–5 in draft order: hero risk map (also preview), `national_eal_by_hazard.png`, `norm_concentration_curve.png`, `norm_rank_shift.png`, `suffolk_hazard_profile.png`, `national_flood_eal_map.png`, with drafted captions | Per (b) | Public | ☐ Approve ☐ Decline |
| ArcGIS StoryMaps (`rana.haddad.gis`) | `content/storymaps_outline.md`, Scenes 0–11 incl. 8B, scene text verbatim, Scene 10 methods and Scene 11 credits/attribution as drafted | Scene order: hero risk map (Scenes 0/2/11), `national_eal_by_hazard.png`, `national_flood_eal_map.png`, `norm_concentration_curve.png`, `norm_rank_shift.png`, `suffolk_hazard_profile.png`, `sensitivity_rank_scatter.png`; maps/data only | Per (b) | Public (shared) | ☐ Approve ☐ Decline |
| LinkedIn (Rana Haddad) | `content/linkedin_post_final_round14.md` (short post, ≤3,000 chars after live URLs inserted and recounted) + drafted first comment with data-source citation and FEMA attribution/non-endorsement | (1) `national_risk_percentile_map.png`, (2) `national_eal_by_hazard.png`, (3) `suffolk_hazard_profile.png`, (4a) `norm_concentration_curve.png`, (4b) `norm_rank_shift.png`, with alt text | Per (b) | Public | ☐ Approve ☐ Decline |
| X | — no draft in this package; needs its own draft + approval — | — | — | — | Not asked |

## What is not being asked again

Temporary hosting or a QA URL (Decided 2), the LinkedIn form
(Decided 1), and anything already settled in earlier rounds. If
Decisions (a)–(d) are made as recommended, the package is complete
and publishing can proceed platform by platform exactly as specified
in `docs/publish_package_round14.md`; until then, nothing is
published, messaged, or spent.
