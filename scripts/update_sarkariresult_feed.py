import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from html import unescape
from pathlib import Path
from urllib.parse import urlparse

FEED_URL = "https://www.sarkariresult.com/feed_rss.xml"
OUTPUT = Path("sarkariresult-updates.js")

request = urllib.request.Request(
    FEED_URL,
    headers={
        "User-Agent": "Mozilla/5.0 (compatible; GovtJobsIndia/1.0; +https://jbal4593-cloud.github.io/Govt-jobs-india-/)"
    },
)
with urllib.request.urlopen(request, timeout=30) as response:
    payload = response.read()

root = ET.fromstring(payload)
items = []
for item in root.findall(".//item")[:30]:
    title = (item.findtext("title") or "").strip()
    link = (item.findtext("link") or "").strip()
    pub_date = (item.findtext("pubDate") or "").strip()
    description = item.findtext("description") or ""
    description = re.sub(r"<[^>]+>", " ", unescape(description))
    description = re.sub(r"\s+", " ", description).strip()[:220]

    # Keep only links back to SarkariResult itself; official application links
    # are checked separately before any item is promoted to a full job card.
    if title and urlparse(link).scheme == "https" and urlparse(link).hostname in {"sarkariresult.com", "www.sarkariresult.com"}:
        items.append({
            "title": title[:180],
            "url": link,
            "date": pub_date[:80],
            "summary": description,
        })

if not items:
    raise SystemExit("RSS feed returned no usable SarkariResult entries; previous data is preserved.")

OUTPUT.write_text(
    "window.SARKARIRESULT_UPDATES = "
    + json.dumps(items, ensure_ascii=False, indent=2)
    + ";\n",
    encoding="utf-8",
)
print(f"Saved {len(items)} SarkariResult discovery updates.")
