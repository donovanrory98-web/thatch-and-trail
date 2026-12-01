# v41 (1 Dec 2026, Wren): today's confirmed replies.
# - Rowfant Vineyard: the estate's own photo on its page
# - New estate-verified pages: Abingworth Vineyard (West Sussex), Gorsley Vineyard (Kent), Rowton Vineyard (Shropshire)
# - New farm page: Crockford Bridge Farm (Surrey), added to the /farms/ hub
# Facts come only from each business's emails to Thatch & Trail and their own websites. No prices.
import os, re, json, html, math
from PIL import Image

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://thatchandtrail.com'
TODAY = '2026-12-01'
MONTH = 'December 2026'
TR = '/root/.claude/projects/-home-claude/9c3a883d-dc20-5a73-a2ee-794b0396dcc7/tool-results/'

def rd(p): return open(os.path.join(SITE, p), encoding='utf-8').read()
def wr(p, s):
    fp = os.path.join(SITE, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(s)
def plain(s): return html.unescape(re.sub(r'<[^>]+>', '', s))
def poss(n): return n + ('’' if plain(n).endswith('s') else '’s')
def sub1(pat, rep, s, flags=0):
    s2, k = re.subn(pat, lambda m: rep, s, count=1, flags=flags); assert k == 1, pat; return s2
def key(n): return plain(n).lower().removeprefix('the ')

def save_photo(src, slug, thumb=False):
    im = Image.open(TR + src).convert('RGB')
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{slug}-1.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{slug}-1.webp'), quality=80)
    if thumb:  # 720x540 centre crop, as the other Sussex thumbs
        w, h = im.size; tw = min(w, round(h * 4 / 3)); th = round(tw * 3 / 4)
        t = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize((720, 540), Image.LANCZOS)
        t.save(os.path.join(SITE, f'img/thumbs/{slug}.webp'), quality=78)
        t.save(os.path.join(SITE, f'img/thumbs/{slug}.jpg'), quality=80, optimize=True)
    return im.size

def phero(slug, dims, alt, cap, credit, up='../'):
    w, h = dims
    return (f'<div class="phero"><picture><source srcset="{up}img/{slug}-1.webp" type="image/webp"><img src="{up}img/{slug}-1.jpg" alt="{html.escape(alt)}" '
            f'loading="lazy" width="{w}" height="{h}"></picture><div class="phcap">{cap} · {credit}</div></div>\n')

# =====================================================================
# 1. Rowfant: the estate's photo (sent 30 Nov "for you to use on the page")
# =====================================================================
p = 'v/rowfant-vineyard.html'; s = rd(p)
if 'class="phero"' not in s:
    dims = save_photo('mcp-Gmail-blob-1796141868830-ivozgq.jpg', 'rowfant-vineyard')
    ph = phero('rowfant-vineyard', dims, 'Rows of Bacchus vines in summer at Rowfant Vineyard, with woodland behind', 'The Bacchus vines at Rowfant in summer', 'Photograph courtesy of Rowfant Vineyard')
    assert s.count('</div>\n\n<div class="cols">') == 1
    s = s.replace('</div>\n\n<div class="cols">', '</div>\n' + ph + '<div class="cols">')
    s = re.sub(r'<meta content="[^"]*" (property="og:image"|name="twitter:image")/>', lambda m: f'<meta content="{BASE}/img/rowfant-vineyard-1.jpg" {m.group(1)}/>', s)
    wr(p, s)
    print('rowfant photo added')

# =====================================================================
# 2. New estate-verified vineyard pages
# =====================================================================
E = [
 dict(slug='abingworth-vineyard', name='Abingworth Vineyard', r='sussex', county='West Sussex', town='Thakeham, near Pulborough',
      lat=50.951, lng=-0.427, site='https://www.abingworthvineyard.com', food=False, stay=False,
      trail=('Horsham', 'Horsham &amp; the Arun Valley', '/trail/horsham-arun-valley', 'Horsham &amp; Arun Valley'),
      rail='Pulborough or Billingshurst (12 min taxi)',
      photo=('mcp-Gmail-blob-1796141876651-62cnp3.jpg', 'Rows of vines at Abingworth in early summer, looking out to the South Downs', 'The vineyard at Abingworth, looking to the Downs', 'Photograph courtesy of Abingworth Vineyard'),
      hook='A young family-run estate at Thakeham, planted in 2022, making English still and sparkling wine, with pop-up tours and tastings in summer and seasonal events in the winery.',
      lead='Abingworth is new to visitors: summer 2026 was its first season open to the public. There’s no visitor centre yet, so call ahead to drop in, or book one of the summer pop-up tours.',
      boxes=[('C', 'Pop-up tours and tastings', 'Held in the <strong>summer months</strong> and booked on Abingworth’s website. The estate hopes to have the <strong>summer 2027 tours bookable in early 2027</strong>.'),
             ('C', 'Events in the vines', 'Other pop-ups through the year, including <strong>Sip and Sketch</strong>, <strong>Pilates in the Vines</strong> and <strong>Christmas in the Winery</strong>.'),
             ('C', 'Calling in', 'There’s no full vineyard shop yet, so <strong>call ahead</strong>. With notice they can usually fit in a visit, and it’s easiest on <strong>weekdays during office hours</strong>.'),
             ('C', 'Private tours and tastings', 'There’s no set minimum, but they’re usually for <strong>around six or more</strong>. Arrange through the estate’s contact page.'),
             ('C', 'A young estate', 'The vines were planted in <strong>2022</strong> and the winery was finished in <strong>2026</strong>. A visitor centre is planned but will take some time.'),
             ('C', 'Food nearby', 'The estate’s own suggestions: <strong>Chalk at Wiston</strong>, <strong>Kinsbrook</strong> just down the road, <strong>The White Lion</strong> pub and the café at <strong>Abingworth Meadows</strong>.')],
      getting='The nearest stations are <strong>Pulborough</strong> and <strong>Billingshurst</strong>, each about <strong>12 minutes by taxi</strong>. Parking on site is limited. (From their website.)',
      facts=[('Where', 'Champions Farm, Thakeham, West Sussex'), ('Tours', 'Pop-ups in summer, book online'), ('Drop-ins', 'Call ahead; easiest on weekdays'),
             ('Private tours', 'Usually six or more'), ('Planted', '2022'), ('By train', 'Pulborough or Billingshurst, 12 min taxi')],
      faqs=[('Can you visit Abingworth Vineyard?', 'Yes. Pop-up tours and tastings run in the summer months and are booked on the estate’s website. To drop in at other times, call ahead.'),
            ('When will Abingworth’s 2027 tours be bookable?', 'The estate hopes to have the summer 2027 tours on its website in early 2027.'),
            ('Is there food at Abingworth Vineyard?', 'Not yet. The estate suggests Chalk at Wiston, Kinsbrook, The White Lion pub or the café at Abingworth Meadows.'),
            ('Which station is nearest to Abingworth Vineyard?', 'Pulborough or Billingshurst, each about 12 minutes by taxi.')]),
 dict(slug='gorsley-vineyard', name='Gorsley Vineyard', r='kent', county='Kent', town='Pett Bottom, near Canterbury', sec='downs',
      lat=51.236, lng=1.113, site='https://www.gorsleyvineyard.co.uk', food=False, stay=False, rail='Canterbury (check with the estate)', photo=None,
      hook='A boutique family-owned vineyard in the East Kent countryside at Pett Bottom, specialising in English sparkling wine, with bring-a-picnic Open Days and tours from spring.',
      lead='Gorsley is a summer visit: the picnic Open Days return from mid-May 2027, with tours possibly from April. Dates go up about a month ahead.',
      boxes=[('C', 'Open Days and picnics', 'Back in 2027, from about <strong>mid-May</strong>. Bring a picnic. Book through Gorsley’s website.'),
             ('C', 'Tour and tasting', 'Tours may start in <strong>April</strong>, depending on the weather. Dates are usually released <strong>about a month in advance</strong>.'),
             ('C', 'Private functions', 'Gorsley takes requests for private functions for <strong>up to 20 people</strong>.'),
             ('S', 'The wines', 'Small-batch wines with a focus on <strong>English sparkling wine</strong>: a sparkling, a Chardonnay and a rosé.')],
      getting=None,
      facts=[('Where', 'Pett Bottom, near Canterbury, Kent'), ('Open Days', 'From mid-May 2027'), ('Tours', 'Possibly from April'), ('Dates released', 'About a month ahead'), ('Private groups', 'Up to 20, on request')],
      faqs=[('When are Gorsley Vineyard’s Open Days?', 'They return in 2027 from about mid-May. Dates are usually released about a month in advance.'),
            ('Can you take a picnic to Gorsley Vineyard?', 'Yes, the Open Days are bring-a-picnic days.'),
            ('Does Gorsley Vineyard host private groups?', 'Yes, it takes requests for private functions for up to 20 people.')]),
 dict(slug='rowton-vineyard', name='Rowton Vineyard', r='midlands', county='Shropshire', town='Rowton, near Shrewsbury', sec='shropshire',
      lat=52.716, lng=-2.906, site='https://www.rowtonvineyard.co.uk', food=False, stay=False, rail='Shrewsbury (check with the estate)', photo=None,
      hook='A Shropshire vineyard run by twins near Shrewsbury, growing Solaris and Pinot Noir Précoce, with a cellar door at Rowton Barns by appointment and tour and tasting days.',
      lead='Rowton is a by-appointment visit: the cellar door at Rowton Barns opens on request, and the 2027 tour and tasting dates are coming to the estate’s website soon.',
      boxes=[('C', 'Cellar door', 'At <strong>Rowton Barns</strong>, and staying <strong>available by appointment</strong>. Contact the estate to arrange a visit.'),
             ('C', 'Tour and tasting days', 'The estate will <strong>soon be adding its 2027 tour and tasting events</strong> to its website.'),
             ('S', 'The wines', 'Including <strong>Solaris</strong>, <strong>Sparkling Solaris</strong>, <strong>Late Harvest Solaris</strong>, <strong>Pink Fizz</strong>, <strong>Still Pink</strong> and a red <strong>Pinot Noir Précoce</strong>.'),
             ('S', 'Seasonal events', 'Seasonal events such as a <strong>Christmas Wreath Workshop</strong> and <strong>Christmas Drinks</strong>, listed on the estate’s website.')],
      getting=None,
      facts=[('Where', 'Rowton, near Shrewsbury, Shropshire'), ('Cellar door', 'Rowton Barns, by appointment'), ('Tours', '2027 dates coming soon'), ('Grapes', 'Solaris, Pinot Noir Précoce (from their website)')],
      faqs=[('Can you visit Rowton Vineyard?', 'Yes. The cellar door at Rowton Barns is open by appointment, and 2027 tour and tasting dates are coming to the estate’s website soon.'),
            ('What wines does Rowton Vineyard make?', 'Its range includes Solaris, Sparkling Solaris, Late Harvest Solaris, Pink Fizz, Still Pink and a red Pinot Noir Précoce.')]),
]
SLUGS = {e['slug'] for e in E}
for e in E:
    if e['photo']: e['dims'] = save_photo(e['photo'][0], e['slug'], thumb=(e['r'] == 'sussex'))

TPL = rd('v/greyfriars-vineyard.html')
VNOTE = re.search(r'<p class="verified-note">.*?</p>', TPL, re.S).group(0).replace('October 2026', MONTH)
assert MONTH in VNOTE
LBL = {'C': 'Confirmed by the estate', 'S': 'From their website'}
RNAME = {'kent': ('Kent', '/kent/'), 'midlands': ('The Midlands', '/midlands/'), 'sussex': ('Sussex', '/sussex/')}
reg_map = json.loads(re.search(r'id="hub-map-data">(.*?)</script>', rd('regions/index.html'), re.S).group(1))
reg_map = [x for x in reg_map if x['s'] not in SLUGS]
COL = {r: next(x['c'] for x in reg_map if x['r'] == r) for r in ('kent', 'midlands', 'sussex')}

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

def vpage(e):
    s = e['slug']; canon = f'{BASE}/v/{s}'
    rname, rhref = RNAME[e['r']]
    if e.get('trail'):
        crumb = f'<a href="/sussex/">Sussex vineyards</a> <i>/</i> <a href="{e["trail"][2]}">{e["trail"][1]}</a>'
        eyebrow = e['trail'][1]; bc2 = ('Sussex vineyards', BASE + '/sussex/')
    else:
        crumb = f'<a href="/">Vineyards</a> <i>/</i> <a href="{rhref}">{rname}</a>'
        eyebrow = e['county']; bc2 = (plain(rname) + ' vineyards', BASE + rhref)
    ph = phero(s, e['dims'], *e['photo'][1:]) if e['photo'] else ''
    boxes = ''.join(f'<div class="estate-answer"><span>{LBL[t]}</span><h3>{hd}</h3><p>{p}</p></div>\n' for t, hd, p in e['boxes'])
    getting = f'<div class="visit"><div class="lbl">Getting there</div><p>{e["getting"]}</p></div>\n' if e['getting'] else ''
    faqs = ''.join(f'<div class="fq"><h3>{q}</h3><p>{a}</p></div>' for q, a in e['faqs'])
    first = (f'<div><dt>Trail</dt><dd><a href="{e["trail"][2]}">{e["trail"][1]}</a></dd></div>' if e.get('trail')
             else f'<div><dt>Region</dt><dd><a href="{rhref}">{rname}</a></dd></div>')
    facts = first + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in e['facts'])
    others = sorted([x for x in reg_map if x['r'] == e['r']], key=lambda x: (x['lat'] - e['lat']) ** 2 + ((x['lng'] - e['lng']) * 0.63) ** 2)[:4]
    also = f'<div class="sec"><h2>Nearby in {rname}</h2><ul class="near">' + ''.join(f'<li><a href="{o["h"]}">{o["n"]}</a> <span>{o["t"]}</span></li>' for o in others) + '</ul></div>'
    main = f'''<main id="main">
<div class="wrap">
<nav aria-label="Breadcrumb" class="crumb">{crumb} <i>/</i> <span aria-current="page">{e["name"]}</span></nav>
<article>
<div class="lhead">
<p class="eyebrow">{eyebrow}</p>
<h1>{e["name"]}</h1>
<p class="lmeta">{e["town"]} · {e["county"]}</p>
{VNOTE}
<p class="lhook">{e["hook"]}</p>
</div>
{ph}<div class="cols">
<div>
<div class="sec">
<h2>The visit</h2>
<p class="verified-lead">{e["lead"]}</p>
{boxes}{getting}<a class="btn" href="{e["site"]}" rel="noopener">Visit {poss(e["name"])} website →</a>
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
{also}
</div>
</div>
</article>
</div>
</main>'''
    winery = {'@context': 'https://schema.org', '@type': 'Winery', 'name': plain(e['name']), 'description': plain(e['hook']),
              'address': {'@type': 'PostalAddress', 'addressLocality': plain(e['town']), 'addressRegion': e['county'], 'addressCountry': 'GB'},
              'geo': {'@type': 'GeoCoordinates', 'latitude': e['lat'], 'longitude': e['lng']},
              'publicAccess': True, 'subjectOf': {'@type': 'WebPage', 'url': canon}, 'sameAs': [e['site']]}
    if e['photo']: winery['image'] = f'{BASE}/img/{s}-1.jpg'
    ld = [winery,
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Vineyards', 'item': BASE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': bc2[0], 'item': bc2[1]},
              {'@type': 'ListItem', 'position': 3, 'name': plain(e['name']), 'item': canon}]},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
              {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in e['faqs']]}]
    title = f'{e["name"]}: tours &amp; tastings in {e["county"]}'
    if len(plain(title)) > 60: title = f'{e["name"]}: visiting {e["county"]}'
    desc = plain(e['hook'])
    if len(desc) > 155: desc = desc[:desc.rfind(' ', 0, 140)].rstrip(',') + '. Estate-verified.'
    elif len(desc) <= 138: desc += ' Estate-verified.'
    desc = html.escape(desc, quote=True)
    t = head(TPL, title, desc, canon, f'{BASE}/img/{s}-1.jpg' if e['photo'] else None)
    t = sub1(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', t, re.S)
    t = sub1(r'<main id="main">.*?</main>', main, t, re.S)
    left = [l for l in t.split('\n') if 'reyfriars' in l]; assert not left, (s, [l[:200] for l in left])
    return t

for e in E: wr(f'v/{e["slug"]}.html', vpage(e))

def short(e): return plain(e['hook'])
def mapent(e, extra=None):
    d = {'s': e['slug'], 'n': e['name'], 't': e['town'], 'h': f'/v/{e["slug"]}', 'lat': e['lat'], 'lng': e['lng'], 'v': True, 'c': COL[e['r']], 'r': e['r']}
    if extra: d.update(extra)
    return d
def card(e, label, ctown=None):
    tags = '<span class="tag verified">Verified</span>'
    return (f'<a class="card" data-food="No" data-stay="No" data-trail="{label}" data-visit="open" data-wed="?" href="/v/{e["slug"]}">\n'
            f'<div class="ctrail">{label}</div>\n<div class="cname">{e["name"]}</div>\n<div class="ctown">{ctown or e["town"]}</div>\n'
            f'<div class="tags">{tags}</div>\n<div class="crail">&#8614; {e["rail"]}</div>\n<p class="chook">Estate-verified: {html.escape(short(e), quote=False)}</p>\n</a>')
def cname(c): return key(re.search(r'<div class="cname">(.*?)</div>', c).group(1))

def add_map(s, items, mid='hub-map-data'):
    m = re.search(rf'(id="{mid}">)(.*?)(</script>)', s, re.S)
    raw = m.group(2); md = json.loads(raw)
    md = [x for x in md if x['s'] not in SLUGS] + items
    md.sort(key=lambda x: x['n'].lower())
    sep = (', ', ': ') if '", "' in raw[:300] else (',', ':')
    return s[:m.start(2)] + json.dumps(md, ensure_ascii=False, separators=sep) + s[m.end(2):], md

def fix_itemlist(s, add):  # add [(name, url)] to the first ItemList in a JSON-LD block, keeping its order rule (A-Z)
    def f(mm):
        try: ld = json.loads(mm.group(1))
        except Exception: return mm.group(0)
        done = False
        for x in (ld if isinstance(ld, list) else [ld]):
            me = x.get('mainEntity') if isinstance(x, dict) else None
            if isinstance(me, dict) and me.get('@type') == 'ItemList' and not done:
                items = [(i['name'], i['url']) for i in me['itemListElement'] if not any(i['url'].endswith('/' + a[1].rsplit('/', 1)[-1]) for a in add)]
                items += add
                items.sort(key=lambda a: key(a[0]))
                me['itemListElement'] = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'url': u} for i, (n, u) in enumerate(items)]
                me['numberOfItems'] = len(items); done = True
        if not done: return mm.group(0)
        compact = '","' in mm.group(1)[:200] or '":{' in mm.group(1)[:400]
        return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':') if compact else None) + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', f, s, count=0, flags=re.S)

