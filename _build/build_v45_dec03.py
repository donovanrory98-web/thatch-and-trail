# v45 (3 Dec 2026, Wren): today's confirmed replies.
# - New estate-verified page: Loversall Vineyard (Loversall, near Doncaster, Yorkshire), with the estate's own photo
#   Facts only from Rebecca's email of 3 Dec 2026 (for Stephanie Lee, Director). Their website could not be read this run.
#   Left out on purpose: gift cards (money), and the named staff mobile for buying wine.
# - Hattingley Valley: the second photo Channing Jones sent (tour group by the tanks), further down the page,
#   credited to Hattingley Valley as asked.
import os, re, json, html
from PIL import Image, ImageOps

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://thatchandtrail.com'
TODAY = '2026-12-03'
MONTH = 'December 2026'
TR = '/root/.claude/projects/-home-claude/abcb9f1d-a9c2-5cd0-a5cf-74d1d7491c04/tool-results/'

def rd(p): return open(os.path.join(SITE, p), encoding='utf-8').read()
def wr(p, s):
    fp = os.path.join(SITE, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(s)
def plain(s): return html.unescape(re.sub(r'<[^>]+>', '', s))
def poss(n): return n + ('’' if plain(n).endswith('s') else '’s')
def sub1(pat, rep, s, flags=0):
    s2, k = re.subn(pat, lambda m: rep, s, count=1, flags=flags); assert k == 1, pat; return s2
def key(n): return plain(n).lower().removeprefix('the ')

def save(src, name, maxw=1600):
    im = ImageOps.exif_transpose(Image.open(TR + src)).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{name}.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{name}.webp'), quality=80)
    return im.size

def phero(name, dims, alt, cap, credit, cls='phero', up='../'):
    w, h = dims
    return (f'<div class="{cls}"><picture><source srcset="{up}img/{name}.webp" type="image/webp"><img src="{up}img/{name}.jpg" alt="{html.escape(alt)}" '
            f'loading="lazy" width="{w}" height="{h}"></picture><div class="phcap">{cap} · {credit}</div></div>\n')

# =====================================================================
# 1. Hattingley Valley: second photo (tanks), in the right-hand column under "At a glance"
# =====================================================================
p = 'v/hattingley-valley.html'; s = rd(p)
if 'hattingley-valley-2' not in s:
    dims = save('mcp-Gmail-blob-1796314501857-gr67eu.jpg', 'hattingley-valley-2', maxw=1000)
    ph = phero('hattingley-valley-2', dims, 'A guide talking to a tour group in front of the steel fermentation tanks at Hattingley Valley winery',
               'A winery tour by the tanks', 'Photograph courtesy of Hattingley Valley', cls='phero tall')
    anchor = '</dl>\n</div>\n<div class="sec"><h2>Also in Hampshire</h2>'
    assert s.count(anchor) == 1
    s = s.replace(anchor, '</dl>\n</div>\n' + ph + '<div class="sec"><h2>Also in Hampshire</h2>')
    wr(p, s); print('hattingley second photo')

# =====================================================================
# 2. Loversall Vineyard: new estate-verified page (Yorkshire)
# =====================================================================
TPL = rd('v/greyfriars-vineyard.html')
VNOTE = re.search(r'<p class="verified-note">.*?</p>', TPL, re.S).group(0).replace('October 2026', MONTH)
assert MONTH in VNOTE
LBL = {'C': 'Confirmed by the estate', 'S': 'From their website'}
reg_map = json.loads(re.search(r'id="hub-map-data">(.*?)</script>', rd('regions/index.html'), re.S).group(1))
SLUG = 'loversall-vineyard'
reg_map = [x for x in reg_map if x['s'] != SLUG]
COL = next(x['c'] for x in reg_map if x['r'] == 'north')

L = dict(slug=SLUG, name='Loversall Vineyard', county='Yorkshire', town='Loversall, near Doncaster',
         lat=53.47, lng=-1.12, site='https://www.loversallvineyard.co.uk',
         rail='Doncaster, then taxi or bus',
         hook='A vineyard on Loversall Farm near Doncaster, with adventure tours from May to September that include a wine tasting, a charcuterie board, a boat ride and a tram ride around the farm and vineyard.',
         lead='Loversall is a summer visit: the adventure tours run on selected days from 1 May to 30 September, so check the exact dates on the vineyard’s website before you go.',
         boxes=[('C', 'Adventure tours', 'On <strong>selected days from 1 May to 30 September</strong> each year. The exact dates are on the vineyard’s website.'),
                ('C', 'What’s included', 'A <strong>wine tasting</strong>, a <strong>charcuterie board</strong>, a <strong>boat ride</strong> and a <strong>tram ride</strong> around the farm and vineyard.'),
                ('C', 'Buying wine', 'Only <strong>at the vineyard</strong>, from the <strong>cellar door</strong> or the <strong>café on the farm</strong>. The wine can’t be bought online.'),
                ('C', 'Dogs', '<strong>Well-behaved dogs on a lead</strong> are allowed on the tour.')],
         getting='Take a <strong>taxi or bus</strong> to the village of Loversall from <strong>Doncaster station</strong>. (Confirmed by the estate; check bus times before you travel.)',
         facts=[('Where', 'Loversall Farm, Loversall, Doncaster'), ('Tours', 'Selected days, 1 May–30 September'),
                ('On the tour', 'Tasting, charcuterie, boat and tram ride'), ('Buying wine', 'At the vineyard only'),
                ('Dogs', 'On a lead, on the tour'), ('By train', 'Doncaster, then taxi or bus')],
         faqs=[('When are the tours at Loversall Vineyard?', 'On selected days from 1 May to 30 September each year. The exact dates are on the vineyard’s website.'),
               ('What’s included in a Loversall Vineyard tour?', 'A wine tasting, a charcuterie board, a boat ride and a tram ride around the farm and vineyard.'),
               ('Can you buy Loversall wine online?', 'No. It can only be bought at the vineyard, from the cellar door or the café on the farm.'),
               ('Are dogs allowed at Loversall Vineyard?', 'Well-behaved dogs on a lead are allowed on the tour.'),
               ('How do you get to Loversall Vineyard without a car?', 'Take a taxi or bus to the village of Loversall from Doncaster station.')],
         photo=('Rows of vines heavy with ripening white grapes at Loversall Vineyard on a sunny day', 'Vines and grapes at Loversall', 'Photograph courtesy of Loversall Vineyard'))
L['dims'] = save('mcp-Gmail-blob-1796314490461-8a4cf0.jpg', f'{SLUG}-1')

def vpage(e):
    s = e['slug']; canon = f'{BASE}/v/{s}'
    crumb = '<a href="/">Vineyards</a> <i>/</i> <a href="/north/">Yorkshire</a>'
    ph = phero(f'{s}-1', e['dims'], *e['photo'])
    boxes = ''.join(f'<div class="estate-answer"><span>{LBL[t]}</span><h3>{hd}</h3><p>{p}</p></div>\n' for t, hd, p in e['boxes'])
    getting = f'<div class="visit"><div class="lbl">Getting there</div><p>{e["getting"]}</p></div>\n'
    faqs = ''.join(f'<div class="fq"><h3>{q}</h3><p>{a}</p></div>' for q, a in e['faqs'])
    facts = '<div><dt>Region</dt><dd><a href="/north/">Yorkshire</a></dd></div>' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in e['facts'])
    others = sorted([x for x in reg_map if x['r'] == 'north'], key=lambda x: (x['lat'] - e['lat']) ** 2 + ((x['lng'] - e['lng']) * 0.63) ** 2)[:4]
    also = '<div class="sec"><h2>Nearby in Yorkshire</h2><ul class="near">' + ''.join(f'<li><a href="{o["h"]}">{o["n"]}</a> <span>{o["t"]}</span></li>' for o in others) + '</ul></div>'
    main = f'''<main id="main">
<div class="wrap">
<nav aria-label="Breadcrumb" class="crumb">{crumb} <i>/</i> <span aria-current="page">{e["name"]}</span></nav>
<article>
<div class="lhead">
<p class="eyebrow">Yorkshire</p>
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
    winery = {'@context': 'https://schema.org', '@type': 'Winery', 'name': plain(e['name']), 'image': f'{BASE}/img/{s}-1.jpg', 'description': plain(e['hook']),
              'address': {'@type': 'PostalAddress', 'addressLocality': plain(e['town']), 'addressRegion': e['county'], 'addressCountry': 'GB'},
              'geo': {'@type': 'GeoCoordinates', 'latitude': e['lat'], 'longitude': e['lng']},
              'publicAccess': True, 'subjectOf': {'@type': 'WebPage', 'url': canon}, 'sameAs': [e['site']]}
    ld = [winery,
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Vineyards', 'item': BASE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Yorkshire vineyards', 'item': BASE + '/north/'},
              {'@type': 'ListItem', 'position': 3, 'name': plain(e['name']), 'item': canon}]},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
              {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in e['faqs']]}]
    title = f'{e["name"]}: tours &amp; tastings in {e["county"]}'
    desc = plain(e['hook'])
    if len(desc) > 155: desc = desc[:desc.rfind(' ', 0, 140)].rstrip(',') + '. Estate-verified.'
    desc = html.escape(desc, quote=True)
    t = TPL
    img = f'{BASE}/img/{s}-1.jpg'
    t = sub1(r'<title>.*?</title>', f'<title>{title}</title>', t, re.S)
    t = sub1(r'<meta content="[^"]*" name="description"/>', f'<meta content="{desc}" name="description"/>', t)
    t = sub1(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{canon}" rel="canonical"/>', t)
    for pr in ('og:title', 'twitter:title'):
        t = re.sub(rf'<meta content="[^"]*" (property|name)="{pr}"/>', lambda m: f'<meta content="{title}" {m.group(1)}="{pr}"/>', t)
    for pr in ('og:description', 'twitter:description'):
        t = re.sub(rf'<meta content="[^"]*" (property|name)="{pr}"/>', lambda m: f'<meta content="{desc}" {m.group(1)}="{pr}"/>', t)
    t = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{canon}" property="og:url"/>', t)
    t = re.sub(r'<meta content="[^"]*" (property="og:image"|name="twitter:image")/>', lambda m: f'<meta content="{img}" {m.group(1)}/>', t)
    t = sub1(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', t, re.S)
    t = sub1(r'<main id="main">.*?</main>', main, t, re.S)
    left = [l for l in t.split('\n') if 'reyfriars' in l]; assert not left, [l[:200] for l in left]
    return t

wr(f'v/{SLUG}.html', vpage(L)); print('loversall page')
LURL = f'{BASE}/v/{SLUG}'
CARD_HOOK = 'Adventure tours from May to September with a tasting, a charcuterie board, a boat ride and a tram ride.'

def mapent(extra=None):
    d = {'s': SLUG, 'n': L['name'], 't': L['town'], 'h': f'/v/{SLUG}', 'lat': L['lat'], 'lng': L['lng'], 'v': True, 'c': COL, 'r': 'north'}
    if extra: d.update(extra)
    return d

def add_map(s, items, mid='hub-map-data'):
    m = re.search(rf'(id="{mid}">)(.*?)(</script>)', s, re.S)
    raw = m.group(2); md = json.loads(raw)
    md = [x for x in md if x['s'] != SLUG] + items
    md.sort(key=lambda x: x['n'].lower())
    sep = (', ', ': ') if '", "' in raw[:300] else (',', ':')
    return s[:m.start(2)] + json.dumps(md, ensure_ascii=False, separators=sep) + s[m.end(2):], md

def add_itemlists(s, name, url):
    def f(mm):
        raw = mm.group(1)
        try: ld = json.loads(raw)
        except Exception: return mm.group(0)
        hit = False
        def fix(il):
            items = [(i['name'], i['url']) for i in il['itemListElement'] if i['url'] != url] + [(name, url)]
            alpha = [i['name'] for i in il['itemListElement']] == sorted([i['name'] for i in il['itemListElement']], key=key)
            if alpha: items.sort(key=lambda a: key(a[0]))
            il['itemListElement'] = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'url': u} for i, (n, u) in enumerate(items)]
            if 'numberOfItems' in il: il['numberOfItems'] = len(items)
        for x in (ld if isinstance(ld, list) else [ld]):
            if not isinstance(x, dict): continue
            if x.get('@type') == 'ItemList': fix(x); hit = True
            me = x.get('mainEntity')
            if isinstance(me, dict) and me.get('@type') == 'ItemList': fix(me); hit = True
        if not hit: return mm.group(0)
        compact = '","' in raw[:300] or '":{' in raw[:400] or '":"' in raw[:300]
        return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':') if compact else None) + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', f, s, flags=re.S)

# ---------- Yorkshire hub ----------
p = 'north/index.html'; s = rd(p)
if f'href="/v/{SLUG}"' not in s:
    s, md = add_map(s, [mapent()])
    card = (f'<a class="card" data-food="Yes" data-stay="No" data-trail="Yorkshire" data-visit="open" data-wed="?" href="/v/{SLUG}">\n'
            f'<div class="ctrail">Yorkshire</div>\n<div class="cname">{L["name"]}</div>\n<div class="ctown">{L["town"]}</div>\n'
            f'<div class="tags"><span class="tag verified">Verified</span></div>\n<div class="crail">&#8614; {L["rail"]}</div>\n'
            f'<p class="chook">Estate-verified: {CARD_HOOK}</p>\n</a>')
    cards = list(re.finditer(r'<a class="card".*?</a>', s, re.S))
    before = [c for c in cards if key(re.search(r'<div class="cname">(.*?)</div>', c.group(0)).group(1)) < key(L['name'])]
    pos = before[-1].end()
    s = s[:pos] + '\n' + card + s[pos:]
    for a, b in (('5 Yorkshire vineyards open', '6 Yorkshire vineyards open'), ('5 estates so far', '6 estates so far'),
                 ('<i>5 vineyards · Huddersfield, Rawdon, Selby, Woodlesford, York</i>', '<i>6 vineyards · Doncaster, Huddersfield, Rawdon, Selby, Woodlesford, York</i>')):
        assert a in s, a; s = s.replace(a, b)
    s = add_itemlists(s, L['name'], LURL)
    assert '"numberOfItems": 6' in s or '"numberOfItems":6' in s
    wr(p, s); print('north hub', len(md))

# ---------- regions page ----------
p = 'regions/index.html'; s = rd(p)
if f'"s":"{SLUG}"' not in s and f'"s": "{SLUG}"' not in s:
    s, md = add_map(s, [mapent()])
    s = re.sub(r'(<a class="card" href="/north/">.*?<span class="tag verified">)5 verified', r'\g<1>6 verified', s, count=1, flags=re.S)
    assert '6 verified' in s
    s = s.replace('51 newly added estates', '52 newly added estates')
    wr(p, s); print('regions map', len(md))

# ---------- homepage ----------
p = 'index.html'; s = rd(p)
if f'"s":"{SLUG}"' not in s and f'"s": "{SLUG}"' not in s:
    m = re.search(r'(id="uk-data">)(.*?)(</script>)', s, re.S)
    raw = m.group(2); ud = json.loads(raw)
    sep = (', ', ': ') if '", "' in raw[:200] else (',', ':')
    ud.append({'s': SLUG, 'n': L['name'], 't': L['town'], 'r': 'north', 'h': f'/v/{SLUG}', 'lat': L['lat'], 'lng': L['lng'], 'v': True, 'f': True, 'st': False})
    ud.sort(key=lambda x: x['n'].lower())
    s = s[:m.start(2)] + json.dumps(ud, ensure_ascii=False, separators=sep) + s[m.end(2):]
    g = re.search(r'<section class="ud-group" data-r="north"[^>]*><h3><a href="[^"]+">[^<]*</a> <i>(\d+)</i></h3><ul>(.*?)</ul></section>', s, re.S)
    rows = re.findall(r'<li class="ud-row".*?</li>', g.group(2), re.S)
    rows.append(f'<li class="ud-row" data-s="{SLUG}"><a href="/v/{SLUG}">{L["name"]}</a><span>{L["town"]}</span><b>&#10003; Verified</b></li>')
    rows.sort(key=lambda r: key(re.search(r'<a [^>]*>(.*?)</a>', r).group(1)))
    new = g.group(0)[:g.start(1) - g.start()] + str(len(rows)) + g.group(0)[g.end(1) - g.start():g.start(2) - g.start()] + ''.join(rows) + '</ul></section>'
    s = s[:g.start()] + new + s[g.end():]
    s = add_itemlists(s, L['name'], LURL)
    wr(p, s); print('homepage entries', len(ud))

# ---------- verified badge page ----------
p = 'verified.html'; s = rd(p)
if f'"{SLUG}"' not in s:
    s = s.replace('var D={', 'var D={' + f'"{SLUG}": {{"n": "{L["name"]}", "c": "Yorkshire", "m": "{MONTH}"}}, ', 1)
    m = re.search(r'(<select id="vb-pick">)(.*?)(</select>)', s, re.S)
    opts = re.findall(r'<option value="[^"]*">.*?</option>', m.group(2)) + [f'<option value="{SLUG}">{L["name"]}</option>']
    first = [o for o in opts if 'value=""' in o]
    opts = first + sorted([o for o in opts if 'value=""' not in o], key=lambda o: re.search(r'>(.*?)<', o).group(1).lower())
    s = s[:m.start(2)] + ''.join(opts) + s[m.end(2):]
    wr(p, s); print('verified page')

# ---------- counts everywhere ----------
pairs = [('All 154 vineyards', 'All 155 vineyards'), ('All 154 estates', 'All 155 estates'), ('154 vineyards', '155 vineyards'), ('154 Estates', '155 Estates'),
         ('154 estates', '155 estates'), ('<b id="uk-n">154</b>', '<b id="uk-n">155</b>'),
         ('131 checked with the estate', '132 checked with the estate'), ('131 estates', '132 estates'), ('131 of the', '132 of the'),
         ('131 vineyards so far', '132 vineyards so far'), ('131 of them', '132 of them')]
nfiles = 0
for d, _, fs in os.walk(SITE):
    for f in fs:
        if not f.endswith(('.html', '.txt')): continue
        fp = os.path.join(d, f); s = open(fp, encoding='utf-8').read(); o = s
        for a, b in pairs: s = s.replace(a, b)
        if s != o: open(fp, 'w', encoding='utf-8').write(s); nfiles += 1
print('count updates in', nfiles, 'files')

# =====================================================================
# 3. sitemap + llms.txt
# =====================================================================
p = 'sitemap.xml'; s = rd(p)
if f'<loc>{LURL}</loc>' not in s:
    s = s.replace('</urlset>', f'  <url><loc>{LURL}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>')
for u in ('/', '/regions/', '/north/', '/verified', '/v/hattingley-valley', f'/v/{SLUG}'):
    s = re.sub(rf'(<loc>{re.escape(BASE + u)}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
wr(p, s)

p = 'llms.txt'; s = rd(p)
if SLUG not in s:
    s = s.replace('## Newly verified (December 2026)\n', '## Newly verified (December 2026)\n' + f'- [{L["name"]}]({LURL}): {plain(L["hook"])}\n', 1)
    assert SLUG in s
wr(p, s)
print('done')
