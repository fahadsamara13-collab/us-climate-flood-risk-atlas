# SUPERSEDED — unchosen round-14 alternative; approved final post is content/linkedin_post_final.md

# LinkedIn Post (FINAL, round 14) — U.S. Climate & Flood Risk Atlas

> **Status:** Final short-post package, prepared 2026-12-24 after the owner's
> decisions of the same date: (1) the short LinkedIn post is approved as the
> form, and (2) jsdom/static-only QA is accepted with no temporary hosting
> for visual QA. This file is the publish-ready text plus first comment,
> attachment order, and internal checklist. **Nothing here is published.**
> Publishing still requires the owner's explicit approval naming LinkedIn
> (and each other platform separately) in the main chat.
> **Base text:** `content/linkedin_post_trimmed_round12.md` (2,735 chars),
> which round-13 evidence showed dominates `content/linkedin_post_short.md`
> (2,955 chars; omits the territory-EAL caution, the combined-flood
> buildings/population/agriculture split, and any GAO disclosure).
> **Visual rule:** Maps and data graphics only (dark navy/teal). No images
> of people.
> **Data source for every figure below:** FEMA National Risk Index v1.20,
> December 2025 (`data/NRI_Table_Counties.csv`), recomputed directly from
> the county table. Every number was re-checked against the verified
> headlines in `STATUS.md` (round 13) for this round; see verification
> notes in the internal checklist.
> **Length:** The copy-ready post text between the markers below is
> **2,949 characters** — counted programmatically with Python `len()` on
> the exact text between the markers (line breaks included, no trailing
> newline). That meets the ≤2,950 target and leaves **51 characters of
> headroom** under LinkedIn's 3,000-character post limit.
> **GAO disclosure: IN the post.** A compressed GAO-26-107894 flag
> (171 chars) was added to the limitations paragraph, plus a 42-char
> pointer to the first comment, for a total addition of 214 chars over
> the trimmed base (2,735 + 214 = 2,949). No mandatory caveat was cut to
> pay for it. The full GAO disclosure (both findings + DHS
> non-concurrence) is in the first-comment draft below and in the linked
> long-form article, per the disclosure-placement standard in
> `review/methodology_round13.md` §4.2–4.3 (Class-2 flag in-post, full
> treatment one click away). Flag wording uses "did not consistently
> **use** sensitivity analyses" (matching the long-form/Medium wording)
> rather than the round-13 proposed "publish"; the omitted tail
> ("to verify outputs or inform significant methodology changes") is
> carried in full in the first comment.
> **Link mechanics: all links in the first comment, none in the post.**
> The 51-char headroom cannot carry labelled URLs for GitHub + Medium +
> StoryMaps, and splitting links between post and comment would strand
> readers. The post therefore ends its limitations paragraph with
> "Full disclosure and links: first comment." No URL or placeholder
> appears inside the post text, so nothing unlabelled can be posted by
> mistake. Placeholders live only in the first-comment draft and the
> internal checklist below, clearly marked.
> **UI-claim downgrade (owner-accepted jsdom/static-only QA, no hosting):**
> The post makes **no** responsive, mobile, accessible, WCAG, or
> browser-tested claim, and none may be added at publish time. The single
> retained word is "interactive" in "an interactive GIS analysis":
> justified because jsdom runs of the frozen build verified the DOM-level
> interactions themselves (county search, hazard/metric switching,
> Suffolk card, 3,232 map paths, 0 console errors — rounds 9–10 QA), so
> the existence of working interaction logic is evidenced; what is
> **not** evidenced is rendered layout in a real browser, and the post
> claims nothing about layout, devices, or accessibility. If the atlas
> app is not reachable from the first-comment links at publish time,
> drop "interactive" before posting (that edit only shortens the post;
> recount anyway per the rule in the checklist).

---

## Post text (copy-ready, between markers)

<!-- POST TEXT START -->
One hazard accounts for more modeled expected loss in the U.S. than the next three combined — and county rankings change sharply per resident.

I built the U.S. Climate & Flood Risk Atlas, an interactive GIS analysis of 18 hazards across 3,144 scored counties (of 3,232 counties/county-equivalents) in FEMA's National Risk Index (v1.20, December 2025; 88 territory counties have no overall score, "Insufficient Data," but their published flood EAL is included below — treat it with extra caution). It is a historical-baseline model, not a climate forecast.

