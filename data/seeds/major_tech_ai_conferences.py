#!/usr/bin/env python3
"""Seed: Global AI & Software Conferences Calendar (2027) — verified 2026-12-22."""
import json, datetime, pathlib

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST).replace(microsecond=0).isoformat()
V = "2026-12-22"
OUT = pathlib.Path(__file__).resolve().parent.parent / "datasets" / "major-tech-ai-conferences.json"

def item(**k):
    base = {
        "id": "", "title": "", "category": "Developer", "region": "", "summary": "",
        "key_value": "", "period": "2027", "details": "",
        "source_url": "", "verified_at": V,
        "event": "", "dates_2027": "", "city": "", "venue": "", "status": "",
    }
    base.update(k)
    return base

rows = [
    ("ces-2027", "CES 2027", "Consumer tech", "Jan 6-9", "Las Vegas", "Las Vegas Convention Center and Venetian Expo, USA",
     "Confirmed by CTA", "https://www.ces.tech/", "Media days January 4-5. CES 2028 is set for January 11-14, 2028."),
    ("web-summit-qatar-2027", "Web Summit Qatar 2027", "Startup", "Jan 31 - Feb 3", "Doha", "Doha Exhibition and Convention Center, Qatar",
     "Confirmed by Web Summit", "https://qatar.websummit.com/", ""),
    ("mwc-barcelona-2027", "MWC Barcelona 2027 (MWC27)", "Mobile & connectivity", "Mar 1-4", "Barcelona", "Fira Gran Via, Spain",
     "Confirmed by GSMA", "https://www.mwcbarcelona.com/", "GSMA announced March 1-4, 2027 with new technology spaces for automotive, health and aviation."),
    ("gdc-2027", "GDC Festival of Gaming 2027", "Game development", "Mar 1-4", "San Francisco", "Moscone Center, USA",
     "Confirmed by GDC", "https://gdconf.com/", "GDC's VP of strategy told GamesBeat the 2027 festival runs March 1-4, one day shorter than before; some GDC pages still list March 1-5."),
    ("tech-show-london-2027", "Tech Show London 2027", "Enterprise IT", "Mar 10-11", "London", "ExCeL London, UK",
     "Confirmed by Tech Show London", "https://www.techshowlondon.co.uk/", "Doors 9:00-17:00 on March 10 and 9:30-17:00 on March 11."),
    ("nvidia-gtc-2027", "NVIDIA GTC 2027", "AI & accelerated computing", "Mar 15-18", "San Jose", "San Jose McEnery Convention Center, USA",
     "Confirmed by NVIDIA", "https://www.nvidia.com/gtc/", "NVIDIA FAQ lists the full window as March 14-18 including the pre-conference training day; hybrid event. Registration not yet open."),
    ("sxsw-2027", "SXSW 2027", "Innovation & culture", "Mar 15-21", "Austin", "Downtown Austin venues, USA",
     "Confirmed by SXSW", "https://sxsw.com/", "Innovation conference March 15-20; SXSW EDU opens the week March 13-16."),
    ("gitex-latam-2027", "GITEX LATAM 2027", "Startup & AI", "Mar 16-17", "Sao Paulo", "Sao Paulo, Brazil",
     "Confirmed by Dubai Media Office", "https://www.gitex.com/", "2027 is the first year of GITEX in Brazil."),
    ("rsac-2027", "RSAC Conference 2027", "Security", "Apr 5-8", "San Francisco", "San Francisco, USA",
     "Confirmed by RSAC", "https://www.rsaconference.com/", ""),
    ("google-cloud-next-2027", "Google Cloud Next 2027", "Cloud & AI", "Apr 13-15", "Las Vegas", "Mandalay Bay, USA",
     "Confirmed by Google Cloud", "https://cloud.withgoogle.com/next", ""),
    ("gitex-africa-2027", "GITEX Africa 2027", "Startup & tech", "Apr 26-28", "Marrakech", "Marrakech, Morocco",
     "Confirmed by GITEX", "https://www.gitexafrica.com/", ""),
    ("web-summit-vancouver-2027", "Web Summit Vancouver 2027", "Startup", "May 25-28", "Vancouver", "Vancouver, Canada",
     "Confirmed by Web Summit", "https://vancouver.websummit.com/", ""),
    ("computex-2027", "COMPUTEX 2027", "Hardware & AI", "Jun 1-4", "Taipei", "Taipei Nangang Exhibition Center, Taiwan",
     "Confirmed by TAITRA", "https://www.computextaipei.com.tw/", "Exhibitor registration opened September 2026 with a 'physical AI' focus."),
    ("london-tech-week-2027", "London Tech Week 2027", "Tech & startup", "Jun 7-11", "London", "London, UK",
     "Confirmed by London Tech Week", "https://londontechweek.com/", ""),
    ("microsoft-build-2027", "Microsoft Build 2027", "Developer", "Jun 9-10", "San Francisco", "Fort Mason Center, San Francisco, USA",
     "Confirmed by Microsoft", "https://build.microsoft.com/", "Microsoft confirmed June 9-10, 2027 in San Francisco, with some sessions online."),
    ("vivatech-2027", "VivaTech 2027", "Startup & AI", "Jun 16-19", "Paris", "Paris Expo Porte de Versailles, France",
     "Confirmed by VivaTech", "https://vivatechnology.com/", ""),
    ("black-hat-usa-2027", "Black Hat USA 2027", "Security", "Jul 31 - Aug 5", "Las Vegas", "Las Vegas, USA",
     "Confirmed by Black Hat", "https://www.blackhat.com/", ""),
    ("defcon-35", "DEF CON 35 (2027)", "Security", "Aug 5-8", "Las Vegas", "Las Vegas, USA",
     "Confirmed by DEF CON", "https://defcon.org/", ""),
    ("gamescom-2027", "gamescom 2027", "Gaming", "Aug 23-29", "Cologne", "Koelnmesse, Germany",
     "Confirmed by gamescom", "https://www.gamescom.global/", ""),
    ("ifa-berlin-2027", "IFA Berlin 2027", "Consumer tech", "Sep 3-7", "Berlin", "Messe Berlin, Germany",
     "Confirmed by IFA", "https://www.ifa-berlin.com/", ""),
    ("dreamforce-2027", "Dreamforce 2027", "Enterprise & AI", "Sep 21-23", "San Francisco", "San Francisco, USA",
     "Confirmed by Salesforce", "https://www.salesforce.com/dreamforce/", ""),
    ("web-summit-lisbon-2027", "Web Summit Lisbon 2027", "Startup", "Nov 8-11", "Lisbon", "MEO Arena, Lisbon, Portugal",
     "Confirmed by Web Summit", "https://websummit.com/", ""),
    ("microsoft-ignite-2027", "Microsoft Ignite 2027", "Enterprise IT & AI", "Nov 16-19", "San Francisco", "San Francisco, USA",
     "Confirmed by Microsoft", "https://ignite.microsoft.com/", ""),
    ("aws-reinvent-2027", "AWS re:Invent 2027", "Cloud & AI", "Nov 29 - Dec 3", "Las Vegas", "Las Vegas, USA",
     "Confirmed by AWS", "https://reinvent.awsevents.com/", "Closes the 2027 tech calendar."),
    ("cvpr-2027", "CVPR 2027", "AI research", "Jun 20-24", "Seattle", "Seattle, WA, USA",
     "Confirmed by CVF/IEEE", "https://cvpr.thecvf.com/Conferences/2027", "Workshops and tutorials June 20-21; main conference June 22-24."),
    ("icml-2027", "ICML 2027 (44th International Conference on Machine Learning)", "AI research", "Jul 31 - Aug 6", "Rio de Janeiro", "Riocentro, Rio de Janeiro, Brazil",
     "Confirmed by ICML", "https://icml.cc/Conferences/2027", "July 31 Expo Day; August 1 tutorials; August 2-4 main conference; August 5-6 workshops."),
    ("neurips-2027", "NeurIPS 2027", "AI research", "Dates TBA", "Europe (city TBA)", "Venue not yet announced",
     "Venue region confirmed (Europe); dates not yet announced", "https://neurips.cc/Conferences/FutureMeetings", "NeurIPS 2026 was held in Sydney, December 6-12, 2026; 2028 will be in the Western United States."),
    ("google-io-2027", "Google I/O 2027", "Developer & AI", "Not announced (expected May)", "Mountain View", "Shoreline Amphitheatre, USA (expected)",
     "Date not yet announced", "https://io.google/", "Google I/O 2026 ran May 19-20, 2026; Google usually announces the date in February or March."),
    ("wwdc-2027", "Apple WWDC 2027", "Developer", "Not announced (expected early June)", "Cupertino / online", "Apple Park and online",
     "Date not yet announced", "https://developer.apple.com/wwdc/", "Every WWDC keynote since 2015 fell on a Monday between June 3 and June 13 (except online-only 2020); 2026 was June 8-12."),
    ("gitex-global-2027", "GITEX Global 2027", "Tech & startup", "Not announced (expected late Nov-Dec)", "Dubai", "Dubai World Trade Centre, UAE (expected)",
     "Date not yet announced", "https://www.gitex.com/", "GITEX Global 2026 ran December 7-11, 2026 in Dubai."),
    ("apple-iphone-event-2027", "Apple iPhone event (September 2027)", "Consumer tech", "Not announced (expected September)", "Cupertino", "Apple Park / online (expected)",
     "Date not yet announced", "https://www.apple.com/newsroom/", "Apple unveiled iPhones on September 9 in 2024, 2025 and 2026."),
    ("samsung-unpacked-2027", "Samsung Galaxy Unpacked (Galaxy S27)", "Consumer tech", "Not announced (expected Jan-Feb)", "TBA", "Venue not announced",
     "Date not yet announced", "https://www.samsung.com/", "Samsung held its Galaxy S26 Unpacked on February 25, 2026."),
]

