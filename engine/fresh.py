"""Freshness: Pinterest treats a pin as fresh only if it has never seen the image before,
and it spots near-duplicates. These checks run on every new pin before it can be approved.

- image: compared with every pin already published (history/pins.json) and with the rest of the week,
  using a perceptual fingerprint of the finished image (layout + shapes + text placement)
- copy: a title or description reused from any earlier pin fails
- pacing: pins to the same product link at least `gap_days` apart (default 2), across all weeks
"""
import json
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORY = os.path.join(ROOT, "history", "pins.json")
NEAR_DUPLICATE = 0.12   # closer than this = the same pin with small tweaks (fail).
# Measured: one word changed 0.06, colours swapped only 0.07; same layout with new words 0.15-0.23 (passes).


def fingerprint(path):
    """Difference hash on a 32 x 32 greyscale copy (1,024 bits), plus a coarse colour signature."""
    im = Image.open(path).convert("L").resize((33, 32), Image.LANCZOS)
    px = list(im.getdata())
    bits = []
    for y in range(32):
        row = px[y * 33:(y + 1) * 33]
        bits += [1 if row[x] > row[x + 1] else 0 for x in range(32)]
    col = Image.open(path).convert("RGB").resize((4, 6), Image.LANCZOS)
    return {"bits": "".join(map(str, bits)), "colour": [list(c) for c in col.getdata()]}


def distance(a, b):
    """0 = identical, 1 = completely different."""
    shape = sum(x != y for x, y in zip(a["bits"], b["bits"])) / len(a["bits"])
    colour = sum(abs(p - q) for ca, cb in zip(a["colour"], b["colour"]) for p, q in zip(ca, cb)) / (24 * 3 * 255)
    return 0.75 * shape + 0.25 * colour


def load_history():
    if os.path.exists(HISTORY):
        return json.load(open(HISTORY, encoding="utf-8"))
    return []


def check(week, reports, gap_days=2, per_week=3):
    issues = []
    history = [h for h in load_history() if h.get("week") != week["week"]]
    prints = {p["id"]: fingerprint(reports[p["id"]]["png"]) for p in week["pins"] if p["id"] in reports}
    # image freshness: against everything published before, and within this week
    for p in week["pins"]:
        f = prints.get(p["id"])
        if not f:
            continue
        for h in history:
            d = distance(f, h["fingerprint"])
            if d < NEAR_DUPLICATE:
                issues.append({"item": p["id"], "level": "fail",
                               "msg": f"design looks like {h['week']} {h['id']} (difference {d:.2f}): Pinterest may not see it as fresh"})
        for q in week["pins"]:
            if week["pins"].index(q) < week["pins"].index(p) and q["id"] in prints:
                d = distance(f, prints[q["id"]])
                if d < NEAR_DUPLICATE:
                    issues.append({"item": p["id"], "level": "fail",
                                   "msg": f"design looks like {q['id']} this week (difference {d:.2f})"})
    # copy freshness against history
    old_titles = {h["title"].strip().lower(): h for h in history}
    old_descs = {h["description"].strip().lower(): h for h in history}
    for p in week["pins"]:
        if p["title"].strip().lower() in old_titles:
            h = old_titles[p["title"].strip().lower()]
            issues.append({"item": p["id"], "level": "fail", "msg": f"same title as {h['week']} {h['id']}"})
        if p["description"].strip().lower() in old_descs:
            h = old_descs[p["description"].strip().lower()]
            issues.append({"item": p["id"], "level": "fail", "msg": f"same description as {h['week']} {h['id']}"})
    # link pacing: every pin has a "when" (YYYY-MM-DD HH:MM, Toronto time). Pins to the same product link
    # (this week and every earlier week) must be at least `gap_days` apart.
    from datetime import date
    def day(p):
        return date.fromisoformat(p["when"][:10]) if p.get("when") else None
    for p in week["pins"]:
        if not p.get("when"):
            issues.append({"item": p["id"], "level": "fail", "msg": "no \"when\" date: every pin gets its own day so the same link isn't posted too close together"})
    dated = [p for p in week["pins"] if p.get("when")] + [h for h in history if h.get("when")]
    for p in week["pins"]:
        if not p.get("when"):
            continue
        for q in dated:
            if q is p or q.get("link") != p["link"]:
                continue
            if q in week["pins"] and week["pins"].index(q) > week["pins"].index(p):
                continue
            gap = abs((day(p) - day(q)).days)
            if gap < gap_days:
                where = q["id"] if q in week["pins"] else f"{q['week']} {q['id']}"
                issues.append({"item": p["id"], "level": "fail",
                               "msg": f"same product link as {where} only {gap} day(s) apart: keep at least {gap_days} days between pins to one link"})
    # at most `per_week` pins to one link in any 7 days (pages that solve one problem get few saves per visitor)
    for p in week["pins"]:
        if not p.get("when"):
            continue
        near = [q for q in dated if q.get("link") == p["link"] and 0 <= (day(p) - day(q)).days <= 6]
        if len(near) > per_week:
            issues.append({"item": p["id"], "level": "fail",
                           "msg": f"{len(near)} pins to this link within 7 days: keep it to {per_week} a week"})
    return issues, prints


def record(week, prints, buffer_ids=None):
    """After scheduling: add this week's pins to the history so future pins are compared with them."""
    history = [h for h in load_history() if h.get("week") != week["week"]]
    for p in week["pins"]:
        history.append({"week": week["week"], "id": p["id"], "title": p["title"], "description": p["description"],
                        "link": p["link"], "board": p.get("board", ""), "when": p.get("when", ""), "fingerprint": prints[p["id"]]})
    os.makedirs(os.path.dirname(HISTORY), exist_ok=True)
    json.dump(history, open(HISTORY, "w", encoding="utf-8"))
