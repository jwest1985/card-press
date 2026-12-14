"""One-off pin layouts (Dec 2026). Every layout is used for ONE pin, ever (unique.py enforces it).

Every pin follows Hook > Problem > Solution > Result:
  hook     the seller's problem or goal in their own words (the biggest text)
  problem  one short line on why it's happening
  result   drawn on the design: what the buyer ends up with (a before -> after taken from inside the product)
  cta      a short button naming the fix (the product)

Colours come from the Pins with John brand palette (THEMES). Two pins in a row never share a background.
Every layout function takes the spec and returns (bg, body_html, colour_pairs, design_text).
Text inside a shape uses ctr(): render.py measures the letters and nudges them to the exact centre.
"""
import html

e = html.escape
H = "@pinswithjohn"

NAVY, CORAL, SUN, MINT, CREAM, TEAL, BLUSH = "#1D2B4F", "#FF7A5C", "#FFD15C", "#CDEFE3", "#FFF6E9", "#1F6F68", "#FFD9CF"
THEMES = {   # bg, ink (main text), accent (highlight text on bg), soft (second text), pill bg, pill ink
    "navy":  dict(bg=NAVY, ink="#FFFFFF", accent=SUN, soft="#CFDBF0", pill=SUN, pill_ink=NAVY),
    "coral": dict(bg=CORAL, ink=NAVY, accent=NAVY, soft=NAVY, pill=NAVY, pill_ink="#FFFFFF"),
    "sun":   dict(bg=SUN, ink=NAVY, accent="#A8321F", soft="#3B4A6B", pill=NAVY, pill_ink=SUN),
    "mint":  dict(bg=MINT, ink=NAVY, accent="#155E57", soft="#3B4A6B", pill=NAVY, pill_ink="#FFFFFF"),
    "cream": dict(bg=CREAM, ink=NAVY, accent="#B13A24", soft="#4A5670", pill=CORAL, pill_ink=NAVY),
    "teal":  dict(bg=TEAL, ink="#FFFFFF", accent="#FFE08A", soft="#E3F2EF", pill=SUN, pill_ink=NAVY),
    "blush": dict(bg=BLUSH, ink=NAVY, accent="#A8321F", soft="#4A5670", pill=NAVY, pill_ink="#FFFFFF"),
}


def th(s):
    return THEMES[s["theme"]]


def br(t):
    return "<br>".join(e(x) for x in t.split("\n"))


def q(css):
    """Font names with spaces are quoted with ' inside a style='...' attribute: escape them."""
    return css.replace("'", "&#39;")


def T(x, y, w, inner, css):
    return f"<div class='abs' style='left:{x}px; top:{y}px; width:{w}px; {q(css)}'>{inner}</div>"


def box(x, y, w, h, css, sid=None, inner=""):
    i = f" id='{sid}'" if sid else ""
    return f"<div{i} class='abs' style='left:{x}px; top:{y}px; width:{w}px; height:{h}px; {q(css)}'>{inner}</div>"


def ctr(sid, x, y, w, h, fill, inner, css="", kind="rect", radius="0"):
    """A plain shape plus text measured into its exact centre."""
    shape = box(x, y, w, h, f"background:{fill}; border-radius:{radius}", sid)
    return shape + (f"<div class='nudge' data-center='{sid}' data-shape='{kind}' style='left:{x}px; top:{y}px; width:{w}px; height:{h}px;"
                    f" display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; {q(css)}'>{inner}</div>")


def fit(fid, x, y, w, size, text, css):
    """Headline that shrinks (never below 100px, checked) until every line fits the width."""
    return (f"<div id='{fid}' class='abs' data-fit='box' data-maxw='{w}' data-maxsize='{size}' data-minsize='100'"
            f" style='left:{x}px; top:{y}px; font-size:{size}px; {q(css)}'>{br(text)}</div>")


def handle(y, ink, x=0, w=1000, align="center", font="700 56px Montserrat"):
    return T(x, y, w, H, f"text-align:{align}; font:{font}; color:{ink}")


def cta(sid, y, text, bg, ink, w=820, x=None, font="800 58px Montserrat"):
    """The call to action: a pill button. Keep the text short (about 20 characters)."""
    x = (1000 - w) // 2 if x is None else x
    return ctr(sid, x, y, w, 124, bg, e(text), f"font:{font}; color:{ink}; white-space:nowrap", radius="62px")


def joined(*parts):
    """Design text, with ¦ between separate pieces so the wording check never reads across two pieces."""
    return " ¦ ".join(p.replace("\n", " ") for p in parts)


def std_pairs(t, *extra):
    return [(t["ink"], t["bg"], "hook"), (t["pill_ink"], t["pill"], "button")] + list(extra)


