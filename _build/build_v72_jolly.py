"""v72, 1 Jan 2027: the first two bright articles, which Rory read and passed: English fizz for £30 or less (new) and ten English reds to buy
now (on top of the full list of 37 medals in best-english-red-wine). Words and colours: data/jolly/*.html and jolly.css.
Every price was read on the winery's own shop on 1 January 2027. Re-read them in March. Safe to run again."""
import os, re, json, html
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'; J = ROOT + '/data/jolly'
rd = lambda p: open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
ISO = '2027-01-01'; B = 'https://thatchandtrail.com'
css = rd(SITE + '/style.css'); css = re.sub(r'\n/\* jolly:start \*/.*?/\* jolly:end \*/\n', '', css, flags=re.S).rstrip()
wr(SITE + '/style.css', css + '\n\n/* jolly:start */' + rd(J + '/jolly.css') + '/* jolly:end */\n')
def put(slug, title, desc, h1, crumb, body, keep='', names=()):
    assert len(title) <= 62 and 110 <= len(desc) <= 160, (slug, len(title), len(desc))
    url = f'{B}/guide/{slug}'; h = rd(SITE + '/guide/best-english-bacchus.html'); a, z = h.find('<main'), h.find('</main>'); head, foot = h[:a], h[z:]
    t, d = html.escape(title, quote=False), html.escape(desc)
    head = re.sub(r'<!--pichead-->.*?<!--/pichead-->', '', head, flags=re.S)
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t}</title>', head, count=1, flags=re.S)
    for k in ('name="description"', 'property="og:description"'): head = re.sub(r'<meta content="[^"]*" ' + k + '/>', lambda m: f'<meta content="{d}" {k}/>', head)
    head = re.sub(r'<meta content="[^"]*" property="og:title"/>', lambda m: f'<meta content="{t}" property="og:title"/>', head)
    head = re.sub(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{url}" rel="canonical"/>', head); head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url}" property="og:url"/>', head)
    org = {"@type": "Organization", "name": "Thatch & Trail", "url": B + "/about"}
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "mainEntityOfPage": url, "datePublished": ISO if slug.startswith('english') else '2026-12-31', "dateModified": ISO, "author": org, "publisher": org},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "All vineyard guides", "item": B + "/guide/"}, {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}]
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    head = head.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n</head>', 1)
    nav = f'<div class="wrap" style="padding-bottom:12px"><nav aria-label="Breadcrumb" class="crumb"><a href="/guide/">All vineyard guides</a> <i>/</i> <span aria-current="page">{crumb}</span></nav></div>'
    wr(f'{SITE}/guide/{slug}.html', head + f'<main id="main">\n{nav}\n{body}\n{keep}\n' + foot)
go = lambda *l: '<p class="wgo">' + ' '.join(f'<a href="/guide/{u}">{t}</a>' for u, t in l) + '</p>'
more = lambda s, *l: s[:s.rindex('</section>')] + go(*l) + '</section>'
put('english-sparkling-wine-30-or-less', 'English Sparkling Wine for £30 or Less: 14 to Buy', 'Fourteen English and Welsh sparkling wines from £16 to £30, read on the wineries’ own shops, with one gold medal winner at exactly £30.',
    'English sparkling wine for £30 or less: 14 bottles to buy', 'English fizz for £30 or less', more(rd(J + '/fizz.html'), ('best-english-red-wine', 'Ten English reds to buy now'), ('best-english-sparkling-wine', 'All 41 sparkling golds'), ('best-english-bacchus', 'Best English Bacchus')))
R = SITE + '/guide/best-english-red-wine.html'; old = rd(R)
if '<!--keep-->' in old: keep = re.search(r'<!--keep-->.*?<!--/keep-->', old, re.S).group(0); keep = re.sub(r'<!--pic-->.*?<!--/pic-->', '', keep, flags=re.S)
else:
    sec = re.search(r'<section class="prose wide">(.*?)</section>', old, re.S).group(1); parts = re.split(r'(?=<h2)', sec); assert 'try first' in parts[1]
    keep = '<!--keep--><div class="wrap"><div class="hubhead jkeep"><h2>All 37 English reds with a 2026 medal</h2><p class="lede">That’s the ten. Here’s everybody else, and the 17 vineyards on the list that you can visit.</p></div>\n<section class="prose wide">' + ''.join(parts[2:]) + '</section></div><!--/keep-->'
put('best-english-red-wine', '10 English Red Wines to Buy Now, from £18.99', 'Ten English reds you can buy now, each from a winery that won a medal in 2026. The gold medal one is £20 and the cheapest is £18.99.',
    '10 English red wines to buy now, from £18.99', 'English red wine', rd(J + '/red.html'), keep)
