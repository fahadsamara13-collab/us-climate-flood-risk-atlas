# Content Audit, Round 10 — U.S. Climate & Flood Risk Atlas

**Scope:** `content/linkedin_post_short.md` audited character-by-character
and number-by-number against independent recomputation from
`data/NRI_Table_Counties.csv` (3,232 rows × 465 fields, SHA-256
`f6640493f6225f2bee7484c698878807299a0081a1aa163f11695f048e94ab50`);
spot-check of the other four `content/*.md` drafts for stale
"pending verification" lines and round-9 consistency.
**Audited file SHA-256:** `fe0f540a2f258d41168b24811550fe6d20286cb44501b6143e76d9d6b4e6ce31`
(6,387 chars / 6,416 bytes / 47 lines).
No file other than this report was edited. Nothing was published.

## Verdict: **PASS for the short post text** (no fatal, no major in the
publishable text; 5 minor findings, fixes reported, not applied).
Publication remains gated on the user's format choice (R9-2), real-browser
QA (R9-1), and explicit user approval — this audit does not lift any gate.

## 1. Character count — claim verified exactly

- Text between `<!-- POST TEXT START -->` and `<!-- POST TEXT END -->`
  (markers excluded, no leading/trailing newline): **2,858 characters**
  by Python `len()`, line breaks included (16 `\n`, 9 paragraphs,
  419 words). The claim at `linkedin_post_short.md:8` and `:38` is exact.
- With a trailing newline it would be 2,859; still 41 under the
  2,900 budget and 141 under LinkedIn's 3,000 limit as stated.
