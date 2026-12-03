# 03 — Website Information Architecture & Page Specs

The site already has 55 pages and a strong leak-detection foundation. This is not a rebuild. It is a **gap-fill + consolidation** plan: add the missing service×city pages, add the missing money pages, and tighten internal links so every page has one job.

**Existing assets to keep (do not duplicate):**
- 6 service pages (`services/`)
- 15 city pages (`cities/`) including Dana Point, San Clemente, Laguna Niguel
- 21 Academy symptom/education articles (`academy/`)
- 3 cost/decision guides (`guides/`)
- 5 insurance pages (`insurance/`)
- Home, About, Contact, Service Areas

---

## 1. Target architecture

```
/
├── index.html                                  (brand + 3-city + leak wedge)
├── about.html                                  (entity + Lance + license)
├── contact.html                                (call / form / hours)
├── service-areas.html                          (hub → 15 cities)
│
├── services/
│   ├── leak-detection.html                     ★ money page (upgrade)
│   ├── slab-leak-detection.html                ★ money page (upgrade)
│   ├── slab-leak-repair.html                   + NEW (repair intent)
│   ├── emergency-plumber.html                  + NEW (urgent intent)
│   ├── pex-repiping.html
│   ├── water-heater-services.html
│   ├── drain-services.html
│   ├── plumbing-repair.html
│   │
│   ├── slab-leak-detection-laguna-niguel.html  + NEW (P1)
│   ├── slab-leak-detection-dana-point.html     + NEW (P2)
│   ├── slab-leak-detection-san-clemente.html   + NEW (P3)
│   ├── leak-detection-laguna-niguel.html       + NEW (P4)
│   ├── leak-detection-dana-point.html          + NEW (phase 2)
│   └── leak-detection-san-clemente.html        + NEW (phase 2)
│
├── cities/
│   ├── laguna-niguel.html                      ★ flagship city page
│   ├── dana-point.html
│   ├── san-clemente.html
│   └── … 12 more
│
├── process/
│   └── how-we-find-a-slab-leak.html            + NEW (AI citation asset)
│
├── proof/
│   └── case-studies.html                       + NEW (AI citation + trust)
│
├── guides/
│   ├── leak-detection-cost.html
│   ├── slab-leak-repair-cost.html
│   └── repair-vs-reroute-vs-repipe.html
│
├── academy/                                    (21 symptom/education articles)
└── insurance/                                  (5 claim-support pages)
```

**URL rules**
- Keep `.html` files and the existing flat structure. Do not introduce a framework.
- New service×city pages live in `services/` with the pattern `[service]-[city].html`. Max 9 of these (3 services × 3 cities). Do not generate 15 cities × 6 services = 90 pages; that is a doorway penalty.
- One canonical URL per page. Self-canonical. In sitemap.
- Root-level `.html` stubs stay `noindex, nofollow` and canonical to the subdirectory page.

---

## 2. Query → page map (prevents cannibalization)

| Query intent | Target page |
|---|---|
| plumber laguna niguel | `cities/laguna-niguel.html` |
| plumber dana point | `cities/dana-point.html` |
| plumber san clemente | `cities/san-clemente.html` |
| emergency plumber [city] | `services/emergency-plumber.html` |
| leak detection [city] | `services/leak-detection-[city].html` (P4, then phase 2) |
| slab leak detection [city] | `services/slab-leak-detection-[city].html` (P1–P3) |
| slab leak repair [city] | `services/slab-leak-repair.html` + city section |
| slab leak detection (general) | `services/slab-leak-detection.html` |
| water leak detection (general) | `services/leak-detection.html` |
| how much does leak detection cost | `guides/leak-detection-cost.html` |
| slab leak repair cost | `guides/slab-leak-repair-cost.html` |
| repair vs reroute vs repipe | `guides/repair-vs-reroute-vs-repipe.html` |
| warm spot on floor / meter moving / water bill high | matching `academy/` article |
| does insurance cover a slab leak | `insurance/does-insurance-cover-slab-leaks.html` |
| how do plumbers find leaks without cutting walls | `process/how-we-find-a-slab-leak.html` |
| real examples / before-after | `proof/case-studies.html` |

**Rule:** each page owns one primary query. If a page starts ranking for another page's query, add an internal link to the owner page and remove the competing H2.

---

## 3. The 10 page specs

Character counts are targets: title ≤60, meta ≤155.

---

