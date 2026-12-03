# 07 — Tracking Dashboard Specification

**North star:** booked jobs and revenue by source. Everything else is a leading indicator.

**Rule:** if a metric cannot be tied to a call or a booked job, it goes on page 2 of the dashboard, not page 1.

---

## 1. Page 1 — the only numbers the owner checks weekly

| # | Metric | Definition | Source | Pull method | Frequency | 90-day target |
|---|---|---|---|---|---|---|
| 1 | Calls from GBP | Calls initiated from the profile | GBP Performance | Manual export or API | Weekly | +30% vs baseline |
| 2 | Website leads | Form submits + calls from site | GA4 + CallRail | GA4 events | Weekly | +40% |
| 3 | Booked jobs | Jobs on the calendar | CRM / Jobber / HCP | Export | Weekly | +25% |
| 4 | Revenue | Sum of invoiced jobs | CRM | Export | Weekly | +25% |
| 5 | Cost per booked job | Spend ÷ booked jobs (paid only) | Ads + CRM | Calc | Monthly | Track |
| 6 | Review velocity | New Google reviews in last 30 days | GBP | Manual count | Weekly | 15–25/mo |
| 7 | Review rating | Average stars | GBP | Manual | Weekly | ≥4.8 |
| 8 | Map Pack position | Avg grid rank per city × term | Local Falcon / BrightLocal | Export | Weekly (first 90d) | Top 3 in ≥60% |
| 9 | AI recommendation score | 0–4 rubric on 40 prompts | Manual log | `assets/ai-visibility-log.csv` | Weekly then monthly | ≥2 on 60% |

---

## 2. Page 2 — diagnostics

| Metric | Source | Why |
|---|---|---|
| GBP impressions (search vs maps) | GBP Performance | Demand vs. visibility |
| GBP direction requests | GBP Performance | Local intent |
| GBP website clicks | GBP Performance + GA4 UTM | Profile → site conversion |
| GBP bookings | Booking link + GA4 | Direct conversion |
| Photo views | GBP Performance | Profile engagement |
| Q&A count / unanswered | GBP | Trust gap |
| Organic sessions | GA4 | Content performance |
| Organic calls | CallRail / GA4 | Content → revenue |
| Top queries | Search Console | What you are actually ranking for |
| Pages ranking 4–15 | Search Console | Quick-win list |
| Citations clean (≥6/7) | `assets/citation-audit.csv` | Prominence |
| Duplicate listings | Manual | Entity trust |
| Referral traffic from AI engines | GA4 referrals | AI visibility proxy |

---

## 3. Attribution model

Use **first-touch + self-reported**, because local plumbing is phone-heavy and multi-touch attribution lies.

### 3.1 Source values (use exactly these in the CRM)

| Source | When to use |
|---|---|
| `GBP-call` | Call placed from the Google profile |
| `GBP-website` | Website visit from the GBP UTM |
| `Organic` | Google/Bing organic landing page |
| `AI` | Referrer is chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com |
| `Referral` | Yelp, Nextdoor, BBB, chamber, other site |
| `Repeat` | Existing customer |
| `LSA` | Local Services Ads |
| `Paid-search` | Google Ads |
| `Direct` | Typed URL / no referrer |
| `Unknown` | Must be <10% of jobs |

### 3.2 Ask every caller one question

> "Before I book this — how did you find us?"

Log the answer verbatim in the CRM. This single field is more accurate than any analytics stack for a plumbing business.

### 3.3 UTM scheme

| Placement | UTM |
|---|---|
| GBP website link | `?utm_source=google&utm_medium=gbp&utm_campaign=profile` |
| GBP post | `?utm_source=google&utm_medium=gbp&utm_campaign=post&utm_content=<slug>` |
| GBP Q&A | `?utm_source=google&utm_medium=gbp&utm_campaign=qa` |
| Yelp | `?utm_source=yelp&utm_medium=referral` |
| Nextdoor | `?utm_source=nextdoor&utm_medium=referral` |
| Email signature | `?utm_source=email&utm_medium=signature` |
| Invoice QR | `?utm_source=qr&utm_medium=invoice` |

### 3.4 Call tracking without breaking NAP

- Keep `(949) 374-6524` on GBP and all citations.
- If you use CallRail, use **dynamic number insertion on the website only**, so the HTML still contains the main number for crawlers.
- Never put a tracking number on GBP, Yelp, or schema.
- Tag every tracking number with its source in CallRail.

### 3.5 GA4 events to create

| Event | Trigger |
|---|---|
| `call_click` | tap on `tel:` link |
| `form_submit` | contact/booking form success |
| `booking_click` | click to Housecall Pro/Jobber booking |
| `review_click` | click on the review link |
| `gbp_website_click` | landing with `utm_medium=gbp` |

Mark `call_click`, `form_submit`, and `booking_click` as **key events**.

---

## 4. Map Pack tracking

### 4.1 Tool choice

| Tool | Cost | Grid | Best for |
|---|---|---|---|
| Local Falcon | ~$30–80/mo | 5×5, 7×7, 9×9 | Best value for grid rank |
| BrightLocal | ~$40/mo | 5×5 + citations + reviews | All-in-one |
| Semrush Local | ~$40/mo | Grid + listings | If already on Semrush |
| Manual | free | 9 points | First month only |

### 4.2 Terms to track per city (15 total)

For each of Laguna Niguel, Dana Point, San Clemente:

