"""Outbound-click formula, round 2 (Dec 14, 2026): 22 more one-off layouts.
Each shows the REAL product big, a short result-led headline, one proof line and a short button.
Every layout here is used once and never again (unique.py)."""
from layouts2 import NAVY, CORAL, SUN, MINT, CREAM, TEAL, BLUSH, T, box, ctr, handle, cta, joined, br, e
from layouts3 import img, head

W = "#FFFFFF"


def _out(bg, body, pairs, s):
    return bg, body, pairs, joined(s["head"], s["proof"], s["cta"])


def proof(y, s, ink, font, x=60, w=880, align="center", size=58):
    return T(x, y, w, br(s["proof"]), f"font:800 {size}px/1.15 {font}; color:{ink}; text-align:{align}")


def phone(x, y, w, h, name, rot=0):
    import os
    from PIL import Image
    from layouts3 import ASSETS
    iw = Image.open(os.path.join(ASSETS, name)).width
    return (box(x, y, w, h, f"background:#0B0C10; border-radius:44px; transform:rotate({rot}deg); box-shadow:0 18px 40px rgba(29,43,79,.3)")
            + img(name, x + 16, y + 18, w - 32, rot=rot, shadow=False, radius=30, crop=(0, 0, iw, round(iw * (h - 36) / (w - 32)))))


# ------------------------------------------------ Keyword Starter Sheet
def zoom_lens(s):          # worksheet page + a round magnifier on the yes/no columns
    bg, ink, acc = "#E4EEFA", NAVY, "#B13A24"
    lens = (box(470, 560, 440, 440, f"background:{W}; border-radius:50%; border:16px solid {NAVY}; box-shadow:0 18px 40px rgba(29,43,79,.3); overflow:hidden")
            + img(s["page"], 486, 576, 408, crop=(560, 300, 1240, 980), shadow=False, radius=204)
            + box(840, 950, 50, 170, f"background:{NAVY}; border-radius:24px; transform:rotate(-40deg)"))
    body = (head(s, ink, acc, "Montserrat", 108)
            + img(s["page"], 70, 440, 520, rot=-3)
            + lens
            + proof(1135, s, ink, "Montserrat")
            + cta("b", 1240, s["cta"], CORAL, NAVY)
            + handle(1405, "#3B4A6B"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (NAVY, CORAL, "button"), ("#3B4A6B", bg, "handle")], s)


def bleed_left(s):         # everything left-aligned; page runs off the right edge
    bg, ink, acc = W, NAVY, "#A8321F"
    body = (box(0, 0, 1000, 1500, "background:#FFFFFF") + head(s, ink, acc, "Gelasio", 112, x=70, w=860)
            + img(s["page"], 150, 470, 900, crop=(0, 160, 1445, 1020), radius=24)
            + proof(1060, s, ink, "Gelasio", x=70, w=860, align="left", size=62)
            + cta("b", 1200, s["cta"], NAVY, SUN, w=640, x=70, font="800 56px Gelasio")
            + handle(1400, "#4A5670", x=70, w=860, align="left", font="700 56px Gelasio"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (SUN, NAVY, "button"), ("#4A5670", bg, "handle")], s)


def sticky_note(s):        # page with a yellow sticky note carrying the proof
    bg, ink, acc = "#EFE8FA", NAVY, "#6A3FB5"
    body = (head(s, ink, acc, "Inter", 108, align="center")
            + img(s["page"], 260, 380, 640, rot=3)
            + ctr("note", 70, 760, 380, 330, SUN, br(s["proof"]), f"font:400 64px/1.05 Caveat; color:{NAVY}", radius="6px")
            + cta("b", 1215, s["cta"], NAVY, W, font="800 58px Inter")
            + handle(1400, "#4A3F6B", font="700 56px Inter"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (NAVY, SUN, "sticky note"), (W, NAVY, "button"), ("#4A3F6B", bg, "handle")], s)


