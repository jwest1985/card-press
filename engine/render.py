"""Draw pins from their specs and measure the result.

render_all(specs, out_dir) -> {pin_id: report}
Each report holds: png path, font sizes used, whether every font loaded, and how far the text
inside each shape sits from that shape's centre (after automatic correction).
"""
import io
import json
import os

from PIL import Image
from playwright.sync_api import sync_playwright

import styles

CHROME = os.environ.get("PIN_CHROME", "/usr/bin/google-chrome")

FIT_JS = r"""
() => {
  const out = {};
  // Bold Contrast: one size for every line so the widest line fills 820 px; centred in the space above the button
  for (const el of document.querySelectorAll("[data-fit='bold']")) {
    const maxw = +el.dataset.maxw, maxs = +el.dataset.maxsize;
    el.style.fontSize = '100px';
    let widest = 0;
    for (const ln of el.querySelectorAll('.line')) { const rg = document.createRange(); rg.selectNodeContents(ln); widest = Math.max(widest, rg.getBoundingClientRect().width); }
    let size = Math.min(maxs, Math.floor(maxw / widest * 100));
    const n = el.querySelectorAll('.line').length;
    if (n * size * 0.96 > 1080) size = Math.floor(1080 / (n * 0.96));
    el.style.fontSize = size + 'px';
    const total = n * size * 0.96;
    el.style.top = Math.max(100, 100 + (1162 - total) / 2) + 'px';
    out[el.id || 'bold'] = {size, lines: n, width: Math.round(widest * size / 100)};
  }
  // Editorial headline: shrink until no line is wider than the frame
  for (const el of document.querySelectorAll("[data-fit='box']")) {
    const maxw = +el.dataset.maxw;
    let size = +el.dataset.maxsize;
    el.style.whiteSpace = 'nowrap';
    while (size > 60) {
      el.style.fontSize = size + 'px';
      if (el.getBoundingClientRect().width <= maxw && el.scrollWidth <= maxw) break;
      size -= 2;
    }
    out[el.id || 'box'] = {size};
  }
  return out;
}
"""

FONTS_JS = r"""
async () => {
  await document.fonts.ready;
  const used = new Set();
  for (const el of document.querySelectorAll('#pin *:not(script):not(style):not(svg *)')) {
    const f = getComputedStyle(el).fontFamily.split(',')[0].replace(/["']/g, '').trim();
    if (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) used.add(f);
  }
  const res = {};
  for (const f of used) res[f] = document.fonts.check(`40px "${f}"`) && [...document.fonts].some(ff => ff.family.replace(/["']/g,'') === f && ff.status === 'loaded');
  return res;
}
"""

CENTER_JS = r"""
() => [...document.querySelectorAll('[data-center]')].map((el, i) => {
  const shape = document.getElementById(el.dataset.center);
  const r = shape.getBoundingClientRect();
  return {i, shape: el.dataset.center, kind: el.dataset.shape || 'rect',
          x: r.left, y: r.top, w: r.width, h: r.height, fill: getComputedStyle(shape).backgroundColor};
})
"""

MIN_SIZE_JS = r"""
() => {
  let smallest = 999, where = '', psmall = 999, pwhere = '', prod = [];
  for (const el of document.querySelectorAll('#pin *:not(script):not(style):not(svg *)')) {
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own) continue;
    if (el.closest('.product')) {   // product text: count it and measure its real on-pin size after scaling
      const rr = el.getBoundingClientRect(), fs = parseFloat(getComputedStyle(el).fontSize);
      const k = el.offsetHeight ? rr.height / el.offsetHeight : 1;
      const eff = fs * k;
      prod.push(eff);
      if (eff < psmall) { psmall = eff; pwhere = el.textContent.trim().slice(0, 30); }
      continue;
    }
    const s = parseFloat(getComputedStyle(el).fontSize);
    if (s < smallest) { smallest = s; where = el.textContent.trim().slice(0, 30); }
  }
  return {smallest, where, product_smallest: Math.round(psmall), product_where: pwhere, product_lines: prod.length};
}
"""


def _rgb(css):
    nums = css[css.index("(") + 1:css.index(")")].split(",")
    return tuple(int(float(n)) for n in nums[:3])


