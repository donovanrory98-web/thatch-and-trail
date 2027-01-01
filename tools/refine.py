"""Thatch & Trail index-quality pass. Idempotent. Runs after tools/build_guides.py (netlify.toml) and by hand.

1. No placeholder text on estate pages: drops FAQ answers that only say we're still confirming, and
   At-a-glance rows that say "Checking with the estate". Drops the "Also near here" links to /near/ pages.
2. No FAQ structured data anywhere (Google retired FAQ rich results in 2026; real answers stay on the page).
3. Single event pages stay up for visitors but leave Google's index (the calendar is the page to rank):
   noindex,follow and out of the sitemap. /near/<town> pages ARE indexed and in the sitemap: they were
   wrongly taken out on 17 Dec 2026 and put back on 24 Dec, as they rank around 8th to 12th. Keep them in.
4. County and region hubs, the Sussex trail pages and the day-out pages get a comparison table built
   from each estate's own At-a-glance facts.
5. "What's on" boxes tagged data-until="YYYY-MM-DD" disappear from estate pages once that date has passed,
   so a page never advertises an event that has already happened. Tag dated boxes when you add them.
6. The counts quoted at the top of hub and near pages are recounted from the vineyards on the page.
7. Every vineyard page lists the guides it appears in (GUIDES below), read from the guides themselves. Add a new guide to GUIDES."""
import datetime, glob, html, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = os.path.join(ROOT, "site")
E = lambda s: html.escape(str(s), quote=True)
FAQ_LD = re.compile(r'<script type="application/ld\+json"[^>]*>(?:(?!</script>).)*"FAQPage"(?:(?!</script>).)*</script>', re.S)
PENDING = re.compile(r"still confirming|checking with the estate|check before you go\.$", re.I)
NOINDEX_DIRS = ("events",)
ROBOTS = '<meta name="robots" content="noindex,follow">'
TODAY = datetime.date.today().isoformat()
EXPIRED = re.compile(r'<div class="estate-answer" data-until="(\d{4}-\d{2}-\d{2})">(?:(?!</div>).)*</div>\s*', re.S)
# each column takes the first of these At-a-glance rows the estate page has (pages word them differently)
COLS = [(("Tours & tastings", "Public tours", "Guided tour & tasting", "Tour & Tasting", "Open Day Tours", "Tours", "Summer tours", "Tour pricing", "Wine experiences", "Tours and tastings", "Cellar door", "Wine flights"), "Tours and tastings"),
        (("Food on site", "Food", "Café", "Café & shop"), "Food"), (("Stay on site", "Stay"), "Stay"), (("Dogs", "Dogs and children"), "Dogs"),
        (("Nearest station", "Nearest stations", "Getting there", "By train", "Car-free"), "Nearest station")]
def pick(f, keys):
    return next((f[k] for k in keys if f.get(k) and not PENDING.search(f[k])), "")


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def clean_estate(h):
    h = re.sub(r'<div class="fq"><h3>(?:(?!</div>).)*?</h3><p>(?:(?!</p>).)*?still confirming(?:(?!</p>).)*?</p></div>', "", h, flags=re.S | re.I)
    h = re.sub(r'<div><dt>[^<]*</dt><dd class="gap">Checking with the estate</dd></div>', "", h)
    h = re.sub(r'<p[^>]*><b>Also near here:</b>.*?</p>', "", h, flags=re.S)
    h = EXPIRED.sub(lambda m: "" if m.group(1) < TODAY else m.group(0), h)
    return h


def estate_facts(path):
    h = open(path, encoding="utf-8").read()
    dl = re.search(r'<dl class="facts">(.*?)</dl>', h, re.S)
    if not dl:
        return {}
    return {strip_tags(k): strip_tags(v) for k, v in re.findall(r"<dt>(.*?)</dt><dd[^>]*>(.*?)</dd>", dl.group(1), re.S)}


