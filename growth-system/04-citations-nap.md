# 04 — Citation & NAP Consistency System

**Canonical NAP (use character-for-character):**

```
Straight Flush Plumbing & Leak Detection
78 Cameray Heights
Laguna Niguel, CA 92677
(949) 374-6524
https://straightflushplumbing.com/
```

**Why this matters for AI:** ChatGPT, Gemini, and Perplexity cross-check multiple sources. Conflicting names, phone numbers, or addresses reduce confidence, and a low-confidence entity gets omitted from the recommendation rather than cited with a caveat.

---

## 1. NAP rules

| Field | Canonical value | Allowed variant |
|---|---|---|
| Name | `Straight Flush Plumbing & Leak Detection` | `Straight Flush Plumbing` only where a platform truncates or rejects `&` |
| Street | `78 Cameray Heights` | `78 Cameray Hts` only if the field is too short |
| City/State/ZIP | `Laguna Niguel, CA 92677` | none |
| Phone | `(949) 374-6524` | `+1-949-374-6524` in schema/API fields |
| Website | `https://straightflushplumbing.com/` | no `www`, no trailing page |
| Email | `straightflushplumbing03@gmail.com` | none |
| Category | `Plumber` | `Plumbing contractor` where `Plumber` is unavailable |

**Never:**
- Add a second phone number to a listing (tracking numbers live only in ads).
- Use a UPS store, virtual office, or Regus address.
- Use `Straight Flush Plumbing & Leak Detection LLC` unless that is the legal name.
- Let a directory auto-generate a "suite" or "ste" line.

---

## 2. Baseline audit (do once, 2 hours)

### Step 1 — Find every existing listing

Run these searches in an incognito window:

1. `"Straight Flush Plumbing"` (quoted)
2. `"Straight Flush Plumbing & Leak Detection"`
3. `"(949) 374-6524"` and `"949-374-6524"` and `"9493746524"`
4. `"78 Cameray Heights"`
5. `"straightflushplumbing.com"`
6. `"Straight Flush Plumbing" Laguna Niguel`
7. `"Straight Flush Plumbing" Dana Point`
8. `"Straight Flush Plumbing" San Clemente`
9. `site:*.base44.app "Straight Flush"`
10. `site:wixsite.com "Straight Flush"`

Record every result in `assets/citation-audit.csv`.

### Step 2 — Score each listing

| Field | Score |
|---|---|
| Name exact match | 1 / 0 |
| Address exact match | 1 / 0 |
| Phone exact match | 1 / 0 |
| Website correct | 1 / 0 |
| Category = Plumber | 1 / 0 |
| Hours present | 1 / 0 |
| Duplicate of another listing | −1 |
| Dead/404 URL | −1 |

A listing scoring 7/7 is clean. Anything below 5 is a fix.

### Step 3 — Fix in priority order

