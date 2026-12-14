"""Research-based pin formula (Dec 13, 2026). Built for outbound clicks:
  1. headline of 5-8 words, positive and result-led, with one specific payoff (the biggest text)
  2. the REAL product shown big (its pages, sheet or templates), about half the pin
  3. one short proof line: what's inside
  4. a short button: what they get
  5. about 15 words or fewer on the whole pin; light backgrounds with bold brand accents; handle small
Every layout is still one-off (unique.py) and the texts inside shapes are measured into the centre.
"""
import base64
import io
import os

from PIL import Image

from layouts2 import NAVY, CORAL, SUN, MINT, CREAM, TEAL, BLUSH, T, box, ctr, fit, handle, cta, joined, br, e, q

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")


def img(name, x, y, w, rot=0, crop=None, shadow=True, radius=10, z=""):
    """A product image as an inline JPEG (no AI or edit metadata: PIL writes none)."""
    im = Image.open(os.path.join(ASSETS, name)).convert("RGB")
    if crop:
        im = im.crop(crop)
    h = round(w * im.height / im.width)
    im = im.resize((w * 2, h * 2), Image.LANCZOS) if im.width < w * 2 else im.resize((w * 2, h * 2), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=88)
    src = "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    sh = "box-shadow:0 18px 40px rgba(29,43,79,.28);" if shadow else ""
    return (f"<img class='abs' src='{src}' style='left:{x}px; top:{y}px; width:{w}px; height:{h}px; border-radius:{radius}px;"
            f" transform:rotate({rot}deg); {sh} {z}'>")


def head(s, ink, accent, font, size, y=70, w=860, x=70, align="left"):
    """Headline with one accent phrase in the brand colour (research: one highlighted phrase tells the eye where to land)."""
    text = br(s["head"])
    if s.get("accent"):
        text = text.replace(e(s["accent"]), f"<span style='color:{accent}'>{e(s['accent'])}</span>")
    return (f"<div id='h' class='abs' data-fit='box' data-maxw='{w}' data-maxsize='{size}' data-minsize='100'"
            f" style='{q(f'left:{x}px; top:{y}px; font-size:{size}px; font-family:{font}; font-weight:900; line-height:1.0; color:{ink}; text-align:{align}; width:{w}px')}'>{text}</div>")


# A ---------------------------------------------------------------- two worksheet pages, fanned
def pages_fan(s):
    bg, ink, acc = MINT, NAVY, "#0F6B5E"
    body = (head(s, ink, acc, "Inter", 112)
            + img(s["page2"], 420, 470, 500, rot=6)
            + img(s["page1"], 90, 420, 520, rot=-4)
            + T(70, 1140, 860, e(s["proof"]), f"font:700 60px Inter; color:{ink}; text-align:center")
            + cta("b", 1235, s["cta"], NAVY, "#FFFFFF")
            + handle(1405, "#3B4A6B"))
    pairs = [(ink, bg, "headline and proof"), (acc, bg, "accent phrase"), ("#FFFFFF", NAVY, "button"), ("#3B4A6B", bg, "handle")]
    return bg, body, pairs, joined(s["head"], s["proof"], s["cta"])


# B ---------------------------------------------------------------- template grid on a tablet
def tablet_grid(s):
    bg, ink, acc = CREAM, NAVY, "#C2412D"
    body = (head(s, ink, acc, "'Fira Sans'", 118, align="center")
            + box(40, 390, 920, 640, f"background:{NAVY}; border-radius:44px; box-shadow:0 20px 44px rgba(29,43,79,.3)")
            + img(s["grid"], 70, 420, 860, shadow=False, radius=20)
            + T(60, 1110, 880, e(s["proof"]), f"font:800 58px 'Fira Sans'; color:{ink}; text-align:center")
            + cta("b", 1215, s["cta"], CORAL, NAVY, font="800 58px 'Fira Sans'")
            + handle(1400, "#4A5670", font="700 56px 'Fira Sans'"))
    pairs = [(ink, bg, "headline and proof"), (acc, bg, "accent phrase"), (NAVY, CORAL, "button"), ("#4A5670", bg, "handle")]
    return bg, body, pairs, joined(s["head"], s["proof"], s["cta"])


# C ---------------------------------------------------------------- desktop PDF + phone PDF side by side
def desk_phone(s):
    bg, ink, acc = SUN, NAVY, "#A8321F"
    phone = (box(600, 500, 320, 620, "background:#0B0C10; border-radius:46px; box-shadow:0 18px 40px rgba(29,43,79,.3)")
             + img(s["phone"], 620, 520, 280, shadow=False, radius=30, crop=(0, 0, 992, 2031)))
    body = (head(s, ink, acc, "Roboto", 112)
            + img(s["desktop"], 70, 380, 580, rot=-3)
            + phone
            + T(60, 1160, 880, e(s["proof"]), f"font:700 58px Roboto; color:{ink}; text-align:center")
            + cta("b", 1250, s["cta"], NAVY, SUN, font="800 58px Roboto")
            + handle(1405, ink, font="700 56px Roboto"))
    pairs = [(ink, bg, "headline and proof"), (acc, bg, "accent phrase"), (SUN, NAVY, "button")]
    return bg, body, pairs, joined(s["head"], s["proof"], s["cta"])


# D ---------------------------------------------------------------- one page, zoomed into the part that matters
def page_zoom(s):
    bg, ink, acc = BLUSH, NAVY, "#A8321F"
    body = (head(s, ink, acc, "Bitter", 110)
            + img(s["page"], 90, 400, 820, crop=s.get("crop"), radius=16)
            + T(70, 1130, 860, e(s["proof"]), f"font:800 60px Bitter; color:{ink}; text-align:center")
            + cta("b", 1225, s["cta"], NAVY, "#FFFFFF", font="800 58px Bitter")
            + handle(1400, "#4A5670", font="700 56px Bitter"))
    pairs = [(ink, bg, "headline and proof"), (acc, bg, "accent phrase"), ("#FFFFFF", NAVY, "button"), ("#4A5670", bg, "handle")]
    return bg, body, pairs, joined(s["head"], s["proof"], s["cta"])


# E ---------------------------------------------------------------- spreadsheet on a laptop
def laptop_sheet(s):
    bg, ink, acc = "#FFFFFF", NAVY, TEAL
    body = (box(0, 0, 1000, 640, f"background:{NAVY}")
            + head(s, "#FFFFFF", SUN, "Inter", 108, y=60)
            + box(50, 440, 900, 380, "background:#2B2F38; border-radius:28px 28px 0 0")
            + img(s["sheet"], 70, 460, 860, shadow=False, radius=8, crop=s.get("crop"))
            + box(10, 820, 980, 40, "background:#C9CED8; border-radius:0 0 30px 30px")
            + T(60, 960, 880, br(s["proof"]), f"font:700 60px/1.15 Inter; color:{ink}; text-align:center")
            + cta("b", 1170, s["cta"], TEAL, "#FFFFFF", font="800 58px Inter")
            + handle(1405, "#4A5670", font="700 56px Inter"))
    pairs = [("#FFFFFF", NAVY, "headline"), (SUN, NAVY, "accent phrase"), (ink, bg, "proof"), ("#FFFFFF", TEAL, "button"), ("#4A5670", bg, "handle")]
    return bg, body, pairs, joined(s["head"], s["proof"], s["cta"])


LAYOUTS = {f.__name__: f for f in (pages_fan, tablet_grid, desk_phone, page_zoom, laptop_sheet)}
