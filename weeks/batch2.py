"""Batch 2 (built Dec 14, 2026): about 45 clean-style pins for Dec 27, 2026 to Jan 16, 2027.
Every pin: its own headline that names the product, real product content, one main keyword at the start of
the title and description, the right board, and a date that keeps each product link 2+ days apart and at most
3 times in any 7 days (counting the pins already scheduled from the 2026-12-07 week).
Run: python3 weeks/batch2.py   (writes weeks/2026-12-27.json; then build.py weeks/2026-12-27.json)"""
import json
import os
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "2026-12-27.json")
PREV = os.path.join(HERE, "2026-12-07.json")

TPL, TRK, CHK, HCS, KSS = ("https://payhip.com/b/UaXtD", "https://payhip.com/b/EKT5B", "https://payhip.com/b/PBudZ",
                           "https://payhip.com/b/GXURd", "https://payhip.com/b/IYE6t")
SEO, TIPS, STRAT, DESIGN, TEMPL = "Pinterest SEO", "Pinterest Marketing Tips", "Pinterest Marketing Strategy", "Pinterest Pin Design", "Pinterest Pin Templates"
BUS, ACCT, SELL, AFF = "Pinterest for Business", "Pinterest Business Account", "How to Sell on Pinterest", "Pinterest Affiliate Marketing"
TPL8 = ["tpl-p01.png", "tpl-p08.png", "tpl-g05.png", "tpl-p03.png", "tpl-p14.png", "tpl-p10.png", "tpl-p20.png", "tpl-p25.png"]

