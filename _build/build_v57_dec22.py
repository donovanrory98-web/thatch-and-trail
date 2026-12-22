# v57 (22 Dec 2026): "Vineyards near Tenterden" page (promised to Tenterden Town Council, 19 Dec); The Longdown Farm Shop page
# (from the farm's own pages, as the farm's marketing manager asked on 15 Dec); clean up card distances that had leaked
# between pages ("Woodchurch · 18 miles · 7 miles" on /near/ pages, stray "· 11 miles" on region hubs).
import os, re, json, html, glob
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
BASE = 'https://thatchandtrail.com'
TODAY = '2026-12-22'

# ---- 1. Card distances: a /near/ page keeps only its own (last) distance; every other page keeps none.
DIST = r' · (?:\d+ miles?|under a mile)'
fixed = 0
for p in glob.glob(SITE + '/**/*.html', recursive=True):
    s = open(p, encoding='utf-8').read(); o = s
    is_near = os.sep + 'near' + os.sep in p and not p.endswith('index.html')
    def fix(m):
        inner = m.group(2)
        ds = re.findall(DIST, inner)
        base = re.sub(DIST, '', inner)
        return m.group(1) + base + (ds[-1] if (is_near and ds) else '') + m.group(3)
    s = re.sub(r'(<div class="ctown">)(.*?)(</div>)', fix, s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); fixed += 1
print('pages with card distances cleaned', fixed)

# ---- 1b. A broken Warehorne card (its body had been swapped for Ham Street Wines' card, so Ham Street showed twice and Warehorne
# vanished) had spread from the guides into the /near/ pages. Put the real card back, from the Kent hub.
kent = open(os.path.join(SITE, 'kent/index.html'), encoding='utf-8').read()
WH = re.search(r'<a class="card"[^>]*href="/v/warehorne-vineyard">.*?</a>', kent, re.S).group(0)
assert 'Warehorne Vineyard' in WH and 'ham-street' not in WH
WH_LL = (51.048, 0.833)
TOWN_LL = {'ashford': (51.1465, 0.8750), 'hastings': (50.8543, 0.5735), 'canterbury': (51.2802, 1.0789), 'tenterden': (51.0693, 0.6866)}
def _mi(a, b, c, d):
    import math
    R = 3958.8; p1, p2 = math.radians(a), math.radians(c); dp = p2 - p1; dl = math.radians(d - b)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))
BROKEN = re.compile(r'<a class="card"[^>]*href="/v/warehorne-vineyard">\s*<div class="ctrail">Kent<a class="card"[^>]*href="/v/ham-street-wines">.*?</a>', re.S)
repaired = 0
for p in glob.glob(SITE + '/**/*.html', recursive=True):
    s = open(p, encoding='utf-8').read()
    if not BROKEN.search(s): continue
    card = WH
    town = os.path.basename(p)[:-5] if os.sep + 'near' + os.sep in p else None
    if town in TOWN_LL:
        d = _mi(*TOWN_LL[town], *WH_LL)
        card = card.replace('<div class="ctown">Warehorne</div>', f'<div class="ctown">Warehorne · {"under a mile" if d < 1 else f"{d:.0f} miles"}</div>')
    s = BROKEN.sub(lambda m: card, s)
    open(p, 'w', encoding='utf-8').write(s); repaired += 1
print('pages with the Warehorne card repaired', repaired)

# ---- 2. Vineyards near Tenterden (reuse the v38 town-page machinery; Tenterden was skipped there only for overlap with Ashford)
src = open(os.path.join(HERE, 'build_v38_near.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v38_near.py')}
exec(src.split('\nfor c in chosen:')[0], g)
EST, CARD, BYS, miles, shell, plain, card_with_distance, rd, wr, chosen = (g[k] for k in (
    'EST', 'CARD', 'BYS', 'miles', 'shell', 'plain', 'card_with_distance', 'rd', 'wr', 'chosen'))
for k in list(CARD):  # cards harvested from /near/ pages carry that page's distance; start clean
    CARD[k] = re.sub(r'(<div class="ctown">)(.*?)(</div>)', lambda m: m.group(1) + re.sub(DIST, '', m.group(2)) + m.group(3), CARD[k])
