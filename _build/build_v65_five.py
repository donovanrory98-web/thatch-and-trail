"""v65, 31 Dec 2026: Wyken (Suffolk), Flint (Norfolk), Llanerch (Vale of Glamorgan), Three Choirs (Gloucestershire) and Halfpenny Green
(Staffordshire): five of the best-known vineyards with a restaurant, which people search for by name. Facts from each vineyard's own website, read on 31 December 2026, and labelled that way: none has
checked its page yet. Pins are the postcode's (postcodes.io). Safe to run again. After this run v61, v59, v63, v64 and the usual build."""
import re, os, html, json, glob
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'; BASE = 'https://thatchandtrail.com'; DAY, ISO = '31 December 2026', '2026-12-31'
def rd(p): return open(f'{SITE}/{p}', encoding='utf-8').read()
def wr(p, s): open(f'{SITE}/{p}', 'w', encoding='utf-8').write(s)
E = lambda t: html.escape(t, quote=False); B = lambda t: re.sub(r'\*(.+?)\*', r'<strong>\1</strong>', re.sub(r'\[\[(.+?)\|(.+?)\]\]', r'<a href="\1">\2</a>', E(t))); key = lambda n: n.lower().removeprefix('the ')
UTM = '?utm_source=thatchandtrail.com&amp;utm_medium=referral&amp;utm_campaign=listing'; plain = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
V = [dict(slug='wyken-vineyards', name='Wyken Vineyards', county='Suffolk', region=('east', 'East of England'), town='Stanton, near Bury St Edmunds', group='Suffolk', place='Bury St Edmunds', lat=52.3087, lng=0.8788, site='https://www.wykenvineyards.co.uk/', food=True, stay=True, rail='',
  title='Wyken Vineyards: The Leaping Hare, Market & Tours', desc='Wyken near Bury St Edmunds: when The Leaping Hare opens for lunch and dinner, the Saturday farmers’ market, £25 vineyard tours and the cabin with a sauna.',
  hook='A Suffolk vineyard best known for lunch. The Leaping Hare, in a 400-year-old barn, has held a Michelin Bib Gourmand for more than 20 years, and there’s a farmers’ market every Saturday.', card='Lunch at The Leaping Hare in a 400-year-old barn, a farmers’ market every Saturday, and £25 tours from April to September.',
  lead='Come on a Saturday if you can. The market runs in the morning, and it’s one of the two nights the restaurant serves dinner.', shut=('2027-01-06', 'Closed until 7 January', 'It reopens on *Thursday 7 January 2027*.'),
  boxes=[('The Leaping Hare', 'Lunch from Wednesday to Sunday', '*Wednesday to Saturday from 12 to 2.30pm, Sunday from 12 to 3pm.* Dinner is on *Fridays and Saturdays from 6.30pm*. Book ahead. The beef, lamb, venison and other game come off the estate.'), ('The café', 'No bookings, from 9am', 'Breakfast until 11.30am (11am on Sundays), then lunch, cake and scones until 5pm, *Wednesday to Sunday*. On Sundays it’s the Sunday lunch menu only.'), ('Farmers’ market', 'Every Saturday, 9am to 1pm', 'In the old stables: bread, cheese, vegetables, fish and meat from Suffolk producers.'), ('Tours', '£25, from April to September', '*Sundays at 11am*, and some *Saturdays at 6pm*, timed to finish for dinner. You taste two still wines, the sparkling and the gin.'), ('The wines', 'Bacchus and Moonshine', 'The first of the 12,000 vines went in in 1988. The dry white Bacchus is the one it’s proudest of, and *Moonshine* is the sparkling.'), ('Staying', 'The Red Cabin', 'For up to four, in a private nature reserve, with a *Finnish sauna and an outdoor tub*. Usually two nights or more, and no dogs.'), ('Dogs', 'On the terrace', 'Dogs can sit with you on the terrace, and in the café if the staff agree. They’re not allowed in the restaurant.')],
  go='It’s on Wyken Road, Stanton, north-east of Bury St Edmunds. The postcode is *IP31 2DW*.', btn=('Book a table at The Leaping Hare', 'https://www.wykenvineyards.co.uk/book-a-table'),
  faq=[('Do you need to book The Leaping Hare?', 'Book for lunch and dinner in the restaurant. The café doesn’t take bookings, except for Sunday lunch.'), ('When is Wyken farmers’ market?', 'Every Saturday from 9am to 1pm.'), ('How much is a tour at Wyken?', '£25 a person, with two still wines, a sparkling wine and a gin to taste. Tours run from April to September.'), ('Are the gardens open?', 'Not in winter. They reopen in spring 2027. The woodland walk depends on how wet the ground is.')],
  facts=[('Where', 'Wyken Road, Stanton, Suffolk · IP31 2DW'), ('Tours & tastings', '£25pp, Apr–Sep: Sun 11am and some Sat 6pm'), ('Opening', 'Wed–Sun 9am–5pm; dinner Fri and Sat'), ('Food on site', 'The Leaping Hare and a café'), ('Farmers’ market', 'Saturdays 9am–1pm'), ('Stay on site', 'The Red Cabin, for up to four'), ('Dogs', 'Terrace; not in the restaurant')]),
 dict(slug='flint-vineyard', name='Flint Vineyard', county='Norfolk', region=('east', 'East of England'), town='Earsham, near Bungay', group='Norfolk', place='Bungay', lat=52.4502, lng=1.3919, site='https://www.flintvineyard.com/', food=True, stay=False, rail='',
  title='Flint Vineyard, Norfolk: Tours, Lunch & Sunday Roasts', desc='Flint Vineyard at Earsham: £25 tours on Fridays and Sundays, lunch in the Flint Kitchen, £29.50 Sunday roasts, 2027 music dates, dogs and children.',
  hook='The Norfolk winery whose red won gold in 2026. Tours are £25 on Fridays and Sundays, there’s lunch from Wednesday to Sunday, and children come round for nothing.', card='A gold-medal red, £25 tours on Fridays and Sundays, lunch from Wednesday to Sunday, and free music days from March.',
  lead='Drop in from Tuesday to Sunday for a glass in the barn. Book the tour, and add lunch while you’re at it.',
  boxes=[('Shop and wine bar', 'Tuesday to Sunday, 10am to 4pm', 'Drink by the glass or bottle, in the barn or the garden, until *7pm on Fridays*.'), ('Tours', 'Friday and Sunday at 10am, £25', '*Two hours and four wines*, with a walk in the vines and a look round the winery. Under-18s come *free*, without the tasting. You can add Friday lunch for £24.50 or a Sunday roast for £29.50.'), ('Just a tasting', '£15 for half an hour', 'Someone from the cellar door talks you through the wines, from Tuesday to Sunday.'), ('Flint Kitchen', 'Lunch from Wednesday to Sunday', '*12 to 2.30pm.* Small plates change every week. Two-course roasts are on every Sunday from *17 January to 25 April 2027*, £29.50, or £9 for a child’s. One Friday a month there’s a £50 supper club.'), ('Free music days', '2027 dates', 'Flint Sundays, noon to 4.30pm: *21 March, 11 April, 16 May, 13 June, 11 July, 29 August, 19 September, 24 October and 28 November*. Flint Fridays, from 4pm: *28 May, 25 June, 23 July, 20 August and 10 September*. Street food, and no ticket needed.'), ('The gold medal', 'Précoce 2024', 'One of only [[/guide/best-english-red-wine|two English reds to win gold]] at the WineGB Awards in 2026.'), ('Dogs and children', 'Both welcome', 'There are high chairs and baby changing. Keep the dog on a lead if it chases rabbits.')],
  go='Camphill Farm is five minutes by car from Bungay and half an hour from Norwich. The postcode is *NR35 2AH*. It’s wheelchair accessible.', btn=('Book a tour at Flint', 'https://www.flintvineyard.com/products/the-flint-tour'),
  faq=[('How much is a tour at Flint Vineyard?', '£25 for two hours and four wines, on Fridays and Sundays at 10am. Under-18s are free.'), ('Does Flint Vineyard do Sunday lunch?', 'Yes. Two courses are £29.50, every Sunday from 17 January to 25 April 2027.'), ('Are dogs allowed at Flint Vineyard?', 'Yes. Use a lead if yours chases wildlife.')],
  facts=[('Where', 'Camphill Farm, Middle Road, Earsham, Norfolk · NR35 2AH'), ('Tours & tastings', '£25pp, Fri and Sun 10am; £15 tasting Tue–Sun'), ('Opening', 'Tue–Sun 10am–4pm, Fri until 7pm'), ('Food on site', 'Flint Kitchen, Wed–Sun 12–2.30pm'), ('Children', 'Welcome, free on tours'), ('Dogs', 'Welcome'), ('Access', 'Wheelchair accessible')]),
 dict(slug='llanerch-vineyard', name='Llanerch Vineyard', county='Wales', region=('wales', 'Wales'), town='Hensol, Vale of Glamorgan', group='Wales', place='Hensol', lat=51.5074, lng=-3.3696, site='https://llanerch.co.uk/', food=True, stay=True, rail='',
  title='Llanerch Vineyard: Hotel, Sunday Lunch & Tastings', desc='Llanerch in the Vale of Glamorgan: £40 Sunday roasts at Roots Restaurant, £25 wine tastings all year, a hotel in the vines and dog-friendly rooms.',
  hook='A vineyard with its own hotel, two minutes from the M4 in the Vale of Glamorgan. Sunday roasts at Roots Restaurant, £25 tastings all year, and two rooms for people with dogs.', card='A hotel in the vines two minutes from the M4, with £40 Sunday roasts at Roots Restaurant and £25 tastings all year.',
  lead='It works for lunch, for a tasting or for a night away, and it’s open right through the winter.',
  boxes=[('Roots Restaurant', 'Sunday roasts, £40', '*Three courses for £40*, from noon and again in the evening. Seasonal Welsh cooking the rest of the week, and afternoon tea. Card only.'), ('Tastings', '£25, all year', '*An hour to an hour and a half with three of its Cariad wines.* It’s indoors in winter, when you can walk the vines on your own afterwards, and partly outside in summer. Book, and leave 90 minutes before any lunch table.'), ('Staying', 'The hotel', 'Suites with a view of the countryside, rooms round a courtyard in the old farmhouse, and family and accessible rooms.'), ('Dogs', 'Two dog-friendly rooms', 'Both are on the ground floor with a wet room for muddy paws. Dogs can come into the bar and onto the terrace too.'), ('A walk', 'The woodland and two lakes', 'It’s a short one on the estate, and you can bring the dog.'), ('The vineyard', 'Planted in the early 1980s', 'One of the first commercial vineyards in Wales.')],
  go='Two minutes’ drive from *Junction 34 of the M4*. The postcode is *CF72 8GG*.', btn=('Book at Llanerch', 'https://llanerch.co.uk/book'),
  faq=[('How much is Sunday lunch at Llanerch?', '£40 for three courses at Roots Restaurant.'), ('Can you do a wine tasting at Llanerch in winter?', 'Yes. Tastings run all year and move indoors in winter. They’re £25 a person with three wines.'), ('Can you take a dog to Llanerch?', 'Yes, to the bar, the terrace and the woodland walk. There are two dog-friendly bedrooms.')],
  facts=[('Where', 'Hensol, Vale of Glamorgan · CF72 8GG'), ('Tours & tastings', '£25pp, 60 to 90 minutes, three wines, all year'), ('Food on site', 'Roots Restaurant; Sunday roast £40'), ('Stay on site', 'Hotel rooms and suites'), ('Dogs', 'Bar, terrace and two bedrooms'), ('Weddings', 'Yes'), ('By road', 'Two minutes from M4 Junction 34')]),
 dict(slug='three-choirs-vineyard', name='Three Choirs Vineyard', county='Gloucestershire', region=('west', 'Cotswolds & the West'), town='near Newent', group='Gloucestershire', place='Newent', lat=51.9591, lng=-2.4172, site='https://www.three-choirs-vineyards.co.uk/', food=True, stay=True, rail='Ledbury (10 min by car)',
  title='Three Choirs Vineyard: Restaurant, Tastings & Rooms', desc='Three Choirs near Newent, planted in 1973: lunch from Friday to Sunday, dinner from Wednesday, £45 weekend tastings, rooms and lodges for two, and dogs.',
  hook='One of England’s oldest vineyards, planted in 1973 near Newent. Come for Sunday lunch, a tasting with small plates at the weekend, or a night in a lodge among the vines.', card='Planted in 1973. Sunday lunch, £45 weekend tastings with small plates, and rooms and lodges for two among the vines.',
  lead='It’s set up for couples and long lunches. Everything needs booking, and it’s open all year.',
  boxes=[('The restaurant', 'Dinner from Wednesday to Sunday', 'Tables from *5.30pm to 8pm*. Lunch is *Friday and Saturday from 12 to 2pm*, with sharers and small plates, and *Sunday from 12 to 3pm* for roasts. Closed on Mondays and Tuesdays. Book.'), ('Tastings', 'Saturdays and Sundays, from £45', '*Five wines of your choice with small plates or sharing boards*, between 12 and 2pm, then a walk round the vineyard trail. Groups of up to six. You get £5 off wine if you buy two bottles or more.'), ('A guided winery tour', 'Groups of 10 to 20', '£54.95 a person with a tasting and a cheeseboard lunch, at 11.30am from Wednesday to Sunday. Ring to book.'), ('Staying', 'Eight rooms and three lodges', 'The rooms have a terrace that looks over the vines, and the lodges are in among them. All are made for couples. No dogs.'), ('Dogs', 'In the restaurant', 'Welcome there if they’re on a lead, but not in the rooms. The car park has no shade, so don’t leave one in the car.'), ('The vineyard', '75 acres', 'The first vines went in in 1973 and the first wine was the 1976. Its Bacchus won silver at the WineGB Awards in 2026.')],
  go='Ledbury station is about ten minutes by car, but there’s no taxi rank. Gloucester is half an hour and has one. The *132 bus* between Gloucester and Ledbury passes the drive every two hours. The postcode is *GL18 1LS*.', btn=('Book at Three Choirs', 'https://www.three-choirs-vineyards.co.uk/restaurant'),
  faq=[('Can you visit Three Choirs without staying?', 'Yes, for lunch, dinner or a weekend tasting. Book all three.'), ('How much is a wine tasting at Three Choirs?', 'From £45 a person, with five wines and at least £25 of food each.'), ('Is Three Choirs open in winter?', 'Yes, it’s open all year.'), ('Can you get to Three Choirs by bus?', 'Yes. The 132 between Gloucester and Ledbury goes past the drive, about every two hours.')],
  facts=[('Where', 'Baldwins Farm, Newent, Gloucestershire · GL18 1LS'), ('Tours & tastings', 'From £45pp, Sat–Sun 12–2pm, with food'), ('Food on site', 'Restaurant: dinner Wed–Sun, lunch Fri–Sun'), ('Stay on site', 'Eight rooms and three lodges'), ('Dogs', 'Restaurant, on a lead; not the rooms'), ('Nearest station', 'Ledbury (10 min by car)'), ('By bus', '132, Gloucester to Ledbury')]),
 dict(slug='halfpenny-green-vineyard', name='Halfpenny Green Wine Estate', county='Staffordshire', region=('midlands', 'The Midlands'), town='Bobbington, near Wolverhampton', group='Staffordshire', place='Bobbington', lat=52.5311, lng=-2.2514, site='https://www.halfpennygreen.co.uk/', food=True, stay=True, rail='',
  title='Halfpenny Green Wine Estate: Tours, Tea & Opening Times', desc='Halfpenny Green near Wolverhampton: open every day, £45 tours with a two-course lunch and 2027 dates, £25 tastings, £26.95 high tea and a craft village.',
  hook='A day out more than a tasting. A 30-acre vineyard near Wolverhampton that opens every day, with a restaurant, a craft village and a small zoo, plus £45 tours with lunch.', card='Open every day near Wolverhampton, with a restaurant, a craft village and a zoo. £45 tours come with a two-course lunch.',
  lead='You can turn up on any day for breakfast, lunch or the shop. Ring to book a tour, a tasting or high tea.',
  boxes=[('Opening', 'Every day, 9am to 5pm', 'It only shuts on *Christmas Day, Boxing Day and New Year’s Day*.'), ('Public tours', '£45, with a two-course lunch', 'They start at noon. You see part of the vines and the winery, hear how it’s made, taste a selection, then sit down to a cold platter and a pudding. The first dates for 2027 are *13 February, 14 and 20 March, and 3, 10, 18 and 24 April*, with seven in May and six in June.'), ('Tastings', '£25, any day', 'In the Wine Loft between *12 and 3pm*, with the self-guided trail through the vines. Over-18s only up there.'), ('Food', 'Breakfast to tea', 'Breakfast from *9 to 11am*, meals from *12 to 3.30pm*, and roasts on Sundays. There’s a children’s menu.'), ('High tea', '£26.95', 'Sandwiches, scones and cream cakes on old bone china, every day until 3pm. Book at least 24 hours ahead.'), ('What else is there', 'Crafts and animals', 'A pottery, a jeweller and other small workshops, and WILD Zoological Park. Each keeps its own hours.'), ('Staying', 'Campervans and motorhomes', '£9 a night, with water but no electricity. Ring first.')],
  go='It’s just off the B4176 between Wolverhampton, Dudley and Stourbridge, near the airfield. The postcode is *DY7 5EP*.', btn=('Plan a visit to Halfpenny Green', 'https://www.halfpennygreen.co.uk/visit/'),
  faq=[('How much is a tour at Halfpenny Green?', '£45 a person, with a tasting and a two-course lunch. Public dates run from February to October.'), ('Is Halfpenny Green open every day?', 'Yes, from 9am to 5pm, apart from Christmas Day, Boxing Day and New Year’s Day.'), ('Is it any good with children?', 'Yes. There’s a children’s menu, a craft village and a small zoo on the estate. The Wine Loft is for over-18s.')],
  facts=[('Where', 'Tom Lane, Bobbington, Staffordshire · DY7 5EP'), ('Tours & tastings', '£45pp with lunch, Feb–Oct; £25 tasting any day'), ('Opening', 'Every day 9am–5pm'), ('Food on site', 'Restaurant and tearoom, every day'), ('High tea', '£26.95pp, until 3pm'), ('Stay on site', 'Campervans, £9 a night'), ('Children', 'Welcome; children’s menu')])]
