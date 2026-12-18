# Unit economics (per order)

Never quote a fee from memory. Look up the current Shopify plan, Shopify transaction fee (it applies when not using Shopify's own payments) and payment provider fees on their pricing pages, and mark any number you could not check as unverified.

Checked 17 Dec 2026 (re-check before use): Shopify Basic €36/mo or €27/mo billed yearly; Shopify Payments 2.1 % + €0.30 for EEA cards; with another payment provider Shopify Basic adds a 2 % transaction fee (shopify.com/de/preise). PayPal Checkout 2.99 % + €0.39 (PayPal DE merchant fees, 4 Nov 2026).

Run the numbers with `python3 margin.py --help` (same formula as below).

## Worksheet (all in EUR, prices to EU consumers include VAT)

```
Gross price (shown to customer)          P
- VAT (DE 19 %; OSS: customer's country)  P - P/1.19
= Net revenue                             N = P/1.19
- Product cost                             C   (supplier quote incl. shipping to the customer and any import VAT/duty you pay; not the listing price)
- Payment fee                             F   (provider %, + fixed fee, on gross P)
- Platform transaction fee (if any)       T
- Packaging / WEEE / battery compliance   K   (small, but real; from your dual-system and ear contracts)
- Returns allowance                       R   (return rate × (refund loss + return shipping); 14-day right is mandatory)
= Contribution before ads                 M = N - C - F - T - K - R
- Fixed costs per order                   X = monthly fixed costs / expected orders per month
= Contribution after fixed costs          A = M - X

Break-even cost per acquisition (CPA)     = A   (= M when you enter no fixed costs)
Break-even ROAS (on gross revenue)        = P / A
Target CPA for profit                     = A - desired profit per order
```

Fixed monthly costs: Shopify plan, apps, domain, legal-text service, accountant, insurance. In `margin.py` pass them as `--monthly-fixed` together with `--orders` (expected orders per month, above 0); the script stops with an error if `--orders` is missing.

## Example (fees checked 17 Dec 2026; returns are an assumption)

Lamp bought for 8.00 incl. shipping, sold for 29.90, Shopify Payments, 10 % returns at 20.00 loss each:
`python3 margin.py --price 29.90 --cost 8 --pay-pct 2.1 --pay-fixed 0.30 --compliance 0.30 --return-rate 10 --return-loss 20`
N = 25.13 · C = 8.00 · F = 0.93 · T = 0 · K = 0.30 · R = 2.00 → M = 13.90 · no fixed costs entered, so X = 0 and A = 13.90
→ break-even CPA 13.90, break-even ROAS 2.15. With paid-social CPAs often above that for a 30 € impulse product (unverified), the store loses money unless price, AOV (bundles) or CPA improve.

## Rules of thumb

- Aim for gross price ≥ 3× landed cost for paid-ads products; below that, the ads eat everything.
- A compliant product (EU responsible person, CE documents, EU warehouse) costs more than the cheapest listing. Recalculate with the compliant supplier's price before deciding.
- Raise AOV before cutting price: bundles, 2-for-1, add-ons.
