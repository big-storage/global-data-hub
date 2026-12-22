#!/usr/bin/env python3
"""Seed: US Costco Membership Tiers, Fees & Current Promotions (verified 2026-12-22)."""
import json, datetime, pathlib

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST).replace(microsecond=0).isoformat()
V = "2026-12-22"
OUT = pathlib.Path(__file__).resolve().parent.parent / "datasets" / "us-costco-membership-deals.json"

CS_EXEC = "https://customerservice.costco.com/app/answers/detail/a_id/1205/~/what-is-an-executive-membership%3F"
CS_FEE = "https://customerservice.costco.com/app/answers/answer_view/a_id/1013504/~/membership-fee-increase"
JOIN = "https://www.costco.com/join-costco.html"
BENEFITS = "https://www.costco.com/f/-/my-life-executive-membership-benefits"
INV = "https://investor.costco.com/news/news-details/2024/Costco-Wholesale-Corporation-Reports-June-Sales-Results-and-Announces-Quarterly-Cash-Dividend-and-Plans-for-Membership-Fee-Increase/default.aspx"
KR = "https://www.costco.co.kr/faq/executiveMember"

def item(**k):
    base = {
        "id": "", "title": "", "category": "", "region": "United States", "summary": "",
        "key_value": "", "period": "Checked 2026-12-22", "details": "",
        "source_url": "", "verified_at": V,
        "item_type": "", "price_or_value": "", "eligibility": "", "valid_until": "",
    }
    base.update(k)
    return base

