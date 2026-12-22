#!/usr/bin/env python3
"""Seed: US IRS Tax Brackets, 401(k)/IRA Limits & Standard Deduction (verified 2026-12-22)."""
import json, datetime, pathlib

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST).replace(microsecond=0).isoformat()
V = "2026-12-22"
OUT = pathlib.Path(__file__).resolve().parent.parent / "datasets" / "us-irs-tax-retirement-limits.json"

IR27 = "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts"
IR27R = "https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500"
RP27 = "https://www.irs.gov/pub/irs-drop/rp-26-35.pdf"
N27 = "https://www.irs.gov/pub/irs-drop/n-26-66.pdf"
IR26 = "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill"
IR26R = "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500"
RP26 = "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"
HSA27 = "https://www.irs.gov/pub/irs-drop/rp-26-24.pdf"
HSA26 = "https://www.irs.gov/pub/irs-drop/rp-25-19.pdf"
SSA27 = "https://www.ssa.gov/cola/factsheets/2027.html"

def item(**k):
    base = {
        "id": "", "title": "", "category": "", "region": "United States", "summary": "",
        "key_value": "", "period": "", "details": "",
        "source_url": "", "verified_at": V,
        "tax_year": "", "filing_status_or_item": "", "amount": "", "change_vs_prior_year": "",
    }
    base.update(k)
    return base

