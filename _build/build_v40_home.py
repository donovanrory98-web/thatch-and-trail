# v40: homepage refresh. Keeps the hero and the map; makes the rest less dry.
# - Directory lists show 6 per region with "Show all" (all links stay in the HTML)
# - New "From the estates" gallery of estates' own photos, credited as they asked
# - New farm shops & pick-your-own band
# - Verified cards updated to the latest estates, with their photos
# - Region tiles carry their map colour
# - Scroll-reveal on every card removed (it hid sections and read as generic)
import os, re, html, glob

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
P = os.path.join(SITE, 'index.html')
s = open(P, encoding='utf-8').read()

def sub1(pat, rep, s, flags=re.S):
    s2, n = re.subn(pat, lambda m: rep, s, count=1, flags=flags); assert n == 1, pat; return s2

# ---------- estate photo captions straight from each page ----------
caps = {}
for f in glob.glob(os.path.join(SITE, 'v', '*.html')):
    t = open(f, encoding='utf-8').read()
    m = re.search(r'<div class="phero"><picture><source srcset="\.\./img/([^"]+)\.webp".*?alt="([^"]*)".*?<div class="phcap">(.*?)</div>', t, re.S)
    if m:
        slug = os.path.basename(f)[:-5]
        name = re.search(r'<h1>(.*?)</h1>', t).group(1)
        town = re.search(r'<p class="lmeta">(.*?)</p>', t)
        caps[slug] = dict(img=m.group(1), alt=m.group(2), cap=m.group(3), name=name, town=town.group(1) if town else '')

PICK = ['the-grange', 'artelium-wine-estate', 'fairmile-vineyard', 'brecks-vineyard', 'limeburn-hill-vineyard', 'chase-end-vineyard',
        'high-clandon', 'beacon-down-vineyard', 'the-secret-vineyard', 'veenow', 'bantham-vineyard', 'reservoir-view-vineyard']
tiles = ''
for i, sl in enumerate(PICK):
    c = caps[sl]
    credit = c['cap'].split(' · ', 1)[-1]
    tiles += (f'<a class="eg-tile eg-{i}" href="/v/{sl}"><picture><source srcset="img/{c["img"]}.webp" type="image/webp">'
              f'<img src="img/{c["img"]}.jpg" alt="{c["alt"]}" loading="lazy" decoding="async"></picture>'
              f'<span class="eg-cap"><b>{c["name"]}</b><i>{c["town"].split(" · ")[0]}</i><small>{credit}</small></span></a>')
gallery = f'''<section aria-labelledby="eg-title" class="eg">
<div class="wrap">
<div class="eg-head"><h2 id="eg-title">From the estates themselves</h2><p>Every photo here comes from the estate itself, credited as they asked. Tap one to read that estate’s guide.</p></div>
<div class="eg-grid">{tiles}</div>
</div>
</section>
'''

farm = '''<section aria-labelledby="farm-title" class="fb">
<div class="wrap fb-grid">
<a class="fb-photo" href="/farms/felderland-farm"><picture><source srcset="img/felderland-farm-1.webp" type="image/webp"><img src="img/felderland-farm-1.jpg" alt="Ripe red cherries on a branch at Felderland, with a picker reaching into the trees behind" loading="lazy" decoding="async"></picture><small>Cherry picking at Felderland · Ian Jones Photography</small></a>
<div class="fb-copy">
<h2 id="farm-title">Farm shops and pick-your-own, near the vines</h2>
<p>Cherries in June, pumpkins before Halloween, a farmyard walk before a taproom pint. Six farms in Sussex and Kent, every detail checked with the people who run them, each paired with the nearest vineyards.</p>
<ul class="fb-list"><li><a href="/farms/felderland-farm">Felderland</a> pick-your-own fruit near Sandwich</li><li><a href="/farms/loddington-farm">Loddington Farm</a> shop, tap and weekend farm trail</li><li><a href="/farms/trenchmore-farm">Trenchmore</a> taproom and a 45-minute farm loop</li><li><a href="/farms/quex-barn">Quex Barn</a> butchery and restaurant on the Quex estate</li></ul>
<a class="fb-btn" href="/farms/">See all six farms</a>
</div>
</div>
</section>
'''

