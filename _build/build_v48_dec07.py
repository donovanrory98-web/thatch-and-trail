# v48 (7 Dec 2026, Wren): today's confirmed replies.
# - New farm pages: Cammas Hall Farm (Needham Green, Hatfield Broad Oak, Essex) and Trehane Blueberry PYO (Stapehill Road, Wimborne, Dorset),
#   each with the farm's own photo, added to the /farms/ hub and its "Through the year" calendar.
# - Gorsley Vineyard: getting there without a car, dogs and children (Tilly's email of 6 Dec 2026).
# - Loversall Vineyard: tours and gift cards booked only through the vineyard's website, and the estate's second photo (Rebecca's emails of 3 and 7 Dec 2026).
# Facts come only from each business's own emails to Thatch & Trail (addresses from their email signatures). No prices.
# The farms' websites couldn't be read this run, so nothing is "From their website".
# Not added: This Art of Mine peony open days (Kate Blacker, 7 Dec) - the email gives no location beyond "Little Budds Farm"
# and the website couldn't be read, so the page waits until the address can be confirmed.
# Reuses the page builder from build_v46_dec04.py (everything above its FARMS list).
import os, re, json, html
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE, SITE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE'], g['SITE']
TODAY = '2026-12-07'
TR = '/root/.claude/projects/-home-claude/6cb3cb74-0aca-5e70-87b5-68d485d0cd85/tool-results/'