### P1 — Slab leak detection, Laguna Niguel (highest priority)

- **URL:** `/services/slab-leak-detection-laguna-niguel.html`
- **Primary query:** slab leak detection Laguna Niguel
- **Secondary:** slab leak Laguna Niguel, slab leak repair Laguna Niguel, leak under slab Laguna Niguel, slab leak detection near me
- **Title (57):** `Slab Leak Detection Laguna Niguel, CA | Straight Flush`
- **Meta (151):** `Slab leak detection in Laguna Niguel. Acoustic, electronic and thermal locating before any concrete is cut. Local, owner-run. Call (949) 374-6524.`
- **H1:** `Slab leak detection in Laguna Niguel, without the guesswork.`

**Outline**
1. H2 — Why Laguna Niguel homes get slab leaks
   - 1970s–1990s tract housing, copper supply lines under slab, soil movement in the San Joaquin Hills foothills, hot-water lines under higher pressure.
   - Name neighborhoods: Niguel Ranch, Marina Hills, Bear Brand, Laguna Crest, Kite Hill, Rancho Niguel. `[CONFIRM]` which you actually serve most.
   - Name the water provider (Moulton Niguel Water District) and what hard water does to copper. `[CONFIRM]`
2. H2 — The five signs we see most in Laguna Niguel
   - Warm spot on the floor, meter moving with everything off, water bill jump, sound of running water at night, damp carpet edge.
   - Link each sign to its Academy article.
3. H2 — How we find it (step by step)
   - Isolate hot vs cold → pressure test → acoustic listen → electronic trace → thermal confirm → mark the floor.
   - Link to `process/how-we-find-a-slab-leak.html`.
4. H2 — What it costs in Laguna Niguel
   - Detection flat-rate range, repair vs reroute vs repipe ranges, what changes the price (access, slab type, second leak).
   - Link to both cost guides.
5. H2 — Repair, reroute, or repipe: which one your house needs
   - Decision table: one leak on a sound line → repair; second leak same line → reroute; failing copper throughout → repipe.
6. H2 — A real Laguna Niguel example
   - 300–400 words, one job: street type (no house number), year built, symptom, finding, fix, days, cost band. Photo before/after.
7. H2 — FAQ (5 questions, FAQPage schema)
   - Do I have to move out? Will insurance cover it? How long? Will you cut my whole floor? Do you repair after detection?
8. H2 — Book a Laguna Niguel leak inspection
   - Phone, form, hours, "same-day often available," service-area note.

**Internal links out:** slab-leak-detection, leak-detection, slab-leak-repair, guides/slab-leak-repair-cost, academy/warm-spot-on-floor-slab-leak, academy/water-meter-still-moving-everything-off, cities/laguna-niguel, proof/case-studies.
**Links in:** cities/laguna-niguel, services/slab-leak-detection, academy articles, homepage.

---

### P2 — Slab leak detection, Dana Point

- **URL:** `/services/slab-leak-detection-dana-point.html`
- **Title (55):** `Slab Leak Detection Dana Point, CA | Straight Flush`
- **Meta (149):** `Slab leak detection in Dana Point and Capistrano Beach. Coastal homes, older copper, salt-air corrosion. Locate before you cut. Call (949) 374-6524.`
- **H1:** `Slab leak detection for Dana Point's coastal homes.`

**Outline**
1. H2 — Why coastal Dana Point leaks differently
   - Salt air corrosion, hillside slabs, ocean-view terraces, 1960s–1980s builds, soil creep on slopes.
   - Neighborhoods: Lantern Village, Del Obispo, Monarch Beach, Capistrano Beach, Dana Hills. `[CONFIRM]`
   - Water provider: South Coast Water District. `[CONFIRM]`
2. H2 — Signs a Dana Point slab is leaking
3. H2 — Detection that does not wreck a coastal remodel
   - Emphasize preserving tile, travertine, hardwood; targeted access.
4. H2 — Hot-side vs cold-side: why it matters at the beach
   - Hot leaks damage flooring faster; cold leaks show on the meter.
5. H2 — Cost and options in Dana Point
6. H2 — A Dana Point job walkthrough
7. H2 — FAQ (5)
8. H2 — Book a Dana Point inspection

**Local detail required:** at least 2 named neighborhoods, 1 named water provider, 1 housing-stock fact, 1 photo taken in Dana Point.

---

### P3 — Slab leak detection, San Clemente

