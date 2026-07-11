import re
import html
import feedparser
from email.utils import parsedate_to_datetime
from urllib.parse import quote_plus

RSS_FEEDS = {
    "climate": [
        "https://www.climatechangenews.com/feed/",
        "https://insideclimatenews.org/feed/",
    ],

    "environment": [
        "https://www.enn.com/?format=feed&type=rss",
        "https://grist.org/feed/",
    ],

    "conservation": [
        "https://news.mongabay.com/feed/",
    ],

    "wildlife": [
        "https://www.discoverwildscience.com/feed/",
        "https://www.discoverwildlife.com/feed/",
    ],
}


TRUSTED_SOURCES = {
    "climate": [
        "bbc.com",
        "nasa.gov",
        "noaa.gov",
        "unep.org",
        "yaleclimateconnections.org",
        "carbonbrief.org",
        "wmo.int",
        "climate.gov",
        "climate.copernicus.eu",
        "insideclimatenews.org",
    ],
    "conservation": [
        "worldwildlife.org",
        "conservation.org",
        "mongabay.com",
        "nature.org",
        "rainforesttrust.org",
        "iucn.org",
        "wcs.org",
        "conservationevidence.com",
        "rewild.org",
        "fauna-flora.org",
    ],
    "environment": [
        "bbc.com",
        "unep.org",
        "discovermagazine.com",
        "e360.yale.edu",
        "earth.org",
        "ehn.org",
        "wri.org",
        "insideclimatenews.org",
        "nationalgeographic.com",
        "scientificamerican.com",
    ],
    "wildlife": [
        "discoverwildlife.com",
        "mongabay.com",
        "animalsaroundtheglobe.com",
        "nationalgeographic.com",
        "iucn.org",
        "wcs.org",
        "fauna-flora.org",
        "smithsonianmag.com",
        "earthtouchnews.com",
        "wildlifetrusts.org",
    ],
}

READ_MORE_SOURCES = {
    "climate": [
        "nasa.gov",
        "noaa.gov",
        "carbonbrief.org",
        "yaleclimateconnections.org",
        "climate.gov",
        "insideclimatenews.org",
    ],
    "conservation": [
        "worldwildlife.org",
        "conservation.org",
        "mongabay.com",
        "nature.org",
        "iucn.org",
        "wcs.org",
    ],
    "environment": [
        "unep.org",
        "wri.org",
        "earth.org",
        "discovermagazine.com",
        "scientificamerican.com",
        "e360.yale.edu",
    ],
    "wildlife": [
        "discoverwildlife.com",
        "mongabay.com",
        "animalsaroundtheglobe.com",
        "nationalgeographic.com",
        "fauna-flora.org",
        "earthtouchnews.com",
    ],
}


SEARCH_TERMS = {
    "climate": "climate news",
    "conservation": "conservation news",
    "environment": "environment news",
    "wildlife": "wildlife news",
}


def format_date(date_text):
    if not date_text:
        return ""

    try:
        parsed_date = parsedate_to_datetime(date_text)
        return parsed_date.strftime("%b %-d, %Y")
    except Exception:
        try:
            return parsed_date.strftime("%b %#d, %Y")
        except Exception:
            return date_text[:16]


def build_trusted_search_url(category):
    sources = READ_MORE_SOURCES.get(category, [])
    
    search_term = SEARCH_TERMS.get(category, category)

    site_filters = " OR ".join([f"site:{source}" for source in sources])
    query = f"{search_term} {site_filters}"

    return "https://www.google.com/search?tbm=nws&q=" + quote_plus(query)


def get_news(category, limit=4):
    feed_urls = RSS_FEEDS.get(category, [])

    if not feed_urls:
        return []

    articles = []
    seen_links = set()
    per_source_limit = 2
    trusted_search_url = build_trusted_search_url(category)

    for feed_url in feed_urls:
        feed = feedparser.parse(feed_url)
        source_count = 0

        for entry in feed.entries:
            link = entry.get("link", "#")

            if link in seen_links:
                continue

            summary = entry.get("summary", "")
            summary = re.sub(r"<.*?>", "", summary)
            summary = html.unescape(summary).strip()
            
            articles.append({
                "title": entry.get("title", "No title"),
                "link": link,
                "summary": summary[:150],
                "published": format_date(entry.get("published", "")),
                "trusted_search_url": trusted_search_url
            })

            seen_links.add(link)
            source_count += 1

            if source_count >= per_source_limit:
                break

    return articles[:limit]