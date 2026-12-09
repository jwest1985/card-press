"""Free daily check (GitHub Actions): every pin image and product link in the weeks still in use must load.
If anything is broken, a note goes to your phone (ntfy) so you can fix it before Buffer posts it.
Needs the NTFY_TOPIC secret. Reads nothing private and changes nothing.
"""
import glob
import json
import os
import urllib.request
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def loads(url):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "Mozilla/5.0 (pin check)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status == 200
    except Exception:
        return False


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
                                     headers={"Title": f"{len(broken)} pin link(s) broken", "Tags": "warning",
                                              "Click": "https://publish.buffer.com"})
        urllib.request.urlopen(req, timeout=15).read()


if __name__ == "__main__":
    main()
