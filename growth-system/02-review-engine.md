# 02 — Automated Review Generation System

**Goal:** 15–25 new Google reviews per month, each naming the service and the city, with ≥4.8 average and a reply on every review within 24 hours.

**Non-negotiable rules**
- Ask **every** customer. No gating by satisfaction. Filtering who you ask violates Google policy and gets reviews removed.
- **No incentives** — no discounts, gift cards, or drawings for leaving a review. Also a policy violation.
- Never write reviews for customers, never review your own business, never ask staff or family.
- Never argue in a public reply. Move the conversation offline.
- One ask per job. Do not re-ask the same customer within 90 days.

---

## 1. Direct review link setup (15 minutes, once)

### Step 1 — Get the Place ID

1. Open https://developers.google.com/maps/documentation/places/web-service/place-id
2. Enter `Straight Flush Plumbing & Leak Detection, 78 Cameray Heights, Laguna Niguel, CA 92677`.
3. Copy the `ChIJ...` Place ID. Record it here: `PLACE_ID = ChIJ______________________`

Alternative: GBP → Ask for reviews → copy the short link (usually `https://g.page/r/<id>/review`). This is the fastest path and already tracks to your profile.

### Step 2 — Build the links

| Link | Format | Use |
|---|---|---|
| Direct review | `https://search.google.com/local/writereview?placeid=PLACE_ID` | SMS, email, QR |
| Short review | `https://g.page/r/<id>/review` | Same, shorter |
| Tracked short | `https://<your-domain>/review` → 302 to the direct link | Cleaner text, click tracking |

**Recommended:** create a redirect at `straightflushplumbing.com/review` pointing to the direct review URL. It looks trustworthy in a text and you can see clicks in GA4/Cloudflare.

### Step 3 — QR card

Print a 3.5" × 2" card, 20 per tech, 200 total:

```
┌─────────────────────────────────────┐
│  Thanks for choosing Straight Flush │
│                                     │
│  [ QR CODE ]   Scan to leave a      │
│                Google review        │
│                                     │
│  Mention what we fixed and your     │
│  neighborhood — it helps neighbors  │
│  find us.                           │
│                                     │
│  (949) 374-6524                     │
└─────────────────────────────────────┘
```

QR destination = the direct review link. Test it on both iPhone and Android before printing.

### Step 4 — Put the link everywhere

- [ ] Site footer + contact page + thank-you page
- [ ] Email signature for every staff member
- [ ] Invoice PDF footer
- [ ] SMS templates (below)
- [ ] GBP "Ask for reviews" share link (send manually to any customer)
- [ ] Yelp profile (Yelp reviews are separate — do not mix the asks)

---

## 2. The sequence (4 touches, then stop)

Trigger: job marked complete / invoice paid.

| Touch | Timing | Channel | Purpose |
|---|---|---|---|
| 0 | At job completion | In person | Verbal ask + QR card |
| 1 | +30 minutes | SMS | Direct link while the experience is fresh |
| 2 | +24 hours | SMS | One reminder, only if no click |
| 3 | +72 hours | Email | Longer story + link for people who prefer email |
| 4 | +7 days | SMS | Final nudge, then stop |

**Stop conditions:** customer replies STOP, says they will not review, already left a review, or asks not to be contacted. Honor immediately.

**Do not** send touch 2 if the tracked link shows a click — they are probably mid-review.

### SMS #1 — +30 minutes

> Hi [First name], thanks for choosing Straight Flush Plumbing today. If we earned it, would you take 30 seconds to leave a Google review? It helps neighbors in [city] find us: [review link]
> Mention what we fixed and your neighborhood if you can. Reply STOP to opt out.

### SMS #2 — +24 hours (no click)

> [First name], just a quick follow-up — the review link is here whenever you have a minute: [review link]
> It genuinely helps a small local business. Thanks either way. Reply STOP to opt out.

### Email #1 — +72 hours

**Subject:** Quick favor, [First name]?

> Hi [First name],
>
> Thanks again for having us out to [city] this week. If the work met your expectations, a short Google review would help other homeowners decide who to call.
>
> Leave a review here: [review link]
>
> Two sentences is plenty — what we fixed and your neighborhood. If something was not right, reply to this email and I will make it right personally.
>
> Lance Badgwell
> Owner, Straight Flush Plumbing & Leak Detection
> (949) 374-6524

### SMS #3 — +7 days

> [First name], last note from us — if you have a minute, here is the review link: [review link]
> Thanks for trusting Straight Flush. Reply STOP to opt out.

### What NOT to send

- No "5 stars only" language.
- No "if you were happy, click here" (that is gating).
- No discount for reviewing.
- No more than 4 touches.

---

## 3. Technician script (word-for-word)

Train this until it is automatic. The tech's job is the ask; the system does the rest.

### On arrival (sets up the ask)
> "Hi, I'm [name] with Straight Flush. Before I start, I'll take a look and then walk you through exactly what I find and what it costs — no surprises."

