# Thatch & Trail: the article plan (31 December 2026)

Rory, 31 Dec 2026: "how do we go down the article route for all the sites? Like, think massively now." A rival, Vinebound, went from 126 visits a
month (Dec 2025) to 3,404 (Nov 2026), and about 70% of them land on two articles: a list of English red wines, and one named vineyard restaurant.
So: publish many different, properly researched answers, see which ones Google picks, and build on those.
Its sitemap, read on 31 December: 119 pages by county and type ("dog friendly in Kent") and 28 written articles. Both winners are among the 28, so one written
article in 14 took off and none of the county pages did. Write proper articles. Never make sets of near-identical county pages.

## Published on 31 December 2026 (built by _build/build_v61_articles.py, facts read that day)
how-much-is-a-vineyard-tour, vineyards-in-winter (rebuilt), vineyard-restaurants-uk, kent-vineyards-with-restaurants, vineyard-stays-uk,
self-guided-vineyard-walks, child-friendly-vineyards, best-english-sparkling-wine, best-english-red-wine, best-english-rose-wine, best-english-white-wine,
and /guide/ (every guide in one place). New vineyard pages: Wyken, Flint, Llanerch, Three Choirs, Halfpenny Green.

Later the same day (built by _build/build_v66_restaurants.py, one named restaurant each, every price from its own menu): the-swan-chapel-down, chalk-restaurant-wiston,
the-leaping-hare-wyken. christmas-at-the-vineyard was rebuilt so it lasts (when each 2026 event ran). Re-read the restaurants' menus each quarter: they change with the season.

And in the evening: best-english-bacchus and best-english-pinot-noir (built by _build/build_v69_grapes.py), llanerch-sunday-lunch (in build_v66_restaurants.py), and a new title on
192 pages (_build/build_v70_titles.py). Bottle prices are in data/bottle_prices.json with the shop they came from. Re-read them in March, June, September and December: vintages change.

## Published on 1 January 2027 (Rory read both first)
english-sparkling-wine-30-or-less (new: 14 bottles, £16 to £30) and the top of best-english-red-wine (ten reds to buy now, above the full list of 37). Built by _build/build_v72_jolly.py from data/jolly/.
This is the style he wants from now on: bright, in the site's own colours, chatty, with an exclamation mark here and there, a joke or two, and everything in price order. Every joke has to be true. Re-read the prices in March.
Only articles likely to win, about two a week across all five sites. He reads each one before it goes up. No lists of our favourite vineyards: it upsets the ones left out. By medal, by price or by region is fine.

## Why the titles changed
Search Console, 30 November to 30 December 2026: the site was shown 23,748 times and clicked 99 times. The pages about one named vineyard or farm sit at places 7 to 12, and 163 of them had the
same title ("Tours, Tastings & Visitor Guide" or "visiting guide"). Now the title says what's there: "Camel Valley Vineyard, Bodmin: £20 Tours & Opening Times". 15 descriptions that stopped in the
middle of a sentence were rewritten. Compare the clicks on those pages on 1 February 2027. After changing a price in data/tour_prices_all.json, run build_v70_titles.py again so the title matches.

