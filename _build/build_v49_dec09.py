# v49 (9 Dec 2026, Wren): today's confirmed replies.
# - New farm pages: The Balloon Tree (Gate Helmsley, York; Nicola White, 9 Dec), Silcocks Farm (Tenterden, Kent; Hannah, 8 Dec),
#   Goodwood Farm Shop (Chichester; Jade Callan, 8 Dec). Added to the /farms/ hub.
# Facts come only from each business's own email to Thatch & Trail. No prices, so the Balloon Tree's farm entry fee is left out.
# Photos: The Balloon Tree's breakfast photo and Silcocks' aerial photo, both sent by the farms. Goodwood's photo (14 MB) was over the
# download limit this run, so that page has no photo yet.
# Not added: This Art of Mine peony days (still no address), West Lea Farm Shop (asked to be contacted again in January).
# Reuses the page builder from build_v46_dec04.py (everything above its FARMS list).
import os, re, json, html
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE, SITE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE'], g['SITE']
TODAY = '2026-12-09'
TR = '/root/.claude/projects/-home-claude/b9492733-ce19-5239-971a-2fd25e2fe7bc/tool-results/'

def save(srcfile, name, maxw=1600):
    im = ImageOps.exif_transpose(Image.open(TR + srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size

FARMS = [
 dict(slug='the-balloon-tree', name='The Balloon Tree', county='North Yorkshire', town='A166, Gate Helmsley, York', place='Gate Helmsley', lat=53.985, lng=-0.93,
      site='https://www.theballoontree.co.uk', kind='Farm shop, café &amp; pick-your-own', tags=['Pick your own', 'Café', 'Bakery', 'Dogs welcome'],
      photo=('mcp-Gmail-blob-1796833253497-x8a5pq.jpg', 'A diner cutting into a full English breakfast of sausages, bacon, black pudding, hash browns, mushrooms, beans and a grilled tomato on a coral plate', 'The Chef’s Breakfast in the café', 'Photograph courtesy of The Balloon Tree'),
      hook='A farm shop and café on the A166 between Gate Helmsley and Stamford Bridge near York, with pick-your-own fruit in summer, a pumpkin patch in autumn, an in-house bakery and a children’s playground open all year.',
      lead='The café is open every day, and the playground is open all year. The farm’s own tip for a first visit: the Chef’s Breakfast, or one of Baker Simon’s roulades.',
      boxes=[('C', 'Pick your own', 'There’s <strong>no need to book</strong> or buy tickets in advance for pick-your-own. Just turn up.'),
             ('C', 'Which fruit when', '<strong>Raspberries and blueberries</strong> are usually ready towards the <strong>end of July</strong>. The various <strong>currants</strong> can start in <strong>June</strong> and carry on through to <strong>August</strong>. The farm doesn’t give month-by-month dates, because the timings are <strong>very weather dependent</strong> and nature decides when the fruit is ready.'),
             ('C', 'The café and playground', 'The café is open <strong>daily, 9am to 4.30pm</strong>, with breakfast in the mornings, a main menu through the day and cakes and bakes from the farm’s own bakery, headed up by Simon. The <strong>children’s playground</strong> is in the Café Garden and is <strong>open all year round</strong>.'),
             ('C', 'Dogs', 'Dogs are welcome in the <strong>Café Garden</strong>, but <strong>not inside the Farm Shop or Café buildings</strong>. They’re also welcome in the <strong>pumpkin patch in September and October</strong>, and there’s a <strong>dedicated, fenced field</strong> where they can have some time off the lead.'),
             ('C', 'Don’t miss', 'The <strong>Chef’s Breakfast</strong> in the café or, for a sweet tooth, one of <strong>Baker Simon’s roulades</strong> from the in-house bakery.')],
      getting='The nearest bus stop is in <strong>Gate Helmsley</strong>, about a <strong>5 to 10 minute walk</strong>. The next stop is <strong>Stamford Bridge</strong>, about a <strong>20 to 25 minute walk</strong>. Buses run from York, but the farm recommends checking the current timetable before you travel. (Confirmed by the farm.)',
      facts=[('Where', 'A166, between Gate Helmsley and Stamford Bridge, near York'), ('Café', 'Daily, 9am to 4.30pm'), ('Pick your own', 'No booking needed'),
             ('Raspberries and blueberries', 'Usually from late July'), ('Playground', 'Open all year'), ('Dogs', 'Café Garden, pumpkin patch and a fenced field'), ('By bus', 'Gate Helmsley stop, 5 to 10 minutes’ walk')],
      faqs=[('Do you need to book pick-your-own at The Balloon Tree?', 'No. There’s no need to book or buy tickets in advance, you can just turn up.'),
            ('When are raspberries and blueberries ready at The Balloon Tree?', 'Usually towards the end of July. Currants can start in June and carry on through to August. It’s very weather dependent, so the farm doesn’t give set dates.'),
            ('Are dogs allowed at The Balloon Tree?', 'Dogs are welcome in the Café Garden and the pumpkin patch in September and October, and there’s a fenced field where they can go off the lead. They’re not allowed inside the Farm Shop or Café buildings.'),
            ('Is the playground at The Balloon Tree open all year?', 'Yes, the children’s playground in the Café Garden is open all year round.'),
            ('Can you get to The Balloon Tree by bus from York?', 'Buses run from York. The nearest stop is in Gate Helmsley, about a 5 to 10 minute walk, but check the current timetable before travelling.')],
      cal=[]),
 dict(slug='silcocks-farm', name='Silcocks Farm', county='Kent', town='Tenterden', place='Tenterden', lat=51.07, lng=0.69,
      site='https://www.silcocksfarm-organics.co.uk', kind='Farm shop, butchery &amp; café', tags=['Butchery', 'Café', 'Farm walks', 'Local wine'],
      photo=('mcp-Gmail-blob-1796833254997-9wul8x.png', 'An aerial view at golden hour over the farm buildings of Silcocks Farm, with fields, hedgerows and a village church spire in the distance', 'Silcocks Farm from the air', 'Photograph courtesy of Silcocks Farm'),
      hook='A farm shop, butchery and café at Silcocks Farm near Tenterden, stocking wine from neighbours Oastwood and Biddenden, with footpaths across the farm and a Christmas market, spring open day and summer event each year.',
      lead='The café is open Tuesday to Saturday, and the shop tries to stock as much local produce as it can. The farm’s own tip: the butchers’ sausages.',
      boxes=[('C', 'Café hours', 'The café is open <strong>Tuesday to Friday, 8am to 5pm</strong>, in line with the butchery. <strong>Breakfast</strong> is served <strong>8am to 11.45am</strong> and <strong>lunch 12.30pm to 2pm</strong>. On <strong>Saturdays</strong>, breakfast is served <strong>8am to 2pm</strong>.'),
             ('C', 'Events through the year', 'There’s a <strong>Christmas market</strong>, which is an annual event, a <strong>Spring open day</strong> with baby farm animals and tractors, and a <strong>Summer event</strong> with market stalls, tractor rides and animals to see. Check the farm’s own website for dates.'),
             ('C', 'Seeing the farm', 'In the winter months the <strong>cattle can be seen in the barns</strong> in the farmyard. Through spring, summer and autumn, animals can often be seen in the fields next to the farm, though that’s <strong>not guaranteed</strong>, as they’re rotated round different areas. There are <strong>plenty of footpaths across the farm</strong>.'),
             ('C', 'The farm shop', 'The shop tries to stock <strong>as much local produce as possible</strong>. The wine on the shelves is from two neighbours, <strong>Oastwood</strong> and <strong>Biddenden</strong>.'),
             ('C', 'Children', 'There’s nothing specifically for little ones on the farm, but it’s kid friendly, with a <strong>selection of children’s toys and books</strong>, a <strong>kids menu</strong> and <strong>baby changing facilities</strong>.'),
             ('C', 'Don’t miss', 'The <strong>butchers’ sausages</strong>.')],
      getting='The closest big station is <strong>Ashford</strong>, and there are trains out to some of the villages, <strong>Appledore</strong> probably being the closest. The farm imagines a local taxi firm collects from there. (Confirmed by the farm.)',
      facts=[('Where', 'Near Tenterden, Kent'), ('Café', 'Tue to Fri 8am to 5pm; Sat breakfast 8am to 2pm'), ('Breakfast', '8am to 11.45am'), ('Lunch', '12.30pm to 2pm (Tue to Fri)'),
             ('Wine', 'From Oastwood and Biddenden'), ('Children', 'Toys, books, kids menu, baby changing'), ('By train', 'Ashford, or Appledore for the villages')],
      faqs=[('What are the café hours at Silcocks Farm?', 'Tuesday to Friday 8am to 5pm, with breakfast from 8am to 11.45am and lunch from 12.30pm to 2pm. On Saturdays breakfast is served from 8am to 2pm.'),
            ('Does Silcocks Farm sell local wine?', 'Yes. The wine in the shop is from two neighbours, Oastwood and Biddenden.'),
            ('Can you see animals at Silcocks Farm?', 'In winter the cattle can be seen in the barns in the farmyard. In spring, summer and autumn animals can often be seen in the fields next to the farm, but it’s not guaranteed. There are plenty of footpaths across the farm.'),
            ('Is Silcocks Farm good for children?', 'There’s nothing specifically for little ones, but there are children’s toys and books, a kids menu and baby changing facilities.'),
            ('Can you get to Silcocks Farm by train?', 'The closest big station is Ashford. Appledore is probably the closest village station, and the farm imagines a local taxi firm collects from there.')],
      cal=[]),
 dict(slug='goodwood-farm-shop', name='Goodwood Farm Shop', county='West Sussex', town='Goodwood, Chichester', place='Chichester', lat=50.89, lng=-0.75,
      site='https://www.goodwood.com', kind='Farm shop &amp; estate cheese', tags=['Cheese', 'Organic meat', 'Estate walks', 'Dogs on trails'],
      photo=None,
      hook='The farm shop on the Goodwood Estate near Chichester, with an organic meat counter and award-winning cheeses made on site, and estate walking routes to try from the door.',
      lead='The farm shop keeps the same hours all year round, apart from holidays such as Easter and Christmas. The estate’s own tip: the organic meat counter and the award-winning cheeses.',
      boxes=[('C', 'Opening hours', '<strong>Monday to Friday 9am to 5pm</strong>, <strong>Saturday 9am to 3pm</strong> and <strong>Sunday 10am to 3pm</strong>. The hours are the <strong>same all year round</strong>, aside from holidays such as Easter and Christmas, which are updated on the Goodwood website.'),
             ('C', 'The cheese counter', '<strong>Charlton</strong>, <strong>Molecomb Blue</strong>, <strong>Levin Down</strong> and <strong>St Roche</strong> are on sale <strong>all year round</strong>, and they’re all <strong>made on site</strong>.'),
             ('C', 'Walks', 'Goodwood is <strong>redoing its walking maps</strong>. For now, the estate points visitors to its <a href="https://www.goodwood.com/estate/walking-guide/" rel="noopener">estate walking routes page</a>.'),
             ('C', 'Dogs', 'Dogs are welcome on the trails <strong>on a lead</strong>. <strong>No dogs are allowed in the shop.</strong>'),
             ('C', 'Coffee and snacks', 'The farm shop points visitors to <strong>Cast Iron Coffee</strong>, close by, and stocks its beans in the shop. It also sells local flapjacks, biscuits and soft drinks for a snack along the way. <strong>Farmer, Butcher, Chef will be closed in 2027</strong> while the Goodwood Hotel is refurbished.'),
             ('C', 'Don’t miss', 'The <strong>organic meat counter</strong> and the <strong>award-winning cheeses</strong>.')],
      getting='Come by train to <strong>Chichester station</strong>, then take a <strong>taxi</strong> to the farm shop. (Confirmed by the farm.)',
      facts=[('Where', 'Goodwood, Chichester, West Sussex PO18 0PH'), ('Mon to Fri', '9am to 5pm'), ('Saturday', '9am to 3pm'), ('Sunday', '10am to 3pm'),
             ('Cheeses', 'Charlton, Molecomb Blue, Levin Down, St Roche'), ('Dogs', 'On a lead on the trails, not in the shop'), ('By train', 'Chichester, then a taxi')],
      faqs=[('When is Goodwood Farm Shop open?', 'Monday to Friday 9am to 5pm, Saturday 9am to 3pm and Sunday 10am to 3pm. The hours are the same all year, apart from holidays such as Easter and Christmas.'),
            ('Are dogs allowed at Goodwood Farm Shop?', 'Dogs are welcome on the estate trails on a lead, but not in the shop.'),
            ('Which cheeses are made at Goodwood?', 'Charlton, Molecomb Blue, Levin Down and St Roche are all made on site and on sale in the shop all year round.'),
            ('Where can you get coffee near Goodwood Farm Shop?', 'Cast Iron Coffee is close by, and the shop stocks its beans. Farmer, Butcher, Chef will be closed in 2027 for the Goodwood Hotel refurbishment.'),
            ('Can you get to Goodwood Farm Shop by train?', 'Yes, by train to Chichester station, then a taxi to the farm shop.')],
      cal=[]),
]

for f in FARMS:
    if f.get('photo'):
        srcfile = f['photo'][0]; f['photo'] = (f['slug'],) + f['photo'][1:]
        f['dims'] = save(srcfile, f'{f["slug"]}-1')
    wr(f'farms/{f["slug"]}.html', fpage(f)); print('farm page', f['slug'])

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
    for a, b in (('Sixteen farms we’ve checked', 'Nineteen farms we’ve checked'),
                 ('Sixteen farm shops and pick-your-own farms from Sussex to Yorkshire', 'Nineteen farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))
    p = 'index.html'; h = rd(p)
    h = h.replace('Sixteen farms from Sussex to Yorkshire', 'Nineteen farms from Sussex to Yorkshire').replace('See all sixteen farms', 'See all nineteen farms')
    wr(p, h)

p = 'sitemap.xml'; s = rd(p)
for f in FARMS:
    u = f'/farms/{f["slug"]}'
    if f'<loc>{BASE}{u}</loc>' not in s:
        s = s.replace('</urlset>', f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>')
for x in ('/', '/farms/'):
    s = re.sub(rf'(<loc>{re.escape(BASE + x)}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
wr(p, s)

p = 'llms.txt'; s = rd(p)
for f in FARMS:
    if f['slug'] not in s:
        line = f'- [{plain(f["name"])}]({BASE}/farms/{f["slug"]}): {plain(f["hook"])}\n'
        last = list(re.finditer(r'- \[[^\]]+\]\(https://thatchandtrail\.com/farms/[a-z-]+\)[^\n]*\n', s))[-1]
        s = s[:last.end()] + line + s[last.end():]
wr(p, s)
print('done')
