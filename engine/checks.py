"""Every check a pin or Threads post must pass before it can be approved.

check_week(week, reports, config) -> list of {"item", "level": "fail"|"warn", "msg"}
A week with any "fail" can't be scheduled.
"""
import re
import hooks  # noqa: E402

HOOK_RULE_FROM = "2027-01-17"           # pins due from the next batch on must name and rotate hook shapes
TITLE_MAX, TITLE_SEEN = 100, 40          # Pinterest: 100 allowed, ~40 seen in the feed
DESC_MAX, DESC_SEEN = 500, 50            # ~50-60 seen before "... more"; keep the first sentence within 50
ALT_MAX = 500
THREADS_MAX, THREADS_SOFT = 500, 300     # Threads allows 500; keep posts short
MIN_TEXT, MIN_HEADLINE = 56, 100         # px on a 1000 x 1500 pin
MAX_CENTRE_OFF = 3                       # px: text inside a shape must sit in its centre

# standing wording rules
BANNED = [
    (r"\betsy\b", "mentions Etsy"),
    (r"free tools? only|only free tools", "'free tools only' wording"),
    (r"\b(in|within|under|over)\s+(an?|one|\d+)\s*(minutes?|mins?|hours?|days?|weeks?|months?)\b", "time expectation"),
    (r"\bovernight\b|\bin no time\b|\binstantly (grow|get)\b", "time expectation"),
    (r"\$\s?\d[\d,]*\s*(/|a|per)\s*(day|week|month|mo|year)|\bincome\b|\bmake money\b|\bearn(ing)?s?\b|\bpassive\b|\bsix[- ]figure",
     "income claim"),
    (r"\bguarantee", "guarantee / over-promise"),
]
THREADS_BANNED = [(r"\b(link )?in (my )?bio\b", "says 'in my bio'")]


def first_sentence(text):
    """What shows before '... more': the description up to the first full stop that ends a thought."""
    m = re.search(r"[.!](\s|$)", text)
    return text[:m.end()].strip() if m else text


def checks_first(ds):
    return first_sentence(ds)


def seen_title(title):
    if len(title) <= TITLE_SEEN:
        return title
    return title[:TITLE_SEEN + 1].rsplit(" ", 1)[0].rstrip(" |-:,")


def contrast(c1, c2):
    def lum(h):
        h = h.lstrip("#")
        rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    a, b = sorted([lum(c1), lum(c2)], reverse=True)
    return (a + 0.05) / (b + 0.05)


def colour_pairs(d):
    """(text colour, background colour, what) for every piece of text on the design."""
    s = d["style"]
    import layouts2
    if s in layouts2.LAYOUTS:
        return layouts2.LAYOUTS[s](d)[2]
    if s == "bold":
        out = [(d["ink"], d["bg"], "headline"), (d["accent"], d["bg"], "accent words")]
        if d.get("button"):
            out.append((d["button_ink"], d["button_bg"], "button"))
        return out
    if s == "hook":
        if d.get("dark"):  # dark hook: the mark is an underline, the words sit on the background
            return [(d["ink"], d["bg"], "headline"), (d["circle_ink"], d["circle_bg"], "circle text")]
        return [(d["ink"], d["bg"], "headline"), (d["ink"], d["mark"], "highlighted line"),
                (d["circle_ink"], d["circle_bg"], "circle text")]
    if s == "pack":
        return [(d["ink"], d["fill"], "badge text"), (d["sub_ink"], d["fill"], "badge subtitle")]
    if s == "editorial":
        return [(d["ink"], d["frame"], "headline"), (d["accent"], d["frame"], "kicker"), (d["sub_ink"], d["frame"], "subtitle"),
                (d.get("handle_ink", d["sub_ink"]), d["bg"], "handle")]
    if s == "myth":
        return [(d["top_ink"], d["top_bg"], "myth"), (d["bottom_ink"], d["bottom_bg"], "fact"),
                (d["myth_pill_ink"], d["myth_pill_bg"], "MYTH label"), (d["fact_pill_ink"], d["fact_pill_bg"], "FACT label"),
                (d.get("handle_ink", d["bottom_ink"]), d["bottom_bg"], "handle")]
    if s == "steps":
        out = [(d["ink"], d["bg"], "headline"), (d["num_ink"], d["num_bg"], "step numbers"), (d["step_ink"], d["bg"], "steps"),
               (d.get("handle_ink", d["ink"]), d["bg"], "handle")]
        if d.get("foot"):
            out.append((d["foot_ink"], d["bg"], "footer"))
        return out
    if s == "ba":
        return [(d["ink"], d["bg"], "headline"), (d["after_ink"], d["after_card"], "after text"), (d["pill_ink"], d["pill_bg"], "labels"),
                (d["sub_ink"], d["bg"], "subtitle"), (d.get("handle_ink", d["ink"]), d["bg"], "handle")]
    return []