def hub_table(h):
    flags = {m.group(1): m.group(2) == "true" for m in re.finditer(r'"s":"([a-z0-9-]+)"[^}]*?"v":(true|false)', h)}
    cards = [(m.group(1), m.group(2)) for m in re.finditer(r'<article class="vcard" id="v-([a-z0-9-]+)"(.*?)</article>', h, re.S)]
    cards += [(m.group(1), m.group(2)) for m in re.finditer(r'<a class="card"[^>]*href="/v/([a-z0-9-]+)">(.*?)</a>', h, re.S)]
    if not cards:  # day-out pages: the estates are listed in the itinerary markup
        cards = [(s, f'<div class="cname">{n}</div>') for n, s in re.findall(r'"name": "([^"]+)", "url": "https://thatchandtrail.com/v/([a-z0-9-]+)"', h)]
    rows, seen = [], set()
    for slug, inner in cards:
        p = os.path.join(SITE, "v", slug + ".html")
        if slug in seen or not os.path.exists(p):
            continue
        seen.add(slug)
        f = estate_facts(p)
        nm = re.search(r'<h3 class="vc-name">(.*?)</h3>|<div class="cname">(.*?)</div>', inner, re.S)
        tw = re.search(r'<p class="vc-town">(.*?)</p>|<div class="ctown">(.*?)</div>', inner, re.S)
        name = strip_tags(next(g for g in nm.groups() if g)) if nm else slug
        town = strip_tags(next(g for g in tw.groups() if g)) if tw else ""
        rows.append((slug, name, town, 'class="verified-note"' in open(p, encoding="utf-8").read(), f))
    if len(rows) < 3:
        return ""
    head = '<th scope="col">Vineyard</th><th scope="col">Checked with the estate</th>' + "".join(f'<th scope="col">{E(l)}</th>' for _, l in COLS)
    body = "".join(f'<tr><th scope="row"><a href="/v/{s}">{E(n)}</a><br><small>{E(t)}</small></th><td>{"Yes" if v else "From its website"}</td>'
                   + "".join(f"<td>{E(pick(f, k))}</td>" if pick(f, k) else '<td class="dash">&ndash;</td>' for k, _ in COLS) + "</tr>"
                   for s, n, t, v, f in rows)
    return (f'<section class="wrap cmpsec" id="compare"><h2>Compare these {len(rows)} vineyards</h2>'
            '<p>Tours, food, rooms, dogs and the nearest station, as each estate told us or publishes it. A dash means the estate hasn\'t said.</p>'
            f'<div class="cmpwrap" tabindex="0" role="region" aria-label="Vineyards compared"><table class="cmp"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div></section>')


def true_counts(h, V):
    """The numbers quoted on a hub page, recounted from the vineyards actually on it."""
    d = re.search(r'id="hub-map-data">(.*?)</script>', h, re.S)
    if not d:
        return h
    L = [s for s in re.findall(r'"s":"([a-z0-9-]+)"', d.group(1)) if s in V]
    n, v = len(L), sum(V[s] for s in L)
    m = re.search(r'<p class="lede">.*?</p>', h, re.S)
    if m and v > 1 and n > 1:
        p = re.sub(r"\b\d+(?=(?: of them)? (?:have confirmed|checked with the estate itself))", str(v), m.group(0))
        p = re.sub(r'^(<p class="lede">)\d+(?= (?:vineyards|[A-Z][a-z]+ estates))', lambda x: x.group(1) + str(n), p)
        p = re.sub(r"(?<=visitors: )\d+(?= estates)", str(n), p)
        h = h.replace(m.group(0), p, 1)
        h = re.sub(r"\d+( vineyards in [^<]{3,60}? welcome visitors, and )\d+(?= of them)", lambda x: str(n) + x.group(1) + str(v), h)
    return h