def _ink_box(img, c):
    """Bounding box of everything inside the shape that isn't the shape's own colour."""
    fill = _rgb(c["fill"])
    px = img.load()
    x0, y0, x1, y1 = int(c["x"]), int(c["y"]), int(c["x"] + c["w"]), int(c["y"] + c["h"])
    cx, cy = c["x"] + c["w"] / 2, c["y"] + c["h"] / 2
    pad = 10
    xs, ys = [], []
    for y in range(y0 + pad, y1 - pad):
        for x in range(x0 + pad, x1 - pad):
            if c["kind"] == "circle":
                if (x - cx) ** 2 + (y - cy) ** 2 > (c["w"] / 2 - pad) ** 2:
                    continue
            elif c["kind"] == "arch":
                r = c["w"] / 2
                if y < y0 + r and (x - cx) ** 2 + (y - (y0 + r)) ** 2 > (r - pad) ** 2:
                    continue
            elif c["h"] <= 200:  # pill button: skip the rounded ends
                if x < x0 + c["h"] / 2 or x > x1 - c["h"] / 2:
                    continue
            p = px[x, y]
            if abs(p[0] - fill[0]) + abs(p[1] - fill[1]) + abs(p[2] - fill[2]) > 90:
                xs.append(x); ys.append(y)
    if not xs:
        return None
    return min(xs), min(ys), max(xs), max(ys), cx, cy


def _shot(page):
    return Image.open(io.BytesIO(page.screenshot(type="png"))).convert("RGB")


def render_one(page, spec, out_png):
    page.set_content(styles.build(spec))
    fonts = page.evaluate(FONTS_JS)
    fit = page.evaluate(FIT_JS)
    centres = page.evaluate(CENTER_JS)
    nudges = [{"dx": 0.0, "dy": 0.0} for _ in centres]
    img = _shot(page)
    offsets = []
    for _round in range(4):
        offsets = []
        changed = False
        for c, n in zip(centres, nudges):
            box = _ink_box(img, c)
            if box is None:
                offsets.append({"shape": c["shape"], "dx": None, "dy": None}); continue
            bx = (box[0] + box[2]) / 2 - box[4]
            by = (box[1] + box[3]) / 2 - box[5]
            offsets.append({"shape": c["shape"], "dx": round(bx, 1), "dy": round(by, 1)})
            if abs(bx) > 1.5 or abs(by) > 1.5:
                n["dx"] -= bx; n["dy"] -= by; changed = True
        if not changed:
            break
        page.evaluate("(ns) => [...document.querySelectorAll('[data-center]')].forEach((el, i) => {"
                      "el.style.setProperty('--dx', ns[i].dx + 'px'); el.style.setProperty('--dy', ns[i].dy + 'px'); })", nudges)
        img = _shot(page)
    smallest = page.evaluate(MIN_SIZE_JS)
    overlap = None
    if spec["style"] == "hook" and spec.get("handle", "@pinswithjohn"):
        overlap = _handle_gap(page, img)
    img.save(out_png, optimize=True)
    return {"png": out_png, "fonts": fonts, "fit": fit, "centre_offsets": offsets,
            "smallest_text": smallest, "handle_gap": overlap, "size": img.size}


def _handle_gap(page, img):
    """Smallest gap in px between the @handle letters and the circle edge (hook style)."""
    r = page.evaluate("() => { const h = document.getElementById('handle').getBoundingClientRect();"
                      " return [h.left, h.top, h.right, h.bottom]; }")
    bg = img.getpixel((5, 1495))
    px = img.load()
    cx, cy, rad = 695, 1195, 245
    gap = 999
    for y in range(int(r[1]), int(r[3])):
        for x in range(int(r[0]), int(r[2])):
            p = px[x, y]
            if abs(p[0] - bg[0]) + abs(p[1] - bg[1]) + abs(p[2] - bg[2]) > 120:
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5 - rad
                gap = min(gap, d)
    return round(gap, 1)


def render_all(specs, out_dir):
    """specs: {pin_id: design spec}. Returns {pin_id: report}."""
    os.makedirs(out_dir, exist_ok=True)
    reports = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None, args=["--allow-file-access-from-files"])
        page = browser.new_page(viewport={"width": 1000, "height": 1500}, device_scale_factor=1)
        for pid, spec in specs.items():
            reports[pid] = render_one(page, spec, os.path.join(out_dir, f"{pid}.png"))
        browser.close()
    return reports


if __name__ == "__main__":
    import sys
    week = json.load(open(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else "out"
    rep = render_all({p["id"]: p["design"] for p in week["pins"]}, out)
    print(json.dumps(rep, indent=1))
