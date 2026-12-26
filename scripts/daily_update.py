#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Credit-light daily updater for Global Data Hub (no browser, stdlib only).

What it does
  1. Fetches the official public recall feeds listed in config/sources.json
     (CPSC Rest Web Services API, openFDA food/drug/device) with plain urllib.
  2. Merges any recall number not already present into
     data/datasets/fda-cpsc-recalls.json and keeps the newest `max_feed_items`.
  3. Does a lightweight HTTP GET on a short list of watch pages and records an
     SHA-256 hash + HTTP status in data/state/watch_state.json. A changed hash is
     only reported (for a human/agent to review) — it never edits other datasets.
  4. Rebuilds the whole static site with scripts/build_site.py (all datasets under
     data/datasets/, currently 30) and verifies that every dataset has its API JSON,
     CSV, HTML page and manifest entry.
  5. git add / commit / push ONLY when something changed.

Usage:  python3 scripts/daily_update.py [--dry-run] [--no-push] [--date YYYY-MM-DD] [--skip-watch]
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

KST = dt.timezone(dt.timedelta(hours=9))
ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG_PATH = ROOT / "config" / "sources.json"
STATE_PATH = ROOT / "data" / "state" / "watch_state.json"
SEEN_PATH = ROOT / "data" / "state" / "seen_recalls.json"
RECALL_PATH = ROOT / "data" / "datasets" / "fda-cpsc-recalls.json"
UA = "Mozilla/5.0 (compatible; GlobalDataHubBot/1.0; +https://big-storage.github.io/global-data-hub/)"


def now_kst():
    return dt.datetime.now(KST).replace(microsecond=0)