# (id, link, keyword, board, head, sub, cta, title, description, frame spec)
P = [
 # ---------------- 25 Canva Pin Templates (paid)
 ("tp1", TPL, "pinterest template", TEMPL, "A Pinterest\nTemplate for\nEvery Product", "25 Canva designs + 50 headlines", "See the Templates",
  "Pinterest Template Pack: 25 Canva Pin Designs for Every Product",
  "Pinterest template pack for Canva sellers. Pick a design from 25 editable pins, swap in your product photo and headline, and post. Comes with a swipe file of 50 fill-in headlines. A free Canva account is enough.",
  dict(frame="tablet", cols=4, cards=TPL8)),
 ("tp2", TPL, "pinterest pin design", DESIGN, "Pin Design\nMade Simple\nin Canva", "25 editable pin templates", "Get the Pack",
  "Pinterest Pin Design Made Simple: 25 Canva Templates",
  "Pinterest pin design without the guesswork. Start from 25 templates built with big, readable headlines, change the colours to match your shop, and add one of 50 ready headlines. Works on Canva's free plan.",
  dict(frame="fan", cards=["tpl-p03.png", "tpl-g05.png", "tpl-p25.png", "tpl-p10.png"])),
 ("tp3", TPL, "pinterest canva templates", TEMPL, "Canva Templates\nfor Pinterest\nSellers", "Change the text, photos + colours", "Browse the Pack",
  "Pinterest Canva Templates for Sellers: 25 Pins + 50 Headlines",
  "Pinterest Canva templates for your shop. Each of the 25 pins is fully editable, so you can change the text, photos and colours to fit your brand. The swipe file adds 50 fill-in headlines to pair with them.",
  dict(frame="laptop", content=dict(kind="tpl_grid", cards=TPL8, cols=4, w=700), cards=TPL8)),
 ("tp4", TPL, "pinterest templates canva", TIPS, "25 Pinterest\nTemplates,\nReady in Canva", "Easy to read on a phone", "Open the Pack",
  "Pinterest Templates Canva Pack: 25 Pins Built for Phone Screens",
  "Pinterest templates in Canva, ready to edit. Every design uses large, high-contrast headlines so it reads on a phone screen, where people scroll past pins quickly. Comes with a headline swipe file, and Canva's free plan is fine.",
  dict(frame="phones", content=dict(kind="tpl_grid", cards=TPL8[:4], cols=2, w=400), content2=dict(kind="tpl_grid", cards=TPL8[4:], cols=2, w=400), cards=TPL8)),
 ("tp5", TPL, "pinterest pin design ideas", DESIGN, "Canva Pin\nDesigns in\nMany Styles", "25 templates to start from", "View the Designs",
  "Pinterest Pin Design Ideas for Your Shop: 25 Canva Templates",
  "Pinterest pin design ideas for shop owners. Browse 25 editable Canva templates in several styles, from bold text pins to photo layouts, and make each one yours. 50 ready headlines are included too.",
  dict(frame="browser", content=dict(kind="tpl_grid", cards=TPL8[2:] + TPL8[:2], cols=4, w=700), cards=TPL8)),
 ("tp6", TPL, "pinterest pin templates", TEMPL, "Pinterest Pin\nTemplates With\nBig Headlines", "50 swipe headlines included", "Shop the Pack",
  "Pinterest Pin Templates With Big Headlines (25 Canva Designs)",
  "Pinterest pin templates with big headlines. Clear text is what people read while scrolling, so every design puts the headline first. Edit all 25 in Canva, then pick a headline from the swipe file.",
  dict(frame="fan", kraft=True, cards=["tpl-p20.png", "tpl-p14.png", "tpl-p01.png", "tpl-p08.png", "tpl-p17.png"])),
 ("tp7", TPL, "pinterest templates", TEMPL, "Pinterest\nTemplates for\nYour Products", "25 designs, fully editable", "Get the Templates",
  "Pinterest Templates for Digital Product Sellers (25 in Canva)",
  "Pinterest templates for digital products. Drop in a mockup of your planner, printable or course, change the headline and colours, and your pin is ready. 25 Canva designs plus 50 fill-in headlines.",
  dict(frame="card", content=dict(kind="tpl_grid", cards=TPL8[:6], cols=3, w=600), cards=TPL8, rot=-2)),
 ("tp8", TPL, "pinterest content ideas", DESIGN, "Pinterest\nContent Ideas +\n25 Templates", "Fill-in headlines + editable pins", "See What's Inside",
  "Pinterest Content Ideas: 25 Canva Pin Templates + 50 Headlines",
  "Pinterest content ideas for your next pins. Each of the 50 fill-in headlines pairs with one of 25 editable Canva templates, so you always have a design and a headline ready to go. Made for sellers.",
  dict(frame="booklet", content=dict(kind="tpl_grid", cards=TPL8[:4], cols=2, w=600), content2=dict(kind="hcs_table", n=6, w=600, title="Headline swipe file"),
       cards=TPL8, source="tpl-swipe.png")),
 ("tp9", TPL, "pinterest pin templates", TIPS, "Ready-Made\nPin Templates\nfor Canva", "25 styles to make your own", "See the Pin Pack",
  "Ready-Made Pinterest Pin Templates for Canva (25 + 50 Headlines)",
  "Pinterest pin templates, ready made in Canva. Open a design, type your headline, add your product image and save. All 25 templates and the 50 headlines that come with them work on Canva's free plan.",
  dict(frame="tablet", cols=3, cards=["tpl-p25.png", "tpl-p03.png", "tpl-p17.png", "tpl-p14.png", "tpl-g05.png", "tpl-p01.png"])),
 # ---------------- Pinterest Keyword Tracker (paid)
 ("kt1", TRK, "pinterest analytics", STRAT, "Turn Pinterest\nAnalytics Into\nKeyword Picks", "Log clicks, see what works", "Get the Tracker",
  "Pinterest Analytics Tracker: Log Clicks and Pick Better Keywords",
  "Pinterest analytics, made useful. Copy each pin's clicks into the tracker and see which keywords bring visitors, then put more pins behind those. Excel file that also opens in Google Sheets, with an 11-page guide.",
  dict(frame="card", content=dict(kind="trk_steps", w=560, title="Log every pin"), strip=CORALX if False else None, source="trkg-11.png")),
 ("kt2", TRK, "pinterest seo strategy", SEO, "Plan Your\nPinterest SEO\nKeywords", "Keyword tracker + guide", "See the Spreadsheet",
  "Pinterest SEO Strategy Spreadsheet: Plan and Track Your Keywords",
  "Pinterest SEO strategy in one spreadsheet. List your keywords, add how many people search them, the trend and how crowded they are, and let the Priority column show where to start. Works in Excel and Google Sheets.",
  dict(frame="laptop", content=dict(kind="trk_table", w=700, cols=("Keyword", "Monthly searches", "Competition", "Priority")), source="tracker-table.png")),
 ("kt3", TRK, "pinterest seo keywords", SEO, "Which Pinterest\nKeywords Should\nYou Use First?", "The tracker marks your top picks", "Try the Tracker",
  "Pinterest SEO Keywords Tracker: See Which to Use First",
  "Pinterest SEO keywords, ranked for you. Fill in a row per keyword and the tracker scores it and marks your top picks, so you know which keywords to pin first. Excel or Google Sheets, plus a Quick-Start Guide.",
  dict(frame="card", content=dict(kind="trk_table", w=700), extra="ring", ring=(735, 0, 0, 0), source="tracker-table.png")),
 ("kt4", TRK, "seo pinterest", TIPS, "Pinterest SEO\nKeywords in\nOne Place", "One row per keyword", "Get the Spreadsheet",
  "SEO Pinterest Tracker: Keep Every Keyword in One Spreadsheet",
  "SEO for Pinterest, kept in one spreadsheet. Track every keyword you use, how many people search it and how each pin performs, all in an Excel file that opens in Google Sheets. Comes with a guide.",
  dict(frame="browser", content=dict(kind="trk_table", w=700, cols=("Keyword", "Monthly searches", "Trend", "Peak month")), source="tracker-table.png")),
 ("kt5", TRK, "pinterest traffic", STRAT, "See Which\nKeywords Bring\nYou Traffic", "Every pin's clicks, logged", "Track Your Traffic",
  "Pinterest Traffic Spreadsheet: Which Keywords Bring Visitors?",
  "Pinterest traffic starts with keywords. Log each pin and its outbound clicks, and the tracker shows which keywords actually bring people to your shop. Excel and Google Sheets, with a step-by-step guide.",
  dict(frame="phones", content=dict(kind="trk_steps", w=400, title="Quick-Start Guide"), content2=dict(kind="trk_table", w=400, n=5, cols=("Keyword", "Priority")),
       source="trkg-11.png")),
 ("kt6", TRK, "pinterest seo tips", TIPS, "Pinterest SEO\nTip: Track\nYour Keywords", "Spreadsheet + screenshot guide", "See the Tracker",
  "Pinterest SEO Tips: Track Your Keywords With This Spreadsheet",
  "Pinterest SEO tip: track every keyword. Writing keywords down, with their searches and results, shows you what to repeat and what to drop. This tracker does it in Excel or Google Sheets, with a guide.",
  dict(frame="clipboard", content=dict(kind="trk_table", w=600, cols=("Keyword", "Trend", "Competition", "Priority")), source="tracker-table.png")),
 ("kt7", TRK, "pinterest keyword research", SEO, "Research and\nTrack Pinterest\nKeywords", "Searches, trend, competition", "Get the Tracker",
  "Pinterest Keyword Research Tracker for Excel and Google Sheets",
  "Pinterest keyword research tracker in one place. Find your keywords with the guide, add their monthly searches and trend, rate the competition and follow the Priority column. Excel file, works in Google Sheets.",
  dict(frame="booklet", content=dict(kind="trk_steps", w=600), content2=dict(kind="trk_chart", w=600), source="trkg-08.png")),
 ("kt8", TRK, "pinterest seo", SEO, "Pinterest SEO:\nKnow Your Best\nKeywords", "Your best keywords, flagged", "Start Tracking",
  "Pinterest SEO Spreadsheet: Know Your Best Keywords",
  "Pinterest SEO spreadsheet, no guesswork. Score each keyword on search volume and how hard it is to rank, and the sheet marks your best ones. Opens in Excel and Google Sheets alike, guide included.",
  dict(frame="page", content=dict(kind="trk_table", w=600, cols=("Keyword", "Competition", "Priority")), source="tracker-table.png")),
 ("kt9", TRK, "pinterest keyword tracker", TIPS, "A Pinterest\nKeyword Tracker\nfor Sellers", "Guide with screenshots included", "Get the Spreadsheet",
  "Pinterest Keyword Tracker for Sellers: Excel + Google Sheets",
  "Pinterest keyword tracker for sellers. Keep your keywords, boards and pins in one spreadsheet, see your top picks at a glance and log clicks as they come in. Includes an 11-page guide with screenshots.",
  dict(frame="browser", content=dict(kind="trk_chart", w=700), source="trkg-08.png")),
 # ---------------- Pinterest Setup Checklist (free)
 ("ck1", CHK, "pinterest for small business", BUS, "Pinterest for\nSmall Business\nSetup", "Tick off 5 sections, free", "Get the Free List",
  "Pinterest for Small Business: Free Setup Checklist",
  "Pinterest for small business, set up properly. This free checklist walks you through your business account, keywords, boards, pins and a simple routine, with boxes to tick as you go. Desktop PDF and phone version.",
  dict(frame="clipboard", content=dict(kind="chk_page", secs=[0, 2], w=600), source="chk-1.png")),
 ("ck2", CHK, "pinterest business account", ACCT, "Switch to a\nPinterest\nBusiness Account", "Step 1 of a free checklist", "Get the Checklist",
  "Pinterest Business Account: How to Switch (Free Checklist)",
  "Pinterest business account setup, step 1. Convert your profile for free, set your name and photo, write a short About section and claim your website. The free checklist covers this plus 4 more sections.",
  dict(frame="phones", content=dict(kind="chk_page", secs=[0], w=400, ticks=3), content2=dict(kind="chk_page", secs=[1], w=400), source="chkm-1.png")),
 ("ck3", CHK, "how to sell on pinterest", SELL, "Boards That\nBring Buyers\nto Your Shop", "Free setup checklist, 5 sections", "Download the List",
  "How to Sell on Pinterest: Free Checklist From Account to Boards",
  "How to sell on Pinterest, in order. Set up a business account, find keywords buyers search, group them into 5 to 8 boards, then make pins that link to your shop. A free checklist with every step.",
  dict(frame="card", content=dict(kind="chk_page", secs=[2], w=600, ticks=2), strip="#1F6F68", source="chk-2.png")),
 ("ck4", CHK, "pinterest marketing strategy", STRAT, "Get Your\nPinterest Setup\nin Order", "Free checklist for sellers", "Get the Checklist",
  "Pinterest Marketing Strategy Checklist: Set Up Before You Pin",
  "Pinterest marketing strategy starts with setup. Get your account, keywords and boards right first, then pin on a steady routine and track what works. This free 5-section checklist keeps it in order.",
  dict(frame="booklet", content=dict(kind="chk_page", secs=[0, 1], w=600), content2=dict(kind="chk_page", secs=[2, 3], w=600), source="chk-2.png")),
 ("ck5", CHK, "pinterest marketing tips", TIPS, "5 Pinterest\nSetup Tips for\nNew Accounts", "One free checklist", "Open the Checklist",
  "Pinterest Marketing Tips for New Accounts: Free Setup Checklist",
  "Pinterest marketing tips for new accounts. Name boards after keyword groups, keep them public, warm up before you post and link each pin to the exact page it promises. All in a free 5-section checklist.",
  dict(frame="page", content=dict(kind="chk_page", secs=[2, 3], w=600), source="chk-3.png")),
 ("ck6", CHK, "pinterest affiliate marketing", AFF, "Pinterest\nAffiliate Setup\nChecklist", "Free, desktop + phone", "Get It Free",
  "Pinterest Affiliate Marketing: Free Account Setup Checklist",
  "Pinterest affiliate marketing, set up first. Before your first affiliate pin, convert to a business account, choose keywords people search and build boards around them. Free checklist, desktop and phone.",
  dict(frame="laptop", content=dict(kind="chk_page", secs=[0, 1], w=700), source="chk-1.png")),
 ("ck7", CHK, "pinterest for business", BUS, "Pinterest for\nBusiness,\nSet Up Right", "Profile to pins, in order", "Download Free",
  "Pinterest for Business, Set Up Right: Free 5-Section Checklist",
  "Pinterest for business, from profile to pins. Claim your website, pick 10 to 20 keywords, set up 5 to 8 boards and set a pinning routine you can keep. A free checklist with a phone version.",
  dict(frame="laptop", content=dict(kind="chk_page", secs=[1, 4], w=700), source="chk-3.png")),
 ("ck8", CHK, "pinterest business account", ACCT, "Business\nAccount Basics\nfor Pinterest", "Name, photo, About + website", "Get the Checklist",
  "Pinterest Business Account Checklist: Name, Photo, About and Website",
  "Pinterest business account basics, done right. Use your name or brand only, a clear photo that reads as a small circle, a short About with the keywords buyers search, and a claimed website. Free checklist.",
  dict(frame="card", content=dict(kind="chk_page", secs=[0], w=600, ticks=2), rot=2, source="chk-1.png")),
 ("ck9", CHK, "pinterest marketing strategy", STRAT, "Build 5 to 8\nPinterest\nBoards", "Then pin on a steady routine", "Grab It Free",
  "Pinterest Marketing Strategy: Build 5 to 8 Boards (Free Checklist)",
  "Pinterest marketing strategy, board by board. Group your keywords into 5 to 8 topics, name a board after each one, add a short description and keep it public. Part of a free setup checklist.",
  dict(frame="clipboard", content=dict(kind="chk_page", secs=[2], w=600, ticks=3), source="chk-2.png")),
 # ---------------- Pin Headline Cheat Sheet (free)
 ("hc1", HCS, "pinterest pin ideas", DESIGN, "Copy-Ready\nPin Headline\nIdeas", "10 patterns, free", "Get the Free Sheet",
  "Pinterest Pin Ideas: Copy-Ready Headline Patterns (Free Cheat Sheet)",
  "Pinterest pin ideas, as fill-in headlines. Copy a pattern like 'The ___ Checklist', add your topic and keyword, and it's ready for your pin design. 10 patterns with examples in a free cheat sheet.",
  dict(frame="clipboard", content=dict(kind="hcs_table", n=6, w=640), source="hcs-2.png")),
 ("hc2", HCS, "pinterest content ideas", TIPS, "Headline Ideas\nfor Pinterest\nContent", "Free cheat sheet, 2 pages", "Download Free",
  "Pinterest Content Ideas: Free Headline Cheat Sheet for Sellers",
  "Pinterest content ideas for sellers. Use 10 fill-in headline patterns to turn one product into several pin ideas, each with a clear headline people can read in the feed. Free 2-page cheat sheet.",
  dict(frame="booklet", content=dict(kind="hcs_rules", w=600), content2=dict(kind="hcs_table", n=7, w=600), source="hcs-1.png")),
 ("hc3", HCS, "pinterest pin design ideas", DESIGN, "Design Your Pin\nAround the\nHeadline", "5 rules + 10 patterns, free", "Get the Free Sheet",
  "Pinterest Pin Design Ideas: Headline First (Free Cheat Sheet)",
  "Pinterest pin design ideas, headline first. Lead with what people search, keep it short, and make it big enough to read on a phone. The free cheat sheet covers 5 rules and 10 fill-in headlines.",
  dict(frame="laptop", content=dict(kind="hcs_rules", w=700), source="hcs-1.png")),
 ("hc4", HCS, "pinterest pin ideas", TIPS, "Make Your Pin\nHeadline Clear\nat a Glance", "One of 5 free headline rules", "Read the Rules",
  "Pinterest Pin Ideas: Clear Headlines Win (Free Cheat Sheet)",
  "Pinterest pin ideas work best when they're clear. If someone can't tell what your pin is about in one look, they scroll past. Get all 5 headline rules, plus 10 fill-in patterns, in a free cheat sheet.",
  dict(frame="page", content=dict(kind="hcs_rules", w=600), rot=-2, source="hcs-1.png")),
 ("hc5", HCS, "pinterest content ideas", DESIGN, "Write Pin Titles\nThat Show in\nthe Feed", "Free cheat sheet with 5 rules", "Get the Cheat Sheet",
  "Pinterest Content Ideas: Write Pin Titles That Show in the Feed",
  "Pinterest content ideas need titles people see. The feed often shows only the start of a title, so put your keyword and point in the first 40 characters. More rules and 10 patterns in this free sheet.",
  dict(frame="browser", content=dict(kind="hcs_rules", w=700), source="hcs-1.png")),
 ("hc6", HCS, "pinterest pin ideas", DESIGN, "10 Fill-In\nTitles for\nYour Next Pin", "Each with a worked example", "Copy the Patterns",
  "Pinterest Pin Ideas: 10 Fill-In Titles (Free Cheat Sheet)",
  "Pinterest pin ideas in fill-in form. 'How to Get ___ Without ___' becomes 'How to Get Found Without a Big Following' once you fill it in. This free cheat sheet has 10 patterns like that, each filled in.",
  dict(frame="card", content=dict(kind="hcs_table", n=10, w=700, bar="10 fill-in headlines"), extra="sticker", sticker="10", source="hcs-2.png")),
 ("hc7", HCS, "pinterest pin design ideas", TIPS, "Short Headlines\nfor Pin Designs", "Big, short and clear", "Get the Free Sheet",
  "Pinterest Pin Design Ideas: Keep Headlines Short (Free Cheat Sheet)",
  "Pinterest pin design ideas, kept short. Your pin shows up small on a phone, so the text on the design should be brief and large, with details saved for the description. The free cheat sheet has 5 rules like this.",
  dict(frame="phones", content=dict(kind="hcs_rules", w=400), content2=dict(kind="hcs_table", n=5, w=400), source="hcs-1.png", align="left")),
 ("hc8", HCS, "pinterest content ideas", DESIGN, "Problem-First\nPin Headline\nIdeas", "Rule 3, shown with a sample", "Get the Free Sheet",
  "Pinterest Content Ideas: Problem-First Pin Headlines (Free)",
  "Pinterest content ideas that name a problem. People stop for a problem they already have, so say it, then say what fixes it, like 'No Clicks? Use Bigger Pin Headlines'. You'll find more rules in the free cheat sheet.",
  dict(frame="card", content=dict(kind="hcs_rules", w=620), extra="corner", source="hcs-1.png")),
 ("hc9", HCS, "pinterest pin ideas", TIPS, "Lead Your Pin\nTitle With What\nPeople Search", "Rule 1 of the free cheat sheet", "Get the Cheat Sheet",
  "Pinterest Pin Ideas: Lead Your Title With What People Search (Free)",
  "Pinterest pin ideas get found by their keywords. Use what your buyer types into Pinterest, not a clever name for your product, as in 'Fall Planner Printables for Busy Moms'. Free cheat sheet.",
  dict(frame="card", content=dict(kind="hcs_table", n=5, w=640), rot=2, extra="ribbon", source="hcs-2.png")),
 # ---------------- Pinterest Keyword Starter Sheet (free)
 ("ks1", KSS, "pinterest keyword research", SEO, "Find Pinterest\nKeywords in\n4 Steps", "Free starter sheet", "Get the Free Sheet",
  "Pinterest Keyword Research in 4 Steps (Free Starter Sheet)",
  "Pinterest keyword research in 4 steps. Write what your buyer would type, search it on Pinterest, check that the top pins match what you sell, and give each pin one main keyword. Free worksheet included.",
  dict(frame="laptop", content=dict(kind="kss_steps", w=700), source="kss-1.png")),
 ("ks2", KSS, "pinterest seo keywords", SEO, "Test Your\nPinterest\nKeywords First", "2 quick yes/no checks", "Download Free",
  "Pinterest SEO Keywords: Test Each One First (Free Worksheet)",
  "Pinterest SEO keywords need two checks. Does the keyword show up in Pinterest's suggestions, and do the top pins show something you sell? Keep the ones with two yeses. Free worksheet with 12 rows.",
  dict(frame="clipboard", content=dict(kind="kss_sheet", w=600, rows=10), source="kss-2.png")),
 ("ks3", KSS, "pinterest seo tips", TIPS, "Keywords Buyers\nType, Not Your\nProduct Name", "First step of a free starter sheet", "Get the Starter Sheet",
  "Pinterest SEO Tips: Use the Keywords Buyers Type (Free Sheet)",
  "Pinterest SEO tips start with your buyer. Write down what they would type, the thing they want or the problem they have, not your product's name. Then follow 3 more steps in this free starter sheet.",
  dict(frame="card", content=dict(kind="kss_steps", w=600), rot=-2, btn_w=680, source="kss-1.png")),
 ("ks4", KSS, "pinterest keyword research", SEO, "Check Top Pins\nBefore You Pick\na Keyword", "Free keyword starter sheet", "Get the Worksheet",
  "Pinterest Keyword Research: Check the Top Pins First (Free)",
  "Pinterest keyword research has one key test. Search the keyword and look at the top pins: if they don't match what you sell, skip it, even if lots of people search it. Free 2-page starter sheet.",
  dict(frame="browser", content=dict(kind="kss_steps", w=700), source="kss-1.png")),
 ("ks5", KSS, "pinterest seo keywords", TIPS, "One Main\nKeyword for\nEvery Pin", "Free Pinterest SEO worksheet", "Get the Sheet",
  "Pinterest SEO Keywords: One Main Keyword per Pin (Free Sheet)",
  "Pinterest SEO keywords, one per pin. Put your main keyword near the start of the pin title, in the first sentence of the description and in your board name. Related keywords go in the rest. Free sheet.",
  dict(frame="phones", content=dict(kind="kss_steps", w=400), content2=dict(kind="kss_sheet", w=400, rows=10), source="kss-1.png")),
 ("ks6", KSS, "pinterest seo tips", SEO, "12 Pinterest\nKeyword Ideas,\nChecked", "Free fill-in worksheet", "Fill It In",
  "Pinterest SEO Tips: Check 12 Keyword Ideas (Free Worksheet)",
  "Pinterest SEO tips you can fill in. List up to 12 keyword ideas, mark yes or no for Pinterest suggestions and matching top pins, and note where you'll use each one. Free starter sheet, 2 pages.",
  dict(frame="page", content=dict(kind="kss_sheet", w=600), extra="sticker", sticker="12", source="kss-2.png")),
 ("ks7", KSS, "pinterest keyword research", TIPS, "Find Keywords\nin Pinterest\nSearch", "Free 4-step starter sheet", "Download the Sheet",
  "Pinterest Keyword Research Using Pinterest Search (Free Sheet)",
  "Pinterest keyword research in the search bar. Type your idea, write down the suggestions that drop down and the guide buttons under the bar. They come from what people search. Free starter sheet.",
  dict(frame="booklet", content=dict(kind="kss_steps", w=600), content2=dict(kind="kss_sheet", w=600), source="kss-2.png")),
 ("ks8", KSS, "pinterest seo keywords", SEO, "Pick Keywords\nThat Match\nWhat You Sell", "Free sheet, 2 pages", "Get the Free Sheet",
  "Pinterest SEO Keywords: Skip the Ones That Don't Fit (Free)",
  "Pinterest SEO keywords can mislead you. 'pin templates' mostly shows button and badge pins, not pin designs. Check the top pins before you use any keyword. More examples in the free sheet.",
  dict(frame="laptop", content=dict(kind="kss_sheet", w=700, rows=8), source="kss-2.png", align="left", sub_pos="bottom")),
 ("ks9", KSS, "pinterest seo tips", TIPS, "Pinterest\nKeyword Tips\nfor Beginners", "4 steps + worksheet, free", "Get the Starter Sheet",
  "Pinterest SEO Tips for Beginners: Free Keyword Starter Sheet",
  "Pinterest SEO tips for beginners. Start with what your buyer would type, check it in Pinterest search and the top pins, then give each pin one main keyword. Free 2-page sheet with a fill-in worksheet.",
  dict(frame="card", content=dict(kind="kss_sheet", w=600, rows=8), rot=3, btn_w=680, source="kss-2.png")),
]
CORALX = None

