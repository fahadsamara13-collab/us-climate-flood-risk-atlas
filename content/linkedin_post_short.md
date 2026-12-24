# SUPERSEDED — unchosen alternative; final approved post is content/linkedin_post_final.md

# LinkedIn Post (SHORT alternative) — U.S. Climate & Flood Risk Atlas

> **Status:** Draft only — alternative short option, awaiting the user's decision. The long version in `content/linkedin_post.md` remains unchanged; this file does not replace it unless the user chooses the short post over the long text / article / document route. Do not publish until Rana Haddad approves the final text, links, and attachments.
> **Visual rule:** Maps and data graphics only (dark navy/teal). No images of people.
> **Data source for every figure below:** FEMA National Risk Index, December 2025 release (`data/NRI_Table_Counties.csv`), recomputed directly from the county table.
> **Length:** The copy-ready post text between the markers below is **2,955 characters** (counted programmatically with Python `len()` on the exact text between the markers, line breaks included) — within LinkedIn's 3,000-character post limit.

---

## Post text (copy-ready, between markers)

<!-- POST TEXT START -->
One hazard accounts for more modeled expected loss in the United States than the next three combined — and the county ranking changes sharply once you normalize by population.

I built the U.S. Climate & Flood Risk Atlas, an interactive GIS analysis of 18 natural hazards across 3,144 scored counties (of 3,232 U.S. counties and county-equivalents) in FEMA's National Risk Index (v1.20, December 2025; 88 territory counties are "Insufficient Data" with no overall score). Framing: a historical-baseline model, not a climate forecast — it does not project future conditions.

Flooding dominates in dollars: inland flooding alone carries modeled expected annual loss (EAL) of about $65.3 billion/year (42.5% of the $154 billion/year all-hazard total) — more than earthquake ($26.5B), hurricane ($14.2B), and tornado ($11.5B) combined. Adding coastal flooding (about $0.99B) gives my derived combined-flood sum of $66.3 billion/year, 43.1% of the $154 billion/year total — the exact sum of published values over all 3,232 counties (2,644 coastal "Not Applicable" counties are inland-only). An atlas-derived sum of two separately modeled hazards — not a single FEMA flood measure; it excludes hurricane-attributed flood damage.

EAL is not property damage alone: nationally about $108B buildings (70.4%), $40.7B population equivalence (26.5%; deaths/injuries monetized at $13.7M per fatality-equivalent), and $4.82B agriculture (3.1%).

Suffolk County, NY — where I mapped café and EV-charger suitability in Holtsville — scores at percentile rank 97.3 overall (#85 of 3,144 scored counties; FEMA rating "Relatively High"). Its inland-flood EAL is about $193M/year (#40 of 3,232 counties), and its derived combined flood EAL is about $219M/year (#33 of 3,232 counties), 68.2% of its ~$321M/year total (split: $277M buildings, $40.3M population equivalence, $2.74M agriculture). Yet per resident Suffolk is about $210/year (#3,129 of 3,232), well below the county median of $564/resident/year (n=3,232) — absolute dollars mostly measure exposure, not per-person intensity. Normalize by population and the top-100 absolute-EAL and per-capita lists share zero counties.

Modeled estimates, not measurements: FEMA publishes no confidence intervals in the county table, and county averages cannot classify a neighbourhood or property. Treat small rank gaps as noise; check local data before acting on a county figure.

Data: FEMA National Risk Index v1.20 (December 2025), recomputed by the author from the county table. This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).

Which hazard or county should I profile next?

#GIS #FloodRisk #ClimateRisk #FEMA #NationalRiskIndex #Geospatial #Resilience #SuffolkCounty
<!-- POST TEXT END -->

---

## Internal pre-publication checklist — do not publish (separated from the post text above)

- [x] Character count verified programmatically: the post text between the `POST TEXT START` / `POST TEXT END` markers is 2,955 characters by Python `len()` (line breaks included, no trailing newline), i.e. 45 characters under the 3,000-character LinkedIn limit; recount after any edit before posting
- [x] Derived from `content/linkedin_post.md` with headline figures and denominators preserved: Suffolk percentile 97.3 (#85 of 3,144 scored), inland-flood EAL $193M/year (#40 of 3,232), derived combined flood EAL $219M/year (#33 of 3,232), national combined flood $66.3B/year = 43.1% of the $154B/year total; historical-baseline-not-a-forecast framing and exact FEMA attribution/non-endorsement wording carried over verbatim
- [x] Combined-flood convention applied in this draft (Red Team-verified in rounds 4-12, `review/red_team_round4.md` through `review/red_team_round12.md`; final spot-check remains gated on the R12-1 (= R11-1) freeze — see final checklist item): combined flood EAL defined for all 3,232 counties (coastal EAL published for 588 = 500 with published score values (436 rated + 64 No Rating zero values) + 88 territory; 2,644 "Not Applicable" counties labelled inland-only); national combined total $66.3B/yr = 43.1% of $154B/yr as the exact sum of published values; Suffolk #33 of 3,232
- [ ] User decision still required: choose this short post vs. the long version in `content/linkedin_post.md` (article/document route); the long version stays as-is until the user decides
- [ ] User approval still required: user approves text and figures before any publishing
- [ ] Publication links (atlas / Medium / GitHub) added and tested only at publish time with user approval; no URL is invented in this draft
- [ ] Attachment files confirmed present and legible at mobile size; attach only chart/map versions whose footers carry denominators, the historical-baseline note, and exact FEMA attribution, with Not Applicable / Insufficient Data hazards never labelled $0
- [ ] No people imagery in any attachment (maps/data only)
- [ ] Final red-team spot-check on the frozen final text before posting, gated on the R12-1 (= R11-1) freeze: app/index.html SHA-256 `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841` and data/processed/counties.json SHA-256 `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720` as recorded in `STATUS.md`; any post-freeze edit to the app or to this text requires a new freeze, a newly recorded hash, and a re-run of the spot-check on that hash
