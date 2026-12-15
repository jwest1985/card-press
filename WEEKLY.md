# Weekly run (Claude + John, one session a week)

Everything about a week lives in one file: `weeks/<monday date>.json`. Nothing is scheduled until John approves it.

> Threads dropped on 2026-12-08: the engine makes Pinterest pins only. Leave `threads` empty in week files.

## 0. Board check (before every new batch)
- John opens his Pinterest profile in his browser and we look at every board together: how many of his own pins each one has.
- He no longer saves other people's pins (Dec 14, 2026); boards are filled with his own pins.
- Main keywords come first: pins for the highest-traffic keywords that match buyer intent are the priority. Thin boards get filled after that, never at the cost of the main keywords.
- A pin goes on a board only if its keyword, title, description and product page all match that board's intent. Pins are never moved to a board just to even out the numbers; thin boards get new pins written for their own keyword.

## 1. Keywords (before writing anything)
- Pull Pinterest's related searches for each topic (TinyFish on `pinterest.com/search/pins/?q=...`, the guide chips at the top).
- John checks volume and trend in AskTrends. Only keywords he OKs are used.
- `canva pin templates` alone brings up badge/button pins; don't lead with it.

## 2. Pick the mix
- Follow `keywords.json` → `priority`: about 70% of the week's pins on tier 1 (highest buyer intent), 20% tier 2, 10% tier 3.
- Most pins sell a paid product; the free checklist is a small share.
- Several fresh designs per tier-1 keyword each week (new colours, layouts and angles), never a copy of an earlier pin.

## Fresh pins (what Pinterest counts as new)
Pinterest judges freshness by the finished image: a design it has never seen. A new design pointing at a product page we've pinned before is fresh. These are NOT fresh and are never done:
- re-saving an old pin to another board,
- the same design with a new title, description or keywords,
- the same design with small tweaks (one word changed, a moved headline, only the colours swapped).
A design doesn't have to be 100% new: the same layout with new words (and ideally new colours) is mostly different and counts.
The engine enforces it (`engine/fresh.py`, every build):
- every new design is compared with every pin already published (`history/pins.json`) and with the rest of the week; a near-copy fails (one word changed, or only the colours swapped); a design that is mostly different passes, including the same layout with new words;
- a title or description used on any earlier pin fails;
- each pin has its own `when` date, and each product link gets at most 3 pins in any 7 days and never on back-to-back days (`max_pins_per_link_per_week`, `same_link_gap_days` in config), across weeks;
- `publish.py` adds each published pin to the history, so next week is checked against it.
Product pages solve one problem, so people save about one pin from each; too many pins to one link can look like spam. To reach 3 pins a day we need about 7 links (new free products, the store page, Medium articles, the Automation Guide).

## 3. Write the week (`weeks/<date>.json`)
Copy the shape of an earlier week. For each pin:
- `design`: one of the 7 styles (`bold`, `hook`, `pack`, `editorial`, `myth` = myth vs fact, `steps` = 3 numbered steps, `ba` = before/after), a fresh colour/layout every pin, no two neighbours alike.
- Glance test: a stranger scrolling past must understand the problem and the fix in one look. No vague or clever-only phrases.
- Problem AND solution on the design and in the title. Title, description, design and link all tell the same story.
- `title`: main keyword + problem inside the first ~40 characters (what shows in the feed), ending on a whole word.
- `description`: first sentence states problem + solution in 50 characters or less (what shows before "... more"); the rest can be longer and uses the other keywords naturally.
- `link`: the product page that delivers what the pin promises (must be in `config.json` `allowed_links`).
- `board`: a board name from `config.json` `boards`. `alt`: describe the design in a sentence.
- `when`: date and time it posts (`2026-12-08 19:40`, Toronto time). Vary the times; per link at most 3 a week, never on back-to-back days.
- Threads posts: short, problem first, soft; never "in my bio"; no Pinterest-account mentions.
- Standing rules: no Etsy, no "free tools only", no time or income claims, no repeated wording, say "design" not "picture".

## 4. Build and review
```
pip install -r requirements.txt   # once per session; needs Chrome/Chromium
python engine/build.py weeks/<date>.json
```
- Draws every pin, measures it (fonts loaded, text sizes, text centred inside shapes, @handle clear of shapes, contrast),
  checks every title/description/Threads post, and writes `out/<date>/review.html`.
- Fix every FAIL. Look at every WARN with John. Open the review page in John's side panel after every change.

## 5. Approve, publish, schedule
- John approves -> set `"approved": true`.
- `python engine/publish.py weeks/<date>.json` puts the approved images on the `images` branch (permanent links) and prints the post list.
- Create each post in Buffer (Buffer connector): Pinterest posts are scheduled for their `when` (`customScheduled`, `dueAt` from the plan) and get the image + alt text, title, description as text, link and board; Threads posts get the text.
- Read each post back (`get_post`) to confirm the image, board, link and time; save each `buffer_id` and time into the week file; commit and push.

