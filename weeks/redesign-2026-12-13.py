"""Dec 13 redesign: the 27 scheduled-but-not-posted pins get brand-new, one-off designs (v2).
Title, description, link, board and time stay the same. Run once: python weeks/redesign-2026-12-13.py"""
import json

W = "weeks/2026-12-07.json"
POSTED = {"p1", "h1", "s1", "c1", "p2", "f1", "h2", "k2"}

NEW = {
    # ---- Keyword Starter Sheet (free): IYE6t
    "f2": ({"style": "searchbox", "theme": "mint", "hook": "Which keywords\nshould I use?",
            "problem": "Guessing means no searches.", "typed": "e.g. canva templates",
            "suggestions": ["canva templates free", "canva templates ideas", "canva templates 2027"],
            "result": "Result: a keyword list\npulled from Pinterest itself", "cta": "Free worksheet →"},
           "Which keywords should I use? A Pinterest search box with an example product, 'canva templates', typed in and three suggestions ticked, "
           "turning into a keyword list. Free worksheet."),
    "f3": ({"style": "magnifier", "theme": "coral", "hook": "Pinning a lot,\nbut nobody\nfinds you?",
            "problem": "Pinterest can't match you\nto what buyers search.", "guess": "brand name",
            "found": "what buyers\nsearch for", "cta": "Free worksheet →"},
           "Pinning a lot, but nobody finds you? A magnifying glass shows 'brand name' crossed out and 'what buyers search for' ticked."
           " Free worksheet."),
    "f4": ({"style": "keycaps", "theme": "teal", "hook": "The free\nkeyword tool\non Pinterest", "keys": "SEARCH",
            "problem": "Stop guessing. Ask Pinterest.",
            "steps": "Type a topic. Write down\nwhat Pinterest suggests.", "result": "You'll know what\npeople search",
            "cta": "Free worksheet →"},
           "Keyboard keys spelling SEARCH: Pinterest's search bar is a free keyword tool. Type a topic and write down the suggestions."),
    "f7": ({"style": "bullseye", "theme": "mint", "hook": "Too many\nkeywords?", "problem": "Stuffed pins confuse Pinterest.",
            "centre": "ONE", "result": "One main keyword =\na clear topic", "cta": "Free worksheet →"},
           "Too many keywords? A target with ONE in the centre: one main keyword per pin gives Pinterest a clear topic."),
    "f5": ({"style": "anatomy", "theme": "sun", "hook": "Got keywords?\nHere's where\nthey go", "problem": "Right keywords, wrong places?",
            "labels": ["TITLE", "DESCRIPTION", "BOARD"], "result": "All in the right spot ✓", "cta": "Free worksheet →"},
           "Got keywords? A pin drawing with ticked labels showing where they go: title, description and board."),
    "f6": ({"style": "tiles", "theme": "navy", "hook": "Find keywords\nbuyers search", "problem": "Guessing wastes good pins.",
            "steps": ["Write what\nbuyers type", "Search it on\nPinterest", "Look at the\ntop pins", "Pick one\nmain keyword"],
            "result": "A checked keyword per pin", "cta": "4 steps, free sheet →"},
           "Four tiles with the steps to find keywords buyers search, ending with one main keyword ticked."),
    # ---- 25 Canva Pin Templates + 50 headlines ($12): UaXtD
    "s3": ({"style": "phones", "theme": "navy", "hook": "Views but\nno clicks?", "problem": "Text too small for a phone.",
            "result": "Pins people can read at a glance", "cta": "Get the templates →"},
           "Views but no clicks? Two phones: before, a pin with tiny unreadable text; after, a pin with big clear text."),
    "t7": ({"style": "polaroids", "theme": "blush", "hook": "No time to\ndesign pins?", "problem": "Blank canvas, every single time?",
            "steps": ["Edit", "Add link", "Pin it"], "result": "Fresh pins without\nstarting from scratch", "cta": "Get the templates →"},
           "No time to design pins? Three pin templates in photo frames labelled edit, add link, pin it."),
    "p3": ({"style": "eyechart", "theme": "sun", "chart": ["IF", "THEY", "SQUINT", "THEY SCROLL"],
            "result": "25 Canva pin templates\nbig enough to read in the feed", "cta": "Get the templates →"},
           "An eye-test chart reading 'If they squint, they scroll', above 25 Canva pin templates big enough to read in the feed."),
    "p4": ({"style": "typesize", "theme": "coral", "hook": "Tiny text gets\nscrolled past", "problem": "Feed pins are thumbnail-sized.",
            "result": "Big, bold headlines on\n25 Canva templates", "cta": "Get the templates →"},
           "Tiny text gets scrolled past: a small 'Aa' marked before and a huge 'Aa' marked after, for 25 Canva templates."),
    "p5": ({"style": "giftbox", "theme": "teal", "hook": "Never start\na pin from\nscratch again", "tag": "50 + 25",
            "result": "Pick a headline, drop it in a\ntemplate, pin it", "cta": "Get the pack →"},
           "A gift box tagged 50 + 25: 50 headline ideas and 25 Canva pin templates, so you never start a pin from scratch."),
    # ---- Setup Checklist (free): PBudZ
    "c3": ({"style": "chat", "theme": "cream", "q": "Can I sell on\nPinterest with\nzero followers?", "a": "Yes. Buyers find\npins by searching.",
            "result": "Done ✓ Ready for\nbuyers to find me", "cta": "Free checklist →"},
           "Chat bubbles: 'Can I sell on Pinterest with zero followers?' 'Yes. Buyers find pins by searching.' "
           "'Done, ready for buyers to find me.'"),
    "s2": ({"style": "signpost", "theme": "mint", "hook": "New to\nPinterest?", "problem": "Which step comes first?",
            "signs": ["1. Business account", "2. Keywords", "3. Boards"], "result": "✓ Ready to pin", "cta": "Free 5-step checklist →"},
           "New to Pinterest? A signpost with the first steps in order: business account, keywords, boards. Ready to pin."),
    "c2": ({"style": "clipboard", "theme": "navy", "hook": "Pinterest\nfeels\nmessy?", "problem": "Doing it out of order?",
            "items": ["Account setup", "Keywords", "Boards", "Pins", "Pinning routine"], "result": "= Ready to pin",
            "cta": "Free checklist →"},
           "Pinterest feels messy? A clipboard with all five setup steps ticked: account, keywords, boards, pins, routine."),
    "a3": ({"style": "ticket", "theme": "navy", "hook": "New to\naffiliate pins?", "band": "BOARDING PASS", "from": "Brand-new\naccount",
            "to": "Pins buyers\ncan find ✓", "guide_label": "YOUR GUIDE", "guide": "5-step setup checklist", "cta": "Free checklist →"},
           "New to affiliate pins? A boarding pass from 'Brand-new account' to 'Pins buyers can find', guided by a 5-step checklist."),
    "c4": ({"style": "staircase", "theme": "mint", "hook": "Want sales from\nPinterest?", "problem": "Setup comes before pins.",
            "result": "Top step:\na shop-ready\nprofile", "cta": "Free 5-step checklist →"},
           "Want sales from Pinterest? Five stairs numbered 1 to 5 leading to a shop-ready profile."),
    "c5": ({"style": "browser", "theme": "cream", "hook": "Treat Pinterest\nlike Google", "problem": "Buyers search it. So should you.",
            "typed": "your buyer's search", "result": "Be the pin they find", "cta": "Free checklist →"},
           "Treat Pinterest like Google: a buyer's search with your pin highlighted in the results."),
    # ---- Headline Cheat Sheet (free): GXURd
    "h3": ({"style": "notepad", "theme": "sun", "hook": "Why nobody\nclicks your pin:",
            "mistakes": ["No keyword in it", "Too clever", "Too many words"],
            "before": "Unlock Your Potential", "after": "What it is +\nwho it's for", "cta": "Free cheat sheet →"},
           "Why nobody clicks your pin, on a notepad, with a before-and-after pin title: 'Unlock Your Potential' becomes "
           "'What it is + who it's for'."),
    "h7": ({"style": "fillcard", "theme": "navy", "hook": "Blank pin\ntitle?", "problem": "Fill in the blanks instead.",
            "blank": "How to Get ___\nWithout ___", "filled": "How to Get Found\nWithout a Big\nFollowing", "cta": "Free cheat sheet →"},
           "Blank pin title? A fill-in headline, 'How to Get ___ Without ___', filled in as 'How to Get Found Without a Big Following'."),
    "h6": ({"style": "newspaper", "theme": "cream", "mast": "The Daily Pin", "dateline": "HEADLINE EDITION",
            "hook": "Clear headlines\nget the click", "problem": "Vague titles get scrolled past.",
            "before": "Grow Your Dreams", "after": "Pinterest SEO:\n5 Keywords to Start With", "cta": "Free cheat sheet →"},
           "A newspaper headline 'Clear headlines get the click' with a before and after: 'Grow Your Dreams' becomes "
           "'Pinterest SEO: 5 Keywords to Start With'."),
    "h5": ({"style": "stickies", "theme": "blush", "notes": ["Out of pin\nideas?", "Stop Guessing ___.\nStart With ___.",
                                                           "Stop guessing\nkeywords. Start\nwith search.", "Pin it ✓"],
            "cta": "Free cheat sheet →"},
           "Sticky notes: 'Out of pin ideas?', a fill-in headline, the same headline filled in, and 'Pin it'."),
    "h4": ({"style": "bignumber", "theme": "coral", "num": "10", "hook": "headline\nformulas for\nyour next\npins",
            "blank": "The ___\nChecklist", "filled": "The Pin\nHeadline\nChecklist", "cta": "Free cheat sheet →"},
           "A giant 10 beside 'headline formulas for your next pins', with 'The ___ Checklist' filled in as 'The Pin Headline Checklist'."),
    # ---- Keyword Tracker ($22): EKT5B
    "k3": ({"style": "sheet", "theme": "teal", "hook": "Which pins\nactually get\nclicks?", "problem": "No easy way to compare pins.",
            "result": "★ Top keyword, marked", "cta": "Get the tracker →"},
           "Which pins actually get clicks? A spreadsheet of keywords, pins and clicks with the best keyword starred."),
    "a1": ({"style": "missing", "theme": "coral", "big": "MISSING", "hook": "Can't find your own\npin in search?",
            "problem": "Then Pinterest can't either.", "result": "Fix: find what\npeople really search",
            "cta": "Get the tracker →"},
           "A MISSING poster: can't find your own pin in search? Then Pinterest can't either. Fix it with keywords people search."),
    "a2": ({"style": "receipt", "theme": "blush", "hook": "Why your\naffiliate pin\nflopped",
            "lines": [("Design", "OK", False), ("Product", "OK", False), ("Keywords", "MISSING", True)],
            "fix": ("Keywords", "SCORED ✓"), "result": "Now it can\nbe found", "cta": "Get the tracker →"},
           "A receipt for why your affiliate pin flopped: design OK, product OK, keywords missing. Fixed: keywords scored."),
    "k4": ({"style": "bigzero", "theme": "sun", "hook": "Pins stuck\nat zero?", "card": "Your pin stats",
            "stats": ["Impressions", "Saves", "Outbound clicks"],
            "problem": "No searched keywords,\nno views.", "result": "Every keyword scored,\ntop picks flagged", "cta": "Get the tracker →"},
           "Pins stuck at zero? A pin stats card showing 0 impressions, 0 saves and 0 outbound clicks. Fix it with every keyword scored and the top picks flagged."),
    "k1": ({"style": "trafficlight", "theme": "sun", "hook": "No traffic yet?",
            "lights": ["Guessed\nkeywords", "Check and\nscore them", "Know which\npins get clicks"], "cta": "Get the tracker →"},
           "No traffic yet? A traffic light: red for guessed keywords, amber for checking and scoring them, green for knowing which pins get clicks."),
}

