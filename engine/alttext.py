"""Alt text written from what the picture actually shows (Dec 14 triple check: picture, words and alt text must match)."""
CHK_NAMES = ["business account", "keywords", "boards", "pins", "routine"]
KSS = ["write what your buyer would type", "type it into Pinterest search", "check the top pins", "give each pin one main keyword"]
SHOWN = {"tablet": "on a tablet", "fan": "fanned out like cards", "laptop": "on a laptop", "phones": "on a phone screen",
         "card": "on a white card", "clipboard": "on a clipboard", "page": "as a printed page", "browser": "in a browser window",
         "booklet": "open like a booklet"}


def _few(c):
    import layouts6
    return layouts6._few(c)


def what(c, few=False):
    if few:
        c = _few(c)
    k = c["kind"]
    if k == "trk_steps":
        return "the Quick-Start Guide steps for the Pinterest Keyword Tracker"
    if k == "trk_table":
        return "the Pinterest Keyword Tracker table with its top picks marked"
    if k == "trk_chart":
        return "the Pinterest Keyword Tracker trend chart with a January peak"
    if k == "hcs_table":
        n = min(c.get("n", 3), 3)
        return (f"{n} fill-in headlines from the 50-headline swipe file" if c.get("rows") == "swipe"
                else f"{n} fill-in headlines with examples from the free Pin Headline Cheat Sheet")
    if k == "hcs_rules":
        return f"{min(c.get('n', 4), 4)} of the 5 headline rules from the free Pin Headline Cheat Sheet"
    if k == "kss_steps":
        nums = [str(i + 1) for i in c.get("pick", (0, 1, 2))]
        lst = nums[0] if len(nums) == 1 else ", ".join(nums[:-1]) + " and " + nums[-1]
        return ("step " if len(nums) == 1 else "steps ") + lst + " of the free Pinterest Keyword Starter Sheet"
    if k == "kss_sheet":
        return "the keyword worksheet from the free Pinterest Keyword Starter Sheet"
    if k == "chk_page":
        names = [CHK_NAMES[i] for i in list(c.get("secs", [0]))[:2]]
        return "the " + " and ".join(names) + (" sections" if len(names) > 1 else " section") + " of the free Pinterest Setup Checklist"
    if k == "tpl_grid":
        return f"{len(c.get('cards', [])) or 'several'} of the 25 Canva Pinterest pin templates"
    return None


def alt(d):
    f = d["frame"]
    few = f in ("phones", "booklet")
    parts = []
    for key in ("content", "content2"):
        c = d.get(key)
        if isinstance(c, dict):
            if f == "phones" and key == "content2" and c.get("kind") != "tpl_grid":
                continue   # big mode shows one phone
            parts.append(what(c, few))
    if not parts and d.get("cards"):
        parts = [f"{len(d['cards'])} of the 25 Canva Pinterest pin templates"]
    if f == "phones" and d.get("content", {}).get("kind") == "tpl_grid":
        n = sum(len(d[k].get("cards", [])) for k in ("content", "content2") if isinstance(d.get(k), dict))
        parts = [f"{n} of the 25 Canva Pinterest pin templates"]
        return parts[0][0].upper() + parts[0][1:] + " on two phone screens."
    PAIRS = {("the Quick-Start Guide steps for the Pinterest Keyword Tracker", "the Pinterest Keyword Tracker table with its top picks marked"):
                 "the Quick-Start Guide steps and the tracker table from the Pinterest Keyword Tracker",
             ("the Quick-Start Guide steps for the Pinterest Keyword Tracker", "the Pinterest Keyword Tracker trend chart with a January peak"):
                 "the Quick-Start Guide steps and trend chart from the Pinterest Keyword Tracker"}
    if tuple(parts) in PAIRS:
        parts = [PAIRS[tuple(parts)]]
    elif len(parts) == 2 and parts[0].endswith("Starter Sheet") and parts[1].endswith("Starter Sheet"):
        parts = [parts[0].replace(" of the free Pinterest Keyword Starter Sheet", "") + " and the keyword worksheet from the free Pinterest Keyword Starter Sheet"]
    elif len(parts) == 2 and parts[0].endswith("Cheat Sheet") and parts[1].endswith("Cheat Sheet"):
        parts = ["headline rules and fill-in headlines from the free Pin Headline Cheat Sheet"]
    elif len(parts) == 2 and parts[0].endswith("Setup Checklist") and parts[1].endswith("Setup Checklist"):
        parts = ["two pages of the free Pinterest Setup Checklist"]
    s = " beside ".join(p for p in parts if p)
    s = s[0].upper() + s[1:]
    return s + ", " + SHOWN[f] + "."