LA, LO, RAD = 51.0693, 0.6866, 12
near = sorted(((miles(LA, LO, e['lat'], e['lng']), e) for e in EST), key=lambda x: x[0])
near = [(d, e) for d, e in near if d <= RAD and e['s'] in CARD]
n = len(near); ver = [e for _, e in near if e.get('v')]
food = [e for _, e in near if 'data-food="Yes"' in CARD[e['s']]]
d0, e0 = near[0]
print('Tenterden:', [(round(d, 1), e['n']) for d, e in near])
title = f'Vineyards near Tenterden: {n} to visit'
desc = (f'{n} vineyards within {RAD} miles of Tenterden, {len(ver)} confirmed by the estate, from Chapel Down on the edge of town '
        f'to Biddenden, Woodchurch and Gusbourne.')
canon = f'{BASE}/near/tenterden'
mapdata = [dict(BYS[e['s']]) for _, e in near]
cards = ''.join(card_with_distance(e['s'], d) for d, e in near)
others = [c for c in chosen]
others.sort(key=lambda o: miles(LA, LO, o['lat'], o['lng']))
other_links = ' · '.join(f'<a href="/near/{o["slug"]}">{o["name"]}</a>' for o in others[:8])
closest3 = ', '.join(f'{e["n"]} ({max(d, 1):.0f} mile{"" if round(max(d, 1)) == 1 else "s"})' for d, e in near[:3])
faqs = [
    ('How many vineyards are there near Tenterden?', f'{n} vineyards that welcome visitors are within {RAD} miles of Tenterden, and {len(ver)} of them have confirmed their details with Thatch & Trail directly.'),
    ('What is the closest vineyard to Tenterden?', f'{e0["n"]}, at Small Hythe on the edge of the town. The next closest are {", ".join(f"{e["n"]} ({d:.0f} miles)" for d, e in near[1:3])}.'),
    ('Which vineyards near Tenterden serve food?', (f'{len(food)} of them have food on site, including ' + ', '.join(e['n'] for e in food[:4]) + '. Opening days vary through the year, so check each page before you go.') if food else f'None of the vineyards within {RAD} miles list food on site, so plan lunch in town.'),
]
ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': plain(title), 'description': desc, 'url': canon, 'dateModified': TODAY,
       'mainEntity': {'@type': 'ItemList', 'numberOfItems': n, 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': e['n'], 'url': BASE + e['h']} for i, (d, e) in enumerate(near)]}},
      {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Vineyards', 'item': BASE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Vineyards near you', 'item': BASE + '/near/'}, {'@type': 'ListItem', 'position': 3, 'name': 'Near Tenterden', 'item': canon}]}]
fq = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faqs)
body = f'''<main id="main">
<div class="wrap">
<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <a href="/near/">Near you</a> <i>/</i> <span aria-current="page">Tenterden</span></nav>
<div class="hubhead">
<p class="eyebrow">Within {RAD} miles · nearest first</p>
<h1>Vineyards near Tenterden</h1>
<p class="lede">Tenterden sits in the middle of Kent’s Weald wine country, with {n} vineyards you can visit within {RAD} miles, nearest first. {len(ver)} have confirmed their details with us directly (look for the Verified tag); everything else comes from the estate’s own website. The closest are {html.escape(closest3)}.</p>
</div>
<div class="hub-map" id="hub-map" role="region" aria-label="Map of vineyards near Tenterden"><p class="atlas-fallback">The map needs JavaScript. Every vineyard is listed below.</p></div>
<script type="application/json" id="hub-map-data">{json.dumps(mapdata, ensure_ascii=False, separators=(",", ":"))}</script>
<div class="stn"><h2><span class="mono">Nearest first</span> <i>distances are straight-line miles from the centre of Tenterden</i></h2>
<div class="grid">{cards}</div></div>
<section class="prose">
<h2>Three more vineyards near Tenterden</h2>
<p>These three are not in our guide yet, so check their own websites before you go.</p>
<ul>
<li><a href="https://www.heartenoakvineyard.co.uk/" rel="noopener">Heartenoak Vineyard</a>, Heartenoak Road, Hawkhurst, about 8 miles west. A small family-run vineyard and winery; visits are booked by email.</li>
<li><a href="https://www.brissendenvineyard.com/" rel="noopener">Brissenden Vineyard</a>, East Sutton Road, about 9 miles north, with camping and other places to stay on site.</li>
<li><a href="https://www.herberthall.co.uk/" rel="noopener">Herbert Hall</a> at Marden, about 11 miles north west, makes traditional method sparkling wine. The winery is open by appointment, and its bar, Bar HH, opens on 24 April 2027.</li>
</ul>
<h2>Beer and cider in Tenterden</h2>
<p>Tenterden makes more than wine. According to <a href="https://www.visitashfordandtenterden.co.uk/tours-tastings" rel="noopener">Visit Ashford and Tenterden</a>, Hukins Hops in Tenterden runs guided tours of a modern Kentish hop farm, with McCanns brewery on site, and you can try craft ale at The Old Dairy Taproom in the town. Nightingale Cider makes cider locally too.</p>
<h2>Planning a visit</h2>
<p>For events, places to stay and the town’s own visitor information, see <a href="https://www.tenterdentowncouncil.gov.uk/" rel="noopener">Tenterden Town Council</a> and <a href="https://www.visitashfordandtenterden.co.uk/" rel="noopener">Visit Ashford and Tenterden</a>.</p>
<h2>Common questions</h2>
<div class="faq">{fq}</div>
<p>Distances are as the crow flies, so allow for country lanes. Opening times change through the year, especially in winter, so check the estate’s page before you set off. Updated December 2026.</p>
<p><b>Other towns:</b> {other_links} · <a href="/near/">all towns</a></p>
</section>
</div>
</main>
'''
wr('near/tenterden.html', shell(1, title, html.escape(desc, quote=True), canon, ld, body))
print('wrote near/tenterden.html with', n, 'vineyards')

