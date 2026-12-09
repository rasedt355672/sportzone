import json
import os
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

TOKEN = os.environ.get("FOOTBALL_DATA_TOKEN", "").strip()
OUT = Path("data/matches.json")
OUT.parent.mkdir(parents=True, exist_ok=True)

if not TOKEN:
    print("Missing FOOTBALL_DATA_TOKEN GitHub secret.", file=sys.stderr)
    sys.exit(1)

# football-data.org free access commonly includes selected competitions.
# Fetch a rolling window of matches. API quota/rate limits depend on your plan.
now = datetime.now(timezone.utc)
date_from = (now - timedelta(days=1)).date().isoformat()
date_to = (now + timedelta(days=7)).date().isoformat()
url = f"https://api.football-data.org/v4/matches?dateFrom={date_from}&dateTo={date_to}"
req = Request(url, headers={"X-Auth-Token": TOKEN, "User-Agent": "SportZone-GitHub-Actions/1.0"})

try:
    with urlopen(req, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
except HTTPError as exc:
    detail = exc.read().decode("utf-8", errors="replace")
    print(f"Football API returned HTTP {exc.code}: {detail}", file=sys.stderr)
    sys.exit(1)
except (URLError, TimeoutError) as exc:
    print(f"Could not reach football API: {exc}", file=sys.stderr)
    sys.exit(1)

matches = payload.get("matches", [])
# Keep only fields needed by the public website.
clean = []
for m in matches:
    clean.append({
        "id": m.get("id"),
        "utcDate": m.get("utcDate"),
        "status": m.get("status"),
        "minute": m.get("minute"),
        "stage": m.get("stage"),
        "competition": {
            "name": (m.get("competition") or {}).get("name")
        },
        "homeTeam": {"name": (m.get("homeTeam") or {}).get("name")},
        "awayTeam": {"name": (m.get("awayTeam") or {}).get("name")},
        "score": {
            "fullTime": {
                "home": ((m.get("score") or {}).get("fullTime") or {}).get("home"),
                "away": ((m.get("score") or {}).get("fullTime") or {}).get("away")
            }
        }
    })

result = {
    "source": "Football-data.org",
    "updatedAt": datetime.now(timezone.utc).isoformat(),
    "dateFrom": date_from,
    "dateTo": date_to,
    "matches": clean
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {len(clean)} matches to {OUT}")