# ---------- Kent hub ----------
p = 'kent/index.html'; s = rd(p)
if 'href="/v/gorsley-vineyard"' not in s:
    e = E[1]
    s, md = add_map(s, [mapent(e)])
    m = re.search(r'<div class="stn" id="downs">\n<h2><span class="mono">(.*?)</span> <i>(\d+) vineyards · (.*?)</i></h2>\n<div class="grid">(.*?)</div>\n</div>', s, re.S)
    label, n, towns, grid = m.groups()
    cards = re.findall(r'<a class="card".*?</a>', grid, re.S) + [card(e, 'Canterbury')]
    cards.sort(key=cname)
    block = f'<div class="stn" id="downs">\n<h2><span class="mono">{label}</span> <i>{len(cards)} vineyards · {towns}</i></h2>\n<div class="grid">{"".join(cards)}</div>\n</div>'
    s = s[:m.start()] + block + s[m.end():]
    s = s.replace('22 Kent ', '23 Kent ')
    s = fix_itemlist(s, [(e['name'], f'{BASE}/v/{e["slug"]}')])
    wr(p, s); print('kent hub', len(md))

# ---------- Midlands hub ----------
p = 'midlands/index.html'; s = rd(p)
if 'href="/v/rowton-vineyard"' not in s:
    e = E[2]
    s, md = add_map(s, [mapent(e)])
    m = re.search(r'<div class="stn" id="shropshire">\n<h2><span class="mono">(.*?)</span> <i>(.*?)</i></h2>\n<div class="grid">(.*?)</div>\n</div>', s, re.S)
    label, info, grid = m.groups()
    cards = re.findall(r'<a class="card".*?</a>', grid, re.S) + [card(e, label)]
    cards.sort(key=cname)
    block = f'<div class="stn" id="shropshire">\n<h2><span class="mono">{label}</span> <i>{len(cards)} vineyards · Shrewsbury, Telford</i></h2>\n<div class="grid">{"".join(cards)}</div>\n</div>'
    s = s[:m.start()] + block + s[m.end():]
    s = s.replace('4 Midlands vineyards', '5 Midlands vineyards').replace('4 estates so far', '5 estates so far')
    s = fix_itemlist(s, [(e['name'], f'{BASE}/v/{e["slug"]}')])
    wr(p, s); print('midlands hub', len(md))

