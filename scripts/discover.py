"""Gather public leads for editorial review. No code from results is executed."""

import json
import os
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from email.utils import parsedate_to_datetime
from html import unescape
from urllib.parse import quote, urlencode, urlsplit

from common import ROOT, get, github, rows

NOW = datetime.now(UTC)
SINCE = NOW - timedelta(days=3)
OUT = ROOT / "discovery"
SEEN = ROOT / ".scout" / "seen.json"
X_QUERY = '(ESP32 OR "ESP-32" OR ESP32S3 OR ESP32C3 OR ESP32P4) (github OR demo OR project OR built) -is:retweet'
KEYWORDS = re.compile(
    r"\besp[- ]?32|\b(?:m5stack|cardputer|espressif|lilygo|esp-idf|esp-now)\b",
    re.IGNORECASE,
)
LINK = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)", re.IGNORECASE)


def recent(date):
    if not date:
        return False
    try:
        when = datetime.fromisoformat(date)
    except ValueError:
        when = parsedate_to_datetime(date)
    return when >= SINCE


def repo_key(url):
    match = LINK.match(url)
    if match:
        return match[1].lower().removesuffix(".git")
    return url.split("#")[0].rstrip("/").lower()


def search_github(query, sort):
    payload = github(
        "search/repositories?"
        + urlencode(
            {"q": query + " fork:false archived:false", "sort": sort, "per_page": 50}
        )
    )
    return [
        (i["full_name"] + " — " + (i["description"] or ""), i["html_url"])
        for i in payload["items"]
    ]


def hackernews():
    query = urlencode(
        {
            "query": "esp32",
            "tags": "story",
            "numericFilters": "created_at_i>" + str(int(SINCE.timestamp())),
        }
    )
    items = json.loads(get("https://hn.algolia.com/api/v1/search_by_date?" + query))[
        "hits"
    ]
    return [
        (
            i["title"],
            i.get("url") or "https://news.ycombinator.com/item?id=" + i["objectID"],
        )
        for i in items
    ]


def feed(url, match=False):
    tree = ET.fromstring(get(url))
    if tree.tag.split("}")[-1] not in ("rss", "feed"):
        raise ValueError("unexpected feed")
    result = []
    for i in tree.findall("./channel/item") + tree.findall("{*}entry"):

        def field(tag, entry=i):
            return entry.findtext("{*}" + tag) or ""

        title = unescape(field("title"))
        if match and not KEYWORDS.search(
            title + " " + field("summary") + " " + field("content")
        ):
            continue
        if not recent(field("pubDate") or field("published") or field("updated")):
            continue
        link = i.find("{*}link")
        if link is not None:
            result.append((title, link.get("href") or link.text))
    return result


def twitter():
    query = urlencode(
        {
            "query": X_QUERY,
            "max_results": 50,
            "start_time": SINCE.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
    )
    payload = json.loads(
        get(
            "https://api.x.com/2/tweets/search/recent?" + query,
            os.environ["X_BEARER_TOKEN"],
        )
    )
    if "errors" in payload:
        raise ValueError("X search failed")
    # Store only post IDs and links, not copies of posts.
    return [
        ("X post " + i["id"], "https://x.com/i/status/" + i["id"])
        for i in payload.get("data", [])
    ]


def sources():
    day = SINCE.date().isoformat()
    active = {
        "GitHub new": lambda: search_github(
            f"esp32 in:name,description,topics created:>={day}", "stars"
        ),
        "GitHub active": lambda: search_github(
            f"topic:esp32 pushed:>={day} stars:>=10", "updated"
        ),
        "GitHub demos": lambda: search_github(
            f"ESP32 in:readme created:>={day} stars:>=1", "stars"
        ),
        "Hacker News": hackernews,
        "Hackaday": lambda: feed("https://hackaday.com/tag/esp32/feed/"),
        "CNX Software": lambda: feed("https://www.cnx-software.com/tag/esp32/feed/"),
        "Product Hunt": lambda: feed("https://www.producthunt.com/feed", True),
    }
    if os.getenv("X_BEARER_TOKEN"):
        active["X"] = twitter
    return active


def collect(entry):
    name, fn = entry
    try:
        return name, fn(), None
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as exc:
        msg = type(exc).__name__ + " " + str(getattr(exc, "code", ""))
        print("::warning::", name, msg)
        return name, [], msg


def shortlist(results, seen):
    known = {p["repo"].lower() for p in rows("projects")}
    added = []
    for source, hits, error in results:
        for title, url in hits:
            if (
                not url
                or not title
                or not url.startswith("https://")
                or not urlsplit(url).netloc
            ):
                continue
            key = repo_key(url)
            if key in known or key in seen:
                continue
            seen[key] = NOW.date().isoformat()
            added.append(
                {"source": source, "title": " ".join(title.split())[:160], "url": url}
            )
    return added


def run():
    OUT.mkdir(exist_ok=True)
    SEEN.parent.mkdir(exist_ok=True)
    cache = json.loads(SEEN.read_text()) if SEEN.exists() else {}
    cutoff = (NOW - timedelta(days=90)).date().isoformat()
    seen = {k: v for k, v in cache.items() if v >= cutoff}
    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(collect, sources().items()))
    leads = shortlist(results, seen)
    report = [
        f"# ESP32 discovery · {NOW.date()}",
        "",
        f"{len(leads)} unreviewed leads. Three-day overlap, up to 50 hits per GitHub query.",
        "",
    ]
    for source, hits, error in results:
        report.append(
            f"- {source} — "
            + (f"failed ({error})" if error else f"{len(hits)} results")
        )
    if not os.getenv("X_BEARER_TOKEN"):
        report.append(
            "- X — API disabled. [Search recent posts manually](https://x.com/search?f=live&q="
            + quote(X_QUERY)
            + ")"
        )
    report += [
        "",
        "Treat all links as untrusted. Verify the build and chip before including anything.",
        "",
    ]
    for lead in leads:
        safe = re.sub(r"[^\w .,+/–—-]", " ", lead["title"])
        url = quote(lead["url"], safe=":/?&=%-._~")
        report.append(f"- {lead['source']} · [{safe}]({url})")
    md = "\n".join(report) + "\n"
    print("\n".join(report[:12]))
    (OUT / "review.md").write_text(md)
    (OUT / "review.json").write_text(json.dumps(leads, indent=2) + "\n")
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(md)
    if all(error for _, _, error in results):
        raise SystemExit("All feeds failed")
    SEEN.write_text(json.dumps(seen))


if __name__ == "__main__":
    run()
