"""v64, 31 Dec 2026: the two main pages stop saying it's Christmas. The homepage picture is a real vineyard on this guide (it was a snowy one
in Germany from Wikimedia), the falling snow and leaves are gone, and "By train" makes room for "Guides" in the menu (it stays in the footer and
under Guides). Safe to run again."""
import re, os, glob, html, json
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'
def rd(p): return open(f'{SITE}/{p}', encoding='utf-8').read()
def wr(p, s): open(f'{SITE}/{p}', 'w', encoding='utf-8').write(s)
from PIL import Image
def sizes(name):
    im = Image.open(f'{SITE}/img/{name}.jpg').convert('RGB'); out = f'{SITE}/img/{name}-900.webp'
    if not os.path.exists(out): im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS).save(out, quality=72, method=6)
    return im.size
def hero(h, name, alt, credit, base):
    w, ht = sizes(name)
    pic = (f'<picture aria-hidden="true" class="warm-hero-photo">\n<source sizes="100vw" srcset="{base}{name}-900.webp 900w, {base}{name}.webp {w}w" type="image/webp"/>\n'
           f'<img alt="{html.escape(alt)}" fetchpriority="high" height="{ht}" src="{base}{name}.jpg" width="{w}"/>\n</picture>')
    h = re.sub(r'<picture[^>]*class="warm-hero-photo">.*?</picture>', lambda m: pic, h, count=1, flags=re.S)
    h = re.sub(r'\s*<div aria-hidden="true" class="au-(?:snow|leaves)">.*?</div>', '', h, count=1, flags=re.S)
    h = re.sub(r'\s*<p class="hero-credit">.*?</p>', '', h, count=1, flags=re.S)
    i = h.index('class="warm-hero"'); j = h.index('</section>', i); k = h.rindex('</div>', i, j)  # last closing div inside the picture section
    return h[:k] + f'<p class="hero-credit">{credit}</p>\n' + h[k:]

# ---------- homepage
h = rd('index.html')
h = hero(h, 'limeburn-hill-vineyard-1', 'Vines at Limeburn Hill Vineyard at sunrise, with mist lying in the Chew Valley', 'Photo: <a href="/v/limeburn-hill-vineyard">Limeburn Hill Vineyard</a>, Somerset', '/img/')
h = h.replace('<span class="au-pill au-pill-xmas">Christmas 2026</span>', '<span class="au-pill">Winter 2027</span>').replace('Christmas markets.<br/>Frosty walks.<br/><em>English fizz.</em>', 'Winter tours.<br/>Sunday roasts.<br/><em>English fizz.</em>').replace(' xmas-home', '').replace('xmas-home ', '')
NT = sum(v.get('tour', True) for v in json.load(open(ROOT + '/data/tour_prices_all.json', encoding='utf-8'))['tours'].values())
n = re.search(r'(\d+) to Visit This Winter', rd('guide/vineyards-in-winter.html')).group(1)
sec = (f'<p class="eyebrow">This winter</p><h2 id="season-uk-title">{n} vineyards open this January</h2> <p>We read their websites on 31 December to see who’s open, who’s shut and until when. Winter tours lean on the winery, so you’ll stay dry.</p></div> '
       '<div class="uk-season-links"><a href="/guide/vineyards-in-winter"><b>Vineyards open in winter</b><span>By region, with reopening dates</span></a> <a href="/guide/how-much-is-a-vineyard-tour"><b>What a tour costs</b><span>' + str(NT) + ' vineyards, from £12.50 to £95</span></a> <a href="/guide/vineyard-restaurants-uk"><b>Vineyard restaurants</b><span>From a Michelin star to £29.50 roasts</span></a> <a href="/guide/best-english-sparkling-wine"><b>Best English sparkling wine</b><span>The 41 gold medals of 2026</span></a></div>')
h = re.sub(r'<p class="eyebrow">This winter</p><h2 id="season-uk-title">.*?<div class="uk-season-links">.*?</div>', lambda m: sec, h, count=1, flags=re.S)
wr('index.html', h)

# ---------- Sussex
MORE = len(glob.glob(SITE + '/v/*.html')) - 48
h = rd('sussex/index.html')
h = hero(h, 'tinwood-1', 'Rows of vines at Tinwood Estate, near Chichester', 'Photo: <a href="/v/tinwood-estate">Tinwood Estate</a>, near Chichester', '../img/')
for a, b in (('<span class="au-pill">Winter 2026</span>', '<span class="au-pill">Winter 2027</span>'),
 ('The vines are turning gold and the season moves indoors: Sunday roasts, raclette evenings and Christmas markets among the vines. Find all 48', 'The vines are bare and the season moves indoors: Sunday roasts, fondue on Fridays and tours of the winery. Find all 48'),
 ('estate-checked · updated November 2026', 'estate-checked · updated December 2026'), ('Cellar doors.<br/>Sunday roasts.<br/><em>Christmas.</em>', 'Cellar doors.<br/>Sunday roasts.<br/><em>English fizz.</em>'),
 ('<p class="eyebrow">Autumn &amp; winter 2026</p>', '<p class="eyebrow">Winter 2027</p>'),
 ('As the days shorten, the vineyard calendar moves indoors: roasts, raclette, workshops and Christmas markets. Every date and detail below was confirmed to us by the estate itself.', 'January is quiet in the vines and busy in the kitchens. These come from the estates themselves or from their own websites.'),
 ('<p>An 11am tour, then lunch or dinner in the Kitchen. Open Friday to Sunday all winter.</p>', '<p>An 11am tour, then lunch or dinner in the Kitchen. Closed until 21 January, then Friday to Sunday.</p>'),
 (' <a href="/guide/christmas-at-the-vineyard">Christmas at vineyards across England &amp; Wales →</a></p>', ' <a href="/guide/how-much-is-a-vineyard-tour">What a tour costs →</a></p>'),
 ('<p class="eyebrow">New this autumn</p>', '<p class="eyebrow">Beyond Sussex</p>'),
 ('We’ve started adding vineyards beyond Sussex, and each one goes live only once the estate has confirmed its details. 77 new estates so far, from Guernsey to Yorkshire, plus 8 more in Kent.', f'There are {MORE} more vineyards on this guide outside Sussex, from Guernsey to Yorkshire. Most have checked their own page.')):
    if a in h: h = h.replace(a, b)
    else: assert b in h or 'more vineyards on this guide' in b, a[:70]
h = re.sub(r'There are \d+ more vineyards on this guide', f'There are {MORE} more vineyards on this guide', h); wr('sussex/index.html', h)

# ---------- the menu: eleven items fit on a laptop, twelve don't
k = 0
for f in glob.glob(SITE + '/**/*.html', recursive=True):
    s = open(f, encoding='utf-8').read(); m = re.search(r'<nav aria-label="Primary">.*?</nav>', s, re.S)
    if m and '<a href="/guide/vineyards-by-train">By train</a>' in m.group(0):
        s = s.replace(m.group(0), m.group(0).replace('<a href="/guide/vineyards-by-train">By train</a>', ''), 1); open(f, 'w', encoding='utf-8').write(s); k += 1
print('season done; menus trimmed', k)
