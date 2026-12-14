"""Clean style, full set (Dec 14, 2026). The look the owner picked from 15 Gemini examples:
light or navy background, one bold sans-serif, a big 2-3 line headline that names the product, one
short subline, ONE clean product visual, one button, the handle, lots of space.
Every pin is drawn by code (no AI image model). The product visual is the product's REAL content,
redrawn cleanly so it reads at feed size. Text inside a .product block is a picture of the product,
so the 56px pin-copy rule skips it.

A design picks: bg, head_ink, sub_ink, btn, btn_ink, shape (pill/rect), align (center/left),
sub_pos (top/bottom), frame (+ its content), and optional extras (sticker, ribbon, corner, ring, band).
Each pin is registered under its own style name, so no layout is ever reused.
"""
import html as _h

from layouts2 import NAVY, T, box, ctr, e
from layouts3 import img

W = "#FFFFFF"
TEAL = "#1F6F68"
CORAL = "#E8603F"
SUN = "#FFD15C"
CREAMT = "#FFF6E9"
X = _h.escape


# ------------------------------------------------------------------ the real product content
KSS_STEPS = [("Write what your buyer would type", "Not your product's name: the thing they want."),
             ("Type it into Pinterest search", "Write down the suggestions that drop down."),
             ("Check the top pins before you use a keyword", "Do the top pins match what you sell?"),
             ("Give each pin one main keyword", "Title, first sentence and board name.")]
HCS_ROWS = [("How to Get ___ Without ___", "How to Get Found Without a Big Following"),
            ("[Number] Mistakes to Avoid With ___", "7 Mistakes to Avoid With Affiliate Links"),
            ("The ___ Checklist", "The Product Launch Checklist"),
            ("Your ___ isn't the problem. Your ___ is.", "Your offer isn't the problem. Your headline is."),
            ("Stop guessing ___. Start with ___.", "Stop guessing your price. Start with your buyer."),
            ("It's not your ___. It's your ___.", "It's not your niche. It's your keywords."),
            ("Before you ___, read this.", "Before you launch, read this."),
            ("[Number] ___ Made for Canva", "60 Story Templates Made for Canva"),
            ("STOP ___ NOBODY ___", "STOP POSTING PINS NOBODY CLICKS"),
            ("___ BEATS ___", "CLEAR BEATS CLEVER")]
HCS_RULES = [("Lead with what people search", "Use the keywords your buyer types into Pinterest."),
             ("Make the first 40 characters count", "Put your keyword and your point up front."),
             ("Name the problem, then the fix", "Try: No Clicks? Use Bigger Pin Headlines"),
             ("Keep the words on your design short", "About 4 to 8 words, big enough for a phone."),
             ("Clear beats clever", "If they can't tell what it's about, they scroll past.")]
CHK = [("Set up your business account", ["Convert to a business account", "Name: your name or brand only", "Claim your website"]),
       ("Find keywords people actually search", ["Type your topic into Pinterest search", "Check each phrase on Pinterest Trends", "Keep 10 to 20 keywords"]),
       ("Build 5 to 8 boards", ["Name each board with one keyword group", "Add a 1 or 2 sentence description", "Keep the boards public"]),
       ("Make pins that get found and clicked", ["Size: vertical, 1000 x 1500 pixels", "Short text in large letters", "Link the exact page the pin promises"]),
       ("Pin steadily and track what works", ["Start with 1 to 3 fresh pins a day", "Once a month, check outbound clicks"])]
TRK_ROWS = [("christmas decor ideas", "3m-4m", "up", "Dec", "Hard", "Good"),
            ("digital planner template", "10k-100k", "flat", "Jan", "Hard", "Low"),
            ("digital planner stickers", "1k-10k", "up", "Jan", "Medium", "Good"),
            ("budget planner printable", "10k-100k", "up", "Jan", "Medium", "Top pick"),
            ("meal prep template", "10k-100k", "flat", "All year", "Easy", "Top pick")]
TRK_STEPS = ["Add your boards", "Find your keywords", "Check monthly searches", "Check the trend and peak month",
             "Rate the competition", "Follow your Priority", "Log every pin"]


def _bar(color, text, size=30):
    return f"<div style='background:{color}; color:#fff; font:700 {size}px Inter; padding:16px 22px'>{X(text)}</div>"


