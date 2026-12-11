import json
import re
from datetime import datetime, date
from pathlib import Path

path = Path("jobs.js")
source = path.read_text(encoding="utf-8")
match = re.search(r"window\\.JOBS\\s*=\\s*(\\[.*?\\])\\s*;", source, re.S)
if not match:
    raise SystemExit("Could not parse window.JOBS in jobs.js; leaving file unchanged.")

# jobs.js is JavaScript, so quote its unquoted object keys before JSON parsing.
array_text = re.sub(
    r"(?m)(\\s)([A-Za-z_$][A-Za-z0-9_$]*)(\\s*:)",
    r'\\1"\\2"\\3',
    match.group(1),
)
jobs = json.loads(array_text)
today = date.today()
kept = []
for job in jobs:
    raw = str(job.get("lastDate", "")).strip()
    try:
        deadline = datetime.strptime(raw, "%d-%m-%Y").date()
    except ValueError:
        kept.append(job)
        continue
    if deadline >= today:
        kept.append(job)

if len(kept) != len(jobs):
    path.write_text(
        "// Automatically maintained: expired dated listings are removed by GitHub Actions.\\n"
        "window.JOBS = " + json.dumps(kept, ensure_ascii=False, indent=2) + ";\\n",
        encoding="utf-8",
    )
    print(f"Removed {len(jobs) - len(kept)} expired listing(s).")
else:
    print("No expired listings found.")