# ---------- place new sections ----------
s = s.replace('<section aria-labelledby="regions-title" class="rs-strip">', gallery + '<section aria-labelledby="regions-title" class="rs-strip">', 1)
assert 'class="eg"' in s
vt = '<section aria-labelledby="verified-title" class="v4-verified">'
assert vt in s
s = s.replace(vt, farm + vt, 1)

# ---------- verified cards: latest estates with their photos ----------
def vcard(sl, line):
    c = caps[sl]
    return (f'<a class="vc-ph" href="/v/{sl}"><picture><source srcset="img/{c["img"]}.webp" type="image/webp"><img src="img/{c["img"]}.jpg" alt="{c["alt"]}" loading="lazy"></picture>'
            f'<span>Verified November 2026</span><h3>{c["name"]}</h3><p>{line}</p></a>')
cards = ('<div class="v4-verified-cards">'
         + vcard('the-grange', 'Two-hour tours from February to December, a cellar door six days a week and four cottages on the estate.')
         + vcard('fairmile-vineyard', 'Tours by appointment every day of the year, and a 30-minute walk from Henley station.')
         + vcard('high-clandon', 'Open Days from April to October with Tour, Talk, Tasting at noon and 3pm.')
         + '</div>')
s = sub1(r'<div class="v4-verified-cards">.*?</div>\n</div>\n</section>', cards + '\n</div>\n</section>', s)

# ---------- region tiles carry their colour ----------
cols = dict(re.findall(r'data-r="([a-z-]+)" style="--tc:(#[0-9A-Fa-f]{6})"', s))
hrefmap = {'/sussex/': 'sussex', '/kent/': 'kent', '/surrey/': 'surrey', '/hampshire/': 'hampshire', '/thames/': 'thames', '/east/': 'east',
           '/southwest/': 'southwest', '/west/': 'west', '/wales/': 'wales', '/midlands/': 'midlands', '/north/': 'north', '/channel-islands/': 'islands'}
def tint(m):
    return f'<a href="{m.group(1)}" style="--tc:{cols[hrefmap[m.group(1)]]}">'
grid = re.search(r'<div class="rs-grid">.*?</div>', s, re.S).group(0)
s = s.replace(grid, re.sub(r'<a href="(/[a-z-]+/)">', tint, grid), 1)

# ---------- directory clamp script + styles ----------
if 'ud-more' not in s:
    js = '''<script>(function(){var L=document.getElementById('uk-list');if(!L)return;var G=[].slice.call(L.querySelectorAll('.ud-group')),N=6,total=L.querySelectorAll('.ud-row').length;
G.forEach(function(g){var r=g.querySelectorAll('.ud-row');if(r.length<=N)return;var b=document.createElement('button');b.type='button';b.className='ud-more';g.appendChild(b);
b.addEventListener('click',function(){g.classList.toggle('open');clamp();});});
function clamp(){var vis=L.querySelectorAll('.ud-row:not([hidden])').length,filtered=vis<total;G.forEach(function(g){var r=[].slice.call(g.querySelectorAll('.ud-row')),b=g.querySelector('.ud-more'),open=filtered||g.classList.contains('open');
r.forEach(function(x,i){x.classList.toggle('over',!open&&i>=N);});if(b){b.hidden=filtered;var name=g.querySelector('h3 a').textContent;b.textContent=g.classList.contains('open')?'Show fewer':'Show all '+r.length+' in '+name;}});}
document.addEventListener('click',function(e){if(e.target.closest('.uk-chips .chip'))setTimeout(clamp,0);});clamp();})();</script>'''
    s = s.replace('</body>', js + '\n</body>', 1)