def kss_steps(w=600):
    items = "".join(
        f"<div style='display:flex; gap:16px; margin:0 0 22px'><div style='flex:none; width:44px; height:44px; border-radius:50%;"
        f" background:{CORAL}; color:#fff; font:800 24px/44px Inter; text-align:center'>{i + 1}</div>"
        f"<div><div style='font:700 25px/1.2 Inter; color:{NAVY}'>{X(a)}</div><div style='font:500 20px/1.3 Inter; color:#4A5670; margin-top:4px'>{X(b)}</div></div></div>"
        for i, (a, b) in enumerate(KSS_STEPS))
    return (f"<div style='width:{w}px; background:#fff'>{_bar(TEAL, 'The Pinterest Keyword Starter Sheet', 27)}"
            f"<div style='padding:26px 26px 8px'><div style='font:800 26px Inter; color:{NAVY}; margin-bottom:20px'>Find keywords people search, in 4 steps</div>{items}</div></div>")


def kss_sheet(w=600, rows=12):
    th = f"background:{TEAL}; color:#fff; font:700 17px/1.2 Inter; padding:9px 8px; text-align:left; vertical-align:bottom"
    td = f"border-bottom:1px solid #E1E6EC; padding:7px 8px; font:500 17px Inter; color:#4A5670; height:22px"
    trs = "".join(f"<tr><td style='{td}'></td><td style='{td}'>Yes / No</td><td style='{td}'>Yes / No</td><td style='{td}'></td></tr>" for _ in range(rows))
    return (f"<div style='width:{w}px; background:#fff; padding:24px 22px'>"
            f"<div style='font:800 30px Inter; color:{NAVY}; margin-bottom:6px'>Your keyword worksheet</div>"
            f"<div style='font:500 18px Inter; color:#4A5670; margin-bottom:14px'>Keep the ones with a yes in both middle columns.</div>"
            f"<table style='border-collapse:collapse; width:100%'><tr><th style='{th}'>Keyword idea</th><th style='{th}'>Shows up in suggestions?</th>"
            f"<th style='{th}'>Top pins match what I sell?</th><th style='{th}'>Use it on</th></tr>{trs}</table></div>")


SWIPE_ROWS = [("How to Get ____ Without ____", "How to Get Found Without a Big Following"), ("The Simple ____ Formula", "The Simple Pin Formula"),
              ("[Number] ____ Ideas That ____", "5 Pin Ideas That Book Calls"), ("Where Your ____ Belong", "Where Your Affiliate Links Belong"),
              ("Turn ____ Into ____", "Turn Browsers Into Buyers"), ("Write ____ People ____", "Write Pins People Click"),
              ("Set Up Your ____ Right", "Set Up Your Shop Page Right"), ("The Beginner's Guide to ____", "The Beginner's Guide to Pinterest SEO")]


def hcs_table(w=640, n=5, title="10 fill-in headlines", bar=None, rows=None):
    th = f"background:{NAVY}; color:#fff; text-align:left; padding:10px 12px; font:700 21px Inter"
    td = f"border-bottom:1px solid #E1E6EC; padding:9px 12px; vertical-align:top; font:500 20px/1.25 Inter; color:{NAVY}"
    trs = "".join(f"<tr><td style='{td}; color:{CORAL}; font-weight:800; width:26px'>{i + 1}</td><td style='{td}'>{X(a)}</td>"
                  f"<td style='{td}; font-style:italic; color:#3B4A6B'>{X(b)}</td></tr>" for i, (a, b) in enumerate((SWIPE_ROWS if rows == 'swipe' else HCS_ROWS)[:n]))
    head = (f"<div style='background:{NAVY}; color:#fff; font:800 28px Inter; padding:14px; text-align:center; margin:-26px -24px 18px'>{bar}</div>"
            if bar else f"<div style='font:800 32px Inter; color:{NAVY}; text-align:center; margin-bottom:16px'>{X(title)}</div>")
    return (f"<div style='width:{w}px; background:#fff; padding:26px 24px'>{head}"
            f"<table style='border-collapse:collapse; width:100%'><tr><th style='{th}'></th><th style='{th}'>Fill in the blanks</th><th style='{th}'>Example</th></tr>{trs}</table></div>")


def hcs_rules(w=620):
    items = "".join(
        f"<div style='display:flex; gap:16px; padding:14px 0; border-bottom:1px solid #E6EAF0'><div style='flex:none; width:42px; height:42px; border-radius:50%;"
        f" background:{TEAL}; color:#fff; font:800 22px/42px Inter; text-align:center'>{i + 1}</div>"
        f"<div><div style='font:800 24px/1.2 Inter; color:{NAVY}'>{X(a)}</div><div style='font:500 19px/1.3 Inter; color:#4A5670; margin-top:4px'>{X(b)}</div></div></div>"
        for i, (a, b) in enumerate(HCS_RULES))
    return (f"<div style='width:{w}px; background:#fff; padding:28px 28px 16px'>"
            f"<div style='font:800 34px Inter; color:{NAVY}; margin-bottom:8px'>5 rules for every pin headline</div>{items}</div>")