def _plain_text(d):
    """Every piece of words in a design, without drawing it (used where the product images aren't available)."""
    out = []
    def walk(v):
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, (list, tuple)):
            for x in v:
                walk(x)
    walk([d.get(k, "") for k in ("head", "sub", "cta", "kicker", "label", "badge")])   # the pin's own words, not the product picture
    return " ".join(t for t in out if not t.startswith("#")).replace("\n", " ")


def design_text(d):
    s = d["style"]
    import layouts2
    if s in layouts2.LAYOUTS:
        try:
            return layouts2.LAYOUTS[s](d)[3]
        except (FileNotFoundError, OSError):
            return _plain_text(d)   # e.g. on GitHub, where the paid product images are deliberately not stored
    if s == "bold":
        return " ".join(t for t, _ in d["lines"]) + " " + d.get("button", "")
    if s == "hook":
        return f"{d['s1']} {d['s2']} {d['circle_text']}"
    if s == "pack":
        return f"{d['num']} {d['title']} {d['sub']}"
    if s == "editorial":
        return f"{d['kicker']} " + " ".join(t for t, _ in d["head"]) + f" {d['sub']}"
    if s == "myth":
        return f"myth {d['myth']} fact {d['fact']}"
    if s == "steps":
        return f"{d['head']} " + " ".join(d["steps"]) + f" {d.get('foot', '')}"
    if s == "ba":
        return f"{d['head']} before after {d['after_text']} {d['sub']}"
    return ""


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def stem(w):
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w


def has_keyword(text, kw):
    """True when every word of the keyword appears in the text (tip = tips, product = products)."""
    have = {stem(w) for w in words(text)}
    return all(stem(w) in have for w in words(kw))


def ngrams(text, n=5):
    w = words(text)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


MARKERS = (b"c2pa", b"jumb", b"XML:com.adobe.xmp", b"DigitalSourceType", b"trainedAlgorithmicMedia", b"Iptc4xmp")


def is_posted(p, tz="America/Toronto"):
    """A pin is posted once Pinterest has it: marked posted, or its time (in the account time zone) has passed.
    Every rule applies to every pin that isn't posted yet, whatever time of day or night it goes out."""
    if p.get("status") == "posted" or p.get("posted"):
        return True
    from datetime import datetime
    from zoneinfo import ZoneInfo
    w = p.get("when")
    if not w:
        return False
    return datetime.fromisoformat(w).replace(tzinfo=ZoneInfo(tz)) <= datetime.now(ZoneInfo(tz))


def mark_posted(week, tz="America/Toronto"):
    for p in week.get("pins", []):
        if is_posted(p, tz):
            p["posted"] = True
    return week


def ai_markers(png):
    """Pinterest reads IPTC/XMP and C2PA metadata to label pins as AI-made. Our pins are drawn by code,
    so their files must carry no such metadata at all."""
    data = open(png, "rb").read()
    return [m.decode() for m in MARKERS if m in data]


