#!/usr/bin/env python3
"""Seed: US Federal Holidays & NYSE/NASDAQ Market Closures 2026-2027 (verified 2026-12-22)."""
import json, datetime, pathlib

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST).replace(microsecond=0).isoformat()
V = "2026-12-22"
OUT = pathlib.Path(__file__).resolve().parent.parent / "datasets" / "us-market-federal-holidays.json"

OPM = "https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/"
NYSE = "https://www.nyse.com/markets/hours-calendars"

def item(**k):
    base = {
        "id": "", "title": "", "category": "", "region": "United States", "summary": "",
        "key_value": "", "period": "", "details": "",
        "source_url": "", "verified_at": V,
        "date": "", "holiday_or_event": "", "federal_offices": "", "nyse_nasdaq": "",
        "early_close": "",
    }
    base.update(k)
    return base

rows = [
    # date, holiday/event, federal, nyse, early_close, year
    ("2026-01-01", "New Year's Day", "Closed", "Closed", "", 2026),
    ("2026-01-19", "Martin Luther King Jr. Day", "Closed", "Closed", "", 2026),
    ("2026-02-16", "Washington's Birthday (Presidents' Day)", "Closed", "Closed", "", 2026),
    ("2026-04-03", "Good Friday", "Open (not a federal holiday)", "Closed", "", 2026),
    ("2026-05-25", "Memorial Day", "Closed", "Closed", "", 2026),
    ("2026-06-19", "Juneteenth National Independence Day", "Closed", "Closed", "", 2026),
    ("2026-07-03", "Independence Day (observed; July 4 falls on Saturday)", "Closed", "Closed", "", 2026),
    ("2026-09-07", "Labor Day", "Closed", "Closed", "", 2026),
    ("2026-10-12", "Columbus Day", "Closed", "Open", "", 2026),
    ("2026-11-11", "Veterans Day", "Closed", "Open", "", 2026),
    ("2026-11-26", "Thanksgiving Day", "Closed", "Closed", "", 2026),
    ("2026-11-27", "Day after Thanksgiving", "Open", "Early close", "1:00 p.m. ET (1:15 p.m. for eligible options)", 2026),
    ("2026-12-24", "Christmas Eve", "Open", "Early close", "1:00 p.m. ET (1:15 p.m. for eligible options)", 2026),
    ("2026-12-25", "Christmas Day", "Closed", "Closed", "", 2026),
    ("2027-01-01", "New Year's Day", "Closed", "Closed", "", 2027),
    ("2027-01-18", "Martin Luther King Jr. Day", "Closed", "Closed", "", 2027),
    ("2027-02-15", "Washington's Birthday (Presidents' Day)", "Closed", "Closed", "", 2027),
    ("2027-03-26", "Good Friday", "Open (not a federal holiday)", "Closed", "", 2027),
    ("2027-05-31", "Memorial Day", "Closed", "Closed", "", 2027),
    ("2027-06-18", "Juneteenth National Independence Day (observed; June 19 falls on Saturday)", "Closed", "Closed", "", 2027),
    ("2027-07-05", "Independence Day (observed; July 4 falls on Sunday)", "Closed", "Closed", "", 2027),
    ("2027-09-06", "Labor Day", "Closed", "Closed", "", 2027),
    ("2027-10-11", "Columbus Day", "Closed", "Open", "", 2027),
    ("2027-11-11", "Veterans Day", "Closed", "Open", "", 2027),
    ("2027-11-25", "Thanksgiving Day", "Closed", "Closed", "", 2027),
    ("2027-11-26", "Day after Thanksgiving", "Open", "Early close", "1:00 p.m. ET (1:15 p.m. for eligible options)", 2027),
    ("2027-12-24", "Christmas Day (observed; December 25 falls on Saturday)", "Closed", "Closed", "", 2027),
]

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

