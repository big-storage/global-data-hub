#!/usr/bin/env python3
"""Seed: US FDA & CPSC Product Recalls Feed — generated from live official feeds fetched 2026-12-22.

Inputs (in ../global-data-hub-research, fetched 2026-12-22):
  cpsc_api.json          https://www.saferproducts.gov/RestWebServices/Recall?format=json
  fda_food_recent.json   https://api.fda.gov/food/enforcement.json?sort=report_date:desc
  fda_drug_recent.json   https://api.fda.gov/drug/enforcement.json?sort=report_date:desc
  fda_dev_recent.json    https://api.fda.gov/device/recall.json?sort=event_date_initiated:desc
"""
import json, datetime, pathlib, re

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST).replace(microsecond=0).isoformat()
V = "2026-12-22"
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
RES = (ROOT / "data" / "seeds" / "snapshot")
if not RES.exists():
    RES = ROOT.parent / "global-data-hub-research"
OUT = ROOT / "data" / "datasets" / "fda-cpsc-recalls.json"

def clean(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()

items = []

# ---------------- CPSC ----------------
cpsc = json.loads((RES / "cpsc_api.json").read_text(encoding="utf-8"))
cpsc.sort(key=lambda r: (r.get("RecallDate") or "", r.get("RecallNumber") or ""), reverse=True)
seen_firms = set()
for r in cpsc:
    if len([i for i in items if i["category"] == "CPSC"]) >= 12:
        break
    num = clean(r.get("RecallNumber"))
    date = clean(r.get("RecallDate"))[:10]
    if date < "2026-11-01":
        continue
    prods = r.get("Products") or []
    pname = clean(prods[0].get("Name")) if prods else clean(r.get("Title"))
    cat = clean(prods[0].get("Type")) if prods else ""
    hazard = "; ".join(clean(h.get("Name")) for h in (r.get("Hazards") or []) if h.get("Name"))
    remedy = " ".join(clean(x.get("Name")) for x in (r.get("Remedies") or []) if x.get("Name"))
    units = "; ".join(clean(p.get("NumberOfUnits")) for p in prods if p.get("NumberOfUnits"))
    injury = "; ".join(clean(x.get("Name")) for x in (r.get("Injuries") or []) if x.get("Name"))
    countries = ", ".join(clean(c.get("Country")) for c in (r.get("ManufacturerCountries") or []) if c.get("Country"))
    firm = clean(r.get("Title")).split(" Recalls")[0].split(" Expands")[0]
    items.append({
        "id": f"cpsc-{num}",
        "title": clean(r.get("Title"))[:200],
        "category": "CPSC",
        "region": "United States",
        "summary": hazard[:400] if hazard else clean(r.get("Description"))[:400],
        "key_value": f"Recall {num} · {date}",
        "period": date,
        "details": f"Product: {clean(r.get('Description'))[:500]}" + (f" | Units: {units}" if units else "") + (f" | Injuries: {injury}" if injury and injury != 'None reported' else " | Injuries: None reported") + f" | Remedy: {remedy}"[:400],
        "source_url": clean(r.get("URL")),
        "verified_at": V,
        "source": "CPSC",
        "recall_number": num,
        "recall_date": date,
        "product_name": pname,
        "product_type": cat,
        "company": firm,
        "hazard_reason": hazard,
        "remedy_status": remedy,
        "units": units,
        "classification": "Consumer product safety recall",
        "made_in": countries,
    })

# ---------------- FDA food ----------------
food = json.loads((RES / "fda_food_recent.json").read_text(encoding="utf-8"))["results"]
picked = []
seen_event_firm = set()
for r in food:
    key = (r.get("recalling_firm"), r.get("event_id"))
    if key in seen_event_firm:
        continue
    seen_event_firm.add(key)
    picked.append(r)
    if len(picked) >= 6:
        break
for r in picked:
    num = clean(r.get("recall_number"))
    date = clean(r.get("report_date"))
    date = f"{date[:4]}-{date[4:6]}-{date[6:8]}" if len(date) == 8 else date
    pd = clean(r.get("product_description"))
    items.append({
        "id": f"fda-food-{num}",
        "title": f"FDA food recall {num} — {clean(r.get('recalling_firm'))}",
        "category": "FDA · Food",
        "region": clean(r.get("distribution_pattern"))[:120] or "United States",
        "summary": clean(r.get("reason_for_recall"))[:400],
        "key_value": f"{clean(r.get('classification'))} · {date}",
        "period": date,
        "details": f"Product: {pd[:420]} | Quantity: {clean(r.get('product_quantity')) or 'not stated'} | Status: {clean(r.get('status'))} | {clean(r.get('voluntary_mandated'))}",
        "source_url": f"https://api.fda.gov/food/enforcement.json?search=recall_number:%22{num}%22",
        "verified_at": V,
        "source": "FDA",
        "recall_number": num,
        "recall_date": date,
        "product_name": pd[:220],
        "product_type": "Food / dietary supplement",
        "company": clean(r.get("recalling_firm")),
        "hazard_reason": clean(r.get("reason_for_recall")),
        "remedy_status": clean(r.get("status")),
        "units": clean(r.get("product_quantity")),
        "classification": clean(r.get("classification")),
        "made_in": clean(r.get("distribution_pattern"))[:160],
    })

# ---------------- FDA drug ----------------
drug = json.loads((RES / "fda_drug_recent.json").read_text(encoding="utf-8"))["results"]
picked = []
seen_event = set()
for r in drug:
    if r.get("event_id") in seen_event:
        continue
    seen_event.add(r.get("event_id"))
    picked.append(r)
    if len(picked) >= 4:
        break
for r in picked:
    num = clean(r.get("recall_number"))
    date = clean(r.get("report_date"))
    date = f"{date[:4]}-{date[4:6]}-{date[6:8]}" if len(date) == 8 else date
    pd = clean(r.get("product_description"))
    items.append({
        "id": f"fda-drug-{num}",
        "title": f"FDA drug recall {num} — {clean(r.get('recalling_firm'))}",
        "category": "FDA · Drug",
        "region": clean(r.get("distribution_pattern"))[:120] or "United States",
        "summary": clean(r.get("reason_for_recall"))[:400],
        "key_value": f"{clean(r.get('classification'))} · {date}",
        "period": date,
        "details": f"Product: {pd[:420]} | Quantity: {clean(r.get('product_quantity')) or 'not stated'} | Status: {clean(r.get('status'))} | {clean(r.get('voluntary_mandated'))}",
        "source_url": f"https://api.fda.gov/drug/enforcement.json?search=recall_number:%22{num}%22",
        "verified_at": V,
        "source": "FDA",
        "recall_number": num,
        "recall_date": date,
        "product_name": pd[:220],
        "product_type": "Drug / pharmaceutical",
        "company": clean(r.get("recalling_firm")),
        "hazard_reason": clean(r.get("reason_for_recall")),
        "remedy_status": clean(r.get("status")),
        "units": clean(r.get("product_quantity")),
        "classification": clean(r.get("classification")),
        "made_in": clean(r.get("distribution_pattern"))[:160],
    })

# ---------------- FDA device ----------------
dev = json.loads((RES / "fda_dev_recent.json").read_text(encoding="utf-8"))["results"]
picked = []
seen_firm = set()
for r in dev:
    firm = clean(r.get("recalling_firm"))
    if firm in seen_firm:
        continue
    seen_firm.add(firm)
    picked.append(r)
    if len(picked) >= 4:
        break
for r in picked:
    date = clean(r.get("event_date_initiated"))[:10]
    pd = clean(r.get("product_description"))
    rn = clean(r.get("recall_number") or r.get("event_id") or "")
    items.append({
        "id": f"fda-device-{re.sub(r'[^a-z0-9]+','-', clean(r.get('recalling_firm')).lower())[:30]}-{date}",
        "title": f"FDA device recall — {clean(r.get('recalling_firm'))}",
        "category": "FDA · Device",
        "region": clean(r.get("distribution_pattern"))[:120] or "United States",
        "summary": clean(r.get("reason_for_recall"))[:400],
        "key_value": f"Initiated {date}",
        "period": date,
        "details": f"Device: {pd[:420]} | Quantity: {clean(r.get('product_quantity')) or 'not stated'} | Distribution: {clean(r.get('distribution_pattern'))[:200]}",
        "source_url": "https://api.fda.gov/device/recall.json?sort=event_date_initiated:desc&limit=100",
        "verified_at": V,
        "source": "FDA",
        "recall_number": rn,
        "recall_date": date,
        "product_name": pd[:220],
        "product_type": "Medical device",
        "company": clean(r.get("recalling_firm")),
        "hazard_reason": clean(r.get("reason_for_recall")),
        "remedy_status": "See FDA recall page",
        "units": clean(r.get("product_quantity")),
        "classification": "Device recall",
        "made_in": clean(r.get("distribution_pattern"))[:160],
    })

# de-dupe ids
seen = set()
for it in items:
    base = it["id"]; n = 2
    while it["id"] in seen:
        it["id"] = f"{base}-{n}"; n += 1
    seen.add(it["id"])

counts = {}
for it in items:
    counts[it["category"]] = counts.get(it["category"], 0) + 1

ds = {
    "dataset": "fda-cpsc-recalls",
    "title": "US FDA & CPSC Product Recalls Feed (Latest)",
    "short_title": "FDA & CPSC Recalls",
    "description": "Latest US product recalls pulled directly from official public feeds: CPSC recalls (saferproducts.gov Rest Web Services API) and FDA food, drug and medical-device recalls (openFDA enforcement and device recall APIs). Each record carries the recall number, date, company, hazard or reason, remedy/status and the official URL. Data refreshed from the live feeds on 2026-12-22; no personal data.",
    "category_group": "Safety & Public Data",
    "updated_at": NOW,
    "schema_version": "1.0",
    "keywords": ["FDA recall", "CPSC recall", "product recall 2026", "food recall", "drug recall", "medical device recall", "recall feed", "openFDA"],
    "sources": [
        {"name": "CPSC — SaferProducts.gov Rest Web Services API", "url": "https://www.saferproducts.gov/RestWebServices/Recall?format=json"},
        {"name": "CPSC — Recalls (cpsc.gov)", "url": "https://www.cpsc.gov/Recalls"},
        {"name": "openFDA — Food enforcement reports", "url": "https://api.fda.gov/food/enforcement.json"},
        {"name": "openFDA — Drug enforcement reports", "url": "https://api.fda.gov/drug/enforcement.json"},
        {"name": "openFDA — Device recall reports", "url": "https://api.fda.gov/device/recall.json"},
        {"name": "FDA — Recalls, Market Withdrawals & Safety Alerts", "url": "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts"},
    ],
    "faqs": [
        {"q": "Where does this recall data come from?",
         "a": "CPSC rows come from the official saferproducts.gov Rest Web Services API (Recall endpoint) and FDA rows come from the openFDA enforcement APIs (food and drug) and the device recall endpoint. Each row links to the official recall record and was pulled on 2026-12-22."},
        {"q": "What do FDA recall classes mean?",
         "a": "Class I: reasonable probability of serious adverse health consequences or death. Class II: temporary or medically reversible health consequences, or remote probability of serious harm. Class III: unlikely to cause adverse health consequences. CPSC recalls are consumer product safety recalls and list the specific hazard and remedy."},
        {"q": "How often is this feed updated?",
         "a": "A scheduled task checks the official feeds daily at 05:45 KST and adds any new recall numbers it has not seen before; the snapshot history is kept under /api/v1/history/2026-12-22/fda-cpsc-recalls.json. FDA openFDA data is typically updated weekly and CPSC recalls are published as announced."},
        {"q": "How do I check a specific product?",
         "a": "Search the table for the company or product name, or open the linked official URL (CPSC recall page or FDA API record) for full product descriptions, codes and remedies. Always confirm with the official source before returning or disposing of a product."},
    ],
    "columns": [
        {"key": "source", "label": "Source"},
        {"key": "recall_number", "label": "Recall no."},
        {"key": "recall_date", "label": "Date"},
        {"key": "company", "label": "Company"},
        {"key": "product_name", "label": "Product"},
        {"key": "classification", "label": "Class / type"},
        {"key": "hazard_reason", "label": "Hazard / reason"},
    ],
    "items": items,
}

OUT.write_text(json.dumps(ds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", OUT, len(items), "items", counts)