## Next, in this order (two a week)
| # | Article | Why (what people type) | Read |
|---|---|---|---|
| 1 | English wine you can buy in a shop near you | "english red wine waitrose", "english bacchus wine aldi" | Morrisons, Laithwaites and The Wine Society load. Waitrose, Aldi, M&S, Tesco, Sainsbury's, Asda and Majestic turn our reader away, so ask Rory for photos of the shelf or leave them out |
| 2 | Mother's Day at vineyards, 7 March (live by 1 February) | seasonal | events + each vineyard |
| 3 | Vineyard afternoon tea in Kent, Sussex and Essex | "vineyard afternoon tea kent" | each vineyard |
| 4 | The best English Chardonnay, by medal | the same format as Bacchus and Pinot Noir. Wait and see if those two get clicks first | WineGB 2026 results + each winery |
| 5 | Easter at vineyards, 28 March (live by 20 February) | seasonal | events |
| 6 | Vineyard restaurants in the Michelin Guide | "michelin vineyard restaurants" | guide.michelin.com + each restaurant |
| 7 | Vineyard stays with a hot tub | "vineyard stays uk with hot tub" | each vineyard |
| 8 | Vineyards near London by train | "vineyards near london by train" | timetable + each vineyard |
| 9 | Vineyards in Cornwall: which to visit | "best vineyards in cornwall" | each vineyard |
| 10 | The best English blanc de blancs, by medal | the same format | WineGB 2026 results + each winery |
| 11 | Vineyard hen do: private tours and prices | "vineyard hen party uk" | each vineyard's group page |
| 13 | English Wine Week 2027 (June) | seasonal | winegb.co.uk + each vineyard |
Not possible for now: Tillingham ("tillingham restaurant sunday menu"). Its website asks visitors to prove they're human, so our reader can't open the menu. Rory could ask them for it.
Vineyards to add next (people search for them by name, or they win medals): Winbirri, Tuffon Hall, Hencote, Renishaw Hall, Ryedale, Blackbook (London), Fenny Castle, Vale Vineyard, Montgomery, Parva Farm.

## What a page has to have (set on 31 December 2026)
We read the pages that come up first for five searches: English Bacchus, dog day care prices, Christmas wedding venues in Sussex, smoke control areas and heat pump tariffs.
They run from 285 words to 2,742, so length isn't what puts them there. The shortest one is a government page that gives its answer in the first 58 words.
What beats them is what they leave out: prices that are missing, years old or behind a paywall, sets of city pages that all say the same thing, and tariff pages with three different dates on them.
1. The answer, with a number in it, in the first two sentences.
2. A table of facts we read ourselves that day. Each row links to where it came from, and the page says the date.
3. One thing nobody else has: a price compared across the whole register, a sum worked out for two people, a mistake on the official page, a closure date.
4. Help choosing. "Under £20", "with a dog", "for a big family". Say which one we'd pick and why.
5. Real names and real numbers, and what we couldn't find out.
6. A title that says exactly what's on the page, with the number or the place in it. Up to 62 characters, and no two pages the same.
7. A description in whole sentences, 110 to 160 characters. It should answer the question too.
8. Links to it from three pages that already get seen, and a line in this file.
9. A date to read the sources again.
Leave it out if we can't meet number 2 or number 3. A page that only says what the others say won't be clicked.

## How to write one
1. Read at least ten first-hand sources that day (the vineyards' own sites). Put every price, day and date in a file in data/ with the date you read it.
2. Answer the question in the first two sentences. Then picks by the kind of day someone wants, then the full list or table, then two or three real questions.
3. Say something only we can say: a price compared across 80 vineyards, a closure date, a medal matched to a cellar door.
4. Build it with guide() in _build/build_v61_articles.py (same look, map, links, structured data). Titles up to 62 characters, descriptions 110 to 160.
5. Add it to GUIDES in tools/refine.py (that puts it on every vineyard page it mentions), to _build/build_v63_hub.py and to home_guides() in tools/build_guides.py. Then choose its photograph in data/look.json ("Photographs, paper" in SITE_RULES.md).
6. No long dashes, no filler, no "nestled". Never invent or guess. Leave out what you can't find.
7. One push a day at most. Netlify charges for each one.

## Checking what works (first Monday of the month)
Search Console, 28 days, by page. In the top 10: add a section and link to it from three more pages. Between 11 and 30: answer the searches it's shown for, in their words.
Nothing after 60 days: fold it into a stronger page and redirect. When one takes off, write its sisters the same week.

## Keeping facts right
Prices are in data/tour_prices_all.json with one "checked" date. Re-read them in March (new season) and September. January closures sit in data-until boxes and vanish by themselves.
/guide/vineyards-in-winter needs rebuilding each November, and its January dates come off on 1 February.

## Every 31 December: turn the year over
Look for "this year", "next year", "next season" and "next summer" in the visible text and name the year instead. On 31 December 2026 there were 70 of them
(_build/build_v68_new_year.py). Write the year in the first place: "in 2027", never "next year". Dates that end with December go in data-until boxes.