NAME = {TPL: "25 Canva Pin Templates", TRK: "Pinterest Keyword Tracker", CHK: "free Pinterest Setup Checklist",
        HCS: "free Pin Headline Cheat Sheet", KSS: "free Pinterest Keyword Starter Sheet"}
SHOWN = {"tablet": "on a tablet", "fan": "fanned out like cards", "laptop": "on a laptop", "phones": "on two phone screens",
         "browser": "in a browser window", "card": "on a white card", "booklet": "open like a booklet", "clipboard": "on a clipboard",
         "page": "as a printed page"}
WHAT = {TPL: "templates from the", TRK: "keyword list from the", CHK: "sections of the", HCS: "headline patterns from the", KSS: "pages of the"}

# ------------------------------------------------------------------ dates
prev = json.load(open(PREV))
taken = {}
for p in prev["pins"]:
    taken.setdefault(p["link"], []).append(date.fromisoformat(p["when"][:10]))
START, END = date(2026, 12, 27), date(2027, 1, 16)


def ok(link, d):
    ds = taken.get(link, [])
    if any(abs((d - x).days) < 2 for x in ds):
        return False
    for start in [d - timedelta(days=k) for k in range(7)]:
        if sum(1 for x in ds + [d] if 0 <= (x - start).days <= 6) > 3:
            return False
    return True


