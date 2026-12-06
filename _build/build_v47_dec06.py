# v47 (6 Dec 2026, Wren): today's confirmed replies.
# - New farm page: Burcot Farm (East Stratton, near Winchester, Hampshire), added to the /farms/ hub.
# Facts come only from Cath Venn's email to Thatch & Trail of 6 Dec 2026 (address from her signature). No prices.
# No photo: none attached. The farm's website couldn't be read this run, so nothing is "From their website".
# Reuses the page builder from build_v46_dec04.py (everything above its FARMS list).
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE']
TODAY = '2026-12-06'

F = dict(slug='burcot-farm', name='Burcot Farm', county='Hampshire', town='East Stratton, near Winchester', place='East Stratton', lat=51.137, lng=-1.257,
    site='https://www.burcotfarmshop.com', kind='Christmas trees &amp; wreaths', tags=['Christmas trees', 'Wreaths', 'Dogs welcome', 'Hog roast'],
    photo=None,
    hook='A Christmas farm at East Stratton near Winchester, open from late November to Christmas Eve, with Hampshire-grown trees in an indoor wood, Noble Fir wreaths made on site and Bill the singing snowman.',
    lead='Burcot Farm is a Christmas-only farm shop, open from late November to 24 December. Dogs are welcome. The farm’s own tip: run wild in the indoor wood, make a wreath and sing with Bill.',
    boxes=[('C', 'When it’s open', 'The farm shop is <strong>solely a Christmas shop</strong>, open from <strong>late November to 24 December</strong>. There’s no farm shop the rest of the year.'),
           ('C', 'The trees', 'Nordmann Fir and Norway Spruce, bought from a local wholesaler and <strong>all grown in Hampshire plantations</strong>.'),
           ('C', 'Wreaths', 'All the <strong>Noble Fir wreaths are made on site</strong>, plain or decorated, from 8″ to 16″. You can <strong>design your own with the farm’s wreath makers</strong>.'),
           ('C', 'Bill the Snowman', 'A <strong>singing snowman</strong>: push the button and sing along while you browse the festive farm and the indoor wood.'),
           ('C', 'Hog roast and microbrewery', 'A <strong>hog roast on the first and second weekends of December</strong>, and a <strong>microbrewery on site</strong> where you can relax while you shop for your tree and decorations.'),
           ('C', 'Dogs', '<strong>Dogs are welcome.</strong>'),
           ('C', 'Don’t miss', '“Run wild in our indoor wood, hand craft the perfect wreath and join our singing snowman in chorus. There’s so much to discover!”')],
    getting='<strong>Micheldever</strong> is the nearest station. The farm sits between Basingstoke and Winchester, so it’s easy to reach from both. (Confirmed by the farm.)',
    facts=[('Where', 'Burcot Farm, East Stratton, Winchester SO21 3DZ'), ('Open', 'Late November to 24 December'), ('Trees', 'Nordmann Fir and Norway Spruce, Hampshire-grown'),
           ('Wreaths', 'Noble Fir, made on site; design your own'), ('Hog roast', 'First and second weekends of December'), ('Dogs', 'Welcome'), ('By train', 'Micheldever is nearest')],
    faqs=[('When is Burcot Farm open?', 'From late November to 24 December. It is a Christmas-only shop, with no farm shop the rest of the year.'),
          ('Are Burcot Farm’s Christmas trees grown locally?', 'Yes. The Nordmann Fir and Norway Spruce come from a local wholesaler and are all grown in Hampshire plantations.'),
          ('Can you make your own wreath at Burcot Farm?', 'Yes, you can design your own with the farm’s wreath makers. All the Noble Fir wreaths are made on site.'),
          ('Are dogs allowed at Burcot Farm?', 'Yes, dogs are welcome.'),
          ('Which station is nearest to Burcot Farm?', 'Micheldever is nearest. The farm is between Basingstoke and Winchester, so it is easy to reach from both.')])

wr(f'farms/{F["slug"]}.html', fpage(F)); print('farm page', F['slug'])

# ---------- farms hub ----------
p = 'farms/index.html'; s = rd(p)
if f'/farms/{F["slug"]}"' not in s:
    m = re.search(r'<h2>The farms</h2>\n<div class="grid">\n(.*?)</div>\n</div>', s, re.S)
    nv = nearby(F, 1)[0][0]
    tags = ''.join(f'<span class="tag on">{x}</span>' for x in F['tags'])
    card = (f'<a class="card" href="/farms/{F["slug"]}">\n<div class="ctrail">{F["county"]}</div>\n<div class="cname">{F["name"]}</div>\n'
            f'<div class="ctown">{F["town"]}</div>\n<div class="tags">{tags}</div>\n<p class="chook">{F["kind"]}. Nearest vineyard: {nv["n"]}.</p>\n</a>\n')
    s = s[:m.end(1)] + card + s[m.end(1):]
    row = f'<div><dt>Late November–24 December</dt><dd>Christmas trees, wreaths and Bill the Snowman · <a href="/farms/{F["slug"]}">{F["name"]}</a></dd></div>'
    assert s.count('<div><dt>Early December</dt>') == 1
    s = s.replace('<div><dt>Early December</dt>', row + '<div><dt>Early December</dt>')
    for a, b in (('Thirteen farms we’ve checked', 'Fourteen farms we’ve checked'),
                 ('Thirteen farm shops and pick-your-own farms from Sussex to Yorkshire', 'Fourteen farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{F["slug"]}', 'name': plain(F['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub + Burcot')

p = 'index.html'; s = rd(p)
s = s.replace('Thirteen farms from Sussex to Yorkshire', 'Fourteen farms from Sussex to Yorkshire').replace('See all thirteen farms', 'See all fourteen farms')
wr(p, s)

# ---------- sitemap + llms.txt ----------
p = 'sitemap.xml'; s = rd(p)
u = f'/farms/{F["slug"]}'
if f'<loc>{BASE}{u}</loc>' not in s:
    s = s.replace('</urlset>', f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>')
for x in ('/', '/farms/'):
    s = re.sub(rf'(<loc>{re.escape(BASE + x)}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
wr(p, s)

p = 'llms.txt'; s = rd(p)
if F['slug'] not in s:
    line = f'- [{plain(F["name"])}]({BASE}/farms/{F["slug"]}): {plain(F["hook"])}\n'
    last = list(re.finditer(r'- \[[^\]]+\]\(https://thatchandtrail\.com/farms/[a-z-]+\)[^\n]*\n', s))[-1]
    s = s[:last.end()] + line + s[last.end():]
wr(p, s)
print('done')
