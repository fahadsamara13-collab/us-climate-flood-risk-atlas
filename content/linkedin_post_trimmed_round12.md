# SUPERSEDED — basis for final approved post content/linkedin_post_final.md

# LinkedIn Post (TRIMMED alternative, round 12) — U.S. Climate & Flood Risk Atlas

> **Status:** Draft only. Trimmed alternative to `content/linkedin_post_short.md` (2,955 characters, only 45 spare), created to answer Red Team objection R11-2 (`review/red_team_round11.md`): the short post could not carry its own publish links. This version leaves headroom for links. It does not replace the short or long versions unless the user chooses it. Do not publish until Rana Haddad approves the final text, links, and attachments.
> **Visual rule:** Maps and data graphics only (dark navy/teal). No images of people.
> **Data source for every figure below:** FEMA National Risk Index, December 2025 release (`data/NRI_Table_Counties.csv`), recomputed directly from the county table.
> **Length:** The copy-ready post text between the markers below is **2,735 characters** — counted programmatically with Python `len()` on the exact text between the markers (line breaks included, no trailing newline). That is 115 characters under the ≤2,850 target and leaves **265 characters of headroom** under LinkedIn's 3,000-character post limit for link insertion at publish time (see internal checklist; recount after inserting links).

---

## Post text (copy-ready, between markers)

<!-- POST TEXT START -->
One hazard accounts for more modeled expected loss in the U.S. than the next three combined — and county rankings change sharply per resident.

I built the U.S. Climate & Flood Risk Atlas, an interactive GIS analysis of 18 hazards across 3,144 scored counties (of 3,232 counties/county-equivalents) in FEMA's National Risk Index (v1.20, December 2025; 88 territory counties have no overall score, "Insufficient Data," but their published flood EAL is included below — treat it with extra caution). It is a historical-baseline model, not a climate forecast.

Inland flooding alone: modeled expected annual loss (EAL) of about $65.3 billion/year, 42.5% of the $154 billion/year all-hazard total — more than earthquake ($26.5B), hurricane ($14.2B) and tornado ($11.5B) combined. Adding coastal flooding (~$0.99B) gives my derived combined-flood sum, $66.3 billion/year (43.1%), over all 3,232 counties (2,644 coastal "Not Applicable" counties are inland-only). A sum of two separately modeled hazards, not a single FEMA measure; it excludes hurricane-attributed flood damage.

EAL is not property damage alone: nationally ~$108B buildings (70.4%), $40.7B population equivalence (26.5%; deaths/injuries monetized at $13.7M per fatality-equivalent), $4.82B agriculture (3.1%). Combined-flood split: 96.4% / 2.9% / 0.7% in the same order.

Suffolk County, NY — where I mapped café and EV-charger suitability in Holtsville — sits at percentile rank 97.3 (#85 of 3,144 scored; "Relatively High"). Percentile = rank among counties, not probability. Inland-flood EAL ~$193M/year (#40 of 3,232); derived combined flood EAL ~$219M/year (#33 of 3,232), 68.2% of its ~$321M/year total ($277M buildings, $40.3M population equivalence, $2.74M agriculture). Per resident, though, Suffolk is ~$210/year (#3,129 of 3,232) vs. a $564/resident/year median (n=3,232): absolute dollars mostly measure exposure, not per-person intensity. The top-100 absolute and per-capita lists share zero counties.

Modeled estimates, not measurements: FEMA publishes no confidence intervals in the county table; county averages cannot classify a neighbourhood or property. Treat small rank gaps as noise and check local data before acting.

Data: FEMA National Risk Index v1.20 (December 2025), recomputed by the author from the county table. This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).

Which hazard or county should I profile next?

#GIS #FloodRisk #ClimateRisk #FEMA #NationalRiskIndex #Geospatial #Resilience
<!-- POST TEXT END -->

---

## Internal pre-publication checklist — do not publish (separated from the post text above)