# ---------- West Sussex hub ----------
p = 'west-sussex/index.html'; s = rd(p)
if 'href="/v/abingworth-vineyard"' not in s:
    e = E[0]
    tmpl = next(x for x in json.loads(re.search(r'id="hub-map-data">(.*?)</script>', s, re.S).group(1)) if x['s'] == 'kinsbrook-vineyard')
    s, md = add_map(s, [mapent(e, {'c': tmpl['c']}) | {k: v for k, v in tmpl.items() if k not in ('s', 'n', 't', 'h', 'lat', 'lng', 'v', 'c', 'r')}])
    kin = re.search(r'<a class="card"[^>]*href="/v/kinsbrook-vineyard">.*?</a>', s, re.S).group(0)
    dist = re.search(r'<div class="ctown">[^<]*? · (\d+) miles</div>', kin)
    c = card(e, 'Horsham', f'{e["town"]} · {dist.group(1)} miles' if dist else None)
    # verified cards come first, then A to Z: place by name among the verified cards
    grid_cards = list(re.finditer(r'<a class="card".*?</a>', s, re.S))
    ver = [g for g in grid_cards if 'tag verified' in g.group(0)]
    after = [g for g in ver if cname(g.group(0)) < key(e['name'])]
    anchor = after[-1] if after else ver[0]
    pos = anchor.end() if after else anchor.start()
    s = s[:pos] + ('\n' + c if after else c + '\n') + s[pos:]
    s = s.replace('18 vineyards', '19 vineyards').replace('18 estates, 7 of them', '19 estates, 8 of them').replace('All 18 West Sussex', 'All 19 West Sussex').replace('West Sussex · 18 vineyards', 'West Sussex · 19 vineyards')
    s = fix_itemlist(s, [(e['name'], f'{BASE}/v/{e["slug"]}')])
    wr(p, s); print('west sussex hub', len(md))