1. plumber
2. emergency plumber
3. leak detection
4. slab leak detection
5. water leak repair

Run a 5×5 grid centered on the city. Record average rank and the share of grid points in the top 3.

### 4.3 Manual grid (free, first month)

1. Open Google Maps incognito.
2. Search `plumber Laguna Niguel`.
3. Record your position in the list (1–20) and whether you appear in the Map Pack.
4. Repeat from 9 points: city center, 4 edges, 4 corners (use a map pin drop or a phone at those locations).
5. Log in a sheet: `date, city, term, point, rank`.

This is crude but enough to establish a baseline before paying for Local Falcon.

---

## 5. AI recommendation tracking

Use `assets/ai-visibility-log.csv`.

**Method**
1. Incognito window, logged out, location set to the city (or note the actual location).
2. Run each of the 40 prompts from `05-ai-visibility.md` §6.
3. Run 3× per engine; record the best and worst.
4. Score 0–4 (absent → cited top recommendation).
5. Log the cited URL and the competitors named.

**Frequency:** weekly for 90 days, then monthly.

**Tooling (optional):** Profound, Otterly.ai, Peec AI, Scrunch. All paid; none required at this scale.

---

## 6. Build the dashboard (free, 60 minutes)

### Stack
Google Sheets (data) → Looker Studio (visuals). No new software.

### Step 1 — Create the data sheet tabs

| Tab | Columns |
|---|---|
| `weekly` | week_start, gbp_calls, gbp_directions, gbp_web_clicks, site_leads, booked_jobs, revenue, reviews_new, review_avg, citation_score |
| `grid` | date, city, term, avg_rank, top3_share |
| `ai` | date, engine, prompt, score, cited_url |
| `source` | week_start, source, calls, jobs, revenue |

### Step 2 — Connect Looker Studio

1. lookerstudio.google.com → Create → Report.
2. Add data source → Google Sheets → select the sheet.
3. Build 4 scorecards: Booked jobs, Revenue, Reviews (30d), Map Pack top-3 share.
4. Build 2 time series: GBP calls, Booked jobs by source.
5. Build 1 table: source → calls → jobs → revenue → cost per job.
6. Build 1 geo/table: city × term → avg rank.

### Step 3 — Share

- Owner: view access, mobile bookmark.
- Techs: no access (they see the review tracker only).
- Marketing: edit access.

### Step 4 — Weekly refresh (15 minutes, every Monday)

1. GBP Performance → export last 7 days → paste into `weekly`.
2. CRM → export jobs by source → paste into `source`.
3. Count new reviews → paste.
4. Local Falcon → export grid → paste into `grid`.
5. AI log → append this week's scores.
6. Screenshot the 4 scorecards → send to owner.

---

## 7. Monthly report template (one page)

```
STRAIGHT FLUSH — MONTHLY SCORECARD
Month: ____________

REVENUE
  Booked jobs: ______   (prev: ______)
  Revenue: $______      (prev: $______)
  Avg ticket: $______
  Jobs by source: GBP ___ | Organic ___ | AI ___ | Referral ___ | Repeat ___ | Paid ___

VISIBILITY
  Map Pack top-3 share: Laguna Niguel ___% | Dana Point ___% | San Clemente ___%
  Best/worst term: ____________ / ____________
  GBP calls: ______  GBP web clicks: ______  Directions: ______
  Organic sessions: ______  Organic leads: ______

REVIEWS
  New reviews: ______  Total: ______  Avg: ______
  Keyword rate (service+city): ___%  Reply SLA: ___ hrs

AI
  Money prompts scored ≥2: ___ / 15
  Top recommendation appearances: ______
  Cited URLs: ____________

CITATIONS
  Clean (≥6/7): ___ / 45   New duplicates: ______

WHAT WORKED: ______________________________________
WHAT LAGGED: ______________________________________
NEXT MONTH'S 3 BETS: 1) ____________ 2) ____________ 3) ____________
```

---

## 8. Weekly 15-minute pull (SOP)

1. **Monday 8:00** — GBP Performance: calls, directions, web clicks, bookings. Paste.
2. **Monday 8:05** — Count new reviews; check replies. Paste.
3. **Monday 8:10** — CRM: jobs and revenue by source. Paste.
4. **Monday 8:15** — AI log: 5 prompts × 1 engine (rotate engines weekly).
5. **Monday 8:20** — Screenshot scorecards; send to owner with one sentence: "Up/down, because ___."

If a number is missing, write `UNMEASURED`, never `0`.

---

## 9. Targets and guardrails

| Metric | Guardrail |
|---|---|
| Booked jobs | Primary success metric |
| Cost per booked job | Must stay below `$[CONFIRM]` |
| Unknown source | <10% of jobs |
| Review velocity | ≥15/month or the system is broken |
| Reply SLA | <24h weekdays |
| Map Pack | Top 3 in ≥60% of grid points by day 90 |
| AI | ≥2 on 60% of money prompts by day 90 |

---

## Next 7 days (owner)

1. Create the Google Sheet with the four tabs.
2. Pull last month's baseline: calls, jobs, revenue, reviews.
3. Set the CRM source field to the 10 exact values.
4. Add the "how did you find us" question to the booking script.
5. Create the GA4 events.
6. Run the first manual 9-point grid for Laguna Niguel.
7. Build the Looker Studio report and bookmark it on your phone.
