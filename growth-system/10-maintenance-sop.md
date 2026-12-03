# 10 — Ongoing Maintenance SOP (<5 hours/week)

**Target after setup:** 3.5 hours/week of human time, 45 minutes/month, 2 hours/quarter.

If a week exceeds 5 hours, something below is being done manually that should be automated, or a page is being rewritten instead of improved.

---

## 1. Weekly rhythm (70 minutes)

| Day | Time | Task | Owner | Output |
|---|---|---|---|---|
| Monday | 20 min | Reply to every new review; flag ≤3★ for a call | Owner | 100% reply rate |
| Monday | 10 min | Check GBP Q&A, phone messages, missed calls | Owner | Zero unanswered |
| Monday | 10 min | Pull last week's numbers into the sheet | Marketing | Updated dashboard |
| Tuesday | 10 min | Publish GBP post 1 | Marketing | 1 post |
| Wednesday | 5 min | Upload 3 job photos | Tech/Marketing | 3 photos |
| Thursday | 5 min | Upload 2 photos | Tech/Marketing | 2 photos |
| Friday | 10 min | Publish GBP post 2; log the week | Marketing | 1 post + log |
| Saturday | 5 min | 5 minutes in Nextdoor or a local group — help, do not pitch | Owner | 1 helpful reply |

**Tech time:** 2 minutes per job (the ask + QR card). Not counted above.

### The Monday 40-minute block (do not skip)

1. Open GBP → Reviews. Reply to all.
2. Open GBP → Performance. Write down calls, directions, web clicks.
3. Open the review tracker. Count new reviews and keyword mentions.
4. Open the CRM. Count booked jobs and revenue by source.
5. If reviews this week < 4, find out why: did the tech ask? Were jobs completed?
6. If calls dropped >20% week over week, check: GBP suspended? Hours wrong? New 1-star?

---

## 2. Monthly rhythm (45 minutes, first Monday)

- [ ] Run `python3 scripts/monthly_report.py` and read it.
- [ ] Run `python3 scripts/citation_check.py` (live) and fix anything `WEAK` or `MISSING`.
- [ ] Pull the 5×5 grid for 3 cities × 5 terms; record average rank and top-3 share.
- [ ] Run 10 AI prompts (rotate engines); log scores.
- [ ] Compare review count and rating to the 3 nearest competitors.
- [ ] Check Search Console: new queries, pages ranking 4–15.
- [ ] Update one page with a new case, photo, or FAQ.
- [ ] Refresh 4 photos and 1 post with a new city angle.
- [ ] Update holiday hours if the month contains a holiday.
- [ ] Write one sentence: what worked, what lagged, next month's 3 bets.

---

## 3. Quarterly rhythm (2 hours)

- [ ] Full 45-platform citation audit.
- [ ] Duplicate check: `site:*.base44.app`, `site:wixsite.com`, Maps phone search.
- [ ] CSLB record check (name, address, status).
- [ ] Competitor teardown refresh (`08-competitive-gap.md`).
- [ ] Rewrite one GBP description variant and measure 30-day calls.
- [ ] Review the 90-day calendar; set the next quarter's 3 bets.
- [ ] Refresh 8 photos and 1 case study.
- [ ] Check Core Web Vitals and broken links.
- [ ] Confirm the review link and QR cards still work.
- [ ] Back up the tracking sheets.

---

## 4. Role cards

### Owner (Lance) — 30 min/week
- Reply to reviews (or approve replies drafted by marketing).
- Call every ≤3★ reviewer within 2 hours.
- Make the one pricing/offer decision each month.
- Show up in Nextdoor/local groups for 5 minutes.
- Approve any new page before it publishes.

### Technician — 2 min/job
- Ask every customer, in person, using the script.
- Hand the QR card.
- Take 3 photos before leaving.
- Log the ask in the app/tracker.
- Report unhappy customers to the owner the same day.

