#!/usr/bin/env python3
"""Seed: EU & UK VAT Rates 2026 (Your Europe table checked 13/07/2026, GOV.UK VAT rates) — verified 2026-12-23."""
from _seedlib import write_dataset

V = "2026-12-23"
UPDATED = "2026-12-23T23:59:00+09:00"

EU = "https://europa.eu/youreurope/business/taxation/vat/vat-rules-rates/index_en.htm"
EC = "https://taxation-customs.ec.europa.eu/taxation-1/value-added-tax-vat/vat-rates_en"
UK = "https://www.gov.uk/vat-rates"

cols = [
    ("country_code", "Code"), ("country", "Country"), ("standard_rate", "Standard rate (%)"),
    ("reduced_rate", "Reduced rate(s) (%)"), ("super_reduced_rate", "Super-reduced rate (%)"),
    ("parking_rate", "Parking rate (%)"), ("notes", "Notes"),
]

# code, name, standard, reduced, super, parking, notes
EU_ROWS = [
    ("AT", "Austria", "20", "10 / 13", "—", "13", "Parking rate 13% applies to certain supplies (e.g. plants, wine)."),
    ("BE", "Belgium", "21", "6 / 12", "—", "12", "Reduced 6% and 12% rates; parking rate 12%."),
    ("BG", "Bulgaria", "20", "9", "—", "—", "One reduced rate of 9%."),
    ("CY", "Cyprus", "19", "5 / 9", "3", "—", "Super-reduced 3% rate."),
    ("CZ", "Czechia", "21", "12 / 0", "—", "—", "Reduced 12% rate and a 0% reduced rate."),
    ("DE", "Germany", "19", "7", "—", "—", "Reduced 7% rate."),
    ("DK", "Denmark", "25", "0", "—", "—", "Zero rate listed for certain supplies."),
    ("EE", "Estonia", "24", "9", "—", "—", "One reduced rate of 9%."),
    ("EL", "Greece", "24", "6 / 13 / 17", "4", "—", "Three reduced rates plus a 4% super-reduced rate."),
    ("ES", "Spain", "21", "10", "4", "—", "Reduced 10% and super-reduced 4%."),
    ("FI", "Finland", "25.5", "10 / 13.5", "—", "—", "Standard rate 25.5% with reduced rates of 10% and 13.5%."),
    ("FR", "France", "20", "5.5 / 10", "2.1", "—", "Reduced 5.5% and 10%; super-reduced 2.1%."),
    ("HR", "Croatia", "25", "5 / 13", "—", "—", "Reduced rates of 5% and 13%."),
    ("HU", "Hungary", "27", "5 / 18", "—", "—", "Highest standard VAT rate in the EU at 27%."),
    ("IE", "Ireland", "23", "9 / 13.5", "—", "—", "Reduced rates of 9% and 13.5% (Your Europe table)."),
    ("IT", "Italy", "22", "5 / 10", "4", "—", "Reduced 5% and 10%; super-reduced 4%."),
    ("LT", "Lithuania", "21", "5 / 12", "—", "—", "Reduced rates of 5% and 12%."),
    ("LU", "Luxembourg", "17", "8", "3", "14", "Lowest standard rate in the EU at 17%; super-reduced 3%; parking 14%."),
    ("LV", "Latvia", "21", "5 / 12", "—", "—", "Reduced rates of 5% and 12%."),
    ("MT", "Malta", "18", "5 / 7", "—", "12", "Reduced 5% and 7%; parking rate 12%."),
    ("NL", "Netherlands", "21", "9", "—", "—", "One reduced rate of 9%."),
    ("PL", "Poland", "23", "5 / 8", "—", "—", "Reduced rates of 5% and 8%."),
    ("PT", "Portugal", "23", "6 / 13", "—", "13", "Reduced 6% and 13%; parking rate 13%."),
    ("RO", "Romania", "21", "11", "—", "—", "One reduced rate of 11%."),
    ("SE", "Sweden", "25", "6 / 12", "—", "—", "Standard 25% with reduced rates of 6% and 12%."),
    ("SI", "Slovenia", "22", "5 / 9.5", "—", "—", "Reduced rates of 5% and 9.5%."),
    ("SK", "Slovakia", "23", "5 / 19", "—", "—", "Reduced rates of 5% and 19%."),
]