SL = [e['slug'] for e in V]
REG = [x for x in json.loads(re.search(r'id="hub-map-data">(.*?)</script>', rd('regions/index.html'), re.S).group(1)) if x['s'] not in SL]
COL = {r: next(x['c'] for x in REG if x['r'] == r) for r in dict.fromkeys(e['region'][0] for e in V)}

# ---------- the pages
IN = {'east': 'the East of England', 'west': 'the Cotswolds and the West', 'midlands': 'the Midlands'}
def page(e):
    h = rd('v/balfour-winery.html'); a, b = h.index('<main'), h.index('</main>'); head, foot = h[:a], h[b:]; url = f'{BASE}/v/{e["slug"]}'; r, rn = e['region']
    head = re.sub(r'<!--pichead-->.*?<!--/pichead-->', '', head, flags=re.S); head = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', '', head, flags=re.S)
    t, d = E(e['title']), html.escape(e['desc']); assert len(e['title']) <= 62 and len(e['desc']) <= 160, (e['slug'], len(e['title']), len(e['desc']))
    head = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', head, count=1, flags=re.S)
    for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'): head = re.sub(r'<meta content="[^"]*" ' + k + '/>', lambda m: f'<meta content="{d}" {k}/>', head)
    for k in ('property="og:title"', 'name="twitter:title"'): head = re.sub(r'<meta content="[^"]*" ' + k + '/>', lambda m: f'<meta content="{t}" {k}/>', head)
    head = re.sub(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{url}" rel="canonical"/>', head); head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url}" property="og:url"/>', head)
    ld = [{'@context': 'https://schema.org', '@type': 'Winery', 'name': e['name'], 'description': e['hook'], 'url': e['site'], 'address': {'@type': 'PostalAddress', 'addressLocality': e['town'], 'addressRegion': e['county'], 'addressCountry': 'GB'}, 'geo': {'@type': 'GeoCoordinates', 'latitude': e['lat'], 'longitude': e['lng']}, 'publicAccess': True, 'subjectOf': {'@type': 'WebPage', 'url': url}},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Vineyards', 'item': BASE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': e['region'][1], 'item': f'{BASE}/{r}/'}, {'@type': 'ListItem', 'position': 3, 'name': e['name'], 'item': url}]}]
    head = head.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n</head>', 1)
    boxes = ''.join(f'<div class="estate-answer"><span>{E(x)}</span><h3>{E(y)}</h3><p>{B(z)}</p></div>\n' for x, y, z in e['boxes'])
    shut = f'<div class="estate-answer" data-until="{e["shut"][0]}"><span>This January</span><h3>{E(e["shut"][1])}</h3><p>{B(e["shut"][2])}</p></div>\n' if e.get('shut') else ''
    near = sorted((x for x in REG if x['r'] == r), key=lambda x: (x['lat'] - e['lat']) ** 2 + ((x['lng'] - e['lng']) * .62) ** 2)[:4]
    rn = E(rn); eyebrow = f'{e["county"]} · {rn}' if e['county'] != rn else rn
    main = (f'<main id="main">\n<div class="wrap">\n<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <a href="/{r}/">{rn}</a> <i>/</i> <span aria-current="page">{e["name"]}</span></nav>\n<article>\n<div class="lhead">\n<p class="eyebrow">{eyebrow}</p>\n<h1>{e["name"]}</h1>\n<p class="lmeta">{e["town"]} · {e["county"]}</p>\n<p class="lhook">{E(e["hook"])}</p>\n</div>'
            f'<div class="cols">\n<div>\n<div class="sec">\n<h2>The visit</h2>\n<p class="verified-lead">{E(e["lead"])}</p>\n{shut}{boxes}<div class="visit"><div class="lbl">Getting there</div><p>{B(e["go"])}</p></div>\n<a class="btn" href="{e["btn"][1]}{UTM}" rel="noopener">{E(e["btn"][0])} →</a>\n<p class="wsrc" style="margin-top:12px">From {e["name"]}’s own website, read on {DAY}.</p>\n</div>\n'
            f'<div class="sec">\n<h2>Common questions</h2>\n' + ''.join(f'<div class="fq"><h3>{E(q)}</h3><p>{E(x)}</p></div>' for q, x in e['faq']) + '\n</div>\n</div>\n<div>\n<div class="sec">\n<h2>At a glance</h2>\n<dl class="facts">'
            f'<div><dt>Region</dt><dd><a href="/{r}/">{rn}</a></dd></div>' + ''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in e['facts']) + '</dl>\n</div>\n'
            f'<div class="sec"><h2>Also in {IN.get(r, rn)}</h2><ul class="near">' + ''.join(f'<li><a href="{o["h"]}">{E(html.unescape(o["n"]))}</a> <span>{E(html.unescape(o["t"]))}</span></li>' for o in near) + '</ul></div>\n</div>\n</div>\n</article>\n</div>\n')
    out = re.sub(r'<!--ev:start-->.*?<!--ev:end-->', '', head + main + foot, flags=re.S); assert 'Balfour' not in out and 'Hush Heath' not in out, e['slug']; assert '—' not in main, e['slug']
    return out
