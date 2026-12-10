# v50 (10 Dec 2026, Wren): new farm pages from today's confirmed replies.
# - Clive's Fruit Farm (Upton upon Severn; Jane Clive, 10 Dec) - no photo yet (she said she'd send one from her phone; none arrived).
# - Oakchurch Farm Shop (Staunton on Wye; Tiffany James, 10 Dec) - photo sent by the farm, credited as courtesy of Oakchurch.
# No prices. Reuses the page builder from build_v46_dec04.py.
import os, re, json
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE, SITE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE'], g['SITE']
TODAY = '2026-12-10'
PHOTO = '/root/.claude/projects/-home-claude/0762b767-a17f-5be5-9b5c-63fb40ed916d/tool-results/mcp-Gmail-blob-1796919243681-q7e2yw.jpg'
def save(srcfile, name, maxw=1600):
    im = ImageOps.exif_transpose(Image.open(srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size
FARMS = [
 dict(slug='clives-fruit-farm', name='Clive’s Fruit Farm', county='Worcestershire', town='Upton upon Severn', place='Upton upon Severn', lat=52.058, lng=-2.205,
      site='https://www.clivesfruitfarm.co.uk', kind='Pick-your-own farm &amp; café', tags=['Pick your own', 'Café', 'Dogs welcome', 'Cider &amp; juice'],
      photo=None,
      hook='A pick-your-own fruit farm and café at Upton upon Severn, with strawberries, raspberries, cherries, plums, apples and pears through the season, a home-produced apple and pear juice and cider, and a short stroll along the old railway line from the town.',
      lead='The café is open to everyone, not just pickers. The farm’s own tip for a first visit: a full Farmers Breakfast, the home-produced juice or Wobblejuice Cider, and the homegrown strawberries or cherries.',
      boxes=[('C', 'The pick-your-own season', 'Strawberries and raspberries open around <strong>June</strong>, depending on the weather. <strong>Cherries and plums</strong> follow, ready through <strong>June, July and August</strong> (plums in August). Strawberries and raspberries are also available through the summer, subject to the crops. <strong>Apples and pears</strong> are ready from the <strong>end of August</strong>. The farm’s advice for pumpkins is to <strong>collect your own</strong> rather than commit to picking.'),
             ('C', 'Clive’s Café', 'The café is open to <strong>anyone, not just people picking</strong>: <strong>9am to 4pm Tuesday to Saturday</strong> and <strong>10am to 4pm on Sundays</strong>. There are <strong>Cotswold coffee takeaways</strong>, sandwiches and snacks, and a full Farmers Breakfast.'),
             ('C', 'Dogs', '<strong>Well-behaved dogs on leads are welcome</strong>, including in the <strong>pick-your-own fields</strong>. There are <strong>three farm dogs</strong> about too.'),
             ('C', 'From Upton upon Severn', 'There’s an <strong>on-demand bus service</strong>. Otherwise it’s a <strong>nice stroll down the old railway line</strong>, about <strong>half to three-quarters of a mile</strong>, or <strong>down New Street Lane</strong>, about <strong>a mile</strong>.'),
             ('C', 'Don’t miss', 'A <strong>full Farmers Breakfast</strong>, a bottle of the farm’s home-produced <strong>apple or pear juice</strong> or <strong>Wobblejuice Cider</strong>, and the <strong>homegrown strawberries or cherries</strong>. “The flavour is out of this world,” says the farm.')],
      getting='From <strong>Upton upon Severn</strong>, the farm is a <strong>half to three-quarters of a mile</strong> stroll along the old railway line, or about <strong>a mile</strong> down New Street Lane. There’s also an <strong>on-demand bus service</strong>. (Confirmed by the farm.)',
      facts=[('Where', 'Upton upon Severn, Worcestershire'), ('Café', 'Tue to Sat 9am to 4pm; Sun 10am to 4pm'), ('Strawberries and raspberries', 'Around June, weather permitting'),
             ('Apples and pears', 'From the end of August'), ('Dogs', 'On leads, including the PYO fields'), ('On foot from Upton', 'Along the old railway line, half to three-quarters of a mile')],
      faqs=[('Is Clive’s Café open to people who aren’t picking?', 'Yes, it’s open to anyone: 9am to 4pm Tuesday to Saturday and 10am to 4pm on Sundays, with takeaway Cotswold coffee, sandwiches and snacks.'),
            ('Are dogs allowed at Clive’s Fruit Farm?', 'Yes. Well-behaved dogs on leads are welcome, including in the pick-your-own fields.'),
            ('When does pick-your-own start at Clive’s Fruit Farm?', 'Strawberries and raspberries open around June, subject to the weather. Cherries and plums follow, from June to August, and apples and pears are ready from the end of August.'),
            ('Can you walk to Clive’s Fruit Farm from Upton upon Severn?', 'Yes. It’s a stroll of about half to three-quarters of a mile down the old railway line, or about a mile down New Street Lane. There’s also an on-demand bus service.')],
      cal=[('June', 6.05, 'Strawberries and raspberries start (weather permitting)'), ('End of August', 8.28, 'Apples and pears')]),
 dict(slug='oakchurch-farm-shop', name='Oakchurch Farm Shop', county='Herefordshire', town='Brecon Road, Staunton on Wye', place='Staunton on Wye', lat=52.10, lng=-2.97,
      site='https://www.oakchurch.net', kind='Farm shop &amp; restaurant', tags=['Restaurant', 'Own beef', 'Ice cream', 'Dogs on the terrace'],
      photo=(PHOTO, 'The blue-clad entrance to Oakchurch Farm Shop with its Oakchurch sign, shopping trolleys and a display of plants on a sunny day', 'The entrance to Oakchurch Farm Shop', 'Photograph courtesy of Oakchurch'),
      hook='A farm shop and restaurant on the Brecon Road at Staunton on Wye in Herefordshire, which began in 1970 as a pick-your-own strawberry farm with a roadside shed, and now sells its own beef, pies and home-grown soft fruit in season.',
      lead='The shop keeps the same hours all year, apart from bank holidays, Christmas and Easter. The farm’s own tip: the steak and ale pies, and in summer the award-winning ice creams.',
      boxes=[('C', 'Shop hours', '<strong>Monday to Saturday 9am to 5.30pm</strong> and <strong>Sunday 10.30am to 4.30pm</strong>. The hours are the <strong>same all year</strong>, but <strong>bank holidays, Christmas and Easter may vary</strong>, so check the farm’s website for details.'),
             ('C', 'Oakchurch Restaurant', 'Hot food is served until <strong>3pm</strong>, with a <strong>Sunday roast</strong> made with the farm’s own Oakchurch beef, <strong>booked by phone</strong>. The farm asks that the restaurant is called <strong>Oakchurch Restaurant</strong>.'),
             ('C', 'Pick your own', 'There’s <strong>no pick-your-own</strong> these days. In season, the shop sells <strong>soft fruit grown on the farm</strong>: <strong>cherries, raspberries and strawberries</strong>.'),
             ('C', 'Dogs', '<strong>No dogs in the store</strong>, but they’re welcome in the <strong>restaurant garden</strong> and on the <strong>covered terrace</strong>, through the side gate.'),
             ('C', 'Don’t miss', 'The <strong>steak and ale pies</strong>, made in the farm’s kitchens with beef from the farm, and in summer the <strong>award-winning ice creams</strong>.')],
      getting='The <strong>bus stops about a quarter of a mile up the lane</strong>, and the farm calls it a pleasant walk. (Confirmed by the farm.)',
      facts=[('Where', 'Brecon Road, Staunton on Wye, Herefordshire'), ('Mon to Sat', '9am to 5.30pm'), ('Sunday', '10.30am to 4.30pm'), ('Hot food', 'Until 3pm'),
             ('Dogs', 'Restaurant garden and covered terrace, not in the store'), ('By bus', 'Stop about a quarter of a mile up the lane')],
      faqs=[('When is Oakchurch Farm Shop open?', 'Monday to Saturday 9am to 5.30pm and Sunday 10.30am to 4.30pm. The hours are the same all year, but bank holidays, Christmas and Easter may vary, so check the farm’s website.'),
            ('Is there pick-your-own at Oakchurch?', 'Not any more, but in season the shop sells cherries, raspberries and strawberries grown on the farm.'),
            ('Are dogs allowed at Oakchurch?', 'Not in the store, but they’re welcome in the restaurant garden and on the covered terrace, through the side gate.'),
            ('Can you get to Oakchurch by bus?', 'The bus stops about a quarter of a mile up the lane from the farm, which the farm describes as a pleasant walk.')],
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
    for a, b in (('Nineteen farms we’ve checked', 'Twenty-one farms we’ve checked'),
                 ('Nineteen farm shops and pick-your-own farms from Sussex to Yorkshire', 'Twenty-one farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))
    p = 'index.html'; h = rd(p)
    h = h.replace('Nineteen farms from Sussex to Yorkshire', 'Twenty-one farms from Sussex to Yorkshire').replace('See all nineteen farms', 'See all twenty-one farms')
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