def chk_page(sections, w=600, title=True, ticks=1):
    out = ""
    for n, (sec, items) in sections:
        rows = "".join(
            f"<div style='display:flex; gap:12px; align-items:center; margin:9px 0 0 4px'><div style='flex:none; width:22px; height:22px; border-radius:5px;"
            f" border:3px solid {TEAL}; background:{TEAL if j < ticks else '#fff'}; color:#fff; font:900 16px/22px Inter; text-align:center'>{'✓' if j < ticks else ''}</div>"
            f"<div style='font:500 19px/1.25 Inter; color:#3B4A6B'>{X(it)}</div></div>" for j, it in enumerate(items))
        out += (f"<div style='margin:0 0 22px'><div style='display:flex; gap:12px; align-items:center'><div style='flex:none; width:38px; height:38px; border-radius:50%;"
                f" background:{TEAL}; color:#fff; font:800 21px/38px Inter; text-align:center'>{n}</div><div style='font:800 23px/1.2 Inter; color:{NAVY}'>{X(sec)}</div></div>{rows}</div>")
    top = _bar(NAVY, "The Pinterest Setup Checklist", 26) if title else ""
    return f"<div style='width:{w}px; background:#fff'>{top}<div style='padding:24px 24px 6px'>{out}</div></div>"


def _arrow(kind):
    if kind == "up":
        return "<svg width='34' height='20' viewBox='0 0 34 20'><polyline points='2,17 12,10 19,13 31,3' fill='none' stroke='#1F6F68' stroke-width='3'/><polyline points='24,3 31,3 31,10' fill='none' stroke='#1F6F68' stroke-width='3'/></svg>"
    return "<svg width='34' height='20' viewBox='0 0 34 20'><path d='M2 12 Q 10 6 17 11 T 32 9' fill='none' stroke='#1F6F68' stroke-width='3'/></svg>"


def trk_table(w=700, cols=("Keyword", "Monthly searches", "Trend", "Competition", "Priority"), n=5, title="Pinterest Keyword Tracker"):
    pill = {"Top pick": (CORAL, "#fff"), "Good": ("#D8F0E4", TEAL), "Low": ("#EEF1F5", "#8A94A6")}
    th = f"background:#E8F2EF; color:{NAVY}; text-align:left; padding:10px 10px; font:700 18px/1.15 Inter"
    td = f"border-bottom:1px solid #E6EAF0; padding:12px 10px; white-space:nowrap; font:500 18px Inter; color:{NAVY}"
    idx = {"Keyword": 0, "Monthly searches": 1, "Trend": 2, "Peak month": 3, "Competition": 4, "Priority": 5}
    trs = ""
    for r in TRK_ROWS[:n]:
        cells = ""
        for c in cols:
            v = r[idx[c]]
            if c == "Trend":
                v = _arrow(v)
            elif c == "Priority":
                b, i = pill[v]
                v = f"<span style='background:{b}; color:{i}; padding:4px 10px; border-radius:6px; font:700 16px Inter'>{v}</span>"
            else:
                v = X(v)
            cells += f"<td style='{td}'>{v}</td>"
        trs += f"<tr>{cells}</tr>"
    heads = "".join(f"<th style='{th}'>{X(c)}</th>" for c in cols)
    return (f"<div style='width:{w}px; background:#fff'>{_bar(TEAL, title, 26)}"
            f"<table style='border-collapse:collapse; width:100%'><tr>{heads}</tr>{trs}</table></div>")


def trk_chart(w=700):
    pts = [(0, 40), (1, 46), (2, 62), (3, 80), (4, 94), (5, 102), (6, 96), (7, 88), (8, 74), (9, 56), (10, 38), (11, 20)]
    path = " ".join(f"{40 + x * 56},{y + 20}" for x, y in pts)
    months = "".join(f"<text x='{40 + i * 56}' y='160' font-family='Inter' font-size='15' fill='#4A5670' text-anchor='middle'>{m}</text>"
                     for i, m in enumerate("Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec Jan".split()))
    svg = (f"<svg width='{w - 40}' height='170' viewBox='0 0 660 170'><line x1='20' y1='140' x2='660' y2='140' stroke='#D5DBE3' stroke-width='2'/>"
           f"<polygon points='40,140 {path} 656,140' fill='#E3F1EE'/><polyline points='{path}' fill='none' stroke='{TEAL}' stroke-width='4'/>"
           f"<circle cx='656' cy='40' r='8' fill='{CORAL}'/>{months}</svg>")
    callout = (f"<div style='position:absolute; right:30px; top:62px; background:#FFF1EC; border:2px solid {CORAL}; color:{NAVY}; border-radius:8px;"
               f" padding:6px 12px; font:700 18px Inter'>Peak month: January</div>")
    return (f"<div style='width:{w}px; background:#fff; position:relative'>{_bar(TEAL, 'Check the trend and peak month', 24)}"
            f"<div style='padding:14px 20px 0; font:700 20px Inter; color:{NAVY}'>digital planner template</div>{callout}<div style='padding:6px 20px 6px'>{svg}</div>"
            f"{trk_table(w, cols=('Keyword', 'Monthly searches', 'Trend', 'Peak month'), n=3, title='In your tracker')}</div>")