items = []
for date, name, fed, nyse, early, year in rows:
    d = datetime.date.fromisoformat(date)
    wd = WEEKDAYS[d.weekday()]
    if nyse == "Closed":
        kv = "Federal offices closed · NYSE/NASDAQ closed" if fed == "Closed" else "Federal offices open · NYSE/NASDAQ closed"
        summary = f"{name} — stock market closed ({date}, {wd})."
    elif nyse == "Early close":
        kv = f"NYSE/NASDAQ early close {early}"
        summary = f"{name} — US markets close early at 1:00 p.m. ET; federal offices remain open."
    else:
        kv = "Federal offices closed · NYSE/NASDAQ OPEN"
        summary = f"{name} — a federal holiday, but NYSE and Nasdaq trade normally."
    detail = f"{wd}, {date}. Federal offices: {fed}. NYSE/Nasdaq: {nyse}." + (f" Early close: {early}." if early else "")
    if name.startswith("Good Friday"):
        detail += " NYSE has closed on Good Friday since 1864, but the US federal government and banks are open."
    if name in ("Columbus Day", "Veterans Day"):
        detail += " Bond markets (SIFMA) are closed while equities trade."
    slug = name.lower().split('(')[0].strip().replace(' ', '-').replace("'", '').replace('/', '-')[:40]
    items.append(item(
        id=f"{date}-{slug}",
        title=f"{date} — {name}", category="Market closure" if nyse in ("Closed", "Early close") else "Federal-only holiday",
        date=date, holiday_or_event=name, federal_offices=fed, nyse_nasdaq=nyse, early_close=early,
        key_value=kv, period=f"{year} {wd}",
        summary=summary, details=detail,
        source_url=NYSE if "NYSE" in kv or nyse != "Closed" else OPM,
    ))

ds = {
    "dataset": "us-market-federal-holidays",
    "title": "US Federal Holidays & NYSE/NASDAQ Market Closures (2026-2027)",
    "short_title": "US Federal Holidays & Market Closures",
    "description": "Complete list of US federal holidays for 2026 and 2027 alongside NYSE/Nasdaq closure and early-close days, including the days when equities trade but federal offices are closed (Columbus Day, Veterans Day) and Good Friday, when markets close but the federal government is open. Compiled from the OPM federal holiday schedule and the NYSE holidays and trading hours calendar on 2026-12-22.",
    "category_group": "Money & Markets",
    "updated_at": NOW,
    "schema_version": "1.0",
    "keywords": ["US federal holidays 2027", "federal holidays 2026", "NYSE holidays 2027", "NASDAQ closures", "stock market holidays", "NYSE early close", "OPM holiday schedule"],
    "sources": [
        {"name": "OPM — Federal Holidays", "url": OPM},
        {"name": "NYSE — Holidays & Trading Hours", "url": NYSE},
    ],
    "faqs": [
        {"q": "Is the New York Stock Exchange closed on Columbus Day and Veterans Day?",
         "a": "No. NYSE and Nasdaq trade normally on Columbus Day (October 12, 2026 / October 11, 2027) and Veterans Day (November 11, 2026 / November 11, 2027) even though federal offices are closed. Bond markets are closed on those days."},
        {"q": "When does the stock market close early in 2026 and 2027?",
         "a": "In 2026 the NYSE closes early at 1:00 p.m. ET on Friday, November 27 (day after Thanksgiving) and Thursday, December 24 (Christmas Eve). In 2027 it closes early at 1:00 p.m. ET on Friday, November 26 (day after Thanksgiving). Options close 15 minutes later (1:15 p.m.) for eligible series."},
        {"q": "What happens when a federal holiday falls on a Saturday or Sunday?",
         "a": "For most federal employees the preceding Friday (Saturday holiday) or following Monday (Sunday holiday) is observed. In 2026 Independence Day (July 4, Saturday) is observed Friday July 3; in 2027 Juneteenth (June 19, Saturday) is observed Friday June 18, Independence Day (July 4, Sunday) is observed Monday July 5, and Christmas Day (December 25, Saturday) is observed Friday December 24."},
        {"q": "Is Good Friday a federal holiday?",
         "a": "No. US federal offices stay open on Good Friday (April 3, 2026 and March 26, 2027), but NYSE, Nasdaq and the bond markets are closed."},
    ],
    "columns": [
        {"key": "date", "label": "Date"},
        {"key": "holiday_or_event", "label": "Holiday / event"},
        {"key": "federal_offices", "label": "Federal offices"},
        {"key": "nyse_nasdaq", "label": "NYSE / Nasdaq"},
        {"key": "early_close", "label": "Early close"},
    ],
    "items": items,
}

OUT.write_text(json.dumps(ds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", OUT, len(items), "items")