- **URL:** `/services/slab-leak-detection-san-clemente.html`
- **Title (57):** `Slab Leak Detection San Clemente, CA | Straight Flush`
- **Meta (152):** `Slab leak detection in San Clemente, Talega and Forster Ranch. Long under-slab runs, hard water, Spanish-style slabs. Call (949) 374-6524.`
- **H1:** `Slab leak detection from the pier to Forster Ranch.`

**Outline**
1. H2 — San Clemente housing stock and why leaks hide
   - Long single-story runs, Spanish-style slab-on-grade, 1960s–2000s, hard water, Talega and Forster Ranch construction differences.
   - Neighborhoods: Talega, Forster Ranch, Marblehead, Rancho San Clemente, Pier Bowl. `[CONFIRM]`
   - Water provider: City of San Clemente / `[CONFIRM]` SMWD for Talega.
2. H2 — The San Clemente signs we get called for
3. H2 — How we isolate a leak on a long run
   - Zone isolation, meter test, acoustic, tracer, thermal.
4. H2 — Repair vs reroute vs repipe in a long-run house
5. H2 — Cost ranges
6. H2 — A San Clemente case
7. H2 — FAQ (5)
8. H2 — Book an inspection

---

### P4 — Water leak detection, Laguna Niguel (broader than slab)

- **URL:** `/services/leak-detection-laguna-niguel.html`
- **Title (55):** `Water Leak Detection Laguna Niguel | Straight Flush`
- **Meta (148):** `Hidden water leak detection in Laguna Niguel — slab, wall, yard and pool-line leaks. Non-invasive locating, written findings. Call (949) 374-6524.`
- **H1:** `Water leak detection in Laguna Niguel, inside and under the house.`

**Outline**
1. H2 — Where Laguna Niguel leaks actually happen (slab / wall / yard / irrigation / water heater)
2. H2 — The 10-minute meter test every homeowner should run
3. H2 — Our detection toolkit (acoustic, electronic, thermal, pressure isolation, moisture meter)
4. H2 — Slab vs wall vs yard: how the diagnosis changes
5. H2 — What detection costs and what happens next
6. H2 — Neighborhoods we cover
7. H2 — FAQ (5)
8. H2 — Book a leak inspection

---

### P5 — Emergency plumber (all three cities)

- **URL:** `/services/emergency-plumber.html`
- **Title (58):** `Emergency Plumber | Laguna Niguel, Dana Point, San Clemente`
- **Meta (150):** `Active leak, burst pipe or no water? Emergency plumbing in Laguna Niguel, Dana Point and San Clemente. Call (949) 374-6524 for the next window.`
- **H1:** `Emergency plumber for South Orange County — call first, then shut the water off.`

**Outline**
1. H2 — Do this right now (3-step shut-off box)
   - Main valve location, water heater shut-off, what to move.
2. H2 — What counts as an emergency
   - Active leak, burst pipe, sewage backup, no hot water in winter, gas smell (call SoCalGas first).
3. H2 — Response times by city
   - Laguna Niguel / Dana Point / San Clemente — realistic windows, not "24/7 in 15 minutes."
4. H2 — What we bring
5. H2 — Emergency pricing (no surprise overtime)
6. H2 — When it is not an emergency (save the call-out fee)
7. H2 — FAQ (5)
8. H2 — Call now

**Do not** claim 24/7 unless a human answers. If after-hours goes to voicemail, say "after-hours calls returned by 7am."

---

### P6 — Slab leak repair (separate from detection)

- **URL:** `/services/slab-leak-repair.html`
- **Title (58):** `Slab Leak Repair | Laguna Niguel, Dana Point, San Clemente`
- **Meta (150):** `Targeted slab leak repair, reroute or repipe after detection. Written options and flat-rate pricing before work starts. Call (949) 374-6524.`
- **H1:** `Slab leak repair: fix the leak, not the whole floor.`

**Outline**
1. H2 — Detection first, repair second
2. H2 — Three repair paths (table: best for / disruption / lifespan / cost band)
   - Targeted spot repair, reroute overhead, whole-house repipe.
3. H2 — What the repair day looks like
   - Floor protection, cut size, pressure test, patch, cleanup.
4. H2 — Permits and inspection
5. H2 — What can go wrong (and how we prevent it)
6. H2 — Repair cost ranges by city
7. H2 — FAQ (5)
8. H2 — Book a repair

---

