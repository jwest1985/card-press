"""Pin headline hooks (Dec 15, 2026).

Eight hook shapes that work on Pinterest, taken from what works in high-reach posts and
cut down to what fits a search-and-save platform. Every new pin names its shape in
design.hook ("situation", "without", ...). checks.py uses this file to:
  - fail a headline that uses a banned hook type (reply bait, news, money or time claims, hype)
  - fail any swear word anywhere on the pin, spelled out or hidden (f*ck, sh!t, f u c k ...)
  - fail when two pins in a row use the same shape, or a batch leans on too few shapes

Rules that still apply to every headline: 6 words or fewer, no commas, plain English,
names the topic, and the image shows the payoff.
"""
import re

SHAPES = {
    "situation": {
        "what": "Call out the reader's exact situation so the right person stops",
        "examples": ["Pins Getting Views but No Clicks?", "Selling on Pinterest With No Sales?"],
    },
    "without": {
        "what": "The result they want without the hard part",
        "examples": ["Pin Designs Without Hiring a Designer", "Pinterest Setup Without the Guesswork"],
    },
    "mistake": {
        "what": "Warn about a mistake they may be making right now",
        "examples": ["Don't Pin Until You Check This", "Stop Pinning Keywords Nobody Searches"],
    },
    "hidden": {
        "what": "Open a question: the thing most people skip or miss",
        "examples": ["The Keyword Check Most Sellers Skip", "What Nobody Tells You About Boards"],
    },
    "diagnosis": {
        "what": "Name why the problem happens",
        "examples": ["Why Your Pins Get Zero Clicks", "Why Buyers Can't Find Your Pins"],
    },
    "stop_start": {
        "what": "Swap a bad habit for a better one",
        "examples": ["Stop Guessing Keywords. Start Tracking Them."],
    },
    "number": {
        "what": "A specific number instead of an adjective",
        "examples": ["25 Pin Templates Built for Phones", "10 Pin Headline Hooks to Copy"],
    },
    "save": {
        "what": "Promise something worth saving and copying",
        "examples": ["Copy This Pinterest Setup Checklist", "Steal These Pin Headline Hooks"],
    },
}

# hook types that don't fit Pinterest or break the owner's rules
BANNED_HOOKS = [
    (r"\bcomment\b.*\b(and|&)\b.*\bsend\b|\bcomment (below|yes|\w+ and)", "reply bait: you can't reply on a pin"),
    (r"\bhot take\b|\bunpopular opinion\b", "opinion bait: doesn't fit a search platform"),
    (r"\bbreaking\b", "news hook: doesn't fit"),
    (r"\b99 ?%|\bnever fails?\b|\bgo(es)? viral\b|\binsane\b|\bis cooked\b", "hype: reads as a claim, not a promise the pin keeps"),
    (r"\$\s?\d|\bmade \$|\bin \d+ (days|hours|weeks|minutes)\b|\bovernight\b", "money or time claim: not allowed"),
    (r"\bi'?m begging\b|\bi was going to charge\b|\bi shouldn'?t share\b", "personal or insider hook: the account has no face behind it yet"),
]

# swear words, also when hidden with symbols, numbers, spaces or repeated letters
_SWEARS = ["fuck", "shit", "bitch", "damn", "crap", "ass", "bastard", "dick", "piss", "hell", "cunt", "wtf", "stfu", "af"]
_SUBS = {"a": "a@4*", "s": "s$5*", "i": "i!1|*", "o": "o0*", "u": "uv*", "c": "ck*", "e": "e3*", "t": "t7+*", "h": "h#*", "k": "kc*"}


def _swear_re(word):
    parts = []
    for ch in word:
        cls = _SUBS.get(ch, ch) + "*#@!"
        parts.append(f"[{re.escape(cls)}]+")
    return r"(?<![a-z])" + r"[\s._\-]*".join(parts) + r"(?![a-z])"


SWEAR_RES = [re.compile(_swear_re(w), re.I) for w in _SWEARS] + [
    re.compile(r"\bf[\W_]*[*#@!]+[\W_]*k\b", re.I),       # f**k, f*#k
    re.compile(r"\b[a-z][*#@!]{2,}[a-z]?\b", re.I),        # s**t, a**, any masked word
    re.compile(r"\bwtf\b|\bomfg\b|\bffs\b", re.I),
    re.compile(r"(?<![a-z])(fuck|shit|bitch|crap|damn|cunt|piss|bastard|dumbass|jackass)\w*", re.I),  # with endings: crappy, bitchin
]


def swear(text):
    for r in SWEAR_RES:
        m = r.search(text or "")
        if m:
            return m.group(0)
    return None


def banned_hook(head):
    for pat, why in BANNED_HOOKS:
        if re.search(pat, head or "", re.I):
            return why
    return None
