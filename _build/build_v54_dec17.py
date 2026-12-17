# v54 (17 Dec 2026, Wren): Bocketts Farm Park, Manor Farm Fruits, Writtle Sunflowers pages; Larkhill, Stanlake, Carvers Hill updates; What's on events.
# v53 (15 Dec 2026, Wren): four new farm pages from confirmed replies, plus the day's What's on events.
# - Bucklebury Farm (Ally Meier, 15 Dec) - photo sent by the farm, credited to Bucklebury Farm.
# - Farmer Palmer's Farm Park (Sandra Palmer-Snellin, 15 Dec) - no photo.
# - Wroxham Barns (Bex, Head of Marketing, 14 Dec) - no photo.
# - Stoke Fruit Farm and Sam's Sunflowers (Lizzie, 15 Dec) - photo sent by the farm.
# Events: Ridgeview x4 (estate email 14 Dec), Wroxham Barns x4, Farmer Palmer's x2. No prices.
import os, re, json
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_v46_dec04.py'), encoding='utf-8').read()
g = {'__file__': os.path.join(HERE, 'build_v46_dec04.py')}
exec(src.split('\nFARMS = [')[0], g)
fpage, rd, wr, plain, nearby, BASE, SITE = g['fpage'], g['rd'], g['wr'], g['plain'], g['nearby'], g['BASE'], g['SITE']
TODAY = '2026-12-17'
RES = '/root/.claude/projects/-home-claude/514934fb-d962-5158-8fac-a36075683420/tool-results/'
g['FTPL'] = re.sub(r'<script type="application/ld\+json" data-tt="page">.*?</script>\n?', '', g['FTPL'], flags=re.S)
def save(srcfile, name, maxw=1200):
    im = ImageOps.exif_transpose(Image.open(srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size

P_BOCK = RES + 'mcp-Gmail-blob-1797524187280-6ok2cs.jpg'
P_WRIT = RES + 'mcp-Gmail-blob-1797524187787-gvi45o.jpg'
FARMS = [
 dict(slug='bocketts-farm-park', name='Bocketts Farm Park', county='Surrey', town='Fetcham, near Leatherhead', place='Leatherhead', lat=51.29, lng=-0.35,
      site='https://www.bockettsfarm.co.uk', kind='Farm park', tags=['Pig race', 'Lambing', 'Play barn', 'Tearooms'],
      photo=(P_BOCK, 'Young pigs racing across a grass field while a crowd of children watches over a wooden fence', 'The daily pig race at Bocketts Farm Park', 'Photograph courtesy of Bocketts Farm Park'),
      hook='A farm park near Leatherhead in Surrey with a famous daily pig race, lambing at February half term and Easter, and tearooms where supervised dogs are welcome outside.',
      lead='The farm’s own tip for a first visit: do not miss the famous daily pig race.',
      boxes=[('C', 'Lambing', 'Lambing happens during <strong>February half term</strong>, with the main lambing event at <strong>Easter</strong>, and a small number of lambs born at Christmas.'),
             ('C', 'Booking', 'The farm recommends <strong>pre-booking online</strong> to guarantee admission, particularly on peak days and event days. Tickets can be bought on arrival only <strong>subject to availability</strong>.'),
             ('C', 'Dogs', '<strong>Dogs cannot come into the farm park.</strong> They are welcome in the <strong>outdoor area of the Tearooms</strong> if supervised, and there are walks in the surrounding <strong>Norbury Park</strong>.'),
             ('C', 'Play barn', 'The play barn is the former lambing shed.'),
             ('C', 'Don’t miss', 'The <strong>famous daily pig race</strong>.')],
      getting=None,
      facts=[('Where', 'Fetcham, near Leatherhead, Surrey'), ('Lambing', 'February half term, main event at Easter'), ('Booking', 'Pre-book online recommended'),
             ('Dogs', 'Not in the farm park; welcome in the Tearooms outdoor area if supervised'), ('Don’t miss', 'The daily pig race')],
      faqs=[('When is lambing at Bocketts Farm Park?', 'Lambing happens during February half term, with the main lambing event at Easter, and a small number of lambs are born at Christmas.'),
            ('Do you need to book Bocketts Farm Park?', 'The farm recommends pre-booking online to guarantee admission, especially on peak days and event days. Tickets can be bought on arrival only subject to availability.'),
            ('Are dogs allowed at Bocketts Farm Park?', 'Dogs cannot come into the farm park, but they are welcome in the outdoor area of the Tearooms if supervised.'),
            ('What should you not miss at Bocketts Farm Park?', 'The farm’s own answer: the famous daily pig race.')],
      cal=[]),
 dict(slug='manor-farm-fruits', name='Manor Farm Fruits', county='Staffordshire', town='Hints, near Tamworth', place='Tamworth', lat=52.64, lng=-1.72,
      site='https://www.manorfarmfruits.co.uk', kind='Pick-your-own farm', tags=['Strawberry PYO', 'Tulips of Tamworth', 'Pumpkin Fest', 'Christmas experience'],
      photo=None,
      hook='A pick-your-own fruit farm at Hints near Tamworth with 17 acres of strawberry picking, new tulip fields for spring 2027, Pumpkin Fest and a Christmas experience.',
      lead='The farm is putting a lot into Tulips of Tamworth, its first tulip event, in spring 2027.',
      boxes=[('C', 'Pick your own', 'The farm usually opens to the public for picking <strong>around mid May</strong>, weather permitting. It has <strong>17 acres</strong> for pick-your-own and uses polytunnels as well as outdoor picking, so it does not have to close after a busy weekend.'),
             ('C', 'Tulips of Tamworth', 'The new tulip event is hoped to open <strong>from mid March to the end of April 2027</strong>, weather permitting, and will be <strong>pre-booked</strong>. It is the farm’s first tulip event.'),
             ('C', 'Strawberry season pass', 'The summer strawberry pass covers <strong>strawberries only</strong>. It does not include the tulips.'),
             ('C', 'Pumpkin Fest', 'The 2027 dates are likely to be <strong>the first two weekends of October and then all of October half term</strong>.'),
             ('C', 'Christmas', 'The Christmas experience is running now and is planned again next year, on <strong>weekends and the week leading up to Christmas Day</strong>.')],
      getting=None,
      facts=[('Where', 'Watling Street, Hints, Tamworth (B78 3DF)'), ('Pick your own', 'Usually from mid May, 17 acres'), ('Tulips of Tamworth', 'Hoped mid March to end of April 2027, pre-booked'),
             ('Pumpkin Fest', 'First two weekends of October, then October half term (likely)'), ('Christmas', 'Weekends and the week before Christmas')],
      faqs=[('When does strawberry picking start at Manor Farm Fruits?', 'The farm usually opens to the public around mid May, weather permitting. It has 17 acres for pick-your-own.'),
            ('When are Tulips of Tamworth in 2027?', 'The farm hopes to open from mid March to the end of April 2027, weather permitting. It will be pre-booked, and it is the farm’s first tulip event.'),
            ('Does the strawberry pass include the tulips?', 'No. The summer strawberry pass is for strawberries only.'),
            ('When is Pumpkin Fest at Manor Farm Fruits?', 'The 2027 dates are likely to be the first two weekends of October and then all of October half term.')],
      cal=[]),
 dict(slug='writtle-sunflowers', name='Writtle Sunflowers', county='Essex', town='Writtle, near Chelmsford', place='Writtle', lat=51.73, lng=0.43,
      site='https://www.writtlesunflowers.co.uk', kind='Sunflower and flower picking', tags=['Sunflower picking', 'Mixed flower patch', 'Plum patch', 'Classes'],
      photo=(P_WRIT, 'A hand-painted bumblebee on a slice of wood in a field of sunflowers and marigolds', 'A painted bumblebee sign among the flowers at Writtle Sunflowers', 'Photograph by Kerry Green Photography'),
      hook='A pick-your-own flower field at Writtle near Chelmsford in Essex, with sunflowers, mixed flower and plum patches, evening events and classes, celebrating its 25th year in 2027.',
      lead='The farm’s own advice: take your time. Half the joy is the open space and the unhurried atmosphere, and picking some flowers to take home.',
      boxes=[('C', 'Opening in 2027', 'The field is hoping to open <strong>around 17 July 2027</strong>, with tickets on sale <strong>at the beginning of July</strong>. Everything is still in the planning stages.'),
             ('C', 'Events', 'Sunday Sundowners and Friday late openings are expected to return, and the field hopes to run <strong>a few spring events to celebrate its 25th year</strong>.'),
             ('C', 'Classes', 'All the old favourite classes are expected back, with a few new ones hoped for.'),
             ('C', 'What you can pick', 'The <strong>plum patch</strong> and the <strong>mixed flower patch</strong> are both planned again.'),
             ('C', 'Facilities', 'The farm is working on a baby changing and accessible toilet, but it is not confirmed yet.'),
             ('C', 'Don’t miss', 'Take your time, and <strong>pick some flowers to take home</strong>.')],
      getting=None,
      facts=[('Where', 'Writtle, near Chelmsford, Essex'), ('Opening', 'Hoping to open around 17 July 2027'), ('Tickets', 'Hoped on sale at the beginning of July'),
             ('Events', 'Sunday Sundowners and Friday late openings expected'), ('25th year', 'A few spring events hoped for')],
      faqs=[('When does Writtle Sunflowers open in 2027?', 'The field is hoping to open around 17 July 2027, with tickets on sale at the beginning of July. Plans are still being finalised.'),
            ('Does Writtle Sunflowers run evening events?', 'Sunday Sundowners and Friday late openings are expected to return, and a few spring events are hoped for to celebrate its 25th year.'),
            ('What can you pick at Writtle Sunflowers?', 'Sunflowers, plus the plum patch and the mixed flower patch, which are both planned again.')],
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
    for a, b in (('Twenty-eight farms we’ve checked', 'Thirty-one farms we’ve checked'),
                 ('Twenty-eight farm shops and pick-your-own farms from Sussex to Yorkshire', 'Thirty-one farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))
    p = 'index.html'; h = rd(p)
    h = h.replace('Twenty-eight farms from Sussex to Yorkshire', 'Thirty-one farms from Sussex to Yorkshire').replace('See all twenty-eight farms', 'See all twenty-eight farms')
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


# ---- page corrections from estate emails ----
def edit(p, a, b):
    s = rd(p); assert a in s, (p, a[:60]); wr(p, s.replace(a, b, 1))
edit('v/larkhill-vineyard.html', '<p>Likely from the <strong>end of May through the summer</strong>, with local independent food pop-ups. Dates to be confirmed.</p>',
     '<p>Back on <strong>Friday 21 May 2027</strong> and running until <strong>early September</strong>, with local independent food pop-ups. The cellar door also reopens on <strong>Saturday 1 May</strong>, every Saturday from 12 to 5pm until the end of September.</p>')
edit('v/larkhill-vineyard.html', 'Friday hours are still to be decided.', 'The Friday Summer Pop-Ups start on 21 May 2027 and run until early September.')
edit('v/stanlake-park.html', '<h3>Wine bar hours</h3>', '<h3>Wine bar hours</h3>')
s = rd('v/stanlake-park.html')
m = re.search(r'<div class="estate-answer"><span>Confirmed by the estate</span><h3>Wine bar hours</h3>.*?</div>', s, re.S)
add = '<div class="estate-answer"><span>Confirmed by the estate</span><h3>Christmas week</h3><p>The wine bar is open on the public holiday Mondays, <strong>21 and 28 December, 9am to 6pm</strong>, and is open <strong>9am to 6pm on Easter Monday</strong>.</p></div>'
wr('v/stanlake-park.html', s[:m.end()] + add + s[m.end():])
s = rd('v/carvers-hill-estate.html')
m = re.search(r'<div class="estate-answer">.*?</div>', s, re.S)
add = ('<div class="estate-answer"><span>Confirmed by the estate</span><h3>New in 2027</h3><p><strong>Picnics Amongst the Vines</strong> are self-guided: collect your basket, blanket and glasses and find your spot on the estate. Booking is required. The estate also hosts a <strong>Valentine’s Food and Wine Pairings Evening on Friday 12 February 2027</strong> and a <strong>music event on 19 March</strong>, with details to follow.</p></div>')
wr('v/carvers-hill-estate.html', s[:m.end()] + add + s[m.end():])

EV = [
 dict(slug='carvers-hill-estate', start='2027-02-12', end='2027-02-12', when='Fri 12 Feb', src='estate', url='https://carvershillestate.com',
      text='Valentine’s Food and Wine Pairings Evening: three wines matched with canapes chosen by the winemaker, in the Cedar room of the winery. Book ahead.'),
 dict(slug='larkhill-vineyard', start='2026-12-19', end='2026-12-19', when='Sat 19 Dec, 12 to 5pm', src='estate', url='https://www.larkhillvineyard.co.uk/visitus',
      text='Saturday cellar door: open from 12 to 5pm for wine flights and more.'),
 dict(slug='stanlake-park', start='2026-12-21', end='2026-12-21', when='Mon 21 Dec, 9am to 6pm', src='estate', url='https://stanlakepark.com',
      text='Bank holiday Monday opening: the wine bar is open 9am to 6pm on Monday 21 December.'),
 dict(slug='stanlake-park', start='2026-12-28', end='2026-12-28', when='Mon 28 Dec, 9am to 6pm', src='estate', url='https://stanlakepark.com',
      text='Bank holiday Monday opening: the wine bar is open 9am to 6pm on Monday 28 December.'),
 dict(slug='stanlake-park', start='2027-01-06', end='2027-01-06', when='Wed 6 Jan', src='estate', url='https://stanlakepark.com',
      text='Sip Relax Restore: a January event at Stanlake Park.'),
 dict(slug='stanlake-park', start='2027-01-13', end='2027-01-13', when='Wed 13 Jan', src='estate', url='https://stanlakepark.com',
      text='Sip Relax Restore: a second January date at Stanlake Park.'),
 dict(slug='stanlake-park', start='2027-01-22', end='2027-01-22', when='Fri 22 Jan', src='estate', url='https://stanlakepark.com',
      text='Owls and Vine: an evening at Stanlake Park with Berkshire Birds of Prey.'),
 dict(slug='stanlake-park', start='2027-01-24', end='2027-01-24', when='Sun 24 Jan, 10am to 6pm', src='estate', url='https://stanlakepark.com',
      text='WSET Level 1 wine course: a one-day course at Stanlake Park, 10am to 6pm.'),
 dict(slug='stanlake-park', start='2027-02-11', end='2027-02-11', when='Thu 11 Feb', src='estate', url='https://stanlakepark.com',
      text='Colour Style and Sip: a Galentine’s evening at Stanlake Park.'),
 dict(slug='stanlake-park', start='2027-02-21', end='2027-02-21', when='Sun 21 Feb, 10am to 6pm', src='estate', url='https://stanlakepark.com',
      text='WSET Level 1 wine course: a one-day course at Stanlake Park, 10am to 6pm.'),
]
ep = os.path.join(os.path.dirname(SITE), 'data', 'events.json')
d = json.load(open(ep, encoding='utf-8'))
have = {(e['slug'], e['start'], e['text'].split(':')[0]) for e in d['events']}
added = 0
for e in EV:
    k = (e['slug'], e['start'], e['text'].split(':')[0])
    if k not in have:
        d['events'].append(e); added += 1
json.dump(d, open(ep, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('events added', added)
