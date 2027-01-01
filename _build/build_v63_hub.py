"""v63, 31 Dec 2026: /guide/ (every guide in one place), "Guides" in the menu, and links to the eight new guides from the region pages,
the footer, the sitemap and llms.txt. Safe to run again. The homepage list and the live llms.txt section are in tools/build_guides.py."""
import re, os, html, json, glob
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'; BASE = 'https://thatchandtrail.com'
rd = lambda p: open(f'{SITE}/{p}', encoding='utf-8').read()
def wr(p, s): open(f'{SITE}/{p}', 'w', encoding='utf-8').write(s)
E = lambda s: html.escape(s, quote=False); DAY, ISO = '31 December 2026', '2026-12-31'
NT = sum(v.get('tour', True) for v in json.load(open(ROOT + '/data/tour_prices_all.json', encoding='utf-8'))['tours'].values()); NV = len(glob.glob(SITE + '/v/*.html'))
G = [('Plan a visit', [
   ('how-much-is-a-vineyard-tour', 'What a vineyard tour costs', f'{NT} vineyards compared, from £12.50 to £95.'), ('vineyards-in-winter', 'Vineyards open in winter', 'Who’s open in January, who’s shut and until when.'),
   ('self-guided-vineyard-walks', 'Vineyard walks without a tour', 'Free ones, the paid ones, and where you can’t wander.'), ('vineyards-by-train', 'Vineyards by train', 'Grouped by station, with the walk or the taxi.'),
   ('child-friendly-vineyards', 'Child-friendly vineyards', 'Where children can join the tour, and where they can’t.'), ('dog-friendly-vineyards', 'Dog-friendly vineyards', 'What each vineyard told us about dogs.'),
   ('vineyard-tours', 'Vineyard tours and tastings', 'How a tour works, and the best ones to start with.'), ('find-a-vineyard', 'Find a vineyard', f'Search all {NV} by place, lunch, rooms or tours.')]),
 ('Lunch and staying over', [
   ('vineyard-restaurants-uk', 'Vineyard restaurants in the UK', 'From a Michelin star to £29.50 roasts, by region.'),    ('kent-vineyards-with-restaurants', 'Kent vineyards with restaurants', 'Six for lunch and eight for a platter.'), ('vineyards-with-restaurants', 'Sussex vineyards with restaurants', 'Thirteen, from pizza to a tasting menu.'),
   ('vineyard-stays-uk', 'Vineyard stays in England and Wales', 'Hotels, cottages, lodges, huts and a campsite.'), ('vineyards-with-accommodation', 'Sussex vineyard stays', 'Compared by size, price and what’s nearby.'), ('the-swan-chapel-down', 'The Swan at Chapel Down, Kent', 'Set lunch from £28, the full menu, hours and the 36 stairs.'), ('chalk-restaurant-wiston', 'Chalk at Wiston, West Sussex', 'What lunch and the six-course dinner cost, and how to book.'), ('the-leaping-hare-wyken', 'The Leaping Hare at Wyken, Suffolk', 'Every opening time, what the menus cost, and market day.'), ('llanerch-sunday-lunch', 'Sunday lunch at Llanerch', 'Three courses for £40 in the Vale of Glamorgan, and what’s on the menu.'), ('vineyard-wedding-venues', 'Vineyard wedding venues', 'Spaces, guest numbers and rooms.')]),
 ('English wine', [
   ('english-sparkling-wine-30-or-less', 'English fizz for £30 or less', '14 bottles from £16, with a gold medal winner at £30.'), ('best-english-sparkling-wine', 'Best English sparkling wine', 'All 41 gold medals from 2026, and where to taste them.'), ('best-english-red-wine', 'Best English red wine', 'Ten to buy now, from £18.99, and all 37 medal winners.'), ('best-english-rose-wine', 'Best English rosé', 'All 37 still medals and nine sparkling golds.'), ('best-english-white-wine', 'Best English white wine', 'The 15 golds, and which to buy.'), ('best-english-bacchus', 'Best English Bacchus', '28 medal winners, with prices from £16.'), ('best-english-pinot-noir', 'Best English Pinot Noir', '25 medal winners, with prices from £19.99.'), ('english-vineyards-in-numbers', 'English vineyards in numbers', 'Counts by county, free to download.')]),
 ('Which vineyard should you visit?', [
   ('which-sussex-vineyard', 'In Sussex', 'Picks for lunch, a first tour, dogs and no car.'), ('which-kent-vineyard', 'In Kent', 'All 23 compared side by side.'), ('which-hampshire-vineyard', 'In Hampshire', 'Ten, from drop-in to private tour.'), ('which-surrey-vineyard', 'In Surrey', 'Close to London and easy by train.'), ('which-south-west-vineyard', 'In the South West', 'Cornwall, Devon, Dorset, Somerset and Wiltshire.')]),
 ('What’s on', [('whats-on', 'Everything on at vineyards', 'Tastings, dinners, markets and music, soonest first.'), ('vineyard-events-this-weekend', 'This weekend', 'Friday to Sunday.'), ('christmas-at-the-vineyard', 'Christmas at the vineyard', 'When the 2026 markets ran, and presents for 2027.')])]