def folder_tab(s):         # page tucked into a folder; proof on the folder front
    bg, ink, acc = "#FDE9E2", NAVY, "#B13A24"
    body = (head(s, ink, acc, "Roboto", 110)
            + box(90, 420, 330, 90, f"background:{TEAL}; border-radius:24px 24px 0 0")
            + box(90, 480, 820, 640, f"background:{TEAL}; border-radius:0 24px 24px 24px")
            + img(s["page"], 170, 450, 660, crop=(0, 40, 1445, 1100), radius=6)
            + ctr("front", 60, 860, 880, 280, "#2A8A80", br(s["proof"]), f"font:800 60px/1.1 Roboto; color:{W}", radius="24px")
            + cta("b", 1205, s["cta"], NAVY, W, font="800 58px Roboto")
            + handle(1395, "#4A5670", font="700 56px Roboto"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, "#2A8A80", "folder text"), (W, NAVY, "button"), ("#4A5670", bg, "handle")], s)


def cascade(s):            # three images stepping down the pin, headline below them
    bg, ink, acc = W, NAVY, "#C2412D"
    body = (img(s["a"], 60, 60, 560, rot=-2)
            + img(s["b"], 400, 230, 400, rot=4)
            + img(s["c"], 150, 380, 380, rot=-5)
            + head(s, ink, acc, "Montserrat", 104, y=900, align="center")
            + cta("b", 1170, s["cta"], TEAL, W)
            + proof(1310, s, "#4A5670", "Montserrat", size=56))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, TEAL, "button"), ("#4A5670", bg, "proof")], s)


# ------------------------------------------------ Pin Headline Cheat Sheet
def big_number(s):         # page with a huge round number badge
    bg, ink, acc = "#E2F3E9", NAVY, "#1F6F68"
    body = (head(s, ink, acc, "'Archivo Black'", 100)
            + img(s["page"], 70, 400, 600, crop=s.get("crop"), rot=-2)
            + ctr("num", 590, 520, 340, 340, NAVY, e(s["num"]), f"font:900 170px 'Archivo Black'; color:{SUN}", kind="circle", radius="50%")
            + proof(1110, s, ink, "'Archivo Black'", size=56)
            + cta("b", 1215, s["cta"], NAVY, W, font="800 58px Inter")
            + handle(1400, "#4A5670", font="700 56px Inter"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (SUN, NAVY, "number"), (W, NAVY, "button")], s)


def tag_corner(s):         # headline and proof top-left, the page tilted in from the right with a FREE tag
    bg, ink, acc = "#DDEFF0", NAVY, TEAL
    body = (head(s, ink, acc, "'Source Sans 3'", 116, x=70, w=860)
            + T(70, 330, 860, e(s["proof"]), f"font:800 58px 'Source Sans 3'; color:{ink}")
            + img(s["page"], 230, 520, 760, crop=s.get("crop"), rot=8)
            + ctr("tag", 660, 450, 260, 120, CORAL, "FREE", f"font:900 72px 'Source Sans 3'; color:{NAVY}", radius="60px")
            + cta("b", 1170, s["cta"], TEAL, W, w=640, x=70, font="800 58px 'Source Sans 3'")
            + handle(1380, "#2F4A5A", x=70, w=860, align="left", font="700 56px 'Source Sans 3'"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (NAVY, CORAL, "tag"), (W, TEAL, "button"), ("#2F4A5A", bg, "handle")], s)


def framed(s):             # the page framed like a print on a wall
    bg, ink, acc = "#EAE4DA", NAVY, "#9A3B22"
    body = (head(s, ink, acc, "'Playfair Display'", 112, align="center")
            + box(110, 400, 780, 580, f"background:{W}; border:26px solid {NAVY}; box-shadow:0 22px 44px rgba(0,0,0,.25)")
            + img(s["page"], 176, 466, 648, crop=s.get("crop"), shadow=False, radius=0)
            + proof(1040, s, ink, "'Playfair Display'", size=60)
            + cta("b", 1215, s["cta"], "#9A3B22", W, font="800 58px 'Playfair Display'")
            + handle(1400, "#4A4038", font="700 56px 'Playfair Display'"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, "#9A3B22", "button"), ("#4A4038", bg, "handle")], s)


