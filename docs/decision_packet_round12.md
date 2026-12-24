# Decision Packet, Round 12 — U.S. Climate & Flood Risk Atlas

**Status: NOT published. Nothing approved, posted, sent, or hosted.**
Supersedes `docs/decision_packet_round11.md` (which Red Team round 12,
R12-3, found was a round-10 document under a round-11 name).

## Verified state (round 12, 6 agents + manager fixes)
- FEMA NRI v1.20 (Dec 2025): 3,232 records, 3,144 scored, 88 territory
  "Insufficient Data", 18 hazards. Every headline number recomputed
  correct from CSV by Red Team and data audit (PASS, 8,640 sampled cells,
  0 diffs): Suffolk 97.3 (#85/3,144), inland flood ~$193M (#40/3,232),
  combined flood ~$219M (#33/3,232), national combined $66.3B = 43.1%.
- Suite 45/45; static accessibility audit PASS (contrast AA, skip link,
  focus, ARIA) — but that is not a real-browser pass.
- Frozen hashes unchanged: app `3dee013b…c841`, counties.json
  `6df20208…4720`.
- Manager fixes after Red Team round 12: Suffolk split $277M/$40.3M/
  $2.74M (3 s.f.) everywhere publishable, "reverses entirely/completely"
  softened, round pointers in README/checklist updated to round 12,
  short post now 2,955 chars, long draft recounts to 9,618 chars.

## Decisions needed from owner (in dependency order)
1. **R12-1 (major) Real-browser QA:** approve temporary QA-only hosting
   of the frozen build (unlisted URL, separable from publication) so
   Tier-A desktop + ~390px checks can run; OR provide URL/screenshots;
   OR explicitly accept jsdom/static-only residual with claims downgraded.
   Recommendation: QA hosting.
2. **R12-2 (major) LinkedIn form:** (a) trimmed post
   `content/linkedin_post_trimmed_round12.md` (2,735 chars, 265 chars
   link headroom, carries territory + B/P/A caveats, but GAO disclosure
   must ride in the linked long article or be an accepted waiver);
   (b) short post 2,955 chars, links in first comment; (c) long text
   (9,618 chars) as article/document. Recommendation: (a) + long article.
3. **Accessibility residual:** accept documented residual or require
   Tier-B checks before any "accessible" claim. Recommendation: accept
   residual, make no accessibility claim.
4. **Licence** for the repo; 5. **raw CSV inclusion**; 6. **per-platform
   publish approval** (LinkedIn/Medium/GitHub/ArcGIS/X separately).

No claim publishes while a fatal/major objection is open.