def save(srcfile, name, maxw=1600):
    im = ImageOps.exif_transpose(Image.open(TR + srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size

def phero(name, dims, alt, cap, credit, cls='phero', up='../'):
    w, h = dims
    return (f'<div class="{cls}"><picture><source srcset="{up}img/{name}.webp" type="image/webp"><img src="{up}img/{name}.jpg" alt="{html.escape(alt)}" '
            f'loading="lazy" width="{w}" height="{h}"></picture><div class="phcap">{cap} · {credit}</div></div>\n')

FARMS = [
 # Helen Holloway, emails of 7 Dec 2026, with three PYO photos attached; Rory said they'd be credited to Cammas Hall Farm. Address from her signature.
 dict(slug='cammas-hall-farm', name='Cammas Hall Farm', county='Essex', town='Needham Green, Hatfield Broad Oak', place='Hatfield Broad Oak', lat=51.815, lng=0.205,
      site='https://www.cammashall.co.uk', kind='Pick-your-own, Tea Barn &amp; seasonal events', tags=['Pick your own', 'Tea Barn', 'Footgolf', 'Maize maze'],
      photo=('mcp-Gmail-blob-1796660103633-p4le2b.jpg', 'A family walking past rows of table-top strawberry plants in the pick-your-own field at Cammas Hall Farm under a blue sky', 'The strawberry field', 'Photograph courtesy of Cammas Hall Farm'),
      hook='A fruit farm at Needham Green near Hatfield Broad Oak, with pick-your-own from June to August, the Tea Barn, The Cabin, Footgolf, a maize maze, sunflowers and events from the Easter Trail to Bonfire Night.',
      lead='The core pick-your-own season is June to August, opening earlier if the fruit ripens early. The farm’s own tip: come in late July or August, when there’s both PYO fruit and sunflowers.',
      boxes=[('C', 'Pick your own', 'The fruit opens <strong>when it’s ripe</strong>. The core season is <strong>June to August</strong>, but if the weather brings the fruit on early, the farm opens earlier: <strong>2026 was the earliest opening ever</strong>.'),
             ('C', 'Over-60s mornings', 'Over-60s can come in on <strong>Tuesday and Friday mornings without a booking</strong>, and that carries on next season.'),
             ('C', 'Tea Barn and The Cabin', 'The <strong>Tea Barn</strong> is open to all visitors <strong>without a booking</strong>, except at the Fireworks, when you need a booking to enter the site. <strong>The Cabin</strong> (BBQ and pizza) is open to all without a booking too, except during <strong>Father’s Day, the Beer Festival, the Country Hoedown and Cammas Fest</strong>, when you need to book for the event.'),
             ('C', 'Events', 'The <strong>Easter Trail</strong> is going ahead in 2027, and booking in advance is always recommended. The <strong>Beer Festival</strong> is on the early May bank holiday, <strong>Cammas Fest</strong> on the late August bank holiday, and <strong>Bonfire Night</strong> on 6 and 7 November.'),
             ('C', 'Footgolf and the maize maze', '<strong>Footgolf</strong> runs all season. The <strong>maize maze</strong> is open in <strong>August and October</strong>.'),
             ('C', 'Don’t miss', 'A visit in <strong>late July or August</strong>, when there’s both <strong>PYO fruit and sunflowers</strong>.')],
      getting=None,
      facts=[('Where', 'Needham Green, Hatfield Broad Oak CM22 7JT'), ('Pick your own', 'June to August, earlier if the fruit ripens early'), ('Over-60s', 'Tuesday and Friday mornings, no booking'),
             ('Tea Barn', 'Open to all, no booking (book for Fireworks)'), ('Footgolf', 'All season'), ('Maize maze', 'August and October'), ('Best time', 'Late July–August: fruit and sunflowers')],
      faqs=[('When is pick-your-own at Cammas Hall Farm?', 'The core season is June to August. The fruit opens when it’s ripe, so if the weather brings it on early the farm opens earlier.'),
            ('Do you need to book to eat at the Tea Barn at Cammas Hall?', 'No, the Tea Barn is open to all visitors without a booking, except at the Fireworks, when you need a booking to enter the site.'),
            ('Is there an over-60s morning at Cammas Hall Farm?', 'Yes, over-60s can come in on Tuesday and Friday mornings without a booking.'),
            ('Is the Easter Trail at Cammas Hall on in 2027?', 'Yes, and booking in advance is always recommended.'),
            ('When is the maize maze at Cammas Hall Farm?', 'In August and October. Footgolf runs all season.'),
            ('When is Bonfire Night at Cammas Hall Farm?', 'On 6 and 7 November.')],
      cal=[('Easter', 'Easter Trail (book ahead)', '<div><dt>10–11 April</dt>'),
           ('Early May bank holiday', 'Beer Festival', '<div><dt>22 May</dt>'),
           ('June–August', 'PYO fruit', '<div><dt>12 June–end of October</dt>'),
           ('August and October', 'Maize maze', '<div><dt>14–15 August</dt>'),
           ('Late August bank holiday', 'Cammas Fest', '<div><dt>18–19 September</dt>'),
           ('6–7 November', 'Bonfire Night', '<div><dt>Late November–24 December</dt>')]),
 # Dan Benson (Director, Brothers Farm Ltd), emails of 7 Dec 2026: "all the info you've said is pretty much spot on", photo attached,
 # bus 13/13A. Rory said the photo would be credited to Trehane. Address from his signature. Price and minimum left out (no money on pages).
 dict(slug='trehane-blueberry-pyo', name='Trehane Blueberry PYO', county='Dorset', town='Stapehill Road, Wimborne', place='Wimborne', lat=50.787, lng=-1.935,
      site='https://www.brothersfarm.co.uk', kind='Pick-your-own blueberries &amp; café', tags=['Pick your own', 'Blueberries', 'Café', 'Dogs welcome'],
      photo=('mcp-Gmail-blob-1796660086883-g0xwsk.jpg', 'Visitors at the wooden Flowers barn beside the blueberry bushes at Trehane, with signs pointing to the café and the PYO', 'The Flower Barn by the blueberry field', 'Photograph courtesy of Trehane'),
      hook='Pick-your-own blueberries on Stapehill Road near Wimborne, by Knoll Gardens, from about early July to mid-August, with the Flower Barn Cafe open all year.',
      lead='Blueberry picking runs from roughly early July to mid-August, with the final dates out by mid-June. The Flower Barn Cafe is open all year.',
      boxes=[('C', 'Picking season', 'Roughly <strong>early July to mid-August</strong>, <strong>Tuesday to Sunday, 10am–4pm</strong>. The final dates are out <strong>by mid-June</strong>, so check before you go.'),
             ('C', 'The Flower Barn Cafe', 'Open <strong>all year</strong>, <strong>Wednesday to Sunday</strong> through the winter and spring.'),
             ('C', 'Dogs', 'Dogs on leads are welcome in the <strong>flower field</strong> and on the <strong>terrace</strong>, but <strong>not in the blueberry field</strong>. Inside the barn only <strong>out of season</strong>.')],
      getting='Trehane is on <strong>Stapehill Road, by Knoll Gardens</strong>. The <strong>number 13 / 13A bus</strong> runs between <strong>Wimborne and Ferndown</strong>. (Confirmed by the farm.)',
      facts=[('Where', 'Trehane Nursery, Stapehill Road, Wimborne BH21 7ND'), ('Picking', 'Roughly early July to mid-August'), ('Picking days', 'Tuesday to Sunday, 10am–4pm'),
             ('Dates out', 'By mid-June'), ('Café', 'Flower Barn Cafe, open all year'), ('Dogs', 'On leads; not in the blueberry field'), ('By bus', '13 / 13A, Wimborne–Ferndown')],
      faqs=[('When is blueberry picking at Trehane?', 'Roughly early July to mid-August, Tuesday to Sunday, 10am to 4pm. The final dates are out by mid-June.'),
            ('Is the Flower Barn Cafe at Trehane open in winter?', 'Yes, it’s open all year, Wednesday to Sunday through the winter and spring.'),
            ('Are dogs allowed at Trehane Blueberry PYO?', 'Dogs on leads are welcome in the flower field and on the terrace, but not in the blueberry field, and inside the barn only out of season.'),
            ('Can you get to Trehane by bus?', 'Yes, the number 13 / 13A bus runs between Wimborne and Ferndown.')],
      cal=[('Early July–mid-August', 'PYO blueberries', '<div><dt>July–August</dt><dd>Raspberries')]),
]

for f in FARMS:
    srcfile = f['photo'][0]; f['photo'] = (f['slug'],) + f['photo'][1:]
    f['dims'] = save(srcfile, f'{f["slug"]}-1')
    wr(f'farms/{f["slug"]}.html', fpage(f)); print('farm page', f['slug'])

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
    for f in new_f:
        for when, ev, before in f['cal']:
            assert s.count(before) == 1, before
            s = s.replace(before, f'<div><dt>{when}</dt><dd>{ev} · <a href="/farms/{f["slug"]}">{f["name"]}</a></dd></div>' + before)
    for a, b in (('Fourteen farms we’ve checked', 'Sixteen farms we’ve checked'),
                 ('Fourteen farm shops and pick-your-own farms from Sussex to Yorkshire', 'Sixteen farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))

p = 'index.html'; s = rd(p)
s = s.replace('Fourteen farms from Sussex to Yorkshire', 'Sixteen farms from Sussex to Yorkshire').replace('See all fourteen farms', 'See all sixteen farms')
wr(p, s)

# ---------- vineyard pages ----------
def add_faqs(s, qa):
    html_add = ''.join(f'<div class="fq"><h3>{q}</h3><p>{a}</p></div>' for q, a in qa)
    m = re.search(r'(<h2>Common questions</h2>\n)(.*?)(\n</div>)', s, re.S)
    s = s[:m.end(2)] + html_add + s[m.end(2):]
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    ld = json.loads(m.group(1))
    faq = next(x for x in ld if x.get('@type') == 'FAQPage')
    faq['mainEntity'] += [{'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in qa]
    return s[:m.start(1)] + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + s[m.end(1):]

def add_facts(s, rows):
    i = s.index('</dl>', s.index('<dl class="facts">'))
    return s[:i] + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows) + s[i:]

def touch_sitemap(u):
    p = 'sitemap.xml'; t = rd(p)
    t, k = re.subn(rf'(<loc>{re.escape(BASE + u)}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', t); assert k == 1, u
    wr(p, t)

# Gorsley Vineyard (Tilly, 6 Dec 2026)
p = 'v/gorsley-vineyard.html'; s = rd(p)
if 'Bekesbourne' not in s:
    anchor = '<a class="btn" href="https://www.gorsleyvineyard.co.uk"'
    assert s.count(anchor) == 1
    boxes = ('<div class="estate-answer"><span>Confirmed by the estate</span><h3>Dogs</h3><p><strong>Dogs are welcome, on leads.</strong></p></div>\n'
             '<div class="estate-answer"><span>Confirmed by the estate</span><h3>Children</h3><p>Children are welcome on the <strong>Open Days</strong>, accompanied by an adult, but <strong>not on the group guided tours or guided tastings</strong>.</p></div>\n'
             '<div class="visit"><div class="lbl">Getting there</div><p>Gorsley is <strong>very rural</strong>, but you can do a <strong>long walk from Chartham or Bekesbourne stations</strong>. (Confirmed by the estate.)</p></div>\n')
    s = s.replace(anchor, boxes + anchor)
    s = add_facts(s, [('Dogs', 'Welcome, on leads'), ('Children', 'Open Days, with an adult'), ('By train', 'Long walk from Chartham or Bekesbourne')])
    s = add_faqs(s, [('Are dogs allowed at Gorsley Vineyard?', 'Yes, dogs are welcome on leads.'),
                     ('Can children come to Gorsley Vineyard?', 'Children are welcome on the Open Days with an adult, but not on the group guided tours or guided tastings.'),
                     ('Can you get to Gorsley Vineyard by train?', 'It’s very rural, but you can do a long walk from Chartham or Bekesbourne stations.')])
    wr(p, s); touch_sitemap('/v/gorsley-vineyard'); print('gorsley')

# Loversall Vineyard (Rebecca, 3 and 7 Dec 2026)
p = 'v/loversall-vineyard.html'; s = rd(p)
if 'loversall-vineyard-2' not in s:
    anchor = '<div class="visit"><div class="lbl">Getting there</div>'
    assert s.count(anchor) == 1
    box = ('<div class="estate-answer"><span>Confirmed by the estate</span><h3>Booking and gift cards</h3><p>Tours can <strong>only be booked through the vineyard’s website</strong>, '
           'and the same goes for <strong>gift cards</strong>, which can be used for a tour or for wine bought at the vineyard.</p></div>\n')
    s = s.replace(anchor, box + anchor)
    s = add_facts(s, [('Booking', 'Through the vineyard’s website only')])
    s = add_faqs(s, [('How do you book a tour at Loversall Vineyard?', 'Only through the vineyard’s own website. Gift cards are bought there too, and can be used for a tour or for wine bought at the vineyard.')])
    dims = save('mcp-Gmail-blob-1796660083153-obig4u.png', 'loversall-vineyard-2', maxw=1000)
    ph = phero('loversall-vineyard-2', dims, 'Wine bottles in an ice bucket, tasting glasses and sharing platters set out in a wooden cabin that looks out over the rows of vines at Loversall',
               'Tasting set up in the vineyard cabin', 'Photograph courtesy of Loversall Vineyard', cls='phero tall')
    anchor = '</div>\n<div class="sec"><h2>Nearby in Yorkshire</h2>'
    assert s.count(anchor) == 1
    s = s.replace(anchor, '</div>\n' + ph + '<div class="sec"><h2>Nearby in Yorkshire</h2>')
    wr(p, s); touch_sitemap('/v/loversall-vineyard'); print('loversall')

# ---------- sitemap + llms.txt ----------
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
