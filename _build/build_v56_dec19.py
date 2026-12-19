# v56 (19 Dec 2026, Wren): Four Elms Fruit Farm page (Sue Smedley, 17 Dec reply: info ok, no PYO); What's on: 12 events from estates' own websites. No prices.
import os, re, json
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE, SITE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE'], g['SITE']
TODAY = '2026-12-19'
RES = '/root/.claude/projects/-home-claude/514934fb-d962-5158-8fac-a36075683420/tool-results/'
g['FTPL'] = g['FTPL'].replace(' data-tt="page"', '')
def save(srcfile, name, maxw=1200):
    im = ImageOps.exif_transpose(Image.open(srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size


FARMS = [
 dict(slug='four-elms-fruit-farm', name='Four Elms Fruit Farm', county='Devon', town='Harpford, near Sidmouth', place='Sidmouth', lat=50.71, lng=-3.26,
      site='https://www.fourelmsfruitfarm.co.uk', kind='Apple farm and farm shop', tags=['Apple Shed', 'Single-variety juices', 'Cider', 'Orchard honey'],
      photo=None,
      hook='A family-run apple farm at Harpford near Sidmouth in Devon, with 14 apple varieties, award-winning single-variety juices and ciders, and an Apple Shed open to visitors through the apple season.',
      lead='The farm has checked this page. Its own note: the details look right, and there is no pick-your-own.',
      boxes=[('C', 'Checked with the farm', 'The farm looked over the details we had and said they are right. It does <strong>not offer pick-your-own</strong>: the fruit is sold ready-picked.'),
             ('S', 'The Apple Shed', 'During the apple season (typically <strong>early October to mid March</strong>) the Apple Shed is open to browse and buy the full apple range, juice, cider and honey from the bee hives in the orchards. It is open <strong>9am to 5pm, Monday to Friday</strong> in the season. The farm asks you to call for more on opening times.'),
             ('S', 'Watching the grading', 'The apples are packed in the same building, which the farm describes as a fantastic insight into the grading process.'),
             ('S', 'All year round', 'Apple juice, cider and honey can be ordered all year by calling the farm to arrange collection.'),
             ('S', 'Getting there', 'The Apple Shed is on site at the bottom of Four Elms Hill, about 2 miles outside Sidmouth and just off the A3052.')],
      getting=None,
      facts=[('Where', 'Harpford, Sidmouth, Devon (EX10 0NJ)'), ('Apple Shed', 'Early October to mid March, 9am to 5pm Monday to Friday'), ('Pick your own', 'No'),
             ('Apple varieties', '14'), ('All year', 'Juice, cider and honey by collection, call to arrange')],
      faqs=[('Can you pick your own apples at Four Elms Fruit Farm?', 'No. The farm confirmed it does not offer pick-your-own. Its fruit is sold ready-picked.'),
            ('When is the Apple Shed at Four Elms open?', 'During the apple season, typically early October to mid March, it is open 9am to 5pm Monday to Friday. The farm asks you to call for more on opening times.'),
            ('Can you buy Four Elms juice and cider outside the apple season?', 'Yes. Apple juice, cider and honey can be ordered all year by calling the farm to arrange collection.')],
      cal=[]),
]
for f in FARMS:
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
    for a, b in (('Thirty-one farms we’ve checked', 'Thirty-two farms we’ve checked'),
                 ('Thirty-one farm shops and pick-your-own farms from Sussex to Yorkshire', 'Thirty-two farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))
    p = 'index.html'; h = rd(p)
    h = h.replace('Thirty-one farms from Sussex to Yorkshire', 'Thirty-two farms from Sussex to Yorkshire')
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



# ---- Events (all from each estate's own website; no prices)
def day(s):
    import datetime; return datetime.date.fromisoformat(s).strftime('%a %-d %b')
EV = [
 ('gutter-and-stars','2027-02-25',None,'Wine tasting in the windmill winery: the Thursday evening tasting, 6.30pm to 7.30pm, in the winery among the tanks and barrels. Book ahead.','https://www.gutterandstars.co.uk/events','6.30pm'),
 ('hambledon-vineyard','2027-01-30',None,'Winemaker’s Insight Tour and Tasting: a behind-the-scenes tour of the gravity-fed winery and barrel room, at 10.30am. The barrel room is not part of the public tour.','https://hambledonvineyard.co.uk/collections/wine-tours','10.30am'),
 ('hambledon-vineyard','2027-02-05',None,'Phil Howard x Hambledon collaboration dinner: a five-course menu shaped by both kitchens.','https://hambledonvineyard.co.uk/collections/wine-tours',None),
 ('hambledon-vineyard','2027-02-27',None,'Wine, Dine and Discovery Night: a hosted evening, 7.30pm to 9.45pm, following a wine theme with a three-course menu designed to match the wines.','https://hambledonvineyard.co.uk/collections/wine-tasting','7.30pm'),
 ('kingscote-estate','2026-12-19',None,'Christmas Carol Concert: an afternoon of carols with Coro Nuovo in the Tithe Barn, 3pm to 4.30pm. No booking needed.','https://kingscoteestate.com/pages/whats-on-1','3pm'),
 ('kingscote-estate','2026-12-20',None,'Christmas flower arranging: an afternoon from 2pm making a Christmas flower arrangement to take home, with a glass of bubbles and nibbles. Book ahead.','https://kingscoteestate.com/pages/whats-on-1','2pm'),
 ('kingscote-estate','2026-12-23',None,'Festive afternoon tea in the Tithe Barn, 2pm to 4.30pm, with finger sandwiches, scones and festive sweet bites, served with a glass of Kingscote wine. Book ahead.','https://kingscoteestate.com/pages/whats-on-1','2pm'),
 ('kingscote-estate','2027-01-30',None,'January Jazz: an evening of live jazz from The Cafe Society Jazz Band in the Tithe Barn, from 7pm, with food and drinks from the menu.','https://kingscoteestate.com/pages/whats-on-1','7pm'),
 ('heron-farm','2027-01-09',None,'The Breakfast Club launch: Heron Farm launches its Breakfast Club with a pancake offer on Saturday 9 January.','https://heron-farm.co.uk/news-events/events/',None),
 ('heron-farm','2027-01-22','2027-01-23','Curry Night: part of the Heron Farm Table Series, on Friday 22 and Saturday 23 January.','https://heron-farm.co.uk/news-events/events/',None),
 ('kenton-park-estate','2027-01-22',None,'Omakase coffee experience: billed as the ultimate coffee experience, at Kenton Park Estate. Several dates are listed.','https://www.kentonparkestate.com/event-list',None),
 ('kenton-park-estate','2027-01-28',None,'The Estate Gardening Club: a Thursday session at Kenton Park Estate. Tickets are listed on the estate’s events page.','https://www.kentonparkestate.com/event-list',None),
]
ep = os.path.join(os.path.dirname(SITE), 'data', 'events.json')
d = json.load(open(ep, encoding='utf-8'))
have = {(e['slug'], e['start'], e['text'].split(':')[0]) for e in d['events']}
added = 0
for slug, st, en, text, url, tm in EV:
    w = day(st) + (' and ' + day(en).split(' ',1)[0] + ' ' + day(en).split(' ',1)[1] if en else '') + (', ' + tm if tm else '')
    e = dict(slug=slug, start=st, end=en or st, when=w, text=text, src='website', url=url)
    k = (slug, st, text.split(':')[0])
    if k not in have: d['events'].append(e); added += 1
json.dump(d, open(ep, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(os.path.dirname(SITE), 'data', 'events_cursor.txt'), 'w').write('knotfield-vines\n')
print('events added', added)
