"""Dec 14, 2026: rebuild the 27 paused pins with the outbound-click formula (v3).
Keeps each pin's link, board, date and Buffer draft; replaces design, title, description, alt text and keyword.
Run: python3 weeks/redesign-v3.py   (then build.py weeks/2026-12-07.json)"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.join(HERE, "2026-12-07.json")
SAMPLES = os.path.join(HERE, "samples-formula.json")

# the 5 approved samples become 5 of the 27
FROM_SAMPLE = {"f2": "s1", "s3": "s2", "c3": "s3", "h3": "s4", "k3": "s5"}
SAMPLE_FIX = {
    "c3": dict(keywords=["pinterest business account"],
               title="Pinterest Business Account Setup Checklist (Free, Desktop + Phone)",
               description="Free Pinterest business account checklist. Set up your account in the right order: 5 sections take you "
                           "from your business account to keywords, boards, pins and a simple routine. Desktop PDF plus a phone version."),
    "f2": dict(keywords=["pinterest keyword research"]),
    "s3": dict(keywords=["pinterest pin templates"]),
    "h3": dict(keywords=["pinterest pin ideas"]),
    "k3": dict(keywords=["pinterest keyword tracker"]),
}

NEW = {
    # ---------------- Keyword Starter Sheet (free)
    "f3": dict(keywords=["pinterest seo keywords"],
               title="Pinterest SEO Keywords Worksheet: Free Fill-In Starter Sheet",
               description="Pinterest SEO keywords worksheet, free. Write down keyword ideas, check that each one shows up in "
                           "Pinterest suggestions and that the top pins match what you sell, then keep the ones that pass. Made for sellers.",
               alt="The fill-in worksheet page of the free Pinterest Keyword Starter Sheet, with a magnifier on its yes/no columns for each keyword idea.",
               design=dict(style="zoom_lens", head="Check each\nkeyword\nbefore you pin", accent="before you pin", page="kss-2.png",
                           proof="2 yes/no checks each", cta="Get the free worksheet")),
    "f4": dict(keywords=["pinterest seo tips"],
               title="Pinterest SEO Tips for Sellers: Free Keyword Starter Sheet",
               description="Pinterest SEO tips for sellers, in 4 steps. This free starter sheet shows you how to find what "
                           "buyers type, test each keyword against the top pins, and give each pin one main keyword. Fill-in worksheet included.",
               alt="The 4 steps page of the free Pinterest Keyword Starter Sheet: write what your buyer would type, search it, check the top pins, use one main keyword.",
               design=dict(style="bleed_left", head="Pick keywords\nthat match\nwhat you sell", accent="what you sell", page="kss-1.png",
                           proof="4 steps, free", cta="Download the sheet")),
    "f7": dict(keywords=["pinterest keyword research"],
               title="Pinterest Keyword Research Made Simple: Free 2-Page Worksheet",
               description="Pinterest keyword research, step by step. Start with what your buyer would type, collect the suggestions "
                           "Pinterest shows, and keep only the keywords whose top pins match your product. Free starter sheet.",
               alt="Page one of the free Pinterest Keyword Starter Sheet with a yellow sticky note on it reading 12 rows to fill in.",
               design=dict(style="sticky_note", head="Find keywords\nfor your product", accent="your product", page="kss-1.png",
                           proof="12 rows\nto fill in", cta="Get the free sheet")),
    "f5": dict(keywords=["pinterest seo keywords"],
               title="Find Pinterest SEO Keywords That Fit Your Shop (Free Worksheet)",
               description="Pinterest SEO keywords that fit your shop. Skip keywords whose top pins show something else, even if lots "
                           "of people search them. This free sheet takes you through 4 steps and a fill-in worksheet. Made for sellers.",
               alt="The keyword worksheet from the free Pinterest Keyword Starter Sheet, tucked into a teal folder.",
               design=dict(style="folder_tab", head="Find keywords that\nfit your shop", accent="fit your shop", page="kss-2.png",
                           proof="Free worksheet\n+ 4 simple steps", cta="Grab the free sheet")),
    "f6": dict(keywords=["pinterest keyword research"],
               title="Pinterest Keyword Research Worksheet for Shop Owners (Free)",
               description="Pinterest keyword research for shop owners. See where one main keyword goes on each pin: the title, the "
                           "first sentence of the description and the board name. Then fill in the free worksheet with your ideas.",
               alt="The cover and both pages of the free Pinterest Keyword Starter Sheet, stacked.",
               design=dict(style="cascade", head="Where to put\nyour keywords", accent="your keywords", a="kss-cover.png", b="kss-2.png",
                           c="kss-1.png", proof="Free 2-page starter sheet", cta="Start your list")),
    # ---------------- Pin Headline Cheat Sheet (free)
    "h7": dict(keywords=["pinterest pin ideas"],
               title="Pinterest Pin Ideas: 10 Headline Patterns to Fill In (Free)",
               description="Pinterest pin ideas when you're stuck. Pick one of 10 fill-in patterns, drop in what you sell, "
                           "and your headline is ready to put on your pin. Each pattern comes with an example. Free cheat sheet for sellers and affiliates.",
               alt="The 10 fill-in headlines page of the free Pin Headline Cheat Sheet, with a big number 10 badge.",
               design=dict(style="big_number", head="Pin headlines,\nready to fill in", accent="ready to fill in", page="hcs-2.png",
                           crop=[40, 60, 1405, 1000], num="10", proof="Fill-in patterns + examples", cta="Get the cheat sheet")),
    "h6": dict(keywords=["pinterest pin ideas"],
               title="Pinterest Pin Ideas That Read Clearly: 5 Headline Rules (Free)",
               description="Pinterest pin ideas that read clearly. These 5 headline rules show you how to lead with what people "
                           "search, make the first 40 characters count and keep the text on your design short. Free cheat sheet.",
               alt="The 5 headline rules page of the free Pin Headline Cheat Sheet, with a FREE tag on the corner.",
               design=dict(style="tag_corner", head="Pin headlines\nthat get read", accent="get read", page="hcs-1.png",
                           crop=[0, 480, 1445, 1400], proof="5 rules with real examples", cta="Get the free sheet")),
    "h5": dict(keywords=["pinterest content ideas"],
               title="Pinterest Content Ideas: Free Fill-In Headlines for Your Pins",
               description="Pinterest content ideas, ready to fill in. Choose a headline pattern like 'How to Get ___ Without ___', plug "
                           "in your product and keywords, and put it on your next pin. The free cheat sheet has 10 patterns plus 5 rules.",
               alt="The fill-in headlines table from the free Pin Headline Cheat Sheet, framed like a print on a wall.",
               design=dict(style="framed", head="Stuck on a\npin headline?", accent="pin headline?", page="hcs-2.png",
                           crop=[40, 60, 1405, 1000], proof="Copy one of 10 patterns", cta="Get the cheat sheet")),
    "h4": dict(keywords=["pinterest pin ideas"],
               title="Pinterest Pin Ideas for Sellers: Free Headline Cheat Sheet",
               description="Pinterest pin ideas for sellers. Write headlines that say what your pin is about at first glance, using "
                           "10 fill-in patterns and 5 simple rules. Made for digital product sellers, affiliates and shop owners. Free cheat sheet.",
               alt="The rules page of the free Pin Headline Cheat Sheet filling the top of the pin.",
               design=dict(style="bottom_band", head="Pin headlines\nbuyers click", accent="buyers click", page="hcs-1.png",
                           crop=[0, 470, 1445, 1230], proof="Free · 2 pages", cta="See the 10 patterns")),
    # ---------------- 25 Canva Pin Templates (paid)
    "t7": dict(keywords=["pinterest pin templates"],
               title="Pinterest Pin Templates for Canva: 25 Editable Designs + 50 Headlines",
               description="Pinterest pin templates you can edit in Canva. Change the text, colours and photos on 25 ready-made "
                           "designs, then add a headline from the 50-headline swipe file. Canva's free plan is enough. Built for product sellers.",
               alt="Five of the 25 Canva Pinterest pin templates fanned out like cards on a navy background.",
               design=dict(style="card_row", head="25 pin designs\nto make your own", accent="make your own",
                           cards=["tpl-p01.png", "tpl-p08.png", "tpl-p14.png", "tpl-p20.png", "tpl-p25.png"],
                           proof="Edit them in Canva", cta="See all 25")),
    "p3": dict(keywords=["pinterest templates"],
               title="Pinterest Templates in Canva: 25 Pins Built to Be Read in the Feed",
               description="Pinterest templates made for the feed. Each of the 25 Canva designs uses big, clear headlines that are "
                           "easy to read on a phone, so your pins get noticed. Includes 50 fill-in headlines. Free Canva account works.",
               alt="Five Canva Pinterest pin templates from the pack, scattered like printed photos on kraft paper.",
               design=dict(style="scattered", head="Pin templates\nthat stand out", accent="stand out",
                           cards=["tpl-p03.png", "tpl-p10.png", "tpl-p08.png", "tpl-p25.png", "tpl-p14.png"],
                           proof="25 Canva templates", cta="Browse the pack")),
    "p4": dict(keywords=["pinterest canva templates"],
               title="Pinterest Canva Templates + 50-Headline Swipe File for Sellers",
               description="Pinterest Canva templates with headlines to match. The swipe file gives you 50 fill-in headlines, each "
                           "paired with a template style, so you never start from a blank pin. 25 editable templates included.",
               alt="A page of the 50-headline swipe file from the Canva Pinterest pin templates pack, with one row highlighted.",
               design=dict(style="highlighter", head="50 headlines\nfor your pins", accent="your pins", page="tpl-swipe.png",
                           crop=[0, 100, 935, 760], proof="+ 25 Canva templates", cta="Get the bundle")),
    "p5": dict(keywords=["pinterest pin design ideas"],
               title="Pinterest Pin Design Ideas: 25 Canva Templates to Edit",
               description="Pinterest pin design ideas to edit in Canva. Start from 25 editable templates in different styles, swap "
                           "in your own text and photos, and pair them with 50 ready headlines. No Canva Pro needed. Made for shop owners.",
               alt="Six of the 25 Canva Pinterest pin templates in a neat grid.",
               design=dict(style="masonry", head="Pin templates\nfor any product", accent="any product",
                           cards=["tpl-p01.png", "tpl-p03.png", "tpl-p08.png", "tpl-p10.png", "tpl-p25.png", "tpl-p20.png"],
                           proof="25 editable Canva pins", cta="Shop the templates")),
    # ---------------- Pinterest Setup Checklist (free)
    "s2": dict(keywords=["pinterest for business"],
               title="Pinterest for Business: Free Setup Checklist for Sellers",
               description="Pinterest for business, set up right. This free checklist covers your business account, keywords people "
                           "search, 5 to 8 boards, your pins and how to track what works, with a box to tick for each step. Phone version too.",
               alt="A page of the free Pinterest Setup Checklist on a clipboard, showing the keywords and boards sections.",
               design=dict(style="clipboard", head="Start your\nPinterest\nbusiness account", accent="business account", page="chk-2.png",
                           proof="5 sections to tick off", cta="Get the checklist")),
    "c2": dict(keywords=["pinterest marketing strategy"],
               title="Pinterest Marketing Strategy Starts Here: Free Setup Checklist",
               description="Pinterest marketing strategy, in 5 sections. Set up your business account, find keywords people search, "
                           "build boards Pinterest understands, make pins that get clicked and keep a simple routine. Free checklist.",
               alt="All three pages of the free Pinterest Setup Checklist on a film strip.",
               design=dict(style="filmstrip", head="Set up boards\nthat get found", accent="get found",
                           pages=["chk-1.png", "chk-2.png", "chk-3.png"], proof="Free checklist, 5 sections", cta="Start the checklist")),
    "a3": dict(keywords=["pinterest affiliate marketing", "pinterest business account"],
               title="Pinterest Affiliate Marketing Setup: Free Business Account Checklist",
               description="Pinterest affiliate marketing starts with setup. Before you share affiliate links, switch to a business "
                           "account and build boards around keywords people search. This free checklist walks you through each step.",
               alt="The phone version of the free Pinterest Setup Checklist on two phone screens.",
               design=dict(style="two_phones", head="Set up Pinterest\nbefore your first\naffiliate pin", accent="affiliate pin",
                           p1="chkm-1.png", p2="chkm-2.png", proof="Tick boxes as you go", cta="Get the free PDF")),
    "c4": dict(keywords=["how to sell on pinterest"],
               title="How to Sell on Pinterest: Free Setup Checklist for Shop Owners",
               description="How to sell on Pinterest, from day one. Start with a business account, pick keywords buyers search, and "
                           "build boards and pins that send people to your shop. This free checklist has 5 sections with boxes to tick.",
               alt="The pins and routine page of the free Pinterest Setup Checklist, tilted on a coral background.",
               design=dict(style="tilted_page", head="Pinterest setup\nfor your shop", accent="your shop", page="chk-3.png",
                           proof="Boards, keywords + pins", cta="Download free")),
    "c5": dict(keywords=["pinterest marketing strategy"],
               title="Free Pinterest Marketing Strategy Checklist: 5 Sections to Tick Off",
               description="Pinterest marketing strategy, box by box. Build 5 to 8 boards named after keywords people search, "
                           "write clear board descriptions and warm up your account before you post. Free checklist, phone version too.",
               alt="The build your boards section of the free Pinterest Setup Checklist, resting on a navy half circle.",
               design=dict(style="half_circle", head="Build boards\nthat get your\npins found", accent="pins found", page="chk-2.png",
                           proof="Plus keywords, pins\nand a routine", cta="Grab the checklist")),
    # ---------------- Pinterest Keyword Tracker (paid)
    "a1": dict(keywords=["pinterest affiliate marketing", "pinterest seo"],
               title="Pinterest Affiliate Marketing: Track Which Keywords Get Clicks",
               description="Pinterest affiliate marketing, guided by data. Log every pin with its clicks to see which keywords bring "
                           "people to your affiliate links. The tracker scores keywords for Pinterest SEO and opens in Google Sheets too.",
               alt="The trend and peak month page of the Pinterest Keyword Tracker guide, shown in a browser window.",
               design=dict(style="browser_window", head="Find your best\naffiliate\nkeywords", accent="affiliate", page="trkg-08.png",
                           crop=[60, 380, 1215, 1000], proof="Ranked by priority", cta="Get the tracker")),
    "a2": dict(keywords=["pinterest affiliate marketing", "pinterest seo"],
               title="Pinterest Affiliate Marketing SEO: Keyword Tracker Spreadsheet",
               description="Pinterest affiliate marketing with a plan. Score each keyword on searches, trend and competition, "
                           "then pin your top picks first. This Pinterest SEO spreadsheet opens in Excel and in Google Sheets. Includes an 11-page guide.",
               alt="Two pages of the Pinterest Keyword Tracker Quick-Start Guide open like a book.",
               design=dict(style="open_book", head="Pin your best\nkeyword first", accent="keyword first",
                           left="trkg-01.png", right="trkg-10.png", proof="11-page guide with screenshots", cta="See the tracker")),
    "k4": dict(keywords=["pinterest seo"],
               title="Pinterest SEO Tracker: Score Your Keywords in Excel or Google Sheets",
               description="Pinterest SEO, sorted in one sheet. Add each keyword's monthly searches, trend and competition, and the "
                           "tracker marks your top picks. Use it in Excel or Google Sheets, with a step-by-step Quick-Start Guide.",
               alt="The Pinterest Keyword Tracker spreadsheet with its Priority column circled, showing top picks.",
               design=dict(style="ring_callout", head="Rank your\nPinterest\nkeywords", accent="keywords",
                           sheet="tracker-table.png", crop=[15, 40, 885, 385], proof="Searches, trend + competition", cta="Get the spreadsheet")),
    "k1": dict(keywords=["pinterest traffic"],
               title="Pinterest Traffic Tracker: See Which Pins Send Visitors",
               description="Pinterest traffic, pin by pin. Log each pin's clicks from Pinterest analytics and spot the keywords "
                           "that send visitors to your shop. This keyword tracker spreadsheet works with Excel and Google Sheets and comes with a guide.",
               alt="The log every pin page of the Pinterest Keyword Tracker guide, glowing on a navy background.",
               design=dict(style="spotlight", head="Track the clicks\nfrom every pin", accent="every pin", page="trkg-11.png",
                           proof="See which keywords work", cta="Track your clicks")),
}

w = json.load(open(WEEK))
samples = {p["id"]: p for p in json.load(open(SAMPLES))["pins"]}
w["approved"] = False
w["note"] = "v3 (Dec 14): 27 paused pins rebuilt with the outbound-click formula; waiting for approval."
for p in w["pins"]:
    if p.get("posted"):
        continue
    if p["id"] in FROM_SAMPLE:
        s = samples[FROM_SAMPLE[p["id"]]]
        p.update(title=s["title"], description=s["description"], alt=s["alt"], design=dict(s["design"]), keywords=s["keywords"])
        p.update(SAMPLE_FIX.get(p["id"], {}))
    elif p["id"] in NEW:
        p.update(NEW[p["id"]])
    else:
        raise SystemExit(f"no new design for {p['id']}")
    p["v"] = 3
json.dump(w, open(WEEK, "w"), indent=1, ensure_ascii=False)
print("rebuilt", sum(1 for p in w["pins"] if p.get("v") == 3), "pins")
