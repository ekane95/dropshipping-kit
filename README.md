# dropshipping-kit

A Claude Code skill for starting and running a dropshipping store that sells from Germany to consumers in the EU.

It covers product research, German/EU legal duties (Gewerbe, VAT/OSS, Impressum, Widerruf, GPSR, VerpackG, WEEE), margins and break-even ad costs, Shopify setup, SEO and AEO (being cited by ChatGPT, Claude, Perplexity and Google AI Overviews), ads and video creatives, supplier and customer-service templates, e-mail marketing under German consent rules, and expansion to other EU countries. Includes a margin calculator.

Facts were checked on 17 Dec 2026 and carry their sources. Rules and prices change: re-check before relying on them. This is not legal or tax advice.

## Install

```bash
git clone https://github.com/ekane95/dropshipping-kit ~/.claude/skills/dropshipping-kit
```

Restart Claude Code. The skill loads when you ask about a dropshipping or EU e-commerce store, or call it with `/dropshipping-kit`.

## Files

| File | What it covers |
|---|---|
| `SKILL.md` | Entry point, hard rules, which file to read |
| `product-research.md` | Hard stops, scorecard, where to look |
| `legal.md` | German/EU legal duties with sources |
| `margin.md` | Unit economics worksheet, break-even CPA/ROAS |
| `store-setup.md` | Shopify launch checklist |
| `seo-aeo.md` | Crawler access, product pages that get cited, measuring |
| `ads-creative.md` | Video creatives, test and kill rules, ad law |
| `operations.md` | Supplier messages, German customer-service templates, chargebacks |
| `email-retention.md` | Consent rules, double opt-in, e-mail flows |
| `eu-expansion.md` | Austria, Netherlands, France: VAT, language, payments, packaging |
| `margin.py` | Calculator: margin, break-even CPA and ROAS (`python3 margin.py --help`) |
| `test_margin.py` | Checks for the calculator (`python3 test_margin.py`) |

## License

MIT