SLOTS = ["09:20", "10:45", "12:10", "13:35", "15:05", "16:40", "18:15", "19:50", "20:55"]
per_day = {}
order = {TPL: 0, TRK: 1, CHK: 2, HCS: 3, KSS: 4}
by_link = {}
for row in P:
    by_link.setdefault(row[1], []).append(row)
pins = []
for link, rows in sorted(by_link.items(), key=lambda kv: order[kv[0]]):
    d = START
    for row in rows:
        while d <= END and (not ok(link, d) or per_day.get(d, 0) >= 3):
            d += timedelta(days=1)
        if d > END:
            break   # no room left for this product inside the window: drop the rest
        taken.setdefault(link, []).append(d)
        per_day[d] = per_day.get(d, 0) + 1
        pins.append((d, row))
# spread the times across each day
pins.sort(key=lambda x: (x[0], order[x[1][1]]))
count = {}
out = []
for d, row in pins:
    i = count.get(d, 0)
    count[d] = i + 1
    n = per_day[d]
    slot = SLOTS[[[4], [1, 6], [0, 4, 8]][n - 1][i]]
    out.append((f"{d.isoformat()} {slot}", row))

# ------------------------------------------------------------------ colours (no repeat next to each other or on one day)
C, B, M, S, N, L = "#FFF6E9", "#FFDCD2", "#D3F0E5", "#FFD15C", "#1D2B4F", "#E6E4FA"
NAVY, TEAL, CORAL, SUN, CREAM, WHITE, MINTL = "#1D2B4F", "#1F6F68", "#E8603F", "#FFD15C", "#FFF6E9", "#FFFFFF", "#BFE6DA"
CYCLE = [C, M, B, N, L, S, C, B, M, L, N, S, B, C, L, M, S, N]
BTN = {C: (CORAL, WHITE), B: (NAVY, WHITE), M: (NAVY, SUN), S: (NAVY, WHITE), L: (TEAL, WHITE), N: (SUN, NAVY)}
week = {"week": "2026-12-27", "approved": False, "note": "Batch 2 (built Dec 14): clean style, waiting for approval.", "pins": [], "threads": []}
prev_bg, day_bgs = None, {}
k = 0
for when, (pid, link, kw, board, head, sub, cta, title, desc, fr) in out:
    day = when[:10]
    while CYCLE[k % len(CYCLE)] == prev_bg or CYCLE[k % len(CYCLE)] in day_bgs.get(day, []):
        k += 1
    bg = CYCLE[k % len(CYCLE)]
    k += 1
    prev_bg = bg
    day_bgs.setdefault(day, []).append(bg)
    btn, btn_ink = BTN[bg]
    i = len(week["pins"])
    d = dict(style="cl_b2_" + pid, bg=bg, head=head, sub=sub, cta=cta,
             head_ink=(CREAM if i % 2 else SUN) if bg == N else (TEAL if i % 7 == 3 else NAVY),
             sub_ink=MINTL if bg == N else (NAVY if bg == S else TEAL), btn=btn, btn_ink=btn_ink,
             handle_ink=CREAM if bg == N else NAVY, align="left" if i % 4 == 1 else "center",
             sub_pos="bottom" if i % 3 == 2 else "top", shape="rect" if i % 5 == 4 else "pill")
    if bg == N and i % 2 == 0:
        d["head_ink"] = SUN
    d.update(fr)
    if d.get("extra") == "corner" and d["align"] == "center":
        d["align"] = "left"
    if d.get("extra") in ("sticker", "ribbon"):
        d["align"] = "center"
    if d.get("frame") == "card" and fr.get("extra") == "ring":
        d.pop("extra")   # the ring needs exact coordinates: leave it off
    alt = f"The {WHAT[link]} {NAME[link]} shown {SHOWN[d['frame']]}."
    week["pins"].append(dict(id=pid, link=link, board=board, when=when, keywords=[kw], title=title, description=desc,
                             alt=alt, design=d, v=1))
