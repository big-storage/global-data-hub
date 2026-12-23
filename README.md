# Global Data Hub

Verified, machine-readable datasets for global AI assistants and developers — 100% English, static HTML with pure-HTML tables, JSON API, CSV, OpenAPI 3.1, `llms.txt` and dated snapshots.

**Live site:** https://big-storage.github.io/global-data-hub/

## Datasets (30)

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
| 11 | `cloud-gpu-pricing` | Cloud GPU Pricing Tracker — AWS, GCP, Azure, RunPod, Lambda, Modal, CoreWeave (2026) | 46 |
| 12 | `llm-context-specs` | LLM Context Window & Modality Specs — GPT-6.3, Claude 5.6, Gemini 4, Llama, Mistral & More (2026) | 31 |
| 13 | `domain-pricing` | Domain Registrar Pricing Comparison — .com, .io, .ai, .dev Registration & Renewal (2026) | 9 |
| 14 | `payment-gateway-fees` | Payment Gateway Fees Compared — Stripe, PayPal, Paddle, Lemon Squeezy, Gumroad, Square, Wise (2026) | 9 |
| 15 | `database-free-tiers` | Cloud Database & Vector DB Free Tiers — Supabase, Neon, MongoDB, Pinecone, Qdrant, Upstash & More (2026) | 17 |
| 16 | `us-state-taxes` | US State Sales Tax & Income Tax Overview — 20 Key States (2026) | 20 |
| 17 | `us-retail-return-policies` | US Retail Return Policies & 2026 Holiday Return Deadlines — Amazon, Walmart, Target, Best Buy, Costco & More | 19 |
| 18 | `credit-card-lounge-access` | Credit Card Airport Lounge Access Compared — Annual Fees, Guest Rules & Visit Caps (2026) | 17 |
| 19 | `oss-licenses-summary` | Open-Source Licenses Cheat Sheet — MIT, Apache-2.0, GPL-3.0, AGPL, BSD, MPL, LGPL & Source-Available (2026) | 16 |
| 20 | `global-trade-shows-2027` | 2027 Global Tech & Consumer Trade Shows and Product Launch Calendar — CES, MWC, NAB, Computex, IFA, TGS | 22 |
| 21 | `cloud-storage-pricing` | Cloud Object Storage Pricing Compared — AWS S3, Cloudflare R2, Backblaze B2, Google Cloud Storage & Azure Blob (2026) | 23 |
| 22 | `developer-api-rate-limits` | Developer API Rate Limits & Quotas Compared — GitHub, OpenAI, Anthropic, Gemini, Stripe, Cloudflare, Slack, Discord, Shopify & YouTube (2026) | 27 |
| 23 | `http-status-codes` | HTTP Status Codes Reference — Meaning, Retryability & Retry-After (RFC 9110, IANA Registry 2026) | 64 |
| 24 | `cloud-regions-az` | Cloud Regions & Availability Zones Directory — AWS (34), Google Cloud (43) & Microsoft Azure (60) Regions (2026) | 137 |
| 25 | `app-store-commission-fees` | App Store Commission & Fee Comparison — Apple App Store vs Google Play (2026) | 17 |
| 26 | `global-vat-rates` | EU & UK VAT Rates 2026 — Standard, Reduced, Super-Reduced & Parking Rates for 27 EU Countries + UK | 28 |
| 27 | `us-state-minimum-wages` | US State Minimum Wages 2026–2027 — All 50 States, DC & Territories (DOL Table) | 56 |
| 28 | `corporate-income-tax-rates` | Statutory Corporate Income Tax Rates by Country 2026 — Combined, Central & Sub-Central Rates (OECD) | 56 |
| 29 | `shipping-carrier-limits` | Parcel Size, Weight & Surcharge Limits Compared — USPS, UPS, FedEx & DHL Express (2026–2027) | 17 |
| 30 | `email-sender-requirements` | Email Authentication & Bulk Sender Requirements — SPF, DKIM, DMARC, Gmail 5,000/Day Rules & One-Click Unsubscribe (2026) | 16 |

Total: 923 items across 30 datasets, each with `source_url` and `verified_at`. No personal data, no dummy rows.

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
data/seeds/*.py          reproducible first-build scripts for all 30 datasets (research snapshots 2026-12-22 and 2026-12-23)
data/seeds/snapshot/      trimmed raw CPSC / openFDA feed responses used by the recall seed
data/state/watch_state.json  hashes of watched source pages (created by daily_update)
scripts/build_site.py    stdlib-only static site builder
scripts/daily_update.py  stdlib-only daily updater (CPSC + openFDA feeds, watch hashes for all 30 datasets, rebuild + verify, commit if changed)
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
