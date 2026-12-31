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
the-leaping-hare-wyken. christmas-at-the-vineyard was rebuilt so it lasts (when each 2026 event ran). Re-read the three restaurants' menus each quarter: they change with the season.

## Next, in this order (two a week)
| # | Article | Why (what people type) | Read |
|---|---|---|---|
| 1 | The best English Bacchus, by medal | "best english bacchus", "english bacchus wine aldi" | WineGB 2026 results + each winery |
| 2 | English wine in Waitrose, M&S, Aldi and Tesco | "english red wine waitrose", "english bacchus wine aldi" | each shop's own range page, with the date |
| 3 | The best English Pinot Noir, by medal | Vinebound's biggest page is the red wine list, so this is its sister | WineGB 2026 results + each winery |
| 4 | Tillingham: Sunday menu, rooms, dress code | "tillingham restaurant sunday menu" | its own pages |
| 5 | Mother's Day at vineyards, 7 March (live by 1 February) | seasonal | events + each vineyard |
| 6 | Vineyard afternoon tea in Kent, Sussex and Essex | "vineyard afternoon tea kent" | each vineyard |
| 7 | Roots at Llanerch: Sunday lunch menu and prices | "llanerch vineyard sunday lunch menu" | llanerch.co.uk |
| 8 | The best English Chardonnay, by medal | the same format | WineGB 2026 results + each winery |
| 9 | Easter at vineyards, 28 March (live by 20 February) | seasonal | events |
| 10 | Vineyard restaurants in the Michelin Guide | "michelin vineyard restaurants" | guide.michelin.com + each restaurant |
| 11 | Vineyard stays with a hot tub | "vineyard stays uk with hot tub" | each vineyard |
| 12 | Vineyards near London by train | "vineyards near london by train" | timetable + each vineyard |
| 13 | Vineyards in Cornwall: which to visit | "best vineyards in cornwall" | each vineyard |
| 14 | The best English blanc de blancs, by medal | the same format | WineGB 2026 results + each winery |
| 15 | Vineyard hen do: private tours and prices | "vineyard hen party uk" | each vineyard's group page |
| 16 | English sparkling wine under £30 | "english sparkling wine offers", "best value" | shops' own pages, with the date |
| 17 | English Wine Week 2027 (June) | seasonal | winegb.co.uk + each vineyard |
Vineyards to add next (people search for them by name, or they win medals): Winbirri, Tuffon Hall, Hencote, Renishaw Hall, Ryedale, Blackbook (London), Fenny Castle, Vale Vineyard, Montgomery, Parva Farm.

## How to write one
1. Read at least ten first-hand sources that day (the vineyards' own sites). Put every price, day and date in a file in data/ with the date you read it.
2. Answer the question in the first two sentences. Then picks by the kind of day someone wants, then the full list or table, then two or three real questions.
3. Say something only we can say: a price compared across 80 vineyards, a closure date, a medal matched to a cellar door.
4. Build it with guide() in _build/build_v61_articles.py (same look, map, links, structured data). Titles up to 62 characters, descriptions 110 to 160.
5. Add it to GUIDES in tools/refine.py (that puts it on every vineyard page it mentions), to _build/build_v63_hub.py and to home_guides() in tools/build_guides.py.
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
