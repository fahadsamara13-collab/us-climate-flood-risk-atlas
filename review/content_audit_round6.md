# Content Audit — Round 6

Scope: `content/linkedin_post.md`, `content/medium_article.md`,
`content/github_release_notes.md`, and `content/storymaps_outline.md`,
checked against the verified headline numbers in `STATUS.md`
(FEMA National Risk Index v1.20, December 2025). Every number and claim
in the four drafts was read; bracket placeholders, DRAFT banners,
people/women imagery, language, and navy/teal style were checked
separately. Drafts were not edited.

## Verdict

**No headline-number discrepancy against `STATUS.md`, and no fatal
defect.** All four drafts agree with every verified figure they use
(see table). The audit is **not fully clean**: one internal
inconsistency in the Medium draft (A1), two minor style/wording
deviations (A2–A3), unresolved editorial choices sitting outside the
internal checklists (A4), and a large set of secondary numbers that
`STATUS.md` does not list as verified, so this audit can confirm only
their cross-draft consistency, not their correctness (A5). Nothing
here blocks the drafts remaining DRAFT; A1 should be fixed before any
publication, and A5 means publication still depends on the pending
Red Team re-spot-check noted in `STATUS.md`, not on this audit alone.

## Verified numbers — agreement check

Every draft that uses a figure below uses it exactly as verified in
`STATUS.md`; no stale variants were found (no $192M inland flood, no
RESL 94.0, no "lower bound" / "coastal EAL unknown" phrasing, no
Suffolk rank other than #33 of 3,232 with the #33-of-3,144 robustness
label).

