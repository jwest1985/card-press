"""Hard checks that every pin is one consistent post: design, title, description, alt text and the
product page it links to must all offer the same thing, and follow the outbound-click formula.

Runs on every build. Any "fail" blocks publish.py, so a pin that breaks one piece never reaches Buffer.
The product facts come from products.json (what each product page really gives the buyer).
"""
import json
import os
import re

import checks

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRODUCTS = json.load(open(os.path.join(ROOT, "products.json")))

DESC_MIN, DESC_MAX = 180, 260          # formula: about 220; fail outside this, warn outside 200-240
DESIGN_WORDS_MAX = 20                  # formula: short headline + proof line + button
OFF_NICHE = ["life coach"]   # examples that pointed a pin at a different product; planner, meal prep etc. are fine (buyers sell those)
FREE_OK_ON_PAID = r"free canva account|canva's free plan|free with any google account|free google account"
NEGATIVE = r"\b(stop|mistakes?|never|wrong|nobody|no clicks|invisible|fail(ing)?|waste|problem)\b"


def nums(text):
    return {int(n) for n in re.findall(r"\b\d+\b", text)}


def has(text, phrases):
    t = text.lower()
    return any(re.search(r"\b" + re.escape(p) + r"\b", t) for p in phrases)


def images(d):
    out = []
    for v in d.values():
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str) and x.endswith(".png"):
                out.append(x)
    return out


def check(week):
    issues = []

    def add(i, level, msg):
        issues.append({"item": i, "level": level, "msg": msg})

    for p in week.get("pins", []):
        if p.get("posted"):
            continue   # already on Pinterest: nothing to change
        i, t, ds, alt, d = p["id"], p["title"], p["description"], p.get("alt", ""), p["design"]
        prod = PRODUCTS.get(p.get("link"))
        if not prod:
            add(i, "fail", "consistency: link has no entry in products.json, so nothing can be checked against the product")
            continue
        dt = checks.design_text(d)
        handle = "@pinswithjohn"
        dt_clean = dt.replace(handle, " ").replace("¦", " ")
        everything = {"title": t, "description": ds, "design": dt_clean, "alt text": alt}
        for part in ("head", "sub"):   # pin text is headlines, not sentences: no commas (user rule, Dec 14)
            if "," in str(d.get(part, "")):
                add(i, "fail", f"consistency: the {part} has a comma; pin headlines and sublines never use commas")
        kw = (p.get("keywords") or [""])[0]

        # 1. one main keyword, where people see it
        if kw and not checks.has_keyword(checks.seen_title(t), kw):
            add(i, "fail", f"consistency: main keyword '{kw}' isn't in the part of the title seen in the feed")
        if kw and not checks.has_keyword(checks.first_sentence(ds), kw):
            add(i, "fail", f"consistency: main keyword '{kw}' isn't in the description's first sentence")

        # 2. every piece names the same product
        if not has(ds, prod["is"]):
            add(i, "fail", f"consistency: description never says what it is ({' / '.join(prod['is'])})")
        if not (has(t, prod["is"]) or has(dt_clean, prod["is"])):
            add(i, "fail", f"consistency: neither the title nor the pin says what it is ({' / '.join(prod['is'])})")
        if not (has(alt, prod["is"]) or prod["name"].lower() in alt.lower()):
            add(i, "fail", "consistency: alt text doesn't name the product shown")
        if not has(d.get("head", dt_clean), prod["topic"]):
            add(i, "fail", f"consistency: pin headline isn't about this product's topic ({', '.join(prod['topic'])})")

        # 4. free vs paid
        if prod["free"]:
            if not re.search(r"\bfree\b", t + " " + dt_clean, re.I):
                add(i, "warn", "consistency: free product, but neither the title nor the pin says free")
        else:
            for where, text in everything.items():
                stripped = re.sub(FREE_OK_ON_PAID, "", text, flags=re.I)
                if re.search(r"\bfree\b", stripped, re.I):
                    add(i, "fail", f"consistency: {where} says 'free' but the {prod['name']} is paid")

        # 5. the pin must show THIS product (formula: show what's inside)
        imgs = images(d)
        if not imgs:
            add(i, "fail", "formula: the pin doesn't show the product")
        for im in imgs:
            if im not in prod["assets"]:
                add(i, "fail", f"consistency: image {im} isn't from the {prod['name']}")

        # 6. off-topic examples, wording rules
        for where, text in everything.items():
            for w in OFF_NICHE:
                if w in text.lower():
                    add(i, "fail", f"consistency: {where} mentions '{w}', which is off-topic for Pinterest sellers")
            if re.search(r"(?<!key)\bwords?\b", text, re.I):
                add(i, "fail", f"wording: {where} says 'words'; say 'keywords' when meaning keywords")
            if re.search(r"\b(link )?in (my )?bio\b", text, re.I):
                add(i, "fail", f"wording: {where} says 'in my bio'")

        # 7. formula shape
        if len(ds) < DESC_MIN or len(ds) > DESC_MAX:
            add(i, "fail", f"formula: description is {len(ds)} characters (keep {DESC_MIN}-{DESC_MAX}, about 220)")
        elif len(ds) < 200 or len(ds) > 240:
            add(i, "warn", f"formula: description is {len(ds)} characters (best about 220)")
        n = len(re.findall(r"[A-Za-z0-9+']+", dt_clean))
        if n > DESIGN_WORDS_MAX:
            add(i, "fail", f"formula: {n} words of text on the pin (max {DESIGN_WORDS_MAX}): too much text cuts saves and clicks")
        if re.search(NEGATIVE, d.get("head", ""), re.I):
            add(i, "warn", "formula: headline is negative; positive, result-led headlines get more clicks")
    return issues
