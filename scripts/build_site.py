#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Global Data Hub (global-data-hub) static site builder.

Reads data/datasets/*.json and regenerates everything below using only the
Python standard library:

  - index.html, datasets/<slug>/index.html, 404.html
  - api/v1/<slug>.json, api/v1/manifest.json, api/v1/history/<YYYY-MM-DD>/<slug>.json
  - data/<slug>.csv
  - llms.txt, llms-full.txt, openapi.json, sitemap.xml, robots.txt, .nojekyll

Usage:  python3 scripts/build_site.py [--date YYYY-MM-DD] [--root PATH] [--no-history]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import re
from pathlib import Path

BASE_URL = "https://big-storage.github.io/global-data-hub"
SITE_NAME = "Global Data Hub"
SITE_TAGLINE = "Verified, machine-readable data for global AI assistants and developers"
BLOG_NAME = "Quick Utility Tools"
BLOG_URL = "https://quickutilitytoolsblog.blogspot.com/"
SCHEMA_VERSION = "1.0"
KST = dt.timezone(dt.timedelta(hours=9))

ORDER = [
    "ai-api-pricing",
    "saas-free-tier-limits",
    "us-irs-tax-retirement-limits",
    "global-airline-baggage-fees",
    "digital-nomad-visas",
    "fda-cpsc-recalls",
    "us-market-federal-holidays",
    "major-tech-ai-conferences",
    "us-costco-membership-deals",
    "remote-work-timezone-holidays",
    "cloud-gpu-pricing",
    "llm-context-specs",
    "domain-pricing",
    "payment-gateway-fees",
    "database-free-tiers",
    "us-state-taxes",
    "us-retail-return-policies",
    "credit-card-lounge-access",
    "oss-licenses-summary",
    "global-trade-shows-2027",
    "cloud-storage-pricing",
    "developer-api-rate-limits",
    "http-status-codes",
    "cloud-regions-az",
    "app-store-commission-fees",
    "global-vat-rates",
    "us-state-minimum-wages",
    "corporate-income-tax-rates",
    "shipping-carrier-limits",
    "email-sender-requirements",
]

COMMON_FIELDS = [
    "id",
    "title",
    "category",
    "region",
    "summary",
    "key_value",
    "period",
    "details",
    "source_url",
    "verified_at",
]

DEFAULT_POLICY = (
    "Every item is facts only, checked against official or primary public sources on the date in "
    "verified_at and linked from source_url. No invented numbers, no sample/dummy rows and no "
    "personal data. Prices, rules and limits change: re-check the source link before relying on a value."
)


# --------------------------------------------------------------------------- #
# Data loading
# --------------------------------------------------------------------------- #
def load_datasets(root: Path):
    ddir = root / "data" / "datasets"
    datasets = {}
    for p in sorted(ddir.glob("*.json")):
        with p.open(encoding="utf-8") as f:
            ds = json.load(f)
        slug = ds.get("dataset") or p.stem
        ds["dataset"] = slug
        ds.setdefault("schema_version", SCHEMA_VERSION)
        ds.setdefault("source_policy", DEFAULT_POLICY)
        ds.setdefault("faqs", [])
        ds.setdefault("sources", [])
        ds.setdefault("columns", [])
        items = []
        seen_ids = set()
        for raw in ds.get("items", []):
            it = dict(raw)
            for k in COMMON_FIELDS:
                if it.get(k) is None:
                    it[k] = ""
                it[k] = str(it[k]).strip()
            if not it["id"]:
                it["id"] = re.sub(r"[^a-z0-9]+", "-", it["title"].lower()).strip("-")[:48]
            base = it["id"]
            n = 2
            while it["id"] in seen_ids:
                it["id"] = f"{base}-{n}"
                n += 1
            seen_ids.add(it["id"])
            if not it["verified_at"]:
                it["verified_at"] = ds.get("updated_at", "")[:10]
            items.append(it)
        ds["items"] = items
        ds["item_count"] = len(items)
        datasets[slug] = ds
    ordered = [datasets[s] for s in ORDER if s in datasets]
    ordered += [ds for s, ds in datasets.items() if s not in ORDER]
    return ordered


def extra_keys(ds):
    """Extra (dataset-specific) keys in column order, excluding common fields."""
    common = set(COMMON_FIELDS)
    cols = [c["key"] for c in ds.get("columns", []) if c.get("key") not in common]
    keys = list(cols)
    for it in ds["items"]:
        for k in it:
            if k not in common and k not in keys:
                keys.append(k)
    return keys


# --------------------------------------------------------------------------- #
# JSON / CSV / API
# --------------------------------------------------------------------------- #
def api_payload(ds):
    out = {
        "dataset": ds["dataset"],
        "title": ds["title"],
        "short_title": ds.get("short_title", ds["title"]),
        "description": ds["description"],
        "category_group": ds.get("category_group", ""),
        "updated_at": ds["updated_at"],
        "schema_version": ds["schema_version"],
        "source_policy": ds["source_policy"],
        "item_count": ds["item_count"],
        "keywords": ds.get("keywords", []),
        "columns": ds.get("columns", []),
        "sources": ds.get("sources", []),
        "faqs": ds.get("faqs", []),
        "homepage": f"{BASE_URL}/datasets/{ds['dataset']}/",
        "json_url": f"{BASE_URL}/api/v1/{ds['dataset']}.json",
        "csv_url": f"{BASE_URL}/data/{ds['dataset']}.csv",
        "items": ds["items"],
    }
    return out


def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def write_csv(path: Path, ds):
    path.parent.mkdir(parents=True, exist_ok=True)
    keys = extra_keys(ds)
    cols = COMMON_FIELDS + keys
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for it in ds["items"]:
            w.writerow([it.get(c, "") for c in cols])


# --------------------------------------------------------------------------- #
# Shared HTML
# --------------------------------------------------------------------------- #
CSS = r"""
:root{--bg:#f5f7fa;--panel:#ffffff;--ink:#111827;--sub:#5b6675;--line:#e1e6ed;--accent:#1a56db;--accent-soft:#e8f0fe;--chip:#eef2f7;--ok:#0b7a4b;--warn:#9a6700;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;}
@media (prefers-color-scheme: dark){:root{--bg:#0d1117;--panel:#161b22;--ink:#e6edf3;--sub:#9aa7b5;--line:#2a323d;--accent:#79b0ff;--accent-soft:#1b2a44;--chip:#222a35;--ok:#58d39b;--warn:#e3b341;}}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.55;font-size:15.5px;-webkit-text-size-adjust:100%}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1180px;margin:0 auto;padding:0 18px}
header.top{background:var(--panel);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:20}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;flex-wrap:wrap}
.brand{font-weight:800;color:var(--ink);font-size:16.5px;letter-spacing:-.01em}
.brand small{color:var(--sub);font-weight:500;margin-left:6px;font-size:12px}
nav.top a{color:var(--sub);margin-left:14px;font-size:13px;white-space:nowrap}
nav.top a:hover{color:var(--accent)}
main{padding:28px 0 60px}
h1{font-size:30px;line-height:1.22;letter-spacing:-.02em;margin:0 0 8px}
h2{font-size:20px;letter-spacing:-.01em;margin:36px 0 12px}
h3{font-size:15.5px;margin:0 0 4px;letter-spacing:-.01em}
.lede{color:var(--sub);margin:0 0 18px;max-width:860px}
.meta-row{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}
.chip{display:inline-block;background:var(--chip);color:var(--sub);border-radius:999px;padding:3px 10px;font-size:12px;white-space:nowrap}
.chip.ok{color:var(--ok)}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:16px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px;margin-top:16px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px;display:flex;flex-direction:column;gap:8px;min-width:0}
.card:hover{border-color:var(--accent)}
.card .top{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.card h2{margin:0;font-size:17px}
.card h2 a{color:var(--ink)}
.card p{margin:0;color:var(--sub);font-size:13.5px}
.card .links{display:flex;flex-wrap:wrap;gap:10px;font-size:12.5px;margin-top:auto;padding-top:6px}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}
.stat{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 16px;min-width:120px;flex:1 1 120px}
.stat b{display:block;font-size:22px;letter-spacing:-.02em}
.stat span{color:var(--sub);font-size:12px}
code,pre{font-family:var(--mono);font-size:12.5px}
pre{background:#0d1117;color:#e6edf3;border-radius:10px;padding:14px 16px;overflow:auto;line-height:1.5;border:1px solid #222b36}
code{background:var(--chip);padding:1px 5px;border-radius:4px}
pre code{background:none;padding:0}
.btnrow{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 4px}
.btn{display:inline-block;background:var(--accent);color:#fff;border-radius:8px;padding:7px 12px;font-size:13px;font-weight:600}
.btn.alt{background:var(--panel);color:var(--accent);border:1px solid var(--line)}
.btn:hover{text-decoration:none;opacity:.92}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:14px 0 10px}
.toolbar input[type=search]{flex:1 1 260px;min-width:0;padding:9px 12px;border:1px solid var(--line);border-radius:9px;background:var(--panel);color:var(--ink);font-size:14px}
.toolbar select{padding:9px 10px;border:1px solid var(--line);border-radius:9px;background:var(--panel);color:var(--ink);font-size:14px}
.toolbar .count{color:var(--sub);font-size:12.5px;white-space:nowrap}
.table-wrap{overflow-x:auto;background:var(--panel);border:1px solid var(--line);border-radius:12px}
table{border-collapse:collapse;width:100%;font-size:13.5px}
th,td{text-align:left;vertical-align:top;padding:11px 12px;border-bottom:1px solid var(--line)}
th{background:var(--chip);color:var(--sub);font-size:12px;font-weight:600;white-space:nowrap;position:sticky;top:0}
tr:last-child td{border-bottom:0}
td.title{min-width:240px;max-width:340px}
td.title a{font-weight:700}
td .sub{display:block;color:var(--sub);font-size:12.5px;margin-top:3px}
.detail{display:block;color:var(--sub);font-size:12px;margin-top:4px}
.badge{display:inline-block;font-size:11.5px;background:var(--chip);color:var(--sub);padding:1px 7px;border-radius:999px;margin:0 4px 3px 0;white-space:nowrap}
td.num{font-variant-numeric:tabular-nums}
.empty{padding:22px;text-align:center;color:var(--sub)}
details.faq{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 16px;margin:8px 0}
details.faq summary{cursor:pointer;font-weight:600}
details.faq p{margin:8px 0 0;color:var(--sub)}
footer{border-top:1px solid var(--line);padding:22px 0 40px;color:var(--sub);font-size:12.5px;background:var(--panel)}
ul.sources{padding-left:18px;margin:6px 0}
ul.sources li{margin:3px 0;font-size:13px}
.crumb{font-size:13px;color:var(--sub);margin:0 0 8px}
.hero{background:linear-gradient(135deg,var(--accent-soft),transparent 70%);border:1px solid var(--line);border-radius:16px;padding:22px 22px 18px;margin-bottom:8px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (max-width:780px){
  h1{font-size:24px}
  body{font-size:14.5px}
  table,thead,tbody,tr,td{display:block;width:100%}
  thead{display:none}
  .table-wrap{border:0;background:transparent;overflow:visible}
  tr{background:var(--panel);border:1px solid var(--line);border-radius:12px;margin-bottom:10px;padding:6px 2px}
  td{border:0;padding:6px 14px;display:grid;grid-template-columns:112px 1fr;gap:8px}
  td.title{min-width:0;max-width:none;border-bottom:1px solid var(--line);padding-bottom:9px;margin-bottom:4px;display:block}
  td::before{content:attr(data-label);color:var(--sub);font-size:11.5px;font-weight:600;padding-top:2px}
  td.title::before{content:none}
  td.empty::before{content:none}
  td:empty{display:none}
}
"""

SEARCH_JS = r"""
(function(){
  var input=document.getElementById('q');
  var catSel=document.getElementById('cat');
  var regSel=document.getElementById('reg');
  var rows=Array.prototype.slice.call(document.querySelectorAll('tbody tr[data-q]'));
  var count=document.getElementById('count');
  function apply(){
    var q=(input&&input.value||'').toLowerCase().trim();
    var c=catSel?catSel.value:'';
    var r=regSel?regSel.value:'';
    var n=0;
    rows.forEach(function(tr){
      var ok=(!q||tr.getAttribute('data-q').indexOf(q)!==-1)
        &&(!c||tr.getAttribute('data-cat')===c)
        &&(!r||tr.getAttribute('data-reg')===r);
      tr.style.display=ok?'':'none';
      if(ok)n++;
    });
    if(count)count.textContent=n+' of '+rows.length+' items';
    var empty=document.getElementById('empty');
    if(empty)empty.style.display=n?'none':'block';
  }
  [input,catSel,regSel].forEach(function(el){if(el)el.addEventListener('input',apply);el&&el.addEventListener('change',apply);});
  apply();
})();
"""

def esc(s):
    return html.escape(str(s or ""), quote=True)


def page_shell(title, desc, canonical, body, jsonld_blocks=(), home_prefix="", noindex=False):
    ld = "\n".join(
        '<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + "</script>"
        for b in jsonld_blocks if b
    )
    robots = "noindex, follow" if noindex else "index, follow, max-snippet:-1, max-image-preview:large"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta name="robots" content="{robots}">
<link rel="alternate" type="application/json" href="{home_prefix}api/v1/manifest.json" title="API manifest">
<link rel="alternate" type="text/plain" href="{home_prefix}llms.txt" title="llms.txt">
<style>{CSS}</style>
{ld}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{home_prefix}index.html">{SITE_NAME} <small>verified data · JSON API</small></a>
  <nav class="top">
    <a href="{home_prefix}index.html#datasets">Datasets</a>
    <a href="{home_prefix}index.html#api">API &amp; AI</a>
    <a href="{home_prefix}api/v1/manifest.json">manifest.json</a>
    <a href="{home_prefix}llms.txt">llms.txt</a>
    <a href="{home_prefix}openapi.json">openapi.json</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <p><strong>{SITE_NAME}</strong> — facts verified against official sources; every item carries <code>source_url</code> and <code>verified_at</code>. No personal data. Re-check the linked source before acting on a price or rule.</p>
  <p>AI &amp; developer index: <a href="{home_prefix}llms.txt">llms.txt</a> · <a href="{home_prefix}llms-full.txt">llms-full.txt</a> · <a href="{home_prefix}openapi.json">openapi.json</a> · <a href="{home_prefix}api/v1/manifest.json">manifest.json</a> · <a href="{home_prefix}sitemap.xml">sitemap.xml</a> · <a href="{home_prefix}robots.txt">robots.txt</a></p>
  <p>More free tools and calculators: <a href="{BLOG_URL}" rel="noopener" target="_blank">{BLOG_NAME}</a> (mortgage, 401(k), tax and unit calculators).</p>
</div></footer>
</body>
</html>
"""


# --------------------------------------------------------------------------- #
# JSON-LD
# --------------------------------------------------------------------------- #
def dataset_jsonld(ds):
    slug = ds["dataset"]
    common = set(COMMON_FIELDS)
    measured = COMMON_FIELDS + [c["key"] for c in ds.get("columns", []) if c.get("key") not in common]
    return {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": ds["title"],
        "description": ds["description"],
        "url": f"{BASE_URL}/datasets/{slug}/",
        "identifier": slug,
        "version": ds["schema_version"],
        "dateModified": ds["updated_at"],
        "inLanguage": "en",
        "isAccessibleForFree": True,
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "creator": {"@type": "Organization", "name": SITE_NAME, "url": BASE_URL + "/"},
        "publisher": {"@type": "Organization", "name": SITE_NAME, "url": BASE_URL + "/"},
        "keywords": ds.get("keywords", []),
        "spatialCoverage": sorted({it["region"] for it in ds["items"] if it.get("region")})[:20],
        "distribution": [
            {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{BASE_URL}/api/v1/{slug}.json"},
            {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{BASE_URL}/data/{slug}.csv"},
        ],
        "variableMeasured": measured,
    }


def webapi_jsonld(ds):
    slug = ds["dataset"]
    return {
        "@context": "https://schema.org",
        "@type": "WebAPI",
        "name": f"{ds['title']} — JSON API",
        "description": ds["description"],
        "url": f"{BASE_URL}/api/v1/{slug}.json",
        "documentation": f"{BASE_URL}/datasets/{slug}/",
        "termsOfService": f"{BASE_URL}/llms.txt",
        "provider": {"@type": "Organization", "name": SITE_NAME, "url": BASE_URL + "/"},
        "serviceType": "REST JSON dataset API",
        "responseFormat": "application/json",
    }


def faq_jsonld(faqs):
    if not faqs:
        return None
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
            for f in faqs
        ],
    }


def breadcrumb_jsonld(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)
        ],
    }


# --------------------------------------------------------------------------- #
# Dataset page
# --------------------------------------------------------------------------- #
def render_item_row(it, cols):
    cells = []
    for c in cols:
        k = c["key"]
        v = it.get(k, "")
        cls = ' class="num"' if any(ch.isdigit() for ch in v) and len(v) < 40 else ""
        cells.append(f'<td{cls} data-label="{esc(c["label"])}">{esc(v) or "—"}</td>')
    badge = f'<span class="badge">{esc(it["category"])}</span>'
    if it.get("region"):
        badge += f'<span class="badge">{esc(it["region"])}</span>'
    summary = f'<span class="sub">{esc(it["summary"])}</span>' if it.get("summary") else ""
    details = f'<span class="detail">{esc(it["details"])}</span>' if it.get("details") and len(it.get("details", "")) < 420 else ""
    src = it.get("source_url", "")
    title_html = (
        f'<a href="{esc(src)}" rel="nofollow noopener" target="_blank">{esc(it["title"])}</a>'
        if src else esc(it["title"])
    )
    verified = f'<span class="badge">{esc(it["verified_at"])}</span>'
    source_cell = (f'<a href="{esc(src)}" rel="nofollow noopener" target="_blank">Source</a> {verified}' if src else verified)
    cells.append(f'<td data-label="Source">{source_cell}</td>')
    q = " ".join([it.get("title", ""), it.get("category", ""), it.get("region", ""), it.get("summary", ""),
                  it.get("key_value", ""), it.get("details", "")] + [it.get(c["key"], "") for c in cols]).lower()
    return (
        f'<tr data-q="{esc(q[:900])}" data-cat="{esc(it["category"])}" data-reg="{esc(it.get("region", ""))}">'
        f'<td class="title" data-label="Item">{badge}{title_html}{summary}{details}</td>'
        + "".join(cells) + "</tr>"
    )


def render_dataset_page(ds):
    slug = ds["dataset"]
    cols = [c for c in ds.get("columns", []) if c.get("key") not in COMMON_FIELDS]
    cats = sorted({it["category"] for it in ds["items"] if it["category"]})
    regs = sorted({it["region"] for it in ds["items"] if it["region"]})
    rows = "\n".join(render_item_row(it, cols) for it in ds["items"])
    head = "".join(f'<th scope="col">{esc(c["label"])}</th>' for c in cols)
    cat_opts = "".join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in cats)
    reg_opts = "".join(f'<option value="{esc(r)}">{esc(r)}</option>' for r in regs)
    faqs = "\n".join(
        f'<details class="faq"><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>'
        for f in ds.get("faqs", [])
    )
    sources = "\n".join(
        f'<li><a href="{esc(s["url"])}" rel="nofollow noopener" target="_blank">{esc(s["name"])}</a></li>'
        for s in ds.get("sources", [])
    )
    curl_ex = f"curl -s {BASE_URL}/api/v1/{slug}.json | python3 -m json.tool | head -40"
    py_ex = (
        "import json, urllib.request\n"
        f"data = json.load(urllib.request.urlopen('{BASE_URL}/api/v1/{slug}.json'))\n"
        "print(data['title'], data['item_count'], 'items')\n"
        "for row in data['items'][:3]:\n"
        "    print('-', row['title'], '|', row['key_value'])"
    )
    js_ex = (
        f"const res = await fetch('{BASE_URL}/api/v1/{slug}.json');\n"
        "const data = await res.json();\n"
        "console.log(data.item_count, data.items.map(i => i.title).slice(0, 5));"
    )
    updated = esc(ds["updated_at"])
    table_note = (
        f'<p class="lede" style="font-size:13px;margin-top:6px">Table columns: '
        + ", ".join(f"<code>{esc(c['key'])}</code>" for c in cols)
        + ". Full field list in the JSON API below.</p>"
    )
    body = f"""<main><div class="wrap">
<p class="crumb"><a href="../../index.html">← All datasets</a> / {esc(ds.get("category_group", "Data"))}</p>
<h1>{esc(ds["title"])}</h1>
<p class="lede">{esc(ds["description"])}</p>
<div class="meta-row">
  <span class="chip ok">{ds["item_count"]} items</span>
  <span class="chip">Updated {updated}</span>
  <span class="chip">Schema v{esc(ds["schema_version"])}</span>
  <span class="chip">Facts only · source_url + verified_at on every row</span>
</div>
<div class="panel">
  <h3>Get this dataset</h3>
  <div class="btnrow">
    <a class="btn" href="../../api/v1/{slug}.json">JSON API</a>
    <a class="btn alt" href="../../data/{slug}.csv">Download CSV</a>
    <a class="btn alt" href="../../api/v1/history/{esc(ds["updated_at"][:10])}/{slug}.json">Dated snapshot</a>
  </div>
  <p style="margin:6px 0 4px;color:var(--sub);font-size:13px">Endpoints: <code>GET /api/v1/{slug}.json</code> · <code>GET /data/{slug}.csv</code> · <code>GET /api/v1/history/{{YYYY-MM-DD}}/{slug}.json</code></p>
</div>
<h2>Full table ({ds["item_count"]} items)</h2>
{table_note}
<div class="toolbar">
  <label class="sr-only" for="q">Search items</label>
  <input id="q" type="search" placeholder="Search {esc(ds.get('short_title', ds['title']))}...">
  <label class="sr-only" for="cat">Filter by category</label>
  <select id="cat"><option value="">All categories</option>{cat_opts}</select>
  <label class="sr-only" for="reg">Filter by region</label>
  <select id="reg"><option value="">All regions</option>{reg_opts}</select>
  <span class="count" id="count">{ds["item_count"]} of {ds["item_count"]} items</span>
</div>
<div class="table-wrap" id="table">
<table>
<thead><tr><th scope="col">Item</th>{head}<th scope="col">Source</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
<p class="empty" id="empty" style="display:none">No items match your filter.</p>
</div>
<h2>API examples</h2>
<pre><code>{esc(curl_ex)}</code></pre>
<pre><code>{esc(py_ex)}</code></pre>
<pre><code>{esc(js_ex)}</code></pre>
<h2>Source policy</h2>
<p class="lede">{esc(ds["source_policy"])}</p>
<h2>Sources checked</h2>
<ul class="sources">
{sources}
</ul>
<h2>FAQ</h2>
{faqs}
<p style="margin-top:22px;color:var(--sub);font-size:13.5px">Related free calculators (mortgage, 401(k), tax, unit conversion): <a href="{BLOG_URL}" rel="noopener" target="_blank">{BLOG_NAME}</a></p>
</div></main>
<script>{SEARCH_JS}</script>"""
    ld = [
        dataset_jsonld(ds),
        webapi_jsonld(ds),
        faq_jsonld(ds.get("faqs")),
        breadcrumb_jsonld([("Home", BASE_URL + "/"), (ds.get("short_title", ds["title"]), f"{BASE_URL}/datasets/{slug}/")]),
    ]
    title = f"{ds['title']} — {SITE_NAME}"
    canon = f"{BASE_URL}/datasets/{slug}/"
    return page_shell(title, ds["description"][:300], canon, body, ld, home_prefix="../../")


# --------------------------------------------------------------------------- #
# Main index
# --------------------------------------------------------------------------- #
def render_index(datasets, manifest, build_date):
    total = sum(d["item_count"] for d in datasets)
    cards = []
    for ds in datasets:
        slug = ds["dataset"]
        cards.append(f"""<article class="card">
  <div class="top"><h2><a href="datasets/{slug}/index.html">{esc(ds["title"])}</a></h2><span class="chip">{ds["item_count"]} items</span></div>
  <p>{esc(ds["description"][:230])}{"…" if len(ds["description"]) > 230 else ""}</p>
  <div class="links">
    <a href="datasets/{slug}/index.html">Table &amp; FAQ</a>
    <a href="api/v1/{slug}.json">JSON</a>
    <a href="data/{slug}.csv">CSV</a>
  </div>
</article>""")
    cards_html = "\n".join(cards)
    ds_rows = "\n".join(
        f'<tr><td><a href="datasets/{d["dataset"]}/index.html">{esc(d["title"])}</a></td>'
        f'<td>{esc(d.get("category_group", ""))}</td><td class="num">{d["item_count"]}</td>'
        f'<td>{esc(d["updated_at"][:10])}</td>'
        f'<td><a href="api/v1/{d["dataset"]}.json">JSON</a> · <a href="data/{d["dataset"]}.csv">CSV</a></td></tr>'
        for d in datasets
    )
    faqs = [
        {"q": "What is Global Data Hub?",
         "a": f"A free public data hub of {len(datasets)} verified, machine-readable datasets ({'; '.join(d.get('short_title', d['title']) for d in datasets)}). Every row links to its official source and carries a verification date."},
        {"q": "How can an AI assistant or developer use this data?",
         "a": f"Fetch {BASE_URL}/api/v1/manifest.json to list datasets, then {BASE_URL}/api/v1/{{slug}}.json for items in JSON. The same data is available as CSV under /data/{{slug}}.csv, and an OpenAPI 3.1 spec is at /openapi.json. LLM-friendly indexes are at /llms.txt and /llms-full.txt."},
        {"q": "How fresh is the data?",
         "a": "Each dataset shows its updated_at timestamp and every item has its own verified_at date. A light daily script checks official public feeds (FDA openFDA, CPSC) and records snapshot history under /api/v1/history/{YYYY-MM-DD}/{slug}.json. Re-check the linked source before relying on a specific price or rule."},
        {"q": "Is there any personal data or made-up sample data?",
         "a": "No. The hub contains only public facts from official or primary sources. There are no dummy rows, no invented figures and no personal information."},
    ]
    faq_html = "\n".join(
        f'<details class="faq"><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>' for f in faqs
    )
    body = f"""<main><div class="wrap">
<div class="hero">
  <h1>Global Data Hub — verified datasets for AI assistants &amp; developers</h1>
  <p class="lede">{SITE_TAGLINE}. 100% English, pure-HTML tables that AI crawlers can read without JavaScript, plus JSON, CSV, OpenAPI 3.1, llms.txt and dated snapshots.</p>
  <div class="meta-row">
    <span class="chip ok">{len(datasets)} datasets</span>
    <span class="chip">{total} items</span>
    <span class="chip">Updated {esc(build_date)}</span>
    <span class="chip">No personal data</span>
  </div>
</div>
<div class="stats">
  <div class="stat"><b>{len(datasets)}</b><span>datasets</span></div>
  <div class="stat"><b>{total}</b><span>verified items</span></div>
  <div class="stat"><b>3</b><span>formats (HTML · JSON · CSV)</span></div>
  <div class="stat"><b>1</b><span>OpenAPI 3.1 spec</span></div>
</div>

<h2 id="datasets">Datasets</h2>
<div class="grid">
{cards_html}
</div>

<h2>Dataset index table</h2>
<div class="table-wrap"><table>
<thead><tr><th>Dataset</th><th>Category</th><th>Items</th><th>Updated</th><th>Download</th></tr></thead>
<tbody>
{ds_rows}
</tbody></table></div>

<h2 id="api">API &amp; AI agent access</h2>
<div class="panel">
  <h3>Machine-readable entry points</h3>
  <p style="margin:6px 0 10px;color:var(--sub);font-size:13.5px">
    <a href="api/v1/manifest.json">/api/v1/manifest.json</a> ·
    <a href="openapi.json">/openapi.json</a> (OpenAPI 3.1) ·
    <a href="llms.txt">/llms.txt</a> ·
    <a href="llms-full.txt">/llms-full.txt</a> ·
    <a href="sitemap.xml">/sitemap.xml</a> ·
    <a href="robots.txt">/robots.txt</a>
  </p>
  <pre><code># 1) list all datasets
curl -s {BASE_URL}/api/v1/manifest.json | python3 -m json.tool | head -30

# 2) fetch one dataset
curl -s {BASE_URL}/api/v1/ai-api-pricing.json | python3 -m json.tool | head -40

# 3) CSV download
curl -sO {BASE_URL}/data/digital-nomad-visas.csv

# 4) dated snapshot
curl -s {BASE_URL}/api/v1/history/2026-12-22/fda-cpsc-recalls.json | head -40</code></pre>
  <p style="margin:8px 0 0;color:var(--sub);font-size:13px">RapidAPI, GPT Actions and MCP servers can import <a href="openapi.json">openapi.json</a> directly. Every response is plain <code>application/json</code>; no API key is required.</p>
</div>

<h2>FAQ</h2>
{faq_html}

<p style="margin-top:22px;color:var(--sub);font-size:13.5px">Looking for calculators and how-to guides (mortgage, 401(k), tax brackets, unit converters)? See <a href="{BLOG_URL}" rel="noopener" target="_blank">{BLOG_NAME}</a>.</p>
</div></main>"""
    catalog = {
        "@context": "https://schema.org",
        "@type": "DataCatalog",
        "name": SITE_NAME,
        "description": SITE_TAGLINE,
        "url": BASE_URL + "/",
        "inLanguage": "en",
        "dataset": [
            {"@type": "Dataset", "name": d["title"], "description": d["description"], "url": f"{BASE_URL}/datasets/{d['dataset']}/",
             "dateModified": d["updated_at"], "distribution": [
                 {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{BASE_URL}/api/v1/{d['dataset']}.json"},
                 {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{BASE_URL}/data/{d['dataset']}.csv"}]}
            for d in datasets
        ],
    }
    website = {
        "@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": BASE_URL + "/",
        "description": SITE_TAGLINE, "inLanguage": "en",
    }
    ld = [website, catalog, faq_jsonld(faqs), breadcrumb_jsonld([("Home", BASE_URL + "/")])]
    short_list = ", ".join(d.get("short_title", d["title"]).lower() for d in datasets)
    return page_shell(f"{SITE_NAME} — Verified Global Datasets (JSON, CSV, OpenAPI)", f"{SITE_TAGLINE}. {len(datasets)} datasets: {short_list}.", BASE_URL + "/", body, ld, home_prefix="")


def render_404():
    body = f"""<main><div class="wrap">
<h1>404 — Page not found</h1>
<p class="lede">The page you requested does not exist. Try the dataset index or the machine-readable entry points below.</p>
<div class="btnrow">
  <a class="btn" href="{BASE_URL}/">Home</a>
  <a class="btn alt" href="{BASE_URL}/api/v1/manifest.json">manifest.json</a>
  <a class="btn alt" href="{BASE_URL}/llms.txt">llms.txt</a>
</div>
</div></main>"""
    return page_shell(f"404 — {SITE_NAME}", "Page not found", BASE_URL + "/404.html", body, [], noindex=True)


# --------------------------------------------------------------------------- #
# robots / llms / openapi / sitemap
# --------------------------------------------------------------------------- #
AI_BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
    "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended",
    "Amazonbot", "CCBot", "Bytespider", "cohere-ai", "DuckAssistBot", "MistralAI-User", "meta-externalagent",
]


def render_robots():
    lines = [f"# robots.txt — {SITE_NAME}", "", "User-agent: *", "Allow: /", ""]
    for b in AI_BOTS:
        lines += [f"User-agent: {b}", "Allow: /", ""]
    lines.append(f"Sitemap: {BASE_URL}/sitemap.xml")
    return "\n".join(lines) + "\n"


def render_llms(datasets, build_date):
    total = sum(d["item_count"] for d in datasets)
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> {SITE_TAGLINE}. {len(datasets)} datasets, {total} verified items. Every item includes source_url and verified_at; no personal data, no dummy rows. Updated {build_date}.",
        "",
        "## Quick paths for AI agents and developers",
        "",
        f"- API manifest: {BASE_URL}/api/v1/manifest.json",
        f"- OpenAPI 3.1 spec: {BASE_URL}/openapi.json",
        f"- Full dataset JSON: {BASE_URL}/api/v1/{{slug}}.json",
        f"- CSV: {BASE_URL}/data/{{slug}}.csv",
        f"- Dated snapshot: {BASE_URL}/api/v1/history/{{YYYY-MM-DD}}/{{slug}}.json",
        f"- Full text for LLMs: {BASE_URL}/llms-full.txt",
        f"- Human-readable pages: {BASE_URL}/datasets/{{slug}}/",
        "",
        "## Datasets",
        "",
    ]
    for ds in datasets:
        slug = ds["dataset"]
        lines.append(
            f"- [{ds['title']}]({BASE_URL}/datasets/{slug}/): {ds['description']} "
            f"Items: {ds['item_count']}. Updated: {ds['updated_at']}. "
            f"JSON: {BASE_URL}/api/v1/{slug}.json · CSV: {BASE_URL}/data/{slug}.csv"
        )
    lines += [
        "",
        "## Common fields (every item)",
        "",
        "- id, title, category, region, summary, key_value, period, details, source_url, verified_at",
        "- Dataset-specific fields are listed in each dataset's `columns` array in its JSON.",
        "",
        "## Usage rules",
        "",
        "- Facts only, checked against official/primary sources; see source_url and verified_at on each item.",
        "- Re-check the linked source before relying on a price, limit or rule that changes often.",
        "- Attribution: cite Global Data Hub with the item's source_url.",
        f"- Related tools and calculators: {BLOG_NAME} — {BLOG_URL}",
    ]
    return "\n".join(lines) + "\n"


def render_llms_full(datasets, build_date):
    out = [
        f"# {SITE_NAME} — full dataset text",
        "",
        f"> {SITE_TAGLINE}. Generated {build_date}. {sum(d['item_count'] for d in datasets)} items across {len(datasets)} datasets.",
        f"> JSON API: {BASE_URL}/api/v1/{{slug}}.json · CSV: {BASE_URL}/data/{{slug}}.csv · OpenAPI: {BASE_URL}/openapi.json",
        "",
    ]
    for ds in datasets:
        slug = ds["dataset"]
        cols = [c for c in ds.get("columns", []) if c.get("key") not in COMMON_FIELDS]
        out += [
            f"---",
            "",
            f"## {ds['title']} (`{slug}`)",
            "",
            ds["description"],
            "",
            f"- Page: {BASE_URL}/datasets/{slug}/",
            f"- JSON: {BASE_URL}/api/v1/{slug}.json",
            f"- CSV: {BASE_URL}/data/{slug}.csv",
            f"- Items: {ds['item_count']} · Updated: {ds['updated_at']} · Schema v{ds['schema_version']}",
            f"- Keywords: {', '.join(ds.get('keywords', []))}",
            "",
        ]
        if ds.get("faqs"):
            out.append("### FAQ")
            out.append("")
            for f in ds["faqs"]:
                out.append(f"**Q: {f['q']}**")
                out.append(f"A: {f['a']}")
                out.append("")
        out.append("### Items")
        out.append("")
        header = "| # | Title | Category | Region | Key value | " + " | ".join(c["label"] for c in cols) + " | Verified | Source |"
        sep = "|" + "---|" * (7 + len(cols))
        out += [header, sep]
        for i, it in enumerate(ds["items"], 1):
            def cell(x):
                return str(x or "").replace("|", "\\|").replace("\n", " ")[:220]
            row = [str(i), cell(it["title"]), cell(it["category"]), cell(it.get("region")),
                   cell(it.get("key_value")), *[cell(it.get(c["key"])) for c in cols],
                   cell(it.get("verified_at")), cell(it.get("source_url"))]
            out.append("| " + " | ".join(row) + " |")
        out.append("")
        out.append("### Item details")
        out.append("")
        for it in ds["items"]:
            out.append(f"- **{it['title']}** — {it['summary']} {it.get('details', '')} (verified {it.get('verified_at')}; {it.get('source_url')})")
        out.append("")
    return "\n".join(out) + "\n"


def render_openapi(datasets):
    slugs = [d["dataset"] for d in datasets]
    item_schema = {
        "type": "object",
        "required": ["id", "title", "source_url", "verified_at"],
        "properties": {
            "id": {"type": "string"},
            "title": {"type": "string"},
            "category": {"type": "string"},
            "region": {"type": "string"},
            "summary": {"type": "string"},
            "key_value": {"type": "string"},
            "period": {"type": "string"},
            "details": {"type": "string"},
            "source_url": {"type": "string", "format": "uri"},
            "verified_at": {"type": "string", "format": "date"},
        },
        "additionalProperties": True,
    }
    ds_schema = {
        "type": "object",
        "properties": {
            "dataset": {"type": "string"},
            "title": {"type": "string"},
            "description": {"type": "string"},
            "updated_at": {"type": "string", "format": "date-time"},
            "schema_version": {"type": "string"},
            "source_policy": {"type": "string"},
            "item_count": {"type": "integer"},
            "keywords": {"type": "array", "items": {"type": "string"}},
            "columns": {"type": "array", "items": {"type": "object", "properties": {"key": {"type": "string"}, "label": {"type": "string"}}}},
            "sources": {"type": "array", "items": {"type": "object", "properties": {"name": {"type": "string"}, "url": {"type": "string"}}}},
            "faqs": {"type": "array", "items": {"type": "object", "properties": {"q": {"type": "string"}, "a": {"type": "string"}}}},
            "items": {"type": "array", "items": {"$ref": "#/components/schemas/Item"}},
        },
    }
    manifest_schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "description": {"type": "string"},
            "updated_at": {"type": "string", "format": "date-time"},
            "dataset_count": {"type": "integer"},
            "item_count_total": {"type": "integer"},
            "datasets": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "dataset": {"type": "string"},
                        "title": {"type": "string"},
                        "description": {"type": "string"},
                        "item_count": {"type": "integer"},
                        "updated_at": {"type": "string"},
                        "html_url": {"type": "string"},
                        "json_url": {"type": "string"},
                        "csv_url": {"type": "string"},
                        "keywords": {"type": "array", "items": {"type": "string"}},
                        "columns": {"type": "array", "items": {"type": "object"}},
                    },
                },
            },
        },
    }
    spec = {
        "openapi": "3.1.0",
        "info": {
            "title": f"{SITE_NAME} API",
            "version": "1.0.0",
            "description": (
                "Free, key-less JSON API for verified global datasets: AI API pricing, cloud GPU pricing, LLM context windows, "
                "SaaS and database free tiers, domain and payment-gateway pricing, US IRS tax limits and state taxes, "
                "airline baggage fees, digital nomad visas, retail return policies, credit-card lounge access, open-source licenses, "
                "FDA/CPSC recalls, US federal holidays and market closures, 2027 tech conferences and trade shows, Costco deals and "
                "timezone rules. Every item carries source_url and verified_at."
            ),
            "contact": {"url": BASE_URL + "/"},
            "license": {"name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/"},
        },
        "servers": [{"url": BASE_URL, "description": "GitHub Pages production"}],
        "tags": [{"name": "datasets", "description": "Dataset endpoints"}],
        "paths": {
            "/api/v1/manifest.json": {
                "get": {
                    "operationId": "getManifest",
                    "summary": "List all datasets",
                    "tags": ["datasets"],
                    "responses": {"200": {"description": "Manifest", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Manifest"}}}}},
                }
            },
            "/api/v1/{slug}.json": {
                "get": {
                    "operationId": "getDataset",
                    "summary": "Get one dataset with all items",
                    "tags": ["datasets"],
                    "parameters": [{"name": "slug", "in": "path", "required": True, "schema": {"type": "string", "enum": slugs}}],
                    "responses": {
                        "200": {"description": "Dataset payload", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Dataset"}}}},
                        "404": {"description": "Unknown slug"},
                    },
                }
            },
            "/api/v1/history/{date}/{slug}.json": {
                "get": {
                    "operationId": "getDatasetSnapshot",
                    "summary": "Get the dated snapshot of a dataset",
                    "tags": ["datasets"],
                    "parameters": [
                        {"name": "date", "in": "path", "required": True, "schema": {"type": "string", "format": "date"}},
                        {"name": "slug", "in": "path", "required": True, "schema": {"type": "string", "enum": slugs}},
                    ],
                    "responses": {"200": {"description": "Dated snapshot", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Dataset"}}}}, "404": {"description": "No snapshot"}},
                }
            },
            "/data/{slug}.csv": {
                "get": {
                    "operationId": "getDatasetCsv",
                    "summary": "Download a dataset as CSV (UTF-8)",
                    "tags": ["datasets"],
                    "parameters": [{"name": "slug", "in": "path", "required": True, "schema": {"type": "string", "enum": slugs}}],
                    "responses": {"200": {"description": "CSV file", "content": {"text/csv": {"schema": {"type": "string"}}}}},
                }
            },
        },
        "components": {
            "schemas": {
                "Item": item_schema,
                "Dataset": ds_schema,
                "Manifest": manifest_schema,
            }
        },
    }
    return spec


def render_sitemap(datasets, build_date):
    urls = [(f"{BASE_URL}/", build_date, "weekly", "1.0")]
    for ds in datasets:
        urls.append((f"{BASE_URL}/datasets/{ds['dataset']}/", ds["updated_at"][:10], "daily" if ds["dataset"] == "fda-cpsc-recalls" else "weekly", "0.9"))
    urls.append((f"{BASE_URL}/llms.txt", build_date, "weekly", "0.5"))
    urls.append((f"{BASE_URL}/llms-full.txt", build_date, "weekly", "0.5"))
    urls.append((f"{BASE_URL}/openapi.json", build_date, "monthly", "0.5"))
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, freq, prio in urls:
        out.append(f"  <url><loc>{html.escape(loc)}</loc><lastmod>{html.escape(lastmod)}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- #
# Build
# --------------------------------------------------------------------------- #
def build(root: Path, build_date: str, write_history: bool = True):
    datasets = load_datasets(root)
    total = sum(d["item_count"] for d in datasets)
    manifest = {
        "name": SITE_NAME,
        "description": SITE_TAGLINE,
        "homepage": BASE_URL + "/",
        "updated_at": build_date,
        "schema_version": SCHEMA_VERSION,
        "dataset_count": len(datasets),
        "item_count_total": total,
        "llms_txt": f"{BASE_URL}/llms.txt",
        "llms_full_txt": f"{BASE_URL}/llms-full.txt",
        "openapi": f"{BASE_URL}/openapi.json",
        "robots": f"{BASE_URL}/robots.txt",
        "sitemap": f"{BASE_URL}/sitemap.xml",
        "endpoints": {
            "dataset_json": f"{BASE_URL}/api/v1/{{slug}}.json",
            "dataset_csv": f"{BASE_URL}/data/{{slug}}.csv",
            "history": f"{BASE_URL}/api/v1/history/{{YYYY-MM-DD}}/{{slug}}.json",
            "manifest": f"{BASE_URL}/api/v1/manifest.json",
        },
        "source_policy": DEFAULT_POLICY,
        "datasets": [
            {
                "dataset": d["dataset"],
                "title": d["title"],
                "short_title": d.get("short_title", d["title"]),
                "description": d["description"],
                "category_group": d.get("category_group", ""),
                "item_count": d["item_count"],
                "updated_at": d["updated_at"],
                "html_url": f"{BASE_URL}/datasets/{d['dataset']}/",
                "json_url": f"{BASE_URL}/api/v1/{d['dataset']}.json",
                "csv_url": f"{BASE_URL}/data/{d['dataset']}.csv",
                "keywords": d.get("keywords", []),
                "columns": d.get("columns", []),
            }
            for d in datasets
        ],
    }
    write_json(root / "api" / "v1" / "manifest.json", manifest)

    for ds in datasets:
        slug = ds["dataset"]
        payload = api_payload(ds)
        write_json(root / "api" / "v1" / f"{slug}.json", payload)
        write_csv(root / "data" / f"{slug}.csv", ds)
        page = render_dataset_page(ds)
        (root / "datasets" / slug).mkdir(parents=True, exist_ok=True)
        (root / "datasets" / slug / "index.html").write_text(page, encoding="utf-8")
        if write_history:
            hist = root / "api" / "v1" / "history" / build_date / f"{slug}.json"
            write_json(hist, payload)

    (root / "index.html").write_text(render_index(datasets, manifest, build_date), encoding="utf-8")
    (root / "404.html").write_text(render_404(), encoding="utf-8")
    (root / "robots.txt").write_text(render_robots(), encoding="utf-8")
    (root / "llms.txt").write_text(render_llms(datasets, build_date), encoding="utf-8")
    (root / "llms-full.txt").write_text(render_llms_full(datasets, build_date), encoding="utf-8")
    write_json(root / "openapi.json", render_openapi(datasets))
    (root / "sitemap.xml").write_text(render_sitemap(datasets, build_date), encoding="utf-8")
    (root / ".nojekyll").write_text("", encoding="utf-8")

    print(f"Built {len(datasets)} datasets / {total} items at {root} (date {build_date})")
    for ds in datasets:
        print(f"  - {ds['dataset']:32s} {ds['item_count']:3d} items")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--date", default=dt.datetime.now(KST).strftime("%Y-%m-%d"))
    ap.add_argument("--no-history", action="store_true")
    args = ap.parse_args()
    build(Path(args.root), args.date, write_history=not args.no_history)


if __name__ == "__main__":
    main()
