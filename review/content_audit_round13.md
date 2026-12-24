# Content Audit — Round 13

Scope: all six drafts in `content/` (`linkedin_post.md`, `linkedin_post_short.md`,
`linkedin_post_trimmed_round12.md`, `medium_article.md`, `github_release_notes.md`,
`storymaps_outline.md`), audited against the verified figure set. Drafts were not modified.
Character counts were recomputed programmatically (Python `len()`, line breaks included).

## Verdict

**No numeric error found in any publishable text.** Every verified figure that appears is
correct with its correct denominator. One internal (non-publishable) inconsistency and three
disclosure gaps remain; none is fatal, but the GAO item must be closed before the short-form
LinkedIn route is publishable.

## 1. Numeric audit vs. verified set

Verified set: Suffolk 97.3 (#85/3,144), ~$321M split $277M/$40.3M/$2.74M, inland ~$193M
(#40/3,232), coastal $25.3M (#4/588; score 98.6, #8/500), combined ~$219M = 68.2%
(#33/3,232), national $66.3B = 43.1% of ~$154B, $210 vs. $564 per resident, SOVI 21.6 /
RESL 94.1, hurricane $42.7M (#74/2,485).

| Figure | Long | Short | Trimmed | Medium | GitHub | StoryMaps |
|---|---|---|---|---|---|---|
| 97.3, #85/3,144 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| ~$321M; $277M/$40.3M/$2.74M | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Inland ~$193M, #40/3,232 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Coastal $25.3M, #4/588; 98.6, #8/500 | ✓ | — omitted | — omitted | ✓ | ✓ | ✓ |
| Combined ~$219M, 68.2%, #33/3,232 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| $66.3B = 43.1% of ~$154B | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| $210 vs. $564 median | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| SOVI 21.6 / RESL 94.1 | ✓ | — omitted | — omitted | ✓ | ✓ | ✓ |
| Hurricane $42.7M, #74/2,485 | ✓ | — omitted | — omitted | ✓ | ✓ | ✓ |

Omissions in the two short LinkedIn forms are scope cuts, not errors; nothing omitted is
implied or contradicted. No legacy values survive in publishable text (no $192M, $277.5M,
or $2.7M outside one internal checklist note recording the rounding fix). Arithmetic is
consistent at stated rounding: 65.3 + 0.99 ≈ 66.3; 66.3/154 = 43.1%; 219/321 = 68.2%;
193 + 25.3 = 218.3 ≈ 219. Minor: the Suffolk split sums to $320.04M against the ~$321M
total and the national split to $153.5B against ~$154B; Medium and GitHub carry a
"components may not sum exactly due to rounding" note, the three LinkedIn texts do not —
the "~"/"about" qualifiers cover this, but a sceptical reader adding the split will find
the gap unexplained in the LinkedIn forms.

## 2. LinkedIn character counts (recomputed) and link headroom

| Option | Publishable length | vs. 3,000 limit | Link headroom |
|---|---|---|---|
| Long (`linkedin_post.md`) | **9,618** chars incl. Markdown emphasis (9,480 stripped) | +6,618 over | None — article/document form only, as its heading states |
| Short (`linkedin_post_short.md`) | **2,955** chars between markers | 45 spare | One short link with a minimal label at most; two real URLs do not fit |
| Trimmed (`linkedin_post_trimmed_round12.md`) | **2,735** chars between markers | 265 spare | ~Two full URLs plus labels comfortably; three tight; four do not fit (overflow to first comment) |

All three self-reported counts are exact. **Internal inconsistency (fix before the decision
packet relies on it):** the trimmed draft three times describes the short post as 2,956
chars / 44 spare / net cut −221; the measured short post is 2,955 / 45 spare / net −220.
Publishable text is unaffected.

## 3. Disclosure audit

- **FEMA attribution:** the exact attribution/non-endorsement wording is present in all six
  drafts and byte-identical across them (303 chars, same hash). ✓
- **Historical-baseline framing:** "historical-baseline model, not a climate forecast"
  present in all six publishable texts. ✓
- **Territory-county warning:** explicit "treat their EAL with extra caution" in long,
  trimmed, Medium, GitHub, and StoryMaps (Scenes 1/4/10). **Absent in the short post**,
  which states the 88 counties have no score but silently includes their published EAL in
  the $66.3B/$154B totals. The trimmed post fixed this; the short post did not.
- **B/P/A splits:** national split ($108B/70.4%, $40.7B/26.5%, $4.82B/3.1%) and Suffolk
  split in all six. Combined-flood split (96.4%/2.9%/0.7%) in long, trimmed, Medium,
  GitHub, StoryMaps — **absent in the short post**. StoryMaps Scene 1 gives the national
  split as percentages only (no dollar amounts); acceptable, but weaker than every other
  draft. The $13.7M fatality-equivalent rate is stated in all six. ✓ (short-post gap noted)
- **Derived-sum labelling / hurricane exclusion:** "derived sum of two separately modeled
  hazards, excludes hurricane-attributed flood damage," 2,644 "Not Applicable" counties
  inland-only — present in all six. ✓
- **Percentile ≠ probability:** explicit in long, trimmed, Medium, GitHub, StoryMaps;
  only implicit ("percentile rank 97.3") in the short post.
- **GAO disclosure:** GitHub cites GAO-26-107894 by number. Long names GAO guidance
  without the report number. Medium describes the GAO finding spelled out, no acronym,
  no number. **StoryMaps runs a full sensitivity scene (8B) with no GAO attribution at
  all. Neither short LinkedIn form carries it** — the trimmed draft's checklist honestly
  flags this: it must ride in the linked long-form article or be explicitly waived by the
  user. Note the linked Medium article currently lacks the report number, so "carried by
  the linked article" is not yet fully true either.
- **Uncertainty:** no-confidence-intervals + county-average caveats in all six. ✓

## 4. Placeholders, DRAFT banners, imagery rule

- **Placeholders:** none inside any publishable text. `[link to be added…]` appears only
  in internal checklists (long, Medium, GitHub, StoryMaps); the trimmed draft's four
  `[LINK-…]` tokens are checklist-only and explicitly fenced from the post body. No
  invented URLs anywhere; the only publishable URLs are the real FEMA dataset page and
  `localhost` run instructions in the GitHub draft.
- **DRAFT banners:** all six files open with "# DRAFT — awaiting user approval before
  publishing" plus a status block naming Rana Haddad's approval as the gate. ✓
- **Imagery:** every draft states the maps/data-only, dark navy/teal rule and "no images
  of people"; all suggested attachments/captions/scenes are choropleths and data charts.
  No image of a person, woman, or feminine imagery is suggested or implied anywhere;
  people-related terms occur only inside the prohibitions themselves. ✓
- GitHub repo descriptions measure 344 (Option A) and 272 (Option B) chars — both within
  the stated ≤350 limit. ✓

## 5. LinkedIn decision table

| Criterion | Long (9,618) | Short (2,955) | Trimmed (2,735) |
|---|---|---|---|
| Postable as a LinkedIn post | No — article/document only | Yes, barely | Yes |
| Room for publish links | n/a | 45 chars — effectively none | 265 chars — ~2 URLs + labels |
| Territory-EAL caution | ✓ | ✗ | ✓ |
| Combined-flood B/P/A split | ✓ | ✗ | ✓ |
| Percentile ≠ probability explicit | ✓ | implicit | ✓ |
| Coastal / SOVI / RESL / hurricane detail | ✓ | ✗ | ✗ |
| GAO sensitivity disclosure | ✓ (no report no.) | ✗ | ✗ (flagged in checklist) |
| Hashtags | 12 | 8 | 7 |

**Recommendation:** the trimmed post dominates the short post on every criterion except
one hashtag — there is no remaining reason to choose the short form. Choose trimmed for
the post (links in-post, overflow in first comment) **conditional on** closing the GAO
gap: add the GAO-26-107894 citation to the linked Medium article (and ideally one clause
to StoryMaps Scene 8B), or record an explicit user waiver. Keep the long text as the
article/document companion. Fix the trimmed draft's internal 2,956→2,955 references
whenever it is next edited; do not edit publishable text without a recount and re-audit.

## Errors / gaps to report

1. No numeric errors in publishable text.
2. Internal inconsistency: trimmed draft misstates the short post as 2,956 chars (actual
   2,955) in three places.
3. Short post lacks the territory-EAL caution, combined-flood split, and explicit
   percentile≠probability line (all present in trimmed).
4. GAO disclosure absent from both short LinkedIn forms and from StoryMaps; report
   number missing from long and Medium. Must be carried by the linked article (after
   adding the number there) or waived explicitly before publishing.