# ---------- Sussex hub (atlas + directory card) ----------
p = 'sussex/index.html'; s = rd(p)
if 'id="v-abingworth-vineyard"' not in s:
    e = E[0]
    s, md = add_map(s, [{'s': e['slug'], 'n': e['name'], 't': 'Horsham', 'town': 'Thakeham / Pulborough', 'h': f'/v/{e["slug"]}', 'lat': e['lat'], 'lng': e['lng'],
                         'v': True, 'img': f'../img/thumbs/{e["slug"]}.webp', 'c': '#3B5A3F', 'tl': 'Horsham & Arun Valley'}], mid='atlas-data')
    kin = re.search(r'<article class="vcard" id="v-kinsbrook-vineyard".*?</article>', s, re.S)
    vc = (f'<article class="vcard" id="v-{e["slug"]}" data-slug="{e["slug"]}" data-trail="Horsham" data-visit="open" data-food="No" data-stay="No" data-wed="?" style="--tc:#3B5A3F">'
          f'<div class="vc-media"><img src="../img/thumbs/{e["slug"]}.webp" width="720" height="540" loading="lazy" decoding="async" alt="{html.escape(e["photo"][1])}">'
          f'<p class="vc-trail"><span class="vc-dot" aria-hidden="true"></span>Horsham &amp; Arun Valley</p></div><div class="vc-body"><p class="vc-picked">Selected on the map</p>'
          f'<h3 class="vc-name"><a href="/v/{e["slug"]}">{e["name"]}</a></h3><p class="vc-town">Thakeham / Pulborough</p>'
          f'<p class="vc-hook">Pop-up tours and tastings in summer, booked online; call ahead to drop in at other times.</p>'
          f'<div class="vc-tags"><span class="vc-tag vc-tag--v">&#10003; Estate-verified</span></div><div class="vc-foot"><p class="vc-rail"><span class="vc-rail-l">Nearest station</span> Pulborough or Billingshurst (taxi)</p>'
          f'<button type="button" class="vc-map" data-slug="{e["slug"]}" aria-label="Show on map: {e["name"]}">Show on map</button></div></div></article>')
    s = s[:kin.start()] + vc + s[kin.start():]
    for a, b in (('of 46 vineyards', 'of 47 vineyards'), ('all 46 vineyards', 'all 47 vineyards'), ('All 46 Sussex', 'All 47 Sussex'), ('all 46 Sussex', 'all 47 Sussex'),
                 ('Find all 46 estates', 'Find all 47 estates'), ('Explore all 46 vineyards', 'Explore all 47 vineyards'), ('plus 22 in Kent', 'plus 23 in Kent')):
        s = s.replace(a, b)
    s = fix_itemlist(s, [(e['name'], f'{BASE}/v/{e["slug"]}')])
    wr(p, s); print('sussex hub', len(md))

