# Thatch & Trail page rules (17 Dec 2026)

## PAGE RULES (17 Dec 2026, Rory: "massively improve the 5 websites so they look much more appealing and have much more data which is unique and SEO friendly")
Every agent that changes this site follows these. They override any older instruction about creating pages.
1. Never create thin pages: no town pages, no "near <town>" pages, no page per event or open day. Events and open days go only into the data file; the build turns them into one calendar page.
2. No placeholder text anywhere ("we're checking", "to follow", "still confirming", "not stated", "TBC", "ask the venue" as an answer). If a fact is unknown, leave the field out.
3. No FAQ structured data (Google retired FAQ rich results in 2026). Plain questions with real answers on the page are fine.
4. No stock photos standing in for a real place, and no snow, lights or other seasonal decoration code. Real photos only with the owner's permission and a credit line.
5. Facts only from the business itself, its official register, or named official statistics with the date. Never invent or estimate a figure.
6. Don't hand-edit generated pages: change the data file or the build script, run the build, check two pages, then push. Publishing costs credits, so each site goes live about once a week (Rory, 1 January 2027: "I want to stop publishing so much"). Commit and push as often as you need to: nothing goes live unless the newest commit's message has [publish] in it. Put [publish] at the end of the first line only if one of these is true: the last published commit is seven or more days old (`git log origin/main -1 --grep="\[publish\]" --format=%cd`, and if there isn't one yet count from 1 January 2027); Rory asked for it today; or the live site says something wrong about a real business, or somebody has asked to be taken off. One [publish] push carries everything that's waiting, so check the whole site builds first. If it isn't your turn to publish, leave it out, don't wait for the live site to change, and say "waiting for the weekly publish" in your report. That isn't a fault, so never push again to force it. This wins over anything else that says to push once or to look at the live page afterwards.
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

## Photographs, paper, the articles page and the newsletter (1 Jan 2027, Rory: "actual pictures, rather than AI drawings... a bit more human... textures... an articles area... newsletter")
tools/look.py runs on every deploy, after pictures.py, and reads data/look.json. It puts the photographs, the paper and the newsletter on the pages. The repo keeps the plain pages, so don't commit its output. Nothing it does needs running by hand.
- A new article: add it to site/guide/index.html as before. It then shows on the Articles page with a photograph by itself. To choose the photograph, add the article's address under articles, photos in data/look.json.
- The estates' own photographs come first, credited as each asked, and only on a guide that talks about that estate. The homepage uses nothing else. A few guides use glasses and tables from Unsplash, free licence only, never Unsplash+, never AI-made and never a place.
- Copy the photographer's name and the photograph's page address exactly from Unsplash. If you can't open the page to copy them, don't use it. Describe only what's in the picture.
- Words never go straight on a photograph. They go on the paper note, so any photograph works.
- Drawings stay only where they teach something (a chart, a labelled diagram, a map). Never as the main picture on a page.
- Sign-ups go to the Netlify form called subscribe, as before, and the homepage now has it too. Nothing sends by itself, and nobody emails the list unless Rory asks.
- tools/look.py and the first half of tools/look.css are the same on all five sites. This site's own colours and material (bordeaux linen) are at the end of look.css. If you change the shared part here, change it on the other four.

## Titles on Google (2 January 2027)
Better titles and descriptions go in tools/seo_overrides.json, and tools/apply_seo.py puts them on the pages (python3 tools/check_site.py runs it). Curlew adds them on Mondays from what people typed into Google, with the search in "why". If you change what a page is about, look for it in that file and put its title right too. They go live with the weekly publish.
