"""Weekly build: draw every pin, run every check, make the review page.

python engine/build.py weeks/2026-12-07.json
-> out/<week>/<pin>.png, out/<week>/review.html, and a summary of failures/warnings.
"""
import base64
import html
import io
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import checks  # noqa: E402
import consistency  # noqa: E402
import fresh  # noqa: E402
import render  # noqa: E402
import unique  # noqa: E402
import timeline  # noqa: E402

ROOT = os.path.dirname(HERE)
e = html.escape


def img_tag(path, width, cls=""):
    im = Image.open(path)
    im = im.resize((width, int(width * 1.5)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "PNG", optimize=True)
    return f"<img class='{cls}' width='{width}' src='data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}'>"


def review_page(week, reports, issues, cfg):
    by = {}
    for it in issues:
        by.setdefault(it["item"], []).append(it)
    fails = sum(1 for i in issues if i["level"] == "fail")
    warns = len(issues) - fails

    def badge(item):
        its = by.get(item, [])
        if not its:
            return "<div class='ok'>✓ All checks passed</div>"
        return "".join(f"<div class='{i['level']}'>{'✗' if i['level'] == 'fail' else '!'} {e(i['msg'])}</div>" for i in its)

    cards = []
    for p in week["pins"]:
        r = reports[p["id"]]
        fs = checks.first_sentence(p["description"])
        rest = p["description"][len(fs):].strip()
        st = checks.seen_title(p["title"])
        cards.append(f"""
<section class='card'>
 <div class='pics'>{img_tag(r['png'], 300)}
  <div class='feed'><div class='lbl'>Feed size: phone · desktop</div>{img_tag(r['png'], 180, 'f')}{img_tag(r['png'], 236, 'f')}</div></div>
 <div class='copy'>
  <h2>{e(p['id'].upper())} <span class='style'>{e(p['design']['style'])}</span></h2>
  <div class='checks'>{badge(p['id'])}</div>
  <div class='lbl'>Seen in the feed</div><div class='feedtitle'>{e(st)}{'…' if len(p['title']) > len(st) else ''}</div>
  <div class='lbl'>Title <span class='n'>{len(p['title'])}/100</span></div>
  <p class='title'><mark>{e(st)}</mark>{e(p['title'][len(st):])}</p>
  <div class='lbl'>Description <span class='n'>{len(p['description'])}/500</span></div>
  <p><mark>{e(fs)}</mark> <span class='more'>… more</span> {e(rest)}</p>
  <div class='lbl'>Keywords</div><p class='kw'>{e(', '.join(p.get('keywords', [])))}</p>
  <div class='lbl'>Alt text</div><p class='alt'>{e(p.get('alt', ''))}</p>
  <div class='lbl'>Posts · Board · Link</div><p>{e(p.get('when') or '(no date)')} · {e(p.get('board') or '(none yet)')} · <a href='{e(p['link'])}'>{e(p['link'].replace('https://', ''))}</a></p>
 </div></section>""")
    threads = "".join(f"<section class='thread'><h3>{e(t['id'].upper())}</h3><div class='checks'>{badge(t['id'])}</div>"
                      f"<p class='ttext'>{e(t['text'])}</p><div class='n'>{len(t['text'])} characters</div></section>"
                      for t in week.get("threads", []))
    status = ("<div class='sum okk'>Everything passed. Ready for your approval.</div>" if not fails else
              f"<div class='sum bad'>{fails} problem{'s' if fails != 1 else ''} to fix before this week can be scheduled</div>")
    if warns:
        status += f"<div class='sum warnn'>{warns} thing{'s' if warns != 1 else ''} worth a look</div>"
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>Week of {e(week['week'])}: review</title><style>
body{{font-family:-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f4f0;color:#1d1d1d;margin:0;padding:20px;line-height:1.5}}
h1{{font-size:22px;margin:0 0 4px}} .sub{{color:#555;margin-bottom:12px}}
.sum{{display:inline-block;padding:6px 12px;border-radius:8px;margin:0 8px 14px 0;font-weight:600}}
.okk{{background:#dff3e4;color:#1d6b34}} .bad{{background:#fde2e1;color:#a1251f}} .warnn{{background:#fff3cd;color:#7a5b00}}
.card{{display:flex;gap:20px;background:#fff;border-radius:14px;padding:18px;margin-bottom:18px;box-shadow:0 1px 3px rgba(0,0,0,.08);flex-wrap:wrap}}
.pics img{{border-radius:10px;display:block}} .feed{{margin-top:10px;display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap}}
.feed .lbl{{width:100%}} .f{{border-radius:8px}}
.copy{{flex:1;min-width:280px}} h2{{margin:0 0 6px;font-size:18px}} .style{{font-size:12px;color:#888;text-transform:uppercase;letter-spacing:.06em}}
.lbl{{font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#888;margin-top:10px}} .n{{text-transform:none;color:#2f6f6a;font-weight:600;font-size:12px}}
.feedtitle{{font-weight:700;background:#f1efea;border-radius:8px;padding:6px 10px;display:inline-block;margin-top:4px}}
p{{margin:4px 0;font-size:15px}} .title{{font-weight:600}} mark{{background:#ffe98a;padding:0 2px;border-radius:3px}}
.more{{color:#888;font-weight:600;font-size:13px}} .kw{{color:#2f6f6a}} .alt{{color:#555;font-size:14px}} a{{color:#2f6f6a}}
.checks div{{font-size:14px;padding:2px 0}} .ok{{color:#1d6b34}} .fail{{color:#a1251f;font-weight:600}} .warn{{color:#7a5b00}}
.thread{{background:#fff;border-radius:14px;padding:14px 18px;margin-bottom:12px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.thread h3{{margin:0 0 4px;font-size:15px}} .ttext{{white-space:pre-wrap;font-size:16px}}
</style></head><body>
<h1>Week of {e(week['week'])}: {len(week['pins'])} pins</h1>
<div class='sub'>{e(week.get('note', ''))}</div>{status}
<h2 style='margin:8px 0 12px'>Pins</h2>{''.join(cards)}
{("<h2 style='margin:18px 0 12px'>Threads posts</h2>" + threads) if threads else ''}
</body></html>"""


def main(path):
    week = json.load(open(path, encoding="utf-8"))
    cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
    out = os.path.join(ROOT, "out", week["week"])
    checks.mark_posted(week, cfg.get("timezone", "America/Toronto"))   # by the clock: overnight pins count the same as daytime ones
    reports = render.render_all({p["id"]: p["design"] for p in week["pins"]}, out)
    issues = checks.check_week(week, reports, cfg)
    issues += consistency.check(week)   # design, title, description and product must all match
    fresh_issues, prints = fresh.check(week, reports, cfg.get('same_link_gap_days', 2), cfg.get('max_pins_per_link_per_week', 3))
    issues += fresh_issues
    issues += unique.check(week, reports, prints)   # hard rule: every design 100% new
    issues += timeline.check(week, reports, prints, cfg)   # neighbours across every batch, day and night
    with open(os.path.join(out, "review.html"), "w", encoding="utf-8") as f:
        f.write(review_page(week, reports, issues, cfg))
    with open(os.path.join(out, "report.json"), "w", encoding="utf-8") as f:
        json.dump({"issues": issues, "reports": reports}, f, indent=1)
    fails = [i for i in issues if i["level"] == "fail"]
    for i in issues:
        print(f"{i['level'].upper():5} {i['item']}: {i['msg']}")
    print(f"\n{len(fails)} fail, {len(issues) - len(fails)} warn  ->  {os.path.join(out, 'review.html')}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
