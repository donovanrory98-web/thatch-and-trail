# v44 (2 Dec 2026, Wren): today's confirmed replies.
# - Hattingley Valley: the estate's own photo (barrel room, English Wine Week), credited to Hattingley Valley
# - New estate-verified page: Birchden Vineyards (Groombridge, East Sussex; East Grinstead, Tunbridge Wells & High Weald trail)
# - New farm pages: Groom's Farm Shop (Ivinghoe), Castle Farm (Shoreham, Kent), Brogdale Collections (Faversham), added to the /farms/ hub
# Facts come only from each business's emails to Thatch & Trail. No prices.
import os, re, json, html, math
from PIL import Image

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://thatchandtrail.com'
TODAY = '2026-12-02'
MONTH = 'December 2026'
TR = '/root/.claude/projects/-home-claude/7f8df73f-0c9b-53e6-baff-99474ab554d5/tool-results/'
SLUGS = {'birchden-vineyards'}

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


TPL = rd('v/greyfriars-vineyard.html')
VNOTE = re.search(r'<p class="verified-note">.*?</p>', TPL, re.S).group(0).replace('October 2026', MONTH)
assert MONTH in VNOTE
LBL = {'C': 'Confirmed by the estate', 'S': 'From their website'}
RNAME = {'sussex': ('Sussex', '/sussex/')}
reg_map = json.loads(re.search(r'id="hub-map-data">(.*?)</script>', rd('regions/index.html'), re.S).group(1))
reg_map = [x for x in reg_map if x['s'] not in SLUGS]
COL = {r: next(x['c'] for x in reg_map if x['r'] == r) for r in ('sussex',)}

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
    ph = phero(s, f['dims'], *f['photo'][1:]) if f.get('photo') else ''
    getting = f'<div class="visit"><div class="lbl">Getting there</div><p>{f["getting"]}</p></div>\n' if f.get('getting') else ''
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
{ph}<div class="cols">
<div>
<div class="sec">
<h2>The visit</h2>
<p class="verified-lead">{f["lead"]}</p>
{boxes}{getting}<a class="btn" href="{f["site"]}" rel="noopener">Visit {poss(f["name"])} website →</a>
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
    title = f'{f["name"]}, {f["place"]}: visiting guide'
    desc = plain(f['hook'])
    if len(desc) > 155: desc = desc[:desc.rfind(' ', 0, 150)].rstrip(',.') + '.'
    desc = html.escape(desc, quote=True)
    if f.get('photo'): ld[0]['image'] = f'{BASE}/img/{s}-1.jpg'
    t = head(FTPL, title, desc, canon, f'{BASE}/img/{s}-1.jpg' if f.get('photo') else None)
    t = sub1(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', t, re.S)
    t = sub1(r'<main id="main">.*?</main>', main, t, re.S)
    assert 'oddington' not in t.split('<main id="main">')[1].split('</main>')[0]
    assert 'oddington' not in t.split('<main id="main">')[0], [l[:160] for l in t.split('\n') if 'oddington' in l]
    return t


# =====================================================================
# 1. Hattingley Valley: the estate's photo (Channing Jones, 2 Dec: "credited to Hattingley Valley")
# =====================================================================
p = 'v/hattingley-valley.html'; s = rd(p)
if 'class="phero"' not in s:
    dims = save_photo('mcp-Gmail-blob-1796228491421-xevtgw.jpg', 'hattingley-valley')
    ph = phero('hattingley-valley', dims, 'A glass of Hattingley Valley sparkling wine in the barrel room during a winery tour',
               'A tour in the barrel room during English Wine Week', 'Photograph courtesy of Hattingley Valley')
    assert s.count('</div>\n<div class="cols">') == 1
    s = s.replace('</div>\n<div class="cols">', '</div>\n' + ph + '<div class="cols">')
    s = re.sub(r'<meta content="[^"]*" (property="og:image"|name="twitter:image")/>', lambda m: f'<meta content="{BASE}/img/hattingley-valley-1.jpg" {m.group(1)}/>', s)
    s = re.sub(r'("@type": "Winery", "name": "Hattingley Valley",)', r'\1 "image": "' + BASE + '/img/hattingley-valley-1.jpg",', s, count=1)
    wr(p, s); print('hattingley photo added')

# =====================================================================
# 2. Birchden Vineyards: new estate-verified page (East Sussex, High Weald trail)
#    Facts only from Lucy Bell's email of 2 Dec 2026. Their website could not be read this run, so nothing is taken from it.
# =====================================================================
TRAIL = ('East Grinstead', 'East Grinstead, Tunbridge Wells &amp; the High Weald', '/trail/east-grinstead-high-weald', 'East Grinstead &amp; High Weald')
B = dict(slug='birchden-vineyards', name='Birchden Vineyards', r='sussex', county='East Sussex', town='Groombridge, near Tunbridge Wells',
      lat=51.106, lng=0.197, site='https://www.birchdenvineyards.co.uk', food=True, stay=False, trail=TRAIL,
      rail='Spa Valley Railway steam train from Tunbridge Wells', photo=None,
      hook='A vineyard at Birchden Farm near Groombridge, with Saturday vineyard tours, a café open Tuesday to Sunday, and a tour timed to meet the Spa Valley Railway steam train.',
      lead='Birchden is a Saturday visit for the vineyard tours, with the café open most of the week. There are big plans for 2027, including a new indoor café and events space, so check the estate’s website before you go.',
      boxes=[('C', 'Vineyard tours', 'At <strong>12:30 and 2:00 on Saturdays</strong> for the time being. Times may change as the business grows in 2027, so check before you book.'),
             ('C', 'By steam train', 'The <strong>12:30 tour ties in with the Spa Valley Railway timetable</strong>, so you can take a steam train from Tunbridge Wells to visit.'),
             ('C', 'The café', 'Open <strong>Tuesday to Sunday</strong>. In winter it closes <strong>a little earlier</strong> when it gets dark, but the opening days stay the same.'),
             ('C', 'Coming in 2027', 'A <strong>new indoor café and events space</strong> is planned to open in 2027.')],
      getting=None,
      facts=[('Where', 'Birchden Farm, Broadwater Forest Lane, Groombridge'), ('Tours', 'Saturdays, 12:30 and 2:00'), ('Café', 'Tuesday to Sunday'),
             ('In winter', 'Café closes a little earlier'), ('By train', 'Spa Valley Railway steam train from Tunbridge Wells')],
      faqs=[('When are the tours at Birchden Vineyards?', 'At 12:30 and 2:00 on Saturdays, for the time being. Times may change in 2027 as the business grows.'),
            ('Can you get to Birchden Vineyards by steam train?', 'Yes. The 12:30 Saturday tour ties in with the Spa Valley Railway timetable, so you can take a steam train from Tunbridge Wells.'),
            ('When is the café at Birchden open?', 'Tuesday to Sunday. It closes a little earlier in winter when it gets dark early, but the opening days stay the same.')])
E = [B]; SLUGS = {B['slug']}
reg_map = [x for x in reg_map if x['s'] not in SLUGS]
wr(f'v/{B["slug"]}.html', vpage(B))
import shutil
shutil.copy(os.path.join(SITE, 'img/plates/busi-jacobsohn-wine-estate.svg'), os.path.join(SITE, f'img/plates/{B["slug"]}.svg'))

def add_itemlists(s, name, url):  # every ItemList on the page (top level or mainEntity), keeping A-Z order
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
BURL = f'{BASE}/v/{B["slug"]}'
BCARD_HOOK = 'Saturday vineyard tours at 12:30 and 2:00, and a café open Tuesday to Sunday.'

# ---------- East Sussex hub ----------
p = 'east-sussex/index.html'; s = rd(p)
if f'href="/v/{B["slug"]}"' not in s:
    tmpl = next(x for x in json.loads(re.search(r'id="hub-map-data">(.*?)</script>', s, re.S).group(1)) if x['s'] == 'busi-jacobsohn-wine-estate')
    s, md = add_map(s, [mapent(B, {'c': tmpl['c']})])
    c = card(B, 'Tunbridge Wells').replace(f'Estate-verified: {html.escape(short(B), quote=False)}', 'Estate-verified: ' + BCARD_HOOK).replace('data-food="No"', 'data-food="Yes"')
    grid_cards = list(re.finditer(r'<a class="card".*?</a>', s, re.S))
    ver = [g for g in grid_cards if 'tag verified' in g.group(0)]
    after = [g for g in ver if cname(g.group(0)) < key(B['name'])]
    anchor = after[-1] if after else ver[0]
    pos = anchor.end() if after else anchor.start()
    s = s[:pos] + ('\n' + c if after else c + '\n') + s[pos:]
    for a, b in (('26 estates, 17 of them', '27 estates, 18 of them'), ('26 vineyards', '27 vineyards'), ('All 26', 'All 27')):
        s = s.replace(a, b)
    s = add_itemlists(s, B['name'], BURL)
    wr(p, s); print('east sussex hub', len(md))

# ---------- Sussex hub ----------
p = 'sussex/index.html'; s = rd(p)
if f'id="v-{B["slug"]}"' not in s:
    s, md = add_map(s, [{'s': B['slug'], 'n': B['name'], 't': 'East Grinstead', 'town': 'Groombridge', 'h': f'/v/{B["slug"]}', 'lat': B['lat'], 'lng': B['lng'],
                         'v': True, 'img': f'../img/plates/{B["slug"]}.svg', 'c': '#4C5A63', 'tl': 'East Grinstead & High Weald'}], mid='atlas-data')
    busi = re.search(r'<article class="vcard" id="v-busi-jacobsohn-wine-estate".*?</article>', s, re.S)
    vc = (f'<article class="vcard" id="v-{B["slug"]}" data-slug="{B["slug"]}" data-trail="East Grinstead" data-visit="open" data-food="Yes" data-stay="No" data-wed="?" style="--tc:#4C5A63">'
          f'<div class="vc-media"><img src="../img/plates/{B["slug"]}.svg" width="400" height="300" loading="lazy" decoding="async" alt="Illustration of {B["name"]}"><span class="vc-illus">Illustration</span>'
          f'<p class="vc-trail"><span class="vc-dot" aria-hidden="true"></span>East Grinstead &amp; High Weald</p></div><div class="vc-body"><p class="vc-picked">Selected on the map</p>'
          f'<h3 class="vc-name"><a href="/v/{B["slug"]}">{B["name"]}</a></h3><p class="vc-town">Groombridge</p>'
          f'<p class="vc-hook">{BCARD_HOOK}</p>'
          f'<div class="vc-tags"><span class="vc-tag vc-tag--v">&#10003; Estate-verified</span></div><div class="vc-foot"><p class="vc-rail"><span class="vc-rail-l">Nearest station</span> Spa Valley Railway (steam) from Tunbridge Wells</p>'
          f'<button type="button" class="vc-map" data-slug="{B["slug"]}" aria-label="Show on map: {B["name"]}">Show on map</button></div></div></article>')
    s = s[:busi.end()] + vc + s[busi.end():]
    for a, b in (('of 47 vineyards', 'of 48 vineyards'), ('all 47 vineyards', 'all 48 vineyards'), ('All 47 Sussex', 'All 48 Sussex'), ('all 47 Sussex', 'all 48 Sussex'),
                 ('Find all 47 estates', 'Find all 48 estates'), ('Explore all 47 vineyards', 'Explore all 48 vineyards'), ('"text": "47 vineyards in Sussex', '"text": "48 vineyards in Sussex'),
                 ('>47 vineyards in Sussex', '>48 vineyards in Sussex'), ('All 47, Tours', 'All 48, Tours')):
        s = s.replace(a, b)
    s = add_itemlists(s, B['name'], BURL)
    assert '"numberOfItems":48' in s or '"numberOfItems": 48' in s
    wr(p, s); print('sussex hub', len(md))

# ---------- Trail page ----------
p = 'trail/east-grinstead-high-weald.html'; s = rd(p)
if f'href="/v/{B["slug"]}"' not in s:
    busi = re.search(r'<a class="card"[^>]*href="/v/busi-jacobsohn-wine-estate">.*?</a>', s, re.S)
    c = card(B, 'Tunbridge Wells').replace(f'Estate-verified: {html.escape(short(B), quote=False)}', 'Estate-verified: ' + BCARD_HOOK).replace('data-food="No"', 'data-food="Yes"')
    c = c.replace('&#8614;', '↦')
    s = s[:busi.end()] + c + s[busi.end():]
    s = s.replace('4 estates welcome visitors: Kingscote Estate, Busi Jacobsohn Wine Estate, Wildwood Vineyard and Rowfant Vineyard.',
                  '5 estates welcome visitors: Kingscote Estate, Busi Jacobsohn Wine Estate, Birchden Vineyards, Wildwood Vineyard and Rowfant Vineyard.')
    s = s.replace('Vineyards:</strong> 4<', 'Vineyards:</strong> 5<').replace('Tunbridge Wells: 4 to Visit', 'Tunbridge Wells: 5 to Visit')
    s = re.sub(r'(<p>)4( estates welcome visitors: )', r'\g<1>5\2', s)
    s = add_itemlists(s, B['name'], BURL)
    wr(p, s); print('trail page')
so = 'tools/seo_overrides.json'; fp = os.path.join(SITE, '..', so); t = open(fp, encoding='utf-8').read()
t = t.replace('Vineyards Near East Grinstead & Tunbridge Wells: 4 to Visit', 'Vineyards Near East Grinstead & Tunbridge Wells: 5 to Visit'); open(fp, 'w', encoding='utf-8').write(t)

# ---------- regions page ----------
p = 'regions/index.html'; s = rd(p)
if f'"s":"{B["slug"]}"' not in s:
    s, md = add_map(s, [mapent(B)])
    s = re.sub(r'(<a class="card" href="/sussex/">.*?<span class="tag on">)47 vineyards', r'\g<1>48 vineyards', s, 1, re.S)
    wr(p, s); print('regions map', len(md))

# ---------- homepage ----------
p = 'index.html'; s = rd(p)
if f'"s":"{B["slug"]}"' not in s and f'"s": "{B["slug"]}"' not in s:
    m = re.search(r'(id="uk-data">)(.*?)(</script>)', s, re.S)
    raw = m.group(2); ud = json.loads(raw)
    sep = (', ', ': ') if '", "' in raw[:200] else (',', ':')
    ud.append({'s': B['slug'], 'n': B['name'], 't': B['town'], 'r': 'sussex', 'h': f'/v/{B["slug"]}', 'lat': B['lat'], 'lng': B['lng'], 'v': True, 'f': True, 'st': False})
    ud.sort(key=lambda x: x['n'].lower())
    s = s[:m.start(2)] + json.dumps(ud, ensure_ascii=False, separators=sep) + s[m.end(2):]
    g = re.search(r'<section class="ud-group" data-r="sussex"[^>]*><h3><a href="[^"]+">[^<]*</a> <i>(\d+)</i></h3><ul>(.*?)</ul></section>', s, re.S)
    rows = re.findall(r'<li class="ud-row".*?</li>', g.group(2), re.S)
    rows.append(f'<li class="ud-row" data-s="{B["slug"]}"><a href="/v/{B["slug"]}">{B["name"]}</a><span>{B["town"]}</span><b>&#10003; Verified</b></li>')
    rows.sort(key=lambda r: key(re.search(r'<a [^>]*>(.*?)</a>', r).group(1)))
    new = g.group(0)[:g.start(1) - g.start()] + str(len(rows)) + g.group(0)[g.end(1) - g.start():g.start(2) - g.start()] + ''.join(rows) + '</ul></section>'
    s = s[:g.start()] + new + s[g.end():]
    s = fix_itemlist(s, [(B['name'], BURL)])
    wr(p, s); print('homepage entries', len(ud))

# ---------- verified badge page ----------
p = 'verified.html'; s = rd(p)
if f'"{B["slug"]}"' not in s:
    s = s.replace('var D={', 'var D={' + f'"{B["slug"]}": {{"n": "{B["name"]}", "c": "Sussex", "m": "{MONTH}"}}, ', 1)
    m = re.search(r'(<select id="vb-pick">)(.*?)(</select>)', s, re.S)
    opts = re.findall(r'<option value="[^"]*">.*?</option>', m.group(2)) + [f'<option value="{B["slug"]}">{B["name"]}</option>']
    first = [o for o in opts if 'value=""' in o]
    opts = first + sorted([o for o in opts if 'value=""' not in o], key=lambda o: re.search(r'>(.*?)<', o).group(1).lower())
    s = s[:m.start(2)] + ''.join(opts) + s[m.end(2):]
    wr(p, s); print('verified page')

# ---------- counts everywhere ----------
pairs = [('All 153 vineyards', 'All 154 vineyards'), ('All 153 estates', 'All 154 estates'), ('153 vineyards', '154 vineyards'), ('153 Estates', '154 Estates'),
         ('153 estates', '154 estates'), ('<b id="uk-n">153</b>', '<b id="uk-n">154</b>'),
         ('130 checked with the estate', '131 checked with the estate'), ('130 estates', '131 estates'), ('130 of the', '131 of the'),
         ('130 vineyards so far', '131 vineyards so far'), ('130 of them', '131 of them'), ('Find all 47 Sussex vineyards', 'Find all 48 Sussex vineyards')]
nfiles = 0
for d, _, fs in os.walk(SITE):
    for f in fs:
        if not f.endswith(('.html', '.txt')): continue
        fp = os.path.join(d, f); s = open(fp, encoding='utf-8').read(); o = s
        for a, b in pairs: s = s.replace(a, b)
        if s != o: open(fp, 'w', encoding='utf-8').write(s); nfiles += 1
print('count updates in', nfiles, 'files')

# =====================================================================
# 3. New farm pages: Groom's Farm Shop (Bucks), Castle Farm (Kent), Brogdale Collections (Kent)
#    Facts only from each farm's own email. No prices (Brogdale's ticket prices left out on purpose).
# =====================================================================
FARMS = [
 dict(slug='grooms-farm-shop', name='Groom’s Farm Shop', county='Buckinghamshire', town='Willowdene Farm, Ivinghoe', place='Ivinghoe', lat=51.835, lng=-0.632,
      site='https://www.groomsfarm.co.uk', kind='Butcher &amp; farm shop', tags=['Butcher', 'Homemade bakes', 'Dogs welcome', 'Parking'],
      photo=('grooms', 'Wooden shelves of fresh fruit and vegetables outside Groom’s Farm Shop, under an apple tree', 'Fruit and veg outside the shop', 'Photograph courtesy of Groom’s Farm Shop'),
      hook='A butcher’s and farm shop at Willowdene Farm, Ivinghoe, with homemade sausages, pasties, sausage rolls, scotch eggs, quiches and pies, open Thursday to Saturday.',
      lead='Groom’s is mainly a butcher’s shop, open three days a week. Come for the homemade sausages, then find the Ivinghoe Egg Store in the village.',
      boxes=[('C', 'Opening hours', '<strong>Thursday 8am–5pm</strong>, <strong>Friday 8am–5pm</strong> and <strong>Saturday 8am–1pm</strong>.'),
             ('C', 'Made on the farm', 'They make <strong>sausage rolls, pasties, scotch eggs, quiches and pies every week</strong>, with the occasional sweet treat too.'),
             ('C', 'Don’t miss', 'Groom’s is mainly a butcher’s, so the farm’s tip is the <strong>homemade sausages</strong>.'),
             ('C', 'The Ivinghoe Egg Store', 'The hens live at the family’s other farm, but you can buy their eggs from the <strong>Egg Store vending machine in Ivinghoe</strong>, open <strong>7 days a week</strong>. The farm says it’s a novelty worth a visit.'),
             ('C', 'The birds', 'Visitors can’t see the turkeys or hens: the turkeys are only on the farm for part of the year, and bird flu biosecurity rules it out.'),
             ('C', 'Dogs, buggies and parking', '<strong>Dogs are allowed in the shop</strong>, it’s <strong>accessible with a buggy</strong>, and there’s <strong>parking</strong>.'),
             ('C', 'Nearby', 'The farm’s own suggestions in the village: <strong>Ivinghoe Beacon</strong> and <strong>the Windmill</strong>.')],
      getting='The closest stations are <strong>Cheddington</strong> and <strong>Tring</strong>. From there a bus may run to the next village, <strong>Pitstone</strong>, which is within easy walking distance. The farm is slightly out of Ivinghoe, with a footpath all the way down. (Confirmed by the farm; check bus times before you travel.)',
      facts=[('Where', 'Willowdene Farm, Ivinghoe'), ('Open', 'Thu & Fri 8am–5pm, Sat 8am–1pm'), ('Homemade', 'Sausage rolls, pasties, scotch eggs, quiches, pies'),
             ('Dogs', 'Allowed in the shop'), ('Buggies', 'Accessible'), ('Parking', 'Yes'), ('By train', 'Cheddington or Tring')],
      faqs=[('When is Groom’s Farm Shop open?', 'Thursday 8am to 5pm, Friday 8am to 5pm and Saturday 8am to 1pm.'),
            ('Are dogs allowed in Groom’s Farm Shop?', 'Yes, dogs are allowed in the shop, and it’s accessible with a buggy.'),
            ('Is there parking at Groom’s Farm Shop?', 'Yes, there is parking at the shop.'),
            ('Can you see the turkeys or hens at Groom’s?', 'No. Bird flu biosecurity rules it out, but the eggs are sold at the Ivinghoe Egg Store vending machine, open 7 days a week.'),
            ('Which station is nearest to Groom’s Farm Shop?', 'Cheddington or Tring. A bus may run to Pitstone, which is within easy walking distance of the farm.')],
      cal=[]),
 dict(slug='castle-farm', name='Castle Farm', county='Kent', town='Redmans Lane, Shoreham, near Sevenoaks', place='Shoreham', lat=51.342, lng=0.186,
      site='https://www.castlefarmkent.co.uk', kind='Lavender farm, farm shop &amp; coffee cart', tags=['Lavender', 'Sunflowers', 'Coffee cart', 'Dogs welcome'],
      photo=None,
      hook='A family farm in the Darent Valley at Shoreham, with lavender fields in summer, sunflowers in August, and a farm shop and coffee cart open all year.',
      lead='Castle Farm is best known for its lavender. In lavender season, book ahead: many events sell out. The farm shop and coffee cart are open all year round.',
      boxes=[('C', 'Lavender season', 'It’s <strong>recommended to pre-book tickets</strong> in lavender season, as many events sell out. Events run from the <strong>Lavender Walks field</strong> to <strong>Guided Tours</strong> and <strong>Lavender Picnics</strong>, with all details released on the farm’s website <strong>every spring</strong>.'),
             ('S', 'When the lavender flowers', 'The fields are in bloom from about <strong>late June to late July</strong>.'),
             ('C', 'Sunflowers', 'In <strong>August</strong>, probably from the <strong>week of 9 August 2027</strong>. It changes each year with the weather, so final dates go on the website.'),
             ('C', 'Farm shop and coffee cart', '<strong>Tuesday to Saturday 9am–5pm</strong>, <strong>Sundays and bank holidays 10am–5pm</strong>, with the coffee cart closing at <strong>4.30pm</strong>. The same <strong>all year round</strong>.'),
             ('C', 'Dogs', 'Dogs on a lead are very welcome, with <strong>water bowls outside the farm shop</strong> and <strong>dog treats at the coffee cart</strong>. Dogs aren’t allowed <strong>inside the farm shop</strong>, or at the <strong>Lavender Picnic</strong> events, but are welcome on the Guided Lavender Tours and in the Lavender Walks field.'),
             ('C', 'Don’t miss', 'The view from the <strong>little bridge over the River Darent</strong>: look out for wildlife on the river and the farm’s cattle grazing in the water meadows.')],
      getting='The farm is an <strong>easy walk from either Eynsford or Shoreham station</strong>. The farm’s website has a footpath route from the stations. (Confirmed by the farm.)',
      facts=[('Where', 'Redmans Lane, Shoreham, Kent'), ('Shop & coffee cart', 'Tue–Sat 9am–5pm; Sun & bank holidays 10am–5pm'), ('Coffee cart', 'Closes 4.30pm'),
             ('Lavender', 'Late June to late July; pre-book'), ('Sunflowers', 'August'), ('Dogs', 'On a lead; not in the shop'), ('By train', 'Eynsford or Shoreham, easy walk')],
      faqs=[('Do you need to book to see the lavender at Castle Farm?', 'It’s recommended to pre-book in lavender season, as many events sell out. Details are released on the farm’s website every spring.'),
            ('When are the sunflowers at Castle Farm?', 'In August, probably from the week of 9 August 2027. Final dates go on the farm’s website.'),
            ('Is Castle Farm’s shop open in winter?', 'Yes. The farm shop and coffee cart keep the same hours all year round: Tuesday to Saturday 9am to 5pm, Sundays and bank holidays 10am to 5pm.'),
            ('Are dogs allowed at Castle Farm?', 'Yes, on a lead, with water bowls outside the shop and treats at the coffee cart. Dogs can’t go inside the farm shop or to the Lavender Picnic events.'),
            ('Can you walk to Castle Farm from the station?', 'Yes, it’s an easy walk from either Eynsford or Shoreham station.')],
      cal=[('Late June–late July', 6.9, 'Lavender season (pre-book)'), ('August', 8.05, 'Sunflowers')]),
 dict(slug='brogdale-collections', name='Brogdale Collections', county='Kent', town='Brogdale Farm, Faversham', place='Faversham', lat=51.302, lng=0.877,
      site='https://www.brogdalecollections.org', kind='Orchards, pick-your-own &amp; fruit festivals', tags=['Pick your own', 'Orchard walks', 'Festivals'],
      photo=None,
      hook='The orchards at Brogdale Farm near Faversham, run by a charity, with self-guided orchard walks all year, pick-your-own fruit from June to October and fruit festivals through the year.',
      lead='Brogdale is an orchard visit at any time of year, and a pick-your-own day from June to October. Access to the orchard is ticketed, and you can book or just turn up.',
      boxes=[('C', 'Pick-your-own', 'From <strong>12 June to the end of October 2027</strong>: <strong>cherries in June</strong>, <strong>plums in July and August</strong>, <strong>apples from August</strong> to the end of the season and <strong>pears in September</strong>. Booking or turning up are both fine. Fruit is paid for by the container, not weighed, and tasting is encouraged.'),
             ('C', 'Orchard walks', 'Self-guided walks <strong>all year round, 10am–4pm every day</strong>, with a map from the office.'),
             ('C', 'Guided tours', 'In season, on <strong>advertised Tuesdays and Thursdays</strong> (twice a month) and at <strong>weekends from April to November</strong>.'),
             ('C', 'Festivals in 2027', '<strong>Wassailing</strong> 16 January, <strong>Hanami Blossom Festival</strong> 10–11 April, <strong>Cherry Fair</strong> 26–27 June, <strong>Plum Weekend</strong> 14–15 August, the new <strong>Brogdale Wine and Cider Festival</strong> 28–29 August, showcasing local wineries, <strong>Pear Fair</strong> 18–19 September and the <strong>Apple Fair</strong> 2–3 October.'),
             ('C', 'The Courtyard Café', 'A new business is expected to take over the café soon, so <strong>call ahead</strong> before planning lunch there.'),
             ('C', 'Dogs', '<strong>Only guide dogs</strong> are allowed in the orchards.')],
      getting='It’s about a <strong>20-minute walk from Faversham station</strong>. There’s a <strong>free bus to the station</strong> for the Wine and Cider Festival. If you’d rather take a taxi, the farm suggests <strong>booking in advance</strong>. (Confirmed by the farm.)',
      facts=[('Where', 'Brogdale Farm, Brogdale Road, Faversham'), ('Orchard walks', 'All year, 10am–4pm daily'), ('Pick-your-own', '12 June to end of October 2027'),
             ('Booking', 'Book ahead or turn up'), ('Wine & Cider Festival', '28–29 August 2027'), ('Dogs', 'Guide dogs only in the orchards'), ('By train', 'Faversham, about 20 minutes’ walk')],
      faqs=[('When is pick-your-own at Brogdale?', 'From 12 June to the end of October 2027: cherries in June, plums in July and August, apples from August and pears in September.'),
            ('Do you need to book at Brogdale?', 'Access to the orchard is ticketed, but booking ahead or turning up are both fine.'),
            ('Can you walk the orchards at Brogdale in winter?', 'Yes. Self-guided orchard walks run all year, 10am to 4pm every day, with a map from the office.'),
            ('When is the Brogdale Wine and Cider Festival?', '28–29 August 2027, showcasing local wineries. There’s a free bus to Faversham station for the festival.'),
            ('Are dogs allowed at Brogdale?', 'Only guide dogs are allowed in the orchards.'),
            ('How far is Brogdale from Faversham station?', 'About a 20-minute walk.')],
      cal=[('16 January', 1.16, 'Wassailing'), ('10–11 April', 4.1, 'Hanami Blossom Festival'), ('12 June–end of October', 6.12, 'PYO cherries, plums, apples, pears'),
           ('26–27 June', 6.26, 'Cherry Fair'), ('14–15 August', 8.14, 'Plum Weekend'), ('28–29 August', 8.28, 'Wine and Cider Festival'),
           ('18–19 September', 9.18, 'Pear Fair'), ('2–3 October', 10.02, 'Apple Fair')]),
]

# Groom's photo: the veg stall, cropped to 4:3 around the shelves
def save_farm_photo(f):
    from PIL import ImageOps
    im = ImageOps.exif_transpose(Image.open(TR + 'mcp-Gmail-blob-1796228130883-d3xq5a.jpg')).convert('RGB')
    w, h = im.size; th = round(w * 3 / 4); top = round(h * 0.14)
    im = im.crop((0, top, w, top + th))
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(os.path.join(SITE, f'img/{f["slug"]}-1.jpg'), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(SITE, f'img/{f["slug"]}-1.webp'), quality=80)
    return im.size
for f in FARMS:
    if f['photo']: f['dims'] = save_farm_photo(f)
    wr(f'farms/{f["slug"]}.html', fpage(f))
print('farm pages', len(FARMS))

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
    # calendar, in date order
    ORDER = {'Last Saturday of the month': 0, 'Late March': 3.2, 'April': 4, 'Late May–June': 5.8, 'June': 6, 'Mid-June': 6.5, 'July–August': 7,
             'From 2 October': 10.0, 'October': 10.1, 'October half term': 10.5, '16–31 October': 10.6, 'Early December': 12}
    m = re.search(r'(<h2>Through the year</h2>.*?<dl class="facts">)(.*?)(</dl>)', s, re.S)
    rows = [(ORDER[re.search(r'<dt>(.*?)</dt>', r).group(1)], i, r) for i, r in enumerate(re.findall(r'<div><dt>.*?</dd></div>', m.group(2)))]
    for f in new_f:
        for w, k, ev in f['cal']:
            rows.append((k, 100 + len(rows), f'<div><dt>{w}</dt><dd>{ev} · <a href="/farms/{f["slug"]}">{f["name"]}</a></dd></div>'))
    rows.sort()
    s = s[:m.start(2)] + ''.join(r for _, _, r in rows) + s[m.end(2):]
    for a, b in (('<p class="eyebrow">Sussex, Kent &amp; Surrey</p>', '<p class="eyebrow">Sussex, Kent, Surrey &amp; Bucks</p>'),
                 ('Seven farms we’ve checked', 'Ten farms we’ve checked'),
                 ('Farm Shops &amp; Pick Your Own in Sussex, Kent &amp; Surrey', 'Farm Shops &amp; Pick Your Own in the South East'),
                 ('Seven farm shops and pick-your-own farms in Sussex, Kent and Surrey, checked with the farms', 'Ten farm shops and pick-your-own farms in Sussex, Kent, Surrey and Bucks, checked with the farms'),
                 ('Seven farm shops and pick-your-own farms in Sussex, Kent and Surrey', 'Ten farm shops and pick-your-own farms in Sussex, Kent, Surrey and Buckinghamshire')):
        s = s.replace(a, b)
    hub = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    for f in new_f: hub[0]['hasPart'].append({'@type': 'WebPage', 'url': f'{BASE}/farms/{f["slug"]}', 'name': plain(f['name'])})
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda mm: '<script type="application/ld+json">' + json.dumps(hub, ensure_ascii=False) + '</script>', s, 1, re.S)
    wr(p, s); print('farms hub +', len(new_f))