## Every day (automatic)
- Buffer posts each pin at its set time and Threads posts from the queue.
- `Morning check` (GitHub Actions) confirms every pin image and product link still loads; phone alert (ntfy) if not.


## HARD RULE (Dec 13, 2026): every design is 100% new
No pin may look like, or reuse the layout or wording of, any design ever made: posted, scheduled, replaced or only
shown as a sample. `engine/unique.py` checks every new pin against `history/designs.json` (the register of every
design) and fails the build on any of these:
- a layout (style) that has been used before: each layout in `engine/layouts2.py` is used once, ever
- a look too close to any earlier design (image fingerprint), or the same background colour
- any 3-word phrase from an earlier design, or several of the same words (product names like "keywords",
  "worksheet", "Canva" are allowed, since every pin has to name what it's about)
There is no override. A design that fails is scrapped and redrawn. New batches need brand-new layouts.

## HARD RULE: every pin is one consistent post (Dec 13, 2026)
The design, title, description, alt text and product page are one unit. If any piece fails, the whole pin fails
and can't be published. `engine/consistency.py` runs on every build (publish.py refuses any build with a fail):
- main keyword in the part of the title seen in the feed AND in the description's first sentence (under 50 characters)
- the description, the title or pin, and the alt text all name the same product (from products.json)
- the pin headline is about that product's topic
- the pin shows that product's own images, never another product's
- 'free' only on free products; no off-topic examples; 'keywords' not 'words'; no 'in my bio'
- formula: about 220-character description, 20 words max on the pin, positive result-led headline

## Titles (Dec 15, 2026)
- Start with the pin's main keyword, then say plainly what the pin offers. One clear line, 40 to 65 characters.
- No punctuation in titles: no commas, pipes, colons, brackets, plus signs, question marks or hyphens.
- Never write "clear not clever" style contrast lines (in titles, descriptions or on the image). Say it plainly.
- checks.py fails any title or pin that breaks these.

## Descriptions and wording (Dec 15, 2026)
- Every description starts with the pin's main keyword, then reads like a person talking: varied openings, no em dashes, no "X, not Y" lines, no stock phrases ("walks you through", "takes the guessing out", "unlock", "game changer"), no forced lists of three.
- Cheat sheet fill-in headlines are "hooks", never "patterns". Checklist pins say "Free Setup Checklist", never "5-section".
- checks.py fails any pin that breaks these. Nothing is scheduled until build.py shows 0 fails and the triple check (auto, read, match) is recorded.

## Hooks (Dec 15, 2026)
Every new pin names its hook shape in `design.hook`. The 8 shapes (engine/hooks.py has examples):
1. `situation` - call out the reader's exact situation ("Pins Getting Views but No Clicks?")
2. `without` - the result without the hard part ("Pin Designs Without Hiring a Designer")
3. `mistake` - warn about a mistake they're making ("Don't Pin Until You Check This")
4. `hidden` - the thing most people skip ("The Keyword Check Most Sellers Skip")
5. `diagnosis` - why the problem happens ("Why Your Pins Get Zero Clicks")
6. `stop_start` - swap a habit ("Stop Guessing Keywords. Start Tracking Them.")
7. `number` - a specific number ("25 Pin Templates Built for Phones")
8. `save` - something worth copying ("Copy This Pinterest Setup Checklist")

Rules the engine enforces (pins due from Jan 17, 2027 on):
- No two pins in a row use the same shape. A batch uses at least 6 of the 8, and no shape on more than a quarter of the pins.
- Never: reply bait ("comment X"), hot takes, news, "99%", "goes viral", money or time claims, personal or insider hooks.
- Never any swear word anywhere on a pin, spelled out or hidden with symbols, numbers or spaces (f*ck, sh!t, f u c k...). This applies to every pin now.
- The hook still has to be 6 words or fewer with no commas, and the image has to show the payoff.

## Every pin, day or night (Dec 15, 2026)
- A pin counts as posted only once its time has passed in Toronto time. Every rule applies to every pin that hasn't posted yet, whatever hour it goes out.
- Pins within 12 hours of each other count as the same day, even across midnight (an 11 pm pin and a 7 am pin are neighbours).
- timeline.py lines up every approved batch by real time, so pins from different batches that post next to each other are compared too (layout, background colour, look, product link, hook shape).
- The GitHub check runs twice a day (about 7 AM and 6 PM) and re-runs every text rule on every pin due in the next 36 hours, plus the image and link checks. Anything broken goes to your phone.