for e in V: wr(f'v/{e["slug"]}.html', page(e))

# ---------- map data and lists
def put_map(s, ents, mid='hub-map-data'):
    m = re.search(rf'(id="{mid}">)(.*?)(</script>)', s, re.S); raw = m.group(2); md = [x for x in json.loads(raw) if x['s'] not in {i['s'] for i in ents}] + ents
    md.sort(key=lambda x: x['n'].lower()); sep = (', ', ': ') if '", "' in raw[:300] else (',', ':'); return s[:m.start(2)] + json.dumps(md, ensure_ascii=False, separators=sep) + s[m.end(2):], len(md)
def lists(s, items):
    def f(mm):
        try: ld = json.loads(mm.group(2))
        except Exception: return mm.group(0)
        hit = False
        def fix(il):
            L = [(i['name'], i['url']) for i in il['itemListElement'] if i['url'] not in {u for _, u in items}] + items; names = [i['name'] for i in il['itemListElement']]
            if names == sorted(names, key=key): L.sort(key=lambda a: key(a[0]))
            il['itemListElement'] = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'url': u} for i, (n, u) in enumerate(L)]
            if 'numberOfItems' in il: il['numberOfItems'] = len(L)
        for x in (ld if isinstance(ld, list) else [ld]):
            if not isinstance(x, dict): continue
            for y in (x, x.get('mainEntity')):
                if isinstance(y, dict) and y.get('@type') == 'ItemList' and any('/v/' in str(i.get('url')) for i in y.get('itemListElement', [])): fix(y); hit = True
        return mm.group(1) + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>' if hit else mm.group(0)
    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)</script>', f, s, flags=re.S)