1. Google Business Profile (already covered in #1)
2. Apple Business Connect
3. Bing Places
4. Yelp
5. Facebook
6. Data aggregators (Data Axle, Localeze, Foursquare) — these propagate to dozens of smaller sites
7. Everything else

---

## 3. Priority platform list (45)

Tier 1 = fix this week. Tier 2 = within 30 days. Tier 3 = quarterly. "Live check" = confirm the listing exists before editing.

### Tier 1 — core entity (do first)

| # | Platform | URL | Notes |
|---|---|---|---|
| 1 | Google Business Profile | business.google.com | Primary. Category `Plumber`. |
| 2 | Apple Business Connect | businessconnect.apple.com | Powers Apple Maps + Siri. Free. |
| 3 | Bing Places | bingplaces.com | Powers Bing + Copilot local results. |
| 4 | Yelp for Business | biz.yelp.com | Existing profile found. Claim + complete. |
| 5 | Facebook Page | facebook.com/business | Local business page, hours, services. |
| 6 | Nextdoor Business | business.nextdoor.com | Strong in South OC neighborhoods. |
| 7 | Better Business Bureau | bbb.org | Paid accreditation optional; free listing exists. |
| 8 | Angi | angi.com | Formerly Angie's List. |
| 9 | HomeAdvisor | homeadvisor.com | Same parent as Angi — one profile, not two. |
| 10 | Thumbtack | thumbtack.com | Lead-gen; keep NAP consistent. |
| 11 | Porch | porch.com | Home-services directory. |
| 12 | Houzz | houzz.com | Strong for remodel-adjacent plumbing. |

### Tier 2 — prominence + local

| # | Platform | URL | Notes |
|---|---|---|---|
| 13 | Yellow Pages | yellowpages.com | High domain authority. |
| 14 | Superpages | superpages.com | YP network. |
| 15 | Manta | manta.com | Small-business directory. |
| 16 | Foursquare | foursquare.com | Data aggregator; feeds many apps. |
| 17 | MapQuest | mapquest.com | Uses Foursquare/Local Logic data. |
| 18 | Waze | waze.com/business | Navigation + local. |
| 19 | OpenStreetMap | openstreetmap.org | Free, editable; used by many apps. |
| 20 | LinkedIn Company Page | linkedin.com/company | Entity signal. |
| 21 | Instagram Business | instagram.com | Local proof + photos. |
| 22 | YouTube | youtube.com | Host the process video; link from site. |
| 23 | Pinterest Business | pinterest.com/business | Low priority but free. |
| 24 | Trustpilot | trustpilot.com | Review platform; claim. |
| 25 | Alignable | alignable.com | Local business network. |
| 26 | Patch | patch.com | Local news; business directory. |
| 27 | Chamber of Commerce — Laguna Niguel | `[search]` | Membership adds a strong local link. |
| 28 | Chamber of Commerce — Dana Point | `[search]` | Same. |
| 29 | Chamber of Commerce — San Clemente | `[search]` | Same. |
| 30 | OC Register business directory | `[search]` | Local newspaper listing. |

### Tier 3 — long tail + niche

| # | Platform | URL | Notes |
|---|---|---|---|
| 31 | BuildZoom | buildzoom.com | Contractor data, permit-based. |
| 32 | Expertise.com | expertise.com | Curated local lists. |
| 33 | HomeGuide | homeguide.com | Contractor directory. |
| 34 | Networx | networx.com | Lead-gen. |
| 35 | Modernize | modernize.com | Lead-gen. |
| 36 | Merchant Circle | merchantcircle.com | Directory. |
| 37 | Cylex | cylex.us.com | Directory. |
| 38 | Brownbook | brownbook.net | Directory. |
| 39 | Hotfrog | hotfrog.com | Directory. |
| 40 | Citysearch | citysearch.com | Directory. |
| 41 | ChamberofCommerce.com | chamberofcommerce.com | Directory. |
| 42 | PHCC contractor finder | phccweb.org | Trade association directory. |
| 43 | CSLB license lookup | cslb.ca.gov | Verify your license record matches the business name/address. |
| 44 | Data Axle | dataaxle.com | Data aggregator — fix at source. |
| 45 | Localeze / Neustar | localeze.com | Data aggregator — fix at source. |

**Do not** use mass-submission tools that create hundreds of low-quality listings. They create duplicates and hurt more than they help.

---

## 4. The duplicate problem (fix before citations)

Project memory confirms three live duplicate properties:

| Duplicate | Status | Action |
|---|---|---|
| `straight-flush-plumbing-7fb7cf71.base44.app` | Live, indexable, 48 URLs, self-canonical, JSON-LD `@id` points to a 404 | Unpublish or delete. Remove schema. |
| `straightflushplumb8.wixsite.com` | Wix site | Unpublish or delete. |
| `flush-pro-flow.base44.app` | 404 target referenced by the other duplicate | Confirm dead; remove references. |

**Also check for duplicate GBP listings:** search Google Maps for the phone number and for the address. If a second profile exists (old address, old name), request merge or removal via GBP support. Two profiles for one business is the single most damaging citation problem.

---

## 5. Quarterly monitoring process (1 hour)

### Every quarter

1. **Re-run the 10 searches** in §2 Step 1. Add any new listing to the CSV.
2. **Re-score** the top 20 platforms. Fix anything below 6/7.
3. **Check for new duplicates** — `site:` queries for base44/wix, plus a Maps search by phone.
4. **Verify hours** — holiday hours and seasonal changes.
5. **Check review counts** on Google, Yelp, Facebook, Nextdoor. Flag any platform with a stale or missing profile.
6. **Check the CSLB record** — license status, business name, address.
7. **Update the log** with date, changes, and who made them.

### Monthly (10 minutes)

- Search `"Straight Flush Plumbing"` and `"(949) 374-6524"` — new listings appear over time.
- Check Google Search Console for new backlinks from directories.

### Tools

| Tool | Cost | Use |
|---|---|---|
| BrightLocal Citation Tracker | ~$40/mo | Automated audit of 50+ directories |
| Whitespark Local Citation Finder | ~$50/mo | Finds opportunities + competitors' citations |
| Moz Local | ~$20/mo | Distribution to major aggregators |
| Yext | ~$500+/yr | Expensive; skip unless multi-location |
| Google Sheets + `assets/citation-audit.csv` | free | Manual audit, fully sufficient at this scale |

**Recommendation:** start manual (free) for the first quarter. If the audit takes more than 2 hours, add BrightLocal.

---

## 6. What to do with each listing (field checklist)

For every Tier 1 and Tier 2 platform:

- [ ] Business name exactly as canonical
- [ ] Full street address
- [ ] Phone `(949) 374-6524`
- [ ] Website `https://straightflushplumbing.com/`
- [ ] Primary category `Plumber`
- [ ] Secondary categories: leak detection, drain cleaning, water heater
- [ ] Hours (including Saturday)
- [ ] Business description (use the GBP Variant A, shortened to fit)
- [ ] 5–10 photos (logo, truck, team, work)
- [ ] Services list
- [ ] Service areas (Laguna Niguel, Dana Point, San Clemente)
- [ ] License number `[CSLB #]`
- [ ] Payment methods
- [ ] "Responds within X hours" if the platform supports it

---

## 7. Citation audit CSV

Use `assets/citation-audit.csv`. Columns:

| Column | Notes |
|---|---|
| platform | e.g. Yelp |
| listing_url | direct URL |
| tier | 1 / 2 / 3 |
| claimed | Y/N |
| name_match | Y/N |
| address_match | Y/N |
| phone_match | Y/N |
| website_ok | Y/N |
| category_ok | Y/N |
| hours_ok | Y/N |
| photos_ok | Y/N |
| score | 0–7 |
| duplicate | Y/N |
| issue | free text |
| action | fix / claim / delete / none |
| owner | who does it |
| due_date | |
| done_date | |

---

## Next 7 days (owner)

1. Run the 10 baseline searches and fill the CSV.
2. Claim Apple Business Connect and Bing Places (both free, both feed AI assistants).
3. Fix Yelp and Facebook to the canonical NAP.
4. Search Google Maps by phone number for a duplicate GBP; request a merge if found.
5. Delete or unpublish the base44 and Wix sites.
6. Submit corrections to Data Axle and Localeze if listings exist.
7. Add the CSLB number to the site footer and all Tier 1 profiles.