items = [
    # ---------- 2027 tax brackets ----------
    item(id="brackets-2027-single", title="2027 federal tax brackets — Single", category="Tax brackets", tax_year="2027",
         filing_status_or_item="Single / Married filing separately",
         key_value="10% up to $12,800 · 12% to $52,025 · 22% to $109,125 · 24% to $208,325 · 32% to $264,550 · 35% to $661,375 · 37% above",
         amount="10/12/22/24/32/35/37%",
         summary="Rev. Proc. 2026-35 tax rate table for unmarried individuals (and married filing separately) for tax year 2027.",
         details="Brackets: 10% on income up to $12,800; 12% over $12,800 to $52,025; 22% to $109,125; 24% to $208,325; 32% to $264,550; 35% to $661,375; 37% above $661,375. Source: IR-2026-133 / Rev. Proc. 2026-35 (Nov 5, 2026).",
         source_url=IR27),
    item(id="brackets-2027-mfj", title="2027 federal tax brackets — Married filing jointly", category="Tax brackets", tax_year="2027",
         filing_status_or_item="Married filing jointly / Surviving spouse",
         key_value="10% up to $25,600 · 12% to $104,050 · 22% to $218,250 · 24% to $416,650 · 32% to $529,100 · 35% to $793,650 · 37% above",
         amount="10/12/22/24/32/35/37%",
         summary="Tax rate table for married couples filing jointly for tax year 2027.",
         details="Brackets: 10% up to $25,600; 12% to $104,050; 22% to $218,250; 24% to $416,650; 32% to $529,100; 35% to $793,650; 37% over $793,650.",
         source_url=RP27),
    item(id="brackets-2027-hoh", title="2027 federal tax brackets — Head of household", category="Tax brackets", tax_year="2027",
         filing_status_or_item="Head of household",
         key_value="10% up to $18,250 · 12% to $69,650 · 22% to $109,100 · 24% to $208,300 · 32% to $264,550 · 35% to $661,350 · 37% above",
         amount="10/12/22/24/32/35/37%",
         summary="Tax rate table for heads of household for tax year 2027.",
         details="Brackets: 10% up to $18,250; 12% to $69,650; 22% to $109,100; 24% to $208,300; 32% to $264,550; 35% to $661,350; 37% over $661,350.",
         source_url=RP27),
    item(id="brackets-2027-mfs", title="2027 federal tax brackets — Married filing separately", category="Tax brackets", tax_year="2027",
         filing_status_or_item="Married filing separately",
         key_value="10% up to $12,800 · 12% to $52,025 · 22% to $109,125 · 24% to $208,325 · 32% to $264,550 · 35% to $396,825 · 37% above",
         amount="10/12/22/24/32/35/37%",
         summary="Tax rate table for married individuals filing separate returns for tax year 2027.",
         details="Brackets: 10% up to $12,800; 12% to $52,025; 22% to $109,125; 24% to $208,325; 32% to $264,550; 35% to $396,825; 37% over $396,825.",
         source_url=RP27),
    # ---------- 2026 tax brackets ----------
    item(id="brackets-2026-single", title="2026 federal tax brackets — Single", category="Tax brackets", tax_year="2026",
         filing_status_or_item="Single",
         key_value="10% up to $12,400 · 12% to $50,400 · 22% to $105,700 · 24% to $201,775 · 32% to $256,225 · 35% to $640,600 · 37% above",
         amount="10/12/22/24/32/35/37%",
         summary="Tax rate table for unmarried individuals for tax year 2026, as amended by the One, Big, Beautiful Bill.",
         details="Brackets: 10% up to $12,400; 12% to $50,400; 22% to $105,700; 24% to $201,775; 32% to $256,225; 35% to $640,600; 37% over $640,600. Source: Rev. Proc. 2025-32.",
         source_url=RP26),
    item(id="brackets-2026-mfj", title="2026 federal tax brackets — Married filing jointly", category="Tax brackets", tax_year="2026",
         filing_status_or_item="Married filing jointly / Surviving spouse",
         key_value="10% up to $24,800 · 12% to $100,800 · 22% to $211,400 · 24% to $403,550 · 32% to $512,450 · 35% to $768,700 · 37% above",
         amount="10/12/22/24/32/35/37%",
         summary="Tax rate table for married couples filing jointly for tax year 2026.",
         details="Brackets: 10% up to $24,800; 12% to $100,800; 22% to $211,400; 24% to $403,550; 32% to $512,450; 35% to $768,700; 37% over $768,700.",
         source_url=RP26),
    item(id="brackets-2026-hoh", title="2026 federal tax brackets — Head of household", category="Tax brackets", tax_year="2026",
         filing_status_or_item="Head of household",
         key_value="10% up to $17,700 · 12% to $67,450 · 22% to $105,700 · 24% to $201,750 · 32% to $256,200 · 35% to $640,600 · 37% above",
         amount="10/12/22/24/32/35/37%",
         summary="Tax rate table for heads of household for tax year 2026.",
         details="Brackets: 10% up to $17,700; 12% to $67,450; 22% to $105,700; 24% to $201,750; 32% to $256,200; 35% to $640,600; 37% over $640,600.",
         source_url=RP26),

    # ---------- Standard deduction ----------
    item(id="standard-deduction-2027-mfj", title="2027 standard deduction — Married filing jointly", category="Standard deduction", tax_year="2027",
         filing_status_or_item="Married filing jointly", key_value="$33,200", amount="$33,200", change_vs_prior_year="+$1,000 vs 2026",
         summary="Standard deduction for joint filers for tax year 2027.",
         details="Additional standard deduction for aged or blind: $1,700 ($2,100 if unmarried and not a surviving spouse). Dependent standard deduction capped at the greater of $1,400 or $500 plus earned income.",
         source_url=IR27),
    item(id="standard-deduction-2027-single", title="2027 standard deduction — Single / MFS", category="Standard deduction", tax_year="2027",
         filing_status_or_item="Single / Married filing separately", key_value="$16,600", amount="$16,600", change_vs_prior_year="+$500 vs 2026",
         summary="Standard deduction for single filers and married individuals filing separately for tax year 2027.",
         details="Heads of household: $24,925. Additional standard deduction for aged or blind: $1,700 ($2,100 if unmarried and not a surviving spouse).",
         source_url=IR27),
    item(id="standard-deduction-2027-hoh", title="2027 standard deduction — Head of household", category="Standard deduction", tax_year="2027",
         filing_status_or_item="Head of household", key_value="$24,925", amount="$24,925", change_vs_prior_year="+$775 vs 2026",
         summary="Standard deduction for heads of household for tax year 2027.",
         details="Single and MFS: $16,600; MFJ: $33,200.",
         source_url=IR27),
    item(id="standard-deduction-2026-mfj", title="2026 standard deduction — Married filing jointly", category="Standard deduction", tax_year="2026",
         filing_status_or_item="Married filing jointly", key_value="$32,200", amount="$32,200", change_vs_prior_year="+$700 vs 2025 ($31,500 OBBB)",
         summary="Standard deduction for joint filers for tax year 2026 under the One, Big, Beautiful Bill.",
         details="Single/MFS: $16,100; Head of household: $24,150. Aged or blind additional: $1,650 ($2,050 if unmarried).",
         source_url=IR26),
    item(id="standard-deduction-2026-single", title="2026 standard deduction — Single / MFS", category="Standard deduction", tax_year="2026",
         filing_status_or_item="Single / Married filing separately", key_value="$16,100", amount="$16,100", change_vs_prior_year="+$350 vs 2025 ($15,750 OBBB)",
         summary="Standard deduction for single filers for tax year 2026.",
         details="Head of household: $24,150; MFJ: $32,200.",
         source_url=IR26),

    # ---------- Retirement contribution limits ----------
    item(id="401k-elective-deferral-2027", title="401(k)/403(b)/457 elective deferral limit — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="Employee elective deferrals", key_value="$25,500", amount="$25,500", change_vs_prior_year="+$1,000 vs 2026 ($24,500)",
         summary="Annual employee contribution limit for 401(k), 403(b), governmental 457 plans and the federal Thrift Savings Plan in 2027.",
         details="Per IR-2026-136 and Notice 2026-66 (Nov 12, 2026). 2026 limit was $24,500.",
         source_url=IR27R),
    item(id="401k-catchup-50-2027", title="401(k) catch-up contribution (age 50+) — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="Age 50 and over", key_value="$8,500 (total $34,000 with regular deferral)", amount="$8,500", change_vs_prior_year="+$500 vs 2026 ($8,000)",
         summary="Additional catch-up deferral allowed for participants aged 50 and older in 2027.",
         details="Ages 60-63: higher catch-up of $11,750 (up from $11,250 for 2026).",
         source_url=IR27R),
    item(id="401k-catchup-60-63-2027", title="401(k) enhanced catch-up (ages 60-63) — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="Age 60-63", key_value="$11,750", amount="$11,750", change_vs_prior_year="+$500 vs 2026 ($11,250)",
         summary="Enhanced catch-up for workers who attain age 60, 61, 62 or 63 in 2027 (SECURE 2.0).",
         details="Replaces the standard $8,500 catch-up for this age band.",
         source_url=N27),
    item(id="ira-limit-2027", title="IRA contribution limit — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="Traditional / Roth IRA", key_value="$7,500 (+$1,100 catch-up age 50+)", amount="$7,500", change_vs_prior_year="No change vs 2026",
         summary="Annual IRA contribution limit stays at $7,500 for 2027 with a $1,100 catch-up.",
         details="Roth IRA phase-out 2027: single/HoH $158,000-$173,000; MFJ $250,000-$260,000. 2026: single $153,000-$168,000; MFJ $242,000-$252,000.",
         source_url=IR27R),
    item(id="ira-limit-2026", title="IRA contribution limit — 2026", category="Retirement limits", tax_year="2026",
         filing_status_or_item="Traditional / Roth IRA", key_value="$7,500 (+$1,100 catch-up age 50+)", amount="$7,500", change_vs_prior_year="+$500 vs 2025 ($7,000)",
         summary="IRA contribution limit for 2026, up from $7,000 in 2025.",
         details="Roth IRA phase-out 2026: single/HoH $153,000-$168,000; MFJ $242,000-$252,000.",
         source_url=IR26R),
    item(id="definition-contribution-415c-2027", title="Defined contribution annual additions limit (415(c)) — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="All contributions (employee + employer)", key_value="$75,000", amount="$75,000", change_vs_prior_year="+$3,000 vs 2026 ($72,000)",
         summary="Total annual additions limit for defined contribution plans such as 401(k) in 2027.",
         details="Includes employee deferrals, employer match and after-tax contributions. 2026 limit: $72,000.",
         source_url=N27),
    item(id="compensation-limit-401a17-2027", title="401(a)(17) annual compensation limit — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="Eligible compensation cap", key_value="$375,000", amount="$375,000", change_vs_prior_year="+$15,000 vs 2026 ($360,000)",
         summary="Maximum compensation that can be counted for retirement plan limits in 2027.",
         details="Governmental plans with pre-July 1, 1993 COLA arrangements: $555,000 (up from $535,000).",
         source_url=N27),
    item(id="simple-ira-2027", title="SIMPLE retirement account deferral limit — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="SIMPLE IRA / SIMPLE 401(k)", key_value="$17,500 (higher tier $19,100)", amount="$17,500", change_vs_prior_year="+$500 vs 2026 ($17,000)",
         summary="Standard SIMPLE deferral limit for 2027; certain plans allow a higher $19,100 limit.",
         details="Catch-up age 50+ remains $4,000; higher SECURE 2.0 catch-up for certain plans remains $3,850.",
         source_url=IR27R),

    # ---------- HSA ----------
    item(id="hsa-2027", title="HSA contribution limits — 2027", category="Health & savings", tax_year="2027",
         filing_status_or_item="Self-only / Family HDHP coverage", key_value="$4,500 self-only · $9,000 family (+$1,000 age 55+)", amount="$4,500 / $9,000", change_vs_prior_year="+$100 / +$250 vs 2026",
         summary="Health Savings Account deduction limits for calendar year 2027 under Rev. Proc. 2026-24 (May 29, 2026).",
         details="HDHP minimum deductible 2027: $1,750 self-only / $3,500 family; out-of-pocket max $8,700 / $17,400. 2026 limits: $4,400 self-only / $8,750 family.",
         source_url=HSA27),
    item(id="hsa-2026", title="HSA contribution limits — 2026", category="Health & savings", tax_year="2026",
         filing_status_or_item="Self-only / Family HDHP coverage", key_value="$4,400 self-only · $8,750 family (+$1,000 age 55+)", amount="$4,400 / $8,750", change_vs_prior_year="+$150 / +$300 vs 2025",
         summary="Health Savings Account limits for calendar year 2026 under Rev. Proc. 2025-19.",
         details="HDHP minimum deductible 2026: $1,700 self-only / $3,400 family; out-of-pocket max $8,500 / $17,000.",
         source_url=HSA26),

    # ---------- Other inflation-adjusted items ----------
    item(id="social-security-wage-base-2027", title="Social Security wage base — 2027", category="Payroll", tax_year="2027",
         filing_status_or_item="OASDI taxable maximum", key_value="$192,300 (2026: $184,500)", amount="$192,300", change_vs_prior_year="+$7,800 vs 2026",
         summary="Maximum earnings subject to Social Security tax in 2027; COLA for benefits is 3.6%.",
         details="Employee and employer OASDI rate stays 6.2%, so maximum employee OASDI tax is $11,922.60 in 2027. Medicare has no wage limit; 0.9% additional Medicare tax above $200,000/$250,000. Quarter of coverage: $1,970 in 2027.",
         source_url=SSA27),
    item(id="fsa-limit-2027", title="Health FSA salary reduction limit — 2027", category="Health & savings", tax_year="2027",
         filing_status_or_item="Health flexible spending arrangement", key_value="$3,500", amount="$3,500", change_vs_prior_year="+$100 vs 2026 ($3,400)",
         summary="Maximum employee voluntary salary reduction to a health FSA for tax years beginning in 2027.",
         details="Qualified transportation and parking fringe benefit monthly limit rises to $350 (2026: $340).",
         source_url=IR27),
    item(id="foreign-earned-income-exclusion-2027", title="Foreign earned income exclusion — 2027", category="Tax brackets", tax_year="2027",
         filing_status_or_item="US citizens/abroad", key_value="$137,300", amount="$137,300", change_vs_prior_year="+$4,400 vs 2026 ($132,900)",
         summary="Maximum foreign earned income exclusion amount for 2027.",
         details="For tax year 2026 the exclusion is $132,900.",
         source_url=IR27),
    item(id="gift-and-estate-exclusion-2027", title="Annual gift exclusion & estate exclusion — 2027", category="Estate & gifts", tax_year="2027",
         filing_status_or_item="Gift tax annual exclusion / estate basic exclusion", key_value="$20,000 annual gift exclusion · $15,480,000 estate exclusion", amount="$20,000 / $15,480,000", change_vs_prior_year="+$1,000 / +$480,000 vs 2026",
         summary="Inflation-adjusted gift and estate tax exclusions for 2027.",
         details="2026: $19,000 annual gift exclusion; $15,000,000 basic estate exclusion. Gifts to a non-citizen spouse in 2027: $201,000.",
         source_url=IR27),
    item(id="roth-ira-phaseout-2027", title="Roth IRA income phase-out ranges — 2027", category="Retirement limits", tax_year="2027",
         filing_status_or_item="Single & HoH / MFJ", key_value="Single/HoH $158,000-$173,000 · MFJ $250,000-$260,000", amount="$158,000-$173,000 / $250,000-$260,000", change_vs_prior_year="+$5,000 single, +$8,000 MFJ vs 2026",
         summary="Income ranges where Roth IRA contribution eligibility phases out for 2027.",
         details="2026 ranges: single/HoH $153,000-$168,000; MFJ $242,000-$252,000. Traditional IRA deduction phase-out 2027 (covered by workplace plan): single $83,000-$93,000; MFJ $133,000-$153,000.",
         source_url=IR27R),
]