# ---------- regions page ----------
p = 'regions/index.html'; s = rd(p)
if '"s":"abingworth-vineyard"' not in s:
    s, md = add_map(s, [mapent(e) for e in E])
    s = re.sub(r'(<a class="card" href="/kent/">.*?<span class="tag on">)22 vineyards', r'\g<1>23 vineyards', s, 1, re.S)
    s = re.sub(r'(<a class="card" href="/midlands/">.*?<span class="tag verified">)4 verified', r'\g<1>5 verified', s, 1, re.S)
    s = re.sub(r'(<a class="card" href="/sussex/">.*?<span class="tag on">)46 vineyards', r'\g<1>47 vineyards', s, 1, re.S)
    wr(p, s); print('regions map', len(md))

# ---------- homepage: map data, directory rows, ItemList ----------
p = 'index.html'; s = rd(p)
if '"s":"abingworth-vineyard"' not in s and '"s": "abingworth-vineyard"' not in s:
    m = re.search(r'(id="uk-data">)(.*?)(</script>)', s, re.S)
    raw = m.group(2); ud = json.loads(raw)
    sep = (', ', ': ') if '", "' in raw[:200] else (',', ':')
    ud += [{'s': e['slug'], 'n': e['name'], 't': e['town'], 'r': e['r'], 'h': f'/v/{e["slug"]}', 'lat': e['lat'], 'lng': e['lng'], 'v': True, 'f': False, 'st': False} for e in E]
    ud.sort(key=lambda x: x['n'].lower())
    s = s[:m.start(2)] + json.dumps(ud, ensure_ascii=False, separators=sep) + s[m.end(2):]
    for e in E:
        g = re.search(rf'<section class="ud-group" data-r="{e["r"]}"[^>]*><h3><a href="[^"]+">[^<]*</a> <i>(\d+)</i></h3><ul>(.*?)</ul></section>', s, re.S)
        rows = re.findall(r'<li class="ud-row".*?</li>', g.group(2), re.S)
        rows.append(f'<li class="ud-row" data-s="{e["slug"]}"><a href="/v/{e["slug"]}">{e["name"]}</a><span>{e["town"]}</span><b>&#10003; Verified</b></li>')
        rows.sort(key=lambda r: key(re.search(r'<a [^>]*>(.*?)</a>', r).group(1)))
        new = g.group(0)[:g.start(1) - g.start()] + str(len(rows)) + g.group(0)[g.end(1) - g.start():g.start(2) - g.start()] + ''.join(rows) + '</ul></section>'
        s = s[:g.start()] + new + s[g.end():]
    s = fix_itemlist(s, [(e['name'], f'{BASE}/v/{e["slug"]}') for e in E])
    wr(p, s); print('homepage entries', len(ud))

