#!/usr/bin/env python3
"""Seed: Major Tech Hub Timezones & Business Day Rules — computed from IANA tzdata (zoneinfo) + verified rules, 2026-12-22."""
import json, datetime, pathlib
from zoneinfo import ZoneInfo

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST).replace(microsecond=0).isoformat()
V = "2026-12-22"
OUT = pathlib.Path(__file__).resolve().parent.parent / "datasets" / "remote-work-timezone-holidays.json"

TZ_SRC = "https://www.timeanddate.com/time/dst/2027.html"
IANA = "https://www.iana.org/time-zones"

def fmt_offset(delta):
    total = int(delta.total_seconds())
    sign = "+" if total >= 0 else "-"
    total = abs(total)
    h, m = divmod(total // 60, 60)
    return f"UTC{sign}{h:02d}:{m:02d}"

def transitions(tz, year=2027):
    """Return list of (local datetime string, new offset) for clock changes in `year`."""
    out = []
    t = datetime.datetime(year, 1, 1, tzinfo=datetime.timezone.utc)
    prev = t.astimezone(tz).utcoffset()
    while t.year == year:
        loc = t.astimezone(tz)
        o = loc.utcoffset()
        if o != prev:
            out.append((loc.strftime("%b %d, %H:%M local"), o))
            prev = o
        t += datetime.timedelta(hours=1)
    return out

cities = [
    # city, country, IANA, weekend, business_hours, source_url, extra note
    ("San Francisco", "United States", "America/Los_Angeles", "Sat-Sun", "09:00-17:00 PT", TZ_SRC, "US DST 2027: Mar 14 - Nov 7. Sunshine Protection Act passed the House in July 2026 but stalled in the Senate (Dec 2026), so clocks still change in 2027."),
    ("New York", "United States", "America/New_York", "Sat-Sun", "09:00-17:00 ET", TZ_SRC, "US DST 2027: Mar 14 - Nov 7. New York is 3 hours ahead of San Francisco."),
    ("Austin", "United States", "America/Chicago", "Sat-Sun", "09:00-17:00 CT", TZ_SRC, "US Central Time; DST Mar 14 - Nov 7, 2027."),
    ("Denver", "United States", "America/Denver", "Sat-Sun", "09:00-17:00 MT", TZ_SRC, "US Mountain Time; DST Mar 14 - Nov 7, 2027."),
    ("Toronto", "Canada", "America/Toronto", "Sat-Sun", "09:00-17:00 ET", TZ_SRC, "Ontario observes DST with the US: Mar 14 - Nov 7, 2027."),
    ("Vancouver", "Canada", "America/Vancouver", "Sat-Sun", "09:00-17:00 PT", "https://www2.gov.bc.ca/gov/content/governments/celebrating-british-columbia/daylight-saving-time", "British Columbia adopted permanent Pacific Time (PCT, UTC-7) on November 1, 2026. No clock change in 2027 or later; Vancouver matches California in summer but is one hour ahead in winter."),
    ("Mexico City", "Mexico", "America/Mexico_City", "Sat-Sun", "09:00-18:00 CT", TZ_SRC, "Mexico abolished DST in 2022; Mexico City stays on UTC-6 year-round. Border cities follow US DST."),
    ("Sao Paulo", "Brazil", "America/Sao_Paulo", "Sat-Sun", "09:00-18:00 BRT", TZ_SRC, "Brazil abolished DST in 2019; Sao Paulo stays on UTC-3 year-round."),
    ("London", "United Kingdom", "Europe/London", "Sat-Sun", "09:00-17:30 GMT/BST", TZ_SRC, "UK clocks go forward Mar 28 and back Oct 31, 2027. For about 3 weeks in March and 1 week in late Oct/Nov the London-New York gap is 4 hours instead of 5."),
    ("Dublin", "Ireland", "Europe/Dublin", "Sat-Sun", "09:00-17:30 GMT/IST", TZ_SRC, "Same clock-change dates as the UK: Mar 28 - Oct 31, 2027."),
    ("Lisbon", "Portugal", "Europe/Lisbon", "Sat-Sun", "09:00-18:00 WET/WEST", TZ_SRC, "Portugal follows EU summer time: Mar 28 - Oct 31, 2027."),
    ("Berlin", "Germany", "Europe/Berlin", "Sat-Sun", "09:00-17:00 CET/CEST", TZ_SRC, "EU summer time 2027: Mar 28 - Oct 31. The EU proposal to end clock changes (2018) is still stalled in the Council."),
    ("Paris", "France", "Europe/Paris", "Sat-Sun", "09:00-18:00 CET/CEST", TZ_SRC, "EU summer time 2027: Mar 28 - Oct 31."),
    ("Amsterdam", "Netherlands", "Europe/Amsterdam", "Sat-Sun", "09:00-17:30 CET/CEST", TZ_SRC, "EU summer time 2027: Mar 28 - Oct 31."),
    ("Stockholm", "Sweden", "Europe/Stockholm", "Sat-Sun", "08:30-17:00 CET/CEST", TZ_SRC, "EU summer time 2027: Mar 28 - Oct 31."),
    ("Tel Aviv", "Israel", "Asia/Jerusalem", "Fri-Sat (business Sun-Thu)", "09:00-18:00 IST/IDT", TZ_SRC, "Israeli DST 2027: Mar 26 - Oct 31. The Israeli work week runs Sunday to Thursday."),
    ("Dubai", "United Arab Emirates", "Asia/Dubai", "Sat-Sun (Friday half-day)", "09:00-18:00 GST", TZ_SRC, "The UAE switched to a Saturday-Sunday weekend on January 1, 2022; Friday is a shorter working day. No DST, UTC+4 year-round."),
    ("Bengaluru", "India", "Asia/Kolkata", "Sat-Sun", "09:30-18:30 IST", TZ_SRC, "India uses a single time zone, UTC+5:30, with no DST."),
    ("Singapore", "Singapore", "Asia/Singapore", "Sat-Sun", "09:00-18:00 SGT", TZ_SRC, "No DST; UTC+8 year-round."),
    ("Jakarta", "Indonesia", "Asia/Jakarta", "Sat-Sun", "09:00-17:00 WIB", TZ_SRC, "Western Indonesia Time (WIB), UTC+7, no DST."),
    ("Hong Kong", "Hong Kong", "Asia/Hong_Kong", "Sat-Sun", "09:00-18:00 HKT", TZ_SRC, "No DST; UTC+8 year-round."),
    ("Shanghai", "China", "Asia/Shanghai", "Sat-Sun", "09:00-18:00 CST", TZ_SRC, "China uses one time zone, UTC+8, with no DST."),
    ("Tokyo", "Japan", "Asia/Tokyo", "Sat-Sun", "09:00-18:00 JST", TZ_SRC, "No DST; UTC+9 year-round."),
    ("Seoul", "South Korea", "Asia/Seoul", "Sat-Sun", "09:00-18:00 KST", TZ_SRC, "No DST; UTC+9 year-round."),
    ("Sydney", "Australia", "Australia/Sydney", "Sat-Sun", "09:00-17:00 AEST/AEDT", TZ_SRC, "Southern-hemisphere DST: ends Apr 4, 2027 (clocks back to AEST) and starts Oct 3, 2027 (AEDT)."),
    ("Auckland", "New Zealand", "Pacific/Auckland", "Sat-Sun", "09:00-17:00 NZST/NZDT", TZ_SRC, "Southern-hemisphere DST: ends Apr 4, 2027 and starts Sep 26, 2027."),
]

def item(**k):
    base = {
        "id": "", "title": "", "category": "", "region": "", "summary": "",
        "key_value": "", "period": "2027", "details": "",
        "source_url": "", "verified_at": V,
        "city": "", "country": "", "iana_tz": "", "utc_offset_standard": "", "utc_offset_dst": "",
        "dst_observed": "", "dst_2027_start": "", "dst_2027_end": "", "weekend": "", "business_hours_local": "",
    }
    base.update(k)
    return base

items = []
for city, country, iana, weekend, hours, src, note in cities:
    tz = ZoneInfo(iana)
    jan = datetime.datetime(2027, 1, 15, 12, tzinfo=tz).utcoffset()
    jul = datetime.datetime(2027, 7, 15, 12, tzinfo=tz).utcoffset()
    # standard offset = the smaller/more-negative offset of the two (winter for N hemisphere, summer for S hemisphere)
    winter = datetime.datetime(2027, 1, 15, tzinfo=tz).utcoffset()
    summer = datetime.datetime(2027, 7, 15, tzinfo=tz).utcoffset()
    # Determine standard as the offset not in DST: check tzname/dst()
    djan = datetime.datetime(2027, 1, 15, tzinfo=tz).dst()
    dst_observed = "Yes" if (djan or datetime.datetime(2027, 7, 15, tzinfo=tz).dst()) else "No"
    if dst_observed == "Yes":
        # standard = offset when dst()==0
        if djan == datetime.timedelta(0):
            std, dst_off = winter, summer
        else:
            std, dst_off = summer, winter
        if std > dst_off:  # negative-DST zone such as Ireland (tzdata stores Irish Standard Time as base)
            std, dst_off = dst_off, std
        tr = transitions(tz, 2027)
        if tr and tr[0][1] == dst_off:
            start = tr[0][0]; end = tr[1][0] if len(tr) > 1 else ""
        elif len(tr) >= 2:
            start = tr[1][0]; end = tr[0][0]  # southern hemisphere
        else:
            start, end = "", ""
    else:
        std, dst_off = winter, winter
        start = end = "No DST"
    short_city = city.replace(" ", "-").lower()
    items.append(item(
        id=f"tz-{short_city}",
        title=f"{city}, {country} — {iana}",
        category="DST observed" if dst_observed == "Yes" else "No DST (fixed offset)",
        region=country, city=city, country=country, iana_tz=iana,
        utc_offset_standard=fmt_offset(std), utc_offset_dst=fmt_offset(dst_off),
        dst_observed=dst_observed, dst_2027_start=start, dst_2027_end=end,
        weekend=weekend, business_hours_local=hours,
        key_value=f"{fmt_offset(std)}" + (f" / {fmt_offset(dst_off)} (DST)" if dst_observed == "Yes" else " (year-round)"),
        period="2027",
        summary=f"{city} is on {fmt_offset(std)} standard time" + (f" and {fmt_offset(dst_off)} during DST ({start} to {end} in 2027)." if dst_observed == "Yes" else " all year with no daylight saving time."),
        details=note,
        source_url=src,
    ))

ds = {
    "dataset": "remote-work-timezone-holidays",
    "title": "Major Tech Hub Timezones & Business Day Rules (2027)",
    "short_title": "Timezone & Business Day Rules",
    "description": "UTC offsets, 2027 daylight-saving transition dates, weekend days and typical business hours for 26 major remote-work and tech hubs — San Francisco, New York, Austin, Denver, Toronto, Vancouver, Mexico City, Sao Paulo, London, Dublin, Lisbon, Berlin, Paris, Amsterdam, Stockholm, Tel Aviv, Dubai, Bengaluru, Singapore, Jakarta, Hong Kong, Shanghai, Tokyo, Seoul, Sydney and Auckland. Offsets and transitions computed from the IANA time zone database; special rules (BC Pacific Time, UAE weekend, Israel Sun-Thu week) verified on 2026-12-22.",
    "category_group": "Events & Calendars",
    "updated_at": NOW,
    "schema_version": "1.0",
    "keywords": ["time zone converter 2027", "DST 2027 dates", "remote work time zones", "UTC offset", "US DST 2027", "EU summer time 2027", "Vancouver Pacific Time", "business hours worldwide"],
    "sources": [
        {"name": "IANA Time Zone Database (tzdata)", "url": IANA},
        {"name": "timeanddate — Daylight Saving Time Around the World 2027", "url": TZ_SRC},
        {"name": "Government of British Columbia — B.C.'s new time zone (Pacific time, PCT)", "url": "https://www2.gov.bc.ca/gov/content/governments/celebrating-british-columbia/daylight-saving-time"},
        {"name": "Council of the European Union — Seasonal clock changes in the EU", "url": "https://www.consilium.europa.eu/en/policies/seasonal-time-changes/"},
    ],
    "faqs": [
        {"q": "When do clocks change in 2027?",
         "a": "United States and Canada (except BC and most of Saskatchewan): Sunday March 14 (spring forward) and Sunday November 7 (fall back). EU and UK: Sunday March 28 and Sunday October 31. Israel: March 26 and October 31. Australia: April 4 and October 3. New Zealand: April 4 and September 26."},
        {"q": "Which major tech hubs do not observe daylight saving time?",
         "a": "Vancouver (British Columbia adopted permanent Pacific Time, UTC-7, on November 1, 2026), Mexico City, Sao Paulo, Dubai, Bengaluru, Singapore, Jakarta, Hong Kong, Shanghai, Tokyo and Seoul do not change clocks in 2027. The US Sunshine Protection Act passed the House in July 2026 but stalled in the Senate, so the rest of the US still changes clocks in 2027; the EU's 2018 proposal to end clock changes is still stalled in the Council."},
        {"q": "How many hours is New York from London in 2027?",
         "a": "New York is 5 hours behind London most of the year, but only 4 hours behind from March 14 to March 28 and again from October 31 to November 7, 2027, because the US changes clocks three weeks before the EU and switches back one week earlier."},
        {"q": "What are the business days in Israel and the UAE?",
         "a": "Israel's working week is Sunday to Thursday (weekend Friday-Saturday). The UAE moved to a Saturday-Sunday weekend on January 1, 2022, with Friday as a shorter working day."},
    ],
    "columns": [
        {"key": "city", "label": "City"},
        {"key": "iana_tz", "label": "IANA time zone"},
        {"key": "utc_offset_standard", "label": "Standard offset"},
        {"key": "utc_offset_dst", "label": "DST offset"},
        {"key": "dst_2027_start", "label": "DST starts 2027"},
        {"key": "dst_2027_end", "label": "DST ends 2027"},
        {"key": "weekend", "label": "Weekend"},
    ],
    "items": items,
}

OUT.write_text(json.dumps(ds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", OUT, len(items), "items")
for it in items[:4] + [items[5]]:
    print(it["city"], it["key_value"], it["dst_2027_start"], it["dst_2027_end"])