def trk_steps(w=560, title="Quick-Start Guide"):
    items = "".join(
        f"<div style='display:flex; gap:14px; align-items:center; margin:0 0 16px'><div style='flex:none; width:40px; height:40px; border-radius:50%;"
        f" background:{TEAL}; color:#fff; font:800 21px/40px Inter; text-align:center'>{i + 1}</div><div style='font:700 22px Inter; color:{NAVY}'>{X(t)}</div></div>"
        for i, t in enumerate(TRK_STEPS))
    return (f"<div style='width:{w}px; background:#fff'>{_bar(NAVY, title, 26)}"
            f"<div style='padding:26px 26px 12px'><div style='font:600 19px Inter; color:#4A5670; margin-bottom:18px'>Every click, shown with screenshots</div>{items}</div></div>")


def tpl_grid(cards, cols=4, w=700):
    cw = (w - 30 - (cols - 1) * 12) // cols
    g = "".join(img(n, 0, 0, cw, shadow=False, radius=6).replace("class='abs'", "").replace("left:0px; top:0px;", "position:static; display:block;")
                for n in cards)
    return (f"<div style='width:{w}px; background:#fff; padding:15px; box-sizing:border-box; display:grid;"
            f" grid-template-columns:repeat({cols},{cw}px); gap:12px'>{g}</div>")


CONTENT = {
    "tpl_grid": tpl_grid,
    "kss_steps": kss_steps, "kss_sheet": kss_sheet, "hcs_table": hcs_table, "hcs_rules": hcs_rules,
    "chk_page": lambda **k: chk_page([(i + 1, CHK[i]) for i in k.pop("secs", [0, 1])], **k),
    "trk_table": trk_table, "trk_chart": trk_chart, "trk_steps": trk_steps,
}


def content(spec):
    spec = dict(spec)
    kind = spec.pop("kind")
    if kind in BIG and spec.pop("big", True):
        return BIG[kind](**spec)
    if kind == "chk_page":
        secs = spec.pop("secs", [0, 1])
        return chk_page([(i + 1, CHK[i]) for i in secs], **spec)
    return CONTENT[kind](**spec)


# ------------------------------------------------------------------ BIG product visuals (Dec 14, owner rule: no walls of small text)
# A few real lines from the product, large enough to read; everything else is left out.
def _big_bar(color, text):
    return f"<div style='background:{color}; color:#fff; font:800 36px/1.15 Inter; padding:20px 26px'>{X(text)}</div>"


def _num(i, color):
    return (f"<div style='flex:none; width:64px; height:64px; border-radius:50%; background:{color}; color:#fff;"
            f" font:800 36px/64px Inter; text-align:center'>{i}</div>")


def _rows(items, color, size=38):
    return "".join(f"<div style='display:flex; gap:20px; align-items:center; margin:0 0 26px'>{_num(i, color)}"
                   f"<div style='font:700 {size}px/1.15 Inter; color:{NAVY}'>{X(t)}</div></div>" for i, t in items)


def big_kss_steps(w=600, pick=(0, 1, 2), **_):
    items = [(i + 1, KSS_STEPS[i][0]) for i in pick]
    return f"<div style='width:{w}px; background:#fff'>{_big_bar(TEAL, 'Keyword Starter Sheet')}<div style='padding:30px 28px 6px'>{_rows(items, CORAL)}</div></div>"