def http_get(url: str, timeout: int = 25, accept: str = "application/json, text/html;q=0.9, */*;q=0.5"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def clean(s) -> str:
    return re.sub(r"\s+", " ", str(s or "")).strip()


def load_json(path: pathlib.Path, default):
    if path.exists():
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    return default


def save_json(path: pathlib.Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


# --------------------------------------------------------------------------- #
# Recall feed parsing
# --------------------------------------------------------------------------- #
def cpsc_item(r, today):
    num = clean(r.get("RecallNumber"))
    date = clean(r.get("RecallDate"))[:10]
    prods = r.get("Products") or []
    pname = clean(prods[0].get("Name")) if prods else clean(r.get("Title"))
    cat = clean(prods[0].get("Type")) if prods else ""
    hazard = "; ".join(clean(h.get("Name")) for h in (r.get("Hazards") or []) if h.get("Name"))
    remedy = " ".join(clean(x.get("Name")) for x in (r.get("Remedies") or []) if x.get("Name"))
    units = "; ".join(clean(p.get("NumberOfUnits")) for p in prods if p.get("NumberOfUnits"))
    injury = "; ".join(clean(x.get("Name")) for x in (r.get("Injuries") or []) if x.get("Name"))
    countries = ", ".join(clean(c.get("Country")) for c in (r.get("ManufacturerCountries") or []) if c.get("Country"))
    firm = clean(r.get("Title")).split(" Recalls")[0].split(" Expands")[0]
    return {
        "id": f"cpsc-{num}",
        "title": clean(r.get("Title"))[:200],
        "category": "CPSC",
        "region": "United States",
        "summary": hazard[:400] if hazard else clean(r.get("Description"))[:400],
        "key_value": f"Recall {num} · {date}",
        "period": date,
        "details": f"Product: {clean(r.get('Description'))[:500]}" + (f" | Units: {units}" if units else "") + (f" | Injuries: {injury}" if injury and injury != "None reported" else " | Injuries: None reported") + f" | Remedy: {remedy}"[:400],
        "source_url": clean(r.get("URL")),
        "verified_at": today,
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
    }


def fda_simple_item(r, kind, today):
    num = clean(r.get("recall_number"))
    raw_date = clean(r.get("report_date"))
    date = f"{raw_date[:4]}-{raw_date[4:6]}-{raw_date[6:8]}" if len(raw_date) == 8 else raw_date
    pd = clean(r.get("product_description"))
    label = {"food": "FDA · Food", "drug": "FDA · Drug"}[kind]
    ptype = {"food": "Food / dietary supplement", "drug": "Drug / pharmaceutical"}[kind]
    return {
        "id": f"fda-{kind}-{num}",
        "title": f"FDA {kind} recall {num} — {clean(r.get('recalling_firm'))}",
        "category": label,
        "region": clean(r.get("distribution_pattern"))[:120] or "United States",
        "summary": clean(r.get("reason_for_recall"))[:400],
        "key_value": f"{clean(r.get('classification'))} · {date}",
        "period": date,
        "details": f"Product: {pd[:420]} | Quantity: {clean(r.get('product_quantity')) or 'not stated'} | Status: {clean(r.get('status'))} | {clean(r.get('voluntary_mandated'))}",
        "source_url": f"https://api.fda.gov/{kind}/enforcement.json?search=recall_number:%22{num}%22",
        "verified_at": today,
        "source": "FDA",
        "recall_number": num,
        "recall_date": date,
        "product_name": pd[:220],
        "product_type": ptype,
        "company": clean(r.get("recalling_firm")),
        "hazard_reason": clean(r.get("reason_for_recall")),
        "remedy_status": clean(r.get("status")),
        "units": clean(r.get("product_quantity")),
        "classification": clean(r.get("classification")),
        "made_in": clean(r.get("distribution_pattern"))[:160],
    }


def fda_device_item(r, today):
    date = clean(r.get("event_date_initiated"))[:10]
    pd = clean(r.get("product_description"))
    rn = clean(r.get("recall_number") or r.get("event_id") or "")
    slug = re.sub(r"[^a-z0-9]+", "-", clean(r.get("recalling_firm")).lower())[:30].strip("-")
    return {
        "id": f"fda-device-{slug}-{date}",
        "title": f"FDA device recall — {clean(r.get('recalling_firm'))}",
        "category": "FDA · Device",
        "region": clean(r.get("distribution_pattern"))[:120] or "United States",
        "summary": clean(r.get("reason_for_recall"))[:400],
        "key_value": f"Initiated {date}",
        "period": date,
        "details": f"Device: {pd[:420]} | Quantity: {clean(r.get('product_quantity')) or 'not stated'} | Distribution: {clean(r.get('distribution_pattern'))[:200]}",
        "source_url": "https://api.fda.gov/device/recall.json?sort=event_date_initiated:desc&limit=100",
        "verified_at": today,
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
    }


def select_balanced(items, max_items):
    """Keep the newest items from every category (round-robin), then sort by date."""
    by_cat = {}
    for it in items:  # already sorted newest first
        by_cat.setdefault(it["category"], []).append(it)
    order = sorted(by_cat)
    idx = {c: 0 for c in order}
    out = []
    while len(out) < max_items:
        progressed = False
        for c in order:
            if idx[c] < len(by_cat[c]) and len(out) < max_items:
                out.append(by_cat[c][idx[c]])
                idx[c] += 1
                progressed = True
        if not progressed:
            break
    out.sort(key=lambda x: (x.get("recall_date") or ""), reverse=True)
    return out


def update_recalls(cfg, today, max_items, errors, write=True):
    feeds = cfg["feeds"]
    date_minus_30 = (dt.date.fromisoformat(today) - dt.timedelta(days=30)).isoformat()
    fresh = []
    try:
        st, raw = http_get(feeds["cpsc_recalls"].format(date_minus_30=date_minus_30))
        for r in json.loads(raw):
            fresh.append(cpsc_item(r, today))
    except Exception as e:  # noqa: BLE001
        errors.append(f"CPSC feed failed: {e}")
    for key, kind in (("fda_food", "food"), ("fda_drug", "drug")):
        try:
            st, raw = http_get(feeds[key])
            for r in json.loads(raw).get("results", []):
                fresh.append(fda_simple_item(r, kind, today))
        except Exception as e:  # noqa: BLE001
            errors.append(f"{key} feed failed: {e}")
    try:
        st, raw = http_get(feeds["fda_device"])
        for r in json.loads(raw).get("results", []):
            fresh.append(fda_device_item(r, today))
    except Exception as e:  # noqa: BLE001
        errors.append(f"fda_device feed failed: {e}")

    ds = load_json(RECALL_PATH, None)
    if ds is None:
        errors.append("recall dataset missing")
        return 0
    dataset_ids = {it["id"] for it in ds["items"]}
    fresh_ids = [it["id"] for it in fresh]
    seen_doc = load_json(SEEN_PATH, None)
    if seen_doc is None:
        # First run: remember every recall id currently in the feeds so the list does not
        # re-shuffle items that were intentionally trimmed by the 80-item cap.
        if write:
            save_json(SEEN_PATH, {"ids": sorted(dataset_ids | set(fresh_ids)), "updated_at": now_kst().isoformat()})
        return 0
    seen_ids = set(seen_doc.get("ids", [])) | dataset_ids
    added = [it for it in fresh if it["id"] not in seen_ids]
    new_seen = set(fresh_ids) - set(seen_doc.get("ids", []))
    # de-dupe within fresh
    seen = set()
    uniq = []
    for it in added:
        if it["id"] in seen:
            continue
        seen.add(it["id"])
        uniq.append(it)
    if new_seen and write:
        save_json(SEEN_PATH, {"ids": sorted(set(seen_doc.get("ids", [])) | new_seen | set(fresh_ids)), "updated_at": now_kst().isoformat()})
    if uniq:
        items = uniq + ds["items"]
        items.sort(key=lambda x: (x.get("recall_date") or ""), reverse=True)
        ds["items"] = select_balanced(items, max_items)
        ds["item_count"] = len(ds["items"])
        ds["updated_at"] = now_kst().isoformat()
        if write:
            save_json(RECALL_PATH, ds)
    return len(uniq)


def watch_pages(cfg, today, errors):
    state = load_json(STATE_PATH, {"pages": {}})
    pages = state.setdefault("pages", {})
    changed = []
    for wp in cfg.get("watch_pages", []):
        url = wp["url"]
        try:
            st, raw = http_get(url, accept="text/html, text/markdown, */*;q=0.5")
            h = hashlib.sha256(raw).hexdigest()
            prev = pages.get(url, {})
            if prev.get("sha256") and prev["sha256"] != h:
                changed.append({"url": url, "dataset": wp["dataset"], "previous": prev.get("checked_at")})
            pages[url] = {"dataset": wp["dataset"], "sha256": h, "status": st, "bytes": len(raw), "checked_at": now_kst().isoformat()}
        except Exception as e:  # noqa: BLE001
            pages[url] = {**pages.get(url, {}), "dataset": wp["dataset"], "status": None, "error": str(e)[:200], "checked_at": now_kst().isoformat()}
            errors.append(f"watch {wp['dataset']}: {e}")
    state["updated_at"] = now_kst().isoformat()
    save_json(STATE_PATH, state)
    return changed


def verify_build(errors):
    """Confirm the rebuild covered every dataset in data/datasets/*.json."""
    files = sorted((ROOT / "data" / "datasets").glob("*.json"))
    try:
        m = json.loads((ROOT / "api" / "v1" / "manifest.json").read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errors.append(f"manifest read failed: {e}")
        return {}
    slugs = [d["dataset"] for d in m.get("datasets", [])]
    if m.get("dataset_count") != len(files) or len(slugs) != len(files):
        errors.append(f"dataset count mismatch: manifest {m.get('dataset_count')} vs files {len(files)}")
    for slug in slugs:
        for rel in (f"api/v1/{slug}.json", f"data/{slug}.csv", f"datasets/{slug}/index.html"):
            if not (ROOT / rel).exists():
                errors.append(f"missing build artifact: {rel}")
    return {"datasets": m.get("dataset_count"), "items": m.get("item_count_total")}


def git(*args):
    return subprocess.run(["git", *args], cwd=str(ROOT), capture_output=True, text=True)


INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
SITE_BASE = "https://big-storage.github.io/global-data-hub"
SITE_HOST = "big-storage.github.io"
INDEXNOW_CORE_PATHS = [
    "", "llms.txt", "llms-full.txt", "openapi.json", "sitemap.xml", "robots.txt",
    "api/v1/manifest.json", ".well-known/ai-plugin.json", ".well-known/mcp.json",
]


def submit_indexnow(changed_slugs=()):
    """Submit changed URLs to IndexNow (Bing, ChatGPT Search, Copilot, etc.). Never raises.

    GitHub Pages project sites cannot host a file at the host root, so send keyLocation (= {SITE_BASE}/{key}.txt).
    """
    cfg_path = ROOT / "config" / "indexnow.json"
    if not cfg_path.exists():
        return {"status": "skipped", "reason": "config/indexnow.json missing"}
    try:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return {"status": "skipped", "reason": f"config error: {e}"}
    key = str(cfg.get("key", "")).strip()
    if cfg.get("enabled") is False or not re.fullmatch(r"[A-Za-z0-9-]{8,128}", key):
        return {"status": "skipped", "reason": "key missing/disabled"}
    key_location = str(cfg.get("key_location") or f"{SITE_BASE}/{key}.txt")
    paths = list(INDEXNOW_CORE_PATHS)
    for slug in changed_slugs:
        paths += [f"datasets/{slug}/", f"api/v1/{slug}.json", f"data/{slug}.csv"]
    urls = [f"{SITE_BASE}/{p}" for p in paths]
    payload = {"host": SITE_HOST, "key": key, "keyLocation": key_location, "urlList": urls}
    req = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": UA},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return {"submitted": len(urls), "status": r.status, "key_location": key_location}
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace")[:300]
        except Exception:  # noqa: BLE001
            body = ""
        return {"submitted": len(urls), "status": e.code, "error": body, "key_location": key_location}
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return {"submitted": len(urls), "status": "error", "error": str(e)[:200], "key_location": key_location}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="fetch and rebuild but do not commit/push")
    ap.add_argument("--no-push", action="store_true")
    ap.add_argument("--date", default=now_kst().strftime("%Y-%m-%d"))
    ap.add_argument("--skip-watch", action="store_true")
    ap.add_argument("--no-indexnow", action="store_true", help="skip the IndexNow submission")
    args = ap.parse_args()

    cfg = json.loads(CFG_PATH.read_text(encoding="utf-8"))
    errors = []
    added = update_recalls(cfg, args.date, int(cfg.get("max_feed_items", 80)), errors, write=not args.dry_run)
    changed = [] if args.skip_watch else watch_pages(cfg, args.date, errors)

    build = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_site.py"), "--date", args.date],
                           cwd=str(ROOT), capture_output=True, text=True)
    if build.returncode != 0:
        errors.append("build_site failed: " + (build.stderr or build.stdout)[-500:].strip())

    build_stats = verify_build(errors) if build.returncode == 0 else {}
    summary = {
        "date": args.date,
        "datasets": build_stats.get("datasets"),
        "items": build_stats.get("items"),
        "new_recalls": added,
        "watch_pages_changed": changed,
        "errors": errors,
    }
    print(json.dumps(summary, ensure_ascii=False))

    if args.dry_run or build.returncode != 0:
        return 0 if not errors else 1

    st = git("status", "--porcelain")
    if not st.stdout.strip():
        print("No changes to commit.")
        return 0
    git("add", "-A")
    msg = f"data: daily update {args.date} (+{added} recalls)"
    r = git("commit", "-m", msg)
    print(r.stdout.strip() or r.stderr.strip())
    if args.no_push:
        return 0
    p = git("push", "origin", "HEAD")
    if p.returncode != 0:
        print("push failed:", p.stderr.strip()[:400], file=sys.stderr)
        return 1
    print("pushed")
    if not args.no_indexnow:
        changed_slugs = ["fda-cpsc-recalls"] if added else []
        res = submit_indexnow(changed_slugs)
        print("indexnow:", json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
