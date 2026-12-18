#!/usr/bin/env python3
"""Per-order margin, break-even CPA and ROAS for an EU dropshipping store.

Example:
  python3 margin.py --price 29.90 --cost 8 --pay-pct 2.1 --pay-fixed 0.30 \
      --return-rate 8 --return-loss 12 --compliance 0.30 --monthly-fixed 60 --orders 100

All amounts in EUR. --price is the gross price the customer pays (incl. VAT).
Fees are not built in on purpose: pass the current ones from the provider's pricing page.
Break-even CPA is the contribution after fixed costs per order (equal to the
contribution before ads when no --monthly-fixed is given).
"""
import argparse


def calc(a):
    net = a.price / (1 + a.vat / 100)
    vat = a.price - net
    pay = a.price * a.pay_pct / 100 + a.pay_fixed
    platform = a.price * a.platform_pct / 100
    returns = a.return_rate / 100 * a.return_loss
    fixed = a.monthly_fixed / a.orders if a.monthly_fixed else 0.0
    contrib = net - a.cost - pay - platform - a.compliance - returns
    after_fixed = contrib - fixed
    return {
        "Gross price": a.price,
        f"VAT ({a.vat:g} %)": -vat,
        "Net revenue": net,
        "Product + shipping": -a.cost,
        "Payment fee": -pay,
        "Platform transaction fee": -platform,
        "Packaging/WEEE/compliance": -a.compliance,
        "Returns allowance": -returns,
        "Contribution before ads": contrib,
        "Fixed costs per order": -fixed,
        "Contribution after fixed costs": after_fixed,
    }, after_fixed


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--price", type=float, required=True, help="gross price incl. VAT")
    p.add_argument("--cost", type=float, required=True, help="product cost incl. shipping to customer")
    p.add_argument("--vat", type=float, default=19.0, help="VAT rate in %% (DE 19; customer's country under OSS)")
    p.add_argument("--pay-pct", type=float, default=0.0, help="payment fee %% of gross")
    p.add_argument("--pay-fixed", type=float, default=0.0, help="payment fee fixed per order")
    p.add_argument("--platform-pct", type=float, default=0.0, help="platform transaction fee %% of gross")
    p.add_argument("--compliance", type=float, default=0.0, help="packaging/WEEE/other per-order cost")
    p.add_argument("--return-rate", type=float, default=0.0, help="share of orders returned, %%")
    p.add_argument("--return-loss", type=float, default=0.0, help="loss per returned order (shipping, unsellable goods)")
    p.add_argument("--monthly-fixed", type=float, default=0.0, help="monthly fixed costs (plan, apps, legal texts)")
    p.add_argument("--orders", type=float, default=0.0, help="expected orders per month")
    p.add_argument("--profit", type=float, default=0.0, help="desired profit per order, for target CPA")
    a = p.parse_args()
    if a.monthly_fixed and a.orders <= 0:
        p.error("--monthly-fixed needs --orders greater than 0 (expected orders per month)")

    rows, cpa = calc(a)
    for k, v in rows.items():
        print(f"{k:<32}{v:>10.2f}")
    print("-" * 42)
    if cpa <= 0:
        print("No room for ads: the product loses money before any ad spend.")
        return
    print(f"{'Break-even CPA':<32}{cpa:>10.2f}")
    print(f"{'Break-even ROAS (gross)':<32}{a.price / cpa:>10.2f}")
    target = cpa - a.profit
    if a.profit:
        print(f"{'Target CPA for profit':<32}{target:>10.2f}" if target > 0 else "Target profit is not reachable at this price.")
    print(f"{'Price / landed cost':<32}{a.price / a.cost:>10.2f}x" if a.cost else "")


if __name__ == "__main__":
    main()