# hub: add Tenterden to /near/
p = 'near/index.html'; s = rd(p)
if '/near/tenterden"' not in s:
    li = f'<li><a href="/near/tenterden">Vineyards near Tenterden</a> <i>{n} within {RAD} miles</i></li>'
    s = s.replace('</ul></section>', li + '</ul></section>', 1)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    hub = json.loads(m.group(1))
    items = hub[0]['mainEntity']['itemListElement']
    items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': 'Vineyards near Tenterden', 'url': canon})
    s = s[:m.start(1)] + json.dumps(hub, ensure_ascii=False) + s[m.end(1):]
    wr(p, s); print('near hub + Tenterden')

# estates within the radius: add Tenterden to their "Also near here" line; Ashford's "Other towns" gets Tenterden
for d, e in near:
    p = f'v/{e["s"]}.html'
    if not os.path.exists(os.path.join(SITE, p)): continue
    s = rd(p)
    if '/near/tenterden"' in s: continue
    link = f'<a href="/near/tenterden">Vineyards near Tenterden</a> ({"under a mile" if d < 1 else f"{d:.0f} miles"})'
    if '<b>Also near here:</b> ' in s:
        s = s.replace('<b>Also near here:</b> ', f'<b>Also near here:</b> {link} · ', 1)
    else:
        i = s.find('</main>'); s = s[:i] + f'<div class="wrap"><p class="nearby-towns"><b>Also near here:</b> {link}</p></div>\n' + s[i:]
    wr(p, s)
p = 'near/ashford.html'; s = rd(p)
if '/near/tenterden"' not in s:
    s = s.replace('<p><b>Other towns:</b> ', '<p><b>Other towns:</b> <a href="/near/tenterden">Tenterden</a> · ', 1); wr(p, s)

# ---- 3. The Longdown Farm Shop (from the farm's own pages; not yet checked by the farm, so every box is "From their website")
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g2 = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g2)
fpage, nearby = g2['fpage'], g2['nearby']
g2['FTPL'] = g2['FTPL'].replace(' data-tt="page"', '')
F = dict(slug='longdown-farm-shop', name='The Longdown Farm Shop', county='Hampshire', town='Ashurst, New Forest', place='New Forest',
         lat=50.8945, lng=-1.5060, site='https://longdownfarm.co.uk/farm-shop/', kind='Farm shop', tags=['Local produce', 'Hampers', 'Free-range eggs', 'New Forest ice cream'],
         photo=None,
         hook='A farm shop at the entrance to Longdown Activity Farm at Ashurst in the New Forest, stocking meat, cheese, eggs and other local produce from Hampshire and the Isle of Wight, open every day.',
         lead='From the farm’s own website, December 2026.',
         boxes=[('S', 'Open every day', 'The shop is <strong>open daily, 10am to 4.30pm</strong>, at the entrance to Longdown Activity Farm.'),
                ('S', 'What it sells', 'Locally reared meat, sausages and game, fresh fruit and vegetables, dairy including award-winning cheeses, bread and rolls, preserves, honey from local hives, cakes, New Forest ice cream and home-made marinades and dressings. The free-range chicken and duck eggs come from the farm’s own birds.'),
                ('S', 'Local makers', 'Long-standing suppliers include Lyburn Cheese from near West Tytherley (Lyburn Gold and Old Winchester), The Garlic Farm on the Isle of Wight and New Forest Ice Cream from Lymington.'),
                ('S', 'Hampers and orders', 'Hampers are made to order, including the Farmhouse, Garlic Lovers and The Honey Pot, or you can build your own. You can also order ahead, from regular stock for an event to specialist items such as particular cuts of offal or gluten-free products.'),
                ('S', 'The Chicken Shack', 'Alongside the shop, the Longdown Chicken Shack sells feed, bedding, parasite control and equipment for poultry and other small animals.')],
         getting='Longdown is at Ashurst, near Southampton, in the New Forest (SO40 7EH). The shop is at the entrance to the activity farm.',
         facts=[('Where', 'Ashurst, near Southampton, Hampshire (SO40 7EH)'), ('Open', 'Daily, 10am to 4.30pm'), ('Hampers', 'Made to order'),
                ('Order ahead', 'Yes, including specialist cuts and gluten-free'), ('Also on site', 'Longdown Activity Farm, a children’s activity farm')],
         faqs=[('When is The Longdown Farm Shop open?', 'The farm’s website gives the shop’s hours as 10am to 4.30pm every day.'),
               ('Where does the produce come from?', 'Mostly from Hampshire and the Isle of Wight. Suppliers include Lyburn Cheese, The Garlic Farm and New Forest Ice Cream, and the eggs come from the farm’s own free-range chickens and ducks.'),
               ('Can you order hampers from Longdown?', 'Yes. Hampers are made to order, from set ones such as the Farmhouse, Garlic Lovers and The Honey Pot to one you build yourself.')],
         cal=[])