Inland flooding alone: modeled expected annual loss (EAL) of about $65.3 billion/year, 42.5% of the $154 billion/year all-hazard total — more than earthquake ($26.5B), hurricane ($14.2B) and tornado ($11.5B) combined. Adding coastal flooding (~$0.99B) gives my derived combined-flood sum, $66.3 billion/year (43.1%), over all 3,232 counties (2,644 coastal "Not Applicable" counties are inland-only). A sum of two separately modeled hazards, not a single FEMA measure; it excludes hurricane-attributed flood damage.

EAL is not property damage alone: nationally ~$108B buildings (70.4%), $40.7B population equivalence (26.5%; deaths/injuries monetized at $13.7M per fatality-equivalent), $4.82B agriculture (3.1%). Combined-flood split: 96.4% / 2.9% / 0.7% in the same order.

Suffolk County, NY — where I mapped café and EV-charger suitability in Holtsville — sits at percentile rank 97.3 (#85 of 3,144 scored; "Relatively High"). Percentile = rank among counties, not probability. Inland-flood EAL ~$193M/year (#40 of 3,232); derived combined flood EAL ~$219M/year (#33 of 3,232), 68.2% of its ~$321M/year total ($277M buildings, $40.3M population equivalence, $2.74M agriculture). Per resident, though, Suffolk is ~$210/year (#3,129 of 3,232) vs. a $564/resident/year median (n=3,232): absolute dollars mostly measure exposure, not per-person intensity. The top-100 absolute and per-capita lists share zero counties.

Modeled estimates, not measurements: FEMA publishes no confidence intervals in the county table; county averages cannot classify a neighbourhood or property. Treat small rank gaps as noise and check local data before acting. GAO (GAO-26-107894) found FEMA did not consistently use sensitivity analyses or explain how to apply NRI results with other tools; treat ranks as screening, not decisions. Full disclosure and links: first comment.

Data: FEMA National Risk Index v1.20 (December 2025), recomputed by the author from the county table. This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).

Which hazard or county should I profile next?

#GIS #FloodRisk #ClimateRisk #FEMA #NationalRiskIndex #Geospatial #Resilience
<!-- POST TEXT END -->

---

## First comment (copy-ready except marked link slots — post immediately after the post, same approval)

<!-- FIRST COMMENT START -->
Full methods, data, and disclosure for the post above:

• Code, data, and reproducibility (GitHub): [LINK-GITHUB — REPLACE WITH VERIFIED LIVE URL AT PUBLISH TIME; DO NOT POST THIS PLACEHOLDER]
• Long-form article with full methods and sensitivity analysis (Medium): [LINK-MEDIUM — REPLACE WITH VERIFIED LIVE URL AT PUBLISH TIME; DO NOT POST THIS PLACEHOLDER]
• Map story (ArcGIS StoryMaps): [LINK-STORYMAPS — REPLACE WITH VERIFIED LIVE URL AT PUBLISH TIME; DO NOT POST THIS PLACEHOLDER]

Data citation: FEMA National Risk Index, v1.20 (December 2025), county table (3,232 counties/county-equivalents; 3,144 scored, 88 territory counties "Insufficient Data" for the composite score). All figures in the post were recomputed by the author from that table. Historical baseline, not a climate forecast.

Oversight disclosure: The U.S. Government Accountability Office (GAO-26-107894, September 2026) found that FEMA did not consistently use sensitivity analyses to verify National Risk Index outputs or inform significant methodology changes, and did not explain how users should apply NRI results with other tools; DHS did not concur with the sensitivity-analysis recommendation. In response, this atlas runs its own choice-sensitivity analysis (alternative normalizations, flood-only vs. all-hazard scope, buildings-only / half / double the $13.7M-per-fatality-equivalent convention), uses screening-only language, and keeps denominators and buildings/population-equivalence/agriculture splits attached to every claim. It cannot propagate FEMA model uncertainty that FEMA does not publish (no confidence intervals in the county table), and it does not validate FEMA's hazard models against independent loss data. Treat ranks as screening, not decisions, and check local data before acting.

Attribution: This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
<!-- FIRST COMMENT END -->