# ---------- verified badge page ----------
p = 'verified.html'; s = rd(p)
if '"abingworth-vineyard"' not in s:
    CN = {'sussex': 'Sussex', 'kent': 'Kent', 'midlands': 'The Midlands'}
    s = s.replace('var D={', 'var D={' + ''.join(f'"{e["slug"]}": {{"n": "{e["name"]}", "c": "{CN[e["r"]]}", "m": "{MONTH}"}}, ' for e in E), 1)
    m = re.search(r'(<select id="vb-pick">)(.*?)(</select>)', s, re.S)
    opts = re.findall(r'<option value="[^"]*">.*?</option>', m.group(2)) + [f'<option value="{e["slug"]}">{e["name"]}</option>' for e in E]
    first = [o for o in opts if 'value=""' in o]
    opts = first + sorted([o for o in opts if 'value=""' not in o], key=lambda o: re.search(r'>(.*?)<', o).group(1).lower())
    s = s[:m.start(2)] + ''.join(opts) + s[m.end(2):]
    wr(p, s); print('verified page')

# ---------- counts everywhere ----------
pairs = [('All 150 vineyards', 'All 153 vineyards'), ('All 150 estates', 'All 153 estates'), ('150 vineyards', '153 vineyards'), ('150 Estates', '153 Estates'),
         ('150 estates', '153 estates'), ('<b id="uk-n">150</b>', '<b id="uk-n">153</b>'),
         ('127 checked with the estate', '130 checked with the estate'), ('127 estates', '130 estates'), ('127 of the', '130 of the'),
         ('127 vineyards so far', '130 vineyards so far'), ('127 of them', '130 of them')]
nfiles = 0
for d, _, fs in os.walk(SITE):
    for f in fs:
        if not f.endswith(('.html', '.txt')): continue
        fp = os.path.join(d, f); s = open(fp, encoding='utf-8').read(); o = s
        for a, b in pairs: s = s.replace(a, b)
        if s != o: open(fp, 'w', encoding='utf-8').write(s); nfiles += 1
print('count updates in', nfiles, 'files')