html_f = fpage(F).replace('>Checked with the farm · December 2026</a></p>', '>From the farm’s own website · December 2026</a></p>', 1)  # not yet checked by the farm
assert 'From the farm’s own website · December 2026' in html_f
wr(f'farms/{F["slug"]}.html', html_f); print('farm page', F['slug'], 'nearest', [(x['n'], round(d / 1.609)) for x, d in nearby(F)])

p = 'farms/index.html'; s = rd(p)
if f'/farms/{F["slug"]}"' not in s:
    m = re.search(r'<h2>The farms</h2>\n<div class="grid">\n(.*?)</div>\n</div>', s, re.S)
    nv = nearby(F, 1)[0][0]
    tags = ''.join(f'<span class="tag on">{x}</span>' for x in F['tags'])
    add = (f'<a class="card" href="/farms/{F["slug"]}">\n<div class="ctrail">{F["county"]}</div>\n<div class="cname">{F["name"]}</div>\n'
           f'<div class="ctown">{F["town"]}</div>\n<div class="tags">{tags}</div>\n<p class="chook">{F["kind"]}. Nearest vineyard: {nv["n"]}.</p>\n</a>\n')
    s = s[:m.end(1)] + add + s[m.end(1):]
    WORDS = ['Thirty', 'Thirty-one', 'Thirty-two', 'Thirty-three', 'Thirty-four', 'Thirty-five', 'Thirty-six', 'Thirty-seven', 'Thirty-eight', 'Thirty-nine', 'Forty']
    cur = re.search(r'(' + '|'.join(sorted(WORDS, key=len, reverse=True)) + r') farms we’ve checked', s)
    if cur:
        old = cur.group(1); new = WORDS[WORDS.index(old) + 1]
        s = s.replace(f'{old} farms we’ve checked', f'{new} farms we’ve checked').replace(f'{old} farm shops and pick-your-own farms', f'{new} farm shops and pick-your-own farms')
        h = rd('index.html'); h2 = h.replace(f'{old} farms from Sussex to Yorkshire', f'{new} farms from Sussex to Yorkshire')
        if h2 != h: wr('index.html', h2)
        print('farm count', old, '->', new)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{F["slug"]}', 'name': plain(F['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub + Longdown')

p = 'sitemap.xml'; s = rd(p)
u = f'{BASE}/farms/{F["slug"]}'
if f'<loc>{u}</loc>' not in s:
    s = s.replace('</urlset>', f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>')
s = re.sub(rf'(<loc>{re.escape(BASE + "/farms/")}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
wr(p, s)
p = 'llms.txt'; s = rd(p)
if F['slug'] not in s:
    line = f'- [{plain(F["name"])}]({BASE}/farms/{F["slug"]}): {plain(F["hook"])}\n'
    last = list(re.finditer(r'- \[[^\]]+\]\(https://thatchandtrail\.com/farms/[a-z-]+\)[^\n]*\n', s))[-1]
    s = s[:last.end()] + line + s[last.end():]
    wr(p, s)
print('done')
