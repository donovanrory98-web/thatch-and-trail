# v52 (12 Dec 2026, Wren): new farm page from a confirmed reply: Roves Farm (Keeley Lally, marketing, 11 Dec). Photo sent by the farm, credited to Roves Farm. No prices.
import os, re, json
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE, SITE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE'], g['SITE']
TODAY = '2026-12-12'
PHOTO = '/root/.claude/projects/-home-claude/3b50fec6-7c49-5295-a672-ab6ea69a044d/tool-results/mcp-Gmail-blob-1797092044351-eu4n02.png'
g['FTPL'] = re.sub(r'<script type="application/ld\+json" data-tt="page">.*?</script>\n?', '', g['FTPL'], flags=re.S)
def save(srcfile, name, maxw=1600):
    im = ImageOps.exif_transpose(Image.open(srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size
FARMS = [
 dict(slug='roves-farm', name='Roves Farm', county='Wiltshire', town='Sevenhampton, near Swindon', place='Sevenhampton', lat=51.62, lng=-1.70,
      site='https://www.rovesfarm.co.uk', kind='Farm park, farm shop &amp; butchery', tags=['Farm shop', 'Own beef, lamb &amp; pork', 'Lambing', 'Café'],
      photo=(PHOTO, 'Inside the Roves Farm Shop and Butchery, with the butchery counter, shelves of local sauces and jars and the wine and beer shelves behind', 'Inside the Roves Farm Shop and Butchery', 'Photograph courtesy of Roves Farm'),
      hook='A farm park at Sevenhampton near Swindon, open all year, with a farm shop, butchery and café that anyone can visit without a farm park ticket, selling the farm’s own beef, lamb, pork and goat.',
      lead='The farm shop, butchery and café are free to enter. The farm’s own tip: the Pedigree Sussex beef, especially the steaks.',
      boxes=[('C', 'Farm park or farm shop', 'Roves Farm is <strong>primarily a farm park, open all year</strong>. The <strong>farm shop, butchery and café are free to access</strong> if you are not going into the farm park, play barns or outdoor play. A <strong>day ticket</strong> is needed for the seasonal events, animal activities and play areas.'),
             ('C', 'The farm shop and butchery', 'Open <strong>every day, 9am to 5pm</strong>, closed from <strong>midday on Christmas Eve to 1 January inclusive</strong>. The farm raises <strong>all of its own beef, lamb, pork and goat</strong>, and also sells seasonal game sourced locally and poultry from a farm in Oxfordshire. The shop stocks produce from <strong>over 30 local producers</strong>, from sourdough and speciality beers and wines to local milk, butter, cheeses, chutneys, eggs and the farm’s own honey.'),
             ('C', 'Café', 'The <strong>café is open to people without a farm park day ticket</strong>.'),
             ('C', 'Lambing', 'Lambing is part of the farm park, so <strong>a farm park ticket is needed and it is not open to people only visiting the farm shop and café</strong>. <strong>Winter lambing runs 21 to 24 January</strong> and <strong>spring lambing 25 March to 11 April</strong>. Visitors can watch from a <strong>viewing walkway</strong> as lambs are born, and there are <strong>meet the lambs sessions and bottle feeding</strong> in the weeks after active lambing.'),
             ('C', 'Dogs', '<strong>Dogs are allowed in the farm shop</strong>, and in <strong>The Shepherd’s Rest</strong>, a large seating barn for over 16s, and there is another seating area for dogs for anyone with children. <strong>No dogs are allowed in the farm park, animal barns or play areas.</strong>'),
             ('C', 'Don’t miss', 'The <strong>Pedigree Sussex beef</strong>, with the steaks especially popular, plus the <strong>handmade short crust frozen pies</strong> and the large range of <strong>sausages</strong>, all made by the farm’s own butchers. The farm also points to its <strong>Great Taste Award</strong> winning products.')],
      getting='Roves Farm is <strong>not on a bus route</strong>, so it is a car or a taxi. There is <strong>plenty of free parking</strong>. (Confirmed by the farm.)',
      facts=[('Where', 'Sevenhampton, near Swindon, Wiltshire (SN6 7QG)'), ('Farm shop and butchery', 'Every day, 9am to 5pm'), ('Christmas', 'Closed from midday on Christmas Eve to 1 January inclusive'),
             ('Farm shop and café', 'Free to enter without a farm park ticket'), ('Lambing', '21 to 24 Jan and 25 Mar to 11 Apr 2027, farm park ticket needed'),
             ('Dogs', 'Welcome in the shop and The Shepherd’s Rest, not in the farm park'), ('Getting there', 'Car or taxi, free parking')],
      faqs=[('Do you need a ticket to visit the Roves Farm shop?', 'No. The farm shop, butchery and café are free to access if you are not going into the farm park, play barns or outdoor play. A day ticket is needed for the seasonal events, animal activities and play areas.'),
            ('When is the Roves Farm shop open?', 'Every day, 9am to 5pm, apart from the closure from midday on Christmas Eve to 1 January inclusive.'),
            ('When is lambing at Roves Farm?', 'Winter lambing runs 21 to 24 January and spring lambing 25 March to 11 April. Lambing is part of the farm park, so a farm park ticket is needed. It is not open to people only visiting the farm shop and café.'),
            ('Are dogs allowed at Roves Farm?', 'Dogs are allowed in the farm shop and in The Shepherd’s Rest seating barn, which is for over 16s, and there is another dog seating area for anyone with children. No dogs are allowed in the farm park, animal barns or play areas.'),
            ('Can you get to Roves Farm without a car?', 'Roves Farm is not on a bus route, so the only ways to get there are by car or taxi. There is plenty of free parking.')],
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
    for a, b in (('Twenty-three farms we’ve checked', 'Twenty-four farms we’ve checked'),
                 ('Twenty-three farm shops and pick-your-own farms from Sussex to Yorkshire', 'Twenty-four farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))
    p = 'index.html'; h = rd(p)
    h = h.replace('Twenty-three farms from Sussex to Yorkshire', 'Twenty-four farms from Sussex to Yorkshire').replace('See all twenty-three farms', 'See all twenty-four farms')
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