css = '''
/* v40 homepage refresh */
.ud-row.over{display:none}
.ud-more{margin:10px 0 4px;background:none;border:1px solid var(--tc,#3B5A3F);color:var(--tc,#3B5A3F);font:600 .85rem/1 inherit;padding:10px 14px;border-radius:999px;cursor:pointer}
.ud-more:hover{background:var(--tc,#3B5A3F);color:#fff}
.ud-more:focus-visible{outline:2px solid #2f3a2c;outline-offset:2px}
.eg{padding:84px 0 70px;background:#f7efe2}
.eg-head{display:flex;justify-content:space-between;align-items:end;gap:32px;flex-wrap:wrap;margin-bottom:28px}
.eg-head h2{margin:0;font-size:clamp(2.1rem,4.2vw,3.4rem);font-weight:400;max-width:15ch}
.eg-head p{max-width:46ch;margin:0;color:#5c5344}
.eg-grid{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:190px;gap:12px}
.eg-tile{position:relative;overflow:hidden;border-radius:6px;display:block;color:#fff;text-decoration:none;background:#d9cbb3}
.eg-tile picture,.eg-tile img{width:100%;height:100%;object-fit:cover;display:block}
.eg-tile img{transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.eg-tile:hover img{transform:scale(1.04)}
.eg-tile:focus-visible{outline:3px solid #2f3a2c;outline-offset:3px}
.eg-cap{position:absolute;left:0;right:0;bottom:0;padding:34px 14px 11px;background:linear-gradient(transparent,rgba(20,18,12,.78));display:grid;gap:1px;line-height:1.25}
.eg-cap b{font-family:'Fraunces',Georgia,serif;font-weight:500;font-size:1.08rem}
.eg-cap i{font-style:normal;font-size:.82rem;opacity:.9}
.eg-cap small{font-size:.68rem;opacity:.72}
.eg-0{grid-column:span 2;grid-row:span 2}.eg-3{grid-row:span 2}.eg-6{grid-column:span 2}.eg-9{grid-column:span 2;grid-row:span 2}
@media (max-width:900px){.eg-grid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px;padding-bottom:10px;margin-right:calc(-1*clamp(16px,4vw,40px))}
.eg-tile{flex:0 0 78%;height:360px;scroll-snap-align:start}}
.fb{background:#2f3a2c;color:#f3ecdf;padding:70px 0}
.fb-grid{display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center}
.fb-photo{position:relative;display:block;border-radius:8px;overflow:hidden;aspect-ratio:4/3;max-width:100%}
.fb-photo img{width:100%;height:100%;object-fit:cover;display:block}
.fb-photo small{position:absolute;left:12px;bottom:10px;font-size:.7rem;color:#fff;background:rgba(0,0,0,.45);padding:3px 7px;border-radius:3px}
.fb-copy h2{color:#fff;font-weight:400;font-size:clamp(2rem,3.6vw,3rem);margin:0 0 14px;max-width:16ch}
.fb-copy p{color:#d9d2c3;max-width:52ch}
.fb-list{list-style:none;padding:0;margin:18px 0 26px;display:grid;gap:9px}
.fb-list li{color:#cfc7b6;font-size:.95rem}
.fb-list a{color:#f1d58f;font-weight:600;margin-right:6px}
.fb-btn{display:inline-block;background:#f1d58f;color:#2f3a2c;font-weight:700;padding:13px 20px;border-radius:4px;text-decoration:none}
.fb-btn:hover{background:#fff}
@media (max-width:900px){.fb-grid{grid-template-columns:1fr;gap:26px}}
.v4-verified-cards{grid-template-columns:repeat(3,1fr)}
.v4-verified-cards .vc-ph{padding:0 0 18px;overflow:hidden}
.v4-verified-cards .vc-ph picture{display:block;aspect-ratio:3/2;margin-bottom:14px}
.v4-verified-cards .vc-ph img{width:100%;height:100%;object-fit:cover;display:block}
.v4-verified-cards .vc-ph>span,.v4-verified-cards .vc-ph h3,.v4-verified-cards .vc-ph p{padding:0 18px}
@media (max-width:900px){.v4-verified-cards{grid-template-columns:1fr}}
.rs-grid a{border-left:4px solid var(--tc,#3B5A3F)}
'''
st = os.path.join(SITE, 'style.css')
cs = open(st, encoding='utf-8').read()
if '/* v40 homepage refresh */' not in cs:
    open(st, 'w', encoding='utf-8').write(cs + css)

open(P, 'w', encoding='utf-8').write(s)

# ---------- calmer motion: hero only ----------
open(os.path.join(SITE, 'motion.js'), 'w', encoding='utf-8').write(
"""(function () {
  var root = document.documentElement;
  window.addEventListener('load', function () { root.classList.add('hero-ready'); });
})();
""")
print('ok', len(PICK), 'gallery tiles')
