#!/usr/bin/env python3
"""Seed: Major Payment Gateway Fees (verified 2026-12-22)."""
from _seedlib import write_dataset

STR = "https://stripe.com/pricing"
SMP = "https://stripe.com/managed-payments"
PP = "https://www.paypal.com/us/business/paypal-business-fees"
PAD = "https://www.paddle.com/pricing"
LS = "https://www.lemonsqueezy.com/pricing"
GUM = "https://gumroad.com/pricing"
SQ = "https://squareup.com/us/en/payments/our-fees"
SHOP = "https://www.shopify.com/pricing"
WISE = "https://wise.com/us/business/accept-card-payments/"

cols = [
    ("provider", "Provider"), ("fee_us", "US card fee"), ("international", "International / extra fees"),
    ("merchant_of_record", "Merchant of record (tax)"), ("payout_schedule", "Payout schedule"),
    ("chargeback_fee", "Chargeback / dispute"),
]


def it(**k):
    return k


items = [
    it(id="stripe", title="Stripe — standard US card pricing", category="Payment processor", provider="Stripe",
       fee_us="2.9% + $0.30 per successful card payment",
       international="+1.5% for cards issued outside the US; +1% currency conversion; +0.5% manually keyed",
       merchant_of_record="No — you register and remit sales tax (Stripe Tax adds 0.5% Basic)",
       payout_schedule="2-day rolling (standard)", chargeback_fee="$15 per dispute; $15 more to counter (returned if you win)",
       key_value="2.9% + $0.30 domestic card · +1.5% international · 2-day rolling payout",
       summary="The default developer payment API: 2.9% + $0.30 on US cards, with tax, billing and international fees layered on top.",
       details="Covers Apple Pay, Google Pay and Link. Stripe Billing adds 0.7% of subscription volume; Stripe Tax Basic adds 0.5% where you are registered. Refunded payments do not return the processing fee. Card-issued-in-another-country surcharge is 1.5%; cross-border currency conversion 1%.",
       source_url=STR),
    it(id="stripe-managed-payments", title="Stripe Managed Payments — merchant of record", category="Merchant of record", provider="Stripe",
       fee_us="Standard Stripe processing fee + 3.5% per successful transaction",
       international="Load handled by Stripe as merchant of record in 80+ countries",
       merchant_of_record="Yes — Stripe registers and remits sales tax/VAT",
       payout_schedule="Follows the Stripe account payout schedule", chargeback_fee="Standard Stripe dispute fee applies",
       key_value="Stripe processing + 3.5% of the transaction (merchant of record)",
       summary="Stripe's merchant-of-record layer for cross-border sales tax and VAT compliance; a 1.5% migration promotion runs for Lemon Squeezy stores through 2027-12-01.",
       details="Aimed at sellers who were on Lemon Squeezy: a 1.5% migration promotion applies through 2027-12-01 (per Stripe's Managed Payments page read 2026-12-05). Standard Stripe per-transaction fees apply on top of the 3.5%.",
       source_url=SMP),
    it(id="paypal", title="PayPal — merchant fees (US)", category="Payment processor", provider="PayPal",
       fee_us="3.49% + $0.49 (Checkout, Venmo, Guest Checkout) · 2.99% + $0.49 (card payments through PayPal)",
       international="+1.5% on international commercial transactions; fixed fee depends on the currency received",
       merchant_of_record="No — you manage sales tax yourself",
       payout_schedule="Balance is available in the PayPal account; bank withdrawal timing follows account terms",
       chargeback_fee="See PayPal seller protection / dispute terms",
       key_value="3.49% + $0.49 checkout · 2.99% + $0.49 card payments",
       summary="Highest headline rate among the plain processors (3.49% + $0.49) but familiar to buyers; only card payments through PayPal drop to 2.99% + $0.49.",
       details="Merchant and business fees updated 2026-11-04: US fixed fee is $0.49 (39p GBP, 39c EUR equivalents). International commercial transactions add 1.5%; goods and services rate is 2.99% plus the fixed fee.",
       source_url=PP),
    it(id="paddle", title="Paddle — merchant of record", category="Merchant of record", provider="Paddle",
       fee_us="5% + $0.50 per checkout transaction (on the tax-inclusive total)",
       international="No extra international card surcharge; currency conversion up to 2% USD/EUR/GBP, 2.5% others, up to 3%",
       merchant_of_record="Yes — tax collection, filing and remittance included",
       payout_schedule="Monthly: converts on the 1st, paid by the 15th, $100 minimum",
       chargeback_fee="Up to $20 + the full refunded amount",
       key_value="5% + $0.50 · merchant of record · monthly payout by the 15th",
       summary="Flat 5% + $0.50 seller-of-record for SaaS and digital goods, with tax compliance built in and no international surcharge.",
       details="Contract extras to read: 3.5% on invoices paid by bank transfer, 10% of revenue recovered by checkout recovery, $15 per international bank transfer, up to 1.5% on non-USD payouts. Products under $10 are quoted separately. 31 payout currencies, 5 balance currencies.",
       source_url=PAD),
    it(id="lemon-squeezy", title="Lemon Squeezy — merchant of record (closing)", category="Merchant of record", provider="Lemon Squeezy",
       fee_us="5% + $0.50 (plus 0.5% for subscription payments)",
       international="+1.5% non-US transactions; +1.5% PayPal; payout 1% on non-US bank accounts or $0.50/3% via PayPal",
       merchant_of_record="Yes — tax collection and remittance included",
       payout_schedule="Twice monthly after a 13-day hold ($50 minimum)",
       chargeback_fee="$15 per dispute + the refunded amount",
       key_value="5% + $0.50 · closed to new sign-ups 2026-11-16 · processing stops 2027-03-31",
       summary="Closed to new sellers: sign-ups shut on 2026-11-16 and payments stop on 2027-03-31 — existing stores must migrate (Stripe Managed Payments is the promoted path).",
       details="Only relevant to sellers already on it. Adds 1.5% on non-US transactions, 1.5% for PayPal and 0.5% for subscriptions on top of 5% + $0.50. Listed for comparison because stores that are moving still need to price the difference.",
       source_url=LS),
    it(id="gumroad", title="Gumroad — direct sales + marketplace", category="Merchant of record", provider="Gumroad",
       fee_us="10% + $0.50 direct sale, plus card processing 2.9% + $0.30 (≈12.9% + $0.80 all-in)",
       international="Card processing applies to all card sales; PayPal payouts +2%",
       merchant_of_record="Yes — merchant of record since January 2025",
       payout_schedule="Weekly ($100 minimum balance)",
       chargeback_fee="Refunded amount + Gumroad resolution costs; no fixed fee published",
       key_value="10% + $0.50 + 2.9% + $0.30 card processing · Discover marketplace flat 30%",
       summary="The most expensive direct-sale option once card processing is added; marketplace (Discover) sales are a flat 30% all-in.",
       details="The pricing page quotes 10% + $0.50, but Gumroad's own fee help page says that excludes card processing of 2.9% + $0.30 — about 12.9% + $0.80 on a direct card sale. Sales above $20,000 in a calendar month drop the platform part of a direct sale to 5% + $0.50 plus processing. Bank payouts free to KRW (₩40,000 minimum).",
       source_url=GUM),
    it(id="square-free", title="Square — Square Free plan (online & in-person)", category="Payment processor", provider="Square",
       fee_us="3.3% + $0.30 online invoice · 2.9% + $0.30 online API · 2.6% + $0.15 tap/dip/swipe",
       international="+1.5% for cards issued outside your country",
       merchant_of_record="No — you manage sales tax",
       payout_schedule="Processing fees deducted before funds are transferred to the linked bank account",
       chargeback_fee="See Square dispute terms",
       key_value="Online 3.3% + $0.30 · API 2.9% + $0.30 · in person 2.6% + $0.15",
       summary="Cheapest in-person rate (2.6% + 15¢) and API checkout on par with Stripe; online invoices are higher at 3.3% + 30¢ unless on Square Plus ($49/mo, 2.9% + 30¢).",
       details="Manual entry or card on file 3.5% + $0.15; ACH bank transfer 1% ($1 minimum); Afterpay 6% + $0.30. Square Plus ($49/mo) and Square Premium reduce rates. Pricing page © 2026 Block, Inc.",
       source_url=SQ),
    it(id="shopify-payments", title="Shopify Payments — online card rate", category="Platform processor", provider="Shopify",
       fee_us="2.9% + $0.30 per online card payment (entry plan)",
       international="Varies by plan and region; additional fees apply for currency conversion",
       merchant_of_record="No — Shopify Tax / seller remits tax",
       payout_schedule="Paid out with Shopify order payouts (schedule set in Shopify admin)",
       chargeback_fee="See Shopify Payments chargeback terms",
       key_value="2.9% + $0.30 online card payment",
       summary="Built-in processor for Shopify stores; starts at 2.9% + $0.30 and gets lower on higher Shopify plans or with third-party payment gateways (which add Shopify's own fee).",
       details="Rate shown is the basic online card rate for US stores; in-person POS rates and premium-plan rates differ. Using a third-party gateway adds Shopify's external transaction fee on top.",
       source_url=SHOP),
    it(id="wise-business", title="Wise Business — accept card payments", category="Payment processor", provider="Wise",
       fee_us="2.9% + $0.30 (domestic consumer cards)",
       international="4.2% + $0.30 for international cards and for any business card",
       merchant_of_record="No — you manage sales tax",
       payout_schedule="No payout fees — funds land in the Wise account in the currency the customer paid",
       chargeback_fee="See Wise terms",
       key_value="2.9% + $0.30 domestic · 4.2% + $0.30 international/business cards · no monthly fee",
       summary="Payment links, invoices and QR codes in 17+ currencies with no monthly fee and funds held in the customer's currency.",
       details="Optional conversion at Wise's standard rate. Currently offered only to eligible businesses in certain countries with restricted business types. Visa, Mastercard and Maestro cards accepted.",
       source_url=WISE),
]

