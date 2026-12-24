# Content Audit, Round 11 — U.S. Climate & Flood Risk Atlas

**Auditor:** Independent content-audit agent, round 11. **Date:** 2026-12-24.
**Material:** all five `content/*.md` drafts, audited letter-and-number
against `STATUS.md` (round-10 state), the verified headline numbers, and
`review/red_team_round10.md` (R10-1…R10-6). Character counts were
recomputed programmatically (Python `len()`); no draft was edited and
nothing was published externally.

## Verdict: PASS on the short LinkedIn post; HOLD on the long LinkedIn draft

**No fatal findings. One major** (the long draft still presents itself as
a copy-ready post at 9,618 characters — R10-2 residual). The round-10
manager fixes to the short post all verify exactly. Remaining items are
minor consistency residuals. Nothing in any publishable text is a false
claim, an invented URL, or a placeholder; FEMA attribution is exact in
all five drafts; there is no people/feminine imagery anywhere.

## Verified correct (round-10 fixes and standing claims)

- **Short post length: 2,956 characters exactly** — recomputed as
  `len()` of the text between `<!-- POST TEXT START -->` and
  `<!-- POST TEXT END -->`, line breaks included, no trailing newline.
  Matches the claim in `content/linkedin_post_short.md:7` and its
  checklist (44 characters under LinkedIn's 3,000 limit). STATUS.md's
  round-10 summary (2,956) is correct; see Minor 5 for its stale
  round-9 section.
- **Suffolk split added (closes the R10-2 split objection for the short
  post):** "split: $277.5M buildings, $40.3M population equivalence,
  $2.7M agriculture" now accompanies the ~$321M/year total, consistent
  with Red Team round 10's recomputation ($277.5M + $40.3M + $2.74M =
  $320.5M ≈ $321M). See Minor 2 on the $2.7M rounding.
- **$4.82B (closes R10-6 for the short post):** agriculture is now
  "$4.82B agriculture (3.1%)", matching README/checklist surfaces and
  the three-significant-figure rule. See Minor 1 for the other drafts.
- **Median with unit and n:** "county median of $564/resident/year
  (n=3,232)" — unit and denominator both present, as claimed.
- **Headline softened:** the short post now says the ranking "changes
  sharply" and "the top-100 absolute-EAL and per-capita lists share
  zero counties" — both literally true (zero overlap recomputed in
  round 10). The "more than the next three combined" claim remains
  true ($65.3B > $26.5B + $14.2B + $11.5B = $52.2B).