Notes on the first comment (internal, do not publish):

- The three `[LINK-…]` slots are placeholders only. No URL is invented
  here; each slot is filled only with a URL verified live (logged-out)
  after that platform's own publish approval, per
  `docs/publish_checklist.md` §3/§5. If a platform is not approved or not
  yet live, delete that bullet rather than posting a placeholder or a
  guessed URL.
- No atlas-app link slot is included: the owner accepted jsdom/static-only
  QA with no hosting, so no hosted app URL is promised. Add an app link
  only if hosting is separately approved and the URL is verified live.
- The GAO paragraph is the full disclosure (both findings + DHS
  non-concurrence + atlas response + what it cannot do); the same full
  treatment must be live in the linked long-form article before the post
  goes out — a pointer to a caveat that does not exist yet is a defect
  (`review/methodology_round13.md` §4.2).

---

## Attachment order and alt text (from `docs/publish_checklist.md` §4 — hero map first)

Attach only versions whose footers carry denominators, the
historical-baseline note, and exact FEMA attribution, with
Not Applicable / Insufficient Data never labelled $0. Maps/data only,
dark navy/teal, no people imagery.

1. **Hero map (first)** — `assets/charts/national_risk_percentile_map.png`
   Alt text: "Choropleth map of the United States showing FEMA National Risk Index overall risk percentile for 3,144 scored counties (88 Insufficient Data counties shown as no-data), with the highest percentile scores concentrated in California, Texas, Florida, and major metropolitan areas. Historical baseline, not a climate forecast."
2. **Hazard EAL chart** — `assets/charts/national_eal_by_hazard.png`
   Alt text: "Bar chart of modeled expected annual loss by hazard for all 3,232 counties, inland flooding highlighted at about $65.3 billion per year (42.5% of the $154 billion all-hazard total), ahead of earthquake, hurricane, and tornado. Expected annual loss includes buildings, population equivalence, and agriculture. Historical baseline, not a climate forecast."
3. **Suffolk County panel** — `assets/charts/suffolk_hazard_profile.png`
   Alt text: "Suffolk County, New York hazard profile: total modeled expected annual loss about $321 million per year, of which derived combined flooding is about $219 million (68.2%, rank 33 of 3,232 counties), split across buildings, population equivalence, and agriculture. County average only; cannot classify a neighbourhood or property."
4. **Normalization charts (pair, in this order)** —
   `assets/charts/norm_concentration_curve.png`, then
   `assets/charts/norm_rank_shift.png`
   Alt text (concentration): "Concentration curve showing modeled expected annual loss concentrated in a small share of the 3,232 counties, so absolute-dollar rankings mostly measure exposure."
   Alt text (rank shift): "Rank-shift chart comparing county rankings by absolute expected annual loss versus loss per resident across 3,232 counties; the two top-100 lists share zero counties. Suffolk County ranks near the top in absolute dollars but about 3,129th of 3,232 per resident."

Not attached to the LinkedIn post (per checklist §4):
`national_flood_eal_map.png` is an alternative hero only (never both
heroes); `sensitivity_rank_scatter.png` and
`risk_rating_distribution.png` are not attached;
`top_counties_eal.png` must never be posted alone without a normalized
counterpart and EAL split — default is to omit it.

---

## Internal checklist — do not publish

### Owner decisions applied in this round (2026-12-24)

- [x] Short LinkedIn post approved by owner → this final short version is
  the chosen form (based on the trimmed draft, the round-13-dominant
  short text).
- [x] jsdom/static-only QA accepted by owner, no temporary hosting →
  visual-QA objection closed as owner-accepted residual (not as
  evidence); UI claims downgraded accordingly (see header note): no
  responsive/mobile/accessible/WCAG/browser-tested claim anywhere in
  this package; "interactive" retained with the stated jsdom-DOM
  justification and a drop-if-unreachable condition. Do not re-request
  hosting for QA.
- [x] GAO-26-107894 compressed flag fits in-post (2,949 ≤ 2,950 target)
  without cutting any mandatory caveat → GAO is IN the post; full
  disclosure in first comment + linked long form. No trade-off waiver
  needed.