def bottom_band(s):        # product fills the top, all words sit on a band at the bottom
    bg, ink, acc = W, NAVY, "#A8321F"
    body = (img(s["page"], 0, 0, 1000, crop=s.get("crop"), shadow=False, radius=0)
            + box(0, 760, 1000, 740, f"background:{SUN}")
            + head(s, ink, acc, "Roboto", 110, y=810, align="center")
            + proof(1060, s, ink, "Roboto", size=58)
            + cta("b", 1180, s["cta"], NAVY, SUN, font="800 58px Roboto")
            + handle(1380, ink, font="700 56px Roboto"))
    return _out(SUN, body, [(ink, SUN, "headline"), (acc, SUN, "accent"), (SUN, NAVY, "button")], s)


# ------------------------------------------------ 25 Canva Pin Templates
def card_row(s):           # five templates fanned like a hand of cards, on navy
    bg, ink, acc = NAVY, W, SUN
    cards = "".join(img(n, 60 + i * 150, 470 + abs(i - 2) * 30, 280, rot=(i - 2) * 9) for i, n in enumerate(s["cards"]))
    body = (head(s, ink, acc, "Anton", 128, align="center")
            + cards
            + proof(1080, s, "#CFDBF0", "Inter", size=58)
            + cta("b", 1200, s["cta"], SUN, NAVY, font="800 58px Inter")
            + handle(1395, "#CFDBF0", font="700 56px Inter"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), ("#CFDBF0", bg, "proof"), (NAVY, SUN, "button")], s)


def scattered(s):          # templates as white-bordered prints scattered on kraft
    bg, ink, acc = "#F4E4CF", NAVY, "#B13A24"
    spots = [(70, 420, -8), (370, 390, 5), (660, 440, -4), (220, 700, 7), (540, 720, -6)]
    prints = "".join(box(x, y, 250, 360, f"background:{W}; transform:rotate({r}deg); box-shadow:0 12px 26px rgba(0,0,0,.22)")
                     + img(n, x + 15, y + 15, 220, rot=r, shadow=False, radius=0) for (x, y, r), n in zip(spots, s["cards"]))
    body = (head(s, ink, acc, "'DM Serif Display'", 116, align="center")
            + prints
            + proof(1110, s, ink, "'DM Serif Display'", size=62)
            + cta("b", 1220, s["cta"], CORAL, NAVY, font="800 58px Inter")
            + handle(1400, "#4A4038", font="700 56px Inter"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (NAVY, CORAL, "button"), ("#4A4038", bg, "handle")], s)


def highlighter(s):        # swipe-file page up top with one row highlighted; words underneath
    bg, ink, acc = "#FFF4B8", NAVY, "#B13A24"
    body = (img(s["page"], 70, 60, 860, crop=s.get("crop"), rot=-2)
            + box(85, 270, 830, 64, "background:rgba(255,122,92,.35); border-radius:8px; transform:rotate(-2deg)")
            + head(s, ink, acc, "'Fira Sans'", 112, y=740, align="center")
            + proof(990, s, ink, "'Fira Sans'", size=60)
            + cta("b", 1150, s["cta"], NAVY, W, font="800 58px 'Fira Sans'")
            + handle(1380, "#3B4A6B", font="700 56px 'Fira Sans'"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, NAVY, "button"), ("#3B4A6B", bg, "handle")], s)