# evergreen guides, most useful first: a vineyard page shows the first six that mention it
GUIDES = [("vineyard-stays-uk", "Vineyard stays in England and Wales"), ("vineyard-restaurants-uk", "Vineyard restaurants in the UK"),
          ("kent-vineyards-with-restaurants", "Kent vineyards with restaurants"), ("best-english-sparkling-wine", "Best English sparkling wine 2026"),
          ("english-sparkling-wine-30-or-less", "English sparkling wine for £30 or less"), ("best-english-red-wine", "Ten English reds to buy now"), ("best-english-rose-wine", "Best English rosé 2026"), ("best-english-white-wine", "Best English white wine 2026"), ("best-english-bacchus", "Best English Bacchus, with prices"), ("best-english-pinot-noir", "Best English Pinot Noir, with prices"), ("self-guided-vineyard-walks", "Walks without a tour"),
          ("child-friendly-vineyards", "Child-friendly vineyards"), ("vineyards-in-winter", "Vineyards open in winter"),
          ("dog-friendly-vineyards", "Dog-friendly vineyards"), ("vineyards-by-train", "Vineyards by train"),
          ("vineyard-wedding-venues", "Vineyard wedding venues"), ("how-much-is-a-vineyard-tour", "What a vineyard tour costs"),
          ("the-swan-chapel-down", "Lunch at The Swan, Chapel Down"), ("chalk-restaurant-wiston", "Lunch at Chalk, Wiston Estate"),
          ("the-leaping-hare-wyken", "Lunch at The Leaping Hare, Wyken"), ("llanerch-sunday-lunch", "Sunday lunch at Llanerch: menu and prices")]


def featured_in():
    """{vineyard: [(guide, label), ...]} from the links inside each guide's own text (not its map or its menus)."""
    out = {}
    for g, label in GUIDES:
        p = os.path.join(SITE, "guide", g + ".html")
        if not os.path.exists(p):
            continue
        h = open(p, encoding="utf-8").read()
        m = re.search(r"<main.*?</main>", h, re.S)
        body = re.sub(r"<!--pic-->.*?<!--/pic-->", "", m.group(0), flags=re.S) if m else ""
        for s in dict.fromkeys(re.findall(r'href="/v/([a-z0-9-]+)"', body)):
            out.setdefault(s, []).append((g, label))
    return out


def guides_block(h, L):
    h = re.sub(r"\s*<!--fg:start-->.*?<!--fg:end-->", "", h, flags=re.S)
    if not L:
        return h
    block = ('<!--fg:start--><div class="sec"><h2>In our guides</h2><ul class="near">'
             + "".join(f'<li><a href="/guide/{g}">{E(l)}</a></li>' for g, l in L[:6]) + "</ul></div><!--fg:end-->")
    m = re.search(r'<div class="sec">\s*<h2>Also (?:on|in)\b.*?</ul>\s*</div>', h, re.S) or re.search(r'<h2>At a glance</h2>.*?</dl>\s*</div>', h, re.S)
    return h[:m.end()] + "\n" + block + h[m.end():] if m else h