- **Including vs. excluding markdown: identical (2,858).** The publishable
  text contains no markdown formatting at all — no `**`, headings, links,
  or image syntax. The 12 `#` characters are 4 rank markers (#85, #40,
  #33, #3,129) and 8 literal LinkedIn hashtags, which must be kept.
  Non-ASCII characters are only `é` (café) and `—` (em dash); each counts
  as one character in `len()` and on LinkedIn.
- Any fix below must be recounted; only 42 characters of headroom remain
  against the 2,900 self-imposed budget (142 against 3,000).

## 2. Every number recomputed from the CSV — all correct

| Claim in post | Recomputed | Verdict |
|---|---|---|
| 18 natural hazards | 18 hazard prefixes (AVLN…WNTW) | ✓ |
| 3,144 scored of 3,232 counties/county-equivalents | 3,232 rows; 3,144 non-null `RISK_SCORE` | ✓ |
| 88 territory counties "Insufficient Data", no overall score | 88 rows `RISK_RATNG='Insufficient Data'` (PR 78, AS 3, MP 3, VI 3, GU 1), all with null `RISK_SCORE` but published EAL | ✓ |
| Inland flooding ≈ $65.3B/yr, 42.5% of $154B/yr | `IFLD_EALT` sum $65.272B; total `EAL_VALT` $153.755B → $154B; 42.45% → 42.5% | ✓ |
| More than earthquake ($26.5B) + hurricane ($14.2B) + tornado ($11.5B) combined; these are the next three | $26.481B + $14.200B + $11.547B = $52.227B < $65.272B; next hazard (cold wave $9.878B) confirms the ordering | ✓ |
| Coastal flooding ≈ $0.99B | `CFLD_EALT` sum over 588 published values = $0.993B | ✓ |
| Derived combined flood $66.3B/yr, 43.1% of $154B/yr, exact sum of published values over all 3,232; 2,644 coastal "Not Applicable" = inland-only | $65.272B + $0.993B = $66.265B → $66.3B; 43.10% → 43.1%; 2,644 rows `CFLD_RISKR='Not Applicable'` with null `CFLD_EALT`; 588 = 500 scored + 88 territory | ✓ |
| B/P/A split: $108B buildings (70.4%), $40.7B population equivalence (26.5%), $4.8B agriculture (3.1%) | `EAL_VALB` $108.220B/70.39%; `EAL_VALPE` $40.715B/26.48%; `EAL_VALA` $4.819B/3.13%; percentages sum to 100.0 | ✓ (see minor M3) |
| $13.7M per fatality-equivalent | `EAL_VALP` sums to 2,971.92 fatality-equivalents; × $13.7M = $40.715B = `EAL_VALPE` exactly | ✓ |
| Suffolk percentile rank 97.3, #85 of 3,144 scored, "Relatively High" | FIPS 36103 `RISK_SCORE` 97.328 → 97.3; rank 85/3,144; `RISK_RATNG='Relatively High'` | ✓ |
| Suffolk inland-flood EAL ≈ $193M/yr, #40 of 3,232 | $193.341M; rank 40/3,232 | ✓ |
| Suffolk derived combined flood ≈ $219M/yr, #33 of 3,232, 68.2% of ~$321M/yr total | $193.341M + $25.320M = $218.661M → $219M; rank 33/3,232; total $320.509M → $321M; share 68.22% → 68.2% | ✓ |
| Suffolk ≈ $210/yr per resident, #3,129 of 3,232; county median $564 | $320.509M / 1,524,969 = $210.17; rank 3,129/3,232; median of county EAL/population $563.60 → $564 | ✓ (see minor M2) |
| Top-100 absolute-EAL and per-capita lists share zero counties | Overlap = 0 (no tie at either 100th-place boundary) | ✓ (see minors M1–M2) |

Denominators: every rank carries its universe (#85/3,144 scored;
#40, #33, #3,129 all /3,232); every percentage's base ($154B/yr national
total, Suffolk's ~$321M/yr) is stated in the same sentence. The
combined-flood estimand is labelled atlas-derived, "not a single FEMA
flood measure", and explicitly excludes hurricane-attributed flood
damage — consistent with the round 4–9 convention.

## 3. Framing, attribution, banners, placeholders, imagery — pass

- **DRAFT banner:** line 1 `# DRAFT — awaiting user approval before
  publishing`; status block (line 5) states the short file does not
  replace the long version unless the user chooses it, and forbids
  publishing before Rana Haddad approves text, links, and attachments.
- **Historical-baseline framing:** present in the publishable text
  (line 17): "a historical-baseline model, not a climate forecast — it
  does not project future conditions." Correctly placed before any
  findings. (It omits the long version's basis clause "built mainly from
  past hazard records and present-day exposure" — acceptable at this
  length, not a misstatement.)
- **FEMA attribution:** line 27 is character-identical to the long
  draft's attribution (`content/linkedin_post.md:36`, minus italics
  markers), including both non-endorsement sentences verbatim.
- **Uncertainty:** "Modeled estimates, not measurements: FEMA publishes
  no confidence intervals in the county table, and county averages
  cannot classify a neighbourhood or property. Treat small rank gaps as
  noise…" — present in publishable text, not relegated to the checklist.
- **No placeholders in publishable text:** zero URLs, zero bracketed
  slots, zero TODO/TBD/PLACEHOLDER between the markers. Link/attachment
  items live only in the separated internal checklist (lines 36–46),
  correctly approval-gated with no invented URL.
- **No people/women imagery:** zero `<img>`/markdown images in the file;
  visual rule (line 6, maps/data only, dark navy/teal, no images of
  people) and checklist item (line 45) both present. The only
  person-adjacent words are "per resident/per-person" (units, not imagery).

## 4. Spot-check of the other drafts — round-9 consistency

- **No stale "pending verification" lines remain:** `grep -i pending`
  over all five `content/*.md` files returns nothing. The R8-5/R9-6
  "(pending Red Team verification)" wording is gone from
  `linkedin_post.md`, `medium_article.md`, `github_release_notes.md`,
  and `storymaps_outline.md`, matching STATUS.md's "R8-5 … FIXED round 9".
- All five drafts carry the DRAFT banner, visual rule, exact FEMA
  attribution (verified line-by-line), and approval-gated internal
  checklists; bracketed link placeholders occur only inside those
  checklists (`github_release_notes.md:131`, `linkedin_post.md:59`,
  `medium_article.md:104`, `storymaps_outline.md:97`).
- **Residual staleness (minor M5):** all five checklists still cite
  "Red Team-verified in rounds 4-8" and gate the final spot-check on the
  "R8-1 freeze" with only the `app/index.html` hash
  (`3dee013b…c841`, verified current). Round 9 has since verified the
  convention again, renumbered the gate R9-1, and STATUS.md now also
  records the `data/processed/counties.json` hash (`6df20208…4720`,
  verified current). The gate itself is intact and the quoted hash is
  true; only the round labels and the missing second hash are stale.
- `content/linkedin_post.md` still heads its 9,618-character text
  "Post text (copy-ready)" with no in-file length warning. This is the
  known open R9-2 user decision (short post vs. article/document),
  correctly flagged in STATUS.md, README.md, `docs/publish_checklist.md`,
  and the short draft's own status block — not a new defect, but the
  long draft alone would still mislead a reader who opened only it.

## 5. Minor findings (report only — no edits made)

- **M1 — Headline overstatement:** "the county ranking reverses
  completely once you normalize by population" (line 15) is stronger
  than the evidence the post itself cites (zero top-100 overlap;
  long draft: Spearman ρ = −0.233, n = 3,232 — a turnover, not a
  complete reversal). Suggested fix within budget, e.g. "the county
  leaderboard turns over completely" (same length class; recount).
- **M2 — Two denominators/units left implicit:** "county median of $564"
  lacks "/resident/year" and its n = 3,232, and "top-100 … lists"
  lacks an explicit "of 3,232" (both inferable from the preceding
  "#3,129 of 3,232", hence minor). Adding both costs ~25 characters —
  fits the 42-character headroom only if M1/M4 are not both also taken;
  prioritise the $564 unit.
- **M3 — Rounded components don't sum:** $108B + $40.7B + $4.8B =
  $153.5B vs. the stated $154B total (exact: $108.220B + $40.715B +
  $4.819B = $153.755B). "About" covers it and percentages sum to
  100.0, but the short post drops the long drafts' "components may not
  sum exactly due to rounding" note. Optional fix: "$108.2B" (+2 chars).
- **M4 — Territory-EAL caution dropped:** the combined-flood sum
  includes the 88 territory counties, whose coastal rating is
  "Insufficient Data"; every longer draft adds "their EAL should be
  treated with extra caution", the short post does not. It does state
  the 88 have no overall score and that the sum is of published values,
  so this is an omission of caution, not a false claim. A 31-character
  parenthetical would fit the 2,900 budget if M2 is trimmed.
- **M5 — Checklist round labels stale in all five drafts** (see §4):
  update "rounds 4-8" → "rounds 4-9", "R8-1 freeze" → "R9-1 freeze",
  and add the `counties.json` SHA-256 alongside the app hash in the
  final spot-check item. Internal text only; no publishable impact.

## Conclusion

The short post is **numerically exact, correctly denominated,
correctly framed, and genuinely 2,858 characters** — it satisfies the
re-audit acceptance R9-2 demanded for whichever LinkedIn form is chosen,
subject to the minor wording fixes above (each requiring a recount) and
to the unchanged external gates: user format choice, R9-1 real-browser
QA, final spot-check on the frozen hashes, and explicit user approval
before anything is posted.
