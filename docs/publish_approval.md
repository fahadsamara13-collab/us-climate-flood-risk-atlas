# Publish approval and residual acceptance — 2026-12-24

Owner decision recorded from the main chat on 2026-12-24: publish the
U.S. Climate & Flood Risk Atlas on every platform (GitHub, Medium,
ArcGIS StoryMaps, LinkedIn, and X if the account check allows), using
the short LinkedIn post form, accepting the jsdom/static QA evidence
with no temporary hosting for real-browser visual QA.

## Decisions applied to this package

- **LinkedIn form:** short post. Final text:
  `content/linkedin_post_final.md` (2,681 characters by Python `len()`,
  Unicode code points, line breaks included, no trailing newline;
  319 characters of headroom under the 3,000 limit for inserted links;
  recount after link insertion, in-composer counter is ground truth).
  The GAO-26-107894 flag is in-post; full GAO treatment rides in the
  linked Medium article / long text. Links go in the post if they fit
  after recount, otherwise in the first comment — caveats never move.
- **Licence (split):** MIT for code (`LICENSE`), CC BY 4.0 for written
  content, charts, and maps (`LICENSE-CONTENT.md`), both
  Copyright (c) 2026 Rana Haddad.
- **Raw data:** the raw FEMA county CSV (and zip/dictionary/metadata
  downloads) are NOT committed or redistributed. `.gitignore` excludes
  them; the README links the FEMA source page and records the exact
  file, version, and SHA-256 used, so reproduction starts from FEMA.
- **Editorial choices:** GitHub repo `us-climate-flood-risk-atlas`,
  description Option A, topics as drafted; Medium title option 1,
  subtitle and tags as drafted (no "Climate Change" tag); StoryMaps
  title/subtitle/scenes as outlined; hero map
  `assets/charts/national_risk_percentile_map.png` first everywhere.

## Accepted residual: no real-browser visual QA (R13-1)

Accepted by the owner, not closed by evidence. The interactive app is
implemented and DOM-tested (jsdom: 3,232 paths, 0 console errors,
search/switching/Suffolk card checks) with a static accessibility
audit (45/45 tests; computed text contrast >= 5.7:1; ARIA/keyboard
handlers present in source). It has **not** been seen rendered in a
real browser. Unobserved set: desktop and ~390 px rendered layout;
territory inset legibility; legend legibility; Suffolk card rendering;
search/switching repaint; pre-load state; CDN runtime behaviour;
keyboard/focus/skip-link operation; forced-colors and reduced-motion
rendering; screen-reader behaviour.

Claim downgrades applied: no surface claims the app is visually
verified/tested, works on mobile, is keyboard accessible, accessible,
colourblind-safe, or WCAG compliant. Where the app is described, use:
"Interactive atlas (beta): built and DOM-tested; real-browser visual
QA is still pending, so layout on some screens may be imperfect — the
audited numbers and methods are in the linked article." Any reader
report of a layout-breaking defect triggers link removal/annotation
until fixed and re-QA'd; acceptance lapses on any app/data byte change.

## Accepted residual: accessibility (R13-6 / R9-5, D1-D6)

Accepted by the owner, not closed. Colour is not the only encoding
(numbered legend, rating words, exact values via search/card), but the
map ramp is not colourblind-safe as a standalone encoding (adjacent
contrast ~1.2-2.4:1, non-monotonic luminance at the top end) and no
WCAG conformance is claimed; text contrast passes AA by computation.
Static-audit items D1-D6 (skip-link target hidden pre-load; aria-live
vs alert role; undocumented Enter-chooses-first-match; mouse-only
county shapes with keyboard via search; suite log label; disabled-state
contrast ~3.4-3.7:1) are carried as documented residuals; runtime
behaviour is unverified until a real-browser/screen-reader pass.