p = 'index.html'; s = rd(p)
s = s.replace('Seven farms in Sussex, Kent and Surrey', 'Ten farms in Sussex, Kent, Surrey and Buckinghamshire').replace('See all seven farms', 'See all ten farms')
wr(p, s)

# =====================================================================
# 4. sitemap + llms.txt
# =====================================================================
p = 'sitemap.xml'; s = rd(p)
urls = [f'/v/{B["slug"]}'] + [f'/farms/{f["slug"]}' for f in FARMS]
add = ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n'
              for u in urls if f'<loc>{BASE}{u}</loc>' not in s)
s = s.replace('</urlset>', add + '</urlset>')
for u in ('/', '/regions/', '/sussex/', '/east-sussex/', '/trail/east-grinstead-high-weald', '/farms/', '/verified', '/v/hattingley-valley'):
    s = re.sub(rf'(<loc>{re.escape(BASE + u)}</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
wr(p, s)

p = 'llms.txt'; s = rd(p)
if B['slug'] not in s:
    s = s.replace('## Newly verified (December 2026)\n', '## Newly verified (December 2026)\n' + f'- [{B["name"]}]({BURL}): {plain(B["hook"])}\n', 1)
    assert B['slug'] in s
for f in FARMS:
    if f['slug'] not in s:
        line = f'- [{plain(f["name"])}]({BASE}/farms/{f["slug"]}): {plain(f["hook"])}\n'
        last = list(re.finditer(r'- \[[^\]]+\]\(https://thatchandtrail\.com/farms/[a-z-]+\)[^\n]*\n', s))[-1]
        s = s[:last.end()] + line + s[last.end():]
wr(p, s)
print('done')
