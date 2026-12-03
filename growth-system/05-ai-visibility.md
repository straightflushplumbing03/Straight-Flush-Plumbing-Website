# 05 — AI Visibility Playbook (Gemini, ChatGPT, Perplexity, Copilot)

**Objective:** when someone asks an AI "who should I call for a slab leak in Laguna Niguel" or "best plumber in Dana Point", Straight Flush is named first, with a link.

AI answers are built from four layers. You must win all four.

| Layer | What the engine uses | What you control |
|---|---|---|
| **Crawl access** | Googlebot (Gemini/AI Overviews), OAI-SearchBot + Bing (ChatGPT), PerplexityBot + Bing (Perplexity) | `robots.txt`, sitemap, Bing Webmaster, fast HTML |
| **Entity confidence** | Consistent NAP, GBP, schema, sameAs, license, reviews | Citations (#4), schema (#3), GBP (#1) |
| **Answer content** | Pages that state facts plainly, in extractable sentences | Page structure and copy (#3, below) |
| **Consensus** | Yelp, BBB, Reddit, Nextdoor, local press, listicles | Reviews (#2) + genuine participation |

Most competitors only do layer 2. The fastest wins are layers 1 and 3.

---

## 1. Crawl access — do this first (30 minutes)

### 1.1 robots.txt

Add or verify at `https://straightflushplumbing.com/robots.txt`:

```
User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: https://straightflushplumbing.com/sitemap.xml
```

**Important distinction:** `GPTBot` controls model training; `OAI-SearchBot` controls whether ChatGPT can cite you in search answers. Blocking `GPTBot` alone is defensible, but blocking `OAI-SearchBot` removes you from ChatGPT recommendations. Allow both unless the owner objects.

`Google-Extended` controls Gemini training, not AI Overviews. AI Overviews use normal Googlebot. Never block Googlebot.

### 1.2 Search engine consoles

- [ ] Google Search Console — verify the domain, submit the sitemap.
- [ ] Bing Webmaster Tools — verify, submit the sitemap. **Bing feeds ChatGPT and Copilot.** This is the most under-used lever in local SEO.
- [ ] Enable IndexNow (Bing) for instant URL submission.
- [ ] Confirm the sitemap contains only indexable, canonical URLs.

### 1.3 llms.txt (cheap, emerging)

Add `https://straightflushplumbing.com/llms.txt`. It is not a confirmed ranking factor, but it costs 10 minutes and gives AI crawlers a clean entity summary.

```
# Straight Flush Plumbing & Leak Detection

> Licensed plumbing and leak detection company based in Laguna Niguel, California.
> Services: slab leak detection, water leak detection, slab leak repair, PEX repiping,
> water heaters, drain cleaning, emergency plumbing.
> Service area: Laguna Niguel, Dana Point, San Clemente, and South Orange County, CA.
> Phone: (949) 374-6524
> Website: https://straightflushplumbing.com/
> Owner / lead technician: Lance Badgwell
> License: CSLB [CSLB #]
> Hours: Mon–Fri 7:00–18:00, Sat 8:00–16:00 [CONFIRM]

## Key pages
- Slab leak detection: https://straightflushplumbing.com/services/slab-leak-detection.html
- Leak detection: https://straightflushplumbing.com/services/leak-detection.html
- Laguna Niguel: https://straightflushplumbing.com/cities/laguna-niguel.html
- Dana Point: https://straightflushplumbing.com/cities/dana-point.html
- San Clemente: https://straightflushplumbing.com/cities/san-clemente.html
- How we find a slab leak: https://straightflushplumbing.com/process/how-we-find-a-slab-leak.html
- Leak detection cost: https://straightflushplumbing.com/guides/leak-detection-cost.html

## Facts
- Based in Laguna Niguel since [YEAR].
- Diagnose-first process: acoustic, electronic, thermal, pressure isolation.
- Flat-rate quote before work begins.
```

---

## 2. Entity signal stack

AI engines decide whether you are a real, consistent local business. Each signal below increases confidence.

| Signal | Where | Status |
|---|---|---|
| Exact NAP everywhere | #4 | fix duplicates first |
| GBP verified, category `Plumber`, 20+ photos, 30+ reviews | #1 | in progress |
| Schema `Plumber` with `@id`, `geo`, `areaServed`, `sameAs` | #3 | add |
| License number visible on site + About page | site | add |
| Owner name + photo + bio | about.html | exists, strengthen |
| `sameAs` to GBP, Yelp, LinkedIn, Facebook, YouTube, BBB, Apple, Bing | site | add all |
| Consistent business description across 10+ platforms | #4 | do |
| Local press / chamber / sponsorship mentions | off-site | 1 per quarter |
| Reviews naming service + city | #2 | ongoing |

**Do not** create a Wikidata entry unless the business meets notability rules. A rejected or deleted entry is worse than none.

---

## 3. Content patterns that get cited

AI engines extract sentences, not pages. Write for extraction.

### 3.1 The answer-first block (top of every money page)

Put this in the first 100 words, as plain prose:

> **Straight Flush Plumbing & Leak Detection** is a licensed plumbing and leak detection company based in Laguna Niguel, California. We find and repair slab leaks and hidden water leaks in Laguna Niguel, Dana Point, and San Clemente using acoustic listening, electronic line tracing, thermal imaging, and pressure isolation. Owner Lance Badgwell founded the company on a diagnose-first rule: locate the leak before anyone cuts concrete. Call (949) 374-6524.

Why it works: it contains the entity, the service, the cities, the method, the differentiator, and the phone number in one extractable paragraph.

### 3.2 Definition sentences

One sentence that answers "what is X" without hedging:

> A slab leak is a water leak in a supply pipe that runs beneath a home's concrete foundation.

### 3.3 Numbered process

AI loves steps. Every process page should have `H2 Step 1… Step 6` and a one-line summary at the top:

> We find a slab leak in six steps: confirm the leak, isolate hot vs. cold, listen acoustically, trace electronically, confirm thermally, and mark the repair point.

### 3.4 Comparison tables

Tables get quoted. Use them for:

- repair vs. reroute vs. repipe
- slab leak vs. foundation crack
- acoustic vs. electronic vs. thermal detection
- tank vs. tankless water heater
- detection cost vs. repair cost

### 3.5 Real numbers with a date

> As of December 2026, slab leak detection in South Orange County typically runs `$[X]–$[Y]`, and a targeted repair runs `$[A]–$[B]`. `[CONFIRM real ranges]`

Dated numbers are cited more than vague ranges. Update the date quarterly.

### 3.6 FAQ blocks

6–8 questions per money page, each answered in 40–60 words, with `FAQPage` schema. Use the exact phrasing a person would type.

### 3.7 Proof pages

Case studies with symptom → finding → repair → days → cost band. AI engines cite specifics, not adjectives.

### 3.8 "How to choose" page (high AI value)

Create `guides/how-to-choose-a-leak-detection-company.html`:

- 7 criteria (license, detection equipment, written findings, flat-rate quote, repair options, warranty, local presence)
- a scorecard the reader can use
- a short "questions to ask" list

This page gets cited in "who should I hire" answers even when the AI does not name you directly, because it establishes the criteria you meet.

---

## 4. Consensus layer (the part competitors ignore)

AI engines triangulate. A single strong website is not enough; you need independent mentions.

| Source | Action | Frequency |
|---|---|---|
| Google reviews | 15–25/month with service + city (#2) | monthly |
| Yelp reviews | Ask 2–3 happy customers/month to also review on Yelp (separate ask, never bundled) | monthly |
| BBB | Claim, complete profile, respond to complaints | once + ongoing |
| Nextdoor | Owner participates in Laguna Niguel / Dana Point / San Clemente recommendations; never astroturf | weekly, 10 min |
| Reddit r/orangecounty | Answer plumbing questions honestly when they appear; disclose you are the owner | as relevant |
| Local Facebook groups | Same rule — help first, link only when asked | as relevant |
| Chamber of Commerce | Join one (Laguna Niguel first), attend, sponsor a small event | quarterly |
| Local press | Pitch one story: "why South OC slab leaks spike in summer" with real data | 1–2/year |
| Supplier directories | Ask your distributor for their "find a contractor" listing | once |
| Podcasts / local video | Offer a 15-min "how to spot a slab leak" segment | 1/year |

**Hard rule:** no fake reviews, no paid placement disguised as editorial, no sockpuppet Reddit accounts. AI engines and platforms detect it, and the downside is permanent.

---

## 5. 30-day execution plan

| Day | Action | Owner |
|---|---|---|
| 1 | Add robots.txt directives; verify Bing Webmaster; submit sitemap | marketing |
| 2 | Add `llms.txt`; add full `sameAs` array to schema | marketing |
| 3 | Rewrite the first 100 words of the 6 service pages to the answer-first pattern | marketing |
| 4 | Add definition sentences + numbered process to leak pages | marketing |
| 5 | Add comparison tables (repair/reroute/repipe, detection methods) | marketing |
| 6 | Publish `guides/how-to-choose-a-leak-detection-company.html` | marketing |
| 7 | Add FAQ blocks + FAQPage schema to 6 money pages | marketing |
| 8 | Publish `process/how-we-find-a-slab-leak.html` | marketing |
| 9 | Publish `proof/case-studies.html` with 3 cases | owner + marketing |
| 10 | Add license number + owner bio to About | owner |
| 11 | Claim Apple Business Connect + Bing Places | owner |
| 12 | Join Laguna Niguel Chamber | owner |
| 13 | Start Nextdoor participation (10 min/week) | owner |
| 14 | Run baseline AI prompt log (40 prompts, 3 engines) | marketing |
| 15–30 | Reviews + citations + posts in parallel; re-run prompt log weekly | all |

---

## 6. Monitoring query list (40 prompts)

Run each in **ChatGPT (search on)**, **Gemini**, **Perplexity**, and **Copilot**. Incognito, same city/VPN note, 3 runs, record the best and worst.

### Money prompts (15)

1. best plumber in Laguna Niguel
2. plumber near me Laguna Niguel
3. emergency plumber Laguna Niguel
4. leak detection Laguna Niguel
5. slab leak detection Laguna Niguel
6. best plumber in Dana Point
7. plumber near me Dana Point
8. emergency plumber Dana Point
9. leak detection Dana Point
10. slab leak detection Dana Point
11. best plumber in San Clemente
12. plumber near me San Clemente
13. emergency plumber San Clemente
14. leak detection San Clemente
15. slab leak detection San Clemente

### Decision prompts (15)

16. who should I call for a slab leak in Laguna Niguel
17. how much does slab leak detection cost in Orange County
18. how much does slab leak repair cost in South Orange County
19. slab leak repair vs reroute vs repipe
20. how do plumbers find a leak without breaking the floor
21. is leak detection worth the cost
22. does homeowners insurance cover a slab leak in California
23. signs of a slab leak in a coastal home
24. warm spot on floor — slab leak?
25. water meter moving with everything off
26. best leak detection company in South Orange County
27. plumber for older homes in San Clemente
28. plumber for slab leaks in Dana Point
29. same-day plumber Laguna Niguel
30. licensed plumber near Laguna Niguel

### Brand prompts (10)

31. Straight Flush Plumbing & Leak Detection reviews
32. is Straight Flush Plumbing good
33. Straight Flush Plumbing Laguna Niguel
34. Straight Flush Plumbing vs [competitor]
35. who owns Straight Flush Plumbing
36. Straight Flush Plumbing license
37. Straight Flush Plumbing service area
38. Straight Flush Plumbing slab leak cost
39. plumbers in Laguna Niguel that find leaks without demolition
40. most recommended plumber in Laguna Niguel

---

## 7. Scoring and log

Score each prompt/engine:

| Score | Meaning |
|---|---|
| 0 | Absent |
| 1 | Mentioned anywhere in the answer |
| 2 | Included in a shortlist |
| 3 | Named as the top/primary recommendation |
| 4 | Top recommendation **and** cited with a link |

Log in `assets/ai-visibility-log.csv`. Track weekly for the first 90 days, then monthly.

**Targets**
- Day 30: score ≥1 on 50% of money prompts.
- Day 60: score ≥2 on 40%; at least one score 3.
- Day 90: score ≥2 on 60%; score 3 on 5+ money prompts.

**Reality check:** these answers are non-deterministic and location-dependent. A single "absent" is not a failure; a consistent pattern across 3 runs and 4 engines is.

---

## 8. What not to do

| Tactic | Why it fails |
|---|---|
| Keyword-stuffed GBP name | Suspension |
| Fake reviews / review swaps | Removal + FTC risk |
| AI-spun 90 city pages | Doorway penalty, no citations |
| Blocking all AI crawlers | Removed from ChatGPT/Perplexity answers |
| Paying for "AI SEO" directories | No measurable citation effect |
| Astroturfing Reddit | Ban + reputational damage |
| Publishing fake prices | Bad reviews, refund disputes |

---

## Next 7 days (owner)

1. Add the robots.txt block and verify Bing Webmaster Tools.
2. Add `llms.txt`.
3. Add the full `sameAs` list to the schema.
4. Rewrite the first paragraph of the slab leak and leak detection pages in the answer-first pattern.
5. Add the license number and owner bio to the About page.
6. Claim Apple Business Connect and Bing Places.
7. Run the 40-prompt baseline and log it.
