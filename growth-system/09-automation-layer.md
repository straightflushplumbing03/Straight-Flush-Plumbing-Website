# 09 — Automation Layer

**Principle:** automate the repetitive, keep the human in the loop for anything a customer reads. No auto-posted review replies, no auto-published GBP posts without a glance, no scraping Google.

---

## 1. Automation inventory (ranked by impact)

| Rank | Automation | Impact | Build time | Tool | Human time after setup |
|---|---|---|---|---|---|---|
| 1 | Review request sequence | 10 | 2 hrs | Jobber/HCP native, or Zapier + Twilio | 0 min (tech asks in person) |
| 2 | New-review alert + reply queue | 8 | 1 hr | Zapier GBP trigger or BrightLocal | 20 min/wk |
| 3 | GBP post rotation | 6 | 1 hr | Zapier GBP action / manual sheet | 20 min/wk |
| 4 | Monthly scorecard | 6 | 1 hr | `monthly_report.py` + Looker Studio | 15 min/mo |
| 5 | Citation monitor | 5 | 1 hr | `citation_check.py` or BrightLocal | 10 min/mo |
| 6 | Rank grid | 5 | 30 min | Local Falcon / BrightLocal | 5 min/wk |
| 7 | Missed-call text-back | 7 | 1 hr | CallRail + Zapier | 0 min |
| 8 | AI visibility log | 4 | 30 min | Google Sheet | 15 min/wk |
| 9 | Lead follow-up (unbooked form) | 5 | 1 hr | Zapier + Gmail | 0 min |
| 10 | Content publishing | 3 | 2 hrs | Git + static site | 0 min |

---

## 2. Included scripts (stdlib only, tested)

Run from the `growth-system/` directory.

### 2.1 `scripts/citation_check.py`

Fetches every `listing_url` in `assets/citation-audit.csv` and checks for name, phone, and address.

```bash
python3 scripts/citation_check.py            # live fetch (8s timeout each)
python3 scripts/citation_check.py --offline  # no network; all UNMEASURED
```

Output: `reports/citation-check-YYYY-MM-DD.md`.

Behavior: blocked or timed-out pages are `UNMEASURED`, never `MISSING`. This matters — a 403 is not evidence the NAP is wrong.

### 2.2 `scripts/monthly_report.py`

Reads the review tracker, AI log, citation audit, and optional `data/weekly.csv`, then writes `reports/monthly-scorecard-YYYY-MM-DD.md`.

```bash
python3 scripts/monthly_report.py --days 30
```

Missing data is printed as `UNMEASURED`, not zero.

### 2.3 Optional `data/weekly.csv`

Create it with the header below and paste one row per week:

```
week_start,gbp_calls,gbp_directions,gbp_web_clicks,site_leads,booked_jobs,revenue,reviews_new,review_avg,citation_score
```

(The report reads `week_start`, `booked_jobs`, `revenue`, and `gbp_calls`.)

---

## 3. No-code recipes

### 3.1 Review request (Jobber / Housecall Pro)

If you use Jobber or Housecall Pro, use the native automation. Do not rebuild it.

1. Settings → Automations → Review Request.
2. Trigger: job marked complete.
3. Delay: 30 minutes.
4. Message: paste SMS #1 from `02-review-engine.md`.
5. Include the direct review link.
6. Reminder: 24 hours, once.
7. Stop on reply.

### 3.2 Review request (Zapier + Twilio)

**Zap 1 — send**
1. Trigger: Jobber/HCP "Job Completed" (or new row in the review tracker).
2. Filter: phone exists.
3. Delay 30 min.
4. Action: Twilio "Send SMS" → SMS #1.
5. Action: Google Sheets "Add row".

**Zap 2 — reminder**
1. Trigger: 24 hours after Zp 1.
2. Filter: `link_clicked` ≠ Y and `review_left` ≠ Y.
3. Action: Twilio SMS #2.

**Zap 3 — email**
1. Trigger: 72 hours after Zp 1.
2. Filter: `review_left` ≠ Y.
3. Action: Gmail "Send email" → Email #1.