items = []
for slug, name, cat, dates, city, venue, status, url, note in rows:
    region = "Global"
    if ", USA" in venue or city in ("Las Vegas", "San Francisco", "San Jose", "Austin", "Seattle", "Mountain View", "Cupertino"):
        region = "United States"
    elif "Brazil" in venue or city == "Sao Paulo":
        region = "Brazil"
    elif "Germany" in venue or city in ("Berlin", "Cologne"):
        region = "Germany"
    elif "Spain" in venue or city == "Barcelona":
        region = "Spain"
    elif "UK" in venue or city == "London":
        region = "United Kingdom"
    elif "Canada" in venue or city == "Vancouver":
        region = "Canada"
    elif "Taiwan" in venue or city == "Taipei":
        region = "Taiwan"
    elif "Portugal" in venue or city == "Lisbon":
        region = "Portugal"
    elif "France" in venue or city == "Paris":
        region = "France"
    elif city in ("Doha", "Marrakech", "Dubai"):
        region = "Middle East & Africa"
    confirmed = status.startswith("Confirmed")
    items.append(item(
        id=slug, title=name, category=cat, region=region, event=name, dates_2027=dates, city=city, venue=venue,
        status=status, key_value=dates, period="2027",
        summary=f"{name}: {dates} — {city}. Status: {status}.",
        details=(note or f"{venue}. Source: organizer's official site (checked 2026-12-22)."),
        source_url=url,
    ))

