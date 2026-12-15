"""One posting timeline across every batch (Dec 15, 2026).

unique.py compares pins inside one batch file. Batches overlap (one can still be posting while
the next starts), and a pin at 11 pm and one at 7 am are on different dates but right next to
each other in the feed. This check lines up every approved batch by real time in the account's
time zone and compares each not-yet-posted pin in this batch with its neighbours in other batches:

  - the pin right before and right after it (whatever the date or hour)
  - every pin within NEAR_HOURS of it (counts as "the same day", even across midnight)

For each such pair it fails: the same layout, the same background colour, a near copy of the look,
the same product link back to back, and the same hook shape back to back.
"""
import glob
import json
import os
from datetime import datetime
from zoneinfo import ZoneInfo

import checks
import fresh
import unique

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEAR_HOURS = 12


def _dt(when, tz):
    return datetime.fromisoformat(when).replace(tzinfo=ZoneInfo(tz))


def check(week, reports, prints, cfg):
    tz = cfg.get("timezone", "America/Toronto")
    issues = []
    register = {unique.key(r): r for r in unique.load()}
    entries = []
    for path in sorted(glob.glob(os.path.join(ROOT, "weeks", "20*.json"))):
        w = json.load(open(path, encoding="utf-8"))
        if w["week"] == week["week"] or not w.get("approved"):
            continue
        for p in w.get("pins", []):
            if not p.get("when"):
                continue
            r = register.get((w["week"], p["id"], p.get("v", 1)))
            entries.append({"week": w["week"], "id": p["id"], "dt": _dt(p["when"], tz), "link": p.get("link"),
                            "style": p["design"].get("style"), "hook": p["design"].get("hook"),
                            "fp": r.get("fingerprint") if r else None, "corner": r.get("corner") if r else None,
                            "posted": checks.is_posted(p, tz), "mine": False})
    for p in week.get("pins", []):
        if not p.get("when") or p["id"] not in prints:
            continue
        entries.append({"week": week["week"], "id": p["id"], "dt": _dt(p["when"], tz), "link": p.get("link"),
                        "style": p["design"].get("style"), "hook": p["design"].get("hook"),
                        "fp": prints[p["id"]], "corner": list(unique.corner(reports[p["id"]]["png"])),
                        "posted": checks.is_posted(p, tz), "mine": True})
    entries.sort(key=lambda e: e["dt"])

    def fail(e, msg):
        issues.append({"item": e["id"], "level": "fail", "msg": "TIMELINE: " + msg})

    for i, m in enumerate(entries):
        if not m["mine"] or m["posted"]:
            continue
        for j, o in enumerate(entries):
            if o["week"] == m["week"]:
                continue   # same batch: unique.py already compares these
            hours = abs((o["dt"] - m["dt"]).total_seconds()) / 3600
            next_to = abs(i - j) == 1
            if not (next_to or hours <= NEAR_HOURS):
                continue
            where = f"{o['week']} {o['id']} ({o['dt'].strftime('%b %d %I:%M %p')}, " + \
                    ("right next to it" if next_to else f"{hours:.0f} hours apart") + ")"
            if o["style"] and o["style"] == m["style"]:
                fail(m, f"same layout as {where}")
            if o["corner"] and m["corner"] and sum(abs(a - b) for a, b in zip(o["corner"], m["corner"])) < unique.BG_SAME:
                fail(m, f"same background colour as {where}")
            if o["fp"] and m["fp"]:
                d = fresh.distance(m["fp"], o["fp"])
                if d < unique.SIMILAR:
                    fail(m, f"looks too much like {where} (difference {d:.2f})")
            if next_to and o["link"] == m["link"]:
                fail(m, f"same product link back to back with {where}")
            if next_to and m["hook"] and m["hook"] == o["hook"]:
                fail(m, f"same hook shape '{m['hook']}' back to back with {where}")
    return issues