- **All other short-post figures** match the verified set: 3,144 scored
  of 3,232; 88 Insufficient Data; inland $65.3B/42.5%; coastal ~$0.99B;
  combined $66.3B/43.1% exact sum over 3,232 with 2,644 inland-only,
  labelled atlas-derived, hurricane flood excluded; national split
  $108B/70.4%, $40.7B/26.5% at $13.7M per fatality-equivalent, $4.82B/
  3.1%; Suffolk 97.3 (#85 of 3,144, "Relatively High"), inland $193M
  (#40 of 3,232), combined $219M (#33 of 3,232, 68.2%), per-resident
  $210 (#3,129 of 3,232). Historical-baseline-not-a-forecast framing
  present. No URL invented; no placeholder in the post text.
- **Long post length: 9,618 characters exactly** — recomputed over the
  text under `## Post text (copy-ready)` up to the attachments section,
  confirming Red Team round 10's count. Its numbers are the same
  verified set (Suffolk 97.3/#85, $193M/#40, $219M/#33, $66.3B/43.1%,
  denominators throughout, territory caveat, sensitivity framed as
  interpretive robustness, not validation).
- **Exact FEMA attribution in all five drafts:** the two-sentence
  non-endorsement wording ("This product uses the Federal Emergency
  Management Agency's National Risk Index dataset API or downloadable
  datasets but is not endorsed by FEMA. The Federal Government or FEMA
  cannot vouch for the data or analyses derived from these data after
  the data have been retrieved from the Agency's website(s).") occurs
  verbatim exactly once in each of the five files, in publishable
  position (post/article footer, release-notes attribution section,
  StoryMaps credits line).
- **No false claims or placeholders in publishable text:** every
  `[link … to be added at publish time — user approval required]`
  placeholder sits only inside an internal checklist (long LinkedIn,
  Medium, GitHub, StoryMaps); the short post has none. No "lower
  bound" / "coastal EAL unknown" phrasing survives anywhere; combined
  flood is everywhere the exact sum over 3,232 with 588 = 500 + 88 and
  2,644 inland-only. The only URLs in `content/` are the FEMA source
  page and `http://localhost:8000/app/` in GitHub run instructions —
  both legitimate, neither invented.
- **No people imagery:** zero markdown images and zero `<img>` tags in
  all five drafts; every draft carries the maps/data-only (navy/teal)
  visual rule; "people" occurs only in "No images of people" and the
  "166 million people" population figure. No women/girls/feminine
  imagery or references.
- **Internal checklists current to round 10:** all five cite Red Team
  rounds 4-10 (`red_team_round4.md` through `red_team_round10.md`),
  gate the final spot-check on R10-1, and record the frozen
  `app/index.html` SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`
  matching STATUS.md. Draft banners and user-approval gates intact.
- **GitHub description lengths:** Option A is 344 characters (≤350 as
  claimed), Option B 272.

## Findings

### Fatal
None.

### Major

1. **Long LinkedIn draft still labels itself "copy-ready" at 9,618
   characters (R10-2 residual, unchanged since round 10).**
   `content/linkedin_post.md:11` reads "## Post text (copy-ready)" with
   no length warning, no mention of the 3,000-character limit, and no
   pointer to the short alternative anywhere in the file (grep for
   "short"/"3,000" returns nothing). An operator copying from this file
   into a LinkedIn post would be truncated/rejected. The short file,
   by contrast, correctly frames itself as an unchosen alternative.
   **Fix (manager, after user decision or immediately as a label):**
   retitle line 11 to e.g. "## Post text (9,618 characters — exceeds
   LinkedIn's 3,000-character post limit; article/document route only,
   pending user decision vs. `content/linkedin_post_short.md`)", or
   remove "copy-ready" until the user chooses the form. Any edit
   reopens the character count and spot-check for that file.

### Minor

1. **R10-6 rounding residual outside the short post.** The long
   LinkedIn post, Medium article, and GitHub release notes still write
   agriculture as "$4.8B (3.1%)" while the short post and README use
   $4.82B. Not wrong (4.819 → 4.8 at two significant figures) but
   inconsistent with the stated three-significant-figure rule.
   **Fix:** change "$4.8B" to "$4.82B" in those three files (StoryMaps
   gives percentages only and needs no change), or document the
   exception.
2. **Suffolk split rounding drift.** The short post uses $277.5M +
   $40.3M + $2.7M (= $320.5M); the other four drafts use $277M +
   $40.3M + $2.7M (= $320.0M) against the same ~$321M total, and $2.7M
   is two significant figures where $277.5M is four (exact agriculture
   is $2.74M). **Fix:** standardise on "$277.5M buildings + $40.3M
   population equivalence + $2.74M agriculture" everywhere, or keep
   "roughly" (already present in the long drafts) and accept the
   $0.5–1.0M rounding gap explicitly.
3. **Median unit/n not carried into the other drafts.** Only the short
   post gives "$564/resident/year (n=3,232)". The long LinkedIn,
   Medium, GitHub, and StoryMaps drafts give the unit at first mention
   but no n, and a bare "$564" at the Suffolk comparison. **Fix:** add
   "(n=3,232)" at first mention and the unit at the Suffolk mention in
   each, mirroring the short post.
4. **Checklists tie only the app hash, and conflate freeze with QA.**
   All five final checklist items record the `app/index.html` hash but
   not the `data/processed/counties.json` hash
   (`6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`
   in STATUS.md) — the R10-1/R10-3 residual — and say "gated on the
   R10-1 freeze" although the freeze is already recorded; what remains
   open is real-browser QA. **Fix:** add the counties.json hash and
   reword to "gated on R10-1 real-browser QA on the frozen snapshot".
5. **STATUS.md round-9 section is stale against the drafts.** Its
   "Next highest-value steps (round 9)" still says "LinkedIn short post
   (2,858 chars)" (STATUS.md:33) while the short post is now 2,956 and
   the round-10 header says so. Not a content-draft error, but the
   manager should refresh or delete that section so no operator works
   from the old count (R10-3 residual).
6. **"Reverses/turns over completely" overstatement survives in the
   long drafts.** Long LinkedIn headline: "the county ranking reverses
   completely"; long LinkedIn and Medium body: "the leaderboard turns
   over completely". The verified facts are zero top-100 overlap and
   Spearman ρ = −0.233 — a sharp turnover, not a complete reversal
   (ρ = −1). The short post already uses the accurate wording.
   **Fix:** mirror the short post ("changes sharply … share zero
   counties") in the long LinkedIn headline/body and Medium Finding 2.
7. **Short post omits the combined-flood component split.** It gives
   the national B/P/A split and Suffolk's split, but the $66.3B
   combined-flood and $65.3B inland totals carry no 96.4/2.9/0.7 (or
   96.5/2.9/0.7) split, against the project's rule that the split
   accompanies every EAL total. With only 44 characters of headroom
   this cannot be added without cutting elsewhere. **Fix:** either
   accept and document the exception for the short form, or trade
   ~40 characters (e.g. shorten the closing question/hashtags) to add
   "(96.4% buildings)" after $66.3B — then recount and re-audit.

## Acceptance conditions for content (this audit's scope)

1. Major 1 resolved: long draft no longer presents 9,618 characters as
   a copy-ready post; user chooses short vs. long/article/document
   (R10-2), and the chosen text is recounted/re-audited after any edit.
2. Minors 1–4 and 6 fixed or explicitly accepted; Minor 7 decided
   (document exception or edit + recount).
3. R10-1 real-browser QA and per-platform user approval remain outside
   this audit and still gate publication.

Until condition 1 holds, the long LinkedIn draft must not be posted as
a post. The short post (2,956 characters) is content-clean as audited.
