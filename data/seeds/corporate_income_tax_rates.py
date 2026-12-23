#!/usr/bin/env python3
"""Seed: OECD Statutory Corporate Income Tax Rates 2026 — verified 2026-12-23."""
from _seedlib import write_dataset

V = "2026-12-23"
UPDATED = "2026-12-23T23:59:00+09:00"

OECD = "https://www.oecd.org/en/data/datasets/corporate-income-tax-rates-database.html"
SDMX = "https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_TAX_CIT@DF_CIT,2.0/all?startPeriod=2026&format=csvfilewithlabels"

cols = [
    ("iso3", "ISO3"), ("combined_rate", "Combined statutory rate (%)"),
    ("central_rate", "Central government rate (%)"), ("subcentral_rate", "Sub-central rate (%)"),
    ("small_business_rate", "Small-business targeted rate (%)"),
]


def pct(v):
    if v is None:
        return "—"
    return (f"{v:.2f}".rstrip("0").rstrip(".") + "%") if isinstance(v, (int, float)) else str(v)


import json

DATA = json.loads(r'''[
 {
  "iso3": "AUS",
  "name": "Australia",
  "combined": 30.0,
  "central": 30.0,
  "subcentral": null,
  "small": 25.0
 },
 {
  "iso3": "AUT",
  "name": "Austria",
  "combined": 23.0,
  "central": 23.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "BEL",
  "name": "Belgium",
  "combined": 25.0,
  "central": 25.0,
  "subcentral": null,
  "small": 20.0
 },
 {
  "iso3": "CAN",
  "name": "Canada",
  "combined": 26.0,
  "central": 15.0,
  "subcentral": 11.0,
  "small": 11.53
 },
 {
  "iso3": "CHL",
  "name": "Chile",
  "combined": 27.0,
  "central": 27.0,
  "subcentral": null,
  "small": 12.5
 },
 {
  "iso3": "CRI",
  "name": "Costa Rica",
  "combined": 30.0,
  "central": 30.0,
  "subcentral": null,
  "small": 5.0
 },
 {
  "iso3": "CZE",
  "name": "Czechia",
  "combined": 21.0,
  "central": 21.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "DNK",
  "name": "Denmark",
  "combined": 22.0,
  "central": 22.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "EST",
  "name": "Estonia",
  "combined": 22.0,
  "central": 22.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "FIN",
  "name": "Finland",
  "combined": 20.0,
  "central": 20.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "FRA",
  "name": "France",
  "combined": 36.13,
  "central": 36.13,
  "subcentral": null,
  "small": 15.0
 },
 {
  "iso3": "DEU",
  "name": "Germany",
  "combined": 30.133,
  "central": 15.825,
  "subcentral": 14.308,
  "small": null
 },
 {
  "iso3": "GRC",
  "name": "Greece",
  "combined": 22.0,
  "central": 22.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "HUN",
  "name": "Hungary",
  "combined": 9.0,
  "central": 9.0,
  "subcentral": null,
  "small": 9.0
 },
 {
  "iso3": "ISL",
  "name": "Iceland",
  "combined": 20.0,
  "central": 20.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "IRL",
  "name": "Ireland",
  "combined": 12.5,
  "central": 12.5,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "ITA",
  "name": "Italy",
  "combined": 27.81,
  "central": 24.0,
  "subcentral": 3.9,
  "small": null
 },
 {
  "iso3": "JPN",
  "name": "Japan",
  "combined": 29.74,
  "central": 23.2,
  "subcentral": 7.35,
  "small": 21.37
 },
 {
  "iso3": "KOR",
  "name": "Korea",
  "combined": 27.5,
  "central": 25.0,
  "subcentral": 2.5,
  "small": 11.0
 },
 {
  "iso3": "LVA",
  "name": "Latvia",
  "combined": 20.0,
  "central": 20.0,
  "subcentral": null,
  "small": 25.0
 },
 {
  "iso3": "LTU",
  "name": "Lithuania",
  "combined": 17.0,
  "central": 17.0,
  "subcentral": null,
  "small": 7.0
 },
 {
  "iso3": "LUX",
  "name": "Luxembourg",
  "combined": 23.87,
  "central": 17.12,
  "subcentral": 6.75,
  "small": 21.73
 },
 {
  "iso3": "MEX",
  "name": "Mexico",
  "combined": 30.0,
  "central": 30.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "NLD",
  "name": "Netherlands",
  "combined": 25.8,
  "central": 25.8,
  "subcentral": null,
  "small": 19.0
 },
 {
  "iso3": "NZL",
  "name": "New Zealand",
  "combined": 28.0,
  "central": 28.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "NOR",
  "name": "Norway",
  "combined": 22.0,
  "central": 22.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "POL",
  "name": "Poland",
  "combined": 19.0,
  "central": 19.0,
  "subcentral": null,
  "small": 9.0
 },
 {
  "iso3": "PRT",
  "name": "Portugal",
  "combined": 29.5,
  "central": 28.0,
  "subcentral": 1.5,
  "small": null
 },
 {
  "iso3": "SVK",
  "name": "Slovak Republic",
  "combined": 24.0,
  "central": 24.0,
  "subcentral": null,
  "small": 10.0
 },
 {
  "iso3": "SVN",
  "name": "Slovenia",
  "combined": 22.0,
  "central": 22.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "ESP",
  "name": "Spain",
  "combined": 25.0,
  "central": 25.0,
  "subcentral": null,
  "small": 19.0
 },
 {
  "iso3": "SWE",
  "name": "Sweden",
  "combined": 20.6,
  "central": 20.6,
  "subcentral": 20.6,
  "small": null
 },
 {
  "iso3": "CHE",
  "name": "Switzerland",
  "combined": 19.472,
  "central": 8.5,
  "subcentral": 12.627,
  "small": null
 },
 {
  "iso3": "TUR",
  "name": "Türkiye",
  "combined": 25.0,
  "central": 25.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "GBR",
  "name": "United Kingdom",
  "combined": 25.0,
  "central": 25.0,
  "subcentral": null,
  "small": 19.0
 },
 {
  "iso3": "USA",
  "name": "United States",
  "combined": 25.529,
  "central": 21.0,
  "subcentral": 5.732,
  "small": 25.304
 },
 {
  "iso3": "ARG",
  "name": "Argentina",
  "combined": 35.0,
  "central": 35.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "BRA",
  "name": "Brazil",
  "combined": 34.0,
  "central": 34.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "CHN",
  "name": "China",
  "combined": 25.0,
  "central": 25.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "HKG",
  "name": "Hong Kong",
  "combined": 16.5,
  "central": 16.5,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "IND",
  "name": "India",
  "combined": 25.17,
  "central": 25.17,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "IDN",
  "name": "Indonesia",
  "combined": 22.0,
  "central": 22.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "SAU",
  "name": "Saudi Arabia",
  "combined": 20.0,
  "central": 20.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "SGP",
  "name": "Singapore",
  "combined": 17.0,
  "central": 17.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "ZAF",
  "name": "South Africa",
  "combined": 27.0,
  "central": 27.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "ARE",
  "name": "United Arab Emirates",
  "combined": 9.0,
  "central": 9.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "THA",
  "name": "Thailand",
  "combined": 20.0,
  "central": 20.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "VNM",
  "name": "Viet Nam",
  "combined": 20.0,
  "central": 20.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "MYS",
  "name": "Malaysia",
  "combined": 24.0,
  "central": 24.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "PHL",
  "name": "Philippines",
  "combined": 25.0,
  "central": 25.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "EGY",
  "name": "Egypt",
  "combined": 22.5,
  "central": 22.5,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "ROU",
  "name": "Romania",
  "combined": 16.0,
  "central": 16.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "BGR",
  "name": "Bulgaria",
  "combined": 10.0,
  "central": 10.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "HRV",
  "name": "Croatia",
  "combined": 18.0,
  "central": 18.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "UKR",
  "name": "Ukraine",
  "combined": 18.0,
  "central": 18.0,
  "subcentral": null,
  "small": null
 },
 {
  "iso3": "QAT",
  "name": "Qatar",
  "combined": 10.0,
  "central": 10.0,
  "subcentral": null,
  "small": null
 }
]''')