n = sum(len(L) for _, L in G)
for _, L in G:
    for s, _, _ in L: assert os.path.exists(f'{SITE}/guide/{s}.html'), s

# ---------- the page
h = rd('guide/how-much-is-a-vineyard-tour.html'); a, b = h.find('<main'), h.find('</main>'); head, foot = h[:a], h[b:]; url = BASE + '/guide/'
t, d = 'Vineyard Guides: Tours, Walks, Lunch, Stays &amp; English Wine', f'{n} guides to English and Welsh vineyards: what tours cost, who’s open in winter, walks, lunch, places to stay, children, dogs and the best wines of 2026.'
assert len(html.unescape(t)) <= 62 and 110 <= len(d) <= 160, (len(t), len(d))
head = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', head, count=1, flags=re.S)
for k in ('name="description"', 'property="og:description"'): head = re.sub(r'<meta content="[^"]*" ' + k + '/>', lambda m: f'<meta content="{html.escape(d)}" {k}/>', head)
head = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{t}" property="og:title"/>', head); head = re.sub(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{url}" rel="canonical"/>', head); head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url}" property="og:url"/>', head)
head = re.sub(r'<!--pichead-->.*?<!--/pichead-->', '', head, flags=re.S); head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', head, flags=re.S)
ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Vineyard guides", "url": url, "description": d, "dateModified": ISO, "publisher": {"@id": BASE + "/#org"}, "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x[1], "url": f"{BASE}/guide/{x[0]}"} for i, x in enumerate(x for _, L in G for x in L)]}},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Vineyards", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": url}]}]
head = head.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n</head>', 1)
body = ''.join(f'<h2>{E(g)}</h2><ul class="wlist">' + ''.join(f'<li><b><a href="/guide/{s}">{E(l)}</a></b> {E(x)}</li>' for s, l, x in L) + '</ul>' for g, L in G)
main = ('<main id="main">\n<div class="wrap">\n<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <span aria-current="page">Guides</span></nav>\n<div class="hubhead">\n<h1>Vineyard articles and guides</h1>\n'
        '<p class="lede">Start with a question. Each guide answers it at the top, then lists the vineyards, with prices, days and hours from their own websites or from what they told us.</p>\n</div>\n<section class="prose wide">\n' + body
        + '\n<p>Want to see the map instead? Here are <a href="/">all ' + str(NV) + ' vineyards</a>, <a href="/regions/">by region</a> and <a href="/near/">by town</a>. There are <a href="/farms/">farm shops and pick-your-own</a> too.</p>\n</section>\n</div>\n')
foot = re.sub(r'<!--ev:start-->.*?<!--ev:end-->', '', foot, flags=re.S)
wr('guide/index.html', head + main + foot)