### P7 — Leak detection (core money page — upgrade)

- **URL:** `/services/leak-detection.html`
- **Title (60):** `Leak Detection Services | Acoustic, Electronic & Thermal | OC`
- **Meta (150):** `Professional water leak detection in Orange County using acoustic, electronic and thermal imaging. Find hidden leaks before any demolition begins.`
- **H1 (keep):** `A leak you can't see is still a leak we can find.`

**Upgrade checklist**
- [ ] Add a 3-sentence "what we do" answer directly under the H1 (AI-extractable definition).
- [ ] Add H2 "How leak detection works, step by step" with numbered steps + photos.
- [ ] Add H2 "What it costs" with a real range and a link to the cost guide.
- [ ] Add H2 "Leak types we find" (slab, wall, yard, pool line, water heater, irrigation).
- [ ] Add H2 "Where we do this" with links to the 3 city service pages.
- [ ] Add 6-question FAQ with FAQPage schema.
- [ ] Add 3 recent review snippets.
- [ ] Add internal links to slab-leak-detection, slab-leak-repair, emergency-plumber, process page.

---

### P8 — Laguna Niguel city page (flagship)

- **URL:** `/cities/laguna-niguel.html`
- **Title (57):** `Plumber in Laguna Niguel, CA | Leak Detection | Straight Flush`
- **Meta (152):** `Local plumber and leak detection team based in Laguna Niguel. Slab leaks, repipes, water heaters, drains. Owner-run. Call (949) 374-6524.`
- **H1 (keep or tighten):** `Laguna Niguel plumbing and leak detection, from your neighbors.`

**Outline**
1. H2 — We are based here (entity + proximity statement)
   - Address, years serving, neighborhoods.
2. H2 — What we do in Laguna Niguel (service grid linking to each service page)
3. H2 — Laguna Niguel leak detection (link P1 and P4)
4. H2 — Neighborhoods and housing stock
   - Niguel Ranch, Marina Hills, Bear Brand, Laguna Crest, Kite Hill, Rancho Niguel; 1970s–90s tract homes; copper under slab; Moulton Niguel Water District.
5. H2 — Recent Laguna Niguel jobs (3 short proofs with photos)
6. H2 — Reviews from Laguna Niguel
7. H2 — FAQ (6)
8. H2 — Book / call

**Why:** this page should be the strongest city page on the site. It supports both "plumber Laguna Niguel" and the leak cluster, and it is the page AI engines will cite for local proof.

---

### P9 — Process page (AI citation asset)

- **URL:** `/process/how-we-find-a-slab-leak.html`
- **Title (52):** `How We Find a Slab Leak Without Breaking Your Floor`
- **Meta (149):** `Step-by-step: how acoustic listening, electronic tracing and thermal imaging locate a slab leak before any concrete is cut. Call (949) 374-6524.`
- **H1:** `How we find a slab leak without breaking your floor.`

**Outline**
1. H2 — Step 1: confirm there is a leak (meter + pressure isolation)
2. H2 — Step 2: determine hot side or cold side
3. H2 — Step 3: listen (acoustic)
4. H2 — Step 4: trace (electronic)
5. H2 — Step 5: confirm (thermal / moisture)
6. H2 — Step 6: mark and quote
7. H2 — What we do not do (no exploratory demolition, no guessing)
8. H2 — Equipment list with photos
9. H2 — FAQ (4)

**Why this page wins AI citations:** it answers "how does leak detection work" with a clean numbered process, named equipment, and a clear entity. Add `HowTo` schema.

---

### P10 — Case studies / proof page

- **URL:** `/proof/case-studies.html`
- **Title (55):** `Slab Leak & Repipe Case Studies | South Orange County`
- **Meta (150):** `Real South Orange County leak detection and repipe jobs: symptoms, findings, repair, cost band and timeline. Laguna Niguel, Dana Point, San Clemente.`
- **H1:** `Real leaks, real findings, real numbers.`

**Outline**
1. H2 — How to read these cases (anonymized, real)
2. H2 — Case 1: hot-water slab leak, Laguna Niguel (warm tile)
3. H2 — Case 2: cold-water slab leak, San Clemente (meter moving)
4. H2 — Case 3: second leak → reroute, Dana Point
5. H2 — Case 4: failing copper → whole-house PEX repipe
6. H2 — What these cases have in common
7. H2 — Book your diagnosis

Each case: symptom → what the homeowner tried → detection finding → options quoted → chosen path → days → cost band → photo.