| Verified figure (`STATUS.md`) | LinkedIn | Medium | GitHub | StoryMaps |
|---|---|---|---|---|
| 3,232 counties; 3,144 scored; 88 territory "Insufficient Data", EAL published, no composite score | ✓ | ✓ | ✓ | ✓ |
| 18 hazards; v1.20, December 2025; historical baseline, not a climate forecast | ✓ | ✓ | ✓ | ✓ |
| National EAL ~$154B/yr; inland flooding $65.3B (42.5%) | ✓ | ✓ | ✓ | ✓ |
| Combined flood $66.3B/yr (43.1%), exact sum of published values, defined for all 3,232; split 96.4/2.9/0.7 buildings/population-equivalence/agriculture | ✓ | ✓ | ✓ | ✓ |
| Coastal EAL published for 588 = 500 scored + 88 territory; 2,644 "Not Applicable" = inland-only | ✓ | ✓ | ✓ | ✓ |
| Suffolk (FIPS 36103) risk score 97.3, "Relatively High", #85 of 3,144 scored | ✓ | ✓ | ✓ | ✓ |
| Suffolk total EAL ~$321M/yr, #68 of 3,232 | ✓ | ✓ | ✓ | ✓ |
| Suffolk inland flood $193M (60.3%, #40 of 3,232); coastal $25.3M (EAL #4 of 588; score 98.6, #8 of 500) | ✓ | ✓ | ✓ | ✓ |
| Suffolk combined flood ~$219M (68.2%), #33 of 3,232 (robustness: also #33 of 3,144 scored) | ✓ | ✓ | ✓ | ✓ |
| Suffolk SOVI 21.6, RESL 94.1 | ✓ | ✓ | ✓ | ✓ |
| Suffolk EAL per capita $210 vs median county $564, #3,129 of 3,232 | ✓ | ✓ | ✓ | ✓ |
| Suffolk hurricane EAL $42.7M, #74 of 2,485, outside the derived flood sum | ✓ | ✓ | ✓ | ✓ |
| 17 counties "Very High" overall | ✓ (as 162 + 17 = 179) | ✓ | ✓ | ✓ |
| Median county flood share 42.1% over 3,232 | — (not used) | ✓ | — (not used) | — (not used) |

Rounding arithmetic is consistent with the stated conventions
(percentiles to one decimal, money to three significant figures,
components may not sum exactly): e.g. $193M + $25.3M is presented as
"about $219M", and the Suffolk split $277M + $40.3M + $2.7M as
"roughly" $321M. Denominators accompany ranks throughout, including
the easily confused coastal pair (#4 of 588 EAL values vs #8 of 500
scores) and hurricane (#74 of 2,485 EAL values).

## Discrepancies and findings

### A1. Medium draft contradicts itself on the number of author analyses (fix before publishing)
`medium_article.md` line 48 calls the normalization work "the first
of **two** analyses I ran myself", but the same draft presents three:
normalization/concentration (Finding 2), EAL decomposition
(Finding 1 / Methods), and sensitivity (Finding 4), and Methods
(line 80) enumerates "(1) … (2) … and (3) a sensitivity analysis".
LinkedIn, GitHub, and StoryMaps all say three. "Two" is a leftover
from before the sensitivity layer and is the only outright incorrect
claim found in the four drafts.

### A2. StoryMaps cover ramp is not navy/teal only (minor, style)
`storymaps_outline.md` line 25 specifies a "dark navy basemap,
**teal-to-amber** risk ramp — final ramp per atlas style guide",
while the visual rule in all four drafts (and `STATUS.md`) is dark
navy/teal maps and data only. Amber as a ramp endpoint may match the
built hero maps, but as written the outline leaves the palette
unresolved ("final ramp per style guide") in a production note
outside the internal checklist. Confirm the ramp against the actual
hero PNGs and state the final palette, or drop "amber".

### A3. GitHub draft overstates readiness in one line (minor, wording)
`github_release_notes.md` line 81, inside the publishable
"What's included" list, calls the charts "**Publication-ready**".
`STATUS.md` records the project as "Very close to publishable, NOT
published", Red Team round 5 REJECT (narrowly), with real-browser QA
and a Red Team re-spot-check still open. The DRAFT banner and
checklist correctly gate publication, but "publication-ready" in
release-note text should not survive into a published release unless
those gates have closed by then. (The flag emoji in the v1.0.0
heading, line 65, is likewise outside the navy/teal map-and-data
visual rule; it is not people imagery, just a style deviation to
confirm or remove.)

### A4. Unresolved editorial choices outside the internal checklists (minor, process)
Bracket placeholders themselves are clean (see below), but three
drafts carry pick-one choices in the body that must be resolved
before publishing and are only implicitly covered by the checklist
approval items: Medium title options 1–4 plus subtitle/tags
suggestions (lines 11–20), GitHub repository-name options and
description Options A/B (lines 12–24), and StoryMaps conditional
production notes (Scene 0 insets "if the atlas supports them",
Scene 5 toggle "if the hosted layer supports it", Scene 2 callout
pins for Cook County IL and Harris County TX with no figures yet).
None of these is publishable text as-is; each needs an explicit
resolution step, ideally as its own checklist line. Medium image
captions embedded in the article body (lines 36, 44, 52, 64, 66)
are intentional per the checklist, but would be orphaned captions
if the article were published without the images inserted at those
points.

### A5. Secondary numbers are consistent across drafts but not verified by `STATUS.md` (scope limit)
`STATUS.md` verifies only the headline set in the table above. The
drafts additionally carry many figures that this audit could check
only for internal arithmetic and cross-draft agreement — all of which
passed — not against a verified source. These include: national
EAL split $108B/70.4% buildings, $40.7B/26.5% population
equivalence, $4.8B/3.1% agriculture; earthquake $26.5B, hurricane
$14.2B, tornado $11.5B and their splits; coastal flooding ~$0.99B
(92.7/7.3); $13.7M per fatality-equivalent and ~2,970 expected
fatality-equivalents/yr; heat wave 99.2% population equivalence;
concentration (top 100 = 42.4%, top 10 = 17.1%, 155 counties to 50%,
Gini ≈ 0.72); zero top-100 overlap and Spearman ρ = −0.233
(n = 3,232); 179 "Relatively High"/"Very High" counties holding
~166M people; Los Angeles County percentile 100.0 with four counties
≥ 99.9; inland flooding non-zero in 3,228 of 3,232 counties and 212
of 3,144 rated high; coastal top-50 share 67.8% and 492 of 588
non-zero; Suffolk population 1.52M, split $277M/$40.3M/$2.7M, ~2.9
fatality-equivalents/yr, per-building-value rank #3,201 of 3,232;
sensitivity results (ρ = 0.963, 91/100 shared top-100, Suffolk
#50–#79 and flood share 61.2%–77.2% across fatality-equivalence
scenarios, national total $113B/$133B/$154B/$194B, 90 of per-capita
top 100 under 10,000 residents, n = 1,005 at ≥50,000 residents);
hazard record periods (inland flooding 1996–2023, hurricane
1851–2024); 465 fields; tsunami scores n = 65; StoryMaps-only
coastal ranks (Charleston County, SC #1, Bergen County, NJ #2,
Cape May County, NJ #3, Nassau County #6, all of 588); the
GAO-26-107894 citation (GitHub draft only; other drafts cite GAO
generically); hero-map dimensions 3200×1920 (confirmed against the
PNG files on disk) and the ~24 MB raw CSV size in the GitHub
checklist (confirmed on disk). No contradictions among drafts were
found in any of these, but "consistent" is not "verified": they
remain covered by the pending Red Team re-spot-check in `STATUS.md`,
and this audit does not clear them for publication on its own.

## Clean checks

- **DRAFT banners:** All four drafts open with the identical line-1
  banner "# DRAFT — awaiting user approval before publishing" plus a
  status blockquote barring publication without Rana Haddad's
  approval. No draft claims to be approved or published; every
  internal checklist still has user approval, link insertion, and
  final Red Team spot-check unchecked, and the combined-flood
  checklist item is honestly marked "pending Red Team verification".
- **Placeholders:** The only bracket placeholders in the four files
  are the link/embed slots inside the internal pre-publication
  checklists (LinkedIn line 59, Medium line 104, GitHub line 131,
  StoryMaps line 97), each stating no URL is invented and approval
  is required. No TODO/TBD/lorem text anywhere; no invented
  publication URLs (the only URLs are the FEMA source page and
  localhost run instructions in the GitHub draft). See A4 for
  non-bracket editorial choices that still need resolution.
- **People/women imagery:** No embedded images in any draft; every
  draft states the maps-and-data-only visual rule explicitly
  (StoryMaps adds "no stock photography of people", cover and
  dividers map-only). No women/girls/feminine imagery or wording
  anywhere; "people" appears only in population counts and in the
  no-people-imagery rule itself. Attachment lists name only chart
  and hero-map PNGs that exist on disk.
- **Language:** All four drafts are in English throughout (the only
  non-English token is "café", a prior project name). Minor locale
  mixing: British spellings (neighbourhood, modelling, labelled,
  summarised) appear alongside American ones (neighborhood,
  modeling) within and across drafts — worth one consistent pass
  for a U.S. audience, but not an error against the English rule.
- **Navy/teal:** Stated in every draft's visual rule and in the
  attachment/checklist notes; the sole deviation is the StoryMaps
  teal-to-amber ramp in A2 (plus the GitHub heading emoji in A3).
- **Framing claims:** Historical-baseline-not-a-forecast, EAL is not
  property damage alone (population-equivalence split travels with
  totals), combined flood is an author-derived sum of two separately
  modeled hazards excluding hurricane-attributed flood damage,
  territory-county EAL caution, sensitivity as interpretive
  robustness rather than validation, county-level screening limits,
  uncertainty/no-confidence-intervals paragraph, and the exact FEMA
  attribution/non-endorsement wording are present and consistent in
  every draft that carries publishable body text.