**Zap 4 — final**
1. Trigger: 7 days after Zp 1.
2. Filter: `review_left` ≠ Y.
3. Action: Twilio SMS #3.

**Zap 5 — new review alert**
1. Trigger: Google Business Profile "New Review" (or BrightLocal alert email → Zapier parser).
2. Action: SMS/Slack to owner.
3. Filter: rating ≤ 3 → create task "Call within 2 hours".
4. Action: append to the tracker.

### 3.3 GBP posting

| Option | How | Verdict |
|---|---|---|
| Zapier "Google Business Profile" action | Create post from a Google Sheet row | Good if you already pay for Zapier |
| BrightLocal | Schedule GBP posts | ~$40/mo, includes citations |
| Semrush Local | Schedule posts | If already on Semrush |
| Manual | Paste from the rotation in #1 | 10 min/wk, zero cost |

**Recommendation:** manual for the first 30 days. It forces you to see what performs. Then automate with BrightLocal.

**Content pipeline:** keep a sheet with columns `date, city, theme, post_text, photo_url, cta, status`. On Friday, mark next week's two rows `ready`. The automation posts only rows marked `ready`. This is the human-in-the-loop safeguard.

### 3.4 Missed-call text-back (high ROI)

1. CallRail → alert on missed call.
2. Zapier → Twilio SMS within 60 seconds: "Sorry we missed you — this is Straight Flush. What do you need help with? Or call (949) 374-6524."
3. If reply → notify owner.
4. Log the lead in the CRM.

Plumbing leads call the next plumber within minutes. This single flow often pays for the whole stack.

### 3.5 Rank grid

- Local Falcon API (paid) → Zapier → Google Sheet `grid` tab.
- Or BrightLocal grid export → paste weekly.
- Do **not** scrape Google Maps. It violates ToS, gets blocked, and the data is unreliable.

### 3.6 Monthly report

1. `python3 scripts/monthly_report.py` on the first Monday.
2. Paste the markdown into the monthly email.
3. Optionally, Looker Studio reads the same CSVs for the visual dashboard.

---

## 4. Scheduled GitHub Actions (optional, free)

If the `growth-system/` folder lives in a GitHub repo, add `.github/workflows/local-seo-report.yml`:

```yaml
name: Weekly local SEO report
on:
  schedule:
    - cron: "0 15 * * 1"   # Monday 15:00 UTC = 7:00 AM Pacific
  workflow_dispatch:
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Build reports
        run: |
          cd growth-system
          python3 scripts/citation_check.py --offline
          python3 scripts/monthly_report.py
      - uses: actions/upload-artifact@v4
        with:
          name: local-seo-reports
          path: growth-system/reports/
```

Notes:
- `--offline` because GitHub runners may be blocked by directory sites; run the live fetch from your laptop monthly.
- Add repo secrets only if you later add APIs. Never commit tokens.

---

## 5. What to automate vs. what not to

| Automate | Do not automate |
|---|---|
| Sending the review link | Writing the review reply |
| Reminders | Posting a reply without reading it |
| Alerting on a bad review | Offering compensation |
| Scheduling GBP posts | Publishing unreviewed copy |
| Pulling rank data | Buying reviews |
| Building the monthly report | Chasing a competitor's fake listing |
| Missed-call text-back | Sending marketing SMS without opt-out |
| Citation checks | Mass-submitting to 300 directories |

---

## 6. Secrets and safety

- Twilio, CallRail, Zapier, BrightLocal keys go in the password manager or GitHub Secrets — never in the repo, a report, or a chat.
- SMS must include "Reply STOP to opt out" and send only 7am–8pm local.
- Do not put customer names or job details in a public repo.
- Review the automation's first 10 sends manually before letting it run.

---

## Next 7 days (owner)

1. Decide: native CRM automation or Zapier + Twilio.
2. Build the review request flow and test it with your own phone.
3. Build the missed-call text-back flow — highest ROI single automation.
4. Create `data/weekly.csv` and paste last week's numbers.
5. Run `monthly_report.py` once to confirm the pipeline.
6. Add the GBP post pipeline sheet (date, city, theme, copy, photo, status).
7. Put every API key in the password manager today.
