"""Dec 14, 2026: the 27 paused pins in the clean style the owner picked (v4).
Keeps each pin's link, board, date, keyword, title, description and Buffer draft; replaces design and alt text.
Run: python3 weeks/redesign-v4.py   (then build.py weeks/2026-12-07.json)"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.join(HERE, "2026-12-07.json")

C, B, M, S, N, L = "#FFF6E9", "#FFDCD2", "#D3F0E5", "#FFD15C", "#1D2B4F", "#E6E4FA"
NAVY, TEAL, CORAL, SUN, CREAM, WHITE = "#1D2B4F", "#1F6F68", "#E8603F", "#FFD15C", "#FFF6E9", "#FFFFFF"
MINTL = "#BFE6DA"

def light(bg, btn=CORAL, btn_ink=WHITE, sub=TEAL):
    return dict(bg=bg, head_ink=NAVY, sub_ink=sub, btn=btn, btn_ink=btn_ink)

def dark(head=CREAM, btn=SUN, btn_ink=NAVY):
    return dict(bg=N, head_ink=head, sub_ink=MINTL, btn=btn, btn_ink=btn_ink, handle_ink=CREAM)

TPL8 = ["tpl-p01.png", "tpl-p08.png", "tpl-g05.png", "tpl-p03.png", "tpl-p14.png", "tpl-p10.png", "tpl-p20.png", "tpl-p25.png"]

D = {
 "f2": dict(light(C), head="Find Pinterest\nKeywords Buyers\nSearch", sub="Free 4-step keyword worksheet", cta="Get the Free Sheet",
            frame="card", content=dict(kind="kss_steps", w=600), extra="ribbon", source="kss-1.png",
            alt="The 4 steps page of the free Pinterest Keyword Starter Sheet on a cream background with a FREE ribbon."),
 "s3": dict(light(S, btn=CORAL), band=NAVY, head_ink=CREAM, band_sub=MINTL, handle_ink=NAVY, head="25 Canva Pin\nTemplates for\nSellers", sub="Plus a 50-headline swipe file",
            cta="Browse Templates", frame="tablet", cards=TPL8, cols=4,
            alt="A tablet showing eight of the 25 Canva Pinterest pin templates, under a navy headline band on yellow."),
 "c3": dict(light(B, btn=TEAL), head="Start Your\nPinterest\nBusiness Account", sub="Free 5-section checklist", cta="Get the Checklist",
            frame="clipboard", content=dict(kind="chk_page", secs=[0, 1], w=600), source="chk-1.png",
            alt="The free Pinterest Setup Checklist on a clipboard, showing the business account and keywords sections."),
 "h3": dict(light(M, btn=SUN, btn_ink=NAVY), head="Copy 10 Fill-In\nPin Headlines", sub="Free cheat sheet + examples", cta="Get the Free Sheet",
            sub_pos="bottom", frame="card", content=dict(kind="hcs_table", n=10, w=700), extra="sticker", sticker="10", source="hcs-2.png",
            alt="All 10 fill-in headlines from the free Pin Headline Cheat Sheet on a white card, with a number 10 sticker."),
 "k3": dict(light(L), head="Your Pinterest\nKeyword Tracker", sub="See which keywords get clicks", cta="Get the Tracker",
            frame="laptop", content=dict(kind="trk_table", w=700), source="tracker-table.png",
            alt="A laptop showing the Pinterest Keyword Tracker with monthly searches, trend, competition and priority for each keyword."),
 "s2": dict(light(S, btn=NAVY, sub=NAVY), head="Pinterest for\nBusiness Setup", sub="Free checklist + phone version", cta="Get It Free",
            sub_pos="bottom", frame="card", rot=2, content=dict(kind="chk_page", secs=[1, 2], w=600), source="chk-2.png",
            alt="The keywords and boards sections of the free Pinterest Setup Checklist on a white card."),
 "f3": dict(light(L, btn=NAVY), head="Free Pinterest\nKeyword\nWorksheet", sub="12 rows to check your ideas", cta="Download the Sheet",
            frame="booklet", content=dict(kind="kss_steps"), content2=dict(kind="kss_sheet"), source="kss-2.png",
            alt="Both pages of the free Pinterest Keyword Starter Sheet open side by side: the 4 steps and the 12-row worksheet."),
 "t7": dict(dark(), head="25 Editable\nCanva Pin\nTemplates", sub="Plus 50 fill-in headlines", cta="See All 25",
            frame="fan", cards=["tpl-p01.png", "tpl-p08.png", "tpl-p14.png", "tpl-p20.png", "tpl-p25.png"],
            alt="Five of the 25 Canva Pinterest pin templates fanned out like cards on navy."),
 "h7": dict(light(B, btn=NAVY), head="10 Pin Headlines\nto Fill In", sub="Each one with an example", cta="Get the Cheat Sheet",
            frame="card", content=dict(kind="hcs_table", n=5, w=640), extra="ribbon", source="hcs-2.png",
            alt="The first five fill-in headlines from the free Pin Headline Cheat Sheet on a card with a FREE ribbon."),
 "a1": dict(dark(), head="Track Your\nAffiliate\nKeywords", sub="Excel + Google Sheets tracker", cta="See the Tracker", sub_pos="bottom",
            frame="booklet", content=dict(kind="trk_steps", w=600), content2=dict(kind="trk_table", w=600, n=5,
            cols=("Keyword", "Trend", "Competition", "Priority")), source="trkg-01.png",
            alt="The Pinterest Keyword Tracker Quick-Start Guide steps beside the tracker's keyword list, open like a booklet."),
 "c2": dict(light(B, btn=TEAL), align="left", head="Pinterest\nMarketing Setup\nChecklist", sub="Pins, routine + 3 more sections", cta="Start the Checklist",
            frame="card", rot=-2, content=dict(kind="chk_page", secs=[3, 4], w=600), source="chk-3.png",
            alt="The pins and routine sections of the free Pinterest Setup Checklist on a tilted white card."),
 "p3": dict(light(L, btn=NAVY), head="Pinterest\nTemplates Built\nto Be Read", sub="25 Canva designs to edit", cta="View Templates",
            kraft=True, frame="fan", cards=["tpl-p03.png", "tpl-p10.png", "tpl-g05.png", "tpl-p25.png", "tpl-p14.png"],
            alt="Five Canva Pinterest pin templates from the pack laid out on a kraft paper band."),
 "f4": dict(dark(btn=CORAL, btn_ink=WHITE), head="Pinterest SEO\nKeyword Tips\nin 4 Steps", sub="Plus a free fill-in worksheet", cta="Get It Free",
            sub_pos="bottom", frame="page", content=dict(kind="kss_sheet", w=600), source="kss-2.png",
            alt="The fill-in keyword worksheet from the free Pinterest Keyword Starter Sheet as a printed page on navy."),
 "h6": dict(light(C, btn=TEAL), align="left", shape="rect", head="5 Pin Headline\nRules for\nClear Pins", sub="Free cheat sheet for sellers",
            cta="Get the Free Rules", frame="card", rot=2, content=dict(kind="hcs_rules", w=620), extra="corner", source="hcs-1.png",
            alt="The 5 headline rules from the free Pin Headline Cheat Sheet on a card, with a yellow FREE corner banner."),
 "a2": dict(dark(btn=CORAL, btn_ink=WHITE), head="Find the Peak\nMonth for Each\nKeyword", sub="Pinterest SEO tracker + guide", cta="Get the Spreadsheet",
            frame="browser", content=dict(kind="trk_chart", w=700), source="trkg-08.png",
            alt="A browser window showing the trend and peak month step from the Pinterest Keyword Tracker, with a line chart."),
 "f7": dict(light(B, btn=TEAL), head="Check Your\nKeywords\nBefore You Pin", sub="Free starter sheet + worksheet", cta="Grab the Free Sheet",
            sub_pos="bottom", frame="card", rot=-3, content=dict(kind="kss_sheet", w=600, rows=8), extra="sticker", sticker="12", source="kss-2.png",
            alt="The keyword worksheet from the free Pinterest Keyword Starter Sheet on a tilted card with a 12 sticker."),
 "p4": dict(light(M), head="Canva Pin\nTemplates +\n50 Headlines", sub="Pair a headline with every pin", cta="Get the Bundle",
            frame="tablet", cols=3, cards=["tpl-p01.png", "tpl-p08.png", "tpl-g05.png", "tpl-p03.png", "tpl-p14.png", "tpl-p10.png",
                                           "tpl-p20.png", "tpl-p25.png", "tpl-p17.png"],
            alt="A tablet showing nine of the 25 Canva Pinterest pin templates."),
 "a3": dict(light(S, btn=NAVY, sub=NAVY), head="Set Up Pinterest\nfor Affiliate\nMarketing", sub="Free setup checklist", cta="Get Free Checklist",
            sub_pos="bottom", frame="phones", content=dict(kind="chk_page", secs=[0, 1], w=400), content2=dict(kind="chk_page", secs=[2, 3], w=400),
            source="chkm-1.png", alt="Two phones showing the phone version of the free Pinterest Setup Checklist."),
 "k4": dict(dark(head=SUN, btn=CORAL, btn_ink=WHITE), head="Score Your\nPinterest SEO\nKeywords", sub="Top picks marked for you", cta="Start Scoring",
            sub_pos="bottom", frame="card", content=dict(kind="trk_table", w=700), source="tracker-table.png",
            alt="The Pinterest Keyword Tracker table on a white card, with its Priority column showing top picks."),
 "h5": dict(light(C, btn=NAVY, btn_ink=SUN), head_ink=TEAL, shape="rect", head="Pinterest\nHeadline Ideas\nto Fill In", sub="Free cheat sheet, 10 patterns",
            cta="Download Free", sub_pos="bottom", frame="card", content=dict(kind="hcs_table", n=7, w=660, bar="The Pin Headline Cheat Sheet"),
            source="hcs-2.png", alt="Seven of the fill-in headlines from the free Pin Headline Cheat Sheet on a card with a navy title bar."),
 "c4": dict(light(L, btn=CORAL), align="left", head="Selling on\nPinterest? Start\nWith This Setup", sub="Free, 5 sections to tick off", cta="Download Free",
            frame="page", content=dict(kind="chk_page", secs=[0, 2], w=600), extra="corner", source="chk-1.png",
            alt="A page of the free Pinterest Setup Checklist with a yellow FREE corner banner."),
 "f5": dict(light(M, btn=NAVY), head="Pinterest\nKeywords That\nFit Your Shop", sub="Free 2-page starter sheet", cta="Get the Worksheet",
            frame="clipboard", content=dict(kind="kss_steps", w=600), source="kss-1.png",
            alt="The 4 steps page of the free Pinterest Keyword Starter Sheet on a clipboard."),
 "p5": dict(light(B, btn=NAVY), head="Pin Design Ideas\nYou Can Edit", sub="25 Canva templates in one pack", cta="Shop the Templates",
            frame="laptop", content=dict(kind="tpl_grid", cards=TPL8, cols=4, w=700), cards=TPL8,
            alt="A laptop showing eight of the 25 Canva Pinterest pin templates in a grid."),
 "h4": dict(light(S, btn=NAVY, sub=NAVY), align="left", head="Pin Headline\nIdeas for\nSellers", sub="Free fill-in cheat sheet", cta="See the 10 Patterns",
            frame="page", content=dict(kind="hcs_table", n=6, w=640), source="hcs-2.png",
            alt="Six fill-in headlines from the free Pin Headline Cheat Sheet as a printed page on yellow."),
 "c5": dict(light(C, btn=TEAL), head="Build Boards\nThat Get Pins\nFound", sub="Part of a free setup checklist", cta="Grab the Checklist",
            frame="card", strip=TEAL, content=dict(kind="chk_page", secs=[2], w=600, ticks=2), disc=(330, "#FBE6CF"), source="chk-2.png",
            alt="The build your boards section of the free Pinterest Setup Checklist on a white card."),
 "k1": dict(light(M, btn=NAVY), head="Track the Clicks\nFrom Every Pin", sub="Keyword tracker + 11-page guide", cta="Track Your Clicks",
            sub_pos="bottom", frame="card", strip=CORAL, content=dict(kind="trk_steps", w=560, title="Pinterest Keyword Tracker guide"),
            source="trkg-11.png", alt="The 7 steps of the Pinterest Keyword Tracker Quick-Start Guide on a white card."),
 "f6": dict(light(L, btn=TEAL), align="left", head="Where to Put\nYour Pinterest\nKeywords", sub="Free sheet with 4 simple steps", cta="Start Your List",
            frame="page", rot=3, content=dict(kind="kss_steps", w=600), source="kss-1.png",
            alt="The 4 steps page of the free Pinterest Keyword Starter Sheet as a printed page."),
}

w = json.load(open(WEEK))
w["approved"] = False
w["note"] = "v4 (Dec 14): 27 paused pins in the clean style the owner picked; waiting for approval."
for p in w["pins"]:
    if p.get("posted"):
        continue
    d = dict(D[p["id"]])
    alt = d.pop("alt")
    d["style"] = "cl_" + p["id"]
    p["design"] = d
    p["alt"] = alt
    p["v"] = 4
json.dump(w, open(WEEK, "w"), indent=1, ensure_ascii=False)
print("rebuilt", sum(1 for p in w["pins"] if p.get("v") == 4))