ent = lambda e: {'s': e['slug'], 'n': e['name'], 't': e['town'], 'h': f'/v/{e["slug"]}', 'lat': e['lat'], 'lng': e['lng'], 'v': False, 'c': COL[e['region'][0]], 'r': e['region'][0]}
W = {1: 'one', 2: 'two', 3: 'three'}
for r in COL:
    L = [e for e in V if e['region'][0] == r]; p = f'{r}/index.html'; s = rd(p); s, n = put_map(s, [ent(e) for e in L])
    for e in L:
        if f'href="/v/{e["slug"]}">\n<div class="ctrail">' in s: continue
        rail = f'<div class="crail">&#8614; {e["rail"]}</div>\n' if e['rail'] else ''
        tags = ('<span class="tag on">Food</span>' if e['food'] else '') + ('<span class="tag on">Stay</span>' if e['stay'] else '')
        card = (f'<a class="card" data-food="{"Yes" if e["food"] else "No"}" data-stay="{"Yes" if e["stay"] else "No"}" data-trail="{e["group"]}" data-visit="open" data-wed="?" href="/v/{e["slug"]}">\n<div class="ctrail">{e["group"]}</div>\n<div class="cname">{e["name"]}</div>\n<div class="ctown">{e["town"]}</div>\n<div class="tags">{tags}</div>\n{rail}<p class="chook">{E(e["card"])}</p>\n</a>')
        g = re.search(r'<h2><span class="mono">' + e['group'] + r'</span> <i>(\d+) vineyards? · ([^<]*)</i></h2>', s); cards = [c for c in re.finditer(r'<a class="card"[^>]*data-trail="' + e['group'] + r'"[^>]*>.*?</a>', s, re.S)]
        s = s[:cards[-1].end()] + '\n' + card + s[cards[-1].end():]
        k = int(g.group(1)) + 1; places = g.group(2).split(', '); places = ([e['place']] + places) if r == 'wales' else sorted(set(places) | {e['place']})
        s = s.replace(g.group(0), f'<h2><span class="mono">{e["group"]}</span> <i>{k} vineyards · {", ".join(places)}</i></h2>')
    s = lists(s, [(e['name'], f'{BASE}/v/{e["slug"]}') for e in L]); old = n - len(L)
    s = s.replace(f'{old} estates so far, and every one has confirmed its details with us by email: opening days, tours, food, dogs and how to get there.', f'{n} vineyards so far. {old} have checked their details with us by email, and {W[len(L)] + (" comes from its own website" if len(L) == 1 else " come from their own websites")}.')
    for nm in ('Cotswolds &amp; the West', 'Cotswolds & the West', 'Midlands'): s = s.replace(f'{old} {nm} vineyards open to visitors, every one checked with the estate: ', f'{n} {nm} vineyards open to visitors: ')
    s = s.replace(f'{old} Wales vineyards open to visitors, every one checked with the estate: ', f'{n} Welsh vineyards open to visitors: ').replace(f'{old} East of England vineyards open to visitors, every one checked with the estate: ', f'{n} East of England vineyards open to visitors: ').replace(f'{old} East of England vineyards open to visitors', f'{n} East of England vineyards open to visitors').replace(f'Norfolk: {old} Estates', f'Norfolk: {n} Vineyards')
    wr(p, s); print(r, n)
