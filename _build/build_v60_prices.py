"""v60, 28 Dec 2026: what a tour costs, on the estate's own page. Prices live in data/tour_prices.json, each read on the estate's
own website. Safe to run again: it replaces the block, the question and the facts it wrote before."""
import re, os, html, json
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'
D = json.load(open(ROOT + '/data/tour_prices.json', encoding='utf-8')); E = lambda s: html.escape(s, quote=False)
done = 0
for slug, d in D['estates'].items():
    p = f'{SITE}/v/{slug}.html'; h0 = h = open(p, encoding='utf-8').read()
    for a, b in d['replace']:
        if b in h: continue
        assert a in h, (slug, a[:80]); h = h.replace(a, b)
    # facts at a glance
    for k, v in d['glance'].items():
        pat = re.compile(r'(<div><dt>' + re.escape(E(k)) + r'</dt><dd[^>]*>).*?(</dd></div>)', re.S)
        assert pat.search(h), (slug, k); h = pat.sub(lambda m: m.group(1) + E(v) + m.group(2), h, count=1)
    # what it costs, straight after the facts
    block = ('<div class="sec"><h2>What it costs</h2><div class="priced">' + ''.join(f'<div><span class="pl">{E(a)}</span><span class="pr">{E(b)}</span></div>' for a, b in d['rows'])
             + f'</div><p class="wsrc" style="margin-top:12px">From the estate’s own website, checked {D["checked"]}. <a href="/guide/vineyards-open-to-visit">Compare Sussex tours by price</a>.</p></div>')
    h = re.sub(r'\s*<div class="sec">\s*<h2>What it costs</h2>\s*<div class="priced">.*?</div>\s*</div>\s*(?:<p class="wsrc"[^>]*>.*?</p>\s*)?</div>', '', h, flags=re.S)
    m = re.search(r'<h2>At a glance</h2>.*?</dl>\s*</div>', h, re.S); assert m, slug
    h = h[:m.end()] + '\n' + block + h[m.end():]
    # the question people ask, first
    if d['faq']:
        q, a = d['faq']; h = re.sub(r'<div class="fq"><h3>' + re.escape(E(q)) + r'</h3><p>.*?</p></div>', '', h, flags=re.S)
        i = h.find('<h2>Common questions</h2>'); assert i > 0, slug; i += len('<h2>Common questions</h2>')
        h = h[:i] + f'<div class="fq"><h3>{E(q)}</h3><p>{E(a)}</p></div>' + h[i:]
    # search description, wherever the old one was used in the head
    old = re.search(r'<meta content="([^"]*)" name="description"/>', h).group(1); new = html.escape(d['desc'])
    head, rest = h.split('</head>', 1); head = head.replace(f'content="{old}"', f'content="{new}"')
    for o in {old, html.unescape(old)}: head = head.replace(json.dumps(o, ensure_ascii=False), json.dumps(d['desc'], ensure_ascii=False))
    h = head + '</head>' + rest
    assert '49.50' not in h, slug
    if h != h0: open(p, 'w', encoding='utf-8').write(h); done += 1
print('estate pages with prices', done)
# the old Leonardslee price on the Sussex hub's card
for rel in ('sussex/index.html',):
    p = f'{SITE}/{rel}'; h = open(p, encoding='utf-8').read(); n = re.sub(r'Brunch, Tour &amp; Tasting £49\.50pp, Gardens to Glass £65pp', 'Buggy tours £36.50pp, Brunch Club £59.50pp, Gardens to Glass £65pp', h)
    if n != h: open(p, 'w', encoding='utf-8').write(n); print('hub card', rel)