def big_kss_sheet(w=600, rows=4, **_):
    rows = min(rows, 4)
    th = f"background:{TEAL}; color:#fff; font:800 28px/1.15 Inter; padding:14px 12px; text-align:left"
    td = f"border-bottom:2px solid #E1E6EC; padding:14px 12px; font:600 30px Inter; color:#4A5670"
    trs = "".join(f"<tr><td style='{td}'>Yes / No</td><td style='{td}'>Yes / No</td></tr>" for _ in range(rows))
    return (f"<div style='width:{w}px; background:#fff; padding:28px 26px'>"
            f"<div style='font:800 40px Inter; color:{NAVY}; margin-bottom:18px'>Your keyword worksheet</div>"
            f"<table style='border-collapse:collapse; width:100%'><tr><th style='{th}'>In suggestions?</th><th style='{th}'>Top pins match?</th></tr>{trs}</table></div>")


def big_hcs_table(w=600, n=3, title="Fill-in headlines", rows=None, **_):
    n = min(n, 3)
    title = "Headline swipe file" if rows == "swipe" else "Fill-in headlines"
    src = SWIPE_ROWS if rows == "swipe" else HCS_ROWS
    items = "".join(f"<div style='padding:18px 0; border-bottom:2px solid #E6EAF0'><div style='font:800 34px/1.2 Inter; color:{NAVY}'>{X(a)}</div>"
                    f"<div style='font:italic 500 30px/1.25 Inter; color:{CORAL}; margin-top:8px'>{X(b)}</div></div>" for a, b in src[:n])
    return (f"<div style='width:{w}px; background:#fff'>{_big_bar(NAVY, title)}<div style='padding:10px 28px 18px'>{items}</div></div>")


def big_hcs_rules(w=600, n=4, **_):
    n = min(n, 4)
    items = [(i + 1, HCS_RULES[i][0]) for i in range(n)]
    return f"<div style='width:{w}px; background:#fff'>{_big_bar(NAVY, 'Pin headline rules')}<div style='padding:30px 28px 6px'>{_rows(items, TEAL, 36)}</div></div>"


def big_chk_page(w=600, secs=(0,), **_):
    out = ""
    for i in list(secs)[:2]:
        sec, its = CHK[i]
        rows = "".join(f"<div style='display:flex; gap:16px; align-items:center; margin:16px 0 0 4px'><div style='flex:none; width:34px; height:34px;"
                       f" border-radius:7px; border:3px solid {TEAL}; background:{TEAL if k == 0 else '#fff'}'></div>"
                       f"<div style='font:600 30px/1.2 Inter; color:#3B4A6B'>{X(t)}</div></div>" for k, t in enumerate(its[:2]))
        out += (f"<div style='margin-bottom:26px'><div style='display:flex; gap:16px; align-items:center'>{_num(i + 1, TEAL)}"
                f"<div style='font:800 36px/1.15 Inter; color:{NAVY}'>{X(sec)}</div></div>{rows}</div>")
    return f"<div style='width:{w}px; background:#fff'>{_big_bar(NAVY, 'Pinterest Setup Checklist')}<div style='padding:28px 28px 4px'>{out}</div></div>"


def big_trk_table(w=600, n=4, **_):
    n = min(n, 4)
    pill = lambda t: (f"<span style='display:inline-block; padding:6px 14px; border-radius:20px; font:800 26px Inter; color:#fff;"
                      f" background:{CORAL if t == 'Top pick' else (TEAL if t == 'Good' else '#8A94A6')}'>{X(t)}</span>")
    rows = "".join(f"<tr><td style='padding:16px 12px; border-bottom:2px solid #E1E6EC; font:600 30px Inter; color:{NAVY}'>{X(r[0])}</td>"
                   f"<td style='padding:16px 12px; border-bottom:2px solid #E1E6EC; text-align:right'>{pill(r[5])}</td></tr>" for r in TRK_ROWS[-n:])
    return (f"<div style='width:{w}px; background:#fff'>{_big_bar(TEAL, 'Pinterest Keyword Tracker')}"
            f"<table style='border-collapse:collapse; width:100%; margin:8px 0 10px'>{rows}</table></div>")


def big_trk_chart(w=600, **_):
    pts = [30, 34, 33, 40, 44, 50, 58, 70, 86, 104, 128, 150]
    path = " ".join(f"{'M' if i == 0 else 'L'}{30 + i * 48} {210 - v}" for i, v in enumerate(pts))
    return (f"<div style='width:{w}px; background:#fff'>{_big_bar(TEAL, 'Trend and peak month')}<div style='padding:24px 28px'>"
            f"<div style='font:700 32px Inter; color:{NAVY}'>digital planner template</div>"
            f"<svg width='{w - 56}' height='230' viewBox='0 0 590 230'><path d='{path}' fill='none' stroke='{TEAL}' stroke-width='7' stroke-linecap='round'/>"
            f"<circle cx='558' cy='60' r='12' fill='{CORAL}'/></svg>"
            f"<div style='display:inline-block; background:#FDE7E1; color:{CORAL}; font:800 32px Inter; padding:10px 18px; border-radius:12px'>Peak month: January</div></div></div>")


