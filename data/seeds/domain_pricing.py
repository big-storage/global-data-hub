#!/usr/bin/env python3
"""Seed: Domain Registrar Pricing Comparison (verified 2026-12-22)."""
from _seedlib import write_dataset

CF = "https://www.cloudflare.com/products/registrar/"
PB = "https://porkbun.com/products/domains"
NC = "https://www.namecheap.com/domains/"
DY = "https://www.dynadot.com/domain"
SP = "https://www.spaceship.com/domains/"
GD = "https://www.godaddy.com/domains/pricing"
R53 = "https://aws.amazon.com/route53/pricing/"
GAN = "https://www.gandi.net/en/domain"
NCOM = "https://www.name.com/domain/pricing"

cols = [
    ("registrar", "Registrar"), ("com_register", ".com register (USD)"), ("com_renewal", ".com renewal (USD)"),
    ("io_renewal", ".io renewal (USD)"), ("ai_renewal", ".ai renewal (USD)"), ("dev_renewal", ".dev renewal (USD)"),
    ("whois_privacy", "WHOIS privacy"),
]


def it(**k):
    return k


items = [
    it(id="cloudflare-registrar", title="Cloudflare Registrar — at-cost pricing", category="At-cost registrar", registrar="Cloudflare Registrar",
       com_register="11.17", com_renewal="11.17", io_renewal="50.00", ai_renewal="80.00", dev_renewal="12.20",
       whois_privacy="Free (WHOIS redaction)",
       key_value=".com $11.17 reg / $11.17 renew · .io $32.00 → $50.00 · .ai $80/yr (2-yr minimum) · .dev $8.20 → $12.20",
       summary="Charges the registry wholesale price plus ICANN fee with no markup — the cheapest .com to hold long-term, but domains must use Cloudflare DNS.",
       details=".com is $11.17 for the first year and every renewal (Verisign $10.97 + ICANN $0.20 after the 2026-11-01 registry increase). .io shows a $32.00 first-year registry promo against a $50.00 renewal; .dev $8.20 first year against $12.20 renewal. .ai is sold as a two-year first purchase ($160) at $80/year. No promo codes; price moves when the registry fee moves.",
       source_url=CF),
    it(id="porkbun", title="Porkbun — flat renewal pricing", category="Low-cost registrar", registrar="Porkbun",
       com_register="11.81", com_renewal="11.81", io_renewal="51.80", ai_renewal="82.70", dev_renewal="12.87",
       whois_privacy="Free",
       key_value=".com $11.81 reg / $11.81 renew · .io $28.12 → $51.80 · .ai $82.70/yr (2-yr minimum) · .dev $8.75 → $12.87",
       summary="Flat .com price (registration, renewal and transfer all $11.81) with ICANN fees included and free WHOIS privacy.",
       details="Porkbun's price table includes ICANN and other fees, so the listed number is what is charged. .io and .dev are promotional in year one ($28.12 and $8.75) and renew higher ($51.80 and $12.87). .ai requires a two-year first purchase at $82.70/year. Checked 2026-12-22 (TLDMath daily read of Porkbun's price list).",
       source_url=PB),
    it(id="namecheap", title="Namecheap — cheap first year, higher renewal", category="Mainstream registrar", registrar="Namecheap",
       com_register="12.28", com_renewal="20.18", io_renewal="75.98", ai_renewal="114.98", dev_renewal="21.18",
       whois_privacy="Free (Withheld for Privacy)",
       key_value=".com $12.28 promo → $20.18 renew · .io $29.98 → $75.98 · .ai $89.98 (2-yr min) → $114.98 · .dev $11.18 → $21.18",
       summary="Aggressive first-year prices but renewals run well above at-cost registrars, especially on .io and .dev.",
       details="After Namecheap's 2026-11-01 .com price change, standard registration is $15.98 + $0.20 ICANN ($16.18) and renewal $19.98 + $0.20 ($20.18); the $12.28 first year shown is the promotional rate read 2026-12-22. .io renews at $75.98 (2.53× its $29.98 first year); .dev at $21.18. WHOIS privacy is free on registration, renewal, restore and transfer.",
       source_url=NC),
    it(id="dynadot", title="Dynadot — flat standard prices", category="Low-cost registrar", registrar="Dynadot",
       com_register="11.62", com_renewal="11.62", io_renewal="53.50", ai_renewal="85.60", dev_renewal="12.50",
       whois_privacy="See registrar terms",
       key_value=".com $11.62 reg / $11.62 renew · .io $28.89 → $53.50 · .ai $85.60 · .dev $8.00 → $12.50",
       summary="Flat $11.62 .com across register, renew and transfer — the second-cheapest renewal after Cloudflare and Spaceship.",
       details="Dynadot's public domain table (read 2026-12-22) shows .com $11.62 for first year and renewal, .io $28.89 first year / $53.50 renewal, .ai $85.60, .dev $8.00 first year / $12.50 renewal. 3-year .com total (with ICANN fee) about $35.46.",
       source_url=DY),
    it(id="spaceship", title="Spaceship — cheapest .com and .ai renewals", category="Low-cost registrar", registrar="Spaceship",
       com_register="9.48", com_renewal="10.68", io_renewal="51.75", ai_renewal="79.98", dev_renewal="12.42",
       whois_privacy="See registrar terms",
       key_value=".com $9.48 sale → $10.68 renew (+$0.20 ICANN) · .io $31.98 → $51.75 · .ai $79.98 · .dev $8.28 → $12.42",
       summary="Lowest advertised renewal prices in this table for .com ($10.68 + $0.20 ICANN) and .ai ($79.98), with a sale price on the .com first year.",
       details="Spaceship's official price table adds ICANN's $0.20 fee at checkout on .com, .dev and most gTLDs (not on .io or .ai). With the fee, the .com renewal works out to $10.88 — price trackers note this sits below the $11.17 registry + ICANN cost floor. .io $31.98 first year / $51.75 renewal; .ai $79.98 flat, no ICANN fee; .dev $8.28 first year / $12.42 renewal (+$0.20).",
       source_url=SP),
    it(id="godaddy", title="GoDaddy — promo-heavy, highest renewal", category="Mainstream registrar", registrar="GoDaddy",
       com_register="13.39", com_renewal="23.19", io_renewal="109.99", ai_renewal="159.99", dev_renewal="24.19",
       whois_privacy="See registrar terms",
       key_value=".com $13.39 reg / $23.19 renew · .io $59.99 → $109.99 · .ai $104.99 → $159.99 · .dev $16.19 → $24.19",
       summary="Standard registration is mid-market, but every renewal in this table is the highest of the registrars compared; first-year promos vary heavily.",
       details="Figures read 2026-12-22 (TLDSpy daily check of GoDaddy's price list). GoDaddy frequently runs first-year promotions such as $0.01 .com with a three-year purchase, so the register column is the standard non-promo rate. Renewal spread is the point: .com $23.19, .io $109.99, .ai $159.99 and .dev $24.19 are each the highest in this dataset.",
       source_url=GD),
    it(id="amazon-route-53", title="Amazon Route 53 Domains — flat $16 .com", category="Cloud registrar", registrar="Amazon Route 53",
       com_register="16.00", com_renewal="16.00", io_renewal="71.00", ai_renewal="", dev_renewal="",
       whois_privacy="Privacy protection included for supported TLDs",
       key_value=".com $16.00 reg / $16.00 renew · .io $71.00 renew",
       summary="Flat $16 .com that integrates with AWS; more expensive than at-cost registrars but cheaper than GoDaddy/Gandi renewals.",
       details="One-year standard prices read 2026-11-13; the ICANN fee is excluded (billed separately). .io is listed at $71.00/year, the highest .io among the compared registrars other than GoDaddy. .ai and .dev were not captured in the check.",
       source_url=R53),
    it(id="gandi", title="Gandi — low first year, very high .com renewal", category="Mainstream registrar", registrar="Gandi",
       com_register="11.71", com_renewal="38.38", io_renewal="", ai_renewal="", dev_renewal="",
       whois_privacy="See registrar terms",
       key_value=".com $11.71 reg / $38.38 renew",
       summary="Cheap .com in year one but the most expensive .com renewal in this table at $38.38 (3.3× first year).",
       details="Prices checked 2026-11-13. Gandi's $11.71 first-year .com renews at $38.38, more than triple the at-cost $11.17 floor. Compare five-year cost before transferring a portfolio to a low first-year offer.",
       source_url=GAN),
    it(id="name-com", title="Name.com — straightforward list pricing", category="Mainstream registrar", registrar="Name.com",
       com_register="13.99", com_renewal="21.99", io_renewal="", ai_renewal="", dev_renewal="",
       whois_privacy="See registrar terms",
       key_value=".com $13.99 reg / $21.99 renew",
       summary="Mid-market .com with no extreme promo gap: $13.99 first year and $21.99 renewal.",
       details="Prices checked 2026-11-13 (one-year standard, USD).",
       source_url=NCOM),
]