s = rd('regions/index.html'); s, n = put_map(s, [ent(e) for e in V])
for r in COL:
    k = sum(e['region'][0] == r for e in V); s = re.sub(r'(<a class="card" href="/' + r + r'/">.*?<div class="tags"><span class="tag verified">\d+ verified</span>)(?:<span class="tag on">[^<]*</span>)?', lambda m: m.group(1) + f'<span class="tag on">{k} more</span>', s, count=1, flags=re.S)
wr('regions/index.html', s); print('regions map', n)
s = rd('index.html'); m = re.search(r'id="uk-data">(.*?)</script>', s, re.S); s, n = put_map(s, [{'s': e['slug'], 'n': e['name'], 't': e['town'], 'r': e['region'][0], 'h': f'/v/{e["slug"]}', 'lat': e['lat'], 'lng': e['lng'], 'v': False, 'f': e['food'], 'st': e['stay']} for e in V], 'uk-data')
for r in COL:
    g = re.search(r'(<section class="ud-group" data-r="' + r + r'"[^>]*><h3><a href="[^"]+">[^<]*</a> <i>)(\d+)(</i></h3><ul>)(.*?)(</ul></section>)', s, re.S); rows = [x for x in re.findall(r'<li class="ud-row".*?</li>', g.group(4), re.S) if not any(f'data-s="{k}"' in x for k in SL)]
    rows += [f'<li class="ud-row" data-s="{e["slug"]}"><a href="/v/{e["slug"]}">{e["name"]}</a><span>{e["town"]}</span></li>' for e in V if e['region'][0] == r]; rows.sort(key=lambda x: key(re.search(r'<a [^>]*>(.*?)</a>', x).group(1)))
    s = s[:g.start()] + g.group(1) + str(len(rows)) + g.group(3) + ''.join(rows) + g.group(5) + s[g.end():]