COPY = {   # description and title fixes (plain capitals, accurate counts, keywords not words)
    "f2": [("Begin your pinterest keyword research", "Begin your Pinterest keyword research")],
    "s3": [("Pinterest Pin Design Before & After | 25 Canva Templates With Big Text",
            "Pinterest Pin Design: Views but No Clicks? | 25 Canva Templates"),
           ("Small words blur; big ones get read. This before-and-after shows what good pinterest pin design changes: a pin crammed "
            "with tiny text next to one with a few large words. The pack gives you 25 Canva layouts that start from the large-words "
            "side, plus 50 fill-in headline ideas.",
            "Views but no clicks? Check your pin text. Good Pinterest pin design starts with text big enough for a small "
            "screen, because tiny text blurs in the feed. The pack gives you 25 Canva layouts built around big, clear headlines, plus 50 fill-in headline ideas.")],
    "f3": [("Good pinterest seo keywords", "Good Pinterest SEO keywords")],
    "h3": [("then lists 10 headline patterns to try on new pinterest pin design ideas.",
            "then adds 10 headline patterns you can copy. Pinterest pin design ideas for sellers.")],
    "h7": [("A free set of pinterest pin ideas made for sellers", "A free set of Pinterest pin ideas made for sellers")],
    "f4": [("Among the simplest pinterest seo tips", "One of the simplest Pinterest SEO tips")],
    "h6": [("to try as pinterest pin ideas on your next pins.", "to try as Pinterest pin ideas on your next pins.")],
    "a2": [("see if each keyword is growing, and get your best ones marked", "check monthly searches, and get your best ones marked")],
    "f7": [("Practical pinterest seo tips from", "Practical Pinterest SEO tips from")],
    "k4": [("Pinterest SEO comes down to words in the right places", "Pinterest SEO comes down to keywords in the right places")],
    "h5": [("When you're stuck on pinterest content ideas", "When you're stuck on Pinterest content ideas"),
           ('start from a headline pattern instead of a blank page: "How to Get ___ Without ___", "The ___ Checklist" and 8 more, each with an example.',
            'start from a headline pattern instead of a blank page, like "Stop guessing ___. Start with ___." and 9 more, each with an example.')],
    "f5": [("shows where pinterest seo keywords go, plus the 3 steps to find them",
            "shows where Pinterest SEO keywords go, plus the steps to find them")],
    "h4": [("Free 2-page PDF of pinterest pin ideas", "Free 2-page PDF of Pinterest pin ideas")],
    "k1": [("a pin is only shown when its words line up", "a pin is only shown when its keywords line up")],
    "f6": [("This free pinterest keyword research sheet", "This free Pinterest keyword research sheet")],
    "h7": [('Pick a fill-in headline like "Stop guessing ___. Start with ___.", add your own topic',
            'Pick a fill-in headline like "How to Get ___ Without ___", add your own topic')],
}
w = json.load(open(W, encoding="utf-8"))
for p in w["pins"]:
    if p["id"] in POSTED:
        p["posted"] = True
        continue
    design, alt = NEW[p["id"]]
    p["design"], p["alt"], p["v"] = design, alt, 2
    for a, b in COPY.get(p["id"], []):
        hit = False
        for field in ("title", "description"):
            if a in p[field]:
                p[field] = p[field].replace(a, b); hit = True
        assert hit, (p["id"], a[:40])
json.dump(w, open(W, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("redesigned", len(NEW))
