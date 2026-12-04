# v46 (4 Dec 2026, Wren): today's confirmed replies.
# - New farm pages: Drewton's (South Cave, East Yorkshire), Kenyon Hall Farm (Croft, Warrington), The Macs Farm (Ditchling, East Sussex), added to the /farms/ hub
# Facts come only from each farm's own email to Thatch & Trail, plus addresses from their own websites. No prices.
# Not added: Durleighmarsh Farm (asked not to be included; no page exists).
import os, re, json, html, math
from PIL import Image, ImageOps

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://thatchandtrail.com'
TODAY = '2026-12-04'
TR = '/root/.claude/projects/-home-claude/81e7af74-fe07-5530-8ef7-84a85812507e/tool-results/'

def rd(p): return open(os.path.join(SITE, p), encoding='utf-8').read()
def wr(p, s):
    fp = os.path.join(SITE, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(s)
def plain(s): return html.unescape(re.sub(r'<[^>]+>', '', s))
def poss(n):
    if plain(n).endswith('’s'): return n
    return n + ('’' if plain(n).endswith('s') else '’s')
def sub1(pat, rep, s, flags=0):
    s2, k = re.subn(pat, lambda m: rep, s, count=1, flags=flags); assert k == 1, pat; return s2

def phero(slug, dims, alt, cap, credit, up='../'):
    w, h = dims
    return (f'<div class="phero"><picture><source srcset="{up}img/{slug}-1.webp" type="image/webp"><img src="{up}img/{slug}-1.jpg" alt="{html.escape(alt)}" '
            f'loading="lazy" width="{w}" height="{h}"></picture><div class="phcap">{cap} · {credit}</div></div>\n')

def head(t, title, desc, canon, img=None):
    t = sub1(r'<title>.*?</title>', f'<title>{title}</title>', t, re.S)
    t = sub1(r'<meta content="[^"]*" name="description"/>', f'<meta content="{desc}" name="description"/>', t)
    t = sub1(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{canon}" rel="canonical"/>', t)
    for pr in ('og:title', 'twitter:title'):
        t = re.sub(rf'<meta content="[^"]*" (property|name)="{pr}"/>', lambda m: f'<meta content="{title}" {m.group(1)}="{pr}"/>', t)
    for pr in ('og:description', 'twitter:description'):
        t = re.sub(rf'<meta content="[^"]*" (property|name)="{pr}"/>', lambda m: f'<meta content="{desc}" {m.group(1)}="{pr}"/>', t)
    t = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{canon}" property="og:url"/>', t)
    if img: t = re.sub(r'<meta content="[^"]*" (property="og:image"|name="twitter:image")/>', lambda m: f'<meta content="{img}" {m.group(1)}/>', t)
    return t

FLBL = {'C': 'Confirmed by the farm', 'S': 'From their website'}
vmap = json.loads(re.search(r'id="hub-map-data">(.*?)</script>', rd('regions/index.html'), re.S).group(1))
def nearby(f, n=3):
    def km(x): return 111.2 * math.hypot(x['lat'] - f['lat'], (x['lng'] - f['lng']) * math.cos(math.radians(f['lat'])))
    return [(x, km(x)) for x in sorted(vmap, key=km)[:n]]

FTPL = rd('farms/loddington-farm.html')
NOTE = re.search(r'<p class="verified-note">.*?</p>', FTPL, re.S).group(0)
assert 'Checked with the farm' in NOTE

def fpage(f):
    s = f['slug']; canon = f'{BASE}/farms/{s}'
    boxes = ''.join(f'<div class="estate-answer"><span>{FLBL[t]}</span><h3>{hd}</h3><p>{p}</p></div>\n' for t, hd, p in f['boxes'])
    faqs = ''.join(f'<div class="fq"><h3>{q}</h3><p>{a}</p></div>' for q, a in f['faqs'])
    facts = '<div><dt>Type</dt><dd>' + f['kind'] + '</dd></div>' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in f['facts'])
    nv = nearby(f)
    ph = phero(s, f['dims'], *f['photo'][1:]) if f.get('photo') else ''
    getting = f'<div class="visit"><div class="lbl">Getting there</div><p>{f["getting"]}</p></div>\n' if f.get('getting') else ''
    pair = ('<div class="sec"><h2>Make a day of it</h2><p class="verified-lead">The nearest vineyards in our guide. Check each one’s opening before you go.</p><ul class="near">'
            + ''.join(f'<li><a href="{x["h"]}">{x["n"]}</a> <span>{x["t"]} · about {max(1, round(d/1.609))} mile{'' if max(1, round(d/1.609)) == 1 else 's'}</span></li>' for x, d in nv) + '</ul></div>')
    also = '<div class="sec"><h2>More farms</h2><ul class="near"><li><a href="/farms/">All farm shops &amp; pick-your-own</a></li></ul></div>'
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
{ph}<div class="cols">
<div>
<div class="sec">
<h2>The visit</h2>
<p class="verified-lead">{f["lead"]}</p>
{boxes}{getting}<a class="btn" href="{f["site"]}" rel="noopener">Visit {poss(f["name"])} website →</a>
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
    ld = [{'@context': 'https://schema.org', '@type': 'Store', 'name': plain(f['name']), 'description': plain(f['hook']),
           'address': {'@type': 'PostalAddress', 'addressLocality': plain(f['town']), 'addressRegion': f['county'], 'addressCountry': 'GB'},
           'publicAccess': True, 'subjectOf': {'@type': 'WebPage', 'url': canon}, 'sameAs': [f['site']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Vineyards', 'item': BASE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Farm shops & pick-your-own', 'item': BASE + '/farms/'},
              {'@type': 'ListItem', 'position': 3, 'name': plain(f['name']), 'item': canon}]},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
              {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in f['faqs']]}]
    title = f'{f["name"]}, {f["place"]}: visiting guide'
    desc = plain(f['hook'])
    if len(desc) > 155: desc = desc[:desc.rfind(' ', 0, 150)].rstrip(',.') + '.'
    desc = html.escape(desc, quote=True)
    if f.get('photo'): ld[0]['image'] = f'{BASE}/img/{s}-1.jpg'
    t = head(FTPL, title, desc, canon, f'{BASE}/img/{s}-1.jpg' if f.get('photo') else None)
    t = sub1(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', t, re.S)
    t = sub1(r'<main id="main">.*?</main>', main, t, re.S)
    assert 'oddington' not in t, [l[:160] for l in t.split('\n') if 'oddington' in l]
    return t


FARMS = [
 # Ben Richardson (marketing), email of 4 Dec 2026, with the photo attached ("See attached a suitable image"). Address from Katie Taylor's signature in the same email.
 dict(slug='drewtons', name='Drewton’s', county='East Yorkshire', town='The Drewton Estate, South Cave', place='South Cave', lat=53.785, lng=-0.605,
      site='https://www.drewtons.co.uk', kind='Farm shop, restaurant &amp; estate walks', tags=['Restaurant', 'Butchery', 'Walks', 'Cottages'],
      photo=('drewtons', 'A smiling member of the Drewton’s team holding a crate of potatoes, carrots, leeks, cabbages and cauliflower outside the farm shop and Kitchen', 'Fresh veg outside the farm shop', 'Photograph courtesy of Drewton’s'),
      hook='A farm shop, restaurant, delicatessen and butchery on the Drewton Estate near South Cave, showcasing produce from over 370 local Yorkshire businesses, with public walking paths across the estate.',
      lead='Drewton’s is open every day apart from a few days over Christmas and New Year. The estate’s own tip: the local flavour, from over 370 Yorkshire businesses.',
      boxes=[('C', 'Farm shop hours', '<strong>Monday to Saturday 9am–5pm</strong> and <strong>Sundays 9am–4pm</strong>, bank holidays included. Over the festive period it’s <strong>closed 25, 26 and 27 December and 1 January</strong>.'),
             ('C', 'The restaurant', '<strong>Monday to Saturday 9am–5pm</strong>, last orders <strong>4:15pm</strong>. <strong>Sundays 9am–4pm</strong>, last orders <strong>3:15pm</strong>. Children get <strong>colouring-in menus</strong>, and <strong>dogs have their own menu</strong> to choose from.'),
             ('C', 'Walks', 'The <strong>public walking paths are open to the public</strong>. The main walk takes about <strong>1.5 to 2 hours</strong>.'),
             ('C', 'Staying over', 'There are self-catering cottages on the estate, booked <strong>through Drewton’s own website</strong>.'),
             ('C', 'Don’t miss', '“If there’s one thing not to miss, it’s the local flavour. Every corner of Drewton’s showcases the best of Yorkshire, with products and produce from <strong>over 370 local businesses</strong> across our Farm Shop, Restaurant, Delicatessen, Butchery and Events Venue.”')],
      getting='Drewton’s is just outside South Cave, and the farm says <strong>public transport is next to none</strong>, so plan to come by car. (Confirmed by the farm.)',
      facts=[('Where', 'The Drewton Estate, South Cave, East Riding of Yorkshire'), ('Farm shop', 'Mon–Sat 9am–5pm; Sun 9am–4pm'), ('Restaurant', 'Last orders 4:15pm (Sun 3:15pm)'),
             ('Christmas', 'Closed 25–27 December and 1 January'), ('Main walk', 'About 1.5 to 2 hours'), ('Dogs', 'Their own menu in the restaurant'), ('Without a car', 'Public transport is next to none')],
      faqs=[('When is Drewton’s farm shop open?', 'Monday to Saturday 9am to 5pm and Sundays 9am to 4pm, bank holidays included. It’s closed on 25, 26 and 27 December and 1 January.'),
            ('What time does the restaurant at Drewton’s stop serving?', 'At 4:15pm Monday to Saturday and 3:15pm on Sundays.'),
            ('Are dogs welcome at Drewton’s?', 'Dogs have their own menu to choose from in the restaurant.'),
            ('Can you walk at Drewton’s?', 'Yes. The public walking paths are open to the public, and the main walk takes about 1.5 to 2 hours.'),
            ('Can you get to Drewton’s by public transport?', 'The farm says public transport is next to none, as it’s slightly out of the way of South Cave, so it’s best by car.')],
      cal=[]),
 # KHF Farm Shop, email of 4 Dec 2026 ("Feel free to lift any [photos] from our website or socials" — none could be fetched this run). Address from kenyonhall.co.uk.
 dict(slug='kenyon-hall-farm', name='Kenyon Hall Farm', county='Cheshire', town='Winwick Lane, Croft, Warrington', place='Croft', lat=53.443, lng=-2.565,
      site='https://www.kenyonhall.co.uk', kind='Pick-your-own, farm shop &amp; seasonal events', tags=['Pick your own', 'Maize maze', 'Pumpkins', 'Dogs welcome'],
      photo=None,
      hook='A family farm at Croft near Warrington, with fruit and veg picking in summer, a maize maze, sunflowers, a Pumpkin Festival in autumn, Winter Welly Walks and a plant centre.',
      lead='Kenyon Hall is busy all year, from Welly Walks in winter to pumpkins in autumn. Everything except the Welly Walks needs a ticket, so book ahead. The farm’s own tip: the Plant Centre.',
      boxes=[('C', 'The year at Kenyon Hall', 'The plan for 2027: <strong>Winter Welly Walks</strong> in January and February, the <strong>Easter Egg Hunt</strong>, <strong>fruit and veg picking from June to August</strong>, the <strong>maize maze</strong> in July and August, <strong>sunflowers in August</strong> and the <strong>Pumpkin Festival</strong> in September and October.'),
             ('C', 'Booking', '<strong>All of these need tickets except the Welly Walks</strong>. Fruit picking tickets are released <strong>24–48 hours in advance</strong>.'),
             ('C', 'Junior Farmers Club', 'For ages <strong>4–11</strong>. It runs <strong>most weekends and school holidays</strong>.'),
             ('C', 'Dogs', 'Dogs are <strong>allowed everywhere, including the café</strong>, except the <strong>farm shop</strong> and the <strong>fruit fields</strong>.'),
             ('C', 'Don’t miss', 'The <strong>Plant Centre</strong>, which the farm calls a hidden gem, especially if you’re visiting in <strong>spring</strong>.')],
      getting='The farm says it’s <strong>very difficult to reach without a car</strong>. (Confirmed by the farm.)',
      facts=[('Where', 'Winwick Lane, Croft, Warrington'), ('Picking', 'Fruit and veg, June to August'), ('Tickets', 'Needed for everything except Welly Walks'),
             ('Fruit picking tickets', 'Released 24–48 hours ahead'), ('Junior Farmers Club', 'Ages 4–11'), ('Dogs', 'Not in the farm shop or fruit fields'), ('Without a car', 'Very difficult')],
      faqs=[('Do you need to book at Kenyon Hall Farm?', 'Yes, everything needs a ticket except the Winter Welly Walks. Fruit picking tickets are released 24 to 48 hours in advance.'),
            ('When is fruit picking at Kenyon Hall Farm?', 'Fruit and veg picking runs from June to August.'),
            ('When is the Pumpkin Festival at Kenyon Hall?', 'In September and October.'),
            ('Are dogs allowed at Kenyon Hall Farm?', 'Yes, everywhere including the café, but not in the farm shop or the fruit fields.'),
            ('What age is the Junior Farmers Club for?', 'Ages 4 to 11. It runs most weekends and school holidays.')],
      cal=[('January–February', 1.5, 'Winter Welly Walks'), ('Easter', 4.0, 'Easter Egg Hunt'), ('June–August', 6.05, 'Fruit and veg picking'),
           ('July–August', 7.0, 'Maize maze'), ('August', 8.0, 'Sunflowers'), ('September–October', 9.5, 'Pumpkin Festival')]),
 # Stevie Glover-Banks (Camping Co-ordinator), emails of 4 Dec 2026. Photos attached were too large to download this run, so none used. Address from themacsfarm.co.uk.
 dict(slug='the-macs-farm', name='The Macs Farm', county='East Sussex', town='Common Lane, Ditchling', place='Ditchling', lat=50.945, lng=-0.113,
      site='https://themacsfarm.co.uk', kind='Egg shack, camping &amp; farm events', tags=['Eggs', 'Chickens', 'Camping', 'Events'],
      photo=None,
      hook='A family-friendly farm at Ditchling with an egg shack open six mornings a week, chickens to meet and feed, the Wild Woods, Crazy Footgolf, camping and summer events.',
      lead='The egg shack is open all year. The Nest Box Bar, Mac Shack and events run from mid-May to the end of August. The farm’s own tip: meet and feed the chickens.',
      boxes=[('C', 'The egg shack', '<strong>Monday to Saturday, 9am–12pm</strong>, the same <strong>all year round</strong> (closed some days over Christmas and New Year).'),
             ('C', 'Nest Box Bar and Mac Shack', 'Usually open from <strong>mid-May until the end of August</strong>. In the summer season they usually open <strong>Friday 5pm–10pm</strong>, <strong>Saturday 8:30am–10pm</strong> and <strong>Sunday 8:30am–4pm</strong>, plus selected midweeks. The 2027 days and hours are being finalised, so check the farm’s website.'),
             ('C', 'Day visits', 'There are <strong>many free entry dates</strong> over the season, when visitors are welcome to <strong>Meet the Chickens</strong>, enjoy the <strong>Wild Woods</strong> or play <strong>Crazy Footgolf</strong>.'),
             ('C', 'Events in 2027', 'Tickets go on general sale on <strong>27 January 2027</strong>; book ahead, as they sell out. <strong>The Mac’s Farm Summer Opening Party</strong> 22 May, <strong>The Big Bank Holiday Barn Dance</strong> 29 May, <strong>Rum &amp; Reggae</strong> 17 July, <strong>Caught Up In The Country</strong> 7 August and the <strong>Wild Weekender</strong> 28–29 August.'),
             ('C', 'Don’t miss', 'The farm itself: <strong>meeting and feeding the chickens</strong> is a must, and leave time for the food, live music and atmosphere of one of the events. “It’s so much more than just camping!”')],
      getting='The nearest stations are <strong>Hassocks</strong> and <strong>Burgess Hill</strong>. Some people walk from either (Hassocks has better pavements), but ideally take a taxi from the station; it’s easier to get one at Burgess Hill. (Confirmed by the farm.)',
      facts=[('Where', 'Common Lane (B2112), Ditchling'), ('Egg shack', 'Mon–Sat 9am–12pm, all year'), ('Bar &amp; Mac Shack', 'Mid-May to end of August'),
             ('Events', 'On sale 27 January 2027; book ahead'), ('Free entry', 'Many dates over the season'), ('By train', 'Hassocks or Burgess Hill, then taxi')],
      faqs=[('When is the egg shack at The Macs Farm open?', 'Monday to Saturday, 9am to 12pm, all year round, apart from some days over Christmas and New Year.'),
            ('When does the Nest Box Bar open at The Macs Farm?', 'Usually from mid-May until the end of August, typically Friday evenings, Saturdays and Sundays plus selected midweeks. The 2027 schedule is being finalised.'),
            ('Can you visit The Macs Farm for the day?', 'Yes, on the many free entry dates over the season you can Meet the Chickens, enjoy the Wild Woods or play Crazy Footgolf.'),
            ('When do tickets for The Macs Farm events go on sale?', 'On 27 January 2027. It’s best to book ahead, as events sell out.'),
            ('Which station is nearest to The Macs Farm?', 'Hassocks or Burgess Hill. Ideally take a taxi from the station; it’s easier to get one at Burgess Hill.')],
      cal=[('27 January', 1.27, 'Event tickets on sale · Macs Farm'), ('22 May', 5.22, 'Summer Opening Party'), ('28–29 August', 8.281, 'Wild Weekender')]),
]

def save_drewtons(f):
    im = ImageOps.exif_transpose(Image.open(TR + 'mcp-Gmail-blob-1796400871918-hre2vd.jpg')).convert('RGB')
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{f["slug"]}-1.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{f["slug"]}-1.webp'), quality=80)
    return im.size
for f in FARMS:
    if f['photo']: f['dims'] = save_drewtons(f)
    wr(f'farms/{f["slug"]}.html', fpage(f))
print('farm pages', len(FARMS))

# ---------- farms hub ----------
p = 'farms/index.html'; s = rd(p)
new_f = [f for f in FARMS if f'/farms/{f["slug"]}"' not in s]
if new_f:
    m = re.search(r'<h2>The farms</h2>\n<div class="grid">\n(.*?)</div>\n</div>', s, re.S)
    add = ''
    for f in new_f:
        nv = nearby(f, 1)[0][0]
        tags = ''.join(f'<span class="tag on">{x}</span>' for x in f['tags'])
        add += (f'<a class="card" href="/farms/{f["slug"]}">\n<div class="ctrail">{f["county"]}</div>\n<div class="cname">{f["name"]}</div>\n'
                f'<div class="ctown">{f["town"]}</div>\n<div class="tags">{tags}</div>\n<p class="chook">{f["kind"]}. Nearest vineyard: {nv["n"]}.</p>\n</a>\n')
    s = s[:m.end(1)] + add + s[m.end(1):]
    ORDER = {'Last Saturday of the month': 0, '16 January': 1.16, 'Late March': 3.2, 'April': 4, '10–11 April': 4.1, 'Late May–June': 5.8, 'June': 6,
             '12 June–end of October': 6.12, '26–27 June': 6.26, 'Mid-June': 6.5, 'Late June–late July': 6.9, 'July–August': 7, 'August': 8.05,
             '14–15 August': 8.14, '28–29 August': 8.28, '18–19 September': 9.18, 'From 2 October': 10.0, '2–3 October': 10.02, 'October': 10.1,
             'October half term': 10.5, '16–31 October': 10.6, 'Early December': 12}
    m = re.search(r'(<h2>Through the year</h2>.*?<dl class="facts">)(.*?)(</dl>)', s, re.S)
    rows = [(ORDER[re.search(r'<dt>(.*?)</dt>', r).group(1)], i, r) for i, r in enumerate(re.findall(r'<div><dt>.*?</dd></div>', m.group(2)))]
    for f in new_f:
        for w, k, ev in f['cal']:
            ev = ev.replace(' · Macs Farm', '')
            rows.append((k, 100 + len(rows), f'<div><dt>{w}</dt><dd>{ev} · <a href="/farms/{f["slug"]}">{f["name"]}</a></dd></div>'))
    rows.sort()
    s = s[:m.start(2)] + ''.join(r for _, _, r in rows) + s[m.end(2):]
    for a, b in (('<p class="eyebrow">Sussex, Kent, Surrey &amp; Bucks</p>', '<p class="eyebrow">From Sussex to Yorkshire</p>'),
                 ('Ten farms we’ve checked', 'Thirteen farms we’ve checked'),
                 ('Farm Shops &amp; Pick Your Own in the South East', 'Farm Shops &amp; Pick Your Own in England'),
                 ('Ten farm shops and pick-your-own farms in Sussex, Kent, Surrey and Bucks, checked with the farms', 'Thirteen farm shops and pick-your-own farms from Sussex to Yorkshire, checked with the farms')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))

p = 'index.html'; s = rd(p)
s = s.replace('Ten farms in Sussex, Kent, Surrey and Buckinghamshire', 'Thirteen farms from Sussex to Yorkshire').replace('See all ten farms', 'See all thirteen farms')
wr(p, s)

# ---------- sitemap + llms.txt ----------
p = 'sitemap.xml'; s = rd(p)
urls = [f'/farms/{f["slug"]}' for f in FARMS]
add = ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n'
              for u in urls if f'<loc>{BASE}{u}</loc>' not in s)
s = s.replace('</urlset>', add + '</urlset>')
for u in ('/', '/farms/'):
    s = re.sub(rf'(<loc>{re.escape(BASE + u)}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
wr(p, s)

p = 'llms.txt'; s = rd(p)
for f in FARMS:
    if f['slug'] not in s:
        line = f'- [{plain(f["name"])}]({BASE}/farms/{f["slug"]}): {plain(f["hook"])}\n'
        last = list(re.finditer(r'- \[[^\]]+\]\(https://thatchandtrail\.com/farms/[a-z-]+\)[^\n]*\n', s))[-1]
        s = s[:last.end()] + line + s[last.end():]
wr(p, s)
print('done')