HEADS = {"tp1": "Pro-Looking\nPins Without\na Designer", "tp2": "Pin Design\nWhen You're\nNot a Designer", "tp3": "Pinterest Pins\nThat Match\nYour Brand", "tp4": "Pins People\nCan Read on\nTheir Phone", "tp5": "Fresh Pin\nDesigns Every\nTime You Post", "tp6": "Big Headlines\nThat Stop the\nScroll", "tp7": "Turn Your\nProduct Into a\nPinterest Pin", "tp8": "50 Headlines,\n25 Designs,\nZero Guesswork", "tp9": "Skip the Blank\nCanvas: 25 Pin\nTemplates", "kt1": "Which Keywords\nActually Get\nYou Clicks?", "kt2": "Put Your Pins\nBehind Keywords\nThat Work", "kt4": "All Your\nPinterest\nKeywords, Sorted", "kt6": "Track Keywords,\nPin Smarter", "kt7": "Pin Each\nKeyword Before\nIts Peak Month", "kt8": "Your Top\nKeywords,\nPicked for You", "kt9": "Finally Know\nWhich Pins\nGet Clicks", "ck1": "Boards and\nKeywords That\nGet You Found", "ck2": "Get Analytics\nWith a Free\nBusiness Account", "ck4": "Fix Your\nPinterest Setup\nFirst", "ck5": "New Pinterest\nAccount? Use\nThis Setup List", "ck6": "Affiliate Pins\nNeed This\nSetup First", "ck7": "Is Your\nAccount Ready\nfor Pinterest?", "ck8": "Business\nAccount: Does\nIt Look Pro?", "ck9": "Boards Decide\nWho Sees\nYour Pins", "hc1": "Steal These\nPin Headline\nPatterns", "hc2": "Out of\nHeadline Ideas\nfor Pins?", "hc3": "The Headline\nIs What Gets\nthe Click", "hc4": "Clever Pin\nHeadlines Get\nScrolled Past", "hc5": "Is Your Pin\nTitle Getting\nCut Off?", "hc6": "Fill In the\nBlank, Get a\nPin Headline", "hc7": "Why Short Pin\nHeadlines Get\nRead", "hc8": "Headlines That\nName the\nProblem Win", "hc9": "Pin Titles\nThat Show Up\nin Search", "ks1": "The Keywords\nYour Buyers\nType In", "ks2": "Will This\nKeyword Bring\nYou Buyers?", "ks3": "Your Product\nName Isn't\na Keyword", "ks4": "Do the Top\nPins Match\nYour Keyword?", "ks5": "Where Your\nMain Keyword\nShould Go", "ks6": "Sort Your\nKeyword Ideas\nWith 2 Checks", "ks7": "The Search Bar\nHands You\nKeywords", "ks8": "Pick Keywords\nWith Buyers,\nNot Browsers"}
SUBS = {"tp4": "25 Canva templates, phone-ready"}
for p in week["pins"]:   # hook headlines (Dec 14): every headline gives a reason to click
    p["design"]["head"] = HEADS.get(p["id"], p["design"]["head"])
    p["design"]["sub"] = SUBS.get(p["id"], p["design"]["sub"])
