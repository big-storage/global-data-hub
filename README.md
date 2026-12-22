# Global Data Hub

Verified, machine-readable datasets for global AI assistants and developers — 100% English, static HTML with pure-HTML tables, JSON API, CSV, OpenAPI 3.1, `llms.txt` and dated snapshots.

**Live site:** https://big-storage.github.io/global-data-hub/

## Datasets (10)

| # | Slug | Title | Items |
|---|------|-------|------:|
| 1 | `ai-api-pricing` | AI LLM Model & API Pricing Tracker | 26 |
| 2 | `saas-free-tier-limits` | Cloud & Developer SaaS Free Tier Limits Tracker | 11 |
| 3 | `us-irs-tax-retirement-limits` | US IRS Tax Brackets, 401(k)/IRA Limits & Standard Deduction (2026-2027) | 27 |
| 4 | `global-airline-baggage-fees` | Major Airlines Carry-On Size & Baggage Fee Matrix (2026-2027) | 13 |
| 5 | `digital-nomad-visas` | Digital Nomad Visa & Remote Work Country Rules (2026-2027) | 19 |
| 6 | `fda-cpsc-recalls` | US FDA & CPSC Product Recalls Feed (Latest) | 80 |
| 7 | `us-market-federal-holidays` | US Federal Holidays & NYSE/NASDAQ Market Closures (2026-2027) | 27 |
| 8 | `major-tech-ai-conferences` | Global AI & Software Conferences Calendar (2027) | 32 |
| 9 | `us-costco-membership-deals` | US Costco Membership Tiers, Fees & Current Promotions (2026-2027) | 15 |
| 10 | `remote-work-timezone-holidays` | Major Tech Hub Timezones & Business Day Rules (2027) | 26 |

Total: 276 items, each with `source_url` and `verified_at`. No personal data, no dummy rows.

## Machine-readable entry points

- `/api/v1/manifest.json` — list of datasets, counts, columns, endpoints
- `/api/v1/{slug}.json` — full dataset (items + columns + sources + FAQ)
- `/api/v1/history/{YYYY-MM-DD}/{slug}.json` — dated snapshot
- `/data/{slug}.csv` — CSV (UTF-8 with BOM)
- `/openapi.json` — OpenAPI 3.1.0 spec (RapidAPI / GPT Actions / MCP)
- `/llms.txt`, `/llms-full.txt` — LLM indexes (summary + full tables)
- `/robots.txt` — explicit Allow for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, etc.
- `/sitemap.xml`

## Layout

```
data/datasets/*.json     source of truth (edited by seeds / daily_update.py)
data/seeds/*.py          reproducible first-build scripts (research snapshot 2026-12-22)
data/seeds/snapshot/      trimmed raw CPSC / openFDA feed responses used by the recall seed
data/state/watch_state.json  hashes of watched source pages (created by daily_update)
scripts/build_site.py    stdlib-only static site builder
scripts/daily_update.py  stdlib-only daily updater (CPSC + openFDA feeds, watch hashes, rebuild, commit if changed)
config/sources.json      feed URLs and watch list
.github/workflows/daily-update.yml  free GitHub Actions cron at 05:45 KST
```

## Local commands

```bash
python3 scripts/build_site.py --date 2026-12-22
python3 scripts/daily_update.py --dry-run --skip-watch
```

## Policy

Facts only, verified against official/primary sources on the date shown in each item's `verified_at`. Prices, fees and rules change — always re-check the linked `source_url` before relying on a value. Related calculators: [Quick Utility Tools](https://quickutilitytoolsblog.blogspot.com/).