def check_week(week, reports, config):
    issues = []

    def add(item, level, msg):
        issues.append({"item": item, "level": level, "msg": msg})

    for pid, r in reports.items():
        found = ai_markers(r["png"]) if r.get("png") else []
        if found:
            add(pid, "fail", f"image file carries AI/edit metadata ({', '.join(found)}): Pinterest may label it AI modified")

    allowed = set(config.get("allowed_links", []))
    boards = config.get("boards", {})
    for p in week.get("pins", []):
        i, t, ds = p["id"], p["title"], p["description"]
        # copy length and what people actually see
        if len(t) > TITLE_MAX:
            add(i, "fail", f"title is {len(t)} characters (max {TITLE_MAX})")
        if len(seen_title(t)) < 25:
            add(i, "warn", f"only '{seen_title(t)}' shows in the feed")
        if len(ds) > DESC_MAX:
            add(i, "fail", f"description is {len(ds)} characters (max {DESC_MAX})")
        # Dec 14 owner rule: the description starts with the keyword and reads as natural sentences
        kw0 = (p.get("keywords") or [""])[0].lower()
        live = not is_posted(p, config.get("timezone", "America/Toronto"))   # already on Pinterest: can't be changed
        if live and kw0 and kw0 not in ds[:DESC_SEEN].lower():
            add(i, "fail", f"description must start with its keyword '{kw0}' (within the first {DESC_SEEN} characters people see)")
        fs = first_sentence(ds)
        if live and len(fs.split()) < 6:
            add(i, "fail", f"first sentence '{fs}' is a fragment: write a natural sentence")
        if live and len(fs) > 150:
            add(i, "fail", f"first sentence is {len(fs)} characters: keep it under 150")
        hw = len(p.get("design", {}).get("head", "").split())
        if live and hw > 6:
            add(i, "fail", f"headline is {hw} words: keep the hook short (6 words at most)")
        # Dec 15 owner rules: titles are plain keyword-first lines with no punctuation;
        # no "clear not clever" style contrast lines anywhere (doesn't read like a person wrote it)
        if live and re.search(r"[^A-Za-z0-9 ]", t):
            add(i, "fail", f"title has punctuation ({''.join(sorted(set(re.findall(r'[^A-Za-z0-9 ]', t))))}): plain words only")
        if live and kw0 and not t.lower().startswith(kw0) and not t.lower().startswith("free " + kw0):
            add(i, "warn", f"title doesn't start with its main keyword '{kw0}'")
        if live:
            every = " ".join([t, ds, design_text(p.get("design", {}))])
            if re.search(r"\bclever\b|\bbeats\b|clear,? not|, not (?:a |your |the )", every, re.I):
                add(i, "fail", "uses a 'clear not clever' style contrast line: say it plainly")
            # Dec 15 owner rule: descriptions start with the keyword and show no AI writing tells
            if kw0 and not ds.lower().startswith(kw0):
                add(i, "fail", f"description must start with its main keyword '{kw0}'")
            tells = re.findall(r"—|–|walks? you through|takes? the guess\w*|\belevate|\bseamless|game[- ]changer|must-have|\bunlock|effortless"
                               r"|\bdelve|\bcrucial|\bpivotal|\bnavigate|it's worth noting|whether you're|look no further|all come back to"
                               r"|made for sellers\.|guide included\.|not just\b", ds, re.I)
            if re.search(r"\bpatterns?\b", every, re.I):
                add(i, "fail", "says 'pattern': call the cheat sheet's fill-in headlines 'hooks'")
            if re.search(r"5[- ]section", every, re.I):
                add(i, "fail", "says '5-section': say 'Free Setup Checklist'")
            if tells:
                add(i, "fail", f"description has AI-sounding wording: {', '.join(sorted(set(t.lower() for t in tells)))}")
        if len(p.get("alt", "")) == 0 or len(p.get("alt", "")) > ALT_MAX:
            add(i, "fail", "alt text missing or too long")
        if p.get("link") not in allowed:
            add(i, "fail", f"link {p.get('link')} isn't one of your product pages in config.json")
        if not p.get("board"):
            add(i, "fail", "no Pinterest board chosen")
        elif boards and p["board"] not in boards:
            add(i, "fail", f"board '{p['board']}' isn't in config.json boards")
        # keywords must actually be used
        kw = [k for k in p.get("keywords", []) if k]
        if not kw:
            add(i, "fail", "no keywords listed")
        lowered = (t + " " + ds).lower()
        if kw and not has_keyword(t, kw[0]) and not has_keyword(checks_first(ds), kw[0]):
            add(i, "warn", f"main keyword '{kw[0]}' isn't in the title or the part of the description people see")
        for k in kw:
            if not has_keyword(lowered, k):
                add(i, "fail", f"keyword '{k}' isn't used in the title or description")
        # wording rules on everything a reader sees
        for where, text in (("title", t), ("description", ds), ("design", design_text(p["design"])), ("alt text", p.get("alt", ""))):
            for pat, why in BANNED:
                if re.search(pat, text, re.I):
                    add(i, "fail", f"{where}: {why}")
        # design measurements from render.py
        r = reports.get(i)
        if not r:
            add(i, "fail", "not drawn yet")
            continue
        for fam, ok in r["fonts"].items():
            if not ok:
                add(i, "fail", f"font {fam} didn't load")
        if r["smallest_text"]["smallest"] < MIN_TEXT:
            add(i, "fail", f"text '{r['smallest_text']['where']}' is {r['smallest_text']['smallest']}px (min {MIN_TEXT}px)")
        st = r["smallest_text"]
        if st.get("product_lines") and st.get("product_smallest", 999) < 26:
            add(i, "fail", f"product text '{st.get('product_where')}' shows at {st.get('product_smallest')}px: too small to read (min 26px)")
        if st.get("product_lines", 0) > 14:
            add(i, "fail", f"product picture has {st['product_lines']} lines of text: too much small text (14 at most)")
        for f in r["fit"].values():
            if f.get("size", 999) < MIN_HEADLINE:
                add(i, "fail", f"headline had to shrink to {f['size']}px to fit (min {MIN_HEADLINE}px): shorten the words")
        for o in r["centre_offsets"]:
            if o["dx"] is None:
                add(i, "fail", f"no text found inside {o['shape']}")
            elif abs(o["dx"]) > MAX_CENTRE_OFF or abs(o["dy"]) > MAX_CENTRE_OFF:
                add(i, "fail", f"text in {o['shape']} is off centre by {o['dx']}, {o['dy']} px")
        if r.get("handle_gap") is not None and r["handle_gap"] < 10:
            add(i, "fail", f"@handle is {r['handle_gap']}px from the circle (needs 10px+)")
        for fg, bg, what in colour_pairs(p["design"]):
            c = contrast(fg, bg)
            if what in ("headline", "subline") and c < 7.0 and not is_posted(p, config.get("timezone", "America/Toronto")):   # owner rule Dec 14: no low-contrast text
                add(i, "fail", f"{what} contrast {c:.1f}:1 blends into the background (needs 7:1 or more)")
            elif c < 3.0:
                add(i, "fail", f"{what} contrast {c:.1f}:1 is too low to read in the feed")
            elif c < 4.5:
                add(i, "warn", f"{what} contrast {c:.1f}:1 (fine for big text, check it at feed size)")

    # Threads posts
    for th in week.get("threads", []):
        i, text = th["id"], th["text"]
        if len(text) > THREADS_MAX:
            add(i, "fail", f"{len(text)} characters (Threads max {THREADS_MAX})")
        elif len(text) > THREADS_SOFT:
            add(i, "warn", f"{len(text)} characters: long for a Threads post")
        for pat, why in BANNED + THREADS_BANNED:
            if re.search(pat, text, re.I):
                add(i, "fail", why)
        for url in re.findall(r"(?:https?://)?payhip\.com/b/\w+", text):
            full = url if url.startswith("http") else "https://" + url
            if full not in allowed:
                add(i, "fail", f"link {url} isn't one of your product pages")

    # repeated wording across the week (5+ words in a row)
    seen = {}
    texts = [(p["id"] + " title", p["title"]) for p in week.get("pins", [])] + \
            [(p["id"] + " description", p["description"]) for p in week.get("pins", [])] + \
            [(t["id"], t["text"]) for t in week.get("threads", [])]
    kw_phrases = {k.lower() for p in week.get("pins", []) for k in p.get("keywords", [])}
    for who, text in texts:
        for g in ngrams(text):
            if any(g in k for k in kw_phrases):
                continue  # a keyword phrase is meant to repeat
            if g in seen and seen[g].split()[0] != who.split()[0]:
                add(who.split()[0], "warn", f"repeats '{g}' from {seen[g]}")
            seen.setdefault(g, who)
    # Dec 15 owner rules: hooks. No swearing anywhere (spelled out or hidden), no banned hook types,
    # and new pins (from the Jan 2027 batch on) name a hook shape and rotate shapes.
    pins_by_time = sorted(week.get("pins", []), key=lambda q: q.get("when", ""))
    for p in pins_by_time:
        if is_posted(p, config.get("timezone", "America/Toronto")):
            continue
        d = p.get("design", {})
        for where, text in (("headline", d.get("head", "")), ("subline", d.get("sub", "")), ("button", d.get("cta", "")),
                            ("title", p["title"]), ("description", p["description"]), ("alt text", p.get("alt", ""))):
            bad = hooks.swear(str(text).replace("\n", " "))
            if bad:
                add(p["id"], "fail", f"{where} has a swear word ('{bad}'): never, spelled out or hidden")
        why = hooks.banned_hook(str(d.get("head", "")).replace("\n", " "))
        if why:
            add(p["id"], "fail", f"headline hook not allowed: {why}")
    new = [p for p in pins_by_time if p.get("when", "") >= HOOK_RULE_FROM and not is_posted(p, config.get("timezone", "America/Toronto"))]
    for p in new:
        if p.get("design", {}).get("hook") not in hooks.SHAPES:
            add(p["id"], "fail", f"design.hook must name its hook shape ({', '.join(hooks.SHAPES)})")
    for a, b in zip(new, new[1:]):
        ha, hb = a.get("design", {}).get("hook"), b.get("design", {}).get("hook")
        if ha and ha == hb:
            add(b["id"], "fail", f"same hook shape '{hb}' as the pin before it ({a['id']}): rotate shapes")
    if len(new) >= 8:
        used = {p.get("design", {}).get("hook") for p in new} - {None}
        if len(used) < 6:
            add(new[0]["id"], "fail", f"batch uses only {len(used)} hook shapes: use at least 6 of the 8")
        top = max((sum(1 for p in new if p.get("design", {}).get("hook") == s), s) for s in hooks.SHAPES)
        if top[0] > max(3, len(new) * 0.25):
            add(new[0]["id"], "fail", f"hook shape '{top[1]}' used {top[0]} times: no shape on more than a quarter of the batch")

    # same first sentence / same title twice
    firsts = [first_sentence(p["description"]).lower() for p in week.get("pins", [])]
    for p in week.get("pins", []):
        if firsts.count(first_sentence(p["description"]).lower()) > 1:
            add(p["id"], "fail", "same opening sentence as another pin")
    return issues