def big_trk_steps(w=600, pick=(1, 3, 5, 6), **_):
    items = [(i + 1, TRK_STEPS[i]) for i in pick]
    return f"<div style='width:{w}px; background:#fff'>{_big_bar(NAVY, 'Quick-Start Guide')}<div style='padding:30px 28px 6px'>{_rows(items, CORAL, 36)}</div></div>"


def _few(x):
    """Fewer lines for a half-size view (booklet page or phone screen)."""
    k = x.get("kind")
    extra = {"chk_page": {"secs": list(x.get("secs", [0]))[:1]}, "kss_steps": {"pick": (0, 1)}, "kss_sheet": {"rows": 3},
             "hcs_table": {"n": 2}, "hcs_rules": {"n": 3}, "trk_steps": {"pick": (1, 6)}, "trk_table": {"n": 3}}.get(k, {})
    for k in ("n", "rows"):   # never more than the half-size view can hold
        if k in extra and k in x:
            extra[k] = min(extra[k], x[k])
    extra = {k: v for k, v in extra.items() if k != "pick" or k not in x}   # an explicit pick wins
    return dict(x, **extra)


BIG = {"kss_steps": big_kss_steps, "kss_sheet": big_kss_sheet, "hcs_table": big_hcs_table, "hcs_rules": big_hcs_rules,
       "chk_page": big_chk_page, "trk_table": big_trk_table, "trk_chart": big_trk_chart, "trk_steps": big_trk_steps}


# ------------------------------------------------------------------ frames (drawn at natural size, then scaled to fit)
def _card(inner, w, shadow=True, radius=14, rot=0, strip=None):
    sh = "box-shadow:0 20px 44px rgba(20,30,60,.22);" if shadow else ""
    top = f"<div style='height:12px; background:{strip}'></div>" if strip else ""
    return (f"<div style='width:{w}px; border-radius:{radius}px; overflow:hidden; background:#fff; {sh} transform:rotate({rot}deg)'>{top}{inner}</div>", w)