### At completion (the ask)
> "Everything's working and tested. One quick thing — we're a small local company, and Google reviews are how neighbors in [city] find us. If you feel like we did right by you, would you mind leaving a short review? I'll text you the link right now so you don't have to search for it."

Hand the QR card while saying:
> "Or you can scan this — it goes straight to our Google page."

### If they hesitate
> "No pressure at all. If you do it later, the link will be in your texts."

### If they say "I don't know what to write"
> "Two sentences is perfect — what we fixed and your neighborhood. Something like 'found our slab leak in Laguna Niguel without tearing up the floor.' Whatever is true for you."

### If they say "I only leave reviews when I'm angry"
> "Fair enough. If anything comes up, call me directly and I'll take care of it."

### If they say "Is this going to cost me anything?"
> "Not a thing. It's just a review."

### If the job went badly
Do **not** ask for a review. Still send the touch-1 SMS? No — escalate to the owner instead. Log it in the tracking sheet with `review_asked = N, escalation = Y`. The owner calls within 2 hours.

### Tech rules
- Ask on every job, every time, in person.
- Never say "5 stars" or "good review."
- Never offer anything in exchange.
- Never ask a customer to change or remove a review.
- Log the ask in the app or the tracking sheet before leaving the driveway.

---

## 4. Reply templates

Reply to **every** review within 24 hours (weekdays) / 48 hours (weekends). Use the reviewer's first name. Mention the service and city only if they did. Never disclose job details they did not share.

### 5-star

**Variant A**
> Thank you, [name]. Glad we could get the [service] sorted in [city]. Appreciate you trusting a local, owner-run shop. — Lance, Straight Flush Plumbing & Leak Detection

**Variant B**
> Thanks for the kind words, [name]. [City] homeowners are the reason we do this. If anything else comes up, you know where to find us. — Lance

**Variant C (short)**
> Appreciate you, [name]. Thanks for the review and for choosing Straight Flush.

### 4-star

> Thanks, [name]. Glad the [service] went well. If there was anything we could have done better, I would like to hear it — call me directly at (949) 374-6524. — Lance

### 3-star

> Thank you for the feedback, [name]. I am sorry the experience was not a clear five. I would like to understand what happened and fix it — please call me at (949) 374-6524. — Lance

### 2-star

> [Name], I am sorry we fell short. I take this personally and want to make it right. Please call me directly at (949) 374-6524 so I can hear the details and resolve it. — Lance, owner

### 1-star — unhappy with price

> [Name], thank you for telling us. Pricing should always be clear before work starts, and I am sorry if it did not feel that way. I would like to review the invoice with you personally — please call (949) 374-6524. — Lance

### 1-star — unhappy with result / call-back needed

> [Name], I am sorry. A repair that does not hold is our responsibility, and I want to get eyes on it right away. Please call (949) 374-6524 and we will schedule a return visit at no charge to diagnose. — Lance

### 1-star — suspected fake / competitor

> [Name], I cannot find a job under this name in our records. If we did work for you, I want to resolve it — please call (949) 374-6524. If this review is not about our business, we have reported it to Google. — Lance

### 1-star — no response after 48h

Do not keep replying. Report to Google if it violates policy (spam, conflict of interest, off-topic). Log the report date in the tracking sheet.

**Reply rules**
- Never defensive. Never "unfortunately you misunderstood."
- Never offer money in the reply.
- Always give a direct phone number.
- Keep it under 60 words.
- One reply per review. No back-and-forth in public.

---

## 5. Tracking sheet / CRM

Use `assets/review-tracking.csv`. Open it in Google Sheets. Columns:

| Column | Type | Notes |
|---|---|---|
| job_date | date | |
| customer_name | text | first + last |
| phone | text | E.164 |
| email | text | |
| city | select | Laguna Niguel / Dana Point / San Clemente / other |
| service | select | slab leak, leak detection, repipe, water heater, drain, repair |
| tech | select | |
| job_value | currency | for ROI |
| review_asked | Y/N | did the tech ask in person |
| sms1_sent | datetime | |
| link_clicked | Y/N | from short-link analytics |
| sms2_sent | datetime | |
| email_sent | datetime | |
| sms3_sent | datetime | |
| review_left | Y/N | |
| review_date | date | |
| rating | 1–5 | |
| service_mentioned | Y/N | did the review name the service |
| city_mentioned | Y/N | did the review name the city |
| replied | Y/N | |
| reply_date | date | |
| escalation | Y/N | unhappy customer routed to owner |
| notes | text | |

**Weekly numbers to compute**

| Metric | Formula |
|---|---|
| Ask rate | `review_asked = Y` / jobs completed |
| Conversion | `review_left = Y` / `review_asked = Y` |
| Velocity | count of `review_left = Y` in last 30 days |
| Keyword rate | `service_mentioned = Y AND city_mentioned = Y` / reviews |
| Reply SLA | average `reply_date − review_date` |
| Revenue touched | sum `job_value` where `review_left = Y` |