write_dataset(
    slug="payment-gateway-fees",
    title="Payment Gateway Fees Compared — Stripe, PayPal, Paddle, Lemon Squeezy, Gumroad, Square, Wise (2026)",
    short_title="Payment Gateway Fees",
    description=("US card processing rates, international surcharges, merchant-of-record tax handling, payout schedules and chargeback fees for Stripe, PayPal, Paddle, Lemon Squeezy, Gumroad, Square, Shopify Payments and Wise Business. Read from each provider's own pricing page on 2026-12-22; rates are for US accounts billing in USD."),
    category_group="Tax, Money & Consumer",
    keywords=["Stripe fees", "PayPal merchant fees", "Paddle fees", "Lemon Squeezy fees", "Gumroad fees", "merchant of record comparison", "payment processor fees 2026", "Square fees"],
    sources=[
        ("Stripe Pricing", STR), ("Stripe Managed Payments", SMP), ("PayPal Business Fees", PP), ("Paddle Pricing", PAD),
        ("Lemon Squeezy Pricing", LS), ("Gumroad Pricing", GUM), ("Square Payments Fees", SQ),
        ("Shopify Pricing", SHOP), ("Wise Business Card Payments", WISE),
    ],
    faqs=[
        ("Which payment provider is cheapest for a US digital product sold online?",
         "On a US domestic card, Stripe, Square (API), Wise Business and Shopify Payments all quote 2.9% + $0.30. PayPal Checkout is 3.49% + $0.49. Square's online invoice rate is 3.3% + $0.30. Merchant-of-record options cost more: Paddle/Lemon Squeezy 5% + $0.50, Stripe Managed Payments standard + 3.5%, and Gumroad about 12.9% + $0.80 after card processing."),
        ("What is a merchant of record and which providers here are one?",
         "A merchant of record (MoR) legally sells to the customer, calculates sales tax/VAT from the buyer's address and files/remits it. Paddle, Lemon Squeezy, Gumroad and Stripe Managed Payments are MoRs; Stripe, PayPal, Square, Shopify Payments and Wise are plain processors, so you register and remit sales tax yourself (Stripe Tax is an extra 0.5%)."),
        ("When do I get paid?",
         "Stripe standard payouts are 2-day rolling. Paddle pays monthly (converts on the 1st, paid by the 15th, $100 minimum). Lemon Squeezy (for existing stores) pays twice monthly after a 13-day hold. Gumroad pays weekly with a $100 minimum balance. Wise Business keeps the money in your Wise account in the currency paid, with no payout fee. Square deducts fees before transferring to your bank."),
        ("Is Lemon Squeezy still available?",
         "No for new sellers. Lemon Squeezy closed new sign-ups on 2026-11-16 and stops processing payments on 2027-03-31. Existing stores are being funneled to Stripe Managed Payments, which runs a 1.5% migration promo through 2027-12-01."),
    ],
    columns=cols,
    items=items,
)
