# SEO + AEO for a dropshipping store

AEO (answer engine optimization) = being cited by ChatGPT search, Claude, Perplexity and Google AI Overviews / AI Mode. It sits on top of SEO, not instead of it: Google's AI features draw on Google's normal index, and pages that are not crawlable or indexed cannot be cited anywhere.

## 1. Crawler access (check first, fix nothing that isn't broken)

Checked 17 Dec 2026 against the official pages below. Re-check before relying on it: bot lists change.

| Platform | Bot that matters for **citations** | Training-only bot (optional to block) | Source |
|---|---|---|---|
| ChatGPT search | `OAI-SearchBot` (`ChatGPT-User` = user-triggered fetch) | `GPTBot` | developers.openai.com/api/docs/bots |
| Claude | `Claude-SearchBot`, `Claude-User` | `ClaudeBot` | support.claude.com/en/articles/8896518 |
| Google AI Overviews / AI Mode | normal `Googlebot` | `Google-Extended` (Gemini training/grounding; does **not** affect Search inclusion) | developers.google.com/crawling/docs/google-extended |
| Perplexity | `PerplexityBot` | unverified | check perplexity.ai docs |

Common wrong advice (found in community skills): "allow `GPTBot` / `ClaudeBot` / `Google-Extended` to get cited". Those are the training bots; blocking them does not stop citations, allowing them does not create citations.

**Shopify:** the default `robots.txt` already allows all of these under `User-agent: *` (about 70 Shopify rules for cart, checkout, account, search parameters). Do **not** add a named group like `User-agent: Googlebot` or `User-agent: OAI-SearchBot` to "allow" a bot: under RFC 9309 a crawler follows only its most specific group, so it would lose all of Shopify's default `Disallow` rules. Only touch `robots.txt.liquid` to *block* a training bot, and copy Shopify's default rules into that group if you do. Verify with `curl -s https://<domain>/robots.txt`.

So when someone asks for "the exact robots.txt lines" to get cited on Shopify, the answer is: **add nothing**; check that the live file has no `Disallow: /` for those bots, then work on sections 2–3.

Also: content that only renders with JavaScript may be invisible to AI crawlers. Product title, price, description and FAQ must be in the server HTML (Shopify themes do this by default; some page-builder apps do not).

## 2. Indexing

- Google Search Console: verify the domain, submit `/sitemap.xml`.
- Bing Webmaster Tools: submit the sitemap too (Bing feeds Copilot; ChatGPT search's use of Bing is reported by secondary sources only, unverified).

## 3. Product pages that get cited

Answer engines quote pages that state facts plainly. Per product page:
- One-sentence answer at the top: what it is, for whom, the key number (e.g. "USB-C desk lamp, 3 colour temperatures, 5 W, ships from Germany in 2–4 days").
- A spec table (dimensions, power, materials, certifications such as CE, what is in the box).
- Real delivery time and return terms on the page, same as in checkout (also a legal duty in DE, see legal.md).
- A short FAQ with the real questions customers ask (from support emails, reviews, "People also ask").
- `Product` structured data with `offers` (`price`, `priceCurrency`, `availability`), plus `shippingDetails` and `hasMerchantReturnPolicy`. Shopify themes emit basic Product JSON-LD; check with Google's Rich Results Test, add the missing fields with an app or theme edit. Only mark up what is true.
- Own photos or a short own video beat the supplier's photos (duplicate content, and often not licensed).

Not worth doing: keyword stuffing, FAQ schema for its own sake (Google shows FAQ rich results only for a few authoritative sites since 2023), mass AI-written blog posts, "LLM-specific" hacks.

## 4. Content beyond product pages

One useful buying guide per niche beats 50 thin posts: comparison tables, measured numbers, own photos, dated ("tested Dec 2026"). This is what gets cited for "best X for Y" questions.

## 5. Measuring

- Search Console Performance report: AI Overviews impressions and clicks are counted inside normal Web search results; there is no separate filter for them (unverified whether this has changed; check the report).
- Analytics: track referrals from `chatgpt.com`, `perplexity.ai`, `claude.ai`, `gemini.google.com`, `copilot.microsoft.com`.
- Manual: once a month, ask each assistant the 10 questions your buyers ask and log who gets cited. Optional: if you already use PostHog, its AEO product (`analyzing-ai-citations` skill) can automate this; the manual check works without it (unverified whether that product is still offered).
