# Store setup checklist (Shopify, selling to DE/EU)

Do these in order; do not take payments before the legal block (legal.md) is done.

## Foundation
- [ ] Own domain (short, brandable, `.de` or `.com`); shop language German first, EU languages later via Shopify Markets.
- [ ] Shopify plan chosen from the current pricing page (fees: see margin.md; no number from memory).
- [ ] Free, fast theme (Shopify's own themes are fine); no page-builder app that renders content only with JavaScript (hurts SEO/AEO, see seo-aeo.md).
- [ ] Business e-mail on the domain; separate business bank account.

## Legal pages and checkout (details in legal.md)
- [ ] Impressum, Datenschutzerklärung, Widerrufsbelehrung + Muster-Widerrufsformular, AGB, shipping and payment page: from a legal-text service with update service, linked in the footer and reachable from every page.
- [ ] Cookie consent banner that really blocks tracking until consent (pixels included).
- [ ] Prices shown incl. VAT plus shipping cost info next to every price.
- [ ] Order button text "zahlungspflichtig bestellen" (or equally clear); key product features, total price and delivery time shown right before the button.
- [ ] Delivery time on product page and checkout = real supplier time + processing.
- [ ] Legal-text requirements for the GPSR data on each product page (manufacturer, EU responsible person, warnings).

## Payments and shipping
- [ ] Payment methods Germans expect: PayPal, card, Klarna/invoice, Apple/Google Pay (check what your provider offers).
- [ ] Shipping zones and rates per country; free-shipping threshold only if margin allows.
- [ ] Order confirmation e-mail in German that includes the Widerrufsbelehrung and the AGB (or link + PDF) — a legal-text service usually provides the template.
- [ ] Tracking numbers synced to Shopify automatically (supplier app) so customers get shipping e-mails.

## Product pages
- [ ] Own photos/video, spec table, real delivery time, returns, FAQ, Product structured data (seo-aeo.md).
- [ ] GPSR block and CE/safety info where required.

## Before launch
- [ ] Two real test orders (one paid, refunded) end to end: checkout, e-mails, supplier order, tracking, refund.
- [ ] Pixels/conversion API fire after consent only (ads-creative.md).
- [ ] Search Console + Bing Webmaster Tools set up, sitemap submitted.
- [ ] Customer service inbox and templates ready (operations.md).