# 1 ---------------------------------------------------------------- search box: suggestions become your keyword list
def searchbox(s):
    t = th(s)
    rows = "".join(
        f"<div style='display:flex; align-items:center; justify-content:space-between; height:104px; border-top:{'0' if i == 0 else '3px solid #E2E8F0'};"
        f" font:500 56px Inter; color:#2B2F38'><span>{e(x)}</span><span style='font:900 60px Inter; color:#1E7A45'>✓</span></div>"
        for i, x in enumerate(s["suggestions"]))
    body = (fit("h", 70, 60, 860, 112, s["hook"], f"font-family:Inter; font-weight:900; line-height:1.02; color:{t['ink']}")
            + T(70, 300, 860, br(s["problem"]), f"font:500 58px/1.15 Inter; color:{t['soft']}")
            + box(70, 420, 860, 130, "background:#FFFFFF; border-radius:65px; box-shadow:0 6px 0 rgba(29,43,79,.18)")
            + box(125, 455, 46, 46, f"border:9px solid {NAVY}; border-radius:50%")
            + box(162, 497, 30, 9, f"background:{NAVY}; transform:rotate(45deg); transform-origin:left center")
            + T(225, 442, 650, e(s["typed"]) + f"<span style='display:inline-block; width:6px; height:64px; background:{CORAL};"
                " vertical-align:-10px; margin-left:8px'></span>", f"font:700 62px Inter; color:{NAVY}; line-height:86px; white-space:nowrap")
            + box(70, 570, 860, 3 * 104 + 36, "background:#FFFFFF; border-radius:26px; padding:18px 46px", inner=rows)
            + T(70, 970, 860, br(s["result"]), f"font:800 64px/1.12 Inter; color:{t['accent']}; text-align:center")
            + cta("b", 1190, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, t["soft"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), ("#2B2F38", "#FFFFFF", "suggestions"), (t["accent"], t["bg"], "result"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], s["typed"], *s["suggestions"], s["result"], s["cta"])


# 2 ---------------------------------------------------------------- two phones: before / after
def phones(s):
    t = th(s)

    def phone(x, label, after):
        out = box(x, 430, 360, 600, "background:#0B0C10; border-radius:50px") + box(x + 26, 458, 308, 544, "background:#F4F1EA; border-radius:30px")
        out += box(x + 46, 480, 128, 170, "background:#D8D2C4; border-radius:12px") + box(x + 186, 480, 128, 180, "background:#CFC7B6; border-radius:12px")
        if after:
            out += ctr("after", x + 46, 680, 268, 300, SUN, "BIG<br>TEXT", f"font:400 84px/1.0 'Archivo Black'; color:{NAVY}", radius="14px")
        else:
            out += box(x + 46, 680, 268, 300, "background:#9FA7B3; border-radius:14px")
            out += "".join(box(x + 70, 710 + i * 34, 200 - (i % 3) * 40, 12, "background:#E7EAEE; border-radius:6px") for i in range(7))
        out += T(x, 1050, 360, label, f"font:800 56px 'Fira Sans'; color:{t['accent'] if after else t['soft']}; text-align:center; letter-spacing:3px")
        return out
    body = (fit("h", 70, 60, 860, 124, s["hook"], f"font-family:'Fira Sans'; font-weight:900; line-height:1.0; color:{t['ink']}; text-align:center; width:860px")
            + T(60, 330, 880, br(s["problem"]), f"font:500 60px 'Fira Sans'; color:{t['soft']}; text-align:center")
            + phone(110, "BEFORE", False) + phone(530, "AFTER", True)
            + box(482, 700, 0, 0, f"border-top:36px solid transparent; border-bottom:36px solid transparent; border-left:44px solid {t['accent']}")
            + T(60, 1125, 880, br(s["result"]), f"font:800 60px 'Fira Sans'; color:{t['ink']}; text-align:center")
            + cta("b", 1230, s["cta"], t["pill"], t["pill_ink"])
            + handle(1405, t["soft"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (NAVY, SUN, "after pin"), (t["accent"], t["bg"], "AFTER"), (t["soft"], t["bg"], "BEFORE"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], "before after big text", s["result"], s["cta"])


# 3 ---------------------------------------------------------------- chat: question, answer, "done"
def chat(s):
    t = th(s)
    lab = f"font:700 56px 'Source Sans 3'; color:{t['soft']}"
    body = (T(80, 50, 840, "You", lab)
            + ctr("q", 80, 120, 820, 360, "#FFFFFF", br(s["q"]), f"font:700 84px/1.08 Gelasio; color:{NAVY}", radius="54px")
            + box(92, 440, 76, 76, "background:#FFFFFF; transform:rotate(45deg); border-radius:8px")
            + T(100, 530, 820, "Me", lab + "; text-align:right")
            + ctr("a", 100, 600, 820, 300, TEAL, br(s["a"]), "font:700 76px/1.08 Gelasio; color:#FFFFFF", radius="54px")
            + box(832, 860, 76, 76, f"background:{TEAL}; transform:rotate(45deg); border-radius:8px")
            + T(80, 940, 840, "You, after", lab)
            + ctr("r", 80, 1010, 680, 180, SUN, br(s["result"]), f"font:700 62px/1.08 Gelasio; color:{NAVY}", radius="44px")
            + cta("b", 1240, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, t["soft"]))
    pairs = [(NAVY, "#FFFFFF", "question"), ("#FFFFFF", TEAL, "answer"), (NAVY, SUN, "result"), (t["soft"], t["bg"], "labels"),
             (t["pill_ink"], t["pill"], "button")]
    return t["bg"], body, pairs, joined(s["q"], s["a"], s["result"], s["cta"])


# 4 ---------------------------------------------------------------- notepad: mistakes, then before -> after
def notepad(s):
    t = th(s)
    paper, ink, red, green = "#FFFBE6", NAVY, "#B5121B", "#1E7A45"
    lines = "".join(box(60, y, 880, 3, "background:#B9CCE2") for y in range(300, 1160, 92))
    wrong = "".join(f"<div style='margin-bottom:4px'><span style='color:{red}'>✗</span> {e(x)}</div>" for x in s["mistakes"])
    body = (box(40, 40, 920, 1180, f"background:{paper}; border-radius:10px; box-shadow:0 10px 0 rgba(0,0,0,.12)")
            + lines + box(130, 40, 4, 1180, "background:#E5989B")
            + T(160, 70, 780, br(s["hook"]), f"font:700 120px/0.95 Caveat; color:{ink}")
            + T(160, 320, 780, wrong, f"font:700 78px/1.1 Caveat; color:{ink}")
            + T(160, 640, 780, "Before:", f"font:700 64px Caveat; color:{red}")
            + T(160, 705, 780, e(s["before"]), f"font:700 78px Caveat; color:{ink}; text-decoration:line-through; text-decoration-color:{red}")
            + T(160, 820, 780, "After:", f"font:700 64px Caveat; color:{green}")
            + T(160, 885, 780, br(s["after"]), f"font:700 84px/1.0 Caveat; color:{ink}")
            + cta("b", 1265, s["cta"], t["pill"], t["pill_ink"])
            + handle(1410, t["ink"]))
    pairs = [(ink, paper, "notes"), (red, paper, "before label"), (green, paper, "after label"), (t["pill_ink"], t["pill"], "button"),
             (t["ink"], t["bg"], "handle")]
    return t["bg"], body, pairs, joined(s["hook"], *s["mistakes"], "before", s["before"], "after", s["after"], s["cta"])


# 5 ---------------------------------------------------------------- spreadsheet with your top pick marked
def sheet(s):
    t = th(s)
    cols = [("KEYWORD", 360), ("PIN", 220), ("CLICKS", 280)]
    head = "".join(f"<div style='width:{w}px; padding-left:26px; font:800 56px \"Fira Sans\"; color:{NAVY}'>{c}</div>" for c, w in cols)
    rows = ""
    for i, (a, b, c) in enumerate([(220, 120, 110), (230, 110, 230), (180, 150, 70), (240, 120, 140)]):
        top = i == 1
        star = (f"<span style='font:900 60px \"Fira Sans\"; color:#C2412D; margin-right:12px'>★</span>" if top
                else "<span style='display:inline-block; width:58px'></span>")
        rows += (f"<div style='display:flex; align-items:center; height:104px; border-top:3px solid #E3E6E8; background:{'#FFF3C4' if top else '#FFFFFF'}'>"
                 f"<div style='width:360px; padding-left:20px; display:flex; align-items:center'>{star}<div style='width:{a}px; height:24px;"
                 f" background:{'#9AA3B5' if top else '#CCD3D8'}; border-radius:12px'></div></div>"
                 f"<div style='width:220px; padding-left:26px'><div style='width:{b}px; height:24px; background:#CCD3D8; border-radius:12px'></div></div>"
                 f"<div style='width:280px; padding-left:26px'><div style='width:{c}px; height:40px; background:{TEAL if top else '#8FC9C2'}; border-radius:6px'></div></div></div>")
    body = (fit("h", 70, 60, 860, 112, s["hook"], f"font-family:'Archivo Black'; line-height:1.04; color:{t['ink']}")
            + T(70, 430, 860, br(s["problem"]), f"font:700 58px/1.15 Bitter; color:{t['soft']}")
            + box(70, 540, 860, 550, "background:#FFFFFF; border-radius:22px; overflow:hidden",
                  inner=f"<div style='display:flex; align-items:center; height:124px; background:{SUN}'>{head}</div>{rows}")
            + T(70, 1110, 860, br(s["result"]), f"font:800 62px/1.15 Bitter; color:{t['accent']}; text-align:center")
            + cta("b", 1215, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, t["soft"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (NAVY, SUN, "column names"), (t["accent"], t["bg"], "result"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], "keyword pin clicks", s["result"], s["cta"])


# 6 ---------------------------------------------------------------- signpost, ticked off
def signpost(s):
    t = th(s)
    sign_ink, colours, signs = NAVY, [SUN, BLUSH, "#FFFFFF"], ""
    for i, (txt, c) in enumerate(zip(s["signs"], colours)):
        y, left = 440 + i * 210, i % 2 == 0
        x = 100 if left else 390
        tip = (f"<div class='abs' style='left:{x - 64 if left else x + 510}px; top:{y}px; width:0; height:0; border-top:90px solid transparent;"
               f" border-bottom:90px solid transparent; border-{'right' if left else 'left'}:64px solid {c}'></div>")
        signs += tip + ctr(f"s{i}", x, y, 510, 180, c, e(txt), f"font:800 60px/1.05 Inter; color:{sign_ink}; padding:0 16px")
    body = (box(470, 420, 60, 700, "background:#6B4226")
            + box(0, 1080, 1000, 420, f"background:{TEAL}")
            + fit("h", 70, 60, 860, 118, s["hook"], f"font-family:'Archivo Black'; line-height:1.02; color:{t['ink']}")
            + T(70, 330, 860, br(s["problem"]), f"font:700 58px Inter; color:{t['soft']}")
            + signs
            + T(40, 1105, 920, br(s["result"]), "font:900 72px Inter; color:#FFFFFF; text-align:center")
            + cta("b", 1225, s["cta"], SUN, NAVY)
            + handle(1405, "#E3F2EF"))
    pairs = [(t["ink"], t["bg"], "hook"), (t["soft"], t["bg"], "problem"), (sign_ink, SUN, "sign 1"), (sign_ink, BLUSH, "sign 2"),
             (sign_ink, "#FFFFFF", "sign 3"), ("#FFFFFF", TEAL, "result"), (NAVY, SUN, "button"), ("#E3F2EF", TEAL, "handle")]
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], *s["signs"], s["result"], s["cta"])


# 7 ---------------------------------------------------------------- magnifying glass: guessed keyword -> searched keyword
def magnifier(s):
    t = th(s)
    lens = (f"<div style='font:700 56px Bitter; color:#6B7080; text-decoration:line-through; text-decoration-color:#B5121B'>{e(s['guess'])}</div>"
            f"<div style='font:900 70px/1 Bitter; color:#B5121B; margin:6px 0'>↓</div>"
            f"<div style='font:800 64px/1.05 Bitter; color:{NAVY}'>{br(s['found'])} <span style='color:#1E7A45'>✓</span></div>")
    body = (fit("h", 70, 60, 860, 104, s["hook"], f"font-family:Bitter; font-weight:800; line-height:1.03; color:{t['ink']}")
            + T(70, 400, 860, br(s["problem"]), f"font:italic 500 58px/1.15 Bitter; color:{t['soft']}")
            + box(670, 1000, 64, 230, f"background:{NAVY}; border-radius:28px; transform:rotate(-45deg); transform-origin:top center")
            + box(200, 540, 560, 560, f"background:{NAVY}; border-radius:50%")
            + ctr("lens", 236, 576, 488, 488, "#FFFFFF", lens, "padding:0 30px", kind="circle", radius="50%")
            + cta("b", 1200, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, t["ink"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (NAVY, "#FFFFFF", "lens"), ("#6B7080", "#FFFFFF", "crossed-out guess"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], s["guess"], s["found"], s["cta"])


# 8 ---------------------------------------------------------------- photo frames: edit, add link, pin it
def polaroids(s):
    t = th(s)

    def mini(x, y, rot, fill, bar, n, label):
        return (f"<div class='abs' style='left:{x}px; top:{y}px; width:280px; height:420px; background:#FFFFFF; transform:rotate({rot}deg);"
                f" box-shadow:0 10px 24px rgba(0,0,0,.18)'><div style='margin:20px; height:290px; background:{fill}; position:relative'>"
                f"<div style='position:absolute; left:26px; top:36px; width:170px; height:36px; background:{bar}'></div>"
                f"<div style='position:absolute; left:26px; top:90px; width:120px; height:36px; background:{bar}'></div>"
                f"<div style='position:absolute; left:26px; top:200px; width:110px; height:46px; border-radius:23px; background:{bar}'></div></div>"
                f"<div style='text-align:center; font:700 58px/1 Caveat; color:{NAVY}'>{n}. {e(label)}</div></div>")
    steps = s["steps"]
    body = (fit("h", 70, 60, 860, 132, s["hook"], f"font-family:'Crimson Text'; font-weight:700; line-height:0.98; color:{t['ink']}")
            + T(70, 340, 860, br(s["problem"]), f"font:italic 400 64px/1.1 'Crimson Text'; color:{t['soft']}")
            + mini(50, 520, -6, CORAL, "#FFFFFF", 1, steps[0]) + mini(360, 480, 2, TEAL, "#FFFFFF", 2, steps[1])
            + mini(670, 520, 7, SUN, NAVY, 3, steps[2])
            + T(60, 1010, 880, br(s["result"]), f"font:700 66px/1.1 'Crimson Text'; color:{t['ink']}; text-align:center")
            + cta("b", 1200, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, t["ink"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (NAVY, "#FFFFFF", "step labels"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], *steps, s["result"], s["cta"])


# 9 ---------------------------------------------------------------- typewriter card: blank -> filled in
def fillcard(s):
    t = th(s)
    blank = "<span style='display:inline-block; width:130px; border-bottom:7px solid #B3141C; margin:0 6px'></span>"
    body = (fit("h", 70, 60, 860, 120, s["hook"], f"font-family:'Anonymous Pro'; font-weight:700; line-height:1.02; color:{t['ink']}")
            + T(70, 330, 860, br(s["problem"]), f"font:700 58px 'Anonymous Pro'; color:{t['soft']}")
            + box(60, 450, 880, 640, "background:#FFFFFF; border-radius:14px; padding:44px 50px",
                  inner=(f"<div style='font:700 64px/1.2 \"Anonymous Pro\"; color:{NAVY}'>{br(s['blank']).replace('___', blank)}</div>"
                         f"<div style='font:700 80px/1 \"Anonymous Pro\"; color:#B3141C; margin:26px 0'>↓</div>"
                         f"<div style='font:700 68px/1.15 \"Anonymous Pro\"; color:#1E7A45'>{br(s['filled'])}</div>"))
            + cta("b", 1170, s["cta"], t["pill"], t["pill_ink"], font="700 58px 'Anonymous Pro'")
            + handle(1400, t["soft"], font="700 56px 'Anonymous Pro'"))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (NAVY, "#FFFFFF", "fill-in line"), ("#1E7A45", "#FFFFFF", "filled-in example"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], s["blank"].replace("___", " "), s["filled"], s["cta"])


# 10 --------------------------------------------------------------- MISSING poster
def missing(s):
    t = th(s)
    paper, red, ink = "#F2E8CF", "#8B1E1E", "#2B2118"
    body = (box(50, 40, 900, 1290, f"background:{paper}; box-shadow:0 12px 0 rgba(0,0,0,.18)")
            + box(70, 60, 860, 1250, f"border:4px solid {red}")
            + fit("m", 100, 85, 800, 170, s["big"], f"font-family:'Archivo Black'; color:{red}; letter-spacing:4px")
            + T(80, 280, 840, br(s["hook"]), f"font:700 76px/1.05 Cardo; color:{ink}; text-align:center")
            + box(330, 470, 340, 330, f"border:7px dashed {red}; border-radius:6px")
            + ctr("frame", 346, 486, 308, 298, "#E6D8B5", "?", f"font:700 220px/1 Cardo; color:{red}")
            + T(80, 825, 840, br(s["problem"]), f"font:italic 400 66px/1.1 Cardo; color:{ink}; text-align:center")
            + T(80, 935, 840, br(s["result"]), f"font:700 64px/1.1 Cardo; color:{red}; text-align:center")
            + cta("b", 1140, s["cta"], red, "#FFFFFF", w=760, font="700 62px Cardo")
            + handle(1395, t["ink"]))
    pairs = [(red, paper, "MISSING"), (ink, paper, "question"), (red, "#E6D8B5", "question mark"), (red, paper, "result"),
             ("#FFFFFF", red, "button"), (t["ink"], t["bg"], "handle")]
    return t["bg"], body, pairs, joined(s["big"], s["hook"], s["problem"], s["result"], s["cta"])


# 11 --------------------------------------------------------------- clipboard: every box ticked
def clipboard(s):
    t = th(s)
    ink, tick, red = NAVY, "#1E7A45", "#C2412D"
    items = ""
    for x in s["items"]:
        mark = (f"<div style='width:66px; height:66px; border:7px solid {tick}; border-radius:12px; flex:none; display:flex;"
                f" align-items:center; justify-content:center; font:900 56px Roboto; color:{tick}'>✓</div>")
        items += f"<div style='display:flex; align-items:center; gap:30px; height:86px'>{mark}<div style='font:700 58px Roboto; color:{ink}'>{e(x)}</div></div>"
    group = (box(110, 160, 780, 1130, "background:#C08552; border-radius:34px")
             + box(150, 240, 700, 1010, "background:#FFFFFF; border-radius:8px")
             + box(360, 130, 280, 120, "background:#B8B8C0; border-radius:22px")
             + box(450, 110, 100, 60, "background:#8E8E99; border-radius:30px 30px 0 0")
             + fit("h", 200, 290, 600, 112, s["hook"], f"font-family:Roboto; font-weight:900; line-height:1.0; color:{ink}")
             + T(200, 640, 620, br(s["problem"]), "font:italic 500 56px/1.1 Roboto; color:#4A5670")
             + T(200, 720, 620, items, "")
             + T(200, 1160, 620, br(s["result"]), f"font:900 62px Roboto; color:{red}"))
    body = (f"<div class='abs' style='left:-20px; top:-40px; width:1000px; height:1500px; transform:rotate(-4deg)'>{group}</div>"
            + cta("b", 1335, s["cta"], t["pill"], t["pill_ink"], w=760))
    pairs = [(ink, "#FFFFFF", "checklist"), ("#4A5670", "#FFFFFF", "problem"), (red, "#FFFFFF", "result"), (t["pill_ink"], t["pill"], "button")]
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], *s["items"], s["result"], s["cta"])


# 12 --------------------------------------------------------------- eye chart
def eyechart(s):
    t = th(s)
    ink, grey = "#111111", "#555555"
    sizes, y, rows = [230, 170, 120, 92], 120, ""
    for i, (txt, sz) in enumerate(zip(s["chart"], sizes), 1):
        rows += (T(150, y + sz * 0.25, 70, str(i), f"font:600 56px 'Source Sans 3'; color:{grey}")
                 + T(220, y, 640, e(txt), f"font:900 {sz}px/1.0 'Source Sans 3'; color:{ink}; text-align:center; letter-spacing:{sz // 20}px"))
        y += int(sz * 1.08) + 28
    body = (box(110, 70, 780, 860, "background:#FFFFFF; border:14px solid #2B2B2B; border-radius:6px")
            + box(470, 24, 60, 60, "background:#2B2B2B; border-radius:50%")
            + rows
            + T(60, 960, 880, br(s["result"]), f"font:800 66px/1.15 'Source Sans 3'; color:{t['ink']}; text-align:center")
            + cta("b", 1200, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, t["soft"]))
    pairs = [(ink, "#FFFFFF", "chart"), (grey, "#FFFFFF", "line numbers"), (t["ink"], t["bg"], "result"), (t["pill_ink"], t["pill"], "button"),
             (t["soft"], t["bg"], "handle")]
    return t["bg"], body, pairs, joined(*s["chart"], s["result"], s["cta"])


# 13 --------------------------------------------------------------- keyboard keys
def keycaps(s):
    t = th(s)
    keys, size, gap = "", 132, 17
    x0 = (1000 - (len(s["keys"]) * size + (len(s["keys"]) - 1) * gap)) // 2
    for i, ch in enumerate(s["keys"]):
        x = x0 + i * (size + gap)
        keys += box(x, 618, size, size, "background:#8D8D96; border-radius:24px")
        keys += ctr(f"k{i}", x, 600, size, size, "#F2F2F2", e(ch), f"font:700 78px Inter; color:{NAVY}", radius="24px")
    body = (fit("h", 70, 60, 860, 124, s["hook"], f"font-family:Inter; font-weight:900; line-height:1.0; color:{t['ink']}")
            + T(70, 460, 860, br(s["problem"]), f"font:500 58px Inter; color:{t['soft']}")
            + keys
            + T(70, 820, 860, br(s["steps"]), f"font:500 62px/1.2 Inter; color:{t['ink']}; text-align:center")
            + T(70, 1000, 860, br(s["result"]), f"font:800 66px/1.12 Inter; color:{t['accent']}; text-align:center")
            + cta("b", 1200, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, t["soft"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (NAVY, "#F2F2F2", "keys"), (t["accent"], t["bg"], "result"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], s["keys"], s["steps"], s["result"], s["cta"])


# 14 --------------------------------------------------------------- newspaper front page with before / after
def newspaper(s):
    t = th(s)
    ink, grey, red, green = "#111111", "#4A4A4A", "#B13A24", "#1E7A45"
    body = (T(40, 50, 920, e(s["mast"]), f"font:700 100px/1 Cardo; color:{ink}; text-align:center")
            + box(70, 175, 860, 6, f"background:{ink}") + box(70, 189, 860, 2, f"background:{ink}")
            + T(70, 205, 860, e(s["dateline"]), f"font:600 56px 'Source Sans 3'; color:{grey}; text-align:center; letter-spacing:3px")
            + box(70, 285, 860, 2, f"background:{ink}")
            + fit("h", 70, 320, 860, 132, s["hook"], f"font-family:'Crimson Text'; font-weight:700; line-height:0.98; color:{ink}")
            + T(70, 600, 860, br(s["problem"]), f"font:italic 400 64px 'Crimson Text'; color:{grey}")
            + box(70, 700, 860, 440, "background:#FFFFFF; border:4px solid #111111",
                  inner=(f"<div style='padding:26px 40px 0; font:600 56px \"Source Sans 3\"; color:{red}; letter-spacing:2px'>BEFORE</div>"
                         f"<div style='padding:0 40px; font:400 66px/1.1 \"Crimson Text\"; color:{grey}; text-decoration:line-through'>{e(s['before'])}</div>"
                         f"<div style='padding:24px 40px 0; font:600 56px \"Source Sans 3\"; color:{green}; letter-spacing:2px'>AFTER</div>"
                         f"<div style='padding:0 40px; font:700 62px/1.02 \"Crimson Text\"; color:{ink}'>{br(s['after'])}</div>"))
            + cta("b", 1190, s["cta"], t["pill"], t["pill_ink"], font="700 62px 'Crimson Text'")
            + handle(1400, grey))
    pairs = [(ink, t["bg"], "masthead and headline"), (grey, t["bg"], "dateline"), (red, "#FFFFFF", "before label"),
             (grey, "#FFFFFF", "before"), (green, "#FFFFFF", "after label"), (ink, "#FFFFFF", "after"), (t["pill_ink"], t["pill"], "button")]
    return t["bg"], body, pairs, joined(s["mast"], s["dateline"], s["hook"], s["problem"], "before", s["before"], "after", s["after"], s["cta"])


# 15 --------------------------------------------------------------- receipt: missing item, then fixed
def receipt(s):
    t = th(s)
    ink, red, green = "#1B1B1B", "#B00020", "#1E7A45"
    zig = "".join(f"<div class='abs' style='left:{120 + i * 40}px; top:1175px; width:0; height:0; border-left:20px solid transparent;"
                  f" border-right:20px solid transparent; border-top:30px solid #FFFFFF'></div>" for i in range(19))
    row = lambda a, b, c: f"<div style='display:flex; justify-content:space-between; margin:8px 0; color:{c}'><span>{e(a)}</span><span>{e(b)}</span></div>"
    dash = "<div style='border-top:5px dashed #1B1B1B; margin:34px 0'></div>"
    rows = "".join(row(a, b, red if bad else ink) for a, b, bad in s["lines"])
    inner = (f"<div style='font:700 62px/1.15 \"Courier Prime\"; color:{ink}'>"
             f"<div style='text-align:center; font-size:76px'>{br(s['hook'])}</div>{dash}{rows}{dash}"
             f"<div style='text-align:center; color:{green}'>FIXED:</div>{row(s['fix'][0], s['fix'][1], green)}"
             f"<div style='text-align:center; margin-top:16px'>{br(s['result'])}</div></div>")
    body = (box(120, 60, 760, 1120, "background:#FFFFFF; padding:52px 54px", inner=inner) + zig
            + cta("b", 1240, s["cta"], t["pill"], t["pill_ink"], font="700 58px 'Courier Prime'")
            + handle(1405, t["ink"], font="700 56px 'Courier Prime'"))
    pairs = [(ink, "#FFFFFF", "receipt"), (red, "#FFFFFF", "missing line"), (green, "#FFFFFF", "fixed line"), (t["pill_ink"], t["pill"], "button"),
             (t["ink"], t["bg"], "handle")]
    return t["bg"], body, pairs, joined(s["hook"], *[f"{a} {b}" for a, b, _ in s["lines"]], "fixed", *s["fix"], s["result"], s["cta"])


# 16 --------------------------------------------------------------- bullseye
def bullseye(s):
    t = th(s)
    red = "#D62828"
    cx, cy = 500, 720
    rings = "".join(box(cx - r, cy - r, 2 * r, 2 * r, f"background:{c}; border-radius:50%") for r, c in [(330, red), (255, "#FFFFFF"), (180, red)])
    body = (fit("h", 70, 60, 860, 120, s["hook"], f"font-family:'Fira Sans'; font-weight:900; line-height:1.0; color:{t['ink']}; text-align:center; width:860px")
            + T(60, 300, 880, br(s["problem"]), f"font:500 60px 'Fira Sans'; color:{t['soft']}; text-align:center")
            + rings
            + ctr("eye", cx - 120, cy - 120, 240, 240, "#FFFFFF", e(s["centre"]), f"font:400 84px 'Archivo Black'; color:{red}", kind="circle", radius="50%")
            + T(60, 1070, 880, br(s["result"]), f"font:800 62px/1.12 'Fira Sans'; color:{t['accent']}; text-align:center")
            + cta("b", 1230, s["cta"], t["pill"], t["pill_ink"])
            + handle(1405, t["soft"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (red, "#FFFFFF", "centre word"), (t["accent"], t["bg"], "result"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], s["centre"], s["result"], s["cta"])


# 17 --------------------------------------------------------------- type size: before / after
def typesize(s):
    t = th(s)
    ink = t["ink"]
    ticks = "".join(box(80 if i % 5 else 60, 470 + i * 26, 60 if i % 5 else 80, 6, f"background:{t['bg']}") for i in range(26))
    body = (fit("h", 70, 60, 860, 128, s["hook"], f"font-family:Inter; font-weight:900; line-height:0.98; color:{ink}")
            + T(70, 330, 860, br(s["problem"]), f"font:500 58px Inter; color:{t['soft']}")
            + box(50, 450, 110, 700, f"background:{ink}; border-radius:10px") + ticks
            + T(190, 640, 220, "BEFORE", f"font:800 56px Inter; color:{t['soft']}; text-align:center")
            + T(190, 740, 220, "Aa", f"font:900 66px/1 Bitter; color:{ink}; text-align:center")
            + T(420, 440, 560, "AFTER", f"font:800 56px Inter; color:{ink}; text-align:center")
            + T(420, 510, 560, "Aa", f"font:900 380px/1 Bitter; color:{ink}; text-align:center")
            + box(190, 930, 780, 6, f"background:{ink}")
            + T(190, 970, 780, br(s["result"]), f"font:800 64px/1.12 Inter; color:{ink}; text-align:center")
            + cta("b", 1220, s["cta"], t["pill"], t["pill_ink"])
            + handle(1400, ink))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem and before label"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], "before after", s["result"], s["cta"])


# 18 --------------------------------------------------------------- boarding pass
def ticket(s):
    t = th(s)
    card, band, ink, grey, green = CREAM, CORAL, NAVY, "#4B5B63", "#1E7A45"
    f = lambda lab, val, x, y, w, c=ink: (T(x, y, w, e(lab), f"font:700 56px Bitter; color:{grey}; letter-spacing:2px")
                                           + T(x, y + 62, w, br(val), f"font:800 68px/1.04 Bitter; color:{c}"))
    body = (fit("h", 70, 60, 860, 116, s["hook"], f"font-family:Bitter; font-weight:800; line-height:1.03; color:{t['ink']}")
            + box(70, 340, 860, 840, f"background:{card}; border-radius:36px; overflow:hidden",
                  inner=f"<div style='height:124px; background:{band}'></div>")
            + T(70, 370, 860, e(s["band"]), f"font:800 62px Bitter; color:{NAVY}; text-align:center; letter-spacing:6px")
            + f("FROM", s["from"], 130, 500, 740) + f("TO", s["to"], 130, 730, 740, green)
            + box(110, 975, 780, 0, "border-top:6px dashed #9AA5AB")
            + box(40, 945, 60, 60, f"background:{t['bg']}; border-radius:50%") + box(900, 945, 60, 60, f"background:{t['bg']}; border-radius:50%")
            + f(s["guide_label"], s["guide"], 130, 1010, 740)
            + cta("b", 1240, s["cta"], t["pill"], t["pill_ink"])
            + handle(1405, t["soft"]))
    pairs = [(t["ink"], t["bg"], "hook"), (NAVY, band, "band"), (ink, card, "ticket"), (grey, card, "labels"), (green, card, "result"),
             (t["pill_ink"], t["pill"], "button"), (t["soft"], t["bg"], "handle")]
    return t["bg"], body, pairs, joined(s["hook"], s["band"], s["from"], s["to"], s["guide_label"], s["guide"], s["cta"])


# 19 --------------------------------------------------------------- stats card full of zeros
def bigzero(s):
    t = th(s)
    rows = "".join(f"<div style='display:flex; justify-content:space-between; align-items:center; height:120px; border-top:{'0' if i == 0 else '3px solid #E6E9EF'}'>"
                   f"<span style='font:500 58px Roboto; color:#4A5670'>{e(lab)}</span><span style='font:900 92px Roboto; color:#C2412D'>0</span></div>"
                   for i, lab in enumerate(s["stats"]))
    body = (fit("h", 70, 60, 860, 120, s["hook"], f"font-family:Roboto; font-weight:900; line-height:1.0; color:{t['ink']}")
            + box(70, 340, 860, 470, "background:#FFFFFF; border-radius:28px; padding:24px 50px; box-shadow:0 10px 0 rgba(29,43,79,.12)",
                  inner=f"<div style='font:700 56px Roboto; color:{NAVY}; margin-bottom:10px'>{e(s['card'])}</div>{rows}")
            + T(60, 850, 880, br(s["problem"]), f"font:500 62px/1.15 Roboto; color:{t['soft']}; text-align:center")
            + T(60, 1010, 880, br(s["result"]), f"font:800 68px/1.1 Roboto; color:{t['accent']}; text-align:center")
            + cta("b", 1220, s["cta"], t["pill"], t["pill_ink"])
            + handle(1405, t["soft"]))
    pairs = std_pairs(t, (NAVY, "#FFFFFF", "card title"), ("#4A5670", "#FFFFFF", "stat names"), ("#C2412D", "#FFFFFF", "zeros"),
                      (t["soft"], t["bg"], "problem"), (t["accent"], t["bg"], "result"))
    return t["bg"], body, pairs, joined(s["hook"], s["card"], *s["stats"], s["problem"], s["result"], s["cta"])


# 20 --------------------------------------------------------------- sticky notes: idea -> formula -> filled in -> pinned
def stickies(s):
    t = th(s)
    spots = [(70, 80, CORAL), (530, 150, "#FFFFFF"), (70, 620, SUN), (530, 690, MINT)]
    notes = ""
    for i, ((x, y, c), txt) in enumerate(zip(spots, s["notes"])):
        size = 92 if i == 0 else (64 if ("___" in txt or len(txt) > 30) else 84)
        notes += box(x + 10, y + 14, 400, 400, "background:rgba(29,43,79,.18)")
        notes += ctr(f"n{i}", x, y, 400, 400, c, br(txt).replace("___", "____"), f"font:700 {size}px/1.05 Caveat; color:{NAVY}; padding:0 26px")
        notes += box(x + 182, y - 44, 36, 36, f"background:{NAVY}; border-radius:50%")
    arrows = (T(470, 300, 60, "→", f"font:900 72px Inter; color:{NAVY}") + T(470, 860, 60, "→", f"font:900 72px Inter; color:{NAVY}")
              + T(470, 560, 60, "↙", f"font:900 72px Inter; color:{NAVY}"))
    body = (notes + arrows
            + cta("b", 1210, s["cta"], t["pill"], t["pill_ink"])
            + handle(1395, t["ink"]))
    pairs = [(NAVY, c, f"note {i + 1}") for i, (_, _, c) in enumerate(spots)] + [(t["pill_ink"], t["pill"], "button"), (t["ink"], t["bg"], "handle"),
                                                                              (NAVY, t["bg"], "arrows")]
    return t["bg"], body, pairs, joined(*s["notes"], s["cta"])


# 21 --------------------------------------------------------------- staircase to the result
def staircase(s):
    t = th(s)
    fills = ["#9FD3C7", "#5FAFA3", TEAL, "#174F4A", NAVY]
    inks = [NAVY, NAVY, "#FFFFFF", "#FFFFFF", "#FFFFFF"]
    steps = ""
    for i in range(5):
        h = 220 + i * 125
        x, y = 60 + i * 178, 1230 - h
        steps += ctr(f"st{i}", x, y, 170, h, fills[i], str(i + 1), f"font:900 100px 'Fira Sans'; color:{inks[i]}", radius="10px 10px 0 0")
    body = (fit("h", 60, 60, 880, 108, s["hook"], f"font-family:'Fira Sans'; font-weight:900; line-height:1.02; color:{t['ink']}")
            + T(60, 300, 600, br(s["problem"]), f"font:500 60px/1.1 'Fira Sans'; color:{t['soft']}")
            + T(60, 470, 560, br(s["result"]), f"font:900 66px/1.05 'Fira Sans'; color:{t['accent']}")
            + steps + box(0, 1230, 1000, 270, f"background:{NAVY}")
            + cta("b", 1262, s["cta"], SUN, NAVY)
            + handle(1414, "#CFDBF0", font="700 56px 'Fira Sans'"))
    pairs = [(t["ink"], t["bg"], "hook"), (t["soft"], t["bg"], "problem"), (t["accent"], t["bg"], "result"), (NAVY, SUN, "button")] + \
            [(inks[i], fills[i], f"step {i + 1}") for i in range(5)]
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], s["result"], "1 2 3 4 5", s["cta"])


# 22 --------------------------------------------------------------- labelled pin diagram
def anatomy(s):
    t = th(s)
    pill = NAVY
    body = (fit("h", 70, 60, 860, 114, s["hook"], f"font-family:Gelasio; font-weight:700; line-height:1.0; color:{t['ink']}")
            + T(70, 420, 860, br(s["problem"]), f"font:italic 500 58px Gelasio; color:{t['soft']}")
            + box(80, 530, 340, 560, f"background:#FFFFFF; border:8px solid {pill}; border-radius:28px")
            + box(116, 566, 268, 300, "background:#DCE3F0; border-radius:14px")
            + box(116, 900, 220, 26, "background:#9AA3B5; border-radius:13px") + box(116, 950, 170, 26, "background:#9AA3B5; border-radius:13px")
            + box(116, 1010, 240, 26, "background:#C9D0DD; border-radius:13px")
            + box(420, 600, 20, 6, f"background:{pill}") + box(360, 812, 80, 6, f"background:{pill}") + box(420, 1022, 20, 6, f"background:{pill}")
            + "".join(ctr(f"l{i}", 440, 540 + i * 212, 520, 124, pill, e(lab), "font:800 56px Montserrat; color:#FFFFFF", radius="62px")
                      for i, lab in enumerate(s["labels"]))
            + T(70, 1110, 860, br(s["result"]), f"font:700 62px/1.1 Gelasio; color:{t['accent']}; text-align:center")
            + cta("b", 1230, s["cta"], t["pill"], t["pill_ink"])
            + handle(1405, t["soft"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), ("#FFFFFF", pill, "labels"), (t["accent"], t["bg"], "result"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], *s["labels"], s["result"], s["cta"])


# 23 --------------------------------------------------------------- gift box
def giftbox(s):
    t = th(s)
    body = (fit("h", 70, 50, 860, 104, s["hook"], f"font-family:Inter; font-weight:900; line-height:1.0; color:{t['ink']}; text-align:center; width:860px")
            + box(230, 470, 540, 120, "background:#A0123A; border-radius:12px")
            + box(260, 590, 480, 380, "background:#C9184A")
            + box(465, 470, 70, 500, f"background:{SUN}")
            + box(390, 385, 100, 100, f"border:18px solid {SUN}; border-radius:50% 50% 0 50%; transform:rotate(10deg)")
            + box(510, 385, 100, 100, f"border:18px solid {SUN}; border-radius:50% 50% 50% 0; transform:rotate(-10deg)")
            + ctr("tag", 320, 680, 360, 200, "#FFFFFF", br(s["tag"]), f"font:400 80px/1.0 'Archivo Black'; color:{NAVY}", radius="24px")
            + T(60, 1010, 880, br(s["result"]), f"font:700 62px/1.18 Inter; color:{t['accent']}; text-align:center")
            + cta("b", 1220, s["cta"], t["pill"], t["pill_ink"])
            + handle(1405, t["soft"]))
    pairs = std_pairs(t, (NAVY, "#FFFFFF", "tag"), (t["accent"], t["bg"], "result"), (t["soft"], t["bg"], "handle"))
    return t["bg"], body, pairs, joined(s["hook"], s["tag"], s["result"], s["cta"])


# 24 --------------------------------------------------------------- tall number band
def bignumber(s):
    t = th(s)
    band, ink = NAVY, t["ink"]
    body = (ctr("band", 0, 0, 400, 1500, band, e(s["num"]), "font:400 280px/1 'Archivo Black'; color:#FFFFFF; letter-spacing:-12px")
            + T(450, 70, 510, br(s["hook"]), f"font:800 88px/1.02 'Source Sans 3'; color:{ink}")
            + T(450, 470, 510, br(s["blank"]).replace("___", "____"), f"font:600 62px/1.08 'Source Sans 3'; color:{t['soft']}")
            + T(450, 620, 510, "↓", f"font:900 80px/1 'Source Sans 3'; color:{t['accent']}")
            + T(450, 720, 510, br(s["filled"]), f"font:800 66px/1.05 'Source Sans 3'; color:{t['accent']}")
            + cta("b", 1150, s["cta"], t["pill"], t["pill_ink"], w=510, x=450, font="800 58px 'Source Sans 3'")
            + handle(1370, ink, x=450, w=510, align="left"))
    pairs = [("#FFFFFF", band, "number"), (ink, t["bg"], "hook"), (t["soft"], t["bg"], "formula"), (t["accent"], t["bg"], "filled in"),
             (t["pill_ink"], t["pill"], "button")]
    return t["bg"], body, pairs, joined(s["num"], s["hook"], s["blank"].replace("___", " "), s["filled"], s["cta"])


# 25 --------------------------------------------------------------- browser: your pin in the search results
def browser(s):
    t = th(s)
    dots = "".join(box(110 + i * 50, 490, 30, 30, f"background:{c}; border-radius:50%") for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]))
    tiles = ""
    for i in range(3):
        x = 110 + i * 270
        if i == 1:
            tiles += ctr("you", x, 740, 240, 300, CORAL, "YOUR<br>PIN", f"font:900 60px/1.05 Roboto; color:{NAVY}", radius="16px")
        else:
            tiles += box(x, 740, 240, 300, "background:#D9DEE6; border-radius:16px")
    body = (fit("h", 70, 60, 860, 116, s["hook"], f"font-family:Roboto; font-weight:900; line-height:1.02; color:{t['ink']}")
            + T(70, 320, 860, br(s["problem"]), f"font:500 58px/1.15 Roboto; color:{t['soft']}")
            + box(60, 460, 880, 620, "background:#FFFFFF; border-radius:26px; overflow:hidden; box-shadow:0 14px 0 rgba(29,43,79,.15)",
                  inner="<div style='height:94px; background:#E4E8EE'></div>")
            + dots
            + box(110, 580, 780, 110, "background:#EEF2F6; border-radius:55px")
            + box(150, 610, 40, 40, f"border:8px solid {NAVY}; border-radius:50%")
            + T(230, 590, 640, e(s["typed"]), f"font:500 58px/90px Roboto; color:{NAVY}")
            + tiles
            + T(60, 1120, 880, br(s["result"]), f"font:800 62px/1.1 Roboto; color:{t['accent']}; text-align:center")
            + cta("b", 1235, s["cta"], t["pill"], t["pill_ink"])
            + handle(1405, t["soft"]))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (NAVY, "#EEF2F6", "search"), (NAVY, CORAL, "your pin"), (t["accent"], t["bg"], "result"))
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], s["typed"], "your pin", s["result"], s["cta"])


# 26 --------------------------------------------------------------- traffic light: red problem, amber fix, green result
def trafficlight(s):
    t = th(s)
    ink = t["ink"]
    lamps = [("#E63946", 0), ("#F4A300", 1), ("#2DB36A", 2)]
    body = (fit("h", 70, 60, 860, 124, s["hook"], f"font-family:'Archivo Black'; line-height:1.0; color:{ink}")
            + box(90, 230, 320, 960, "background:#222222; border-radius:60px")
            + box(215, 1190, 70, 310, "background:#222222")
            + "".join(box(130, 270 + i * 300, 240, 240, f"background:{c}; border-radius:50%") for c, i in lamps)
            + "".join(T(450, 300 + i * 300, 500, br(txt), f"font:900 70px/1.04 Inter; color:{ink}") for i, txt in enumerate(s["lights"]))
            + cta("b", 1240, s["cta"], t["pill"], t["pill_ink"], w=520, x=440, font="800 56px Inter")
            + handle(1400, ink, x=440, w=520))
    pairs = [(ink, t["bg"], "hook and steps"), (t["pill_ink"], t["pill"], "button")]
    return t["bg"], body, pairs, joined(s["hook"], *s["lights"], s["cta"])


# 27 --------------------------------------------------------------- four tiles, last one is the result
def tiles(s):
    t = th(s)
    fills = ["#F2E9E4", "#C9D6EA", MINT, SUN]
    tl = ""
    for i, txt in enumerate(s["steps"]):
        x, y = 70 + (i % 2) * 440, 400 + (i // 2) * 400
        tl += ctr(f"t{i}", x, y, 420, 380, fills[i],
                  f"<div style='font:900 100px/1 \"Fira Sans\"'>{'✓' if i == 3 else i + 1}</div>"
                  f"<div style='margin-top:14px; font:500 58px/1.08 \"Fira Sans\"'>{br(txt)}</div>",
                  f"color:{NAVY}", radius="30px")
    body = (fit("h", 70, 60, 860, 118, s["hook"], f"font-family:'Crimson Text'; font-weight:700; line-height:0.98; color:{t['ink']}")
            + T(70, 300, 860, br(s["problem"]), f"font:italic 400 60px 'Crimson Text'; color:{t['soft']}")
            + tl
            + T(60, 1205, 880, br(s["result"]), f"font:700 60px 'Fira Sans'; color:{t['accent']}; text-align:center")
            + cta("b", 1290, s["cta"], t["pill"], t["pill_ink"], font="800 56px 'Fira Sans'")
            + handle(1428, t["soft"], font="700 56px 'Fira Sans'"))
    pairs = std_pairs(t, (t["soft"], t["bg"], "problem"), (t["accent"], t["bg"], "result")) + [(NAVY, f, f"tile {i + 1}") for i, f in enumerate(fills)]
    return t["bg"], body, pairs, joined(s["hook"], s["problem"], *s["steps"], s["result"], s["cta"])


LAYOUTS = {f.__name__: f for f in (searchbox, phones, chat, notepad, sheet, signpost, magnifier, polaroids, fillcard, missing,
                                   clipboard, eyechart, keycaps, newspaper, receipt, bullseye, typesize, ticket, bigzero, stickies,
                                   staircase, anatomy, giftbox, bignumber, browser, trafficlight, tiles)}


# research-based formula layouts (layouts3.py) share the same registry
import layouts3  # noqa: E402
LAYOUTS.update(layouts3.LAYOUTS)
import layouts4  # noqa: E402
LAYOUTS.update(layouts4.LAYOUTS)
import layouts5  # noqa: E402
LAYOUTS.update(layouts5.LAYOUTS)
import layouts6  # noqa: E402


class _AllLayouts(dict):
    """Named layouts plus the clean-style pins (cl_<id>), which are all drawn by layouts6.build."""
    def __contains__(self, k):
        return dict.__contains__(self, k) or k in layouts6.LAYOUTS

    def __missing__(self, k):
        if k in layouts6.LAYOUTS:
            return layouts6.build
        raise KeyError(k)


LAYOUTS = _AllLayouts(LAYOUTS)