def masonry(s):            # six templates in a tidy 3 x 2 grid
    bg, ink, acc = "#E0F0FF", NAVY, "#B13A24"
    grid = "".join(img(n, 85 + (i % 3) * 290, 360 + (i // 3) * 385, 250, radius=14) for i, n in enumerate(s["cards"]))
    body = (head(s, ink, acc, "Montserrat", 104, align="center")
            + grid
            + proof(1150, s, ink, "Montserrat", size=56)
            + cta("b", 1245, s["cta"], NAVY, W)
            + handle(1405, "#4A5670"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, NAVY, "button"), ("#4A5670", bg, "handle")], s)


# ------------------------------------------------ Pinterest Setup Checklist
def clipboard(s):          # checklist page on a clipboard, on teal
    bg, ink, acc = TEAL, W, SUN
    body = (head(s, ink, acc, "'Fira Sans'", 104, align="center")
            + box(170, 440, 660, 700, "background:#B7864F; border-radius:28px; box-shadow:0 20px 40px rgba(0,0,0,.3)")
            + img(s["page"], 205, 490, 590, crop=(0, 0, 1275, 1200), shadow=False, radius=6)
            + box(390, 415, 220, 80, "background:#9AA3AE; border-radius:18px")
            + cta("b", 1175, s["cta"], SUN, NAVY, font="800 58px 'Fira Sans'")
            + proof(1330, s, W, "'Fira Sans'", size=56))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (NAVY, SUN, "button")], s)


def filmstrip(s):          # three pages on a dark film strip
    bg, ink, acc = CREAM, NAVY, "#B13A24"
    holes = "".join(box(30 + i * 80, y, 40, 26, f"background:{CREAM}; border-radius:5px") for i in range(12) for y in (440, 884))
    pages = "".join(img(n, 50 + i * 310, 490, 280, shadow=False, radius=4) for i, n in enumerate(s["pages"]))
    body = (head(s, ink, acc, "'Crimson Text'", 116, align="center")
            + box(0, 420, 1000, 510, "background:#1A1A1A")
            + holes + pages
            + proof(985, s, ink, "'Crimson Text'", size=64)
            + cta("b", 1160, s["cta"], NAVY, W, font="800 58px 'Crimson Text'")
            + handle(1390, "#4A5670", font="700 58px 'Crimson Text'"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, NAVY, "button"), ("#4A5670", bg, "handle")], s)


def two_phones(s):         # the phone version, two screens side by side
    bg, ink, acc = "#D9F2E4", NAVY, "#1F6F68"
    body = (head(s, ink, acc, "'Source Sans 3'", 112, align="center")
            + phone(140, 430, 340, 640, s["p1"], rot=-4)
            + phone(520, 410, 340, 640, s["p2"], rot=4)
            + proof(1105, s, ink, "'Source Sans 3'", size=60)
            + cta("b", 1215, s["cta"], ink, W, font="800 58px 'Source Sans 3'")
            + handle(1400, "#3B4A6B", font="700 56px 'Source Sans 3'"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, ink, "button"), ("#3B4A6B", bg, "handle")], s)


def tilted_page(s):        # one big tilted page, headline on a white card
    bg, ink, acc = "#E6F0FF", NAVY, "#B13A24"
    body = (img(s["page"], 150, 420, 700, crop=(0, 0, 1275, 1200), rot=7)
            + box(50, 50, 900, 330, f"background:{W}; border-radius:28px; box-shadow:0 14px 30px rgba(29,43,79,.2)")
            + head(s, ink, acc, "Inter", 104, y=90, w=820, x=90, align="center")
            + proof(1110, s, NAVY, "Inter", size=58)
            + cta("b", 1215, s["cta"], NAVY, W, font="800 58px Inter")
            + handle(1400, NAVY, font="700 56px Inter"))
    return _out(bg, body, [(ink, W, "headline"), (acc, W, "accent"), (NAVY, bg, "proof"), (W, NAVY, "button")], s)


def half_circle(s):        # page resting on a big navy half circle
    bg, ink, acc = "#FFE9D6", NAVY, "#B13A24"
    body = (box(-250, 760, 1500, 1500, f"background:{NAVY}; border-radius:50%")
            + head(s, ink, acc, "Bitter", 112, align="center")
            + img(s["page"], 90, 430, 820, crop=(0, 690, 1275, 1250), radius=16)
            + proof(1000, s, W, "Bitter", size=58)
            + cta("b", 1185, s["cta"], SUN, NAVY, font="800 58px Bitter")
            + handle(1385, "#CFDBF0", font="700 56px Bitter"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, NAVY, "proof"), (NAVY, SUN, "button"), ("#CFDBF0", NAVY, "handle")], s)


