# v39: farm shops & pick-your-own section. Six farm pages plus a /farms/ hub.
# Every fact comes from the farm's own emails to Thatch & Trail (Nov-Dec 2026); nothing is guessed.
import os, re, json, html, glob
from PIL import Image

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://thatchandtrail.com'
TODAY = '2026-12-01'
MONTH = 'December 2026'
TR = '/root/.claude/projects/-home-claude/cc7d2f47-bb73-541e-8f22-af5ca5c92b75/tool-results/'

def rd(p): return open(os.path.join(SITE, p), encoding='utf-8').read()
def wr(p, s):
    fp = os.path.join(SITE, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(s)
def plain(s): return html.unescape(re.sub(r'<[^>]+>', '', s))
def poss(n): return n + ('’' if plain(n).endswith('s') else '’s')

# lat/lng are approximate and only used to pick nearby vineyards; they are not published.
F = [
 dict(slug='trenchmore-farm', name='Trenchmore Farm', county='West Sussex', town='Cowfold, near Horsham', lat=50.99, lng=-0.27,
      site='https://www.trenchmore.co.uk', kind='Farm, taproom &amp; yard shop', tags=['Taproom', 'Farm walk', 'Families'],
      hook='A working cattle farm near Cowfold with a taproom and yard shop open at weekends, a 45-minute walk around the farm, and an apple swap every October.',
      lead='Trenchmore is a weekend visit: the taproom and yard shop open on Saturdays and Sundays, and the farm’s own advice is to walk the farmyard first and finish in the taproom.',
      boxes=[('Taproom &amp; yard shop', '<strong>Saturdays and Sundays, 11am to 4pm</strong>. The farm plans to open until 8pm on Saturdays from April to September, and will confirm nearer the time.'),
             ('Walking the farm', 'The loop takes <strong>about 45 minutes</strong>. It’s walkable all year, but bring <strong>wet-weather boots</strong> when it’s muddy.'),
             ('The apple swap', 'Held every <strong>October</strong>.'),
             ('Families', 'In the farm’s words, it’s <strong>great for kids</strong>: plenty of space and fresh air, and children can see the cattle.'),
             ('Don’t miss', 'The farm’s own tip: <strong>an amble around the farmyard</strong>, before enjoying the fruits of their labour in the taproom.')],
      getting='The nearest station is <strong>Haywards Heath</strong>, about <strong>20 minutes by taxi</strong>. Or take the <strong>17 bus</strong> (Brighton to Horsham), which stops in Cowfold village.',
      facts=[('Where', 'Cowfold, near Horsham, West Sussex'), ('Open', 'Sat &amp; Sun 11–4'), ('Farm walk', 'About 45 minutes'), ('Apple swap', 'October'), ('Children', 'Great for kids'), ('By train', 'Haywards Heath, 20 min taxi'), ('By bus', 'The 17 to Cowfold')],
      faqs=[('When is Trenchmore Farm’s taproom open?', 'Saturdays and Sundays, 11am to 4pm. The farm plans later Saturday opening (to 8pm) from April to September, to be confirmed.'),
            ('How long is the walk at Trenchmore Farm?', 'About 45 minutes. Wear wet-weather boots if it has been muddy.'),
            ('When is the Trenchmore apple swap?', 'Every October.'),
            ('How do I get to Trenchmore Farm without a car?', 'Haywards Heath station is about 20 minutes away by taxi, or take the 17 bus between Brighton and Horsham to Cowfold.')]),
 dict(slug='new-house-farm-shop', name='New House Farm Shop', county='West Sussex', town='Faygate, near Horsham', lat=51.10, lng=-0.25,
      site='https://www.newhousefarm.org', kind='Farm shop, tea room &amp; PYO', tags=['Pick your own', 'Tea room', 'Events'],
      hook='A farm shop and tea room at Faygate with pick-your-own strawberries in summer, a Christmas tree weekender, and festivals through the year.',
      lead='New House is open six days a week, and the farm’s own advice is not to miss the events. The Christmas tree weekender is on <strong>5 and 6 December</strong>.',
      boxes=[('Shop &amp; tea room', '<strong>Tuesday to Sunday, 10am to 5pm</strong>. Closed from <strong>Christmas Day</strong>, reopening on <strong>5 January</strong>.'),
             ('Pick-your-own strawberries', 'Just <strong>turn up</strong>, with no booking. The farm posts on social media when the strawberries are ready.'),
             ('Events', '<strong>Christmas tree weekender: 5 and 6 December.</strong> <strong>Soul Space wellness festival: 22 May 2027.</strong> <strong>Eats &amp; Beats</strong> returns in 2027, date to be confirmed.'),
             ('Dogs', 'Dogs <strong>aren’t allowed in the shop or tea room</strong>, but you can sit with them outside on the patio.'),
             ('Please note', 'The sunflower field <strong>won’t be returning</strong>: the farm says the hot summers make them struggle more each year.')],
      getting='The closest station is <strong>Littlehaven</strong>. It’s about a <strong>30-minute walk</strong>, or a short cab ride.',
      facts=[('Where', 'Old Crawley Road, Faygate, Horsham RH12 4RU'), ('Open', 'Tue–Sun 10–5'), ('Christmas', 'Closed Christmas Day to 4 January'), ('PYO', 'Strawberries, just turn up'), ('Dogs', 'Patio only'), ('By train', 'Littlehaven, 30 min walk or cab')],
      faqs=[('What are New House Farm Shop’s opening hours?', 'Tuesday to Sunday, 10am to 5pm. It closes from Christmas Day and reopens on 5 January.'),
            ('Do I need to book strawberry picking at New House Farm?', 'No, just turn up. The farm posts on social media when the strawberries are ready.'),
            ('Are dogs allowed at New House Farm Shop?', 'Not in the shop or tea room, but you can sit with your dog on the outside patio.'),
            ('Are the sunflowers coming back at New House Farm?', 'No. The farm says the hot summers have made them struggle more each year.'),
            ('What is the nearest station to New House Farm Shop?', 'Littlehaven, about a 30-minute walk or a short cab ride.')]),
 dict(slug='charlies-farm-shop', name='Charlie’s Farm Shop', county='West Sussex', town='Bury, near Pulborough', lat=50.91, lng=-0.56,
      site='https://www.charliesfarmshop.co.uk', kind='Farm shop &amp; butchery', tags=['Butchery', 'Raw milk', 'Fish on Thursdays'],
      hook='A farm shop at Bury below the South Downs, with its own butchery, raw milk straight from the family dairy, and a fish stall every Thursday.',
      lead='Charlie’s is a shop visit rather than a farm walk. The farm’s own tip: the butchery and the raw milk.',
      boxes=[('Opening', '<strong>Tuesday to Saturday 9am to 5pm</strong>, <strong>Sunday 10am to 4pm</strong>, closed Mondays. The same hours continue into the new year.'),
             ('Raw milk', 'From the farm’s <strong>own dairy</strong>, on sale <strong>every day the shop is open</strong>.'),
             ('Fish stall', 'A mobile fish stall comes on <strong>Thursdays, 11am to 2pm</strong>.'),
             ('Dogs and children', 'Dogs <strong>aren’t allowed in the shop</strong> but can be tied up outside. Children are welcome, though there’s nothing set up specifically for them.'),
             ('Please note', 'The dairy herd and farmland <strong>aren’t open to visitors</strong>.')],
      getting='The closest station is <strong>Amberley</strong>, then a <strong>cab</strong>.',
      facts=[('Where', 'Bury, near Pulborough, West Sussex'), ('Open', 'Tue–Sat 9–5, Sun 10–4'), ('Closed', 'Mondays'), ('Fish stall', 'Thursdays 11–2'), ('Dogs', 'Tied up outside'), ('By train', 'Amberley, then cab')],
      faqs=[('Is Charlie’s Farm Shop open on Mondays?', 'No. It’s open Tuesday to Saturday 9am to 5pm and Sunday 10am to 4pm.'),
            ('When is the fish stall at Charlie’s Farm Shop?', 'Thursdays, 11am to 2pm.'),
            ('Can you buy raw milk at Charlie’s Farm Shop?', 'Yes, from the farm’s own dairy, every day the shop is open.'),
            ('Can I bring my dog to Charlie’s Farm Shop?', 'Dogs can’t come into the shop but can be tied up outside.')]),
 dict(slug='loddington-farm', name='Loddington Farm', county='Kent', town='Linton, near Maidstone', lat=51.22, lng=0.51,
      site='https://www.loddingtonfarm.co.uk', kind='Farm shop, tap &amp; PYO pumpkins', tags=['Farm trail', 'Tap', 'Pumpkins', 'Dogs welcome'],
      hook='A regenerative farm at Linton with a farm shop, the Loddington Tap, a weekend farm trail, rotating food trucks and pick-your-own pumpkins before Halloween.',
      lead='Loddington is best at the end of the week: the food trucks are there Friday to Sunday, and the farm trail opens at weekends.',
      boxes=[('Farm shop', '<strong>Monday to Saturday 9am to 5pm</strong>, <strong>Sunday 10am to 4pm</strong>, with no change planned. The café is run by <strong>Kampa Coffee</strong>, an independent business.'),
             ('The Loddington Tap', 'On the main farm, a short walk from the shop. <strong>Wednesday 4–8pm, Thursday and Friday 4–10pm, Saturday 12–10pm, Sunday 12–6pm</strong>. Closed Monday and Tuesday.'),
             ('Farm trail', 'Open at <strong>weekends</strong>, starting from the Tap.'),
             ('PYO pumpkins', '<strong>Saturday 16 to Sunday 31 October 2027</strong>. Buy tickets in advance or just turn up.'),
             ('Dogs and children', 'Both <strong>welcome across all public areas</strong> of the farm. There’s no playground.'),
             ('Don’t miss', 'The farm’s own tip: the rotating <strong>food trucks, Friday to Sunday</strong>. Check the farm’s social media for line-ups and special events.')],
      getting='Take a <strong>bus from Maidstone to Linton Crossroads</strong>, then it’s about a <strong>10-minute walk</strong> to the farm shop.',
      facts=[('Where', 'Linton, near Maidstone, Kent'), ('Shop', 'Mon–Sat 9–5, Sun 10–4'), ('Tap', 'Wed–Sun (closed Mon &amp; Tue)'), ('Farm trail', 'Weekends'), ('Pumpkins', '16–31 October 2027'), ('Dogs &amp; children', 'Welcome'), ('By bus', 'To Linton Crossroads, 10 min walk')],
      faqs=[('When is the Loddington Tap open?', 'Wednesday 4–8pm, Thursday and Friday 4–10pm, Saturday 12–10pm and Sunday 12–6pm. Closed Monday and Tuesday.'),
            ('When is pumpkin picking at Loddington Farm?', 'Saturday 16 to Sunday 31 October 2027. You can buy tickets in advance or just turn up.'),
            ('Are dogs allowed at Loddington Farm?', 'Yes, dogs and children are welcome across all public areas of the farm.'),
            ('Can you walk around Loddington Farm?', 'Yes, a farm trail is open at weekends, starting from the Loddington Tap.'),
            ('How do I get to Loddington Farm by bus?', 'Take a bus from Maidstone to Linton Crossroads, then walk about 10 minutes.')]),
 dict(slug='felderland-farm', name='Felderland PYO Farm', county='Kent', town='near Sandwich', lat=51.255, lng=1.33,
      site='https://www.felderlandfarm.com', kind='Pick-your-own fruit, tulips &amp; pumpkins', tags=['Pick your own', 'Cherries', 'Tulips', 'Pumpkins'],
      photo=('mcp-Gmail-blob-1796132300199-4fkr30.jpg', 'Ripe red cherries on a branch at Felderland, with a picker reaching into the trees behind', 'Cherry picking at Felderland', 'Photograph by Ian Jones Photography, courtesy of Felderland'),
      hook='A pick-your-own farm near Sandwich, from tulips in April through strawberries, cherries and summer fruit to a pumpkin patch in October. New fruit is coming in 2027.',
      lead='Felderland’s season runs from an Easter hunt at the end of March to pumpkins in late October. Parking and entry are free; each adult buys a punnet to go into the fruit fields.',
      boxes=[('What to pick, and when', 'Fruiting times change with the weather, but roughly: <strong>strawberries</strong> late May to early June, <strong>cherries</strong> from mid-June, <strong>plums</strong> June and July, <strong>raspberries</strong> and <strong>blackberries</strong> July and August, <strong>apples</strong> in August. Check the farm’s social media for what’s ready.'),
             ('New for 2027', '<strong>Redcurrants, blackcurrants, gooseberries, tayberries and chillies</strong>, alongside more blackberries.'),
             ('Booking', 'Only the <strong>cherries need booking</strong>; details should be up by March. Everything else is turn-up-and-pick.'),
             ('Opening', 'From <strong>1 June 2027</strong>: <strong>Tuesday to Sunday, 9am to 4pm</strong> (last entry 3.30pm). Before that: an <strong>Easter hunt</strong> at the end of March and <strong>PYO tulips</strong> in April.'),
             ('Coffee &amp; play area', 'The coffee hut moves <strong>indoors to the entrance barn</strong> for 2027, so you can stop for a takeaway coffee without picking. The play area is open too.'),
             ('Pumpkin patch', 'On in 2027, roughly <strong>16 to 31 October</strong>.'),
             ('No dogs', 'Dogs <strong>aren’t allowed anywhere on the farm</strong>, for hygiene reasons: people pick fruit straight from the plants.'),
             ('Don’t miss', 'The farm’s own tip: pick as much fresh fruit as you can, <strong>especially the cherries</strong>.')],
      getting='Take the train to <strong>Sandwich</strong>, then walk or take a cab. The farm says Deal is too far.',
      facts=[('Where', 'Near Sandwich, Kent'), ('Summer', 'From 1 June, Tue–Sun 9–4'), ('Spring', 'Easter hunt (late March), tulips (April)'), ('Booking', 'Cherries only'), ('Entry', 'Free; a punnet per adult to pick'), ('Pumpkins', 'About 16–31 October'), ('Dogs', 'Not allowed'), ('By train', 'Sandwich, then walk or cab')],
      faqs=[('When are cherries ready at Felderland?', 'Usually from mid-June, after the strawberries (late May to early June). Cherry picking needs booking, with details due by March.'),
            ('Is entry free at Felderland PYO Farm?', 'Parking and entry are free, but each adult buys a punnet to go into the fruit fields.'),
            ('Can I bring my dog to Felderland?', 'No. Dogs aren’t allowed anywhere on the farm for hygiene reasons.'),
            ('When is Felderland open in 2027?', 'From 1 June, Tuesday to Sunday 9am to 4pm (last entry 3.30pm), with an Easter hunt in late March and PYO tulips in April before that.'),
            ('Which station is nearest to Felderland?', 'Sandwich. Walk or take a cab from there.')]),
 dict(slug='quex-barn', name='Quex Barn', county='Kent', town='Birchington, Isle of Thanet', lat=51.37, lng=1.33,
      site='https://www.quexbarn.com', kind='Farm shop, butchery &amp; restaurant', tags=['Butchery', 'Restaurant', 'Fishmonger', 'Dogs welcome'],
      hook='A farm shop, butchery and restaurant on the Quex Park Estate, selling the farm’s own grass-reared beef and lamb and the estate’s veg, with a fishmonger four days a week.',
      lead='Quex Barn is open every day, all year. The farm’s own tip: the butchery, the heart of the business.',
      boxes=[('Farm shop &amp; café', '<strong>Monday and Sunday 9am to 5pm</strong>; <strong>Tuesday to Saturday 9am to 5.30pm</strong>. The same all year round.'),
             ('The restaurant', 'Breakfast and lunch <strong>daily, 9am to 3pm</strong>. It’s best to book, though they rarely turn people away.'),
             ('The butchery', 'All the meat is from <strong>their own farm</strong>, including land rented on the Quex Park Estate: <strong>grass-reared beef and lamb</strong>, plus <strong>free-range eggs</strong>. The veg comes from the estate.'),
             ('Fishmonger', 'A wet-fish counter, <strong>Wednesday to Saturday, all year</strong>.'),
             ('Dogs and children', '<strong>Dogs welcome</strong>. There’s a <strong>play area</strong> on site, and the estate’s activity centre is a five-minute walk away.')],
      getting='From <strong>Birchington-on-Sea</strong> station it’s about a <strong>15-minute walk</strong> or a <strong>5-minute cab</strong>.',
      facts=[('Where', 'Quex Park, Birchington, Kent'), ('Shop', 'Mon &amp; Sun 9–5, Tue–Sat 9–5.30'), ('Restaurant', 'Daily 9–3, best to book'), ('Fish', 'Wed–Sat'), ('Dogs', 'Welcome'), ('Children', 'Play area on site'), ('By train', 'Birchington, 15 min walk')],
      faqs=[('What are Quex Barn’s opening hours?', 'Monday and Sunday 9am to 5pm, Tuesday to Saturday 9am to 5.30pm, all year round.'),
            ('Do I need to book the restaurant at Quex Barn?', 'It’s best to book, though they rarely turn people away. Breakfast and lunch are served daily from 9am to 3pm.'),
            ('Does Quex Barn sell its own meat?', 'Yes. All the meat comes from their own farm, including grass-reared beef and lamb, plus free-range eggs.'),
            ('Are dogs allowed at Quex Barn?', 'Yes, dogs are welcome.'),
            ('Can you walk to Quex Barn from Birchington station?', 'Yes, it’s about 15 minutes on foot, or 5 minutes by cab.')]),
]
SLUGS = [f['slug'] for f in F]

# photos
for f in F:
    if not f.get('photo'): continue
    im = Image.open(TR + f['photo'][0]).convert('RGB')
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{f["slug"]}-1.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{f["slug"]}-1.webp'), quality=80)
    f['dims'] = im.size

vmap = json.loads(re.search(r'id="hub-map-data">(.*?)</script>', rd('regions/index.html'), re.S).group(1))
def nearby(f, n=3):
    import math
    def km(x): return 111.2 * math.hypot(x['lat'] - f['lat'], (x['lng'] - f['lng']) * math.cos(math.radians(f['lat'])))
    return [(x, km(x)) for x in sorted(vmap, key=km)[:n]]

TPL = rd('v/greyfriars-vineyard.html')
SEAL = re.search(r'<p class="verified-note">(.*?)</a></p>', TPL, re.S).group(1)
SEAL = re.sub(r'<a href="[^"]*" title="[^"]*">', '', SEAL)
SEAL = SEAL.replace('Estate-verified · October 2026', f'Checked with the farm · {MONTH}')
NOTE = f'<p class="verified-note"><a href="/farms/" title="How we check farm details">{SEAL}</a></p>'
assert 'Checked with the farm' in NOTE

def sub1(pat, rep, s, flags=0):
    s2, k = re.subn(pat, lambda m: rep, s, count=1, flags=flags); assert k == 1, pat; return s2

def head(t, title, desc, canon, img=None):
    t = sub1(r'<title>.*?</title>', f'<title>{title}</title>', t, re.S)
    t = sub1(r'<meta content="[^"]*" name="description"/>', f'<meta content="{desc}" name="description"/>', t)
    t = sub1(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{canon}" rel="canonical"/>', t)
    for p in ('og:title', 'twitter:title'):
        t = re.sub(rf'<meta content="[^"]*" (property|name)="{p}"/>', lambda m: f'<meta content="{title}" {m.group(1)}="{p}"/>', t)
    for p in ('og:description', 'twitter:description'):
        t = re.sub(rf'<meta content="[^"]*" (property|name)="{p}"/>', lambda m: f'<meta content="{desc}" {m.group(1)}="{p}"/>', t)
    t = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{canon}" property="og:url"/>', t)
    if img: t = re.sub(r'<meta content="[^"]*" (property="og:image"|name="twitter:image")/>', lambda m: f'<meta content="{img}" {m.group(1)}/>', t)
    return t

def page(f):
    s = f['slug']; canon = f'{BASE}/farms/{s}'
    phero = ''
    if f.get('photo'):
        w, h = f['dims']
        phero = (f'<div class="phero"><picture><source srcset="../img/{s}-1.webp" type="image/webp"><img src="../img/{s}-1.jpg" alt="{html.escape(f["photo"][1])}" '
                 f'loading="lazy" width="{w}" height="{h}"></picture><div class="phcap">{f["photo"][2]} · {f["photo"][3]}</div></div>\n')
    boxes = ''.join(f'<div class="estate-answer"><span>Confirmed by the farm</span><h3>{hd}</h3><p>{p}</p></div>\n' for hd, p in f['boxes'])
    faqs = ''.join(f'<div class="fq"><h3>{q}</h3><p>{a}</p></div>' for q, a in f['faqs'])
    facts = '<div><dt>Type</dt><dd>' + f['kind'] + '</dd></div>' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in f['facts'])
    nv = nearby(f)
    pair = ('<div class="sec"><h2>Make a day of it</h2><p class="verified-lead">The nearest vineyards in our guide. Check each one’s opening before you go.</p><ul class="near">'
            + ''.join(f'<li><a href="{x["h"]}">{x["n"]}</a> <span>{x["t"]} · about {max(1, round(d/1.609))} miles</span></li>' for x, d in nv) + '</ul></div>')
    others = [o for o in F if o['county'] == f['county'] and o is not f]
    also = ('<div class="sec"><h2>More farms in ' + f['county'] + '</h2><ul class="near">'
            + ''.join(f'<li><a href="/farms/{o["slug"]}">{o["name"]}</a> <span>{o["town"]}</span></li>' for o in others)
            + '<li><a href="/farms/">All farm shops &amp; pick-your-own</a></li></ul></div>')
    main = f'''<main id="main">
<div class="wrap">
<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <a href="/farms/">Farms</a> <i>/</i> <span aria-current="page">{f["name"]}</span></nav>
<article>
<div class="lhead">
<p class="eyebrow">{f["kind"]} · {f["county"]}</p>
<h1>{f["name"]}</h1>
<p class="lmeta">{f["town"]} · {f["county"]}</p>
{NOTE}
<p class="lhook">{f["hook"]}</p>
</div>
{phero}<div class="cols">
<div>
<div class="sec">
<h2>The visit</h2>
<p class="verified-lead">{f["lead"]}</p>
{boxes}<div class="visit"><div class="lbl">Getting there</div><p>{f["getting"]}</p></div>
<a class="btn" href="{f["site"]}" rel="noopener">Visit {poss(f["name"])} website →</a>
</div>
<div class="sec">
<h2>Common questions</h2>
{faqs}
</div>
</div>
<div>
<div class="sec">
<h2>At a glance</h2>
<dl class="facts">{facts}</dl>
</div>
{pair}
{also}
</div>
</div>
</article>
</div>
</main>'''
    biz = {'@context': 'https://schema.org', '@type': 'Store', 'name': plain(f['name']), 'description': plain(f['hook']),
           'address': {'@type': 'PostalAddress', 'addressLocality': plain(f['town']), 'addressRegion': f['county'], 'addressCountry': 'GB'},
           'publicAccess': True, 'subjectOf': {'@type': 'WebPage', 'url': canon}, 'sameAs': [f['site']]}
    if f.get('photo'): biz['image'] = f'{BASE}/img/{s}-1.jpg'
    ld = [biz,
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Vineyards', 'item': BASE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Farm shops & pick-your-own', 'item': BASE + '/farms/'},
              {'@type': 'ListItem', 'position': 3, 'name': plain(f['name']), 'item': canon}]},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
              {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in f['faqs']]}]
    title = f'{f["name"]}, {f["town"].split(",")[0].replace("near ", "")}: visiting guide'
    if len(plain(title)) > 60: title = f'{f["name"]}: visiting guide'
    desc = plain(f['hook'])
    if len(desc) > 155: desc = desc[:desc.rfind(' ', 0, 150)].rstrip(',.') + '.'
    desc = html.escape(desc, quote=True)
    t = head(TPL, title, desc, canon, f'{BASE}/img/{s}-1.jpg' if f.get('photo') else None)
    t = sub1(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', t, re.S)
    t = sub1(r'<main id="main">.*?</main>', main, t, re.S)
    left = [l for l in t.split('\n') if 'reyfriars' in l]; assert not left, (s, [l[:160] for l in left])
    return t

for f in F: wr(f'farms/{f["slug"]}.html', page(f))

# ---------- hub ----------
CAL = [('Late March', 'Easter hunt', 'felderland-farm'), ('April', 'PYO tulips', 'felderland-farm'),
       ('Late May–June', 'PYO strawberries', 'felderland-farm'), ('June', 'PYO strawberries (turn up)', 'new-house-farm-shop'),
       ('Mid-June', 'PYO cherries (book)', 'felderland-farm'), ('July–August', 'Raspberries, blackberries', 'felderland-farm'),
       ('October', 'Apple swap', 'trenchmore-farm'), ('16–31 October', 'PYO pumpkins', 'loddington-farm'),
       ('16–31 October', 'Pumpkin patch', 'felderland-farm'), ('Early December', 'Christmas tree weekender', 'new-house-farm-shop')]
NAME = {f['slug']: f['name'] for f in F}
cards = ''
for f in F:
    nv = nearby(f, 1)[0][0]
    tags = ''.join(f'<span class="tag on">{x}</span>' for x in f['tags'])
    cards += (f'<a class="card" href="/farms/{f["slug"]}">\n<div class="ctrail">{f["county"]}</div>\n<div class="cname">{f["name"]}</div>\n'
              f'<div class="ctown">{f["town"]}</div>\n<div class="tags">{tags}</div>\n<p class="chook">{f["kind"]}. Nearest vineyard: {nv["n"]}.</p>\n</a>\n')
cal = ''.join(f'<div><dt>{w}</dt><dd>{e} · <a href="/farms/{s}">{NAME[s]}</a></dd></div>' for w, e, s in CAL)
hub_main = f'''<main id="main">
<div class="wrap">
<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <span aria-current="page">Farms</span></nav>
<article>
<div class="lhead">
<p class="eyebrow">Sussex &amp; Kent</p>
<h1>Farm shops &amp; pick-your-own near the vineyards</h1>
{NOTE}
<p class="lhook">Six farms we’ve checked directly with the people who run them: where to pick cherries in June, buy raw milk on a Sunday, or walk a farmyard before a taproom pint. Each page lists the nearest vineyards, so you can make a day of it.</p>
</div>
<div class="sec">
<h2>The farms</h2>
<div class="grid">
{cards}</div>
</div>
<div class="cols">
<div>
<div class="sec">
<h2>Through the year</h2>
<p class="verified-lead">Dates the farms gave us. Fruit depends on the weather, so check each farm’s social media before you set off.</p>
<dl class="facts">{cal}</dl>
</div>
</div>
<div>
<div class="sec">
<h2>How we check</h2>
<p>Every detail on these pages comes from the farm itself, by email, and is marked “Confirmed by the farm”. Nobody pays to be included. If something has changed, tell us and we’ll fix it.</p>
<p><a href="/about">About Thatch &amp; Trail →</a></p>
</div>
</div>
</div>
</article>
</div>
</main>'''
hub_ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Farm shops & pick-your-own near the vineyards', 'url': BASE + '/farms/',
           'hasPart': [{'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])} for f in F]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Vineyards', 'item': BASE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Farm shops & pick-your-own', 'item': BASE + '/farms/'}]}]
t = head(TPL, 'Farm Shops &amp; Pick Your Own in Sussex &amp; Kent', 'Six farm shops and pick-your-own farms in Sussex and Kent, checked with the farms: hours, PYO seasons, dogs, trains and the nearest vineyards.', BASE + '/farms/')
t = sub1(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(hub_ld, ensure_ascii=False) + '</script>', t, re.S)
t = sub1(r'<main id="main">.*?</main>', hub_main, t, re.S)
wr('farms/index.html', t)

# ---------- sitewide links ----------
n_nav = n_foot = 0
for p in glob.glob(os.path.join(SITE, '**/*.html'), recursive=True):
    s = open(p, encoding='utf-8').read(); o = s
    if 'href="/farms/">Farm shops' not in s:
        s = s.replace('<a href="/verified">Estate-verified</a><a class="mnav-cta"', '<a href="/verified">Estate-verified</a><a href="/farms/">Farm shops &amp; PYO</a><a class="mnav-cta"', 1)
        s = s.replace('<li><a href="/verified">Estate-verified badge</a></li></ul></div>', '<li><a href="/verified">Estate-verified badge</a></li><li><a href="/farms/">Farm shops &amp; pick-your-own (new)</a></li></ul></div>', 1)
    if s != o:
        n_nav += 'Farm shops &amp; PYO' in s; n_foot += 'pick-your-own (new)' in s
        open(p, 'w', encoding='utf-8').write(s)
print('links added: menu', n_nav, 'footer', n_foot)

# sitemap
sm = rd('sitemap.xml')
add = ''
for u, pr in [('/farms/', '0.8')] + [(f'/farms/{x}', '0.7') for x in SLUGS]:
    if f'<loc>{BASE}{u}</loc>' not in sm:
        add += f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n'
wr('sitemap.xml', sm.replace('</urlset>', add + '</urlset>'))

# llms.txt
ll = rd('llms.txt')
if '/farms/' not in ll:
    ll = ll.rstrip('\n') + '\n\n## Farm shops & pick-your-own (December 2026, checked with each farm)\n- [All farms](https://thatchandtrail.com/farms/)\n' + \
         ''.join(f'- [{plain(f["name"])}](https://thatchandtrail.com/farms/{f["slug"]}): {plain(f["hook"])}\n' for f in F)
    wr('llms.txt', ll)
print('done', len(F), 'farm pages')
