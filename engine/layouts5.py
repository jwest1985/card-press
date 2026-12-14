"""Clean style (Dec 14, 2026), modelled on the look the owner picked: light background, centred,
one bold sans-serif headline that names the product, a short coloured subline, the REAL product shown
big in a straight device or card, a soft circle and dots behind it, one rounded button, the handle.
Product content is the product's own (real template images, real lines from the sheets).
Text inside a .product block is a picture of the product, so the 56px rule for pin copy skips it."""
import html as _h

from layouts2 import NAVY, T, box, ctr, cta, e
CORAL = "#E8603F"   # a touch deeper than brand coral so white text on it stays readable
from layouts3 import img

W = "#FFFFFF"
GREEN = "#1F6F68"
FONT = "Inter"


def _head(s, y=95):
    return (f"<div id='h' class='abs' data-fit='box' data-maxw='880' data-maxsize='104' data-minsize='100'"
            f" style='left:60px; top:{y}px; width:880px; font-size:104px; font-family:Inter; font-weight:700;"
            f" line-height:1.08; letter-spacing:-1px; color:{NAVY}; text-align:center'>"
            + "<br>".join(e(x) for x in s["head"].split("\n")) + "</div>")


def _sub(s, y, ink):
    return T(40, y, 920, e(s["sub"]), f"font:600 56px Inter; color:{ink}; text-align:center; white-space:nowrap")


def _decor(cx, cy, r, tint, dots):
    out = box(cx - r, cy - r, 2 * r, 2 * r, f"background:{tint}; border-radius:50%")
    for (x0, y0) in dots:
        for i in range(4):
            for j in range(4):
                out += box(x0 + i * 22, y0 + j * 22, 8, 8, f"background:{CORAL}; opacity:.35; border-radius:50%")
    return out


def _frame(s, bg, sub_ink, product, btn=CORAL, btn_ink=W, sub_y=355, cta_y=1210):
    body = (_head(s) + _sub(s, sub_y, sub_ink) + product
            + cta("b", cta_y, s["cta"], btn, btn_ink, w=560, font="700 60px Inter")
            + T(0, 1385, 1000, "@pinswithjohn", f"font:600 56px Inter; color:{NAVY}; text-align:center"))
    pairs = [(NAVY, bg, "headline and handle"), (sub_ink, bg, "subline"), (btn_ink, btn, "button")]
    return bg, body, pairs, " ¦ ".join(x.replace("\n", " ") for x in (s["head"], s["sub"], s["cta"]))


# ------------------------------------------------ the templates on a tablet
def clean_tablet(s):
    bg = "#FFF6E9"
    cards = "".join(img(n, 345 + (i % 3) * 108, 548 + (i // 3) * 172, 98, shadow=False, radius=4)
                    for i, n in enumerate(s["cards"]))
    product = (_decor(500, 820, 250, "#FBE6CF", [(215, 640), (720, 860)])
               + box(318, 505, 364, 590, f"background:#11151F; border-radius:34px; box-shadow:0 22px 44px rgba(29,43,79,.28)")
               + box(334, 521, 332, 558, f"background:{W}; border-radius:20px")
               + f"<div class='product'>{cards}</div>")
    return _frame(s, bg, GREEN, product)


# ------------------------------------------------ the cheat sheet as a clean card
def clean_card(s):
    bg = "#CDEFE3"
    rows = s["rows"]
    td = f"border-bottom:2px solid #E6EAF0; padding:10px 12px; vertical-align:top; font:500 26px/1.25 Inter; color:{NAVY}"
    th = f"background:{NAVY}; color:#fff; text-align:left; padding:10px 12px; font:700 26px Inter"
    trs = "".join(f"<tr><td style='{td}; width:34px; color:{GREEN}; font-weight:700'>{i + 1}</td><td style='{td}'>{_h.escape(a)}</td>"
                  f"<td style='{td}; font-style:italic; color:#3B4A6B'>{_h.escape(b)}</td></tr>" for i, (a, b) in enumerate(rows))
    table = (f"<div class='product abs' style='left:110px; top:470px; width:780px; height:660px; background:{W}; border-radius:18px;"
             f" box-shadow:0 20px 44px rgba(29,43,79,.18); padding:40px 36px; box-sizing:border-box'>"
             f"<div style='font:700 44px Inter; color:{NAVY}; text-align:center; margin-bottom:22px'>{_h.escape(s['card_title'])}</div>"
             f"<table style='border-collapse:collapse; width:100%'><tr><th style='{th}'></th><th style='{th}'>Fill in the blanks</th>"
             f"<th style='{th}'>Example</th></tr>{trs}</table></div>")
    ribbon = ctr("rib", 720, 440, 200, 110, CORAL, "FREE", f"font:800 60px Inter; color:{W}", radius="0 0 14px 14px")
    product = _decor(500, 800, 0, bg, [(40, 600), (870, 980)]) + table + ribbon
    return _frame(s, bg, GREEN, product)


# ------------------------------------------------ the tracker on a laptop
def clean_laptop(s):
    bg = "#E6E4FA"
    pill = {"Top pick": ("#1F6F68", "#fff"), "Good": ("#D8F0E4", "#1F6F68"), "Low": ("#F1F3F6", "#8A94A6")}
    td = f"border-bottom:1px solid #E6EAF0; padding:10px 10px; white-space:nowrap; font:500 19px/1.2 Inter; color:{NAVY}"
    th = "background:#2A8A80; color:#fff; text-align:left; padding:9px 10px; font:700 19px Inter"
    trs = ""
    for k, v, t, c, p in s["rows"]:
        pb, pi = pill[p]
        trs += (f"<tr><td style='{td}'>{_h.escape(k)}</td><td style='{td}'>{v}</td><td style='{td}'>{t}</td><td style='{td}'>{c}</td>"
                f"<td style='{td}'><span style='background:{pb}; color:{pi}; padding:3px 10px; border-radius:20px; font:700 19px Inter'>{p}</span></td></tr>")
    heads = "".join(f"<th style='{th}'>{x}</th>" for x in ("Keyword", "Monthly searches", "Trend", "Competition", "Priority"))
    sheet = (f"<div class='product abs' style='left:150px; top:540px; width:700px; height:420px; background:{W}; overflow:hidden'>"
             f"<div style='background:{GREEN}; color:#fff; font:700 26px Inter; padding:12px 18px'>Keyword List</div>"
             f"<table style='border-collapse:collapse; width:100%'><tr>{heads}</tr>{trs}</table></div>")
    product = (_decor(500, 760, 300, "#D6D3F2", [(70, 560), (860, 880)])
               + box(120, 510, 760, 480, "background:#1F232B; border-radius:26px 26px 0 0; box-shadow:0 22px 44px rgba(29,43,79,.25)")
               + sheet
               + box(70, 990, 860, 36, "background:#C9CED8; border-radius:0 0 26px 26px")
               + box(440, 990, 120, 12, "background:#AEB5C2; border-radius:0 0 8px 8px"))
    return _frame(s, bg, GREEN, product, cta_y=1150)


LAYOUTS = {f.__name__: f for f in (clean_tablet, clean_card, clean_laptop)}