s = lists(s, [(e['name'], f'{BASE}/v/{e["slug"]}') for e in V]); wr('index.html', s); print('homepage', n)

# ---------- the total, wherever it's quoted
N = len(glob.glob(SITE + '/v/*.html')); c = 0
for O in (155, 158):
    if n != N or O == N: continue
    for f in [x for ext in ('html', 'txt') for x in glob.glob(f'{SITE}/**/*.{ext}', recursive=True)]:
        t0 = t = open(f, encoding='utf-8').read()
        t = re.sub(rf'\b{O}(?= (?:vineyards|estates|Estates|in England, Wales)\b)', str(N), t); t = re.sub(rf'(?<=Search all ){O}\b', str(N), t); t = t.replace(f'<b id="uk-n">{O}</b>', f'<b id="uk-n">{N}</b>').replace(f'of the {O} estates', f'of the {N} estates')
        if t != t0: open(f, 'w', encoding='utf-8').write(t); c += 1
print('total', N, 'updated in', c, 'files')

# ---------- sitemap, llms.txt
s = rd('sitemap.xml')
for e in V:
    if f'/v/{e["slug"]}</loc>' not in s: s = s.replace('</urlset>', f'<url><loc>{BASE}/v/{e["slug"]}</loc><lastmod>{ISO}</lastmod></url>\n</urlset>')
wr('sitemap.xml', s); s = rd('llms.txt')
s = re.sub(r'\n## From their own websites \(31 December 2026\)\n.*?(?=\n## )', '', s, flags=re.S)
if SL[0] not in s: s = s.replace('\n## Newly verified (December 2026)', '\n## From their own websites (31 December 2026)\n' + ''.join(f'- [{e["name"]}]({BASE}/v/{e["slug"]}): {e["hook"]}\n' for e in V) + '\n## Newly verified (December 2026)', 1); assert SL[0] in s
wr('llms.txt', s)
