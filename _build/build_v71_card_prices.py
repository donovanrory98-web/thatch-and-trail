"""v71, 1 Jan 2027: tour price and opening days on every card of the town pages and the dog-friendly guide. Safe to run again.
Reads data/card_facts.json. Change a price there (after reading the vineyard's own page), run this, then tools/apply_seo.py and tools/check_site.py."""
import glob, html, json, os, re
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'
D = json.load(open(ROOT + '/data/card_facts.json', encoding='utf-8')); C = D['cards']; e = html.escape
CSS = '<style id="cfacts-css">.cfacts{margin:12px 0 0;display:flex;flex-direction:column;gap:2px;line-height:1.4}.cfacts b{font-size:1rem;color:var(--vine)}.cfacts span{font-size:.9rem}.cfnote{margin:10px 0 18px;font-size:.95rem}</style>'
money = lambda v: f'£{v:.2f}' if v % 1 else f'£{int(v)}'
rules = json.load(open(ROOT + '/tools/seo_overrides.json', encoding='utf-8')); tot = 0
for f in sorted(glob.glob(SITE + '/near/*.html')) + [SITE + '/guide/dog-friendly-vineyards.html']:
    h = h0 = open(f, encoding='utf-8').read(); s = os.path.basename(f)[:-5]
    if '<a class="card"' not in h: continue
    h = re.sub(r'<div class="cfacts">.*?</div>\n?', '', h, flags=re.S); h = re.sub(r'<p class="cfnote">.*?</p>\n?', '', h, flags=re.S); h = re.sub(r'<style id="cfacts-css">.*?</style>\n?', '', h, flags=re.S)
    low, n = [], 0
    def card(m):
        global tot
        nonlocal_n = C.get(m[2])
        if not nonlocal_n: return m[0]
        c = nonlocal_n
        if 'price' in c: tot += 1; cnt.append(1)
        if 'low' in c: low.append(c['low'])
        line = '<div class="cfacts">' + (f"<b>{e(c['price'])}</b>" if 'price' in c else '') + (f"<span>{e(c['days'])}</span>" if 'days' in c else '') + '</div>\n'
        return m[1] + m[3].replace('<p class="chook">', line + '<p class="chook">', 1) if '<p class="chook">' in m[3] else m[1] + m[3].replace('</a>', line + '</a>')
    cnt = []
    h = re.sub(r'(<a class="card"[^>]*href="/v/([a-z0-9-]+)"[^>]*>)(.*?</a>)', card, h, flags=re.S)
    h = h.replace('</head>', CSS + '\n</head>', 1)
    note = f'<p class="cfnote">Tour prices are for one adult, from each vineyard\u2019s own website, checked on {D["checked"]}. Check before you book. <a href="/guide/how-much-is-a-vineyard-tour">Compare tour prices across the country</a>.</p>\n'
    if cnt: h = h.replace('<div class="grid">', note + '<div class="grid">', 1)
    if h != h0: open(f, 'w', encoding='utf-8').write(h)
    if s not in ('index', 'dog-friendly-vineyards') and low:
        town = s.replace('-', ' ').title(); p = money(min(low)); miles = re.search(r'vineyards within (\d+) miles', h); miles = miles[1] if miles else '20'
        t = f'Vineyards near {town}: {{n}} to Visit, Tours from {p}'
        d = f'{{n}} vineyards within {miles} miles of {town}, with what a tour costs (from {p} a person), the days they open and how far each one is.'
        r = {k: v for k, v in rules.get(f'near/{s}.html', {}).items() if k == 'h1'}; r.update(title=t, description=d, why='v71: says the price'); rules[f'near/{s}.html'] = r
        print(f'{s:18}', len(cnt), 'prices', len(t), len(d), t)
    else: print(s, len(cnt))
json.dump(rules, open(ROOT + '/tools/seo_overrides.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(tot)
