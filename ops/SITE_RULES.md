# Thatch & Trail page rules (17 Dec 2026)

## PAGE RULES (17 Dec 2026, Rory: "massively improve the 5 websites so they look much more appealing and have much more data which is unique and SEO friendly")
Every agent that changes this site follows these. They override any older instruction about creating pages.
1. Never create thin pages: no town pages, no "near <town>" pages, no page per event or open day. Events and open days go only into the data file; the build turns them into one calendar page.
2. No placeholder text anywhere ("we're checking", "to follow", "still confirming", "not stated", "TBC", "ask the venue" as an answer). If a fact is unknown, leave the field out.
3. No FAQ structured data (Google retired FAQ rich results in 2026). Plain questions with real answers on the page are fine.
4. No stock photos standing in for a real place, and no snow, lights or other seasonal decoration code. Real photos only with the owner's permission and a credit line.
5. Facts only from the business itself, its official register, or named official statistics with the date. Never invent or estimate a figure.
6. Don't hand-edit generated pages: change the data file or the build script, run the build, check two pages, then push once.
7. tools/refine.py runs after tools/build_guides.py on every deploy. It removes FAQ markup and "still confirming" answers, keeps single event pages out of Google's index (/near/ pages must stay IN the index and sitemap), and builds the comparison table on every region hub from each estate's At-a-glance facts. Fill At-a-glance rows only with what the estate told us or publishes.
8. Don't create new /near/<town> pages or new county "near" pages. Events still go into data/events.json for the calendars; single event pages are noindex automatically. (Existing /near/ pages stay indexed.)

## Which-vineyard guides and the finder (22 Dec 2026)
guide/which-{sussex,kent,hampshire,surrey,south-west}-vineyard and guide/find-a-vineyard are built by _build/build_v58_which.py and build_v59_which_counties.py from the estate pages. After adding an estate or changing its At a glance facts, run build_v59 (it fails loudly if a Kent, Hampshire, Surrey or South West estate has no one-line pick), then check_site.py.

## Pictures on every page (25 Dec 2026, Rory: "make the graphics for all the other sites much better and SEO friendly")
tools/pictures.py runs last on every deploy. It puts the map on each page, gives the page its own share picture and lists the pictures in the sitemap. A new page gets a safe picture on its own.
- After adding a vineyard or farm, or changing which vineyards a page lists, redraw its maps: `pip install --break-system-packages pillow numpy opencv-python-headless cairocffi pyproj`, then `python3 tools/maps.py`. It only redraws pages whose list has changed. Commit site/img/maps, site/img/share and data/pictures.json with the page.
- A photo beats a map. When an estate sends a photo it has the right to share, add it the usual way with a credit and it becomes the share picture by itself.
- Never use AI-made pictures of a place, and never put a pin on a home address.
- Keep the credit "Contains OS data © Crown copyright and database right". It is a condition of using the maps.
- Event and calendar pages use the area map, because their lists change every week.

## Guides (31 Dec 2026)
The plan and the queue are in ops/ARTICLES.md. National guides are built by _build/build_v61_articles.py from data/tour_prices_all.json, data/winegb_2026.json and the lists in the script.
Rebuild order after any change: build_v65_five, v62, v61, v59, v63, v64, then the netlify.toml command, tools/maps.py, tools/pictures.py and tools/check_site.py. New guides go in GUIDES in tools/refine.py, which lists them on every vineyard page they mention.
The Sussex diary, the homepage strip and the seasonal calendars rebuild themselves from data/events.json. Homepage and Sussex pictures are vineyards' own photos with a credit; keep it that way.

## Tour prices on cards (1 January 2027)
The town pages and /guide/dog-friendly-vineyards show a price and opening days on each card, from data/card_facts.json. Netlify runs _build/build_v71_card_prices.py on every push. Change that file only after reading the vineyard's own page, and change `checked` with it.