---

## 4. Supporting FAQ / symptom cluster (already built — link it)

These Academy pages are the symptom net. Each must link to P1–P6 and the matching city page.

| Symptom article | Link to |
|---|---|
| `academy/warm-spot-on-floor-slab-leak.html` | P1, P2, P3, P6 |
| `academy/water-meter-still-moving-everything-off.html` | P4, P1 |
| `academy/why-is-my-water-bill-so-high.html` | P4, cost guide |
| `academy/sound-of-running-water-in-wall.html` | leak-detection |
| `academy/what-is-a-slab-leak.html` | P1–P3 |
| `academy/slab-leak-vs-foundation-crack.html` | P6 |
| `academy/hot-water-vs-cold-water-slab-leaks.html` | P1–P3 |
| `academy/how-long-does-slab-leak-repair-take.html` | P6 |
| `academy/is-leak-detection-worth-the-cost.html` | leak-detection |
| `academy/multiple-slab-leaks-same-house.html` | P6, repipe |
| `academy/slab-leaks-in-older-orange-county-homes.html` | all 3 city pages |
| `academy/how-plumbers-find-leaks-without-cutting-walls.html` | P9 |
| `academy/acoustic-leak-detection-explained.html` | P9 |
| `academy/electronic-pipe-locating-explained.html` | P9 |
| `academy/thermal-imaging-leak-detection-explained.html` | P9 |
| `academy/preventing-slab-leaks.html` | P4 |
| `academy/water-pressure-and-pipe-health.html` | plumbing-repair |
| `academy/why-two-plumbers-give-different-quotes.html` | about / trust |
| `academy/hidden-costs-of-ignoring-a-leak.html` | P6 |
| `academy/annual-plumbing-checkup-checklist.html` | plumbing-repair |
| `academy/copper-vs-pex-pipes.html` | repiping |

**Add 3 new FAQ pages only if they do not already exist:**
- `academy/does-homeowners-insurance-cover-slab-leak-repair.html` (or link the insurance page)
- `academy/slab-leak-repair-vs-reroute-vs-repipe.html` (or link the guide)
- `academy/how-to-find-your-main-water-shutoff-valve.html` (supports emergency page)

---

## 5. Internal linking rules

1. Every service×city page links to: its parent service, its city page, the cost guide, the process page, 2 Academy articles, and the contact page.
2. Every Academy article links to 1 service page and 1 city page in the first 300 words.
3. Every city page links to all 6 service pages and the 3 leak pages.
4. Homepage links to: slab-leak-detection, leak-detection, emergency-plumber, the 3 city pages, process, proof.
5. Footer links: 6 services, 3 target cities, process, proof, contact.
6. No orphan pages. Every new page must be linked from at least 2 existing pages before it goes live.

---

## 6. Schema

### 6.1 Sitewide `Plumber` (already present — tighten it)

```json
{
  "@context": "https://schema.org",
  "@type": "Plumber",
  "@id": "https://straightflushplumbing.com/#business",
  "name": "Straight Flush Plumbing & Leak Detection",
  "alternateName": "Straight Flush Plumbing",
  "slogan": "Always A Safe Bet",
  "url": "https://straightflushplumbing.com/",
  "telephone": "+1-949-374-6524",
  "email": "straightflushplumbing03@gmail.com",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "78 Cameray Heights",
    "addressLocality": "Laguna Niguel",
    "addressRegion": "CA",
    "postalCode": "92677",
    "addressCountry": "US"
  },
  "geo": {"@type": "GeoCoordinates", "latitude": 33.5225, "longitude": -117.7075},
  "areaServed": [
    {"@type": "City", "name": "Laguna Niguel"},
    {"@type": "City", "name": "Dana Point"},
    {"@type": "City", "name": "San Clemente"}
  ],
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "07:00", "closes": "18:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "16:00"}
  ],
  "sameAs": [
    "https://share.google/WcJBYE3uu5FsppBTR",
    "https://www.yelp.com/biz/straight-flush-plumbing-and-leak-detection-laguna-niguel-3"
  ],
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Plumbing and Leak Detection Services",
    "itemListElement": [
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Slab Leak Detection"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Water Leak Detection"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Slab Leak Repair"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "PEX Repiping"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Water Heater Repair"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Drain Cleaning"}}
    ]
  }
}
```