# ------------------------------------------------ Pinterest Keyword Tracker
def browser_window(s):     # browser window on top, words in the middle and below
    bg, ink, acc = "#1D2B4F", W, SUN
    dots = "".join(box(80 + i * 46, 72, 26, 26, f"background:{c}; border-radius:50%") for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]))
    body = (box(40, 40, 920, 640, f"background:{W}; border-radius:22px; box-shadow:0 20px 44px rgba(0,0,0,.35)")
            + box(40, 40, 920, 90, "background:#E9EDF3; border-radius:22px 22px 0 0")
            + dots + box(250, 65, 620, 40, f"background:{W}; border-radius:20px")
            + img(s["page"], 70, 150, 860, crop=s.get("crop"), shadow=False, radius=6)
            + head(s, ink, acc, "Montserrat", 104, y=730, align="center")
            + proof(1090, s, "#CFDBF0", "Montserrat", size=56)
            + cta("b", 1200, s["cta"], SUN, NAVY)
            + handle(1395, "#CFDBF0"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), ("#CFDBF0", bg, "proof"), (NAVY, SUN, "button")], s)


def open_book(s):          # two guide pages open like a book
    bg, ink, acc = "#FFE0D1", NAVY, "#9A3B22"
    body = (head(s, ink, acc, "Gelasio", 112, align="center")
            + img(s["left"], 70, 420, 430, shadow=False, radius=0)
            + img(s["right"], 500, 420, 430, shadow=False, radius=0)
            + box(470, 420, 60, 557, "background:linear-gradient(90deg, rgba(0,0,0,0), rgba(0,0,0,.18), rgba(0,0,0,0))")
            + box(70, 420, 860, 557, "box-shadow:0 22px 44px rgba(29,43,79,.25)")
            + proof(1030, s, ink, "Gelasio", size=60)
            + cta("b", 1180, s["cta"], NAVY, W, font="800 58px Gelasio")
            + handle(1395, "#4A4038", font="700 56px Gelasio"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (W, NAVY, "button"), ("#4A4038", bg, "handle")], s)


def ring_callout(s):       # the sheet with its Priority column ringed
    bg, ink, acc = "#FFF8D6", NAVY, "#A8321F"
    body = (head(s, ink, acc, "'Archivo Black'", 100)
            + img(s["sheet"], 40, 470, 920, crop=s.get("crop"), radius=12)
            + box(770, 450, 190, 440, f"border:10px solid {CORAL}; border-radius:90px")
            + proof(960, s, ink, "Inter", size=60)
            + cta("b", 1180, s["cta"], CORAL, NAVY, font="800 58px Inter")
            + handle(1395, "#4A5670", font="700 56px Inter"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), (NAVY, CORAL, "button"), ("#4A5670", bg, "handle")], s)


def spotlight(s):          # one guide page glowing on navy
    bg, ink, acc = NAVY, W, SUN
    body = (box(100, 330, 800, 800, "background:radial-gradient(circle, rgba(255,209,92,.35), rgba(29,43,79,0) 70%)")
            + head(s, ink, acc, "'Fira Sans'", 112, align="center")
            + img(s["page"], 230, 400, 540, crop=(0, 0, 1275, 1500), radius=10)
            + proof(1060, s, "#CFDBF0", "'Fira Sans'", size=58)
            + cta("b", 1200, s["cta"], SUN, NAVY, font="800 58px 'Fira Sans'")
            + handle(1395, "#CFDBF0", font="700 56px 'Fira Sans'"))
    return _out(bg, body, [(ink, bg, "headline"), (acc, bg, "accent"), ("#CFDBF0", bg, "proof"), (NAVY, SUN, "button")], s)


LAYOUTS = {f.__name__: f for f in (zoom_lens, bleed_left, sticky_note, folder_tab, cascade, big_number, tag_corner, framed,
                                    bottom_band, card_row, scattered, highlighter, masonry, clipboard, filmstrip, two_phones,
                                    tilted_page, half_circle, browser_window, open_book, ring_callout, spotlight)}
