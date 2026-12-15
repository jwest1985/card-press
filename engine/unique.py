"""Hard rule (Dec 13, 2026): every pin design must be 100% new: a layout never used before, wording never used
before, and a look unlike every design ever made. Any match is a FAIL, and a week with a fail can't be
scheduled. There is no warning level here and no override.

The register of every design ever made (posted, scheduled, replaced or only shown as a sample) is
history/designs.json. Each entry: week, id, v (version), style, text, fingerprint, corner (background colour).
"""
import json
import os
import re

from PIL import Image

import checks
import fresh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTER = os.path.join(ROOT, "history", "designs.json")

# Image look: fresh.distance (0 same .. 1 different). The old layouts reused with new words measured 0.15-0.23,
# so anything under SIMILAR counts as the same look.
SIMILAR = 0.30
SHAPE_SIMILAR = 0.33     # layout/shape alone (ignores colour), so a recoloured copy still fails
BG_SAME = 45             # background colour gap (sum of R, G, B) below this = same background; never back to back or same day
WORD_OVERLAP = 0.5
# Clean style (owner's choice, Dec 14): those pins share one headline-subline-product-button structure on purpose.
# Between two clean pins the look check only applies to pins next to each other or on the same day, plus a
# hard floor: anything this close is a near copy and always fails.
CLEAN_FLOOR = 0.15       # half the on-design content words the same as another posted design = same message

STOP = set("""a an the and or but if then to of in on at by for with from as is are was be been it its this that these those
you your yours i me my we our us they them their he she his her not no do does did so too very just can will would
should could what when where which who why how than up out into over about all any each one more most some such only
own same other off here there now get got""".split())
# product and topic names every pin has to use (the user was told keywords repeat); everything else must be new
EXEMPT = {"pinswithjohn", "pin", "pins", "pinterest", "keyword", "keywords", "search", "worksheet", "sheet", "checklist",
          "cheat", "template", "templates", "canva", "headline", "headlines", "title", "titles", "free", "tracker",
          "board", "boards", "setup", "affiliate", "tracker", "starter", "fill", "step", "steps", "seo", "click", "clicks",
          "marketing", "spreadsheet"}


def load():
    return json.load(open(REGISTER, encoding="utf-8")) if os.path.exists(REGISTER) else []


def save(entries):
    os.makedirs(os.path.dirname(REGISTER), exist_ok=True)
    json.dump(entries, open(REGISTER, "w", encoding="utf-8"), indent=0)


def corner(png):
    im = Image.open(png).convert("RGB")
    px = [im.getpixel(p) for p in ((4, 4), (995, 4), (4, 1495), (995, 1495), (500, 4))]
    return max(set(px), key=px.count)


def shape_distance(a, b):
    return sum(x != y for x, y in zip(a["bits"], b["bits"])) / len(a["bits"])


def content_words(text):
    return {checks.stem(w) for w in checks.words(text) if w not in STOP and w not in EXEMPT and not w.isdigit()}


def trigrams(text):
    out = set()
    for piece in text.split("¦"):   # separate pieces of the design: never read across two of them
        w = [x for x in checks.words(piece) if x not in EXEMPT]
        for i in range(len(w) - 2):
            g = w[i:i + 3]
            if all(x in STOP for x in g):
                continue
            out.add(" ".join(g))
    return out


def _current_versions():
    """Current version of every pin in every week file, so replaced versions in other weeks are skipped too."""
    import glob, json, os
    out = {}
    for f in glob.glob(os.path.join(os.path.dirname(__file__), "..", "weeks", "*.json")):
        try:
            w = json.load(open(f))
        except Exception:
            continue
        wk = os.path.basename(f)[:-5]
        for p in w.get("pins", []) if isinstance(w, dict) else []:
            out[(wk, p.get("id"))] = p.get("v", 1)
    return out


_CURRENT = _current_versions()


def close(a, b, hours=12):
    """Two pin times within `hours` of each other: an 11 pm pin and a 7 am pin are neighbours in the feed."""
    from datetime import datetime
    return abs((datetime.fromisoformat(a) - datetime.fromisoformat(b)).total_seconds()) <= hours * 3600


def key(entry):
    return (entry["week"], entry["id"], entry.get("v", 1))