write_dataset(
    slug="domain-pricing",
    title="Domain Registrar Pricing Comparison — .com, .io, .ai, .dev Registration & Renewal (2026)",
    short_title="Domain Registrar Pricing",
    description=("What .com, .io, .ai and .dev domains cost to register and renew at Cloudflare Registrar, Porkbun, Namecheap, Dynadot, Spaceship, GoDaddy, Amazon Route 53, Gandi and Name.com — read from registrar price lists on 2026-12-22. Renewal prices and registry-fee pass-through decide the real cost, not the first-year teaser."),
    category_group="AI & Developer Infrastructure",
    keywords=["domain price comparison", ".com renewal price", ".io renewal price", ".ai domain cost", ".dev domain price", "Cloudflare Registrar pricing", "Porkbun pricing", "cheapest domain registrar"],
    sources=[
        ("Cloudflare Registrar", CF), ("Porkbun Domains", PB), ("Namecheap Domains", NC), ("Dynadot Domains", DY),
        ("Spaceship Domains", SP), ("GoDaddy Domain Pricing", GD), ("Amazon Route 53 Pricing", R53),
        ("Gandi Domains", GAN), ("Name.com Pricing", NCOM),
    ],
    faqs=[
        ("Which registrar has the cheapest .com renewal in 2026?",
         "Spaceship advertises the lowest .com renewal ($10.68 + $0.20 ICANN = $10.88), followed by Cloudflare at $11.17 (at cost) and Dynadot at $11.62. Porkbun is $11.81 flat. Namecheap renews at $20.18, Name.com $21.99, GoDaddy $23.19 and Gandi $38.38."),
        ("Why did .com prices go up in November 2026?",
         "Verisign raised the wholesale .com registry fee from $10.26 to $10.97 on 2026-11-01. With ICANN's $0.20 per-year transaction fee, the cost floor for any registrar is $11.17 — which is exactly Cloudflare's at-cost .com price. Registrars with a margin chose whether to pass the 71-cent rise on."),
        ("How much does a .io domain cost to renew?",
         "Renewals run from about $50 at Cloudflare and $51.75–$51.80 at Spaceship/Porkbun to $53.50 (Dynadot), $71.00 (Route 53), $75.98 (Namecheap), $109.99 (GoDaddy) and above. Several registrars show a low first-year price of about $28–$32 that roughly doubles on renewal."),
        ("How much does a .ai domain cost?",
         "About $79.98–$85.60 per year at Spaceship ($79.98), Cloudflare ($80), Porkbun ($82.70) and Dynadot ($85.60), $89.98–$114.98 at Namecheap, and $104.99–$159.99 at GoDaddy. Cloudflare, Porkbun and Namecheap require a two-year minimum purchase for .ai."),
    ],
    columns=cols,
    items=items,
)