- [x] Character count verified programmatically: **2,735 characters** by Python `len()` on the exact text between the `POST TEXT START` / `POST TEXT END` markers (line breaks included, no trailing newline) — ≤2,850 target met, 265 characters of headroom under the 3,000 limit for links; recount after any edit or link insertion before posting
- [x] Mandatory caveats preserved verbatim in substance: historical-baseline model, not a climate forecast; percentile = rank among counties, not probability; EAL explicitly "modeled" with national components in dollars/percent ($108B / $40.7B / $4.82B), the $13.7M fatality-equivalent rate, combined-flood split (96.4% / 2.9% / 0.7%) and Suffolk split; estimand A combined flood over all 3,232 counties with 2,644 coastal "Not Applicable" counties labelled inland-only, derived-sum labelling and hurricane-flood exclusion; no-confidence-interval and county-average caveats; exact FEMA attribution/non-endorsement wording
- [x] Suffolk figures unchanged and correct: percentile rank 97.3 (#85 of 3,144 scored), inland-flood EAL ~$193M/year (#40 of 3,232), derived combined flood EAL ~$219M/year (#33 of 3,232); national combined flood $66.3B/year = 43.1% of $154B/year
- [x] R11-6 rounding applied: Suffolk split now three significant figures throughout ($277M / $40.3M / $2.74M, was $277.5M / $40.3M / $2.7M); $4.82B retained
- [x] R11-7 (i) and (ii) now covered in-post: territory-county EAL caution added; combined-flood B/P/A split added. R11-7 (iii) GAO-26-107894 sensitivity disclosure is **not** in this post (no room without cutting a mandatory caveat) — it must be carried by the linked long-form article, or explicitly accepted by the user as a documented short-form trade-off, before publishing
- [ ] Link placeholders (internal only — **no placeholder or URL appears inside the publishable text above**, so nothing unlabelled can be posted by mistake; insert real, tested URLs only at publish time with user approval, then recount):
  - [ ] `[LINK-ATLAS]` — hosted atlas URL (does not exist yet; needs hosting decision, R11-1)
  - [ ] `[LINK-MEDIUM]` — Medium long-form article URL
  - [ ] `[LINK-GITHUB]` — GitHub repository URL
  - [ ] `[LINK-STORYMAPS]` — ArcGIS StoryMaps URL (only if the user wants it in the post rather than the first comment)
  - Budget check: 265 spare characters fits roughly two typical URLs plus labels in-post; if three or four full URLs are wanted, put the overflow in the first comment (record that decision here) rather than cutting caveats
- [ ] User decision still required: choose this trimmed post vs. the 2,955-char short post vs. the long article/document route (R11-2); user approves final text, links, and attachments before any publishing
- [ ] Attachment files confirmed present and legible at mobile size; attach only chart/map versions whose footers carry denominators, the historical-baseline note, and exact FEMA attribution, with Not Applicable / Insufficient Data hazards never labelled $0
- [ ] No people imagery in any attachment (maps/data only)
- [ ] Final red-team spot-check on the frozen final text (including inserted links) before posting, gated on the R12-1 (= R11-1) freeze: app/index.html SHA-256 `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` and data/processed/counties.json SHA-256 `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` as recorded in `STATUS.md`; any post-freeze edit to the app or to this text requires a new freeze, a newly recorded hash, and a re-run of the spot-check on that hash

### What was cut vs. `content/linkedin_post_short.md` (2,955 → 2,735 chars, net −220)

- Tightened wording throughout (e.g. "United States" → "U.S.", "natural hazards" → "hazards", "Flooding dominates in dollars:" lead-in removed, "Yet per resident" paragraph compressed, "Normalize by population and" folded into the top-100 sentence) with no figure, denominator, or caveat removed.
- Dropped one hashtag (`#SuffolkCounty`, −14 chars incl. space); the other seven retained.
- Net cut is smaller than the gross trims because two R11-7 caveats were **added** (territory-EAL caution, combined-flood split) and the explicit "Percentile = rank among counties, not probability" line was added.