NOCOMMA = {"kt4": ["All Your\nPinterest\nKeywords Sorted", None], "hc6": ["Fill In the\nBlank to Get a\nPin Headline", None], "kt6": ["Track Keywords\nand Pin\nSmarter", None], "kt8": ["Your Top\nKeywords\nPicked for You", "Your shortlist in one column"], "tp8": ["50 Headlines\n25 Designs\nZero Guesswork", None], "ks8": ["Pick Keywords\nWith Buyers\nNot Browsers", "Free 2-page keyword sheet"], "kt1": [None, "Log clicks and see what works"], "hc1": [None, "10 free patterns"], "ck1": [None, "Tick off 5 sections for free"], "hc2": [None, "A free 2-page cheat sheet"], "hc3": [None, "5 rules + 10 free patterns"], "ck3": [None, "Free 5-section setup checklist"], "tp3": [None, "Swap in your text and photos"], "tp4": [None, "Phone-ready Canva templates"], "kt5": [None, "Log every pin's clicks"], "ck6": [None, "Free for desktop + phone"], "kt7": [None, "Searches + trend + competition"], "hc7": [None, "Short and easy to read"], "tp7": [None, "25 fully editable designs"], "ck7": [None, "Profile to pins in order"], "hc8": [None, "Rule 3 shown with a sample"], "ck8": [None, "Profile details done right"]}
for p in week["pins"]:   # no commas in pin text (Dec 14)
    h, sb = NOCOMMA.get(p["id"], (None, None))
    if h: p["design"]["head"] = h
    if sb: p["design"]["sub"] = sb