EU_SET = {"AUT","BEL","CZE","DNK","EST","FIN","FRA","DEU","GRC","HUN","ISL","IRL","ITA","LVA","LTU","LUX","NLD","NOR","POL","PRT","SVK","SVN","ESP","SWE","CHE","TUR","GBR","BGR","HRV","ROU","UKR"}
APAC = {"AUS","JPN","KOR","NZL","CHN","HKG","IND","IDN","SGP","THA","VNM","MYS","PHL"}
AMER = {"CAN","CHL","CRI","MEX","USA","ARG","BRA"}

items = []
for r in DATA:
    iso = r["iso3"]
    name = r["name"]
    comb = r["combined"] if r["combined"] is not None else r["central"]
    parts = [f"{name} (OECD/Inclusive Framework, 2026): combined statutory corporate income tax rate {pct(r['combined'])}"]
    if r.get("central") is not None:
        parts.append(f"central government {pct(r['central'])}")
    if r.get("subcentral") is not None:
        parts.append(f"sub-central {pct(r['subcentral'])}")
    detail = "; ".join(parts) + "."
    if r.get("small") is not None:
        detail += f" A targeted small-business rate is reported at {pct(r['small'])}."
    detail += " Source: OECD Corporate Tax Statistics, Corporate Income Tax Rates database (DSD_TAX_CIT@DF_CIT v2.0), 2026 annual observation, retrieved through the OECD SDMX API on 2026-12-23."
    items.append({
        "id": f"cit-{iso.lower()}",
        "title": f"{name} — corporate income tax {pct(comb)}",
        "category": "Europe" if iso in EU_SET else ("Asia-Pacific" if iso in APAC else ("Americas" if iso in AMER else "Middle East & Africa")),
        "region": name,
        "summary": (f"{name}: combined statutory corporate income tax rate {pct(r['combined'])}" +
                    (f" (central {pct(r['central'])}, sub-central {pct(r['subcentral'])})" if r.get("subcentral") is not None else "") +
                    (f"; small-business rate {pct(r['small'])}" if r.get("small") is not None else "") + "."),
        "key_value": f"{name} combined CIT {pct(comb)}",
        "period": "Checked 2026-12-23",
        "details": detail,
        "source_url": SDMX,
        "verified_at": V,
        "iso3": iso,
        "combined_rate": pct(r["combined"]),
        "central_rate": pct(r["central"]),
        "subcentral_rate": pct(r["subcentral"]),
        "small_business_rate": pct(r["small"]),
    })


