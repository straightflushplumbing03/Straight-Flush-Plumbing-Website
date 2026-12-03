# Straight Flush Plumbing & Leak Detection — Local Domination System

Operating system for owning Map Pack, organic, and AI recommendations in **Dana Point, San Clemente, Laguna Niguel** for general plumbing **and** leak detection.

## Locked facts (verified from the live site + project memory)

| Field | Value |
|---|---|
| Business name (exact) | Straight Flush Plumbing & Leak Detection |
| Slogan | Always A Safe Bet |
| Phone | (949) 374-6524 · `+1-949-374-6524` |
| Address | 78 Cameray Heights, Laguna Niguel, CA 92677 |
| Website | https://straightflushplumbing.com/ |
| Email | straightflushplumbing03@gmail.com |
| Owner / lead tech | Lance Badgwell |
| GBP profile link | https://share.google/WcJBYE3uu5FsppBTR |
| Yelp | https://www.yelp.com/biz/straight-flush-plumbing-and-leak-detection-laguna-niguel-3 |
| Services live on site | Slab leak detection, acoustic/electronic leak detection, PEX repiping, water heaters, drains, plumbing repair |
| Target cities | Dana Point, San Clemente, Laguna Niguel |

## Missing inputs — answer once, then I proceed with defaults

Reply with whatever you have; blanks get best-practice placeholders and are flagged `[CONFIRM]` in every file.

1. **CSLB license number** + expiration (not published anywhere on the site today — this is a trust gap).
2. **GBP status**: verified? who owns it? is the street address hidden (service-area business) or shown?
3. **Current Google review count and star rating**; Yelp count.
4. **Field-service software**: Jobber / Housecall Pro / ServiceTitan / Workiz / paper?
5. **Who answers the phone** (owner, answering service, voicemail) and whether you use tracking numbers.
6. **Service radius**: do you actually serve San Juan Capistrano, Capistrano Beach, Monarch Beach, Laguna Beach, Aliso Viejo?
7. **Capacity**: jobs/week you can absorb, average ticket, after-hours coverage.
8. **Budget for tools**: $0 / ~$200/mo / ~$500/mo.
9. **Technician names + photos** available for GBP and review scripts.
10. **Insurance/restoration referral partners** (useful for citations + links).

## Deliverable index

| # | File | Status |
|---|---|---|
| 1 | `01-gbp-blueprint.md` | shipped |
| 2 | `02-review-engine.md` + `assets/review-tracking.csv` | shipped |
| 3 | `03-website-ia.md` | shipped |
| 4 | `04-citations-nap.md` + `assets/citation-audit.csv` | shipped |
| 5 | `05-ai-visibility.md` + `assets/ai-visibility-log.csv` | shipped |
| 6 | `06-90-day-calendar.md` | shipped |
| 7 | `07-dashboard.md` | shipped |
| 8 | `08-competitive-gap.md` | shipped |
| 9 | `09-automation-layer.md` + `scripts/` | shipped |
| 10 | `10-maintenance-sop.md` | shipped |

## Scripts

Run from this folder:

```bash
python3 scripts/monthly_report.py --days 30      # writes reports/monthly-scorecard-<date>.md
python3 scripts/citation_check.py               # live NAP check; blocked pages = UNMEASURED
python3 scripts/citation_check.py --offline     # no network; pipeline test
```

Both are stdlib-only. Missing data is reported as `UNMEASURED`, never as zero.

## Impact ranking (do in this order)

Scored 1–10 for expected effect on Map Pack position + AI recommendation frequency. Effort is owner-hours.

| Rank | Lever | Impact | Effort | Why |
|---|---|---|---|---|
| 1 | Review velocity: 15–25 new Google reviews/mo with service+city language | 10 | 1 hr/wk | Recency + volume + keyword-rich reviews are the strongest controllable local signal and the main thing AI engines quote |
| 2 | Kill duplicate entities (`*.base44.app`, `wixsite.com`, `flush-pro-flow`) | 9 | 2 hrs | Live self-canonical duplicates split trust and confuse AI entity resolution |
| 3 | GBP category stack + full services menu + service areas | 9 | 1 hr | Relevance; a leak-detection secondary category is the cheapest leak ranking win available |
| 4 | Weekly GBP posts (2/wk) + fresh geo-tagged photos | 7 | 30 min/wk | Activity + prominence; feeds AI Overviews with citable service facts |
| 5 | One real page per service×city (Dana Point / San Clemente / Laguna Niguel × leak detection first) | 8 | 12 hrs | Captures "[service] [city]" queries the Map Pack cannot fully cover |
| 6 | NAP consistency across 40+ citations | 7 | 6 hrs then 1 hr/qtr | Prominence + entity trust |
| 7 | Review replies within 24h (all ratings) | 6 | 20 min/wk | Response rate is visible to users and to AI summarizers |
| 8 | Schema: LocalBusiness + Service + FAQPage + Review on money pages | 6 | 4 hrs | Machine-readable entity facts |
| 9 | AI-citation assets: process page, proof page, pricing-transparency page | 7 | 6 hrs | What Gemini/ChatGPT/Perplexity actually cite |
| 10 | Paid acceleration (LSA, call-only ads) | 5 | budget | Only after 1–7 are running |

## The three-city thesis

- **Laguna Niguel** = home turf. Proximity advantage is already yours. Win every "plumber Laguna Niguel" and "slab leak Laguna Niguel" query and use it as the proof base.
- **Dana Point** = coastal housing stock (older copper under slab, salt air, hillside slabs). Angle: coastal-savvy diagnosis, not generic plumbing.
- **San Clemente** = largest single-family footprint of the three, older tracts + Forster Ranch / Talega. Angle: Spanish-style slab homes, long runs, hard water.

Leak detection is the wedge: higher ticket, less price-shopped, and the incumbents in these three cities are general plumbers with weak leak-specific content.