items = []
for code, name, std, red, sup, park, note in EU_ROWS:
    items.append({
        "id": f"vat-{code.lower()}",
        "title": f"{name} — VAT standard rate {std}%",
        "category": "EU member state",
        "region": "European Union",
        "summary": f"{name}: standard VAT {std}%; reduced {red}; super-reduced {sup}; parking {park}.",
        "key_value": f"{code} standard {std}% · reduced {red}",
        "period": "Checked 2026-12-23",
        "details": note + " EU framework: standard rate cannot be less than 15%; up to two reduced rates as low as 5% for Annex III categories; one super-reduced rate below 5% and one zero rate for up to seven categories.",
        "source_url": EU,
        "verified_at": V,
        "country_code": code,
        "country": name,
        "standard_rate": std,
        "reduced_rate": red,
        "super_reduced_rate": sup,
        "parking_rate": park,
        "notes": note,
    })

items.append({
    "id": "vat-gb",
    "title": "United Kingdom — VAT standard rate 20%",
    "category": "Non-EU (Europe)",
    "region": "United Kingdom",
    "summary": "UK: standard VAT 20%, reduced rate 5%, zero rate 0%.",
    "key_value": "GB standard 20% · reduced 5% · zero 0%",
    "period": "Checked 2026-12-23",
    "details": "GOV.UK VAT rates: standard rate 20% (increased to 20% on 4 January 2011 from 17.5%), reduced rate 5% (e.g. domestic fuel and power, children's car seats), zero rate 0% (e.g. most food, children's clothes, books, newspapers, public transport).",
    "source_url": UK,
    "verified_at": V,
    "country_code": "GB",
    "country": "United Kingdom",
    "standard_rate": "20",
    "reduced_rate": "5",
    "super_reduced_rate": "—",
    "parking_rate": "—",
    "notes": "Standard rate 20%; reduced 5%; zero 0%.",
})

write_dataset(
    slug="global-vat-rates",
    title="EU & UK VAT Rates 2026 — Standard, Reduced, Super-Reduced & Parking Rates for 27 EU Countries + UK",
    short_title="EU & UK VAT Rates",
    description=("Standard, reduced, super-reduced and parking VAT rates for all 27 EU member states (Your Europe table, last checked 13/07/2026) and the United Kingdom (GOV.UK VAT rates), with the EU VAT Directive rules (standard rate minimum 15%, up to two reduced rates as low as 5%, one super-reduced rate and one zero rate for limited categories, parking rate of at least 12%). Read 2026-12-23."),
    category_group="Tax, Money & Consumer",
    keywords=["VAT rates EU 2026", "VAT rate by country", "standard VAT rate Germany", "Hungary VAT 27", "Luxembourg VAT 17", "UK VAT 20%", "EU reduced VAT rates", "digital services VAT europe", "parking rate VAT"],
    sources=[
        ("Your Europe — VAT rules and rates (last checked 13/07/2026)", EU),
        ("European Commission — VAT Rates (VAT Directive framework)", EC),
        ("GOV.UK — VAT rates", UK),
    ],
    faqs=[
        ("Which EU country has the highest and lowest standard VAT rate?",
         "From the Your Europe table (last checked 13/07/2026): Hungary has the highest standard rate at 27%, followed by Croatia and Denmark at 25% and Finland at 25.5%. The lowest standard rates are Luxembourg 17%, Malta 18%, Germany and Cyprus 19%, and Austria 20%. The EU minimum standard rate is 15%."),
        ("What is a parking rate in EU VAT?",
         "A parking (intermediary) rate is a special reduced rate, not lower than 12%, that certain member states may keep applying to supplies not listed in Annex III of the VAT Directive, under derogations left from the pre-1993 rules. Countries listing a parking rate in the table: Austria 13%, Belgium 12%, Luxembourg 14%, Malta 12%, Portugal 13%."),
        ("What is the difference between reduced and super-reduced VAT rates?",
         "Reduced rates (up to two, as low as 5%) apply to the categories in Annex III of the VAT Directive. A super-reduced rate below 5% and a zero rate can be applied to a limited list of basic-need supplies (for example foodstuffs and medicines) by countries that had these rules on 1 January 1991. Super-reduced rates in the table: Cyprus 3%, France 2.1%, Greece 4%, Italy 4%, Luxembourg 3%, Spain 4%."),
        ("What is the UK VAT rate?",
         "The UK standard VAT rate is 20% (unchanged since 4 January 2011), with a reduced rate of 5% and a zero rate of 0% for specified goods and services."),
    ],
    columns=cols,
    items=items,
    verified=V,
    updated_at=UPDATED,
)
