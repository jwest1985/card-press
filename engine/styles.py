"""Pin designs as HTML (1000 x 1500). Seven styles: bold, hook, pack, editorial
(matching the Canva template pack), plus myth (myth vs fact), steps (3 numbered steps) and ba (before / after). Every design is a dict ("spec"); see weeks/EXAMPLE.json.

Text that sits inside a shape carries data-center="<shape id>": render.py measures the
actual letters on the finished image and nudges them until they sit in the exact centre.
"""
import html
import os

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
W, H = 1000, 1500

FACES = [  # (family, file, weight, style)
    ("Anton", "Anton-Regular.ttf", "400", "normal"),
    ("Courier Prime", "CourierPrime-Bold.ttf", "700", "normal"),
    ("Caveat", "Caveat.ttf", "400 700", "normal"),
    ("Playfair Display", "PlayfairDisplay.ttf", "400 900", "normal"),
    ("Playfair Display", "PlayfairDisplay-Italic.ttf", "400 900", "italic"),
    ("DM Serif Display", "DMSerifDisplay-Regular.ttf", "400", "normal"),
    ("DM Serif Display", "DMSerifDisplay-Italic.ttf", "400", "italic"),
    ("Montserrat", "Montserrat.ttf", "100 900", "normal"),
    ("Archivo Black", "ArchivoBlack-Regular.ttf", "400", "normal"),
    ("Bitter", "Bitter.ttf", "100 900", "normal"),
    ("Bitter", "Bitter-Italic.ttf", "100 900", "italic"),
    ("Fira Sans", "FiraSans-Medium.ttf", "500", "normal"),
    ("Fira Sans", "FiraSans-ExtraBold.ttf", "800", "normal"),
    ("Fira Sans", "FiraSans-Black.ttf", "900", "normal"),
    ("Crimson Text", "CrimsonText-Bold.ttf", "700", "normal"),
    ("Crimson Text", "CrimsonText-Italic.ttf", "400", "italic"),
    ("Gelasio", "Gelasio.ttf", "400 700", "normal"),
    ("Gelasio", "Gelasio-Italic.ttf", "400 700", "italic"),
    ("Anonymous Pro", "AnonymousPro-Bold.ttf", "700", "normal"),
    ("Cardo", "Cardo-Bold.ttf", "700", "normal"),
    ("Cardo", "Cardo-Italic.ttf", "400", "italic"),
    ("Roboto", "Roboto.ttf", "100 900", "normal"),
    ("Source Sans 3", "SourceSans3.ttf", "200 900", "normal"),
    ("Inter", "Inter-Medium.otf", "500", "normal"),
    ("Inter", "Inter-Bold.otf", "700", "normal"),
    ("Inter", "Inter-Black.otf", "900", "normal"),
]


def _faces():
    import base64
    out = []
    for fam, f, wt, st in FACES:
        b64 = base64.b64encode(open(os.path.join(FONTS, f), "rb").read()).decode()
        fmt = "opentype" if f.endswith(".otf") else "truetype"
        out.append((fam, f"@font-face {{ font-family: '{fam}'; font-weight: {wt}; font-style: {st};"
                         f" src: url(data:font/{'otf' if fmt == 'opentype' else 'ttf'};base64,{b64}) format('{fmt}'); }}"))
    return out


FONT_FACES_LIST = _faces()


def faces_for(body):
    """Only the fonts this design names, so each page stays small."""
    return "\n".join(css for fam, css in FONT_FACES_LIST if fam in body)