# ---------- menu and footer on every page
m = 0
FN = '<li><a href="/guide/">All guides</a></li><li><a href="/guide/how-much-is-a-vineyard-tour">What a vineyard tour costs</a></li><li><a href="/guide/vineyard-stays-uk">Vineyard stays</a></li><li><a href="/guide/vineyard-restaurants-uk">Vineyard restaurants</a></li><li><a href="/guide/best-english-sparkling-wine">Best English sparkling wine</a></li>'
for f in glob.glob(SITE + '/**/*.html', recursive=True):
    s0 = s = open(f, encoding='utf-8').read()
    nav = re.search(r'<nav aria-label="Primary">.*?</nav>', s, re.S)
    if nav and 'href="/guide/">Guides' not in nav.group(0):
        s = s.replace(nav.group(0), nav.group(0).replace('<a href="/about">About</a>', '<a href="/guide/">Guides</a><a href="/about">About</a>', 1), 1)
    s = re.sub(r'(<p class="fh">Guides</p><ul>)<li><a href="/guide/">All guides</a></li>.*?Best English sparkling wine</a></li>', lambda m: m.group(1) + FN, s, count=1, flags=re.S)
    if '<li><a href="/guide/">All guides</a></li>' not in s: s = s.replace('<p class="fh">Guides</p><ul>', '<p class="fh">Guides</p><ul>' + FN, 1)
    if s != s0: open(f, 'w', encoding='utf-8').write(s); m += 1
print('pages with the new menu and footer', m)

# ---------- region pages point at the guides that help there
C, W, S, K, ST, SP, RD, KR, R, WH = [('/guide/' + a, b) for a, b in (('how-much-is-a-vineyard-tour', 'What a tour costs'), ('vineyards-in-winter', 'Open this winter'), ('self-guided-vineyard-walks', 'Walks without a tour'), ('child-friendly-vineyards', 'With children'), ('vineyard-stays-uk', 'Vineyard stays'), ('best-english-sparkling-wine', 'Best sparkling wine 2026'), ('best-english-red-wine', 'Best red wine 2026'), ('kent-vineyards-with-restaurants', 'Kent vineyards with restaurants'), ('vineyard-restaurants-uk', 'Vineyard restaurants'), ('best-english-white-wine', 'Best white wine 2026'))]
HUB = {'kent': [KR, C, W, S, RD], 'sussex': [C, W, S, K, SP], 'east-sussex': [C, W, S, K], 'west-sussex': [C, W, S, K], 'surrey': [C, W, R, S, K], 'hampshire': [C, W, R, ST, SP], 'thames': [C, W, R, K, WH], 'east': [C, W, R, ST, RD], 'southwest': [C, W, R, ST, SP], 'devon': [C, W, R, ST], 'west': [C, W, R, ST, S], 'wales': [C, W, R, ST, K], 'midlands': [C, W, R, ST, WH], 'north': [C, W, ST, WH], 'channel-islands': [C, K]}
for k, L in HUB.items():
    q = f'{k}/index.html'
    if not os.path.exists(f'{SITE}/{q}'): print('no hub', k); continue
    s = re.sub(r'\s*<!--g63:start-->.*?<!--g63:end-->', '', rd(q), flags=re.S)
    mm = re.search(r'<p class="lede">.*?</p>(?:\s*<p class="wgo">.*?</p>)?', s, re.S); go = '<p class="wgo">' + ' '.join(f'<a href="{u}">{E(x)}</a>' for u, x in L) + '</p>'
    if not mm: mm = re.search(r'<section[^>]*class="warm-hero".*?</section>', s, re.S); assert mm, k; go = f'<div class="wrap" style="padding-top:22px">{go}</div>'  # Sussex opens on a picture
    wr(q, s[:mm.end()] + f'\n<!--g63:start-->{go}<!--g63:end-->' + s[mm.end():])

# ---------- sitemap and llms.txt
sm = rd('sitemap.xml')
for s in [''] + [x[0] for _, L in G for x in L]:
    loc = f'<loc>{BASE}/guide/{s}</loc>'
    if loc not in sm: sm = sm.replace('</urlset>', f'<url>{loc}<lastmod>{ISO}</lastmod></url>\n</urlset>')
    elif s in ('vineyards-in-winter', 'vineyard-wedding-venues'): sm = re.sub(re.escape(loc) + r'<lastmod>[^<]*</lastmod>', f'{loc}<lastmod>{ISO}</lastmod>', sm)
wr('sitemap.xml', sm)
ll = rd('llms.txt'); ll = re.sub(r'\n## Guides\n.*?(?=\n## |\Z)', '', ll, flags=re.S); i = ll.index('\n## Regions')
ll = ll[:i] + '\n## Guides\n' + '\n'.join(f'- [{l}]({BASE}/guide/{s}): {x}' for g, L in G[:4] for s, l, x in L) + '\n' + ll[i:]; wr('llms.txt', ll)
print('guides listed', n)