ds = {
    "dataset": "major-tech-ai-conferences",
    "title": "Global AI & Software Conferences Calendar (2027)",
    "short_title": "Tech & AI Conferences 2027",
    "description": "Confirmed 2027 dates, cities and venues for the world's major AI, developer, cloud, security and consumer-technology conferences — CES, MWC Barcelona, NVIDIA GTC, SXSW, Microsoft Build, Computex, IFA, AWS re:Invent, ICML, CVPR and more — plus the events whose 2027 dates have not yet been announced (Google I/O, Apple WWDC, GITEX Global). Verified against organizer sites on 2026-12-22; unannounced dates are labeled, not guessed.",
    "category_group": "Events & Calendars",
    "updated_at": NOW,
    "schema_version": "1.0",
    "keywords": ["tech conferences 2027", "AI conferences 2027", "CES 2027 dates", "NVIDIA GTC 2027", "MWC 2027", "Microsoft Build 2027", "WWDC 2027", "AWS re:Invent 2027", "CVPR 2027", "ICML 2027"],
    "sources": [
        {"name": "CES (CTA)", "url": "https://www.ces.tech/"},
        {"name": "MWC Barcelona (GSMA)", "url": "https://www.mwcbarcelona.com/"},
        {"name": "NVIDIA GTC", "url": "https://www.nvidia.com/gtc/"},
        {"name": "SXSW", "url": "https://sxsw.com/"},
        {"name": "Microsoft Build", "url": "https://build.microsoft.com/"},
        {"name": "COMPUTEX Taipei", "url": "https://www.computextaipei.com.tw/"},
        {"name": "AWS re:Invent", "url": "https://reinvent.awsevents.com/"},
        {"name": "ICML 2027", "url": "https://icml.cc/Conferences/2027"},
        {"name": "CVPR 2027", "url": "https://cvpr.thecvf.com/Conferences/2027"},
        {"name": "NeurIPS Future Meetings", "url": "https://neurips.cc/Conferences/FutureMeetings"},
    ],
    "faqs": [
        {"q": "What are the biggest AI conferences in 2027?",
         "a": "NVIDIA GTC (March 15-18, San Jose), Google Cloud Next (April 13-15, Las Vegas), Microsoft Build (June 9-10, San Francisco), CVPR (June 20-24, Seattle), ICML (July 31-August 6, Rio de Janeiro), Microsoft Ignite (November 16-19, San Francisco) and AWS re:Invent (November 29-December 3, Las Vegas). NeurIPS 2027 will be in Europe; dates not yet announced."},
        {"q": "Which big tech events have not announced their 2027 dates yet?",
         "a": "As of December 22, 2026, Google I/O (usually May), Apple WWDC (usually early June), the Apple iPhone event (usually September), Samsung Galaxy Unpacked (January-February), GITEX Global (late Nov-December) and NeurIPS 2027 (Europe) have no official dates. Our calendar labels them as unannounced instead of guessing."},
        {"q": "When is CES 2027?",
         "a": "CES 2027 runs January 6-9, 2027 in Las Vegas, with media days on January 4 and 5. CES 2028 is already scheduled for January 11-14, 2028."},
        {"q": "When are MWC Barcelona and SXSW 2027?",
         "a": "MWC Barcelona 2027 is March 1-4 at Fira Gran Via. SXSW 2027 runs March 15-21 in Austin, with the SXSW EDU week starting March 13. NVIDIA GTC 2027 runs the same week: March 15-18 in San Jose."},
    ],
    "columns": [
        {"key": "event", "label": "Event"},
        {"key": "dates_2027", "label": "2027 dates"},
        {"key": "city", "label": "City"},
        {"key": "venue", "label": "Venue"},
        {"key": "status", "label": "Status"},
    ],
    "items": items,
}

OUT.write_text(json.dumps(ds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", OUT, len(items), "items")
