#!/usr/bin/env python3
"""Small shared helper for the 2026-12-22 seed scripts (stdlib only)."""
import json
import pathlib

V = "2026-12-22"
UPDATED = "2026-12-22T22:40:00+09:00"
OUTDIR = pathlib.Path(__file__).resolve().parent.parent / "datasets"
COMMON = ["id", "title", "category", "region", "summary", "key_value", "period", "details", "source_url", "verified_at"]


def write_dataset(slug, title, short_title, description, category_group, keywords, sources, faqs, columns, items, verified=None, updated_at=None):
    rows = []
    for it in items:
        row = {
            "id": it["id"],
            "title": it["title"],
            "category": it.get("category", ""),
            "region": it.get("region", "Global"),
            "summary": it.get("summary", ""),
            "key_value": it.get("key_value", ""),
            "period": it.get("period", "Checked 2026-12-22" if not verified else "Checked " + verified),
            "details": it.get("details", ""),
            "source_url": it.get("source_url", ""),
            "verified_at": it.get("verified_at", verified or V),
        }
        for c in columns:
            k = c[0] if isinstance(c, (tuple, list)) else c["key"]
            if k not in COMMON:
                row[k] = it.get(k, "")
        for k, v in it.items():
            if k not in row:
                row[k] = v
        rows.append(row)
    ds = {
        "dataset": slug,
        "title": title,
        "short_title": short_title,
        "description": description,
        "category_group": category_group,
        "updated_at": updated_at or UPDATED,
        "schema_version": "1.0",
        "keywords": keywords,
        "sources": [{"name": n, "url": u} for n, u in sources],
        "faqs": [{"q": q, "a": a} for q, a in faqs],
        "columns": [{"key": (c[0] if isinstance(c, (tuple, list)) else c["key"]), "label": (c[1] if isinstance(c, (tuple, list)) else c["label"])} for c in columns],
        "items": rows,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    out = OUTDIR / f"{slug}.json"
    out.write_text(json.dumps(ds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", out.name, len(rows), "items")