- [x] Link mechanics decided: all links in first comment (51-char
  headroom cannot carry labelled URLs); post carries the pointer
  sentence. Placeholders only in first-comment draft/checklist, marked.

### Superseded alternatives (owner choice — retained, not deleted)

- `content/linkedin_post_short.md` (2,955 chars) — **superseded by owner
  choice** of the short form as realised in this final version; it omits
  the territory caution, flood B/P/A split, and GAO flag. Do not publish.
- `content/linkedin_post_trimmed_round12.md` (2,735 chars) — superseded by
  this round-14 final (same text + GAO flag + first-comment pointer).
  Retained as the audited base. Do not publish as-is (no GAO flag).
- `content/linkedin_post.md` (long draft, 10,326 chars) — **superseded as
  a post** by owner choice (over the 3,000-char post limit); retained as
  the linked long-form article source carrying the full GAO disclosure.
  Publish only as an article/document, only with its own approval.

### Verification done this round

- [x] Character count verified programmatically: **2,949 characters** by
  Python `len()` on the exact text between the `POST TEXT START` /
  `POST TEXT END` markers (line breaks included, no trailing newline);
  ≤3,000 hard limit and ≤2,950 target both met; 51 chars headroom.
- [x] Every number checked against `STATUS.md` verified headlines
  (round 13): 3,144 scored / 3,232 total / 88 Insufficient Data; inland
  flood $65.3B = 42.5% of $154B; combined flood $66.3B = 43.1% over all
  3,232; Suffolk percentile 97.3 (#85 of 3,144), inland flood ~$193M
  (#40 of 3,232), combined flood ~$219M (#33 of 3,232), 68.2% of ~$321M,
  per-resident ~$210 (#3,129 of 3,232) vs. $564 median (n=3,232). Split
  figures carried from the round-13-audited trimmed draft (content audit
  round 13: no numeric error): national $108B / $40.7B / $4.82B
  (70.4% / 26.5% / 3.1%), $13.7M per fatality-equivalent, combined-flood
  split 96.4% / 2.9% / 0.7%, Suffolk split $277M / $40.3M / $2.74M,
  earthquake $26.5B / hurricane $14.2B / tornado $11.5B, coastal ~$0.99B,
  2,644 coastal "Not Applicable" counties.
- [x] Mandatory caveats all present in-post: territory-EAL extra caution;
  historical-baseline model, not a climate forecast; derived-sum
  labelling + hurricane-attributed flood exclusion; buildings /
  population-equivalence / agriculture splits (national, combined-flood,
  Suffolk); percentile = rank among counties, not probability;
  no-confidence-interval caveat; county averages cannot classify a
  neighbourhood or property; exact FEMA attribution/non-endorsement
  wording verbatim from the trimmed draft; GAO flag in-post.
- [x] No banned UI claim in post text (responsive / mobile / accessible /
  WCAG / browser-tested all absent); no people imagery in attachments;
  no placeholder or URL inside the post text.

### What remains

- [ ] **Per-platform publish approval from the owner in the main chat —
  the only remaining decision for this LinkedIn package.** Approval must
  name LinkedIn explicitly; approval for one platform does not imply
  approval for GitHub / Medium / StoryMaps / X, each of which needs its
  own approval, and the first-comment link bullets may only be filled
  with URLs verified live after those approvals.
- [ ] Separate owner decisions still open for the wider publish sequence
  (not blockers for this post text, but gates for other platforms per
  `docs/publish_checklist.md`): accessibility residual acceptance,
  licence choice, raw-CSV inclusion. Recorded here so they are not lost;
  this file does not decide them.
- [ ] At publish time only: fill first-comment link slots with verified
  live URLs (or delete bullets for unapproved/unlive platforms), attach
  images in the order above with the alt text above, post, immediately
  add the first comment, verify live at mobile size.
- [ ] **Recount rule:** any edit to the post text — including inserting
  any URL in-post against the mechanics decided here — requires a fresh
  Python `len()` count of the exact final string before posting; the
  result must be ≤3,000. Maximum in-post insertion budget as frozen:
  **51 characters total** (URLs + labels + spaces combined); anything
  larger must go in the first comment or be paid for by trimming prose,
  never by cutting a mandatory caveat. Any post-freeze edit also
  requires a Red Team spot-check of the changed string before posting.