### Marketing / VA — 45 min/week
- Publish 2 GBP posts.
- Upload 5 photos.
- Pull dashboard numbers.
- Draft review replies for approval.
- Run the monthly report and citation check.
- Publish one page improvement per month.

---

## 5. Trigger-based actions (do these immediately, not at the next review)

| Trigger | Action | Owner | Deadline |
|---|---|---|---|
| New 1–2★ review | Call the customer; reply publicly; log | Owner | 2 hours |
| Review velocity <10/month | Audit the tech ask; send SMS to last 20 customers | Owner/Marketing | 3 days |
| Calls drop >20% WoW | Check GBP status, hours, suspension, new bad review | Marketing | 24 hours |
| GBP suspended | Appeal via GBP support; check name/address/category compliance | Owner | same day |
| New duplicate listing | Claim/remove; log | Marketing | 7 days |
| AI score drops on 5+ prompts | Check robots.txt, schema, indexation; re-run after fixes | Marketing | 14 days |
| Site page 404s | Redirect or restore | Marketing | 48 hours |
| Missed call | Text back within 60 seconds (automated) | System | immediate |
| Negative trend 2 months | Re-run competitor gap; change one variable | Owner | 30 days |

---

## 6. The "60 minutes only" week

If the week collapses, do only this, in order:

1. Reply to every review (15 min).
2. Ask every customer (tech, free).
3. Publish one GBP post (5 min).
4. Text the last 10 customers the review link (10 min).
5. Check calls vs. last week (5 min).
6. Upload 3 photos (5 min).
7. Log it (5 min).

That preserves the compounding assets: reviews, activity, and response rate.

---

## 7. Stop doing

- Do not rewrite pages that already rank 1–3.
- Do not chase every new SEO tool.
- Do not publish daily GBP posts — 2/week is enough.
- Do not add city pages for cities you do not serve.
- Do not answer reviews defensively.
- Do not buy reviews, links, or listings.
- Do not report impressions as success.

---

## 8. Monthly experiment (one variable only)

Test one thing per month and keep it only if it wins.

| Month | Experiment | Measure |
|---|---|---|
| 1 | Ask script A vs. B (mention neighborhood vs. not) | review conversion + keyword rate |
| 2 | Post time 7am vs. 4pm | GBP views + clicks |
| 3 | Description variant A vs. B | GBP calls |
| 4 | Photo type: team vs. work-in-progress | photo views + calls |
| 5 | Review SMS at 30 min vs. 2 hours | conversion |
| 6 | Emergency page headline: urgency vs. reassurance | calls |

Log the result. Keep the winner. Never test two things at once.

---

## 9. Handoff package (what a new VA needs)

- [ ] Access: GBP (Manager), Google Sheets, GA4, Search Console, CRM, Canva/photo folder.
- [ ] This folder (`growth-system/`).
- [ ] The review tracker and citation audit.
- [ ] The 8 GBP posts and 24 Q&A answers.
- [ ] The 10 page specs.
- [ ] The brand rules: name, phone, license, tone, no fake claims.
- [ ] The escalation list: owner phone, after-hours policy, insurance partners.
- [ ] The definition of done for each weekly task.

---

## 10. Definition of done (weekly)

- [ ] 2 GBP posts published
- [ ] 5 photos uploaded
- [ ] Every review replied to
- [ ] Every customer asked
- [ ] Numbers logged
- [ ] No unanswered Q&A or missed call
- [ ] One page or one asset improved

If all seven are true, the system is running. Everything else is upside.

---

## Next 7 days (owner)

1. Put the Monday 40-minute block on the calendar as a recurring event.
2. Assign the marketing/VA role (even if it is you for now).
3. Print the weekly checklist and tape it inside the truck.
4. Set up the three trigger alerts: new review, missed call, GBP suspension email.
5. Run the monthly report once to confirm the data pipeline.
6. Book the quarterly audit date.
7. Decide the first monthly experiment.