write_dataset(
    slug="corporate-income-tax-rates",
    title="Statutory Corporate Income Tax Rates by Country 2026 — Combined, Central & Sub-Central Rates (OECD)",
    short_title="Corporate Income Tax Rates",
    description=("Combined statutory corporate income tax rates (central plus sub-central government) and the central and sub-central components for 56 major economies in 2026, with the targeted small-business rate where the OECD reports one. Data is the OECD Corporate Tax Statistics Corporate Income Tax Rates database (DSD_TAX_CIT@DF_CIT, version 2.0), 2026 annual observations, retrieved from the OECD SDMX API on 2026-12-23. The combined rate is the headline statutory rate; effective rates after deductions and credits can be lower."),
    category_group="Tax, Money & Consumer",
    keywords=["corporate tax rate by country", "corporate income tax 2026", "OECD corporate tax", "statutory corporate income tax rate", "combined corporate tax rate", "small business corporate tax rate", "corporate tax Germany 30%", "corporate tax France 36.13%", "corporate tax Ireland 12.5%"],
    sources=[
        ("OECD — Corporate Income Tax Rates Database", OECD),
        ("OECD SDMX API — DSD_TAX_CIT@DF_CIT v2.0 (2026 observations)", SDMX),
    ],
    faqs=[
        ("What is the combined statutory corporate income tax rate?",
         "It is the headline statutory rate a country applies to company profits with sub-national corporate taxes added to the national rate where they exist. The OECD also reports the central-government rate and the sub-central-government component separately; those are the columns shown here."),
        ("Which countries have the highest corporate income tax rates in 2026?",
         "Among the 56 economies in this dataset: France 36.13%, Argentina 35%, Brazil 34%, Germany 30.13%, Australia 30% and Mexico 30%, followed by Japan 29.74%, Portugal 29.5%, New Zealand 28%, Italy 27.81%, Korea 27.5% and South Africa 27%."),
        ("Which countries have the lowest corporate income tax rates?",
         "Hungary 9% and the United Arab Emirates 9% are lowest here, followed by Bulgaria 10%, Qatar 10%, Ireland 12.5%, Romania 16%, Hong Kong 16.5%, Singapore 17% and Lithuania 17%, then Croatia and Ukraine 18%. These are headline statutory rates; thresholds, exemptions and effective rates can differ."),
        ("Why is the US combined rate 25.53% when the federal rate is 21%?",
         "The OECD adds the state and local corporate income tax component (a sub-central rate of about 5.73% in 2026) to the 21% federal central rate, giving a combined 25.53%. Germany (30.13%) and Switzerland (19.47%) are also combined central plus sub-central rates."),
    ],
    columns=cols,
    items=items,
    verified=V,
    updated_at=UPDATED,
)
