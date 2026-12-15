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
TODAY = '2026-12-15'
RES = '/root/.claude/projects/-home-claude/df6a2e81-fe5f-53cc-af6b-52c151abf07b/tool-results/'
P_BUCK = RES + 'mcp-Gmail-blob-1797351394089-qresf8.jpg'
P_STOKE = RES + 'mcp-Gmail-blob-1797351396448-t9lxb7.jpg'
g['FTPL'] = re.sub(r'<script type="application/ld\+json" data-tt="page">.*?</script>\n?', '', g['FTPL'], flags=re.S)
def save(srcfile, name, maxw=1200):
    im = ImageOps.exif_transpose(Image.open(srcfile)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size

FARMS = [
 dict(slug='bucklebury-farm', name='Bucklebury Farm', county='Berkshire', town='Bucklebury, West Berkshire', place='Bucklebury', lat=51.43, lng=-1.18,
      site='https://www.buckleburyfarm.co.uk', kind='Farm park', tags=['Deer safari', 'Lambs in April', 'Indoor soft play', 'Tractor rides'],
      photo=(P_BUCK, 'A stag with large antlers walking across a grassy hill under a blue sky', 'A stag in the deer park at Bucklebury Farm', 'Photograph courtesy of Bucklebury Farm'),
      hook='A farm park at Bucklebury in West Berkshire with a deer park you can tour by tractor ride, newborn deer calves in spring, lamb bottle-feeding in April and an indoor soft play.',
      lead='The farm’s own tip for a first visit: do not miss the tractor ride and the indoor soft play.',
      boxes=[('C', 'Deer safari', 'The <strong>tractor rides through the deer park</strong> run in <strong>spring and summer</strong>, and the farm confirms they are on for <strong>2027</strong>. You will see <strong>Red, Sika, Fallow and Axis deer</strong>.'),
             ('C', 'Deer calves', 'The newborn deer calves arrive in the <strong>spring</strong>.'),
             ('C', 'Lambs', 'Lamb bottle-feeding sessions usually run in <strong>April</strong>.'),
             ('C', 'Dogs', '<strong>Dogs cannot come around the farm.</strong> The farm’s own website FAQs say dogs are welcome in the cafe and the farm shop.'),
             ('C', 'Don’t miss', 'The <strong>tractor ride</strong> and the <strong>indoor soft play</strong>.')],
      getting=None,
      facts=[('Where', 'Bucklebury, West Berkshire'), ('Deer safari', 'Tractor rides in spring and summer'), ('Deer calves', 'Born in spring'), ('Lamb feeding', 'Usually April'),
             ('Dogs', 'Not around the farm; welcome in the cafe and farm shop'), ('Indoor play', 'Indoor soft play')],
      faqs=[('When can you see the deer at Bucklebury Farm?', 'The tractor rides through the deer park run in spring and summer, and the farm confirms they will run in 2027. The deer are Red, Sika, Fallow and Axis. The newborn calves arrive in the spring.'),
            ('When is lamb feeding at Bucklebury Farm?', 'Lamb bottle-feeding sessions usually run in April.'),
            ('Are dogs allowed at Bucklebury Farm?', 'Dogs cannot come around the farm. The farm’s own website FAQs say dogs are welcome in the cafe and the farm shop.'),
            ('What should you not miss at Bucklebury Farm?', 'The farm’s own answer: the tractor ride and the indoor soft play.')],
      cal=[]),
 dict(slug='farmer-palmers', name='Farmer Palmer’s Farm Park', county='Dorset', town='Organford, near Poole', place='Organford', lat=50.74, lng=-2.08,
      site='https://www.farmerpalmers.co.uk', kind='Children’s farm park', tags=['Farm park', 'Lambs at Easter', 'Hen House restaurant', 'Under 8s'],
      photo=None,
      hook='A children’s farm park at Organford near Poole in Dorset, designed for families with children aged 8 and under, with lambs over the Easter holidays and the Hen House restaurant.',
      lead='The farm park reopens for 2027 on 9 January.',
      boxes=[('C', 'Reopening', 'Farmer Palmer’s <strong>reopens for 2027 on 9 January</strong>.'),
             ('C', 'Lambs', 'The lambs are typically born over the <strong>Easter holidays</strong>, and the farm confirms that is the plan for <strong>2027</strong> too.'),
             ('C', 'The sheep', 'Visitors can meet the sheep, including <strong>Jacobs, Valais, Jalais and Shetlands</strong>. Some live outside, and there is a <strong>full timetable of activities on the farm’s website</strong>.'),
             ('C', 'The Hen House', 'The <strong>Hen House restaurant is open every day the farm park is open</strong>.'),
             ('S', 'Who it is for', 'The farm park is designed for <strong>families with children aged 8 and under</strong>, with over 23 indoor and outdoor attractions.'),
             ('S', 'Booking', 'The farm’s own website says its events need to be <strong>pre-booked</strong>. Check the events page before you go.')],
      getting=None,
      facts=[('Where', 'Wareham Road, Organford, Poole, Dorset (BH16 6EU)'), ('Reopens', '9 January 2027'), ('Lambs', 'Usually over the Easter holidays'),
             ('Hen House', 'Open every day the farm park is'), ('Best for', 'Children aged 8 and under')],
      faqs=[('When does Farmer Palmer’s reopen in 2027?', 'Farmer Palmer’s reopens for 2027 on 9 January.'),
            ('When are the lambs at Farmer Palmer’s?', 'The lambs are typically born over the Easter holidays, and the farm confirms that is the plan for 2027.'),
            ('Is the Hen House open every day?', 'Yes. The Hen House restaurant is open every day the farm park is open.'),
            ('Who is Farmer Palmer’s for?', 'It is designed for families with children aged 8 and under.')],
      cal=[]),
 dict(slug='wroxham-barns', name='Wroxham Barns', county='Norfolk', town='Hoveton, near Wroxham', place='Hoveton', lat=52.72, lng=1.42,
      site='https://www.wroxhambarns.co.uk', kind='Shopping village &amp; adventure farm', tags=['Shopping village', 'Courtyard Café', 'Adventure Farm', 'Lambing Live'],
      photo=None,
      hook='A shopping village and adventure farm at Hoveton in Norfolk, with independent shops and studios and a courtyard café you can visit without going into the adventure farm.',
      lead='The shopping village and café are free to enter. The farm’s own tip: head for the independent shopping studios for handmade items by local artisans.',
      boxes=[('C', 'Shopping village and café', 'The <strong>shopping village and café are free to enter</strong>, and you can pop in for cake and afternoon tea without visiting the farm. The <strong>Adventure Farm is the ticketed part</strong>.'),
             ('C', 'Don’t miss', 'The farm recommends the <strong>independent shopping studios</strong>, for handmade items by talented artisans.'),
             ('C', 'Lambing Live', 'Lambing Live runs in the <strong>February half term (12 to 20 February 2027)</strong> and again <strong>during Easter</strong>.'),
             ('C', 'Adventure Farm', 'Visitors can <strong>hand-feed the goats, sheep and alpacas every day the Adventure Farm is open</strong>.'),
             ('C', 'Pumpkins', 'Pumpkin picking is planned again for autumn 2027, on <strong>weekends in October and then October half term</strong>.'),
             ('S', 'This winter', 'The Adventure Farm is <strong>closed until Saturday 16 January</strong>, apart from the Christmas Experience dates. The Play Barn Café is open daily 10am to 3pm, the Shopping Village 10am to 4pm (opening days vary between shops and studios) and the Courtyard Café daily 10am to 4pm.')],
      getting=None,
      facts=[('Where', 'Tunstead Road, Hoveton, Norfolk (NR12 8QU)'), ('Shopping village and café', 'Free to enter'), ('Adventure Farm', 'Ticketed, closed until 16 Jan 2027'),
             ('Lambing Live', '12 to 20 Feb 2027 and during Easter'), ('Pumpkins', 'Weekends in October and October half term, 2027')],
      faqs=[('Do you need a ticket to visit Wroxham Barns?', 'Not for the shopping village and café, which are free to enter. The Adventure Farm is ticketed.'),
            ('When is Lambing Live at Wroxham Barns?', 'It runs in the February half term, 12 to 20 February 2027, and again during Easter.'),
            ('Can you feed the animals at Wroxham Barns?', 'Yes. Visitors can hand-feed the goats, sheep and alpacas every day the Adventure Farm is open.'),
            ('Is there pumpkin picking at Wroxham Barns?', 'Yes, it is planned again for autumn 2027, on weekends in October and then October half term.')],
      cal=[]),
 dict(slug='stoke-fruit-farm', name='Stoke Fruit Farm and Sam’s Sunflowers', county='Hampshire', town='Hayling Island', place='Hayling Island', lat=50.80, lng=-0.98,
      site='https://www.stokefruitfarm.co.uk', kind='Farm shop &amp; sunflower fields', tags=['Farm shop', 'Free range eggs', 'Sunflower picking', 'Dog nights'],
      photo=(P_STOKE, 'Rows of sunflowers in full bloom stretching to the horizon under a blue sky with clouds', 'The sunflower fields at Sam’s Sunflowers on Hayling Island', 'Photograph courtesy of Stoke Fruit Farm and Sam’s Sunflowers'),
      hook='A family-run farm shop on Hayling Island with free range eggs from its own hens, and Sam’s Sunflowers, where you can pick sunflowers and wildflowers in late summer.',
      lead='The farm’s own tip: get lost in the fields and enjoy being out in the fresh air. 2027 is the tenth year of the sunflowers.',
      boxes=[('C', 'Sunflowers in 2027', 'The sunflowers run from the <strong>last week of July to the first week of September</strong>, weather permitting. <strong>General admission is on the gate</strong> for flower picking. The evening events, such as Hoedown nights and live music, <strong>need a ticket in advance and do sell out</strong>. They tend to go on the farm’s website around June.'),
             ('C', 'The farm shop', 'Open <strong>Monday to Saturday 8.30am to 5.30pm and Sunday 9.30am to 4pm</strong>, slightly adjusted over Christmas week and otherwise the same all year.'),
             ('C', 'Dogs', '<strong>Dogs are welcome on Thursday evenings from 5pm</strong>. There is also a <strong>dog weekend</strong>, date to be confirmed.'),
             ('C', 'Footgolf', '<strong>Footgolf will be returning</strong> in 2027.'),
             ('S', 'Two places', 'The farm shop is at <strong>77 Havant Road, Hayling Island (PO11 0PT)</strong>. The sunflower fields are <strong>not at the farm shop</strong>: use postcode <strong>PO11 0RT</strong> for them.'),
             ('C', 'Don’t miss', 'Get lost in the fields and enjoy being out in nature. <strong>2027 is the tenth year of the sunflowers</strong>, and the farm says there may be a few surprises.')],
      getting='To the sunflower fields without a car: take the <strong>30 or 31 bus from Havant bus station to Castleman’s Lane</strong>, then it is about a <strong>5 minute walk down Castleman’s Lane and 15 minutes on the farm track</strong>, past the chickens that lay the eggs for the farm shop. The route is signposted. The taxi postcode is <strong>PO11 0RT</strong>. (Confirmed by the farm.)',
      facts=[('Farm shop', '77 Havant Road, Hayling Island (PO11 0PT)'), ('Farm shop hours', 'Mon to Sat 8.30am to 5.30pm, Sun 9.30am to 4pm'), ('Sunflower fields', 'PO11 0RT, last week of July to first week of September 2027'),
             ('Dogs', 'Thursday evenings from 5pm, plus a dog weekend (date to be confirmed)'), ('Footgolf', 'Returning in 2027'), ('Getting there', '30 or 31 bus from Havant, then a signposted walk')],
      faqs=[('When are Sam’s Sunflowers open in 2027?', 'From the last week of July to the first week of September, weather permitting. General admission is on the gate for flower picking. The evening events need a ticket in advance.'),
            ('Are dogs allowed at Sam’s Sunflowers?', 'Dogs are welcome on Thursday evenings from 5pm. There is also a dog weekend, with the date to be confirmed.'),
            ('When is the Stoke Fruit Farm shop open?', 'Monday to Saturday 8.30am to 5.30pm and Sunday 9.30am to 4pm, slightly adjusted over Christmas week.'),
            ('Can you get to the sunflower fields without a car?', 'Yes. Take the 30 or 31 bus from Havant bus station to Castleman’s Lane, then walk about 5 minutes down the lane and 15 minutes along the signposted farm track. The taxi postcode is PO11 0RT.')],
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
    for a, b in (('Twenty-four farms we’ve checked', 'Twenty-eight farms we’ve checked'),
                 ('Twenty-four farm shops and pick-your-own farms from Sussex to Yorkshire', 'Twenty-eight farm shops and pick-your-own farms from Sussex to Yorkshire')):
        assert a in s, a
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    wr(p, s); print('farms hub +', len(new_f))
    p = 'index.html'; h = rd(p)
    h = h.replace('Twenty-four farms from Sussex to Yorkshire', 'Twenty-eight farms from Sussex to Yorkshire').replace('See all twenty-four farms', 'See all twenty-eight farms')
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

# ---- What's on events (data/events.json) ----
EV = [
 dict(slug='ridgeview-wine-estate', start='2027-01-17', end='2027-01-17', when='Sun 17 Jan', src='estate', url='https://www.ridgeview.co.uk/visit/events/',
      text='Plant-based cheese and wine tasting: a tasting in collaboration with La Fauxmagerie.'),
 dict(slug='ridgeview-wine-estate', start='2027-01-31', end='2027-01-31', when='Sun 31 Jan', src='estate', url='https://www.ridgeview.co.uk/visit/events/',
      text='Plant-based cheese and wine tasting: a second tasting in collaboration with La Fauxmagerie.'),
 dict(slug='ridgeview-wine-estate', start='2027-02-18', end='2027-02-18', when='Thu 18 Feb', src='estate', url='https://www.ridgeview.co.uk/visit/events/',
      text='The Grape British Quiz: a fun quiz evening with food, wine and trivia.'),
 dict(slug='ridgeview-wine-estate', start='2027-07-16', end='2027-07-16', when='Fri 16 Jul', src='estate', url='https://www.ridgeview.co.uk/visit/events/',
      text='Bottles and Brushstrokes: a paint and sip evening next to the vines.'),
 dict(slug='ridgeview-wine-estate', start='2027-08-12', end='2027-08-12', when='Thu 12 Aug', src='estate', url='https://www.ridgeview.co.uk/visit/events/',
      text='Fizz and Chips: a wine and crisp pairing.'),
 dict(slug='wroxham-barns', start='2026-12-19', end='2026-12-22', when='19 to 22 Dec', src='website', url='https://www.wroxhambarns.co.uk/plan-your-visit/whats-on/the-christmas-experience/',
      text='The Christmas Experience: a private visit to Santa in his grotto, plus festive activities, shows and animal encounters across the Adventure Farm.'),
 dict(slug='wroxham-barns', start='2026-12-19', end='2026-12-20', when='19 and 20 Dec, 11am to 1pm', src='website', url='https://www.wroxhambarns.co.uk/plan-your-visit/whats-on/christmas-crafting-lanterns-cards/',
      text='Christmas crafting, lanterns and cards: festive crafting with Norfolk Children’s Book Centre, making a paper lantern and decorating Christmas cards to take home.'),
 dict(slug='wroxham-barns', start='2026-12-31', end='2026-12-31', when='Thu 31 Dec, 4pm to 8pm', src='website', url='https://www.wroxhambarns.co.uk/plan-your-visit/whats-on/new-years-eve-party-night/',
      text='New Year’s Eve party night: a family celebration with low-bang fireworks and entertainment, bringing midnight forward to welcome 2027.'),
 dict(slug='wroxham-barns', start='2027-02-12', end='2027-02-20', when='12 to 20 Feb (half term)', src='estate', url='https://www.wroxhambarns.co.uk',
      text='Lambing Live: the lambing area in the February half term, with pregnant ewes and newborn lambs. It runs again during Easter.'),
 dict(slug='farmer-palmers', start='2026-12-11', end='2026-12-24', when='11 to 24 Dec', src='website', url='https://www.farmerpalmers.co.uk/events/farmer-palmers-family-christmas-dorset-santa-twilight/',
      text='Family Christmas, Santa and Twilight: Christmas at the farm park from 11 to 24 December.'),
 dict(slug='farmer-palmers', start='2027-01-09', end='2027-01-09', when='Sat 9 Jan', src='estate', url='https://www.farmerpalmers.co.uk',
      text='Farm park reopens for 2027: Farmer Palmer’s opens its gates again for the new season.'),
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