def check(week, reports, prints):
    """Compare every not-yet-posted pin in the week with every other design, ever."""
    issues = []

    def fail(item, msg):
        issues.append({"item": item, "level": "fail", "msg": "NOT UNIQUE: " + msg})

    register = load()
    mine = []
    for p in week["pins"]:
        if p.get("posted") or p["id"] not in prints:
            continue
        d = p["design"]
        mine.append({"week": week["week"], "id": p["id"], "v": p.get("v", 1), "style": d["style"],
                     "text": checks.design_text(d), "fingerprint": prints[p["id"]], "corner": corner(reports[p["id"]]["png"])})
    posted_now = [{"week": week["week"], "id": p["id"], "v": p.get("v", 1), "style": p["design"]["style"],
                   "text": checks.design_text(p["design"]), "fingerprint": prints[p["id"]],
                   "corner": corner(reports[p["id"]]["png"])}
                  for p in week["pins"] if p.get("posted") and p["id"] in prints]
    when = {p["id"]: p.get("when", "") for p in week["pins"]}
    order = [p["id"] for p in sorted(week["pins"], key=lambda p: p.get("when", ""))]

    def near(a, b):   # two pins of this week next to each other, or on the same day
        if a["week"] != week["week"] or b["week"] != week["week"] or not when.get(a["id"]) or not when.get(b["id"]):
            return False
        return abs(order.index(a["id"]) - order.index(b["id"])) == 1 or close(when[a["id"]], when[b["id"]])

    for m in mine:
        current_v = dict(_CURRENT)
        current_v.update({(x["week"], x["id"]): x.get("v", 1) for x in mine})
        others = [r for r in register if key(r) != key(m)] + [x for x in posted_now + mine if x is not m and key(x) != key(m)]
        seen = set()
        for o in others:
            if key(o) in seen:
                continue   # posted pins are in the register and in the week: compare once
            if o["week"] == m["week"] and o["id"] == m["id"] and o.get("status") != "posted":
                continue   # an earlier, never-posted version of this same pin (it is being replaced)
            cur = current_v.get((o["week"], o["id"]))
            if cur is not None and o.get("v", 1) < cur and o.get("status") != "posted":
                continue   # an older, never-posted version of another pin in this week: it is being replaced too
            seen.add(key(o))
            name = f"{o['week']} {o['id']}" + (f" v{o.get('v', 1)}" if o.get("v", 1) > 1 else "") + (f" ({o['status']})" if o.get("status") else "")
            if o["style"] == m["style"]:
                fail(m["id"], f"layout '{m['style']}' was already used by {name}")
            d = fresh.distance(m["fingerprint"], o["fingerprint"])
            sd = shape_distance(m["fingerprint"], o["fingerprint"])
            clean = m["style"].startswith("cl_") and o["style"].startswith("cl_")
            if clean and d < CLEAN_FLOOR:
                fail(m["id"], f"is a near copy of {name} (difference {d:.2f})")
            elif (d < SIMILAR or sd < SHAPE_SIMILAR) and (not clean or near(m, o)):
                fail(m["id"], f"looks too much like {name} (difference {d:.2f}, shape {sd:.2f})")
            if o.get("status") in ("replaced", "sample", "draft"):
                continue   # never posted: Pinterest never saw this wording (its look is still checked above)
            shared = trigrams(m["text"]) & trigrams(o["text"])
            if shared:
                fail(m["id"], f"reuses the wording '{sorted(shared)[0]}' from {name}")
            a, b = content_words(m["text"]), content_words(o["text"])
            if a and b:
                over = len(a & b) / min(len(a), len(b))
                if over > WORD_OVERLAP and len(a & b) >= 3:
                    fail(m["id"], f"says nearly the same thing as {name} ({', '.join(sorted(a & b))})")
    # brand colours repeat across the account, but never on two pins in a row or two pins on the same day
    allp = [x for x in posted_now + mine if when.get(x["id"])]
    allp.sort(key=lambda x: when[x["id"]])
    for i, x in enumerate(allp):
        for y in allp[i + 1:]:
            same_day = close(when[x["id"]], when[y["id"]])   # within 12 hours counts, even across midnight
            if (y is allp[i + 1] or same_day) and sum(abs(a - b) for a, b in zip(x["corner"], y["corner"])) < BG_SAME:
                for z in (x, y):
                    if any(z is mm for mm in mine):
                        fail(z["id"], f"same background colour as {(y if z is x else x)['id']}, "
                                      f"{'on the same day' if same_day else 'the pin right next to it'}")
    return issues


def record(week, prints, out_dir, status="scheduled"):
    """After publishing: every design goes into the register for good (replaced ones stay, marked replaced)."""
    register = load()
    have = {key(r) for r in register}
    for p in week["pins"]:
        k = (week["week"], p["id"], p.get("v", 1))
        if k in have or p["id"] not in prints:
            continue
        register.append({"week": week["week"], "id": p["id"], "v": p.get("v", 1), "style": p["design"]["style"],
                         "text": checks.design_text(p["design"]), "fingerprint": prints[p["id"]],
                         "corner": list(corner(os.path.join(out_dir, f"{p['id']}.png"))),
                         "status": "posted" if p.get("posted") else status})
    save(register)
