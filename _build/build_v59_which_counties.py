"""v59, 22 Dec 2026: which-vineyard guides for Kent, Hampshire, Surrey and the South West, and the vineyard finder.
Facts come only from the estate pages already on this site (estate's own website, or what it confirmed to us)."""
import re, os, html, json, glob
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'
rd = lambda p: open(f'{SITE}/{p}', encoding='utf-8').read()
def wr(p, s): open(f'{SITE}/{p}', 'w', encoding='utf-8').write(s)
E = lambda s: html.escape(s, quote=False)
CHK = '22 December 2026'
N = {}
for f in glob.glob(SITE + '/v/*.html'):
    N[os.path.basename(f)[:-5]] = html.unescape(re.sub('<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', open(f, encoding='utf-8').read(), re.S).group(1))).strip()
def L(slug, label=None): assert slug in N, slug; return f'<a href="/v/{slug}">{E(label or N[slug])}</a>'
def X(t): return re.sub(r'\[([a-z0-9-]+)(?:\|([^\]]+))?\]', lambda m: L(m.group(1), m.group(2)), t)   # [slug|label] links

def picks(rows): return '<ul class="wpicks">' + ''.join(f'<li><b>{E(a)}</b> {X(b)}</li>' for a, b in rows) + '</ul>'
def table(cap, heads, rows):
    return (f'<div class="cmpwrap" tabindex="0" role="region" aria-label="{E(cap)}"><table class="cmp"><thead><tr>' + ''.join(f'<th scope="col">{E(h)}</th>' for h in heads)
            + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{E(c)}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>')
def faq(qs): return '<h2>Common questions</h2>' + ''.join(f'<h3>{E(q)}</h3><p>{X(a)}</p>' for q, a in qs)
def src(what='each estate’s own website'): return f'<p class="wsrc">Prices, days and hours come from {what}, read on {CHK}, or from what the estate told us. They change with the season, so check before you travel.</p>'
def block(slug, prose, url, link): return f'<article class="wblock" id="{slug}"><h3>{L(slug)}</h3><p>{X(prose)}</p><p class="wgo"><a href="/v/{slug}">Everything about a visit</a> <a href="{url}" rel="noopener">{E(link)}</a></p></article>'

def rebuild(path, title, desc, h1, lede, body, names, crumb, up=("/sussex/", "Sussex vineyards")):
    h = rd(path); a, b = h.find('<main'), h.find('</main>'); head, foot = h[:a], h[b:]; url = 'https://thatchandtrail.com/' + path[:-5]
    t, d = E(title), html.escape(desc)
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t}</title>', head, count=1, flags=re.S)
    for k in ('name="description"', 'property="og:description"'): head = re.sub(r'<meta content="[^"]*" ' + k + '/>', lambda m: f'<meta content="{d}" {k}/>', head)
    head = re.sub(r'<meta content="[^"]*" property="og:title"/>', lambda m: f'<meta content="{t}" property="og:title"/>', head)
    head = re.sub(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{url}" rel="canonical"/>', head); head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url}" property="og:url"/>', head)
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "description": desc, "url": url, "dateModified": "2026-12-22", "mainEntity": {"@type": "ItemList", "numberOfItems": len(names), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": N[s], "url": "https://thatchandtrail.com/v/" + s} for i, s in enumerate(names)]}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": up[1], "item": "https://thatchandtrail.com" + up[0]}, {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}]
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', head, count=1, flags=re.S)
    main = (f'<main id="main">\n<div class="wrap">\n<nav aria-label="Breadcrumb" class="crumb"><a href="{up[0]}">{E(up[1])}</a> <i>/</i> <span aria-current="page">{E(crumb)}</span></nav>\n'
            f'<div class="hubhead">\n<p class="eyebrow">Updated {CHK}</p>\n<h1>{E(h1)}</h1>\n<p class="lede">{X(lede)}</p>\n</div>\n<section class="prose wide">\n{body}\n</section>\n</div>\n')
    wr(path, head + main + foot)


T = lambda x: html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', x))).strip()
D = {}
for f in sorted(glob.glob(SITE + '/v/*.html')):
    s = open(f, encoding='utf-8').read(); slug = os.path.basename(f)[:-5]
    bc = re.search(r'class="crumb">(.*?)</nav>', s, re.S); reg = (re.findall(r'href="/([a-z-]+)/"', bc.group(1)) or [''])[-1] if bc else ''
    m = re.search(r'<dl class="facts">(.*?)</dl>', s, re.S); fx = {T(a): T(b) for a, b in re.findall(r'<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>', m.group(1), re.S)} if m else {}
    lm = re.search(r'class="lmeta">(.*?)</p>', s, re.S)
    D[slug] = dict(reg=reg, where=T(lm.group(1)) if lm else '', f=fx)
SRC = f'<p class="wsrc">Everything here comes from each estate’s own website, or from what the estate told us. The date is on its page. Days and hours change with the season, so check before you travel.</p>'
def rows(lines): return '<ul class="wlist">' + ''.join(f'<li><b>{L(s)}</b> {X(t[:1].upper() + t[1:])}</li>' for s, t in lines) + '</ul>'
def cmp_table(cap, slugs):
    g = lambda s, *ks: next((D[s]['f'][k] for k in ks if D[s]['f'].get(k)), '')
    r = [(L(s) + f'<br><small>{E(D[s]["where"].split(" · ")[0])}</small>', g(s, 'Tours & tastings', 'Tours', 'Tour', 'Guided tours', 'Summer tours', 'Wine Safari', 'Tastings', 'Visits', 'Vineyard walk', 'Vineyard walks', 'Tasting flights', 'Blossom walks', '2027') or '–',
          g(s, 'Opening', 'Open', 'Cellar door', 'Shop', 'Drop-ins', 'Open Days', 'Open days', 'Tasting Room') or 'Tours only', g(s, 'Food on site', 'Food', 'Restaurant', 'Kitchen', 'Bar & Grill', 'Sunday roast') or '–', g(s, 'Dogs', 'Dogs and children', 'Dogs & children', 'Children and dogs') or '–') for s in slugs]
    return table(cap, ('Vineyard', 'Tours and tastings', 'Open', 'Food', 'Dogs'), r)

KENT = [('gusbourne-estate', 'walk in any day. The Nest cellar door opens daily from 10am to 5pm, with a self-guided walk and tours every day but Tuesday.'), ('chapel-down-winery', 'the shop opens every day, there’s a self-guided walk, and The Swan serves lunch from Wednesday to Sunday.'), ('balfour-winery', 'open every day of the year, with a free self-guided tour and the Winemakers’ Kitchen.'),
 ('woodchurch-wine-estate', 'a £30 tour on Saturdays, a balcony over the vines, and pizza from Friday to Sunday. Closed until 13 January 2027.'), ('biddenden-vineyards', 'a village vineyard with a shop, summer tours and winery tours when it’s cold.'), ('warehorne-vineyard', 'a weekend cellar door with a view over Romney Marsh, a short walk from Ham Street station.'),
 ('ham-street-wines', 'a small working vineyard that opens on walk-in weekends in summer.'), ('nine-oaks-vineyard', 'booked Saturday tours of up to two hours, from April to September.'), ('oast-wood', 'Saturday drop-ins from Easter to harvest, and a cottage to stay in.'), ('brabourne-vineyard', 'a two-acre family vineyard where every tour is yours alone, with animals to meet and Fig Cottage to stay in.'), ('westwell-wine-estates', 'late Fridays with food pop-ups, and winery tours in November and December.'),
 ('simpsons-wine-estate', 'polished tastings through the week, and a helter-skelter in the winery. Over-18s only.'), ('domaine-evremond', 'walk-ins from Wednesday to Sunday, and a car-free walk from Chilham station.'), ('chartham-vineyard', 'three minutes from Chartham station, with Saturday tours and picnics in the farmyard.'), ('barnsole-vineyard', 'a free drop-in tasting, Thursday to Sunday. Dogs and children welcome.'), ('gorsley-vineyard', 'bring-a-picnic Open Days from mid-May 2027.'), ('terlingham-vineyard', 'views to the Channel, and a B&B at the winery.'),
 ('squerryes', 'a restaurant and deli near the M25, with tastings all year.'), ('the-mount-vineyard', 'ten minutes’ walk from Shoreham station, with a courtyard restaurant open Wednesday to Sunday.'), ('silverhand-estate', 'tours by vintage Land Rover, a pick-up from Ebbsfleet, and late opening on Friday and Saturday.'), ('mereworth-wines', 'a bar, kitchen and afternoon tea in an oast, Thursday to Sunday.'), ('davenport-vineyards', 'an organic estate with a Friday shop and monthly tour weekends planned from April.'), ('four-daughters-vineyard', 'blossom walks in April, and cherry and apricot picking in July.')]
HANTS = [('hambledon-vineyard', 'the easiest first visit. The shop opens every day, tours run twice daily from March to October, and there’s a restaurant from Wednesday to Sunday.'), ('black-chalk', 'open seven days a week in the Test Valley, with tours from £30 and treehouses nearby.'), ('the-grange', 'two-hour tours for up to 15, from February to December, and four holiday cottages on the estate.'), ('raimes', 'Sunday cream tea with a glass of fizz. Families and dogs are welcome, from March.'), ('exton-park', 'Friday tours over the Meon Valley, or a Saturday tour with lunch.'), ('hattingley-valley', 'a proper look inside a winery, at weekends all year.'),
 ('otium-wine-estate', 'cottages to stay in, and a new restaurant due to open in late February 2027.'), ('candover-brook', 'a private tour for your own group. There are no public ones.'), ('northbrook-vineyard', 'one to watch. Tours and tastings are planned for 2027.'), ('the-b58-winery', 'a New Forest winery that opens for events only at the moment.')]
SURREY = [('denbies', 'the big day out. A train through the vines, three places to eat, seven miles of paths and a hotel, a walk from Dorking station.'), ('albury-vineyard', 'an organic vineyard on the North Downs Way, with Saturday tours. Dogs can come any time.'), ('greyfriars-vineyard', 'tours from March on the Hog’s Back, and a Horsebox Bar on Saturdays from May.'), ('godstone-vineyards', 'a free walk through the vines and a light lunch, most Saturdays from April to October.'), ('high-clandon', 'a small tour of 15 people at most, with a sculpture show in summer.')]
SW = {'Devon': [('sandridge-barton', 'guided tastings on every open day, and lunch at ROAM from March.'), ('kenton-park-estate', 'drop in to the bar and grill near Exeter, or book the Wine Safari from April to September.'), ('alder-vineyard', 'breakfast and lunch among the vines near Okehampton, with tours all year.'), ('bantham-vineyard', 'a tour by the beach, and a horse box bar on the sand in the holidays.'), ('heron-farm', 'open until 9pm on Fridays and Saturdays, with Saturday tours from April.'), ('lyme-bay-winery', 'wine, mead and spirits, with a guided tasting on Fridays and Saturdays.'), ('wellhayes-vineyard', 'a tour that ends with a cream tea, Sundays and Wednesdays from May.')],
 'Cornwall': [('camel-valley', 'the one on the Camel Trail. Cycle there, take the 10.30am tour, and have a glass. Closed at weekends.'), ('trevibban-mill', 'near Padstow, with Barnaby’s restaurant and tours from April to November.'), ('polgoon-vineyard', 'tours in Penzance for most of the year, a daily shop and a summer restaurant.'), ('bosue-vineyard', 'a small family vineyard a mile from Heligan, by appointment.')],
 'Dorset': [('langham-wine-estate', 'the one to choose for sparkling wine, with lunch at Smiths Kitchen.'), ('breezy-ridge-vineyard', 'drop in for a tasting flight, or stay for a Sunday roast.'), ('bride-valley', 'Saturday tours from mid-April, and vineyard picnics on the last Friday of the month in summer.'), ('little-waddon-vineyard', 'a night in a shepherd’s hut for two. Tours are paused in 2027.')],
 'Somerset and Bristol': [('aldwick-estate', 'tours on Mondays and Sundays from April to October, close to Bristol.'), ('limeburn-hill-vineyard', 'Friday evening tours with a tasting at the top of the hill.'), ('saddle-goose', 'an urban winery 30 seconds from Frome station, open late on Saturdays.')],
 'Wiltshire': [('bluestone-vineyard', 'drop in for a glass six days a week, near Salisbury.'), ('carvers-hill-estate', 'cabins you can book all year, near Marlborough.'), ('quoins-organic-vineyard', 'summer tours for groups of ten or more, near Bradford-on-Avon.')]}
K, H_, Y = [a for a, _ in KENT], [a for a, _ in HANTS], [a for a, _ in SURREY]; W = [a for v in SW.values() for a, _ in v]
assert set(K) == {s for s in D if D[s]['reg'] == 'kent'} and set(H_) == {s for s in D if D[s]['reg'] == 'hampshire'} and set(Y) == {s for s in D if D[s]['reg'] == 'surrey'} and set(W) == {s for s in D if D[s]['reg'] == 'southwest'}
FIND = '<p class="wgo"><a href="/guide/find-a-vineyard">Search all the vineyards by lunch, stay, tours or dogs</a></p>'
def make(slug, *a, **k):
    p = f'guide/{slug}.html'; wr(p, rd('guide/vineyards-with-restaurants.html')); rebuild(p, *a, **k)
make('which-kent-vineyard', 'Which Kent Vineyard Should You Visit? 23 Compared', 'Which Kent vineyard suits your day? 23 compared by tours, lunch, walk-ins, trains, dogs and stays, from Chapel Down to two-acre family vineyards.',
 'Which Kent vineyard should you visit?', 'Kent has 23 vineyards on this guide. If you want one answer: [gusbourne-estate|Gusbourne] or [balfour-winery|Balfour] for a visit without planning, [chapel-down-winery|Chapel Down] for lunch, and [the-mount-vineyard|The Mount] if you’re coming by train.',
 '<h2>Pick by the kind of day you want</h2>' + picks([('Haven’t booked:', '[gusbourne-estate|Gusbourne], [balfour-winery|Balfour] and [silverhand-estate|Silverhand] open every day. [domaine-evremond|Domaine Evremond] takes walk-ins from Wednesday to Sunday.'), ('Lunch:', 'The Swan at [chapel-down-winery|Chapel Down], the Winemakers’ Kitchen at [balfour-winery|Balfour], [squerryes|Squerryes], or the courtyard at [the-mount-vineyard|The Mount].'), ('By train:', '[chartham-vineyard|Chartham] is three minutes from its station. [the-mount-vineyard|The Mount] is ten minutes from Shoreham, and [warehorne-vineyard|Warehorne] is a short walk from Ham Street. [silverhand-estate|Silverhand] collects from Ebbsfleet.'), ('Without spending much:', '[barnsole-vineyard|Barnsole] pours a free tasting, Thursday to Sunday. [balfour-winery|Balfour] and [woodchurch-wine-estate|Woodchurch] have free self-guided tours.'), ('With the dog:', '[barnsole-vineyard|Barnsole], [balfour-winery|Balfour], [ham-street-wines|Ham Street] and [chartham-vineyard|Chartham]. More in <a href="/guide/dog-friendly-vineyards-kent">dog-friendly Kent vineyards</a>.'), ('With children:', '[four-daughters-vineyard|Four Daughters] for fruit picking, or [brabourne-vineyard|Brabourne] for the animals.'), ('A night away:', '[terlingham-vineyard|Terlingham] has a B&B, [brabourne-vineyard|Brabourne] has Fig Cottage, and [oast-wood|Oast Wood] has a cottage on the farm.'), ('Just the two of you, or a small group:', '[brabourne-vineyard|Brabourne], where every tour is private.'), ('In winter:', '[squerryes|Squerryes] and [the-mount-vineyard|The Mount] run tastings all year, and [biddenden-vineyards|Biddenden] switches to winery tours.')])
 + '<h2>All 23, and who each one suits</h2>' + rows(KENT) + '<h2>Side by side</h2>' + cmp_table('Kent vineyards compared', K)
 + faq([('Which are the best Kent vineyards for a first visit?', '[gusbourne-estate|Gusbourne], [chapel-down-winery|Chapel Down] and [balfour-winery|Balfour]. All three open every day, and you can walk the vines without a guide.'), ('Can you visit two in a day?', 'Yes. [chapel-down-winery|Chapel Down], [gusbourne-estate|Gusbourne], [woodchurch-wine-estate|Woodchurch] and [warehorne-vineyard|Warehorne] are all around Tenterden. See <a href="/near/tenterden">vineyards near Tenterden</a>.'), ('Can you visit a Kent vineyard from London without a car?', 'Yes. [the-mount-vineyard|The Mount] and [chartham-vineyard|Chartham] are both walkable from a station.')]) + FIND + SRC, K, 'Which Kent vineyard?', ('/kent/', 'Kent vineyards'))
make('which-hampshire-vineyard', 'Which Hampshire Vineyard Should You Visit? 10 Compared', 'Which Hampshire vineyard suits your day? Ten compared by tours, lunch, open days, dogs and stays, from Hambledon to private-only Candover Brook.',
 'Which Hampshire vineyard should you visit?', 'For a first visit, choose [hambledon-vineyard|Hambledon]: the shop opens every day and tours run twice daily from March to October. For lunch with a tour, look at [black-chalk|Black Chalk] or [exton-park|Exton Park].',
 '<h2>Pick by the kind of day you want</h2>' + picks([('Any day of the week:', '[hambledon-vineyard|Hambledon] and [black-chalk|Black Chalk].'), ('A tour with lunch:', '[black-chalk|Black Chalk], or Saturdays at [exton-park|Exton Park].'), ('A weekend tour in winter:', '[hattingley-valley|Hattingley Valley], on Saturdays and Sundays.'), ('With dogs and children:', '[raimes|Raimes] and [the-grange|The Grange] welcome both. [hambledon-vineyard|Hambledon] keeps its tours for over-18s.'), ('A night away:', '[the-grange|The Grange] has four cottages. [otium-wine-estate|Otium] has cottages too.'), ('A private tour:', '[candover-brook|Candover Brook].')])
 + '<h2>All ten, and who each one suits</h2>' + rows(HANTS) + '<h2>Side by side</h2>' + cmp_table('Hampshire vineyards compared', H_)
 + faq([('Which Hampshire vineyards have a restaurant?', '[hambledon-vineyard|Hambledon] has a restaurant from Wednesday to Sunday. [otium-wine-estate|Otium] plans to open one in late February 2027.'), ('Which are near Winchester?', '[the-grange|The Grange], [raimes|Raimes] and [hattingley-valley|Hattingley Valley] are all around Alresford. See <a href="/near/winchester">vineyards near Winchester</a>.'), ('When do tours start again?', 'Most start in March. [the-grange|The Grange] starts in February, and [hattingley-valley|Hattingley Valley] runs weekend tours through the winter.')]) + FIND + SRC, H_, 'Which Hampshire vineyard?', ('/hampshire/', 'Hampshire vineyards'))
make('which-surrey-vineyard', 'Which Surrey Vineyard Should You Visit? 5 Compared', 'Denbies, Albury, Greyfriars, Godstone or High Clandon? Five Surrey vineyards compared by tours, food, walks, dogs, trains and opening days.',
 'Which Surrey vineyard should you visit?', 'Choose [denbies|Denbies] if you want a full day out in any weather. Choose [albury-vineyard|Albury] or [greyfriars-vineyard|Greyfriars] if you’d rather meet a small team and taste slowly.',
 '<h2>Pick by the kind of day you want</h2>' + picks([('In January or February:', '[denbies|Denbies]. The others are closed or not touring until March or later.'), ('By train:', '[denbies|Denbies] is a walk from Dorking. [high-clandon|High Clandon] is 20 minutes on foot from Clandon.'), ('With the dog:', '[albury-vineyard|Albury], which also runs Walkies & Wine days.'), ('On a long walk:', '[albury-vineyard|Albury] is on the North Downs Way, and [denbies|Denbies] has seven miles of paths.'), ('For free:', '[godstone-vineyards|Godstone]’s self-guided walk, on most Saturdays from April to October.'), ('A night away:', 'The Vineyard Hotel at [denbies|Denbies].')])
 + '<h2>All five, and who each one suits</h2>' + rows(SURREY) + '<h2>Side by side</h2>' + cmp_table('Surrey vineyards compared', Y)
 + faq([('Which Surrey vineyard is best for a first visit?', '[denbies|Denbies] is the simplest. It’s open all year, you can eat there, and you can arrive by train.'), ('Is there a small vineyard near Guildford?', 'Three. [albury-vineyard|Albury], [greyfriars-vineyard|Greyfriars] and [high-clandon|High Clandon] are all close. See <a href="/near/guildford">vineyards near Guildford</a>.')]) + FIND + SRC, Y, 'Which Surrey vineyard?', ('/surrey/', 'Surrey vineyards'))
make('which-south-west-vineyard', 'Which Devon, Cornwall or Dorset Vineyard? 21 Compared', 'Which vineyard should you visit in Devon, Cornwall, Dorset, Somerset or Wiltshire? 21 compared by tours, lunch, dogs, trains and places to stay.',
 'Which vineyard should you visit in Devon, Cornwall and the South West?', 'On holiday in Cornwall, choose [camel-valley|Camel Valley] on a weekday or [trevibban-mill|Trevibban Mill] for a meal. In Devon, choose [sandridge-barton|Sandridge Barton]. In Dorset, choose [langham-wine-estate|Langham].',
 '<h2>Pick by the kind of day you want</h2>' + picks([('Lunch:', '[langham-wine-estate|Langham], [trevibban-mill|Trevibban Mill], [alder-vineyard|Alder], [kenton-park-estate|Kenton Park], and [sandridge-barton|Sandridge Barton] from March.'), ('By bike:', '[camel-valley|Camel Valley], from Bodmin on the Camel Trail.'), ('By train:', '[saddle-goose|Saddle Goose] is 30 seconds from Frome station.'), ('By the sea:', '[bantham-vineyard|Bantham], with its beach bar, or [polgoon-vineyard|Polgoon] in Penzance.'), ('An evening:', '[limeburn-hill-vineyard|Limeburn Hill] on Fridays, [heron-farm|Heron Farm] until 9pm on Fridays and Saturdays, or [camel-valley|Camel Valley]’s Wednesday Grand Tour from May.'), ('A night away:', 'Cabins at [carvers-hill-estate|Carvers Hill], or The Hide for two at [little-waddon-vineyard|Little Waddon].'), ('With dogs and children:', '[breezy-ridge-vineyard|Breezy Ridge], [wellhayes-vineyard|Wellhayes] and [saddle-goose|Saddle Goose] welcome both.')])
 + ''.join(f'<h2>{E(c)}</h2>' + rows(v) for c, v in SW.items()) + '<h2>Side by side</h2>' + cmp_table('South West vineyards compared', W)
 + faq([('Which Cornish vineyard is best for a tour?', '[camel-valley|Camel Valley] runs a tour at 10.30am every weekday from April to September. [trevibban-mill|Trevibban Mill] has tours on Wednesdays, Thursdays and Saturdays from April to November.'), ('Which Devon vineyards open in winter?', '[alder-vineyard|Alder] runs winter tours from November to March. [lyme-bay-winery|Lyme Bay]’s cellar door opens on weekdays from January to March.'), ('What happened to Sharpham?', 'The winery moved. It is now [sandridge-barton|Sandridge Barton], near Totnes.')]) + FIND + SRC, W, 'Which South West vineyard?', ('/southwest/', 'South West vineyards'))

# ---------------- the finder: every estate, filtered in the browser, readable without JavaScript
REG = {'sussex': 'Sussex', 'kent': 'Kent', 'surrey': 'Surrey', 'hampshire': 'Hampshire', 'southwest': 'South West', 'east': 'East', 'west': 'West', 'thames': 'Thames Valley', 'midlands': 'Midlands', 'north': 'North', 'wales': 'Wales', 'channel-islands': 'Channel Islands'}
v58 = open(ROOT + '/_build/build_v58_which.py', encoding='utf-8').read()
sl = lambda nm: set(re.findall(r"^ ?\(?'([a-z0-9-]+)',", v58[v58.index(nm + ' = ['):v58.index('\n]', v58.index(nm + ' = ['))], re.M))
S_FOOD, S_STAY = sl('FOOD'), sl('STAY')
NO = re.compile(r'^(no\b|none|not |check|ask|being)', re.I)
def flag(s):
    d, f = D[s], D[s]['f']; out = {}
    food = next((f[k] for k in ('Food on site', 'Food', 'Restaurant', 'Kitchen', 'Bar & Grill', 'Sunday roast', 'Wine bar') if f.get(k)), '')
    if (d['reg'] == 'sussex' and s in S_FOOD) or (d['reg'] != 'sussex' and food and not NO.search(food) and not re.search('picnic|2027\\)|With booked', food[:22])): out['food'] = food if food and food.lower() != 'yes' else 'Yes'
    stay = f.get('Stay on site') or f.get('Stay') or ''
    if (d['reg'] == 'sussex' and s in S_STAY) or (d['reg'] != 'sussex' and stay and not NO.search(stay) and not re.search('nearby', stay)): out['stay'] = stay if stay and stay.lower() != 'yes' else 'Yes'
    dog = next((f[k] for k in ('Dogs', 'Dogs and children', 'Dogs & children', 'Children and dogs') if f.get(k)), '')
    if dog and not re.search(r'assistance|leave at home|being|ask|not allowed|^no\b|no dogs|check', dog, re.I): out['dogs'] = dog
    tour = next((f[k] for k in ('Tours & tastings', 'Tours', 'Tour', 'Guided tours', 'Summer tours', 'Wine Safari', 'Tour times', 'Lunch tours', 'Tastings') if f.get(k)), '')
    if tour and not NO.search(tour) and not re.search(r'paused|on a break|soon|dates out|via the mailing', tour, re.I): out['tours'] = tour
    op = next((f[k] for k in ('Opening', 'Open', 'Cellar door', 'Shop') if f.get(k)), '')
    if re.search(r'every day|daily|seven days', op, re.I): out['daily'] = op
    return out
LAB = [('tours', 'Tours or tastings'), ('food', 'Food on site'), ('stay', 'Somewhere to stay'), ('dogs', 'Dogs welcome'), ('daily', 'Open every day')]
items = ''; cnt = {k: 0 for k, _ in LAB}; order = sorted(D, key=lambda s: (list(REG).index(D[s]['reg']) if D[s]['reg'] in REG else 99, N[s]))
for s in order:
    fl = flag(s)
    for k in fl: cnt[k] += 1
    items += (f'<li data-r="{D[s]["reg"]}" data-t="{" ".join(fl)}"><h3>{L(s)}</h3><p class="fw">{E(D[s]["where"])}</p>' + (('<dl>' + ''.join(f'<div><dt>{lab}</dt><dd>{E(fl[k])}</dd></div>' for k, lab in LAB if k in fl) + '</dl>') if fl else '<p class="fw">See its page for how to visit.</p>') + '</li>')
opts = ''.join(f'<option value="{r}">{E(l)} ({sum(D[s]["reg"] == r for s in D)})</option>' for r, l in REG.items() if any(D[s]['reg'] == r for s in D))
btn = ''.join(f'<button type="button" aria-pressed="false" data-k="{k}">{lab}</button>' for k, lab in LAB)
JS = """<script>(function(){var f=document.getElementById('vf');if(!f)return;f.hidden=false;var li=[].slice.call(document.querySelectorAll('#vl>li')),sel=f.querySelector('select'),b=[].slice.call(f.querySelectorAll('button[data-k]')),out=document.getElementById('vn');
function go(push){var k=b.filter(function(x){return x.getAttribute('aria-pressed')==='true'}).map(function(x){return x.dataset.k}),n=0;li.forEach(function(x){var t=x.dataset.t.split(' '),ok=(!sel.value||x.dataset.r===sel.value)&&k.every(function(q){return t.indexOf(q)>-1});x.hidden=!ok;if(ok)n++});
out.textContent=n?n+(n===1?' vineyard fits':' vineyards fit'):'Nothing fits all of that. Try taking one choice off.';if(push){var h=[sel.value].concat(k).filter(Boolean).join('+');history.replaceState(null,'',h?'#'+h:location.pathname)}}
var h=decodeURIComponent(location.hash.slice(1)).split('+');b.forEach(function(x){if(h.indexOf(x.dataset.k)>-1)x.setAttribute('aria-pressed','true');x.addEventListener('click',function(){x.setAttribute('aria-pressed',x.getAttribute('aria-pressed')==='true'?'false':'true');go(true)})});
[].slice.call(sel.options).forEach(function(o){if(o.value&&h.indexOf(o.value)>-1)sel.value=o.value});sel.addEventListener('change',function(){go(true)});go(false)})();</script>"""
make('find-a-vineyard', f'Find a Vineyard to Visit: {len(D)} in England, Wales & Guernsey', f'Search {len(D)} vineyards by region, tours, lunch, places to stay, dogs and daily opening. Every detail comes from the estate itself.',
 'Find a vineyard to visit', f'Choose a region and what matters to you. {len(D)} vineyards, {cnt["food"]} with food on site and {cnt["stay"]} with somewhere to stay. Your choices are saved in the link, so you can send them to whoever’s coming.',
 f'<form class="vf" id="vf" hidden onsubmit="return false"><label>Where <select><option value="">Anywhere</option>{opts}</select></label><div class="vb" role="group" aria-label="What matters">{btn}</div><p id="vn" aria-live="polite"></p></form><ul class="vl" id="vl">{items}</ul><p>Prefer a recommendation? Read which vineyard to choose in <a href="/guide/which-sussex-vineyard">Sussex</a>, <a href="/guide/which-kent-vineyard">Kent</a>, <a href="/guide/which-hampshire-vineyard">Hampshire</a>, <a href="/guide/which-surrey-vineyard">Surrey</a> or <a href="/guide/which-south-west-vineyard">the South West</a>.</p>' + SRC + JS, order, 'Find a vineyard', ('/', 'Vineyards'))
css = rd('style.css'); css = re.sub(r'\n/\* find:start \*/.*?/\* find:end \*/\n', '', css, flags=re.S)
wr('style.css', css + """
/* find:start */
.vf{position:sticky;top:64px;z-index:5;background:var(--paper,#fff);border-block:1px solid var(--line);padding:14px 0;margin:6px 0 22px;display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center}
.vf[hidden]{display:none}.vf label{font-weight:700}.vf select{font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:#fff;margin-left:6px}
.vb{display:flex;flex-wrap:wrap;gap:8px}.vb button{font:inherit;font-size:.95rem;padding:9px 14px;border:1px solid var(--line);border-radius:99px;background:#fff;color:inherit;cursor:pointer}
.vb button[aria-pressed=true]{background:#23372b;border-color:#23372b;color:#fff}.vb button:focus-visible{outline:3px solid #c08a2b;outline-offset:2px}#vn{flex-basis:100%;margin:0;font-weight:700}
.vl{list-style:none;padding:0;margin:0 0 30px;display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:0 34px}.vl li{border-top:1px solid var(--line);padding:16px 0}.vl li[hidden]{display:none}
.vl h3{margin:0 0 2px;font-size:1.12rem}.vl .fw{margin:0 0 6px;font-size:.93rem;opacity:.8}.vl dl{margin:0;font-size:.93rem;line-height:1.5}.vl dl div{margin-top:3px}.vl dt{display:inline;font-weight:700}.vl dt:after{content:": "}.vl dd{display:inline;margin:0}
@media(max-width:700px){.vf{position:static}}
/* find:end */
""")
NEW = {'which-kent-vineyard': 'kent', 'which-hampshire-vineyard': 'hampshire', 'which-surrey-vineyard': 'surrey', 'which-south-west-vineyard': 'southwest', 'find-a-vineyard': None}
sm, lt = rd('sitemap.xml'), rd('llms.txt')
for s, hub in NEW.items():
    if f'guide/{s}<' not in sm: sm = sm.replace('</urlset>', f'<url><loc>https://thatchandtrail.com/guide/{s}</loc><lastmod>2026-12-22</lastmod></url></urlset>')
    if f'guide/{s}' not in lt: lt = lt.rstrip() + f'\n- https://thatchandtrail.com/guide/{s}\n'
    if hub:
        h = rd(f'{hub}/index.html')
        if s not in h:
            q = {'kent': 'Which Kent vineyard should you visit?', 'hampshire': 'Which Hampshire vineyard should you visit?', 'surrey': 'Which Surrey vineyard should you visit?', 'southwest': 'Which South West vineyard should you visit?'}[hub]
            i = h.index('</div>', h.index('class="lede"')); wr(f'{hub}/index.html', h[:i] + f'<p class="wgo"><a href="/guide/{s}">{q}</a> <a href="/guide/find-a-vineyard#{hub}">Search by lunch, stay or tours</a></p>' + h[i:])
wr('sitemap.xml', sm); wr('llms.txt', lt)
for p in glob.glob(SITE + '/**/*.html', recursive=True):
    h0 = h = open(p, encoding='utf-8').read(); h = h.replace('class="nav-cta" href="/#vineyards"', 'class="nav-cta" href="/guide/find-a-vineyard"').replace('class="mnav-cta" href="/#vineyards"', 'class="mnav-cta" href="/guide/find-a-vineyard"')
    if h != h0: open(p, 'w', encoding='utf-8').write(h)
print('finder', len(D), cnt)
