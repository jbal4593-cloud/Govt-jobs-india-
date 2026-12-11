import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from html import unescape
from pathlib import Path

FEED_URL = "https://www.sarkariresult.com/feed_rss.xml"
OUTPUT = Path("sarkariresult-updates.js")

request = urllib.request.Request(
    FEED_URL,
    headers={"User-Agent": "GovtJobsIndia/1.0 (+https://jbal4593-cloud.github.io/Govt-jobs-india-/)"}
)
with urllib.request.urlopen(request, timeout=25) as response:
    payload = response.read()

root = ET.fromstring(payload)
items = []
for item in root.findall(".//item")[:20]:
    title = (item.findtext("title") or "").strip()
    link = (item.findtext("link") or "").strip()
    pub_date = (item.findtext("pubDate") or "").strip()
    description = item.findtext("description") or ""
    description = re.sub(r"<[^>]+>", " ", unescape(description))
    description = re.sub(r"\\s+", " ", description).strip()[:180]
    if title and link.startswith("https://"):
        items.append({
            "title": title[:180],
            "url": link,
            "date": pub_date[:80],
            "summary": description
        })

if not items:
    raise SystemExit("RSS feed returned no usable items; keeping the previous published feed.")

OUTPUT.write_text(
    "window.SARKARIRESULT_UPDATES = " + json.dumps(items, ensure_ascii=False, indent=2) + ";\\n",
    encoding="utf-8"
)
print(f"Saved {len(items)} SarkariResult discovery updates.")