Benchmarks: ask rate >90%, conversion 25–40%, keyword rate >60%, reply SLA <1 day.

---

## 6. Automation recipes

### Option A — no-code with existing field software (recommended)

If you use **Jobber**, **Housecall Pro**, **ServiceTitan**, or **Workiz**, use their native review request first. All four can send an automated review request on job completion and log the response.

| Tool | Native review automation | Verdict |
|---|---|---|
| Jobber | Yes — "Review request" automation on job close | Start here if you use Jobber |
| Housecall Pro | Yes — review requests + reminders | Start here if you use HCP |
| ServiceTitan | Yes, but heavier setup | Use if already on it |
| Workiz | Yes | Use if already on it |

### Option B — Zapier / Make (if no native automation)

**Flow 1 — request**
1. Trigger: Jobber/HCP "Job completed" (or Google Sheets row added).
2. Filter: job status = complete, customer has phone.
3. Delay 30 minutes.
4. Action: Twilio "Send SMS" with SMS #1 template.
5. Action: Google Sheets "Add row" to the tracking sheet.
6. Delay 24 hours → Twilio SMS #2 (conditional on no click if using a tracked link).
7. Delay 48 hours → Gmail "Send email" with Email #1.
8. Delay 4 days → Twilio SMS #3.

**Flow 2 — new review alert**
1. Trigger: Google Business Profile "New review" (Zapier app) or BrightLocal review alert.
2. Action: Slack/SMS to owner with rating + text + link.
3. Filter: rating ≤ 3 → also create a task "Call within 2 hours."
4. Action: append to tracking sheet.

**Flow 3 — reply helper**
1. Trigger: new review.
2. Action: Google Sheets lookup of the reply template by rating.
3. Action: draft the reply in Gmail for the owner to approve. Never auto-post replies without review.

### Option C — purpose-built review software

| Tool | Cost | Why use it |
|---|---|---|
| NiceJob | ~$75/mo | Best for home services, strong review funnels, photo reviews |
| Birdeye | ~$300/mo | Multi-location, listings + reviews + messaging |
| Podium | ~$300/mo | SMS inbox + review requests, good for high call volume |
| Grade.us | ~$100/mo | Simple, agency-friendly |
| BrightLocal | ~$40/mo | Review monitoring + citations + rank grid |

**Recommendation:** if you already pay for Jobber or Housecall Pro, use the native automation and put the savings into Local Falcon/BrightLocal for rank tracking. If you have no field software, NiceJob is the lowest-friction paid option; the Zapier + Twilio path is the cheapest.

### Compliance guardrails for any automation
- Include "Reply STOP to opt out" in every SMS.
- Send only 7am–8pm local time.
- One ask per job.
- Store consent (job record counts as existing business relationship).
- Do not auto-post replies; a human approves.

---

## 7. Review display on the site

- Embed 6–9 recent Google reviews on the homepage and each city page (Elfsight, Trustindex, or a static screenshot updated monthly).
- Add `Review` + `AggregateRating` schema **only** for reviews you actually display and can verify. Do not mark up reviews you do not show.
- Keep the widget lazy-loaded — do not let it hurt Core Web Vitals.

```json
{
  "@context": "https://schema.org",
  "@type": "Review",
  "itemReviewed": {
    "@type": "Plumber",
    "name": "Straight Flush Plumbing & Leak Detection",
    "telephone": "+1-949-374-6524",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "78 Cameray Heights",
      "addressLocality": "Laguna Niguel",
      "addressRegion": "CA",
      "postalCode": "92677"
    }
  },
  "reviewRating": {"@type": "Rating", "ratingValue": "5", "bestRating": "5"},
  "author": {"@type": "Person", "name": "First L."},
  "reviewBody": "Found our slab leak in Laguna Niguel without tearing up the floor."
}
```

---

## 8. First 30 days targets

| Week | Reviews target | Action |
|---|---|---|
| 1 | 4 | Set up link + QR, brief tech, ask every job |
| 2 | 5 | Turn on SMS automation, reply to all |
| 3 | 5 | Add email touch, post a review repost on GBP |
| 4 | 6 | Review keyword rate, coach tech on the ask |

If conversion is under 20% after 3 weeks, the problem is almost always the in-person ask, not the text copy. Record 5 live asks and review them.

---

## Next 7 days (owner)

1. Get the Place ID and create `straightflushplumbing.com/review`.
2. Print 200 QR cards; test on iPhone and Android.
3. Put the review link in the invoice footer, email signature, and site footer.
4. Train every tech on the script; role-play 3 times.
5. Load `assets/review-tracking.csv` into Google Sheets and share it with the techs.
6. Send SMS #1 manually to the last 20 customers (one time only, no duplicates).
7. Reply to every existing unanswered review today.