**Fixes required:** `@id` is currently missing (add it so other schema can reference the business), `priceRange` missing, `geo` missing, `openingHoursSpecification` missing, and `sameAs` should not point to any duplicate host.

### 6.2 Service (one per service and service×city page)

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Slab Leak Detection",
  "name": "Slab Leak Detection in Laguna Niguel",
  "description": "Acoustic, electronic and thermal locating of slab leaks in Laguna Niguel before any concrete is cut.",
  "provider": {"@id": "https://straightflushplumbing.com/#business"},
  "areaServed": {"@type": "City", "name": "Laguna Niguel"},
  "url": "https://straightflushplumbing.com/services/slab-leak-detection-laguna-niguel.html",
  "offers": {
    "@type": "Offer",
    "priceCurrency": "USD",
    "priceSpecification": {
      "@type": "PriceSpecification",
      "price": "0",
      "description": "Flat-rate quote after phone triage; final price confirmed before work."
    }
  }
}
```

Remove the dummy `price: "0"` if you publish a real range. Never publish a fake price.

### 6.3 FAQPage (every money page)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do I have to move out during a slab leak repair?",
      "acceptedAnswer": {"@type": "Answer", "text": "Usually not. Most targeted slab repairs are completed in a day with water restored the same visit. A whole-house repipe may require one night without water."}
    },
    {
      "@type": "Question",
      "name": "Will my insurance cover a slab leak?",
      "acceptedAnswer": {"@type": "Answer", "text": "Many policies cover sudden accidental damage and access or tear-out, but not the pipe repair itself. We provide photos and a written finding to support your claim."}
    }
  ]
}
```

### 6.4 BreadcrumbList (all subpages)

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://straightflushplumbing.com/"},
    {"@type": "ListItem", "position": 2, "name": "Services", "item": "https://straightflushplumbing.com/services/leak-detection.html"},
    {"@type": "ListItem", "position": 3, "name": "Slab Leak Detection Laguna Niguel", "item": "https://straightflushplumbing.com/services/slab-leak-detection-laguna-niguel.html"}
  ]
}
```

### 6.5 Review / AggregateRating — only for displayed, verifiable reviews

Do not mark up a rating you cannot show on the page. If you embed reviews, mark up only those. See `02-review-engine.md` §7.

---

## 7. On-page rules for every money page

| Element | Rule |
|---|---|
| Title | ≤60 chars, city + service + brand, no stuffing |
| Meta | ≤155 chars, includes phone and a benefit |
| H1 | One per page, natural language, contains service + city |
| First 100 words | Answer "what, where, who" in plain sentences (AI extractable) |
| H2s | 6–9, each a real question or topic, not keyword fragments |
| Local proof | ≥2 named neighborhoods, 1 water provider, 1 housing-stock fact |
| Photos | ≥3 original, one from the named city |
| Internal links | ≥6 out, ≥2 in |
| Schema | LocalBusiness reference + Service + FAQPage + Breadcrumb |
| CTA | Phone above the fold + at the end; form; hours |
| Word count | 900–1,600 for service×city; 1,500–2,500 for core service |
| Duplicate risk | <20% overlap with sibling city pages — rewrite the local sections, do not swap city names |

---

## 8. Build order

| Order | Page | Reason |
|---|---|---|
| 1 | P1 Laguna Niguel slab leak | Home turf + highest-intent leak query |
| 2 | P8 Laguna Niguel city page upgrade | Supports P1 and all plumbing queries |
| 3 | P7 leak detection upgrade | Parent page for the cluster |
| 4 | P9 process page | AI citation asset, links to everything |
| 5 | P2 Dana Point slab leak | Second city |
| 6 | P3 San Clemente slab leak | Third city |
| 7 | P6 slab leak repair | Captures repair intent |
| 8 | P5 emergency plumber | High-intent, currently missing |
| 9 | P4 leak detection Laguna Niguel | Broader leak term |
| 10 | P10 case studies | Proof + AI citations |

---

## Next 7 days (owner)

1. Approve the 10-page list and the URL pattern.
2. Supply the license number, real hours, and price bands for the schema and pages.
3. Confirm which neighborhoods and water providers to name in each city.
4. Publish P1 (Laguna Niguel slab leak) with 3 original photos.
5. Publish P9 (process page) — it is fast to write and feeds every other page.
6. Add internal links from the 21 Academy articles to the new pages.
7. Add all new URLs to the sitemap and request indexing in Search Console.