# =====================================================================
# 3. Crockford Bridge Farm (Surrey) + farms hub
# =====================================================================
F = dict(slug='crockford-bridge-farm', name='Crockford Bridge Farm', county='Surrey', town='Addlestone, near Weybridge', lat=51.363, lng=-0.497,
      site='https://www.crockfordbridgefarm.co.uk', kind='Pick-your-own, gelato &amp; Christmas trees', tags=['Pumpkins', 'Gelato', 'Vintage market', 'Dogs welcome'],
      hook='A family pick-your-own farm at Addlestone with the Wilding Barn for gelato, pumpkin picking and a Pumpkin Festival in October, a monthly vintage market and Christmas trees.',
      lead='Crockford Bridge is changing: the farm is moving away from pick-your-own strawberries, and plans for summer 2027 are still open. Pumpkins, gelato and the vintage market carry on.',
      boxes=[('C', 'Opening', 'Currently <strong>Tuesday to Sunday</strong>, with the <strong>whole farm closed on Mondays</strong>.'),
             ('C', 'The Wilding Barn', '<strong>Open to everyone</strong>, no booking needed. The gelato is made by hand by <strong>Gelateria Danieli</strong> in Richmond, sometimes with produce from the farm.'),
             ('C', 'Pumpkin picking and the Pumpkin Festival', 'Pumpkin picking opens on <strong>Saturday 2 October 2027</strong>. The Pumpkin Festival is <strong>always in the October half term</strong>, with tickets usually released in <strong>late August</strong>.'),
             ('C', 'The vintage market', 'Usually on the <strong>last Saturday of the month</strong>, though some months move to avoid clashing with another local market.'),
             ('S', 'Christmas trees', 'Cut your own tree is <strong>by booking only</strong>, with no walk-in slots. <strong>Pre-cut trees</strong> are on sale without booking.'),
             ('C', 'Dogs', 'Dogs are <strong>very welcome in the communal areas</strong>, but never in the growing fields, under environmental health guidance.'),
             ('C', 'Please note', 'The farm is <strong>moving away from pick-your-own strawberries</strong>, which have become too hard and costly to grow in an erratic climate. It probably won’t grow them in 2027.')],
      getting='The closest station is <strong>Byfleet &amp; New Haw</strong>, about <strong>a mile</strong> away. <strong>West Byfleet</strong> is about 2 miles but has fast trains to Waterloo (around 30 minutes). Weybridge is on the same line but a little further by road; the farm doesn’t recommend Addlestone, on a slow branch line.',
      facts=[('Where', 'New Haw Road, Addlestone, Surrey'), ('Open', 'Tue–Sun (closed Mondays)'), ('Wilding Barn', 'Open to all'), ('Pumpkins', 'From 2 October 2027'),
             ('Pumpkin Festival', 'October half term'), ('Vintage market', 'Usually last Saturday of the month'), ('Dogs', 'Communal areas, not the fields'), ('By train', 'Byfleet &amp; New Haw, about a mile')],
      faqs=[('Is Crockford Bridge Farm open on Mondays?', 'No. The farm is currently open Tuesday to Sunday, and the whole farm is closed on Mondays.'),
            ('Can I visit the Wilding Barn without a booking?', 'Yes, the Wilding Barn is open to everyone. Its gelato is handmade by Gelateria Danieli in Richmond.'),
            ('When is the Crockford Bridge Pumpkin Festival?', 'Always in the October half term. Tickets are usually released in late August, and pumpkin picking opens on Saturday 2 October 2027.'),
            ('Is there strawberry picking at Crockford Bridge Farm?', 'Probably not in 2027. The farm is moving away from pick-your-own strawberries.'),
            ('Are dogs allowed at Crockford Bridge Farm?', 'Yes, in the communal areas, but not in the growing fields.'),
            ('What is the nearest station to Crockford Bridge Farm?', 'Byfleet & New Haw, about a mile away. West Byfleet is about 2 miles, with fast trains to Waterloo.')])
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
    pair = ('<div class="sec"><h2>Make a day of it</h2><p class="verified-lead">The nearest vineyards in our guide. Check each one’s opening before you go.</p><ul class="near">'
            + ''.join(f'<li><a href="{x["h"]}">{x["n"]}</a> <span>{x["t"]} · about {max(1, round(d/1.609))} miles</span></li>' for x, d in nv) + '</ul></div>')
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
<div class="cols">
<div>
<div class="sec">
<h2>The visit</h2>
<p class="verified-lead">{f["lead"]}</p>
{boxes}<div class="visit"><div class="lbl">Getting there</div><p>{f["getting"]}</p></div>
<a class="btn" href="{f["site"]}" rel="noopener">Visit {poss(f["name"])} website →</a>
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
    title = f'{f["name"]}, Addlestone: visiting guide'
    desc = plain(f['hook'])
    if len(desc) > 155: desc = desc[:desc.rfind(' ', 0, 150)].rstrip(',.') + '.'
    desc = html.escape(desc, quote=True)
    t = head(FTPL, title, desc, canon)
    t = sub1(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', t, re.S)
    t = sub1(r'<main id="main">.*?</main>', main, t, re.S)
    assert 'oddington' not in t.split('<main id="main">')[1].split('</main>')[0]
    assert 'oddington' not in t.split('<main id="main">')[0], [l[:160] for l in t.split('\n') if 'oddington' in l]
    return t

wr(f'farms/{F["slug"]}.html', fpage(F))

# hub
p = 'farms/index.html'; s = rd(p)
if '/farms/crockford-bridge-farm' not in s:
    nv = nearby(F, 1)[0][0]
    tags = ''.join(f'<span class="tag on">{x}</span>' for x in F['tags'])
    c = (f'<a class="card" href="/farms/{F["slug"]}">\n<div class="ctrail">{F["county"]}</div>\n<div class="cname">{F["name"]}</div>\n'
         f'<div class="ctown">{F["town"]}</div>\n<div class="tags">{tags}</div>\n<p class="chook">{F["kind"]}. Nearest vineyard: {nv["n"]}.</p>\n</a>\n')
    m = re.search(r'<h2>The farms</h2>\n<div class="grid">\n(.*?)</div>\n</div>', s, re.S)
    s = s[:m.end(1)] + c + s[m.end(1):]
    # calendar
    m = re.search(r'(<h2>Through the year</h2>.*?<dl class="facts">)(.*?)(</dl>)', s, re.S)
    rows = re.findall(r'<div><dt>.*?</dd></div>', m.group(2))
    add = [('Last Saturday of the month', 'Vintage market (usually)'), ('From 2 October', 'PYO pumpkins'), ('October half term', 'Pumpkin Festival')]
    new = [f'<div><dt>{w}</dt><dd>{ev} · <a href="/farms/{F["slug"]}">{F["name"]}</a></dd></div>' for w, ev in add]
    i = next(i for i, r in enumerate(rows) if '<dt>October</dt>' in r)
    rows = new[:1] + rows[:i] + new[1:2] + rows[i:i + 1] + new[2:] + rows[i + 1:]
    s = s[:m.start(2)] + ''.join(rows) + s[m.end(2):]
    s = s.replace('<p class="eyebrow">Sussex &amp; Kent</p>', '<p class="eyebrow">Sussex, Kent &amp; Surrey</p>')
    s = s.replace('Six farms we’ve checked', 'Seven farms we’ve checked')
    s = s.replace('Farm Shops &amp; Pick Your Own in Sussex &amp; Kent', 'Farm Shops &amp; Pick Your Own in Sussex, Kent &amp; Surrey')
    s = s.replace('Six farm shops and pick-your-own farms in Sussex and Kent', 'Seven farm shops and pick-your-own farms in Sussex, Kent and Surrey')
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{F["slug"]}', 'name': F['name']})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, 1, re.S)
    wr(p, s); print('farms hub updated')

# homepage farm band wording
p = 'index.html'; s = rd(p)
s = s.replace('Six farms in Sussex and Kent', 'Seven farms in Sussex, Kent and Surrey').replace('See all six farms', 'See all seven farms')
wr(p, s)

# =====================================================================
# 4. sitemap + llms.txt
# =====================================================================
p = 'sitemap.xml'; s = rd(p)
add = ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n'
              for u in [f'/v/{e["slug"]}' for e in E] + [f'/farms/{F["slug"]}'] if f'<loc>{BASE}{u}</loc>' not in s)