items = [
    item(id="gold-star-membership", title="Gold Star Membership (US)", category="Membership tier", item_type="Annual fee",
         price_or_value="$65 per year", eligibility="Any individual 18+; includes one free Household Card", valid_until="Ongoing",
         key_value="$65/year",
         summary="Standard individual Costco membership in the US: $65 a year plus sales tax where applicable, including one free Household Card for someone 16 or older at the same address.",
         details="Fee has been $65 since September 1, 2024 (up from $60). No 2027 US fee increase had been announced as of December 21, 2026. Household cardholder must be 16+ and live at the same address.",
         source_url=CS_EXEC),
    item(id="business-membership", title="Business Membership (US)", category="Membership tier", item_type="Annual fee",
         price_or_value="$65 per year (+$65 per additional cardholder)", eligibility="Business owners; can buy for resale", valid_until="Ongoing",
         key_value="$65/year",
         summary="Business membership costs the same $65 a year; extra cardholders cost an additional $65 each and their purchases do not count toward the 2% Executive Reward.",
         details="A Business member can upgrade to Business Executive for the same $65 upgrade. Affiliate/Business Add-on fee is $65 after the Sept 1, 2024 increase.",
         source_url=CS_FEE),
    item(id="executive-membership", title="Executive Membership (US)", category="Membership tier", item_type="Annual fee",
         price_or_value="$130 per year ($65 base + $65 upgrade)", eligibility="Upgrade from Gold Star or Business", valid_until="Ongoing",
         key_value="$130/year",
         summary="Executive is a $65 upgrade on top of the $65 Gold Star or Business membership ($130 total) and includes a 2% annual reward, early shopping hours and extra Costco Services benefits.",
         details="Partial-year upgrades are prorated. Executive members earn 2% on qualifying purchases and get earlier shopping hours; CEO comments in December 2026 point to more Executive perks in 2027.",
         source_url=CS_EXEC),
    item(id="executive-2-percent-reward", title="Executive 2% Annual Reward", category="Benefit", item_type="Cash-back reward",
         price_or_value="2% on qualifying purchases, up to $1,250/year", eligibility="Paid Executive members", valid_until="Annual (reward issued before renewal)",
         key_value="2% back up to $1,250/year",
         summary="Executive members earn a 2% annual reward on most Costco warehouse and Costco.com purchases and eligible Costco Travel purchases, capped at $1,250 per year.",
         details="Excluded: gas, food court, tobacco, stamps, membership fees, Shop Cards, pharmacy in certain states and alcohol in listed states. Reward certificate arrives with the renewal statement (about 2-3 months before the renewal date). You must be a paid Executive member when the reward is issued; the reward never expires.",
         source_url=CS_EXEC),
    item(id="executive-early-shopping-hours", title="Executive early shopping hours & benefits", category="Benefit", item_type="Member perk",
         price_or_value="Earlier shopping hours + Costco Services discounts", eligibility="Executive members", valid_until="Ongoing",
         key_value="Early shopping hours",
         summary="Executive members get earlier shopping hours and additional benefits on Costco Services (check printing, auto buying, roadside assistance with auto insurance, travel, Instacart savings).",
         details="Costco's Executive membership page confirms 'earlier shopping hours' among the additional values. In the December 2026 earnings call Costco said further Executive benefits are planned for 2027.",
         source_url=CS_EXEC),
    item(id="executive-break-even", title="Executive break-even spend", category="Analysis", item_type="Calculation",
         price_or_value="$3,250 annual spend", eligibility="Executive upgrade comparison", valid_until="Based on 2026 fees",
         key_value="$3,250/year to break even",
         summary="Because the Executive upgrade costs $65 and earns 2%, you need about $3,250 in qualifying spending a year for the 2% reward to cover the upgrade fee.",
         details="$65 upgrade fee ÷ 2% = $3,250. Costco Executive members report spending about 3x more than Gold Star members; cap is $1,250 (reached at $62,500 qualifying spend).",
         source_url=BENEFITS),
    item(id="offer-costco-com-shop-card", title="New member offer: $20 / $40 Digital Costco Shop Card (Costco.com)", category="Promotion", item_type="New-member offer",
         price_or_value="$20 Digital Shop Card (Gold Star) or $40 (Executive)", eligibility="New members, or not a Costco member in any capacity in the last 18 months; online only", valid_until="March 14, 2027",
         key_value="Up to $40 Digital Costco Shop Card",
         summary="Join on Costco.com with auto renewal and receive a $20 Digital Shop Card with Gold Star ($65) or $40 with Executive ($130). Valid through March 14, 2027.",
         details="Must set up auto renewal on a Visa credit/debit card or Mastercard debit card at sign-up and provide a valid email. Not valid on upgrades or renewals; cannot be combined with other promotions. Shop Card is emailed within 2 weeks and is not accepted at US or Canada food court kiosks.",
         source_url=JOIN),
    item(id="offer-groupon-shop-card", title="Groupon offer: $45 Digital Costco Shop Card", category="Promotion", item_type="New-member offer",
         price_or_value="$45 Digital Shop Card with Gold Star ($65) or Executive ($130)", eligibility="New members; one per person, US only", valid_until="January 3, 2027",
         key_value="$45 Digital Shop Card",
         summary="Groupon's new-member Costco deal gives a $45 Digital Shop Card when you buy a Gold Star or Executive membership; ends January 3, 2027.",
         details="All sales final; cannot be combined with other promotions. Verify your membership on Costco.com and use the Costco app to receive the card. Not usable at food court kiosks.",
         source_url="https://www.groupon.com/"),
    item(id="offer-refer-a-friend", title="Refer-a-Friend: $20 / $40 for both members", category="Promotion", item_type="Referral offer",
         price_or_value="$20 Digital Shop Card each (Gold Star) or $40 each (Executive)", eligibility="New member joins and mentions the program at the membership counter; one per household", valid_until="December 31, 2026",
         key_value="Up to $40 each (you and the person you refer)",
         summary="Refer a new member who sets up auto renewal on a Visa card and both of you get a $20 (Gold Star) or $40 (Executive) Digital Shop Card; ends December 31, 2026.",
         details="Both members must give an email address and set up auto renewal on a Visa card. One per household. Cannot be combined with other offers.",
         source_url="https://www.costco.com/referral-friend.html"),
    item(id="offer-citi-card-shop-card", title="Costco Anywhere Visa by Citi: $65 Digital Shop Card for new Executive members", category="Promotion", item_type="Card offer",
         price_or_value="$65 Digital Shop Card", eligibility="New Executive members approved for the Costco Anywhere Visa card", valid_until="No end date listed (checked 2026-12-21)",
         key_value="$65 Shop Card with approved Citi card",
         summary="New Executive members who apply for and are approved for the Costco Anywhere Visa by Citi could qualify for a $65 Digital Shop Card, according to Costco.",
         details="Costco's page showed this offer on December 21, 2026 with no end date and no confirmation on stacking with other offers — read the full terms first.",
         source_url=JOIN),
    item(id="fee-history-2024", title="Last US membership fee increase (September 1, 2024)", category="History", item_type="Fee history",
         price_or_value="Gold Star/Business $60 → $65; Executive $120 → $130; 2% reward cap $1,000 → $1,250", eligibility="All US and Canada memberships", valid_until="Still current on 2026-12-22",
         key_value="Effective Sept 1, 2024",
         summary="The last US/Canada fee increase took effect September 1, 2024 (announced July 10, 2024): +$5 for Gold Star/Business and +$10 for Executive, and the 2% reward cap rose to $1,250.",
         details="Previous increases: June 1, 2017 ($60/$120, cap $1,000) and November 1, 2011 ($55/$110, cap $750). As of December 21, 2026 Costco had not announced a 2027 increase.",
         source_url=INV),
    item(id="household-card", title="Free Household Card", category="Policy", item_type="Included",
         price_or_value="1 free card per membership", eligibility="Designated household member aged 16 or older at the same address", valid_until="Ongoing",
         key_value="1 free second card",
         summary="Every Costco membership includes one free card for a designated household member aged 16 or over; the Primary and active Household Cardholder purchases both count toward the 2% reward.",
         details="Business members pay $65 for each additional cardholder, and their purchases do not count toward the 2% reward.",
         source_url=CS_FEE),
    item(id="group-verification-offers", title="Military, student, teacher, health worker & government offers", category="Promotion", item_type="New-member offer",
         price_or_value="No lower membership fee; Shop Card amount varies (not shown on join page)", eligibility="Eligible groups who verify with UNiDAYS or SheerID and set up auto renewal", valid_until="Ongoing",
         key_value="Shop Card after verification; same $65/$130 fee",
         summary="Costco does not offer discounted or free memberships, but military, students, teachers, health workers, first responders and government employees can verify (UNiDAYS/SheerID) for a new-member Shop Card offer.",
         details="The join page does not display the Shop Card amount, so compare it with the $20/$40 Costco.com offer before joining. New members with auto renewal only.",
         source_url=JOIN),
    item(id="sales-tax-on-fee", title="Sales tax applies to the membership fee", category="Policy", item_type="Fee note",
         price_or_value="Fee + applicable sales tax", eligibility="All members in states that tax memberships", valid_until="Ongoing",
         key_value="Tax added where applicable",
         summary="Costco membership fees may be subject to sales tax in some states, so the amount charged can be slightly above $65 or $130.",
         details="Costco's Executive membership page notes: 'Please include sales tax in all applicable states.'",
         source_url=CS_EXEC),
    item(id="costco-korea-reference", title="Costco Korea membership fees (reference)", category="Global reference", region="South Korea", item_type="Annual fee",
         price_or_value="Goldstar KRW 43,000 · Business KRW 38,000 · Executive KRW 86,000", eligibility="Korean Costco membership", valid_until="Ongoing (2026)",
         key_value="KRW 43,000 Goldstar / KRW 86,000 Executive",
         summary="For comparison, Costco Korea lists Goldstar at KRW 43,000, Business at KRW 38,000 and Executive at KRW 86,000 per year; the Korean Executive 2% reward is capped at KRW 1.2 million a year.",
         details="Source: Costco Korea membership FAQ (costco.co.kr). Upgrade from Goldstar costs KRW 43,000; from Business KRW 48,000.",
         source_url=KR),
]

