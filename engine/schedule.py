"""Spread a week's pins over days: each product link gets 3 days a week, never back to back.
Usage: python engine/schedule.py weeks/X.json 2026-12-10"""
import json
import sys
from datetime import date, timedelta

PATTERNS = [[0, 2, 4], [1, 3, 5], [1, 4, 6], [0, 3, 5], [2, 4, 6]]   # each passes the 3-a-week / no back-to-back rule
TIMES = ["09:10", "10:20", "11:35", "13:05", "14:25", "15:40", "19:15", "20:05", "20:50"]


def main(path, start):
    w = json.load(open(path, encoding="utf-8"))
    links = []
    for p in sorted(w["pins"], key=lambda p: p.get("when") or "9999"):
        if p["link"] not in links:
            links.append(p["link"])
    if len(links) > len(PATTERNS):
        sys.exit(f"{len(links)} links but only {len(PATTERNS)} day patterns: add a pattern")
    start = date.fromisoformat(start)
    by_link = {l: [p for p in sorted(w["pins"], key=lambda p: p.get("when") or "9999") if p["link"] == l] for l in links}
    for i, l in enumerate(links):
        days = [wk * 7 + d for wk in range(10) for d in PATTERNS[i]]
        for n, p in enumerate(by_link[l]):
            d = start + timedelta(days=days[n])
            t = p["when"][11:] if p.get("when") else TIMES[(n * 3 + i * 2) % len(TIMES)]
            p["when"] = f"{d.isoformat()} {t}"
    # same day: never two pins in the same layout, never two at the same hour
    w["pins"].sort(key=lambda p: p["when"])
    by_day = {}
    for p in w["pins"]:
        by_day.setdefault(p["when"][:10], []).append(p)
    for d, ps in by_day.items():
        used = set()
        for p in ps:
            while p["when"][11:13] in used:
                p["when"] = p["when"][:11] + TIMES[(TIMES.index(p["when"][11:]) + 1) % len(TIMES)] if p["when"][11:] in TIMES else p["when"][:11] + TIMES[0]
            used.add(p["when"][11:13])
        styles = [p["design"]["style"] for p in ps]
        if len(styles) != len(set(styles)):
            print("same layout twice on", d, [(p["id"], p["design"]["style"]) for p in ps])
    w["pins"].sort(key=lambda p: p["when"])
    json.dump(w, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for d, ps in sorted(by_day.items()):
        print(d, "  ".join(f"{p['when'][11:]} {p['id']}({p['design']['style']})" for p in sorted(ps, key=lambda p: p['when'])))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