s = s.replace('</urlset>', add + '</urlset>')
for u in ('/', '/regions/', '/sussex/', '/west-sussex/', '/kent/', '/midlands/', '/farms/', '/verified', '/v/rowfant-vineyard'):
    s = re.sub(rf'(<loc>{re.escape(BASE + u)}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
wr(p, s)

p = 'llms.txt'; s = rd(p)
if 'abingworth-vineyard' not in s:
    s = s.rstrip('\n') + '\n\n## Newly verified (December 2026)\n' + ''.join(f'- [{plain(e["name"])}]({BASE}/v/{e["slug"]}): {plain(e["hook"])}\n' for e in E)
if 'crockford-bridge-farm' not in s:
    line = f'- [{F["name"]}]({BASE}/farms/{F["slug"]}): {plain(F["hook"])}\n'
    last = list(re.finditer(r'- \[[^\]]+\]\(https://thatchandtrail\.com/farms/[a-z-]+\)[^\n]*\n', s))[-1]
    s = s[:last.end()] + line + s[last.end():]
wr(p, s)
print('done')

# Sussex hub: its ItemList is a top-level block (not mainEntity), so add Abingworth there too
p = 'sussex/index.html'; s = rd(p)
if '"url":"https://thatchandtrail.com/v/abingworth-vineyard"' not in s:
    s = s.replace('"numberOfItems":46,', '"numberOfItems":47,', 1)
    s = s.replace('{"@type":"ListItem","position":46,"name":"Rowfant Vineyard","url":"https://thatchandtrail.com/v/rowfant-vineyard"}',
                  '{"@type":"ListItem","position":46,"name":"Rowfant Vineyard","url":"https://thatchandtrail.com/v/rowfant-vineyard"},'
                  '{"@type":"ListItem","position":47,"name":"Abingworth Vineyard","url":"https://thatchandtrail.com/v/abingworth-vineyard"}', 1)
    assert 'v/abingworth-vineyard"}' in s
    wr(p, s); print('sussex itemlist')
