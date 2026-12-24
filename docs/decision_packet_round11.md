# Decision Packet, Round 11 — U.S. Climate & Flood Risk Atlas

**Status: NOT published. Nothing in this packet is approved, posted, sent, or
hosted.** This is a single decision sheet for the project owner to answer in
the main chat. Agents have made no decision on the owner's behalf. Every
recommendation below is only a recommendation, with its reasoning and costs,
so the owner can accept, modify, or reject it.

**Sources:** `STATUS.md` (round-10 manager state), `review/red_team_round10.md`
(verdict: REJECT, no fatal defect, all headline numbers independently
recomputed correct), `review/methodology_round10.md`, `docs/publish_checklist.md`,
`content/linkedin_post_short.md`.

## Where the project stands (verified, round 10)

- Data: FEMA National Risk Index v1.20 (December 2025), 3,232 county records,
  3,144 scored, 88 territory counties "Insufficient Data", 18 hazards.
- Every headline number recomputes correctly from the CSV, including Suffolk
  County, NY: overall percentile 97.3 (#85 of 3,144 scored), inland-flood
  expected annual loss (EAL) about $193M/year (#40 of 3,232), derived combined
  flood EAL about $219M/year (#33 of 3,232), national combined flood
  $66.3B/year = 43.1% of the $154B/year all-hazard total.
- Test suite 45/45, data audit PASS (465,408 cells in `counties.json`, 0 diffs).
- Frozen build: `app/index.html` SHA-256
  `3dee013b8f47beb7640da0d95a7a83921fc90659954b89eb806405ad9a75c841`;
  `data/processed/counties.json` SHA-256
  `6df20208ccedae78c89db06f4d390ecc0647ecbb3c81e7087387c3b3f6014720`.
- Two major objections remain open (R10-1, R10-2) and both are owner
  decisions, not agent work. Minor items R10-3/R10-4/R10-6 (status-surface
  consistency, test-guard scoping, rounding) are agent-fixable and need no
  owner decision; they will be closed and re-verified before any publication.
- Standing rule: no claim is published while a fatal or major objection is
  open. A major can only be cleared by evidence, or converted to an
  explicitly owner-accepted residual with the corresponding claims downgraded
  everywhere. Silence or elapsed time clears nothing.

## The six decisions (in dependency order)

### Decision 1 — R10-1 (major): real-browser QA, or accept jsdom-only evidence?

**The gap.** The frozen app has never been seen rendered in a real browser.
All QA so far is jsdom (DOM-level: structure, text, search/switching logic,
0 console errors) plus rasterised SVG. jsdom does no layout or rendering, so
nobody has observed: desktop and ~390 px mobile layout, territory inset
callouts (PR/VI/GU/MP/AS) legibility/overlap, legend legibility, the Suffolk
card as rendered, keyboard/focus/skip-link behaviour, or CDN runtime behaviour
in a browser engine. The local build could not be loaded by the managed
browser (`http://127.0.0.1:8765/...` was refused), so closing this needs a
browser-reachable URL — which means a hosting decision only the owner can make.

**Options**

- **1A. Approve temporary QA-only hosting of the frozen build.** Agents put
  the exact frozen bytes at an unlisted URL, run the real-browser pass
  (desktop + ~390 px, screenshots, keyboard checks), then remove or keep the
  URL only as the owner directs. QA hosting is separable from publication:
  approving it does **not** approve launching the atlas publicly.
  - *Consequences:* R10-1 can close by evidence — the strongest position.
    But "unlisted" is not "private": anyone with the link could view it, and
    some free hosts are effectively public. No money is spent without separate
    approval; if the only workable route costs money or requires a new
    account, agents stop and ask again. Any defect found means a fix, a new
    hash, and a re-QA before publication.
- **1B. Owner provides the URL / does the visual pass.** The owner hosts the
  build somewhere they control, or opens it locally and shares screenshots at
  desktop and phone width.
  - *Consequences:* Same evidence as 1A without agents touching hosting, but
    the checklist of states to capture (insets, legend, Suffolk card, search,
    switching, pre-load state, keyboard) is longer than a casual look; partial
    screenshots leave partial evidence.
- **1C. Accept the jsdom residual and withhold the app link (methodology
  Path B′).** Publish only static, already-inspected artefacts (article,
  charts, repo, story) and add the live app link only after a later
  real-browser pass.
  - *Consequences:* Most announcement value, none of the rendering risk. The
    interactive flagship — the strongest employer signal — is delayed, and
    copy must not imply the app was visually verified or works on mobile.
- **1D. Accept the jsdom residual and publish the app link anyway
  (methodology Path B).** Requires the named-risk acceptance, claim
  downgrades on every surface (no "visually verified", no mobile/keyboard
  claims, accessibility wording reduced to computed-check disclosure), a
  scheduled post-publication browser pass, and R10-1 recorded as
  "owner-accepted residual", never "closed".
  - *Consequences:* Fastest, weakest. The first employer click is exactly
    where an unobserved layout failure would land, on the owner's name.

**Recommendation: 1A** (fall back to 1C if no acceptable hosting route exists).
The numbers are already verified; rendering is the only unobserved layer, and
it is cheap to observe once a URL exists. 1D spends reputational capital to
save a small amount of time.

### Decision 2 — R10-2 (major): LinkedIn form — short post, long article/document, or layered?

**The facts.** LinkedIn posts are limited to 3,000 characters; articles allow
far more. The long draft (`content/linkedin_post.md`) is 9,618 characters and
cannot be a post. The short draft (`content/linkedin_post_short.md`) is now
**2,956 characters** after round-10 fixes (Suffolk buildings/population/
agriculture split added, agriculture corrected to $4.82B, median given with
unit and n) — inside the limit, but with only **44 characters of headroom**.
Two practical consequences the owner should know:

1. There is **no room to insert the GitHub/Medium/StoryMaps URLs into the
   short post body**. Links would have to go in the first comment, or the
   text must be trimmed to make room.
2. 2,956 is above the ≤2,850 safety margin methodology set for absorbing
   link/mention counting differences at paste time. Either trim ~106+
   characters, or explicitly waive the margin and verify the counter in the
   composer before posting.

**Options**

- **2A. Layered: short post + long text as a LinkedIn article (recommended by
  methodology round 10).** The short post is the feed-visible announcement
  (one main message, denominator-carrying numbers, limitation, pointer); the
  9,618-character text becomes the article where its caveats are an asset.
  Links to repo/article/story go in the first comment (already drafted) or
  the post is trimmed to fit them.
  - *Consequences:* Best discoverability plus full caveat integrity. Both
    texts need a final freeze + re-audit (any edit reopens verification),
    and the article URL must exist before the post points to it.
- **2B. Short post only (2,956 chars).** Single artefact, feed-native.
  - *Consequences:* Simplest and most likely to be seen, but the deep
    methodology/caveat layer then lives only on Medium/GitHub, and the
    44-character headroom problem (links, margin) still applies.
- **2C. Long text only, as article or document.** Full depth, no compression.
  - *Consequences:* Articles surface differently in the feed and are easier
    for employers to miss; a document/carousel version turns text into
    images, which is hostile to screen readers and to verification — both
    methodology rounds reject that route.
- **2D. Defer LinkedIn; publish other platforms first.** Legitimate if the
  owner wants the announcement last (the checklist already sequences LinkedIn
  last), but R10-2 stays open and the flagship announcement does not go out.

**Recommendation: 2A**, with links in the first comment and either a trim to
≤2,850 characters or a recorded margin waiver verified in the composer.
Whichever option is chosen, the long draft stops calling itself "copy-ready"
for a post, the checklist is updated to name the chosen file, and the final
exact text is character-counted and re-audited before posting.

### Decision 3 — R10-5 (minor, documented): accessibility residual — fix the ramps, or accept with disclosure?

**The gap.** Map/chart colour ramps have adjacent-bin contrast around
1.2–2.4:1 (app 1.41–1.95:1), a non-monotonic luminance step at the amber→red
top end, and reduced separation under colour-vision deficiency simulation.
Adjacent-bin 3:1 across 7 bins is mathematically impossible, so the current
defence is redundant encoding: numbered/ranged legend, rating words, exact
values via search/card, hatching, alt text — plus disclosure. Text contrast
is ≥5.7:1 by computation. No surface may claim "accessible",
"colourblind-safe", or "WCAG compliant" on current evidence.

**Options**

- **3A. Fix before publishing.** Replace app and chart/hero ramps together
  with a perceptually uniform, strictly monotonic, colourblind-safer
  sequential scheme; publish the measurement table; regenerate charts; new
  freeze; re-run Decision 1's browser QA on the new build.
  - *Consequences:* Removes the most criticisable visual-methodological flaw
    before employers see it, but delays the freeze and reopens chart/app
    verification. Interacts with Decision 1: fix first, then QA once.
- **3B. Accept the residual with disclosure.** Publish with the documented
  disclosure wording wherever accessibility is mentioned, no accessibility
  compliance claims anywhere, redundancy verified surface by surface, decision
  recorded with date.
  - *Consequences:* No delay. Some readers with colour-vision deficiency get
  a degraded (but redundantly encoded) map, and a knowledgeable reviewer can
  fairly criticise the ramp. Combined with 1D (no rendered evidence), this is
  the weakest publishable position, because the redundant encodings themselves
  would be unobserved.
- **3C. Fix after first publication.** Publish under 3B now, schedule 3A as
  the first follow-up with a correction note when shipped.
  - *Consequences:* Speed now, visible improvement later; the first
  impression still carries the flaw.

**Recommendation:** **3A if Decision 1A is chosen anyway** (one re-freeze, one
QA pass, strongest artefact); otherwise **3B with the disclosure**, never
silent acceptance. If the owner picks 3B, the acceptance text below names the
residual explicitly so the record is honest.

### Decision 4 — Licence

Nothing is licensed yet; no `LICENSE` file exists and none will be created
before this choice. The FEMA source data is not the owner's to relicence:
FEMA attribution and non-endorsement wording apply under every option, and
FEMA/DHS logos are never used.

**Options** (detail in `docs/publish_checklist.md` §6)

- **4A. Split licence: MIT for code + CC BY 4.0 for content/charts.**
  - *Consequences:* Each licence fits its material; reuse is easy and
    portfolio-friendly; the owner's name must travel with reused content.
    Two licence texts to maintain and label per folder. Both are irrevocable
    for copies already obtained; commercial reuse is allowed.
- **4B. MIT only, for everything.** Simple, universally recognised.
  - *Consequences:* Awkward legal fit for text/charts; reuse of charts need
    not credit the owner beyond retaining the licence notice.
- **4C. CC BY 4.0 only, for everything.** Attribution always required.
  - *Consequences:* Legally fuzzy for software reuse; some employers'
    tooling flags non-software licences on code.
- **4D. No licence / all rights reserved.** Maximum control.
  - *Consequences:* Others have no permission to reuse code or charts, which
    weakens the reproducibility signal the project is built to send. GitHub
    still permits viewing/forking under its own terms.

**Recommendation: 4A.** The owner also confirms: copyright holder name as it
should appear, year, and whether Medium/LinkedIn/StoryMaps copies carry the
same licence note (platform terms still apply there).

### Decision 5 — Raw FEMA CSV in the GitHub repo?

The raw county table (`data/NRI_Table_Counties.csv`) is ~24 MB. Options from
the publish checklist Gate 8:

- **5A. Link to the FEMA source + pin the exact file by SHA-256 + provide the
  download/reproduce steps; do not commit the raw CSV.**
  - *Consequences:* Small, fast-cloning repo; provenance is still exact
    because the recorded hash identifies the precise bytes used. Reproducing
    requires one download step, and if FEMA moves the file the link needs
    updating (the hash still proves which vintage was used).
- **5B. Commit the raw CSV to the repo.**
  - *Consequences:* One-clone reproducibility, works offline, immune to
    upstream link changes. Every clone carries ~24 MB forever (git history),
    and the repo permanently redistributes a federal dataset — permitted for
    public-domain federal data with attribution, but the owner should confirm
    they are comfortable being a redistribution point.
- **5C. Git LFS.** Keeps history light while hosting the file.
  - *Consequences:* Adds LFS quota/bandwidth limits and clone friction for
    visitors without LFS installed; complexity for a single static file.

**Recommendation: 5A.** The hash-pinned link preserves exact reproducibility
without bloating the repo; 5B is a reasonable choice if the owner values
one-clone offline reproduction over repo weight.

### Decision 6 — Per-platform publication approval

Approval for one platform does **not** imply approval for others; each must be
named. Nothing is posted, messaged, or spent without this approval in the main
chat, and only after Decisions 1–5 and the remaining gates pass. Drafts exist
for four platforms; X is not part of this package and would need its own
draft, audit, and approval.

| Platform | Account (per drafts) | What would go out | Owner also confirms |
|---|---|---|---|
| GitHub | `fahadsamara13-collab` (existing account) | Public repo + v1.0.0 release; README hero map | Repo name (draft suggests `us-climate-flood-risk-atlas`), description option, public visibility |
| Medium | `@ranahaddad2000` | Full article, 5 chart/map slots | Title (4 options in draft), tags |
| ArcGIS StoryMaps | `rana.haddad.gis` | Scenes 0–11 story, hero-map cover | Scene order/text, county-layer hosting within public-account limits |
| LinkedIn | Rana Haddad | Per Decision 2; announcement last, links to the three above | Final exact text, attachments, first comment |

**Options per platform:** approve / approve with edits (specify) / defer /
do not publish. The checklist sequence is GitHub → Medium → StoryMaps →
LinkedIn, so every announced URL is live and verified before it is linked.
Back-filling cross-links afterwards is a separate, smaller approval.
Rollback/correction mechanics per platform are already written in
`docs/publish_checklist.md` §7.

**Recommendation:** approve all four in the checklist sequence, conditional on
Decisions 1–5 landing as recommended and the final Red Team re-check passing
with no fatal/major objection open. If the owner wants a smaller first step,
GitHub + Medium alone is a coherent partial launch; LinkedIn should still go
last whenever it goes.

## What happens after the owner answers

1. Agents record the decisions verbatim in `STATUS.md` and the publish
   checklist (accepted residuals are recorded as accepted, never as closed).
2. Agent-fixable minors (R10-3, R10-4, R10-6) and any text trims from
   Decision 2 are applied; the snapshot is re-frozen with new hashes.
3. Decision 1's path is executed (browser QA evidence, or claim downgrades
   applied everywhere for 1C/1D).
4. Final Red Team re-check on the exact frozen bytes/texts. If a fatal or
   major objection survives, publication stops and the owner is told why.
5. Only then, per Decision 6, platforms are published in sequence, each URL
   verified live before the next step links to it. The owner receives the
   live URLs; agents then propose stopping the hourly manager schedule.

## Copy-ready acceptance text

The owner can copy, edit, and send either version in the main chat. **Neither
version has any effect until the owner sends it.** Deleting or changing any
line changes the approval accordingly.

### Version 1 — blank form (fill in each line)

```text
Decisions for U.S. Climate & Flood Risk Atlas (round 11 packet):
1. Browser QA (R10-1): [1A QA hosting / 1B I provide URL or screenshots /
   1C accept jsdom residual, withhold app link / 1D accept jsdom residual,
   publish app link with downgraded claims]
2. LinkedIn form (R10-2): [2A short post + article / 2B short post only /
   2C long article or document only / 2D defer LinkedIn]
   Links in first comment or trim text to fit: [first comment / trim]
   Character margin: [trim to ≤2,850 / waive margin, verify in composer]
3. Accessibility residual (R10-5): [3A fix ramps first / 3B accept residual
   with disclosure / 3C accept now, fix as first follow-up]
4. Licence: [4A MIT code + CC BY 4.0 content / 4B MIT only / 4C CC BY 4.0
   only / 4D no licence]. Copyright holder name and year: [name, year]
5. Raw CSV: [5A link + SHA-256 pin, do not commit / 5B commit the CSV /
   5C Git LFS]
6. Publish approval (each platform separately, after all gates and the
   final Red Team re-check pass):
   GitHub: [approve / approve with edits: ... / defer / no]
   Medium: [approve / approve with edits: ... / defer / no]
   ArcGIS StoryMaps: [approve / approve with edits: ... / defer / no]
   LinkedIn: [approve / approve with edits: ... / defer / no]
   Editorial: GitHub repo name [___], description option [___],
   Medium title option [___].
Nothing beyond what is marked approve above may be published, hosted
publicly, messaged, or spent on.
```

### Version 2 — the recommended bundle (send only if the owner agrees with every line)

```text
Decisions for U.S. Climate & Flood Risk Atlas (round 11 packet):
1. 1A — I approve temporary, unlisted QA-only hosting of the frozen build
   for a real-browser pass (desktop + ~390 px). This is not approval to
   launch the atlas publicly, and no money may be spent without asking me.
2. 2A — LinkedIn: short post (currently 2,956 chars) plus the long text as
   an article. Links go in the first comment. Trim the short post to
   ≤2,850 characters if it can be done without losing denominators or
   caveats; otherwise show me the exact final text before posting.
3. 3A — Fix the colour ramps (app + charts) before publishing, then
   re-freeze and run the browser QA on the new build. No "accessible" or
   "WCAG compliant" claim unless the evidence supports it.
4. 4A — MIT for code, CC BY 4.0 for content/charts. Copyright holder name
   and year as confirmed in this chat.
5. 5A — Do not commit the raw FEMA CSV; link to the FEMA source and pin the
   exact file by SHA-256 with reproduce steps.
6. I approve publishing, in the order GitHub → Medium → ArcGIS StoryMaps →
   LinkedIn, only after Decisions 1–5 are implemented and the final Red
   Team re-check passes with no fatal or major objection open. Show me the
   final exact text for each platform before it goes out. X is not approved.
Nothing beyond this may be published, hosted publicly, messaged, or spent on.
```

---

*Attribution: This product uses the Federal Emergency Management Agency's
National Risk Index dataset API or downloadable datasets but is not endorsed
by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses
derived from these data after the data have been retrieved from the Agency's
website(s).*