PLAIN = {'kt2': 'Use Keywords\nThat Get Your\nPins Clicked', 'hc4': 'Why Clever Pin\nHeadlines Get\nIgnored', 'ks3': 'Pick Keywords\nBuyers Actually\nSearch For', 'ks4': 'Is That Keyword\nReally About\nWhat You Sell?', 'kt7': 'Know the Best\nMonth to Pin\nEach Keyword', 'hc7': 'Why Short Pin\nHeadlines\nWork Better', 'ck7': 'Is Your Account\nReady for Buyers\non Pinterest?', 'ck8': 'A Pinterest\nAccount Buyers\nCan Trust', 'hc8': 'Does Your Pin\nHeadline Solve\na Problem?', 'ks6': '2 Quick Checks\nfor Every\nKeyword Idea', 'ks7': 'Let Pinterest\nSearch Find\nYour Keywords', 'ks8': 'Keywords That\nGet Buyers\nNot Just Views', 'tp8': '50 Headlines\nand 25 Designs\nReady to Use', 'ck4': 'Skipped a Step\nin Your\nPinterest Setup?', 'ck1': 'Can Buyers Find\nYour Pinterest\nBoards?', 'ck3': 'Boards That\nLead Buyers to\nYour Shop'}
for p in week["pins"]:   # plain-English headlines (Dec 14)
    if p["id"] in PLAIN: p["design"]["head"] = PLAIN[p["id"]]
