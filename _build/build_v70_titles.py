"""v70, 31 Dec 2026: a title that says something on every vineyard, farm and town page.
Why: Search Console, December 2026. The pages about one named place sit at places 6 to 12 and are seen thousands of times, and hardly anybody clicks.
163 of them had the same title ("Tours, Tastings & Visitor Guide" or "visiting guide") and 15 descriptions stopped in the middle of a sentence.
Every fact here is on the page it describes. Written by hand where the facts are odd; the rest are made from the page's own At a glance box and
data/tour_prices_all.json, so run this again after changing a price, then tools/check_site.py (it applies tools/seo_overrides.json)."""
import json, re, html, os, glob
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'
T = lambda x: html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', x))).strip()
P = json.load(open(ROOT + '/data/tour_prices_all.json', encoding='utf-8'))['tours']
V = {
 'pattingham-vineyard': ('Pattingham Vineyard, Wolverhampton: £30 Tours & Coffee Shop', 'The coffee shop opens Wednesday to Saturday, 10am to 4pm. Tours with four wines and charcuterie are £30, from May to October. Dogs on leads are welcome.'),
 'brecks-vineyard': ('Brecks Vineyard, Norfolk: Opening Times, Tastings & Events', 'The cellar door opens on Mondays and Fridays, 10am to 2pm. There are Slow Sundays, last-Friday evenings in the barn, and a tasting about every six weeks.'),
 'knotfield-vines': ('Knotfield Vines, Leeds: Vineyard Tours at Rawdon in 2027', 'Guided vineyard tours at Rawdon, near Horsforth, for over-18s. The 2027 dates come out in January. Dogs are welcome, and there’s parking if you ask first.'),
 'court-garden-vineyard': ('Court Garden, Ditchling: Tours from £27.50, Picnics & Walks', 'Wine and cheese tours or sparkling tours from April to October, a winery visit in winter, and picnics on summer Saturdays. What each costs and who it suits.'),
 'loversall-vineyard': ('Loversall Vineyard, Doncaster: £95 Tour by Boat & Tractor', 'A 3½-hour tour near Doncaster on set days from May to September: a tractor ride, a boat, a tasting and a charcuterie board, for £95. Dogs on leads welcome.'),
 'artelium-wine-estate': ('Artelium, near Ditchling: £30 Tours, Lunch & Opening Times', None),
 'camel-valley': ('Camel Valley Vineyard, Bodmin: £20 Tours & Opening Times', 'The shop and terrace open Monday to Friday, 10am to 5pm. A tour with four wines is £20 and the Wednesday evening Grand Tour is £30. It’s on the Camel Trail.'),
 'bailey-hills': ('Bailey Hills, Bishop’s Stortford: £25 Tours & Opening Times', 'Tours with a sparkling tasting are £25, booked online. Open on Saturdays from February and Thursday to Saturday from May. Six minutes by taxi from the station.'),
 'bluestone-vineyard': ('Bluestone Vineyard, Salisbury: Opening Hours & £32.50 Tours', 'Open from Tuesday to Sunday for a glass, or £8 for a walk round with a map. Guided tours start at £32.50, at weekends from April and once a month in winter.'),
 'silverhand-estate': ('Silverhand Estate, Kent: Opening Times & Land Rover Tours', 'The cellar door opens every day from 11am, until 6pm in the week and 10pm on Fridays and Saturdays. Tours go by vintage Land Rover, Friday to Sunday.'),
 'newick-wine-estate': ('Newick Wine Estate: Friday & Saturday Vineyard Tours', 'Tours at 11.30am on Fridays and Saturdays from May to September, with cheese and charcuterie. Dogs on leads are welcome. Take the bus from Haywards Heath.'),
 'langham-wine-estate': ('Langham Wine Estate, Dorset: Opening Times, Tours & Lunch', None),
 'crouch-ridge-estate': ('Crouch Ridge Estate, Essex: £40 Tours, Stays & Opening Times', 'Open Friday to Sunday, 11am to 6pm, March to October. The Grand Tour with a tasting is £40, or try three wines. Seven minutes on foot from Althorne station.'),
 'bolney-wine-estate': ('Bolney Wine Estate: Tours from £30, Tastings, Café & Lunch', None),
 'rathfinny-wine-estate': ('Rathfinny Wine Estate: Opening Times, Tastings & Free Walk', 'The Cellar Door pours tastings every day from 10am and you can just turn up. There’s a free 5km walk, restaurants, rooms at Flint Barns, and summer tours.'),
 'rowfant-vineyard': ('Rowfant Vineyard, West Sussex: £16 Tours, Dates & Booking', 'A tour with three wines is £16 and you have to book. They run on summer weekends, from May or June until harvest, and you’ll meet two rescue donkeys. No dogs.'),
 'poulton-hill-estate': ('Poulton Hill Vineyard, Cirencester: Opening Times, £30 Tours', 'The cellar door opens Tuesday to Friday, 9am to 4pm, and Saturday, 11am to 3pm, all year. Summer tours are £30, winter tastings £20, and the bar opens in May.'),
 'new-hall-wine-estate': ('New Hall Wine Estate, Purleigh: Saturday Cellar Door & Tours', 'The cellar door opens on Saturdays from Easter to mid-September. There are four Friday tours with a tasting and two open days, with shepherd huts next door.'),
 'sugrue-south-downs': ('Sugrue South Downs: £55 Tours, Dinners & Sunday Lunch', 'Two-hour tours with a tasting, cheese and charcuterie are £55, Thursday to Saturday at 11am or 2.30pm. Closed for the harvest in September and October.'),
 'northbrook-vineyard': ('Northbrook Vineyard, Hampshire: Is It Open Yet? 2027 Plans', 'Not yet. You can order online and collect from the vineyard near Bishop’s Waltham, and tours, tastings and events are planned for 2027. No dogs, please.'),
 'heron-farm': ('Heron Farm, Honiton: Opening Times & Saturday Vineyard Tours', 'Open Friday and Saturday, 9am to 9pm, and Sunday and Monday, 9am to 4pm. Closed midweek. Vineyard tours are at 10.30am on Saturdays, April to October.'),
 'lyme-bay-winery': ('Lyme Bay Winery, Axminster: Opening Times & £35 Tastings', 'The cellar door opens Tuesday to Friday, 10am to 4.30pm, with a break at 12.30. Guided tastings with seven wines are £35, on Fridays or Saturdays at 1.30pm.'),
 'ridgeview-wine-estate': ('Ridgeview, Ditchling: £35 Tours, £20 Tastings & Restaurant', None),
 'marlow-valley-vineyard': ('Marlow Valley Vineyard: Summer Pop-Ups, Tours & 2027 Dates', 'A family vineyard 10 to 20 minutes’ walk from Marlow. Tours, tastings and summer pop-ups run on set dates, and the 2027 ones come out in spring. Dogs on a lead.'),
 'larkhill-vineyard': ('Larkhill Vineyard, Tetbury: £38 Tours & Saturday Cellar Door', 'Saturday tours with four wines and a cheese platter are £38, from April to October. The cellar door opens on Saturdays, noon to 5pm. Dogs on a lead are welcome.'),
 'albourne-estate': ('Albourne Estate, near Hassocks: Tours, Tastings & Free Trail', 'Saturday tours with four wines and Sussex cheeses, May to September, from £64 for two. The Tasting Room opens on summer weekends and the trail is free.'),
 'highdown-vineyard': ('Highdown Vineyard, Worthing: Group Visits, Food & Weddings', 'Highdown takes groups for tours and tastings by appointment. There’s food on site and it hosts weddings. Goring-by-Sea station is 10 minutes away.'),
 'mereworth-wines': ('Mereworth Wines, Kent: Opening Days, Bar & Tours from £30', 'The bar, kitchen and terrace open Thursday to Sunday, in an old oast. Tours with a tasting are £30 midweek, £35 at weekends or £48 with Friday night pizza.'),
 'harrow-and-hope': ('Harrow & Hope, Marlow: Fizzy Fridays, Tours & Wine Sales', 'Fizzy Fridays run on summer evenings from June to August. Tour dates go to the mailing list, and you can buy wine Monday to Friday, 9am to 4.30pm. Dogs welcome.'),
 'burnt-house-vineyard': ('Burnt House Vineyard, Suffolk: Opening Days & Tours from £25', 'Open on Thursday evenings and from Friday to Sunday all year, with food from the Vineyard Kitchen. Tours with a tasting start at £25. Near Stowmarket.'),
 'wiston-estate': ('Wiston Estate: £30 Tours, £10 Tastings & Chalk Restaurant', None),
 'glyndwr-vineyard': ('Glyndwr Vineyard, Cowbridge: Saturday Tours, Lunch & Llamas', None),
 'leonardslee-wine-estate': ('Leonardslee Wine Estate: £36.50 Buggy Tour & Brunch Club', None),
 'nyetimber': ('Nyetimber Vineyard Tours: Can You Visit? Price & 2027 Dates', 'Only on an Open Day Tour. They were £50 in 2026 and sold out. Dates for 2027 are due between January and March, and the newsletter hears first. No drop-ins.'),
 'everflyht': ('Everflyht, Ditchling: Workshops, Events & How to Visit', 'Everflyht in Ditchling runs workshops and events, so check its dates before you set off. Where it is, the nearest station and four more vineyards close by.'),
 'hattingley-valley': ('Hattingley Valley, Hampshire: £30 Winery Tours & Shop Hours', 'Winery tours with a tasting are £30, on Saturdays and Sundays, and on Fridays from spring to harvest. The cellar door opens Monday to Friday, 9am to 5pm.'),
 'denbies': ('Denbies Wine Estate, Dorking: Train Tour, Tastings & Lunch', 'The vineyard train runs from January to October and indoor tastings all year. There are three places to eat and a hotel, 15 minutes’ walk from Dorking station.'),
 'otium-wine-estate': ('Otium Wine Estate, Alton: Restaurant Opens February 2027', None),
 'saddle-goose': ('Saddle Goose, Frome: Saturday Cellar Door & Wine Tastings', 'An urban winery 30 seconds from Frome station. From late February the cellar door opens on Saturdays, noon to 9pm, with a tasting at 2pm. Dogs are welcome.'),
 'breezy-ridge-vineyard': ('Breezy Ridge Vineyard, Dorset: Tasting Flights & Sunday Roast', None), 'kenton-park-estate': ('Kenton Park Estate, Devon: Wine Safari, Grill & Safari Huts', None),
 'leventhorpe-vineyard': ('Leventhorpe Vineyard, Leeds: Opening Hours & Buying the Wine', None), 'the-b58-winery': ('The B58 Winery, New Forest: Events & Where to Buy the Wine', None),
 'four-daughters-vineyard': ('Four Daughters Vineyard, Kent: Blossom Walks, Cherry Picking', None), 'chase-end-vineyard': ('Chase End Vineyard, Bromesberrow: Visits by Appointment', None),
 'white-heron-estate': ('White Heron Estate, Herefordshire: E-Bike Tours & Cottages', None), 'st-hilary-vineyard': ('St Hilary Vineyard, Vale of Glamorgan: Tours & a Cottage', None),
 'aldwick-estate': ('Aldwick Estate, near Bristol: Sunday & Monday Vineyard Tours', None), 'bantham-vineyard': ('Bantham Vineyard, Devon: Tours, Beach Bar & Evening Drinks', None),
 'bosue-vineyard': ('Bosue Vineyard, St Ewe: Group Visits & Where to Buy the Wine', None), 'burn-valley-vineyard': ('Burn Valley Vineyard, Norfolk: Saturday Tastings & Wine Bar', None),
 'chet-valley-vineyard': ('Chet Valley Vineyard, Norwich: Tour Days from April & Events', None), 'humbleyard-vineyard': ('Humbleyard Vineyard, Norwich: Farm Shop Hours & a Short Walk', None),
 'nine-oaks-vineyard': ('Nine Oaks Vineyard, Kent: Saturday Tours, April to September', None), 'stopham-vineyard': ('Stopham Vineyard, Pulborough: Saturday Tours & Tastings', None),
 'walsingham-estate-vineyard': ('Walsingham Estate Vineyard, Norfolk: Crypt Tastings & Tours', None), 'weyborne': ('Weyborne, Haslemere: £45 Saturday Tours & Tastings', None),
 'winding-wood-vineyard': ('Winding Wood Vineyard, Newbury: £30 Saturday Tours', None), 'gutter-and-stars': ('Gutter & Stars, Cambridge: Thursday Tastings & Open Days', None),
 'helme-edge-vineyard': ('Helme Edge Vineyard, Huddersfield: Daily Tastings & Platters', None), 'tickerage-vineyard': ('Tickerage Vineyard, East Sussex: Open Days & Private Tastings', None),
 'rowton-vineyard': ('Rowton Vineyard, Shrewsbury: Cellar Door by Appointment', None), 'squerryes': ('Squerryes, Westerham: Vineyard Tours, Tastings & Restaurant', None),
 'greyfriars-vineyard': ('Greyfriars Vineyard, Guildford: Opening Days, Tours & Walks', None), 'candover-brook': ('Candover Brook, Hampshire: Private Tours & Open Days', None),
 'carr-taylor-vineyard': ('Carr Taylor Vineyard, near Hastings: Shop, Tours & Tastings', None), 'ambriel-redfold-vineyards': ('Ambriel at Redfold Vineyards, Sussex: Tours Most Days', None),
 'hidden-spring': ('Hidden Spring Vineyard, Horam: Opening Times & Weekend Tours', 'Open Wednesday to Sunday in summer, noon to 5.30pm, and Thursday to Sunday in winter. Tours run at weekends from April to November, with music and food trucks.'),
 'marlbank-vineyard': ('Marlbank Vineyard, Malvern: £40 Tours, May to September', None), '1276-wines': ('1276 Wines, Ledbury: £40 Tours or Self-Guided Visits', None),
 'alder-vineyard': ('Alder Vineyard, Devon: Breakfast, Lunch & Vineyard Tours', None), 'balfour-winery': ('Balfour Winery (Hush Heath), Kent: £50 Tours & Lunch', None),
 'chiltern-valley': ('Chiltern Valley Winery: £25 Tours, Shop Hours & B&B', 'A winery, brewery and liqueur maker at Old Luxters near Henley. The shop opens every day, 9am to 5pm, and the £25 tour with a tasting is for over-18s. No dogs.'),
 'fairmile-vineyard': ('Fairmile Vineyard, Henley: £18 Tours & Cellar Door Hours', 'Tours with two sparkling wines are £18, by appointment on any day of the year, and children come free. Dogs welcome. Half an hour’s walk from Henley station.'),
 'astley-vineyard': ('Astley Vineyard, Worcestershire: £40 Tours, Shop & Huts', None), 'barnsole-vineyard': ('Barnsole Vineyard, Kent: £20 Tours, Opening Times & Platters', None),
}
F = {
 'bocketts-farm-park': ('Bocketts Farm Park, Leatherhead: Lambing Dates & Pig Racing', 'A farm park with a pig race every day and lambing at February half term and Easter. Book ahead. Dogs can sit outside at the tearooms but not come in.'),
 'brogdale-collections': ('Brogdale, Faversham: Orchard Walks, Fruit Picking & Festivals', 'Walk the orchards any day of the year, 10am to 4pm, and pick your own fruit from 12 June to the end of October. The Wine & Cider Festival is 28 to 29 August.'),
 'bucklebury-farm': ('Bucklebury Farm Park: Deer Safari, Lamb Feeding & Soft Play', 'See the deer by tractor ride in spring and summer, bottle-feed lambs in April, and meet newborn calves. There’s indoor soft play, and dogs can come to the café.'),
 'burcot-farm': ('Burcot Farm, Hampshire: Christmas Trees, Wreaths & Hog Roast', None), 'cammas-hall-farm': ('Cammas Hall Farm, Essex: Pick Your Own, Tea Barn & Maze', None),
 'castle-farm': ('Castle Farm, Shoreham: Lavender Dates, Shop & Opening Times', None), 'charlies-farm-shop': ('Charlie’s Farm Shop, Bury: Opening Times, Butcher & Fish', None),
 'clives-fruit-farm': ('Clive’s Fruit Farm, Upton: Pick Your Own & Café Times', 'Pick strawberries and raspberries from about June, and apples and pears from late August. The café opens Tuesday to Sunday. Dogs on leads can come picking.'),
 'crockford-bridge-farm': ('Crockford Bridge Farm, Addlestone: Fruit Picking & Pumpkins', None), 'drewtons': ('Drewton’s, South Cave: Farm Shop, Restaurant & Walk Times', None),
 'eves-hill-farm': ('Eves Hill Farm, Norfolk: Farm Shop Hours & Adults-Only Camping', None), 'farmer-palmers': ('Farmer Palmer’s, Dorset: 2027 Opening & Lambing for Under-8s', None),
 'felderland-farm': ('Felderland Farm, Sandwich: Pick Your Own, Tulips & Pumpkins', 'Free to get in, with a punnet each to pick. Summer fruit from 1 June, Tuesday to Sunday, 9am to 4pm, tulips in April and pumpkins in late October. No dogs.'),
 'four-elms-fruit-farm': ('Four Elms Fruit Farm, Sidmouth: Apple Shed Opening Times', None), 'goodwood-farm-shop': ('Goodwood Farm Shop: Opening Times, Estate Cheese & Dogs', None),
 'grooms-farm-shop': ('Groom’s Farm Shop, Ivinghoe: Opening Times & Butcher', None), 'high-house-fruit-farm': ('High House Fruit Farm, Suffolk: Pick Your Own & Shop Hours', None),
 'kenyon-hall-farm': ('Kenyon Hall Farm: Fruit Picking Tickets, Shop & Events', None), 'loddington-farm': ('Loddington Farm: Tap Opening Times, Shop, Trail & Pumpkins', 'The farm shop opens every day and the Loddington Tap from Wednesday to Sunday, with food trucks and a farm trail at weekends. Pumpkins from 16 October 2027.'),
 'longdown-farm-shop': ('Longdown Farm Shop, New Forest: Opening Times & Hampers', 'Open every day, 10am to 4.30pm, at the entrance to Longdown Activity Farm near Ashurst. Local meat, cheese and eggs, hampers made to order, and gluten-free too.'),
 'manor-farm-fruits': ('Manor Farm Fruits, Tamworth: Pick Your Own & Tulips 2027', None), 'new-house-farm-shop': ('New House Farm Shop, Faygate: Opening Times, Tea Room & PYO', None),
 'oakchurch-farm-shop': ('Oakchurch Farm Shop, Hereford: Opening Times & Restaurant', 'Open Monday to Saturday, 9am to 5.30pm, and Sunday, 10.30am to 4.30pm, with hot food until 3pm. On the Brecon Road at Staunton on Wye in Herefordshire.'),
 'quex-barn': ('Quex Barn, Birchington: Butcher, Fishmonger & Opening Times', 'Open every day from 9am. The butcher sells the farm’s own beef and lamb, the fishmonger is there Wednesday to Saturday, and the restaurant serves until 3pm.'),
 'roves-farm': ('Roves Farm, near Swindon: Shop, Butcher & Lambing Dates 2027', None), 'silcocks-farm': ('Silcocks Farm, Tenterden: Café Times, Breakfast & Butcher', None),
 'the-balloon-tree': ('The Balloon Tree, York: Café Times, Pick Your Own & Play', None), 'the-macs-farm': ('The Mac’s Farm, Ditchling: Eggs, Camping & 2027 Events', None),
 'trehane-blueberry-pyo': ('Trehane Blueberry Picking, Wimborne: Dates, Times & Café', None), 'trenchmore-farm': ('Trenchmore Farm, Cowfold: Taproom Opening Times & Farm Walk', None),
 'writtle-sunflowers': ('Writtle Sunflowers: 2027 Dates, Tickets & Late Openings', None),
 'wroxham-barns': ('Wroxham Barns: Shops, Café, Adventure Farm & Lambing 2027', 'The shops and café are free to visit. The Adventure Farm needs a ticket and reopens on 16 January 2027. Lambing Live is 12 to 20 February and at Easter.'),
}
NO = re.compile(r'^(no\b|none|not |bring|nothing)', re.I); money = lambda v: f'£{v:.2f}' if v % 1 else f'£{int(v)}'
CO = r'(Kent|East Sussex|West Sussex|Surrey|Hampshire|Essex|Suffolk|Norfolk|Devon|Cornwall|Dorset|Somerset|Wiltshire|Gloucestershire|Herefordshire|Worcestershire|Shropshire|Oxfordshire|Berkshire|Buckinghamshire|Bedfordshire|Hertfordshire|Cambridgeshire|Lincolnshire|Leicestershire|Yorkshire|Monmouthshire|Pembrokeshire|Ceredigion|Guernsey|Jersey)'
def glance(h): i = h.find('At a glance'); return {T(a): T(b) for a, b in re.findall(r'<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>', h[i:i + 6000], re.S)}
def parts(s, g):
    o = []; p = P.get(s)
    if p and p.get('tour', True): o.append(f"Tours from {money(p['price'])}" if p['from'] else f"{money(p['price'])} Tours")
    elif any(re.match(r'(?i)(public |summer )?tours?\b|tours and', k) and not NO.match(v) for k, v in g.items()): o.append('Tours')
    if any(k in ('Open', 'Opening', 'Cellar door', 'Shop', 'Tasting Room', 'Wine bar', 'Café', 'Drop-ins', 'Restaurant') and not NO.match(v) for k, v in g.items()): o.append('Opening Times')
    elif any(k.lower() == 'open days' for k in g): o.append('Open Days')
    f = ' '.join(v for k, v in g.items() if k in ('Food on site', 'Food', 'Restaurant', 'Café', 'In winter') and not NO.match(v))
    if re.search(r'(?i)restaurant|lunch|kitchen|roast|brasserie|dinner|bistro', f): o.append('Lunch')
    elif re.search(r'(?i)pizza', f): o.append('Pizza')
    elif re.search(r'(?i)caf|coffee', f): o.append('Café')
    elif re.search(r'(?i)platter|cheese|charcuterie|board', f): o.append('Platters')
    if any(k in ('Stay on site', 'Stay') and not NO.match(v) for k, v in g.items()): o.append('Stays')
    d = next((v for k, v in g.items() if k in ('Dogs', 'Dogs and children', 'Children and dogs', 'Dogs & children')), '')
    if re.match(r'(?i)(both )?welcome|on (a )?lead|yes|dog.friendly', d): o.append('Dogs')
    return o
