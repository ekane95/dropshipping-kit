---
name: dropshipping-kit
description: Use when planning, launching or running a dropshipping or small e-commerce store that sells to consumers in Germany or the EU, including Shopify setup, product selection, German/EU legal requirements (Gewerbe, VAT, OSS, Impressum, Widerruf, GPSR, VerpackG, WEEE), margins and ad budgets, SEO, AEO (being cited by ChatGPT, Claude, Perplexity, Google AI Overviews), TikTok/Meta ads, e-mail marketing, expansion to Austria, the Netherlands or France, suppliers and customer service.
---

# dropshipping-kit

Practical kit for a dropshipping store selling from Germany into the EU. Core rule: **facts before advice**. Every fee, threshold, date and legal duty you state comes from a file below or a source you checked now; anything else is marked *unverified*. Rules and prices change, so re-check anything dated.

## Pick the file for the task

| Task | Read |
|---|---|
| Choose products, check suppliers | product-research.md |
| Legal duties before/after the first sale | legal.md |
| Price, margin, break-even CPA/ROAS | margin.md, then run margin.py |
| Build the Shopify store, launch checklist | store-setup.md |
| SEO, AEO, robots.txt, structured data | seo-aeo.md |
| Ads, video creatives, kill/scale rules | ads-creative.md |
| Supplier messages, customer service, chargebacks | operations.md |
| Newsletter, abandoned cart, repeat buyers | email-retention.md |
| Selling to Austria, Netherlands, France and other EU countries | eu-expansion.md |

Read only what the task needs. A full launch plan touches all of them in this order: product-research → margin → legal → store-setup → seo-aeo → ads-creative → operations → email-retention → eu-expansion.

## Hard rules

- No product goes live without the GPSR data (manufacturer, EU responsible person, warnings). No supplier answer = reject the product.
- If the user insists on a hard-stop category (product-research.md), say the risk once, list the exact extra duties it brings (CE documents, WEEE/battery registration, importer liability), then continue with the rest of the task.
- No payments before the legal block in legal.md is done.
- No ad spend before the break-even CPA is computed: run `python3 margin.py --help` in this skill's folder.
- No marketing e-mail (abandoned cart included) without double-opt-in consent or a fully met §7 (3) UWG exception.
- On Shopify, do not add named bot groups to robots.txt to "allow" AI crawlers: it drops Shopify's default rules (seo-aeo.md).
- `GPTBot`, `ClaudeBot` and `Google-Extended` are training controls, not citation switches.
- Never invent reviews, testimonials, "was" prices, scarcity or delivery times.
- Not legal or tax advice: point to a lawyer, legal-text service or Steuerberater for the final call.

## Common mistakes

| Mistake | Fix |
|---|---|
| Quoting Shopify/PayPal fees from memory | Look up the current pricing page; mark unverified |
| Electronics/chargers from China as a first product | WEEE + CE + importer liability; pick non-electrical goods |
| Supplier's 2–3 days shown, real time 3 weeks | Show the real time; use EU warehouses |
| Judging ads on clicks or likes | Judge on purchases and CPA vs break-even |
| Thin AI-written product pages | One-line answer, spec table, FAQ, own photos, Product schema |
