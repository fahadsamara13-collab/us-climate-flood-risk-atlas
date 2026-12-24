# APPROVED FOR PUBLISHING — owner approved 2026-12-24, not yet published

# LinkedIn Post (FINAL short form) — U.S. Climate & Flood Risk Atlas

> **Status:** Approved final short post. Based on the trimmed round-12
> version (2,735 chars) with the GAO-26-107894 flag added in-post and
> prose-only trims; no figure, denominator, or caveat removed.
> **Length:** 2,681 characters by Python `len()` (Unicode code
> points, line breaks included, no trailing newline) — 319 characters
> of headroom under LinkedIn's 3,000 limit for inserted links. Recount
> after inserting real URLs; the in-composer counter is ground truth.
> If links do not fit, they go in the first comment; caveats never move.
> **Visual rule:** Maps and data graphics only (dark navy/teal). No
> images of people. Attach hero map first, then hazard chart, Suffolk
> profile, and the two normalization charts, with alt text.
> **First comment:** verified GitHub / Medium / StoryMaps URLs plus
> FEMA source citation.

---

## Post text (copy-ready, between markers)

<!-- POST TEXT START -->
One hazard exceeds the next three in modeled U.S. expected loss — and rankings change sharply per resident.

I built the U.S. Climate & Flood Risk Atlas: 18 hazards across 3,144 scored counties (of 3,232) in FEMA's National Risk Index (v1.20, December 2025; 88 territory counties have no overall score, "Insufficient Data," but their published flood EAL is included — extra caution). Historical baseline, not a climate forecast.

Inland flooding alone: modeled expected annual loss (EAL) of about $65.3 billion/year, 42.5% of the $154 billion/year all-hazard total — more than earthquake ($26.5B), hurricane ($14.2B) and tornado ($11.5B) combined. Adding coastal flooding (~$0.99B) gives my derived combined-flood sum: $66.3 billion/year (43.1%) over all 3,232 counties (2,644 coastal "Not Applicable" counties are inland-only) — two separately modeled hazards summed, excluding hurricane-attributed flood damage.

EAL is not property damage alone: nationally ~$108B buildings (70.4%), $40.7B population equivalence (26.5%; deaths/injuries monetized at $13.7M per fatality-equivalent), $4.82B agriculture (3.1%). Combined-flood split: 96.4% / 2.9% / 0.7% in the same order.

Suffolk County, NY sits at percentile rank 97.3 (#85 of 3,144 scored; "Relatively High"). Percentile = rank among counties, not probability. Inland-flood EAL ~$193M/year (#40 of 3,232); derived combined flood EAL ~$219M/year (#33 of 3,232), 68.2% of its ~$321M/year total ($277M buildings, $40.3M population equivalence, $2.74M agriculture). Per resident, though, Suffolk is ~$210/year (#3,129 of 3,232) vs. a $564/resident/year median (n=3,232): absolute dollars mostly measure exposure, not per-person intensity. The top-100 absolute and per-capita lists share zero counties.

GAO (GAO-26-107894) found FEMA did not consistently use sensitivity analyses or explain how to apply NRI results with other tools; treat ranks as screening, not decisions.

Modeled estimates, not measurements: FEMA publishes no confidence intervals in the county table; county averages cannot classify a neighbourhood or property. Treat small rank gaps as noise; check local data before acting.

Data: FEMA National Risk Index v1.20 (December 2025), recomputed by the author from the county table. This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).

Which hazard or county should I profile next?

#GIS #FloodRisk #ClimateRisk #FEMA #NationalRiskIndex #Geospatial #Resilience
<!-- POST TEXT END -->

---

## Internal checklist — do not publish

- [ ] Insert verified live URLs only (GitHub, Medium, StoryMaps) in
  post if recount stays <= 3,000, else first comment; recount recorded
- [ ] Attachments in order with alt text; footers carry denominators,
  historical-baseline note, exact FEMA attribution
- [ ] No app-layout/mobile/accessibility claim added at posting time
  (residual acceptance: `docs/publish_approval.md`)