def frame_html(d):
    f = d["frame"]
    c = d.get("content")
    if f == "card":
        return _card(content(c), c.get("w", 600), rot=d.get("rot", 0), strip=d.get("strip"))
    if f == "page":   # a printed page with a white border
        inner = content(c)
        w = c.get("w", 600) + 28
        return (f"<div style='width:{w}px; background:#fff; padding:14px; box-sizing:border-box; box-shadow:0 20px 44px rgba(0,0,0,.3)'>"
                f"<div style='border:2px solid #E3E8EE'>{inner}</div></div>", w)
    if f == "clipboard":
        inner = content(c)
        w = c.get("w", 600) + 60
        return (f"<div style='width:{w}px; background:#B7864F; border-radius:26px; padding:60px 30px 30px; box-sizing:border-box; position:relative;"
                f" box-shadow:0 20px 44px rgba(0,0,0,.25)'><div style='position:absolute; left:{w // 2 - 100}px; top:-18px; width:200px; height:64px;"
                f" background:linear-gradient(#C9CED6,#8F97A3); border-radius:14px'></div><div style='border-radius:6px; overflow:hidden'>{inner}</div></div>", w)
    if f == "laptop":
        inner = content(c)
        w = c.get("w", 700) + 40
        return (f"<div style='width:{w + 80}px'><div style='margin:0 40px; background:#1F232B; border-radius:22px 22px 0 0; padding:20px 20px 26px'>{inner}</div>"
                f"<div style='height:26px; background:linear-gradient(#D9DDE3,#AEB5C0); border-radius:0 0 22px 22px'></div></div>", w + 80)
    if f == "browser":
        inner = content(c)
        w = c.get("w", 700)
        dots = "".join(f"<span style='display:inline-block; width:14px; height:14px; border-radius:50%; background:{x}; margin-right:8px'></span>"
                       for x in ("#FF5F57", "#FEBC2E", "#28C840"))
        return (f"<div style='width:{w}px; background:#fff; border-radius:16px; overflow:hidden; box-shadow:0 20px 44px rgba(0,0,0,.3)'>"
                f"<div style='background:#E9EDF3; padding:14px 18px; display:flex; align-items:center; gap:14px'>{dots}"
                f"<div style='flex:1; height:26px; background:#fff; border-radius:13px'></div></div>{inner}</div>", w)
    if f == "phones":
        a, b = d["content"], d["content2"]
        if a.get("kind") in BIG and a.get("big", True):   # one big phone: two phones made the text too small
            return (f"<div style='width:460px; background:#11151F; border-radius:56px; padding:20px; box-sizing:border-box; box-shadow:0 20px 40px rgba(0,0,0,.28)'>"
                    f"<div style='border-radius:38px; overflow:hidden; background:#fff'><div style='height:40px; background:{TEAL}'></div>"
                    f"<div style='transform:scale({420 / 440:.3f}); transform-origin:top left; width:440px'>{content(_few(dict(a, w=440)))}</div></div></div>", 460)
        ph = lambda x: (f"<div style='width:320px; height:640px; background:#11151F; border-radius:46px; padding:16px; box-sizing:border-box;"
                        f" box-shadow:0 20px 40px rgba(0,0,0,.28)'><div style='width:288px; height:608px; border-radius:32px; overflow:hidden; background:#fff'>"
                        f"<div style='height:34px; background:{TEAL}'></div><div style='transform:scale({288 / x.get('w', 600):.3f}); transform-origin:top left; width:{x.get('w', 600)}px'>{content(x)}</div></div></div>")
        return f"<div style='width:700px; display:flex; gap:60px'>{ph(a)}{ph(b)}</div>", 700
    if f == "booklet":
        a, b = d["content"], d["content2"]
        def pg(x):
            if x.get("kind") in BIG and x.get("big", True):
                return (f"<div style='width:400px; height:560px; overflow:hidden; background:#fff'><div style='transform:scale(.909); transform-origin:top left;"
                        f" width:440px'>{content(_few(dict(x, w=440)))}</div></div>")
            return f"<div style='width:400px; height:560px; overflow:hidden; background:#fff'><div style='transform:scale(.667); transform-origin:top left; width:600px'>{content(x)}</div></div>"
        return (f"<div style='width:800px; display:flex; box-shadow:0 22px 44px rgba(20,30,60,.25); position:relative'>{pg(a)}{pg(b)}"
                f"<div style='position:absolute; left:370px; top:0; width:60px; height:560px; background:linear-gradient(90deg,rgba(0,0,0,0),rgba(0,0,0,.14),rgba(0,0,0,0))'></div></div>", 800)
    if f == "tablet":   # portrait tablet with a grid of real templates
        cards = d["cards"]
        cols = d.get("cols", 3)
        grid = "".join(img(n, 0, 0, 150, shadow=False, radius=6).replace("class='abs'", "").replace("left:0px; top:0px;", "position:static; display:block;")
                       for n in cards)
        return (f"<div style='width:{cols * 150 + (cols - 1) * 14 + 76}px; background:#11151F; border-radius:40px; padding:22px; box-sizing:border-box;"
                f" box-shadow:0 22px 44px rgba(20,30,60,.3)'><div style='background:#fff; border-radius:22px; padding:16px; display:grid;"
                f" grid-template-columns:repeat({cols},150px); gap:14px'>{grid}</div></div>", cols * 150 + (cols - 1) * 14 + 76)
    if f == "fan":
        cards = d["cards"]
        n = len(cards)
        out = ""
        for i, nm in enumerate(cards):
            r = (i - (n - 1) / 2) * 9
            out += (f"<div style='position:absolute; left:{i * 130}px; top:{abs(i - (n - 1) / 2) * 22}px; transform:rotate({r}deg); width:220px'>"
                    + img(nm, 0, 0, 220, radius=10).replace("class='abs'", "").replace("left:0px; top:0px;", "position:static; display:block;") + "</div>")
        w = (n - 1) * 130 + 220
        return f"<div style='position:relative; width:{w}px; height:420px'>{out}</div>", w
    raise ValueError(f)


def _product(d, top, bottom, maxw=880):
    inner, w = frame_html(d)
    # natural height is unknown in Python: let the browser scale it to fit the box (see fit_product in render via CSS)
    return (f"<div class='product abs' data-fitbox='1' style='left:{(1000 - maxw) // 2}px; top:{top}px; width:{maxw}px; height:{bottom - top}px;"
            f" display:flex; align-items:center; justify-content:center'><div class='fitme' style='width:{w}px; flex:none'>{inner}</div></div>")


FIT_JS = """
<script>
document.querySelectorAll('[data-fitbox]').forEach(b => {
  const m = b.querySelector('.fitme'); const bw = b.clientWidth, bh = b.clientHeight;
  const r = m.getBoundingClientRect(); const k = Math.min(1.6, bw / r.width, bh / r.height);
  m.style.transform = 'scale(' + k + ')';
});
</script>"""