SUBFIX = {"ck7": "Every step from profile to pins", "ck9": "Plus a simple pinning routine"}
for p in week["pins"]:
    if p["id"] in SUBFIX: p["design"]["sub"] = SUBFIX[p["id"]]
    if p["id"] == "hc9": p["design"].pop("extra", None)   # FREE badge covered the subline
# third check (Dec 14): the picture, words and alt text must all describe the same thing
CHK_NAMES = ["business account", "keywords", "boards", "pins", "routine"]
def _what(c):
    k = c["kind"]
    if k == "trk_steps": return "the Quick-Start Guide steps for the Pinterest Keyword Tracker"
    if k == "trk_table": return "the keyword table from the Pinterest Keyword Tracker"
    if k == "trk_chart": return "the trend and peak month chart from the Pinterest Keyword Tracker"
    if k == "hcs_table": return ("fill-in headlines from the 50-headline swipe file" if c.get("rows") == "swipe"
                                 else "fill-in headlines with examples from the free Pin Headline Cheat Sheet")
    if k == "hcs_rules": return "the 5 headline rules from the free Pin Headline Cheat Sheet"
    if k == "kss_steps": return "the 4-step page of the free Pinterest Keyword Starter Sheet"
    if k == "kss_sheet": return "the 12-row keyword worksheet from the free Pinterest Keyword Starter Sheet"
    if k == "chk_page":
        names = [CHK_NAMES[i] for i in c.get("secs", [0, 1])]
        return "the " + " and ".join(names) + (" sections" if len(names) > 1 else " section") + " of the free Pinterest Setup Checklist"
    if k == "tpl_grid": return f"{len(c.get('cards', [])) or 'several'} of the 25 Canva Pinterest pin templates"
FIX3 = {"ck1": ("content", {"secs": [1, 2]}), "hc9": ("content", {"kind": "hcs_rules", "w": 620}),
        "tp8": ("content2", {"rows": "swipe", "title": "50-headline swipe file"})}
for p in week["pins"]:
    d = p["design"]
    if p["id"] in FIX3:
        key, upd = FIX3[p["id"]]
        if p["id"] == "hc9": d[key] = upd
        else: d[key].update(upd)
    if p["id"] == "kt9":
        d["head"] = "Catch Each\nKeyword Before\nIt Peaks"
        p["description"] = ("Pinterest keyword tracker for sellers. See when each keyword gets searched most, mark your top picks "
                            "and pin them before their busy month. Works in Excel and Google Sheets, with an 11-page guide.")
    if p["id"] == "kt1":
        p["description"] = p["description"].replace("then put more pins behind those", "then make more pins for those keywords")
    if p["id"] == "hc7": d["sub"] = "Big enough to read on a phone"
    if p["id"] == "hc8": d["sub"] = "Problem first then the fix"
    if p["id"] == "ks5": d["content"]["pick"] = [2, 3]
    if p["id"] == "kt3": d["sub"] = "Scores every keyword for you"
    if p["id"] == "tp8": d["content"]["w"] = 540   # the 2x2 template grid must fit the booklet page
    if p["id"] in ("ck1", "ck3", "ck4", "ck5"): d["sub"] = "Free Setup Checklist"   # user, Dec 14
    parts = [_what(d[k]) for k in ("content", "content2") if isinstance(d.get(k), dict)]
    if not parts and d.get("cards"): parts = [f"{len(d['cards'])} of the 25 Canva Pinterest pin templates"]
    alt = " beside ".join(parts)
    p["alt"] = alt[0].upper() + alt[1:] + " " + SHOWN[d["frame"]] + "."
    TWO = {"hc2": "The 5 headline rules and fill-in headlines from the free Pin Headline Cheat Sheet",
           "hc7": "The 5 headline rules and fill-in headlines from the free Pin Headline Cheat Sheet",
           "ck2": "The business account and keywords sections of the free Pinterest Setup Checklist",
           "ck4": "The business account, keywords, boards and pins sections of the free Pinterest Setup Checklist",
           "kt5": "The Quick-Start Guide steps and keyword table from the Pinterest Keyword Tracker",
           "kt7": "The Quick-Start Guide steps and trend chart from the Pinterest Keyword Tracker",
           "ks5": "The 4-step page and 12-row worksheet from the free Pinterest Keyword Starter Sheet",
           "ks7": "The 4-step page and 12-row worksheet from the free Pinterest Keyword Starter Sheet",
           "tp4": "8 of the 25 Canva Pinterest pin templates"}
    if p["id"] in TWO: p["alt"] = TWO[p["id"]] + " " + SHOWN[d["frame"]] + "."
import importlib.util as _iu   # Dec 14 copy rewrite: short hooks + natural keyword-first descriptions
_sp = _iu.spec_from_file_location("copy_dec14", __file__.replace("batch2.py", "copy_dec14.py")); _c = _iu.module_from_spec(_sp); _sp.loader.exec_module(_c)
for p in week["pins"]:
    if p["id"] in _c.COPY:
        p["design"]["head"], p["description"] = _c.COPY[p["id"]]
for p in week["pins"]:   # owner rule Dec 14: teal text blends into light backgrounds, use navy
    d = p["design"]
    if d["bg"] != "#1D2B4F":
        for k in ("head_ink", "sub_ink"):
            if d.get(k) == "#1F6F68": d[k] = "#1D2B4F"
import sys as _s; _s.path.insert(0, __file__.replace("weeks/batch2.py", "engine")); import alttext as _alt
for p in week["pins"]:
    p["alt"] = _alt.alt(p["design"])
json.dump(week, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(week["pins"]), "pins;", week["pins"][0]["when"], "to", week["pins"][-1]["when"])
missing = [r[0] for r in P if r[0] not in {p["id"] for p in week["pins"]}]
print("no room for:", missing)
