"""Free daily check (GitHub Actions): every pin image and product link in the weeks still in use must load.
If anything is broken, a note goes to your phone (ntfy) so you can fix it before Buffer posts it.
Needs the NTFY_TOPIC secret. Reads nothing private and changes nothing.
"""
import glob
import json
import os
import urllib.error
import urllib.request
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import checks  # noqa: E402
import consistency  # noqa: E402
AHEAD_HOURS = 36   # every pin posting before tomorrow evening, overnight ones included


def rule_failures():
    """Run every text rule again on every pin due in the next AHEAD_HOURS (titles, descriptions, hooks,
    swear words, keywords, free vs paid...). Nothing here depends on the hour a pin posts."""
    cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
    tz = ZoneInfo(cfg.get("timezone", "America/Toronto"))
    now = datetime.now(tz)
    bad = []
    for path in sorted(glob.glob(os.path.join(ROOT, "weeks", "20*.json"))):
        week = json.load(open(path, encoding="utf-8"))
        if not week.get("approved"):
            continue
        soon = {p["id"] for p in week.get("pins", []) if p.get("when") and
                now <= datetime.fromisoformat(p["when"]).replace(tzinfo=tz) <= now + timedelta(hours=AHEAD_HOURS)}
        if not soon:
            continue
        issues = checks.check_week(week, {p["id"]: {} for p in week["pins"]}, cfg) + consistency.check(week)
        for i in issues:
            if i["level"] == "fail" and i["item"] in soon and i["msg"] != "not drawn yet":   # images were measured at build time
                bad.append(f"{week['week']} {i['item']}: {i['msg']}")
        print(f"{week['week']}: re-checked {len(soon)} pin(s) due in the next {AHEAD_HOURS} hours")
    return bad


def status(url):
    """HTTP status code, or 0 if the site couldn't be reached at all."""
    req = urllib.request.Request(url, method="GET", headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
        "Accept": "text/html,image/png,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def loads(url):
    code = status(url)
    print(f"  {code}  {url}")
    if "raw.githubusercontent.com" in url:
        return code == 200          # our own pin images must load
    # shops often refuse automated visitors (403, 429) even when the page is fine for people:
    # only a page that is really gone (404, 410) or a site that can't be reached counts as broken
    return code not in (0, 404, 410)


def main():
    recent = (date.today() - timedelta(days=21)).isoformat()
    urls = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "weeks", "*.json"))):
        week = json.load(open(path, encoding="utf-8"))
        if not week.get("approved") or week.get("week", "") < recent:
            continue
        for p in week.get("pins", []):
            if p.get("image_url"):
                urls[p["image_url"]] = f"{week['week']} {p['id']} image"
            urls.setdefault(p["link"], f"product page ({week['week']} {p['id']})")
    broken = [what for url, what in urls.items() if not loads(url)]
    for r in rule_failures():
        print("RULE:", r)
        broken.append("Rule broken: " + r)
    print(f"checked {len(urls)} links, {len(broken)} broken")
    for b in broken:
        print("BROKEN:", b)
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if os.environ.get("TEST_ALERT") == "true":
        if not topic:
            raise SystemExit("NTFY_TOPIC secret is missing")
        req = urllib.request.Request(f"https://ntfy.sh/{topic}", method="POST",
                                     data=f"Test alert. Pin checks are set up: {len(urls)} links checked, {len(broken)} broken.".encode(),
                                     headers={"Title": "Pin checks: test alert", "Tags": "white_check_mark"})
        urllib.request.urlopen(req, timeout=15).read()
        print("test alert sent")
    if broken and topic:
        body = "\n".join(broken[:12])
        req = urllib.request.Request(f"https://ntfy.sh/{topic}", data=body.encode(), method="POST",
                                     headers={"Title": f"{len(broken)} pin problem(s) to fix before they post", "Tags": "warning",
                                              "Click": "https://publish.buffer.com"})
        urllib.request.urlopen(req, timeout=15).read()


if __name__ == "__main__":
    main()