# ------------------------------------------------------------------ the pin
def _head(d, y, x, w, align, ink, size=104):
    return (f"<div id='h' class='abs' data-fit='box' data-maxw='{w}' data-maxsize='{size}' data-minsize='100'"
            f" style='left:{x}px; top:{y}px; width:{w}px; font-size:{size}px; font-family:Inter; font-weight:700;"
            f" line-height:1.08; letter-spacing:-1.5px; color:{ink}; text-align:{align}'>"
            + "<br>".join(e(t) for t in d["head"].split("\n")) + "</div>")


def build(d):
    bg, hi, si = d["bg"], d["head_ink"], d["sub_ink"]
    align = d.get("align", "center")
    lines = d["head"].count("\n") + 1
    hx, hw = (70, 860) if align == "left" else (60, 880)
    body = ""
    head_top = d.get("head_top", 90)
    band = d.get("band")
    if band:   # headline in a full-width colour band at the top
        bh = head_top + lines * 112 + 40 + 80
        body += box(0, 0, 1000, bh, f"background:{band}")
    body += _head(d, head_top, hx, hw, align, hi)
    head_end = head_top + lines * 112
    sub = lambda y: T(hx - 20 if align == "center" else hx, y, hw + 40 if align == "center" else hw, e(d["sub"]),
                      f"font:600 56px Inter; color:{si if not band or y > head_end + 200 else d.get('band_sub', si)}; text-align:{align}; white-space:nowrap")
    cta_y = 1225
    if d.get("sub_pos", "top") == "top":
        body += sub(head_end + 22)
        ptop, pbot = head_end + 22 + 66 + 50 + (40 if band else 0), cta_y - 40
    else:
        ptop, pbot = head_end + 50, 1100
        body += sub(1122)
    if d.get("kraft"):
        body += box(0, ptop - 20, 1000, pbot - ptop + 40, "background:#D9BF95")
    if d.get("disc"):
        cy = (ptop + pbot) // 2
        body += box(500 - d["disc"][0], cy - d["disc"][0], 2 * d["disc"][0], 2 * d["disc"][0], f"background:{d['disc'][1]}; border-radius:50%")
    body += _product(d, ptop, pbot)
    ex = d.get("extra")
    if ex == "corner":
        body += (f"<div class='product abs' style='left:700px; top:-60px; width:420px; height:110px; background:{SUN}; transform:rotate(45deg);"
                 f" transform-origin:center; top:60px; left:690px; display:flex; align-items:center; justify-content:center; font:900 44px Inter; color:{NAVY}'>FREE</div>")
    if ex == "sticker":
        body += ctr("stk", 760, ptop - 30, 170, 170, CORAL, e(d["sticker"]), f"font:900 76px Inter; color:#fff", kind="circle", radius="50%")
    if ex == "ribbon":
        body += ctr("rib", 770, ptop - 64, 190, 100, CORAL, "FREE", f"font:900 56px Inter; color:#fff", radius="0 0 14px 14px")
    if ex == "ring":
        body += box(d["ring"][0], d["ring"][1], d["ring"][2], d["ring"][3], f"border:9px solid {CORAL}; border-radius:50%")
    radius = "62px" if d.get("shape", "pill") == "pill" else "16px"
    # Dec 14 owner rule: the button fits its words with comfortable space before and after them
    from PIL import ImageFont as _IF
    _f = _IF.truetype(__file__.replace("layouts6.py", "fonts/Inter-Black.otf"), 58)
    _tw = _f.getlength(d["cta"])
    bw = int(min(880, max(380, _tw + 2 * 72)))
    bx = (1000 - bw) // 2 if align == "center" else hx
    body += ctr("b", bx, cta_y, bw, 124, d["btn"], e(d["cta"]), f"font:800 58px Inter; color:{d['btn_ink']}; white-space:nowrap", radius=radius)
    hink = d.get("handle_ink", hi)
    body += T(hx if align == "left" else 0, 1393, hw if align == "left" else 1000, "@pinswithjohn",
              f"font:600 56px Inter; color:{hink}; text-align:{align}")
    body += FIT_JS
    pairs = [(hi, d.get("band", bg), "headline"), (si, bg, "subline"), (d["btn_ink"], d["btn"], "button"), (hink, bg, "handle")]
    return bg, body, pairs, " ¦ ".join(t.replace("\n", " ") for t in (d["head"], d["sub"], d["cta"]))


class _Reg(dict):
    """Every clean pin gets its own style name (clean_<pin>), all drawn by build()."""
    def __contains__(self, k):
        return isinstance(k, str) and k.startswith("cl_")

    def __getitem__(self, k):
        if k in self:
            return build
        raise KeyError(k)


LAYOUTS = _Reg()
