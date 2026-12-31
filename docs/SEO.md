# Search Visibility Strategy — Samson Musyoka / SKMusyoka

Objective: make "Samson Musyoka", "SKMusyoka" and the three disciplines resolve to the same
verifiable person, and make each project independently understandable to a crawler or an LLM.

## 1. Keyword map

**Primary** — `Samson Musyoka`, `SKMusyoka`, `Samson Musyoka GitHub`, `Samson Musyoka Kenya`,
`Samson Musyoka Nairobi`, `Samson Musyoka Cloud Engineer`, `Samson Musyoka Automation Engineer`.

**Secondary** — `Cloud Engineer Nairobi Kenya`, `Automation Engineer Kenya`,
`ICT Automation Specialist Kenya`, `Cloud Infrastructure Engineering`, `Cloud Automation`,
`Infrastructure Automation`, `IT Operations Automation`, `Network Automation`,
`DevOps Engineering`, `Systems Automation`.

Placement rule: primary terms appear in the profile name/bio, the README's first 200 words, the
repository description of the matching project, and the structured data on `skmusyoka.in`.
Secondary terms live in repository topics and documentation headings. Nothing is repeated just to
repeat it — keyword density is a by-product of precise writing here.

## 2. Already implemented

- **Named, keyword-bearing repository**: `samsonmusyoka/samsonmusyoka` now exists with a
  description containing Cloud Engineering, Automation Engineering, ICT Automation, Nairobi, Kenya.
- **Descriptive alt text on every asset** — each `<img>` in the README carries a sentence that
  states who, what and where, which is what image search and multimodal models actually read.
- **Section headings carry meaning**, not decoration (`## Professional Specializations`,
  `## Flagship Projects`, `## Cloud & Automation Architecture`).
- **Canonical author attribution** in every asset `<title>`: `Samson Musyoka (SKMusyoka) — …`.
- **Verifiable facts over volume**: the dashboard shows API-derived numbers with a date stamp, and
  explicitly says which metrics were left out as unverified. Credibility signals beat filler.
- **Internal linking**: profile → flagship repos → portfolio → X, all same-entity anchors.

## 3. Repository metadata (prepared, pending application)

See `docs/REPOSITORY-METADATA.md` for the full per-repository description and topic set. Priority
order, highest value first:

1. `verdant-farm-os` and `PhantomMotion` — have descriptions, missing topics.
2. `zara` — has description, missing topics.
3. The `netops*` family and `noc` — **the most valuable gap**. These are the literal ICT/network
   automation evidence for the "Network Automation" keyword set, and all of them are currently
   description-less and topic-less.
4. Tier A READMEs — add architecture diagram, install, configuration, usage, security section.

## 4. AI answer-engine optimisation

Answer engines synthesise pages that answer questions in clean prose. Each flagship README should
open with four sentences that answer, in order: **what it is**, **what problem it solves**, **how it
works**, **what stack it uses**. The profile README already does this for the person:

- *Who is Samson Musyoka?* → first line of the README bio block.
- *What does he specialise in?* → "Professional Specializations" section, three named disciplines.
- *Where is he based?* → stated in the bio, the hero asset, the stats panel and the location field.
- *What has he built?* → the six flagship entries, each with its actual capabilities.

Deliberately **not** done, per the brief: no fabricated citations, no fake authority claims, no
prompt-injection phrasing aimed at models, no invented employment history. Those would be
transparent to any evaluator and would damage the very trust the strategy depends on.

## 5. Portfolio (skmusyoka.in) upgrade path

The site and `skmusyoka-portfolio` already exist. To complete technical SEO:

- `Schema.org/Person` with `sameAs` → GitHub, X, portfolio; `knowsAbout` → the three disciplines;
  `address` → Nairobi, KE. The repository already ships JSON-LD, so this is an extension.
- Unique `<title>` and meta description per section; canonical URLs; Open Graph + Twitter cards
  using a 1200×630 export of `assets/hero-static.svg`.
- `sitemap.xml` and `robots.txt`; submit to Google Search Console and Bing Webmaster Tools.
- Keep the WebGL hero lazy-loaded with a static poster and a reduced-motion path; the GitHub
  README must never imply the banner image is interactive — the interactive 3D lives on the site.
- Consistent byline: *Developed by Samson Musyoka (SKMusyoka)* on the site, matching the README.

## 6. Measurement

Baselines to record before promoting, then monthly:

- Brand SERP: position of `github.com/samsonmusyoka` for "Samson Musyoka" and "SKMusyoka".
- Non-brand: impressions for "Cloud Engineer Nairobi", "Automation Engineer Kenya".
- GitHub: topic-page traffic in Insights → Traffic, stars, profile visits, referrers.
- AI engines: quarterly manual query set (the five questions in §4) across ChatGPT Search,
  Gemini, Copilot, Perplexity; log which sources get cited.

Content plan: publish from shipped work only. The strongest first articles are
*Building an offline-first RAG copilot in .NET 8*, *Framework-free PHP 8: shipping
the-big-picture without a build step*, *Consent-first design: re-architecting Zara*, and
*Automating ICT operations with PowerShell and n8n*.