ds = {
    "dataset": "us-costco-membership-deals",
    "title": "US Costco Membership Tiers, Fees & Current Promotions (2026-2027)",
    "short_title": "US Costco Membership & Deals",
    "description": "Current US Costco membership prices (Gold Star $65, Business $65, Executive $130), Executive 2% reward rules, break-even spend, and every new-member promotion verified on 2026-12-22 — Costco.com $20/$40 Digital Shop Card (through March 14, 2027), Groupon $45 Shop Card (through January 3, 2027), Refer-a-Friend, Citi card offer and group verification offers — plus fee history and a Costco Korea reference.",
    "category_group": "Retail & Shopping",
    "updated_at": NOW,
    "schema_version": "1.0",
    "keywords": ["Costco membership fee", "Costco $65", "Costco Executive $130", "Costco promotion 2026", "Costco shop card deal", "Costco 2% reward", "Costco Groupon"],
    "sources": [
        {"name": "Costco — What is an Executive Membership? (updated 2026-12-01)", "url": CS_EXEC},
        {"name": "Costco — Membership Fee Increase (Sept 1, 2024)", "url": CS_FEE},
        {"name": "Costco — Join Costco (new member offers)", "url": JOIN},
        {"name": "Costco — Executive Membership Benefits", "url": BENEFITS},
        {"name": "Costco Investor Relations — July 10, 2024 fee increase announcement", "url": INV},
        {"name": "Costco Korea — Executive Membership FAQ", "url": KR},
    ],
    "faqs": [
        {"q": "How much does a Costco membership cost in 2026?",
         "a": "A Gold Star or Business membership costs $65 a year (plus sales tax where applicable) and an Executive membership costs $130 a year ($65 base + $65 upgrade). Each membership includes one free Household Card for someone 16 or older at the same address."},
        {"q": "Is the Executive membership worth it?",
         "a": "The Executive upgrade costs $65 more and earns a 2% annual reward capped at $1,250. It breaks even at about $3,250 in qualifying spending a year ($65 ÷ 2%). Gas, food court, stamps, membership fees and Shop Cards do not earn the reward."},
        {"q": "What is the best Costco membership deal right now?",
         "a": "As of December 22, 2026: joining on Costco.com with auto renewal gives a $20 Digital Shop Card (Gold Star) or $40 (Executive) through March 14, 2027. Groupon offers a $45 Digital Shop Card through January 3, 2027. Refer-a-Friend gives $20/$40 each through December 31, 2026. These offers cannot be combined."},
        {"q": "Has Costco announced a 2027 membership fee increase?",
         "a": "No. As of December 21, 2026 Costco had not announced a 2027 increase; the last US increase took effect September 1, 2024. Costco's public notices still list $65 for Gold Star/Business and $130 for Executive."},
    ],
    "columns": [
        {"key": "item_type", "label": "Type"},
        {"key": "price_or_value", "label": "Price / value"},
        {"key": "eligibility", "label": "Who qualifies"},
        {"key": "valid_until", "label": "Valid until"},
    ],
    "items": items,
}

OUT.write_text(json.dumps(ds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", OUT, len(items), "items")