def mk(b, ps): return b + ': ' + (', '.join(ps[:-1]) + ' & ' + ps[-1] if len(ps) > 1 else ps[0]) if ps else b
rules = json.load(open(ROOT + '/tools/seo_overrides.json', encoding='utf-8')); OLD = dict(rules); n = 0
def put(page, t, d=None):
    global n
    assert 20 <= len(t) <= 62, (page, len(t), t); assert d is None or 110 <= len(d) <= 160, (page, len(d), d); assert not re.search('[\u2013\u2014]', t + (d or '')), page
    r = {k: v for k, v in rules.get(page, {}).items() if k == 'h1'}; r['title'] = t
    if d: r['description'] = d
    r['why'] = 'v70: says what the page has'; rules[page] = r; n += 1
for f in sorted(glob.glob(SITE + '/v/*.html')):
    s = os.path.basename(f)[:-5]; h = open(f, encoding='utf-8').read(); t = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S)[1]); page = f'v/{s}.html'
    if s in V: put(page, *V[s]); continue
    if 'Visitor Guide' not in t and rules.get(page, {}).get('why', '')[:3] != 'v70': continue
    g = glance(h); name = T(re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)[1]); c = re.search(CO, g.get('Where', '')); c = f', {c[1]}' if c and c[1] not in name else ''; ps = parts(s, g); assert ps, s
    q = ps[:]
    while len(mk(name + c, q)) > 60 and len(q) > 2: q = q[:-1]
    r = mk(name + c, q)
    if len(r) > 60:
        q = ps[:]
        while len(mk(name, q)) > 60 and len(q) > 1: q = q[:-1]
        r = mk(name, q)
    put(page, r)
for s, x in F.items(): put(f'farms/{s}.html', *x)
for f in sorted(glob.glob(SITE + '/near/*.html')):
    s = os.path.basename(f)[:-5]
    if s in ('index', 'horsham'): continue
    town = s.replace('-', ' ').title(); h = open(f, encoding='utf-8').read(); m = re.search(r'(\d+) vineyards within (\d+) miles of', h); assert m, s
    put(f'near/{s}.html', f'Vineyards near {town}: ' + '{n}' + ' for Tours & Wine Tasting' if len(town) < 12 else f'Vineyards near {town}: ' + '{n}' + ' to Visit & Taste', None)
json.dump(rules, open(ROOT + '/tools/seo_overrides.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
left = [os.path.basename(f) for f in glob.glob(SITE + '/farms/*.html') if 'visiting guide' in open(f, encoding='utf-8').read() and os.path.basename(f)[:-5] not in F and 'index' not in f]
print(n, 'titles set;', 'farms still generic:', left)
for k in list(rules)[-12:]: print(k, '|', rules[k].get('title'))