def run():
    changed = 0
    FG = featured_in()
    V = {a: b == "true" for a, b in re.findall(r'\{"s":"([a-z0-9-]+)","n":[^}]*?"v":(true|false)', open(os.path.join(SITE, "index.html"), encoding="utf-8").read())}
    for p in glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True):
        h0 = h = open(p, encoding="utf-8").read()
        rel = os.path.relpath(p, SITE).replace(os.sep, "/")
        h = FAQ_LD.sub("", h)
        h = re.sub(r'<div class="crail">(?:&#8614;|↦)? ?Check(?:ing)? with the estate</div>\s*', "", h)
        h = true_counts(h, V)
        if rel.startswith(("v/", "farms/")):
            h = clean_estate(h)
        if rel.startswith("guide/"):  # a dated line in a guide goes once its day has passed
            h = re.sub(r'<p data-until="(\d{4}-\d{2}-\d{2})">.*?</p>\s*', lambda m: "" if m.group(1) < TODAY else m.group(0), h, flags=re.S)
        if rel.startswith("v/") and not rel.endswith("index.html"):
            h = guides_block(h, FG.get(rel[2:-5], []))
        if rel.split("/")[0] in NOINDEX_DIRS and ROBOTS not in h and "</head>" in h:
            h = h.replace("</head>", ROBOTS + "\n</head>", 1)
        if rel.startswith("near/"):
            h = h.replace(ROBOTS + "\n", "").replace(ROBOTS, "")
        hub = ('<article class="vcard"' in h or '<a class="card"' in h) and rel.endswith("index.html") and rel.count("/") == 1 and rel.split("/")[0] not in ("regions", "farms")
        trail = rel.startswith(("trail/", "days/")) and not rel.endswith("index.html")
        if hub or trail:
            t = hub_table(h)
            if t:
                if 'id="compare"' in h:
                    h = re.sub(r'<section class="wrap cmpsec" id="compare">.*?</section>', lambda m: t, h, count=1, flags=re.S)
                else:
                    h = h.replace("</main>", t + "\n</main>", 1)
        if h != h0:
            open(p, "w", encoding="utf-8").write(h); changed += 1
    sp = os.path.join(SITE, "sitemap.xml")
    if os.path.exists(sp):
        sm0 = sm = open(sp, encoding="utf-8").read()
        sm = re.sub(r"<url>\s*<loc>[^<]*/events/[^<]*</loc>.*?</url>\s*", "", sm, flags=re.S)
        for p in sorted(glob.glob(os.path.join(SITE, "near", "*.html"))):
            slug = os.path.basename(p)[:-5]
            loc = "https://thatchandtrail.com/near/" + ("" if slug == "index" else slug)
            if "<loc>" + loc + "</loc>" not in sm:
                sm = sm.replace("</urlset>", "<url><loc>" + loc + "</loc></url>\n</urlset>")
        if sm != sm0:
            open(sp, "w", encoding="utf-8").write(sm)
    css = os.path.join(SITE, "style.css")
    c = open(css, encoding="utf-8").read()
    if "/* refine:start */" not in c:
        c += CSS
        open(css, "w", encoding="utf-8").write(c)
    print("refine: changed", changed, "pages")


CSS = """
/* refine:start */
:root{--chalk:#EFEDEA;--chalk-2:#F7F6F4;--paper:#FCFBFA;--vine:#6B2234;--vine-2:#4B1825;--line:#D9D3CD;
  --warm-olive:#6B2234;--warm-olive-dark:#4B1825;--warm-paper:#FAF9F7;--warm-cream:#F1EEEA;--warm-cream-2:#E5E0DA;--warm-line:#D9D3CD;--terracotta:#7A2E3A}
.promise{background:#F1EEEA}footer{background:#EEEAE6}.v4-home .directory{background:#F2EFEC}.v4-home .favourite-card{background:#EFE9E4}
.count,.visit{background:#F3F0EC}.plan-h{background:#F7F5F2}.editor-pick-pill{background:#F3E6EA;border-color:#D9B4BE;color:#6B2234}
.cmpsec{padding-block:clamp(28px,5vw,56px)}
.cmpsec h2{margin-bottom:8px}
.cmpwrap{overflow-x:auto;border:1px solid var(--line);background:#fff;margin-top:14px}
table.cmp{border-collapse:collapse;width:100%;min-width:900px;font-size:.93rem}
table.cmp th,table.cmp td{padding:10px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
table.cmp thead th{font-weight:700;font-size:.84rem;background:var(--chalk-2)}
table.cmp tbody th a{color:var(--vine);font-weight:700}
table.cmp td.dash{color:#A39C95}
/* refine:end */
"""

if __name__ == "__main__":
    try:
        run()
    except Exception as ex:
        print("refine failed:", repr(ex), file=sys.stderr)
    sys.exit(0)