ds = {
    "dataset": "us-irs-tax-retirement-limits",
    "title": "US IRS Tax Brackets, 401(k)/IRA Limits & Standard Deduction (2026-2027)",
    "short_title": "US IRS Tax & Retirement Limits",
    "description": "Official IRS numbers for tax years 2026 and 2027: federal tax brackets by filing status, standard deduction, 401(k)/403(b)/IRA/SIMPLE limits, catch-up contributions, 415(c) annual additions, HSA limits, Social Security wage base, foreign earned income exclusion and gift/estate exclusions. Compiled from IRS revenue procedures and newsroom releases on 2026-12-22.",
    "category_group": "Tax, Money & Consumer",
    "updated_at": NOW,
    "schema_version": "1.0",
    "keywords": ["2027 tax brackets", "2026 tax brackets", "standard deduction 2027", "401k limit 2027", "IRA limit 2027", "HSA limit 2027", "IRS inflation adjustments", "Social Security wage base 2027"],
    "sources": [
        {"name": "IRS IR-2026-133 — Tax inflation adjustments for tax year 2027 (Rev. Proc. 2026-35)", "url": IR27},
        {"name": "IRS Rev. Proc. 2026-35 (PDF)", "url": RP27},
        {"name": "IRS IR-2026-136 — 401(k) limit increases to $25,500 for 2027 (Notice 2026-66)", "url": IR27R},
        {"name": "IRS Notice 2026-66 (PDF)", "url": N27},
        {"name": "IRS IR-2025-103 — Tax inflation adjustments for tax year 2026 (Rev. Proc. 2025-32)", "url": IR26},
        {"name": "IRS Rev. Proc. 2025-32 (PDF)", "url": RP26},
        {"name": "IRS IR-2025-107 — 401(k) limit increases to $24,500 for 2026", "url": IR26R},
        {"name": "IRS Rev. Proc. 2026-24 — HSA limits for 2027", "url": HSA27},
        {"name": "IRS Rev. Proc. 2025-19 — HSA limits for 2026", "url": HSA26},
        {"name": "SSA 2027 COLA Fact Sheet", "url": SSA27},
    ],
    "faqs": [
        {"q": "What is the 401(k) contribution limit for 2027?",
         "a": "Employees can defer $25,500 into a 401(k), 403(b), governmental 457 plan or the TSP in 2027 (up from $24,500 in 2026). Workers aged 50+ can add an $8,500 catch-up (total $34,000), and those aged 60-63 can add $11,750 instead. The total annual additions limit including employer contributions is $75,000."},
        {"q": "What is the standard deduction for 2027?",
         "a": "For tax year 2027 the standard deduction is $33,200 for married couples filing jointly, $16,600 for single filers and married individuals filing separately, and $24,925 for heads of household. Tax year 2026 amounts are $32,200, $16,100 and $24,150 respectively."},
        {"q": "When do the 2027 tax brackets start?",
         "a": "The 2027 brackets apply to income earned from January 1, 2027 and are used when filing the 2027 return in 2028. For single filers, the 37% top rate starts above $661,375; for married filing jointly, above $793,650. 2026 income still uses the 2026 tables ($640,600 single / $768,700 joint for the 37% bracket)."},
        {"q": "What are the 2027 HSA limits?",
         "a": "For calendar year 2027, the HSA contribution limit is $4,500 for self-only HDHP coverage and $9,000 for family coverage, plus a $1,000 catch-up for those 55+. HDHP minimum deductibles are $1,750 self-only and $3,500 family; out-of-pocket maximums are $8,700 and $17,400."},
    ],
    "columns": [
        {"key": "tax_year", "label": "Tax year"},
        {"key": "category", "label": "Category"},
        {"key": "filing_status_or_item", "label": "Filing status / item"},
        {"key": "key_value", "label": "Value"},
        {"key": "change_vs_prior_year", "label": "Change vs prior year"},
    ],
    "items": items,
}

OUT.write_text(json.dumps(ds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", OUT, len(items), "items")
