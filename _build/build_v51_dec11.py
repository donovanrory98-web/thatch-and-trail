# v51 (11 Dec 2026, Wren): new farm pages from today's confirmed replies: Eves Hill Farm (Jeremy Buxton) and High House Fruit Farm (Piers). No photos yet. No prices.
import os, re, json
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE, SITE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE'], g['SITE']
TODAY = '2026-12-11'
# the template page has been post-processed by tools/build_guides.py (extra data-tt JSON-LD block); drop it so the old builder's regex matches. build_guides re-adds it.
g['FTPL'] = re.sub(r'<script type="application/ld\+json" data-tt="page">.*?</script>\n?', '', g['FTPL'], flags=re.S)
def save(srcfile, name, maxw=1600):
    im = ImageOps.exif_transpose(Image.open(srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size
FARMS = [
 dict(slug='eves-hill-farm', name='Eves Hill Farm', county='Norfolk', town='Booton, near Norwich', place='Booton', lat=52.763, lng=1.127,
      site='https://www.eveshill.uk', kind='Regenerative farm shop &amp; campsite', tags=['Farm shop', 'Own beef &amp; pork', 'Dog walking field', 'Camping'],
      photo=None,
      hook='A working regenerative farm at Booton in Norfolk, with a farm shop selling its own beef and free-range pork, a secure dog walking field you can book, and an adults-only campsite.',
      lead='The farm shop is open Tuesday to Saturday. The farm’s own tip: slow down, enjoy the peace and the wildlife, and pick up some locally produced food.',
      boxes=[('C', 'The farm shop', 'Usually open <strong>Tuesday to Saturday, 10am to 4pm</strong>. Hours over <strong>Christmas</strong> may change, so check the farm’s <strong>social media pages</strong>, and the farm says the times <strong>may change in 2027</strong> as the shop grows. It sells locally produced food, including the farm’s <strong>own beef and free-range pork</strong>.'),
             ('C', 'The animals', 'This is a <strong>working regenerative farm</strong>, with <strong>cattle grazing outdoors all year round</strong> and <strong>free-range rare breed pigs</strong>. Visitors <strong>may be able to see the animals</strong>, depending on where they are grazing at the time.'),
             ('C', 'Dog walking', 'There’s a <strong>secure, enclosed dog walking field</strong>, which can be <strong>booked for exclusive use</strong>. You can <strong>book online, including on the day</strong>, subject to availability.'),
             ('C', 'Café', 'The farm is hoping to open an <strong>outdoor café for the 2027 season</strong>, running from <strong>spring to early autumn</strong>.'),
             ('C', 'Staying over', 'The existing <strong>campsite is adults only</strong>. The farm may introduce a <strong>family-friendly pop-up campsite</strong> during the summer months.'),
             ('C', 'Don’t miss', 'Spend some time enjoying the <strong>peace and tranquillity</strong> of the farm, <strong>discovering the wildlife</strong>, and visiting the farm shop for locally produced food, including the farm’s own beef and free-range pork.')],
      getting='<strong>Norwich railway station</strong> is probably the most practical option for visitors from further afield, with a <strong>pre-booked taxi</strong> to the farm. (Confirmed by the farm.)',
      facts=[('Where', 'Booton, near Norwich, Norfolk'), ('Farm shop', 'Usually Tue to Sat, 10am to 4pm'), ('Christmas hours', 'Check the farm’s social media'), ('Dogs', 'Bookable, enclosed dog walking field'),
             ('Camping', 'Adults only'), ('By train', 'Norwich, then a pre-booked taxi')],
      faqs=[('When is the Eves Hill Farm shop open?', 'Usually Tuesday to Saturday, 10am to 4pm. Check the farm’s social media pages for any changes over Christmas. The times may change in 2027 as the shop grows.'),
            ('Can you bring a dog to Eves Hill Farm?', 'There’s a secure, enclosed dog walking field that can be booked for exclusive use. You can book online, including on the day, subject to availability.'),
            ('Is there a café at Eves Hill Farm?', 'Not yet. The farm is hoping to introduce an outdoor café for the 2027 season, running from spring to early autumn.'),
            ('Can you get to Eves Hill Farm without a car?', 'Norwich railway station is probably the most practical option for visitors from further afield, with a pre-booked taxi to the farm.')],
      cal=[]),
 dict(slug='high-house-fruit-farm', name='High House Fruit Farm', county='Suffolk', town='Sudbourne, near Woodbridge', place='Sudbourne', lat=52.12, lng=1.50,
      site='https://high-house.co.uk', kind='Pick-your-own farm &amp; farm shop', tags=['Pick your own', 'Farm shop', 'Apple juices', 'Holiday cottage'],
      photo=None,
      hook='A fruit farm at Sudbourne in Suffolk with pick-your-own soft fruit, a self-service farm shop, single-variety apple juices and a holiday cottage on the farm.',
      lead='The farm shop is self-service and not staffed. The farm’s own tip for a first visit: the cherries.',
      boxes=[('C', 'What you can pick', 'Visitors can pick <strong>gooseberries, raspberries, loganberries, blackberries, redcurrants and blackcurrants</strong>. <strong>Everything else is ready-picked only</strong>.'),
             ('C', 'The farm shop', 'Open <strong>9am to 5pm in the winter months</strong> and <strong>9am to 6pm in the summer</strong>; the farm changes the hours on its website. The shop is <strong>self-service and not staffed</strong>, so the apple juices <strong>can’t be tried before buying</strong>.'),
             ('C', 'Dogs', '<strong>Dogs are not generally allowed in the fruit picking areas.</strong>'),
             ('C', 'Staying over', 'There’s a <strong>holiday cottage on the farm itself</strong>, let <strong>all year</strong>.'),
             ('C', 'Don’t miss', 'The <strong>cherries</strong>, says the farm.')],
      getting='<strong>Wickham Market, Melton or Saxmundham</strong> stations are all about the same distance from the farm. (Confirmed by the farm.)',
      facts=[('Where', 'Sudbourne, near Woodbridge, Suffolk'), ('Farm shop', 'Winter 9am to 5pm; summer 9am to 6pm, self-service'), ('Pick your own', 'Gooseberries, raspberries, loganberries, blackberries, redcurrants, blackcurrants'),
             ('Dogs', 'Not generally allowed in the picking areas'), ('Stay', 'Holiday cottage on the farm, let all year'), ('By train', 'Wickham Market, Melton or Saxmundham')],
      faqs=[('What can you pick at High House Fruit Farm?', 'Gooseberries, raspberries, loganberries, blackberries, redcurrants and blackcurrants. Everything else is ready-picked only.'),
            ('What are the farm shop hours at High House Fruit Farm?', 'Winter months 9am to 5pm and summer 9am to 6pm. The farm changes the hours on its website. The shop is self-service and not staffed.'),
            ('Are dogs allowed at High House Fruit Farm?', 'Dogs are not generally allowed in the fruit picking areas.'),
            ('Which station is nearest High House Fruit Farm?', 'Wickham Market, Melton and Saxmundham are all about equidistant from the farm.')],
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
    for a, b in (('Twenty-one farms we’ve checked', 'Twenty-three farms we’ve checked'),
                 ('Twenty-one farm shops and pick-your-own farms from Sussex to Yorkshire', 'Twenty-three farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))
    p = 'index.html'; h = rd(p)
    h = h.replace('Twenty-one farms from Sussex to Yorkshire', 'Twenty-three farms from Sussex to Yorkshire').replace('See all twenty-one farms', 'See all twenty-three farms')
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