BASE_CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1000px; height: 1500px; overflow: hidden; }
#pin { position: relative; width: 1000px; height: 1500px; overflow: hidden; }
.abs { position: absolute; }
.line { display: block; white-space: nowrap; }
.nudge { position: absolute; transform: translate(var(--dx, 0px), var(--dy, 0px)); }
"""

e = html.escape


def page(bg, body):
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{faces_for(body)}{BASE_CSS}</style></head>"
            f"<body><div id='pin' style='background:{bg}'>{body}</div></body></html>")


def lines_html(text):
    return "".join(f"<span class='line'>{e(t)}</span>" for t in text.split("\n"))


# ------------------------------------------------------------------ Bold Contrast
def bold(s):
    """lines: [[text, accent?], ...]; button text; colours bg, ink, accent, button_bg, button_ink."""
    spans = "".join(f"<span class='line' style='color:{s['accent'] if a else s['ink']}'>{e(t)}</span>"
                    for t, a in s["lines"])
    head = (f"<div id='headline' class='abs' data-fit='bold' data-maxw='820' data-maxsize='{s.get('max_size', 212)}'"
            f" data-minsize='100' style='left:90px; top:100px; width:820px; font-family:Anton; line-height:0.96;'>{spans}</div>")
    btn = ""
    if s.get("button"):
        btn = (f"<div id='button' class='abs' style='left:90px; top:1262px; width:820px; height:128px; border-radius:64px;"
               f" background:{s['button_bg']}'></div>"
               f"<div class='nudge' data-center='button' style='left:90px; top:1262px; width:820px; height:128px; display:flex;"
               f" align-items:center; justify-content:center; font:700 58px Montserrat; letter-spacing:2px; color:{s['button_ink']}'>"
               f"{e(s['button'])}</div>")
    return page(s["bg"], head + btn)


# ------------------------------------------------------------------ Curiosity Hook
def wrap_mono(sentence, maxc):
    out, cur = [], ""
    for w in sentence.split():
        if cur and len(cur) + 1 + len(w) > maxc:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    return out


def hook(s):
    """s1 (problem line), s2 (highlighted line), circle_text; colours bg, ink, mark, circle_bg, circle_ink, arrow."""
    size, maxc = 104, 13
    l1, l2 = wrap_mono(s["s1"], maxc), wrap_mono(s["s2"], maxc)
    if len(l1) + len(l2) > 6:
        size, maxc = 96, 14
        l1, l2 = wrap_mono(s["s1"], maxc), wrap_mono(s["s2"], maxc)
    lh, cw, top = size * 1.12, size * 0.6, 110
    marks = ""
    for i, ln in enumerate(l2):
        row = len(l1) + i
        if s.get("dark"):
            marks += (f"<div class='abs' style='left:70px; top:{top + row * lh + size * 0.98:.1f}px; width:{len(ln) * cw:.1f}px;"
                      f" height:12px; background:{s['mark']}'></div>")
        else:
            marks += (f"<div class='abs' style='left:66px; top:{top + row * lh + size * 0.62:.1f}px; width:{len(ln) * cw + 8:.1f}px;"
                      f" height:{size * 0.4:.1f}px; background:{s['mark']}'></div>")
    text = "".join(f"<span class='line'>{e(t)}</span>" for t in l1 + l2)
    head = (f"<div id='headline' class='abs' style='left:70px; top:{top}px; width:880px; font:700 {size}px/{1.12} \"Courier Prime\";"
            f" color:{s['ink']}'>{text}</div>")
    bottom = top + (len(l1) + len(l2)) * lh
    a = s["arrow"]
    arrow = (f"<svg class='abs' style='left:0; top:0' width='1000' height='1500'>"
             f"<path d='M270 {bottom + 40:.0f} C275 {bottom + 150:.0f} 360 1030 492 1050' fill='none' stroke='{a}' stroke-width='8' stroke-linecap='round'/>"
             f"<path d='M451 1018 L506 1051 L455 1088' fill='none' stroke='{a}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/></svg>")
    circle = (f"<div id='circle' class='abs' style='left:450px; top:950px; width:490px; height:490px; border-radius:50%;"
              f" background:{s['circle_bg']}'></div>"
              f"<div class='nudge' data-center='circle' data-shape='circle' style='left:450px; top:950px; width:490px; height:490px; display:flex;"
              f" align-items:center; justify-content:center; text-align:center'>"
              f"<div style='transform:rotate(-6deg); font:700 {s.get('circle_size', 100)}px/1 Caveat; color:{s['circle_ink']}'>"
              f"{lines_html(s['circle_text'])}</div></div>")
    handle = (f"<div id='handle' class='abs' style='left:70px; top:1356px; font:700 {s.get('handle_size', 56)}px \"Courier Prime\";"
              f" color:{s['ink']}'>{e(s.get('handle', '@pinswithjohn'))}</div>") if s.get("handle", "@pinswithjohn") else ""
    return page(s["bg"], marks + head + arrow + circle + handle)


# ------------------------------------------------------------------ Pack Preview
MOSAICS = {
    "WARM": [['#F4EEE6', '#2B1D16', '#B5552E'], ['#1E1E1E', '#F2C94C', '#F2C94C'], ['#2F6F6A', '#F4EFE6', '#E7B54A'],
             ['#E9DCCB', '#5B1F2A', '#5B1F2A'], ['#F6E3C7', '#C4552B', '#2F6F6A'], ['#2346A0', '#F4EEE6', '#F4EEE6'],
             ['#FBF8F2', '#3F5A3A', '#D9A21B'], ['#5B1F2A', '#F2D7C9', '#F2D7C9'], ['#DCE8F2', '#1E2E4F', '#E8684A'],
             ['#EFE6D6', '#1E1E1E', '#C9A06A'], ['#16213A', '#F4EEE6', '#D9B26A'], ['#FFFFFF', '#111111', '#F5C518']],
    "SOFT": [['#FBF8F2', '#6B5A48', '#D8B98F'], ['#EFE4D2', '#3D3027', '#B98B5E'], ['#FFFFFF', '#5E6B3A', '#C9D2B4'],
             ['#F3E9DC', '#7A2233', '#E3C2B4'], ['#E6E4DC', '#2E3524', '#9FAE8A'], ['#FBF3E7', '#9A4A2C', '#E8B64F']],
    "NIGHT": [['#2B3A5C', '#F4EEE6', '#E2AD4A'], ['#F4EEE6', '#1C2A44', '#2346A0'], ['#3A4A6E', '#F4EEE6', '#BCD0F0'],
              ['#E2AD4A', '#1C2A44', '#1C2A44'], ['#24324F', '#E2AD4A', '#F4EEE6'], ['#DCE8F2', '#1C2A44', '#E8684A']],
    "CLAY": [['#F4EEE6', '#5A2A18', '#E3A27F'], ['#8E3F22', '#F4EEE6', '#F2C9A8'], ['#F6E3C7', '#5A2A18', '#B5552E'],
             ['#EAD2BF', '#5A2A18', '#8E3F22'], ['#FBF3EA', '#B5552E', '#E8B64F'], ['#A84E2C', '#FBF3EA', '#FBF3EA']],
    "MONO": [['#262626', '#F5C518', '#F5C518'], ['#F5C518', '#141414', '#141414'], ['#3A3A3A', '#FFFFFF', '#BDBDBD'],
             ['#FFFFFF', '#141414', '#F5C518'], ['#1F1F1F', '#FFFFFF', '#F5C518'], ['#EDEDED', '#141414', '#3A3A3A']],
    "CREAM": [['#FFFFFF', '#2B1D16', '#C9A06A'], ['#EFE4D2', '#2B1D16', '#7A2233'], ['#DDE3D3', '#22352A', '#3F6B4A'],
              ['#F9F1E4', '#7A2233', '#E8B64F'], ['#E6E4DC', '#2B1D16', '#B5552E'], ['#FFFFFF', '#3F6B4A', '#DDE3D3']],
}


def mosaic(name):
    pal = MOSAICS[name]
    cw, ch = (920 - 44) / 3, (1420 - 66) / 4
    out = []
    for i in range(12):
        p = pal[i % len(pal)]
        x, y = 40 + (i % 3) * (cw + 22), 40 + (i // 3) * (ch + 22)
        iw = cw - 44
        sy, sh = y + 100, ch - 122
        out.append(f"<div class='abs' style='left:{x:.1f}px; top:{y:.1f}px; width:{cw:.1f}px; height:{ch:.1f}px; border-radius:10px; background:{p[0]}'></div>")
        out.append(f"<div class='abs' style='left:{x + 22:.1f}px; top:{y + 22:.1f}px; width:{iw * (0.70 + (i % 3) * 0.10):.1f}px; height:22px; background:{p[1]}'></div>")
        out.append(f"<div class='abs' style='left:{x + 22:.1f}px; top:{y + 56:.1f}px; width:{iw * (0.45 + (i % 4) * 0.08):.1f}px; height:22px; background:{p[1]}'></div>")
        if i % 3 == 0:
            out.append(f"<div class='abs' style='left:{x + 22:.1f}px; top:{sy:.1f}px; width:{iw:.1f}px; height:{sh:.1f}px; border-radius:{iw / 2:.1f}px {iw / 2:.1f}px 0 0; background:{p[2]}'></div>")
        elif i % 3 == 1:
            d = min(iw, sh)
            out.append(f"<div class='abs' style='left:{x + 22 + (iw - d) / 2:.1f}px; top:{sy + (sh - d) / 2:.1f}px; width:{d:.1f}px; height:{d:.1f}px; border-radius:50%; background:{p[2]}'></div>")
        else:
            out.append(f"<div class='abs' style='left:{x + 22:.1f}px; top:{sy:.1f}px; width:{iw:.1f}px; height:{sh:.1f}px; border-radius:6px; background:{p[2]}'></div>")
    return "".join(out)


def pack(s):
    """num, title (CAPS, \\n), sub (italic, \\n); colours bg, mosaic name, fill, ink, sub_ink."""
    badge = (f"<div id='badge' class='abs' style='left:170px; top:420px; width:660px; height:660px; border-radius:50%; background:{s['fill']}'></div>"
             f"<div class='nudge' data-center='badge' data-shape='circle' style='left:170px; top:420px; width:660px; height:660px; display:flex;"
             f" flex-direction:column; align-items:center; justify-content:center; text-align:center; color:{s['ink']}'>"
             f"<div style='font:230px/0.86 \"DM Serif Display\"'>{e(s['num'])}</div>"
             f"<div style='margin-top:26px; font:700 60px/1.2 Montserrat; letter-spacing:3.6px'>{lines_html(s['title'])}</div>"
             f"<div style='margin-top:14px; font:italic 56px/1.1 \"DM Serif Display\"; color:{s['sub_ink']}'>{lines_html(s['sub'])}</div></div>")
    return page(s["bg"], mosaic(s.get("mosaic", "WARM")) + badge)


# ------------------------------------------------------------------ Warm Editorial (photo-free)
def editorial(s):
    """kicker, head ([[text, italic_accent?], ...] with \\n), sub, site; colours bg, ink, accent, sub_ink, frame, handle_ink."""
    runs = "".join((f"<em style='font-style:italic; color:{s['accent']}'>{e(t)}</em>" if a else e(t)).replace("\n", "<br>")
                   for t, a in s["head"])
    body = (f"<div id='frame' class='abs' style='left:70px; top:150px; width:860px; height:1130px; border-radius:430px 430px 24px 24px;"
            f" background:{s['frame']}'></div>"
            f"<div class='nudge' data-center='frame' data-shape='arch' style='left:70px; top:150px; width:860px; height:1130px; display:flex;"
            f" flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:0 50px'>"
            f"<div style='font:700 56px Montserrat; letter-spacing:5px; color:{s['accent']}'>{e(s['kicker'])}</div>"
            f"<div data-fit='box' data-maxw='760' data-maxsize='{s.get('size', 132)}' data-minsize='100'"
            f" style='margin-top:34px; font:700 {s.get('size', 132)}px/1.02 \"Playfair Display\"; color:{s['ink']}'>{runs}</div>"
            f"<div style='margin-top:34px; font:500 58px/1.2 Montserrat; color:{s['sub_ink']}'>{lines_html(s['sub'])}</div></div>"
            f"<div class='abs' style='left:0; top:1340px; width:1000px; text-align:center; font:700 56px Montserrat; color:{s.get('handle_ink', s['sub_ink'])}'>"
            f"{e(s.get('site', '@pinswithjohn'))}</div>")
    return page(s["bg"], body)


def pill(pid, left, top, width, height, bg, ink, text):
    return (f"<div id='{pid}' class='abs' style='left:{left}px; top:{top}px; width:{width}px; height:{height}px; border-radius:{height // 2}px;"
            f" background:{bg}'></div>"
            f"<div class='nudge' data-center='{pid}' style='left:{left}px; top:{top}px; width:{width}px; height:{height}px; display:flex;"
            f" align-items:center; justify-content:center; font:800 56px Montserrat; letter-spacing:3px; color:{ink}'>{e(text)}</div>")


def handle_line(s, top=1370, ink=None):
    h = s.get("handle", "@pinswithjohn")
    if not h:
        return ""
    return (f"<div class='abs' style='left:0; top:{top}px; width:1000px; text-align:center; font:700 56px Montserrat;"
            f" color:{ink or s.get('handle_ink', s['ink'] if 'ink' in s else '#111')}'>{e(h)}</div>")


# ------------------------------------------------------------------ Myth vs Fact
def myth(s):
    """myth (crossed out, \n), fact (\n); colours top_bg, top_ink, strike, bottom_bg, bottom_ink,
    myth_pill_bg/ink, fact_pill_bg/ink, handle_ink."""
    top = (f"<div class='abs' style='left:0; top:0; width:1000px; height:640px; background:{s['top_bg']}'></div>"
           + pill("mythpill", 320, 80, 360, 104, s["myth_pill_bg"], s["myth_pill_ink"], "MYTH")
           + f"<div class='abs' style='left:0; top:210px; width:1000px; height:400px; display:flex; align-items:center; justify-content:center; text-align:center'>"
           f"<div id='myth' data-fit='box' data-maxw='840' data-maxsize='{s.get('myth_size', 118)}' data-minsize='100'"
           f" style='font:400 118px/1.08 \"DM Serif Display\"; color:{s['top_ink']}; text-decoration:line-through;"
           f" text-decoration-thickness:10px; text-decoration-color:{s['strike']}'>{e(s['myth']).replace(chr(10), '<br>')}</div></div>")
    bottom = (f"<div class='abs' style='left:0; top:640px; width:1000px; height:860px; background:{s['bottom_bg']}'></div>"
              + pill("factpill", 320, 720, 360, 104, s["fact_pill_bg"], s["fact_pill_ink"], "FACT")
              + f"<div class='abs' style='left:0; top:850px; width:1000px; height:480px; display:flex; align-items:center; justify-content:center; text-align:center'>"
              f"<div id='fact' data-fit='box' data-maxw='860' data-maxsize='{s.get('fact_size', 150)}' data-minsize='100'"
              f" style='font:400 150px/0.98 Anton; color:{s['bottom_ink']}'>{e(s['fact']).replace(chr(10), '<br>')}</div></div>")
    return page(s["bottom_bg"], top + bottom + handle_line(s, 1380, s.get("handle_ink", s["bottom_ink"])))


# ------------------------------------------------------------------ 3 Steps
def steps(s):
    """head (\n), steps [3 short lines, \n allowed], foot; colours bg, ink, num_bg, num_ink, step_ink, foot_ink, handle_ink."""
    head = (f"<div class='abs' style='left:0; top:80px; width:1000px; height:400px; display:flex; align-items:center; justify-content:center; text-align:center'>"
            f"<div id='head' data-fit='box' data-maxw='860' data-maxsize='{s.get('size', 140)}' data-minsize='100'"
            f" style='font:400 140px/0.98 Anton; color:{s['ink']}'>{e(s['head']).replace(chr(10), '<br>')}</div></div>")
    rows = ""
    for i, st in enumerate(s["steps"][:3]):
        y = 540 + i * 230
        rows += (f"<div id='num{i}' class='abs' style='left:80px; top:{y}px; width:170px; height:170px; border-radius:50%; background:{s['num_bg']}'></div>"
                 f"<div class='nudge' data-center='num{i}' data-shape='circle' style='left:80px; top:{y}px; width:170px; height:170px; display:flex;"
                 f" align-items:center; justify-content:center; font:400 112px/1 \"DM Serif Display\"; color:{s['num_ink']}'>{i + 1}</div>"
                 f"<div class='abs' style='left:290px; top:{y}px; width:640px; height:170px; display:flex; align-items:center;"
                 f" font:700 62px/1.12 Montserrat; color:{s['step_ink']}'><div>{e(st).replace(chr(10), '<br>')}</div></div>")
    foot = (f"<div class='abs' style='left:0; top:1250px; width:1000px; text-align:center; font:italic 400 64px \"DM Serif Display\";"
            f" color:{s['foot_ink']}'>{e(s['foot'])}</div>") if s.get("foot") else ""
    return page(s["bg"], head + rows + foot + handle_line(s, 1380))


# ------------------------------------------------------------------ Before / After
def ba(s):
    """head (\n), after_text (\n, short), sub; colours bg, ink, before_card, before_lines, after_card, after_ink,
    pill_bg, pill_ink, sub_ink, handle_ink."""
    head = (f"<div class='abs' style='left:0; top:70px; width:1000px; height:330px; display:flex; align-items:center; justify-content:center; text-align:center'>"
            f"<div id='head' data-fit='box' data-maxw='860' data-maxsize='{s.get('size', 140)}' data-minsize='100'"
            f" style='font:400 140px/0.98 Anton; color:{s['ink']}'>{e(s['head']).replace(chr(10), '<br>')}</div></div>")
    # before: a pin whose words are far too small to read (drawn as thin bars)
    bars = ""
    for r in range(16):
        w = 310 - (r * 37 % 5) * 28
        bars += f"<div class='abs' style='left:{120}px; top:{600 + r * 30}px; width:{w}px; height:9px; border-radius:4px; background:{s['before_lines']}'></div>"
    before = (f"<div class='abs' style='left:70px; top:540px; width:410px; height:620px; border-radius:22px; background:{s['before_card']}'></div>"
              + bars
              + f"<div class='abs' style='left:120px; top:1100px; width:310px; height:30px; border-radius:6px; background:{s['before_lines']}; opacity:0.45'></div>")
    after = (f"<div id='aftercard' class='abs' style='left:520px; top:540px; width:410px; height:620px; border-radius:22px; background:{s['after_card']}'></div>"
             f"<div class='nudge' data-center='aftercard' style='left:520px; top:540px; width:410px; height:620px; display:flex;"
             f" align-items:center; justify-content:center; text-align:center'>"
             f"<div id='after' data-fit='box' data-maxw='340' data-maxsize='{s.get('after_size', 132)}' data-minsize='100'"
             f" style='font:400 132px/0.98 Anton; color:{s['after_ink']}'>{e(s['after_text']).replace(chr(10), '<br>')}</div></div>")
    pills = (pill("beforepill", 85, 470, 380, 100, s["pill_bg"], s["pill_ink"], "BEFORE")
             + pill("afterpill", 535, 470, 380, 100, s["pill_bg"], s["pill_ink"], "AFTER"))
    sub = (f"<div class='abs' style='left:0; top:1210px; width:1000px; text-align:center; font:700 62px/1.15 Montserrat; color:{s['sub_ink']}'>"
           f"{e(s['sub']).replace(chr(10), '<br>')}</div>")
    return page(s["bg"], head + before + after + pills + sub + handle_line(s, 1390))


STYLES = {"bold": bold, "hook": hook, "pack": pack, "editorial": editorial, "myth": myth, "steps": steps, "ba": ba}


def build(spec):
    import layouts2
    if spec["style"] in layouts2.LAYOUTS:
        bg, body, _, _ = layouts2.LAYOUTS[spec["style"]](spec)
        return page(bg, body)
    return STYLES[spec["style"]](spec)
