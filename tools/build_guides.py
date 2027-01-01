"""Search-intent guides built from the vineyard pages themselves (added 9 Dec 2026).

Each guide answers a search where a list is the right answer (people searching a vineyard's own
name click the vineyard's website, so those searches rarely bring us visitors; searches like
"dog friendly vineyards" are where a guide wins the click).

It reads every /v/*.html page, pulls the facts that page already states (and whether the estate
confirmed them), and rewrites the guide pages with today's date. Netlify runs it on every
publish (netlify.toml), so a fact confirmed by an estate today is in the guides by tonight.

Rules: facts only as the vineyard page states them, word for word. Never invent. Safe to run
repeatedly; it never fails the build (errors are printed and the old pages are kept).
"""
import collections, datetime, html, json, os, re, sys, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
BASE = "https://thatchandtrail.com"
TODAY = datetime.date.today()


def rd(p):
    return open(os.path.join(SITE, p), encoding="utf-8").read()


def wr(p, s):
    open(os.path.join(SITE, p), "w", encoding="utf-8").write(s)


GONE = {}  # generated page path -> where to send visitors if the page is removed later


def text(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def vineyards():
    out = []
    for f in sorted(os.listdir(os.path.join(SITE, "v"))):
        if not f.endswith(".html"):
            continue
        h = rd("v/" + f)
        name = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
        meta = re.search(r'<p class="lmeta">(.*?)</p>', h, re.S)
        if not name:
            continue
        lm = text(meta.group(1)) if meta else ""
        town, _, region = lm.rpartition(" · ")
        facts = {}
        for src, head, body in re.findall(
                r'<div class="estate-answer"><span>([^<]*)</span><h3>([^<]*)</h3>(.*?)</div>', h, re.S):
            facts[text(head).lower()] = (text(body), src.strip())
            # a block filed under "Dogs" (in its label or heading) is the dog policy
            if "dog" in (src + head).lower() and "dogs" not in facts:
                facts["dogs"] = (text(body), "Confirmed by the estate" if "confirmed" in src.lower() else
                                 ("Confirmed by the estate" if 'class="verified-note"' in h else "From their website"))
        # otherwise use the page's own FAQ answer about dogs
        if "dogs" not in facts:
            for m in re.finditer(r'"@type": "Question", "name": "([^"]*)", "acceptedAnswer": \{"@type": "Answer", "text": "((?:[^"\\]|\\.)*)"', h):
                if re.search(r"\bdogs?\b", m.group(1), re.I):
                    ans = json.loads('"' + m.group(2) + '"')
                    facts["dogs"] = (ans, "Confirmed by the estate" if 'class="verified-note"' in h else "From their website")
                    break
        out.append({"slug": f[:-5], "name": text(name.group(1)), "town": town or lm,
                    "region": region or "Other", "facts": facts,
                    "verified": 'class="verified-note"' in h})
    return out


NO = re.compile(r"\b(no dogs|not (?:be )?(?:allowed|permitted|welcome)|aren'?t (?:allowed|permitted)|assistance dogs only|"
                r"only assistance|assistance dogs only|except (?:registered )?assistance|cannot bring)\b", re.I)
YES = re.compile(r"\b(welcome|allowed|permitted|dog[- ]friendly|on (?:a )?leads?|well-behaved)\b", re.I)


POS = re.compile(r"\bdogs?\b[^.;]{0,50}\b(welcome|allowed|permitted)\b|\bdog[- ]friendly\b|\bdogs? on (?:a |short )?leads?\b|"
                 r"^(?:yes|always welcome|welcome|both are welcome)\b", re.I)


def dog_status(t):
    s = t.strip().replace("\u2019", "'")
    first = re.split(r"(?<=[.!?])\s+", s)[0]
    if re.match(r"no\b", first, re.I) and (re.search(r"\bdogs?\b", first, re.I) or len(first) < 5 or not POS.search(s)):
        return "no"
    if POS.search(s) and not re.search(r"\bdogs?\b[^.;]{0,15}\b(?:aren't|are not|not)\s+(?:allowed|permitted|welcome)", s[:POS.search(s).end()], re.I):
        return "yes"
    if NO.search(s) or re.search(r"\b(?:assistance|guide) dogs only\b|\bonly (?:registered )?(?:assistance|guide) dogs\b", s, re.I):
        return "no"
    return "unclear"


def shell(src_page, title, desc, url, crumb, ld):
    """Reuse an existing guide's <head>, header and footer so the new page matches the site."""
    h = rd(src_page)
    a, b = h.find("<main"), h.find("</main>")
    head, foot = h[:a], h[b:]
    t, d = html.escape(title), html.escape(desc, quote=True)
    head = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", head, count=1, flags=re.S)
    head = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{d}" name="description"/>', head)
    head = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{t}" property="og:title"/>', head)
    head = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{d}" property="og:description"/>', head)
    head = re.sub(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{url}" rel="canonical"/>', head)
    head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url}" property="og:url"/>', head)
    ldjs = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: ldjs, head, count=1, flags=re.S)
    return head, foot


def card(v, hook, tag):
    tags = ('<span class="tag verified">Verified</span>' if v["verified"] else "") + f'<span class="tag on">{tag}</span>'
    return (f'<a class="card" href="/v/{v["slug"]}">\n<div class="ctrail">{html.escape(v["region"])}</div>\n'
            f'<div class="cname">{html.escape(v["name"])}</div>\n<div class="ctown">{html.escape(v["town"])}</div>\n'
            f'<div class="tags">{tags}</div>\n<p class="chook">{html.escape(hook)}</p>\n</a>')


def dog_guide(vs):
    yes, no = [], []
    for v in vs:
        f = v["facts"].get("dogs")
        if not f:
            continue
        s = dog_status(f[0])
        (yes if s == "yes" else no if s == "no" else []).append((v, f))
    if len(yes) < 5:
        print("dog guide: too few to publish", len(yes)); return None
    confirmed = sum(1 for v, f in yes if "estate" in f[1].lower())
    regions = {}
    for v, f in yes:
        regions.setdefault(v["region"], []).append((v, f))
    order = sorted(regions, key=lambda r: (-len(regions[r]), r))
    url = f"{BASE}/guide/dog-friendly-vineyards"
    title = f"Dog-Friendly Vineyards: {len(yes)} in England & Wales"
    desc = (f"{len(yes)} vineyards that welcome dogs, region by region, with each one's own words on leads, "
            f"tours and tasting rooms. Updated {TODAY:%-d %b %Y}.")
    faqs = [("Which vineyards allow dogs?",
             f"{len(yes)} of the vineyards on Thatch & Trail say dogs are welcome, usually on leads. "
             f"The biggest groups are in {', '.join(order[:3])}."),
            ("Can dogs go on vineyard tours?",
             "It varies by estate: some welcome dogs everywhere, others only outside or in the garden bar. "
             "Each vineyard below shows its own words, so check that line before you go."),
            ("Are dogs allowed in tasting rooms?",
             "Some estates allow dogs indoors and some don't. Where an estate has told us, it's in the line under its name.")]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "description": desc,
           "dateModified": TODAY.isoformat(),
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(yes), "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "name": v["name"], "url": f"{BASE}/v/{v['slug']}"}
               for i, (v, f) in enumerate(yes)]}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    head, foot = shell("guide/vineyards-by-train.html", title, desc, url, "Dog-friendly vineyards", ld)
    body = ['<main id="main">\n<div class="wrap">',
            '<nav aria-label="Breadcrumb" class="crumb"><a href="/regions/">Vineyards</a> <i>/</i> '
            '<span aria-current="page">Dog-friendly vineyards</span></nav>',
            '<div class="hubhead">\n<p class="eyebrow">Guide · with the dog</p>',
            f'<h1>Dog-friendly vineyards in England and Wales</h1>',
            f'<p class="lede">{len(yes)} vineyards that are happy to see your dog, grouped by region. Under each one is what the '
            f'estate itself says (leads, tours, the tasting room), because "dog-friendly" means different things in different places. '
            f'{confirmed} of these were confirmed directly by the estate. Updated {TODAY:%-d %B %Y}.</p>\n</div>']
    for r in order:
        items = regions[r]
        body.append(f'<div class="stn">\n<h2><span class="mono">{html.escape(r)}</span> <i>{len(items)} '
                    f'vineyard{"s" if len(items) != 1 else ""}</i></h2>\n<div class="grid">'
                    + "".join(card(v, f[0], "Dogs") for v, f in items) + "</div>\n</div>")
    prose = ['<section class="prose">', "<h2>Before you set off</h2>",
             "<p>Most estates ask for dogs on leads among the vines, where there may be sheep, machinery or nets. "
             "Tasting rooms and restaurants vary, so read the line under each vineyard, and if a visit depends on it, "
             "ask the estate when you book.</p>"]
    if no:
        prose.append("<h2>Where dogs can't come</h2><p>These estates have told us dogs aren't allowed, or only assistance dogs:</p><ul>")
        prose += [f'<li><a href="/v/{v["slug"]}">{html.escape(v["name"])}</a> ({html.escape(v["region"])}): '
                  f'{html.escape(f[0])}</li>' for v, f in no]
        prose.append("</ul>")
    prose.append("<h2>Common questions</h2>")
    prose += [f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in faqs]
    prose.append('<p>Planning the day? See <a href="/guide/vineyards-by-train">vineyards by train</a>, '
                 '<a href="/guide/vineyards-with-restaurants">vineyards with food</a> and '
                 '<a href="/guide/vineyards-with-accommodation">vineyards with rooms</a>.</p>')
    prose.append('<p class="pfoot"><a href="/regions/">← All vineyards by region</a></p>\n</section>\n</div>\n')
    body += prose
    wr("guide/dog-friendly-vineyards.html", head + "\n".join(body) + foot)
    return "guide/dog-friendly-vineyards", len(yes)


def link_everywhere(path, label, after='<a href="/guide/vineyards-with-accommodation">Stay</a>'):
    """Add the guide to the site menu once (idempotent)."""
    link = f'<a href="/{path}">{label}</a>'
    n = 0
    for dp, _, fs in os.walk(SITE):
        for f in fs:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dp, f)
            h = open(p, encoding="utf-8").read()
            if link in h or after not in h:
                continue
            open(p, "w", encoding="utf-8").write(h.replace(after, after + link)); n += 1
    return n


def sitemap(paths):
    s = rd("sitemap.xml")
    for p in paths:
        loc = f"{BASE}/{p}"
        entry = f"<url><loc>{loc}</loc><lastmod>{TODAY.isoformat()}</lastmod><changefreq>daily</changefreq></url>"
        if f"<loc>{loc}</loc>" in s:
            s = re.sub(rf"<url><loc>{re.escape(loc)}</loc>.*?</url>", entry, s, flags=re.S)
        else:
            s = s.replace("</urlset>", entry + "</urlset>")
    # drop entries whose page no longer exists (past events), so Google never meets a 404 from the sitemap
    def alive(m):
        path = m.group(1).strip("/")
        return any(os.path.exists(os.path.join(SITE, c)) for c in
                   (path or "index.html", path + ".html", os.path.join(path, "index.html")))
    s = re.sub(r"<url><loc>" + re.escape(BASE) + r"(/[^<]*)</loc>.*?</url>",
               lambda m: m.group(0) if alive(m) else "", s, flags=re.S)
    wr("sitemap.xml", s)


# ---------------------------------------------------------------- what's on (added 9 Dec 2026)
DIARY_PAGES = ["guide/christmas-at-the-vineyard.html", "guide/vineyards-in-winter.html", "sussex/index.html"]
LI = re.compile(r'<li data-until="(\d{4}-\d{2}-\d{2})"><span class="au-when">(.*?)</span><div><a href="/(v|farms)/([^"]+)">(.*?)</a>\s*<i>(.*?)</i><p>(.*?)</p></div></li>', re.S)


def prune_diaries():
    """Drop diary lines whose date has passed, so Google never sees stale dates (the repo keeps them)."""
    n = 0
    for p in DIARY_PAGES:
        if not os.path.exists(os.path.join(SITE, p)):
            continue
        h = rd(p)
        def keep(m):
            nonlocal n
            if datetime.date.fromisoformat(m.group(1)) < TODAY:
                n += 1
                return ""
            return m.group(0)
        h2 = re.sub(r'<li data-until="(\d{4}-\d{2}-\d{2})">.*?</li>\n?', keep, h, flags=re.S)
        if h2 != h:
            wr(p, h2)
    return n


def weekend_page(items):
    """/guide/vineyard-events-this-weekend: Friday to Sunday, rebuilt every publish."""
    wd = TODAY.weekday()
    fri = TODAY + datetime.timedelta(days=(4 - wd) % 7) if wd < 4 else TODAY - datetime.timedelta(days=wd - 4)
    sun = fri + datetime.timedelta(days=2)
    on = [i for i in items if (i["start"] or TODAY) <= sun and i["until"] >= max(fri, TODAY)]
    nxt = [i for i in items if (i["start"] or i["until"]) > sun][:8]
    span = f"{fri:%-d}–{sun:%-d %B %Y}" if fri.month == sun.month else f"{fri:%-d %b}–{sun:%-d %b %Y}"
    url = f"{BASE}/guide/vineyard-events-this-weekend"
    title = f"Vineyard Events This Weekend ({fri:%-d}–{sun:%-d %b})" if fri.month == sun.month else f"Vineyard Events This Weekend ({fri:%-d %b}–{sun:%-d %b})"
    desc = (f"{len(on)} things on at vineyards this weekend, {span}: tastings, markets, tours and dinners, "
            f"with booking links. Updated {TODAY:%-d %b}.")[:158]
    def li(i):
        href = f'/events/{i["eslug"]}' if i.get("eslug") else f'/{i["kind"]}/{i["slug"]}'
        town = f' <i>{html.escape(i["town"])}</i>' if i["town"] else ""
        return (f'<li><span class="au-when">{html.escape(i["when"])}</span><div><a href="{href}">{html.escape(short_title(i))}</a>{feat(i)}, '
                f'{html.escape(i["name"])}{town}<p>{html.escape(i["text"])}</p></div></li>')
    ans = ("This weekend: " + "; ".join(f'{short_title(i)} at {i["name"]} ({i["when"]})' for i in on[:6]) + ".") if on else \
          "Nothing dated this weekend yet. Many cellar doors are still open; see the full What's on list."
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "description": desc, "dateModified": TODAY.isoformat()},
          {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": n + 1, "url": f'{BASE}/events/{i["eslug"]}'} for n, i in enumerate([x for x in on if x.get("eslug")])]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": "What's on at vineyards this weekend?", "acceptedAnswer": {"@type": "Answer", "text": ans}}]}]
    head, foot = shell("guide/christmas-at-the-vineyard.html", title, desc, url, "This weekend", ld)
    body = ['<main id="main">\n<div class="wrap">',
            '<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <a href="/guide/whats-on">What’s on</a> <i>/</i> <span aria-current="page">This weekend</span></nav>',
            f'<div class="hubhead">\n<p class="eyebrow">{html.escape(span)}</p>',
            '<h1>Vineyard events this weekend</h1>',
            f'<p class="lede">{len(on)} things on at vineyards from Friday to Sunday, {html.escape(span)}. Most need booking, so use the estate’s own link. '
            f'Updated {TODAY:%-d %B %Y}.</p>\n</div>', '<section class="prose won">',
            (('<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;margin:8px 0 18px"><thead><tr>'
              '<th style="text-align:left">When</th><th style="text-align:left">Event</th><th style="text-align:left">Vineyard</th><th style="text-align:left">Town</th></tr></thead><tbody>'
              + "".join(f'<tr><td>{html.escape(i["when"])}</td><td><a href="{("/events/" + i["eslug"]) if i.get("eslug") else "/" + i["kind"] + "/" + i["slug"]}">{html.escape(short_title(i))}</a>{feat(i)}</td>'
                        f'<td>{html.escape(i["name"])}</td><td>{html.escape(i["town"])}</td></tr>' for i in on)
              + '</tbody></table></div>') if on else '<p>Nothing dated this weekend yet.</p>'),
            (f'<h2>Coming up after this weekend</h2><ul class="au-list">{"".join(li(i) for i in nxt)}</ul>' if nxt else ""),
            '<p><a href="/guide/whats-on">Everything on at vineyards →</a></p>\n</section>\n</div>\n']
    wr("guide/vineyard-events-this-weekend.html", head + "\n".join(body) + foot)
    print("weekend page:", len(on), "events", span)
    return "guide/vineyard-events-this-weekend"


PARTNERS_LIVE = set()


def events_everywhere(items):
    """Put upcoming events on the pages they belong to: each estate page shows its own, and every
    region, trail, near-town and guide page shows events at the estates it links to. Fresh content
    on 200+ pages every publish, and internal links that help Google find each event page."""
    global PARTNERS_LIVE
    PARTNERS_LIVE = load_partners()[0]
    dated = [i for i in items if i.get("eslug")]
    by_slug = {}
    for i in dated:
        by_slug.setdefault(i["slug"], []).append(i)
    def block(evs, heading):
        lis = "".join(
            f'<li style="margin:6px 0"><b>{html.escape(i["when"])}</b> <a href="/events/{i["eslug"]}">{html.escape(short_title(i))}</a>{feat(i)}'
            f'{", " + html.escape(i["name"]) if heading != "own" else ""}</li>' for i in evs[:6])
        title = "Coming up here" if heading == "own" else "Coming up at vineyards on this page"
        return (f'<!--ev:start--><section class="wrap" aria-label="{title}" style="margin:28px auto"><h2>{title}</h2>'
                f'<ul style="padding-left:18px">{lis}</ul><p><a href="/guide/whats-on">Everything on at vineyards</a> · '
                f'<a href="/guide/vineyard-events-this-weekend">This weekend</a></p></section><!--ev:end-->')
    skip = ("events/", "guide/whats-on", "guide/vineyard-events-this-weekend", "badge/")
    n = 0
    for d, _, fs in os.walk(SITE):
        for f in fs:
            if not f.endswith(".html"):
                continue
            rel = os.path.relpath(os.path.join(d, f), SITE)
            if rel.startswith(skip) or rel in ("index.html", "404.html", "thanks.html"):
                continue
            h = open(os.path.join(d, f), encoding="utf-8").read()
            h2 = re.sub(r"<!--ev:start-->.*?<!--ev:end-->", "", h, flags=re.S)
            if "</main>" not in h2:
                continue
            if rel.startswith(("v/", "farms/")) and f != "index.html":
                evs, kind = by_slug.get(f[:-5], []), "own"
                h2 = re.sub(r"<!--fp:start-->.*?<!--fp:end-->", "", h2, flags=re.S)
                if f[:-5] in PARTNERS_LIVE:
                    h2 = re.sub(r"(</h1>)", r'\1<!--fp:start--><p style="margin:6px 0 0"><b style="padding:2px 8px;border-radius:4px;background:#efe3c4;color:#5a4410">Featured partner</b></p><!--fp:end-->', h2, count=1)
            else:
                linked = set(re.findall(r'href="/(?:v|farms)/([a-z0-9-]+)', h2))
                evs, kind = [i for i in dated if i["slug"] in linked], "page"
            if evs:
                h2 = h2.replace("</main>", block(evs, kind) + "\n</main>", 1)
            if h2 != h:
                open(os.path.join(d, f), "w", encoding="utf-8").write(h2); n += 1
    print("pages with upcoming events:", n)


def load_partners():
    """data/partners.json: paying estates (founding places) and one-off event boosts. Empty until the first sale."""
    try:
        d = json.load(open(os.path.join(HERE, "..", "data", "partners.json"), encoding="utf-8"))
    except Exception:
        return set(), set()
    live = {x["slug"] for x in d.get("partners", []) if x.get("until", "") >= TODAY.isoformat()}
    boosts = {(x["slug"], x["start"]) for x in d.get("boosts", []) if x.get("until", "") >= TODAY.isoformat()}
    return live, boosts


def feat(i):
    return ' <b style="font-size:.8em;padding:1px 6px;border-radius:4px;background:#efe3c4;color:#5a4410">Featured</b>' if i.get("featured") else ""


def embed_feed(items, meta):
    """/embed/events.json for the free What's on box other sites paste in, and the page that explains it."""
    up = [i for i in items if i.get("eslug")]
    feed = {"updated": TODAY.isoformat(), "events": [
        {"when": i["when"], "title": short_title(i), "name": i["name"], "town": i["town"],
         "region": meta.get(i["slug"], {}).get("region", ""), "url": f"{BASE}/events/{i['eslug']}"} for i in up[:80]]}
    os.makedirs(os.path.join(SITE, "embed"), exist_ok=True)
    wr("embed/events.json", json.dumps(feed, ensure_ascii=False))
    regions = sorted({e["region"] for e in feed["events"] if e["region"]})
    url = f"{BASE}/guide/whats-on-box"
    title = "Free What's On Box for B&Bs, Hotels & Holiday Lets"
    desc = "Show your guests what's on at vineyards nearby, updated every week. Free, one paste, no sign-up."
    snippet = ('<div class="tt-whats-on" data-region="West Sussex,East Sussex" data-count="5">'
               '<a href="https://thatchandtrail.com/guide/whats-on">Vineyard events from Thatch &amp; Trail</a></div>\n'
               '<script src="https://thatchandtrail.com/embed/whats-on.js" async></script>')
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "description": desc}]
    head, foot = shell("guide/christmas-at-the-vineyard.html", title, desc, url, "What's on box", ld)
    head = head.replace("</head>", '<meta name="robots" content="noindex, follow"/></head>', 1)
    body = ['<main id="main">\n<div class="wrap">',
            '<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <a href="/guide/whats-on">What’s on</a> <i>/</i> <span aria-current="page">What’s on box</span></nav>',
            '<div class="hubhead">\n<h1>A free what’s-on box for your guests</h1>',
            '<p class="lede">If you run a B&amp;B, hotel, holiday cottage, campsite or a local tourism site, you can show your guests what’s on at vineyards nearby: '
            'tastings, tours, markets and dinners, with dates and booking links. It updates itself every week, and it’s completely free, there’s nothing to pay.</p>\n</div>',
            '<section class="prose">',
            '<h2>How it looks</h2>',
            '<div class="tt-whats-on" data-count="5"><a href="https://thatchandtrail.com/guide/whats-on">Vineyard events from Thatch &amp; Trail</a></div>',
            '<script src="/embed/whats-on.js" async></script>',
            '<h2>Add it to your website</h2><p>Copy this into your page where you want the box (on most website builders, use an “Embed” or “Custom HTML” block):</p>',
            f'<pre style="white-space:pre-wrap;word-break:break-all;background:#f3f4f0;padding:12px;border-radius:6px;font-size:13px">{html.escape(snippet)}</pre>',
            '<p>Change <code>data-region</code> to the counties near you, separated by commas, or remove it to show everywhere. '
            '<code>data-count</code> is how many events to show.</p>',
            f'<p>Counties with events right now: {html.escape(", ".join(regions))}.</p>',
            '<p>Stuck, or want it set up for you? Email <a href="mailto:rory@thatchandtrail.com">rory@thatchandtrail.com</a> and I’ll send you the exact code for your site.</p>',
            '</section>\n</div>\n']
    wr("guide/whats-on-box.html", head + "\n".join(body) + foot)
    print("embed feed:", len(feed["events"]), "events")
    sm = rd("sitemap.xml")
    wr("sitemap.xml", re.sub(r"<url><loc>" + re.escape(url) + r"</loc>.*?</url>", "", sm, flags=re.S))
    return None


MONTH_NAMES = "January February March April May June July August September October November December".split()
VERIFIED_RE = re.compile(r'(?:Estate-verified|Checked with the (?:farm|estate)|From their website|[Cc]hecked)[^<]{0,25}?((?:' + "|".join(MONTH_NAMES) + r') 20\d\d)')


def page_date(h):
    ds = [datetime.date(int(x.split()[1]), MONTH_NAMES.index(x.split()[0]) + 1, 1) for x in VERIFIED_RE.findall(h)]
    return max(ds) if ds else None


def stamp_pages():
    """Every estate and farm page gets: a WebPage block with dateModified (the month the details were checked),
    the estate's own website as url (not sameAs), and a link to the one Thatch & Trail Organization.
    Sitemap lastmod for these pages follows the same real date instead of the bulk-rebuild date."""
    sm = rd("sitemap.xml")
    n = 0
    for folder in ("v", "farms"):
        for f in os.listdir(os.path.join(SITE, folder)):
            if not f.endswith(".html") or f == "index.html":
                continue
            rel = f"{folder}/{f}"
            h = rd(rel)
            d = page_date(h)
            url = f"{BASE}/{folder}/{f[:-5]}"
            h2 = re.sub(r'<script type="application/ld\+json" data-tt="page">.*?</script>', "", h, flags=re.S)
            h2 = re.sub(r'"sameAs": \["(https?://[^"]+)"\]', r'"url": "\1"', h2)
            if d:
                blk = {"@context": "https://schema.org", "@type": "WebPage", "url": url, "dateModified": d.isoformat(),
                       "isPartOf": {"@id": f"{BASE}/#website"}, "publisher": {"@id": f"{BASE}/#org"}}
                h2 = h2.replace("</head>", '<script type="application/ld+json" data-tt="page">' + json.dumps(blk) + "</script></head>", 1)
                cur = re.search(r"<url><loc>" + re.escape(url) + r"</loc><lastmod>([^<]+)</lastmod>", sm)
                if cur and (cur.group(1) == "2026-12-01" or cur.group(1) < d.isoformat()):
                    sm = sm.replace(cur.group(0), cur.group(0).replace(cur.group(1), d.isoformat()))
            if h2 != h:
                wr(rel, h2); n += 1
    wr("sitemap.xml", sm)
    # the homepage's Organization becomes the one entity every page points at
    h = rd("index.html")
    def org(m):
        try:
            data = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        items = data if isinstance(data, list) else [data]
        for it in items:
            if it.get("@type") == "Organization":
                it["@id"] = f"{BASE}/#org"
                it.setdefault("foundingDate", "2026")
                it["founder"] = {"@type": "Person", "name": "Rory", "jobTitle": "Editor"}
                it["description"] = "Independent UK guide to visiting vineyards, farm shops and pick-your-own farms, with details checked with each estate."
            if it.get("@type") == "WebSite":
                it["@id"] = f"{BASE}/#website"
                it["publisher"] = {"@id": f"{BASE}/#org"}
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
    h2 = re.sub(r'<script type="application/ld\+json">(.*?)</script>', org, h, flags=re.S)
    if h2 != h:
        wr("index.html", h2)
    print("pages stamped:", n)


def dog_county_pages(vs):
    """One dog-friendly page per county with 4 or more, plus Sussex as a whole."""
    yes = []
    for v in vs:
        f = v["facts"].get("dogs")
        if f and dog_status(f[0]) == "yes":
            yes.append((v, f))
    groups = {}
    for v, f in yes:
        groups.setdefault(v["region"], []).append((v, f))
        if v["region"] in ("East Sussex", "West Sussex"):
            groups.setdefault("Sussex", []).append((v, f))
    made = []
    for county, items in sorted(groups.items()):
        if len(items) < 4:
            continue
        slug = "dog-friendly-vineyards-" + re.sub(r"[^a-z0-9]+", "-", county.lower()).strip("-")
        url = f"{BASE}/guide/{slug}"
        confirmed = sum(1 for v, f in items if "estate" in f[1].lower())
        title = f"Dog-Friendly Vineyards in {county}: {len(items)} to Visit"
        desc = f"{len(items)} vineyards in {county} that welcome dogs, with each estate's own words on leads, tours and tasting rooms. Updated {TODAY:%-d %b %Y}."[:158]
        ans = f"{len(items)} vineyards in {county} say dogs are welcome: " + ", ".join(v["name"] for v, f in items[:8]) + ("." if len(items) <= 8 else ", and more below.")
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "description": desc,
               "dateModified": TODAY.isoformat(), "publisher": {"@id": f"{BASE}/#org"},
               "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "name": v["name"], "url": f"{BASE}/v/{v['slug']}"} for i, (v, f) in enumerate(items)]}},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": f"Which vineyards in {county} allow dogs?", "acceptedAnswer": {"@type": "Answer", "text": ans}}]}]
        head, foot = shell("guide/vineyards-by-train.html", title, desc, url, f"Dog-friendly vineyards in {county}", ld)
        rows = "".join(f'<tr><td><a href="/v/{v["slug"]}">{html.escape(v["name"])}</a></td><td>{html.escape(v["town"])}</td>'
                       f'<td>{html.escape(f[0])}</td><td>{"Confirmed by the estate" if "estate" in f[1].lower() else "From their website"}</td></tr>'
                       for v, f in items)
        body = ['<main id="main">\n<div class="wrap">',
                '<nav aria-label="Breadcrumb" class="crumb"><a href="/regions/">Vineyards</a> <i>/</i> <a href="/guide/dog-friendly-vineyards">Dog-friendly vineyards</a> '
                f'<i>/</i> <span aria-current="page">{html.escape(county)}</span></nav>',
                f'<div class="hubhead">\n<h1>Dog-friendly vineyards in {html.escape(county)}</h1>',
                f'<p class="lede">{html.escape(ans)} {confirmed} of the {len(items)} told us directly; the rest is from their own websites. '
                f'Updated {TODAY:%-d %B %Y}.</p>\n</div>',
                '<section class="prose"><div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%">'
                '<thead><tr><th style="text-align:left">Vineyard</th><th style="text-align:left">Town</th><th style="text-align:left">What they say about dogs</th><th style="text-align:left">Source</th></tr></thead>'
                f'<tbody>{rows}</tbody></table></div>',
                '<p>Most estates ask for dogs on leads among the vines. Tasting rooms and restaurants vary, so check the line above, and ask when you book if it matters.</p>',
                '<p><a href="/guide/dog-friendly-vineyards">← Dog-friendly vineyards everywhere</a> · <a href="/guide/vineyard-events-this-weekend">What’s on this weekend</a></p>',
                '</section>\n</div>\n']
        wr(f"guide/{slug}.html", head.replace("<table", "<table") + "\n".join(body) + foot)
        made.append((f"guide/{slug}", county, len(items)))
    # link them from the main dog guide
    if made and os.path.exists(os.path.join(SITE, "guide/dog-friendly-vineyards.html")):
        h = rd("guide/dog-friendly-vineyards.html")
        h = re.sub(r"<!--dogc:start-->.*?<!--dogc:end-->", "", h, flags=re.S)
        links = " · ".join(f'<a href="/{p}">{html.escape(c)} ({n})</a>' for p, c, n in made)
        h = h.replace("</div>\n<div class=\"stn\">", f'<p><!--dogc:start-->By county: {links}<!--dogc:end--></p>\n</div>\n<div class="stn">', 1) \
            if "<!--dogc" not in h and '</div>\n<div class="stn">' in h else h
        wr("guide/dog-friendly-vineyards.html", h)
    print("dog county pages:", len(made))
    return [p for p, c, n in made]


def about_page(vs):
    farms = len([f for f in os.listdir(os.path.join(SITE, "farms")) if f.endswith(".html") and f != "index.html"])
    events = len([f for f in os.listdir(os.path.join(SITE, "events")) if f.endswith(".html")])
    verified = sum(1 for v in vs if v["verified"])
    regions = len({v["region"] for v in vs})
    url = f"{BASE}/about"
    title = "About Thatch & Trail: How the Guide Is Checked"
    desc = (f"Who runs Thatch & Trail, how {len(vs)} vineyards and {farms} farms are checked with each estate, "
            "and how often it's updated.")[:158]
    ld = [{"@context": "https://schema.org", "@type": "AboutPage", "name": title, "url": url, "description": desc,
           "dateModified": TODAY.isoformat(), "about": {"@id": f"{BASE}/#org"}}]
    head, foot = shell("verified.html", title, desc, url, "About", ld)
    foot = re.sub(r"<script>\(function\(\)\{\s*var D=.*?</script>", "", foot, flags=re.S)  # the badge maker belongs to verified.html only
    body = f"""<main id="main">
<div class="wrap">
<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <span aria-current="page">About</span></nav>
<div class="hubhead"><h1>About Thatch &amp; Trail</h1>
<p class="lede">Thatch &amp; Trail is an independent guide to visiting vineyards, farm shops and pick-your-own farms in England, Wales and the Channel Islands. It covers {len(vs)} vineyards and wineries open to visitors across {regions} counties, {verified} of them checked directly with the estate, plus {farms} farm shops and pick-your-own farms and {events} upcoming events. Updated {TODAY:%-d %B %Y}.</p></div>
<section class="prose">
<h2>Who runs it</h2>
<p>Thatch &amp; Trail is edited by Rory, who started it in 2026 because finding out which vineyards you can actually visit, and when, meant checking dozens of separate websites. You can reach him at <a href="mailto:rory@thatchandtrail.com">rory@thatchandtrail.com</a>.</p>
<h2>How each listing is checked</h2>
<p>Every listing starts from the estate's or farm's own website. We then email the estate and ask them to confirm or correct their opening days, tours and tastings, food, places to stay, dogs and children, and how to get there without a car. When they reply, the page is marked <a href="/verified">Estate-verified</a> with the month it was checked. Anything they haven't confirmed is labelled "From their website". We never guess opening hours or dog policies.</p>
<h2>How often it's updated</h2>
<p>The <a href="/guide/whats-on">What's on</a> guide and the <a href="/guide/vineyard-events-this-weekend">This weekend</a> page are rebuilt every day from estates' own event pages and what they tell us, and past dates drop off automatically. Estate pages are updated whenever an estate sends a change, and every verified estate is asked to re-check its details at the start of each season.</p>
<p>The figures behind the guide, by county, are on <a href="/guide/english-vineyards-in-numbers">English vineyards in numbers</a>, free to quote with a link.</p>
<h2>Independence</h2>
<p>Being listed is free. Nobody can pay to change what a page says, and we don't take payment for reviews. If we ever show a paid placement, it is clearly labelled Featured.</p>
<h2>Corrections</h2>
<p>If you run a vineyard or farm and something is wrong, email us and it's fixed within a few days. If you'd like a photo on your page, send one with how you'd like it credited.</p>
<p class="pfoot"><a href="/regions/">← All vineyards by region</a></p>
</section>
</div>
"""
    wr("about.html", head + body + foot)
    return "about"


def refresh_llms(extra):
    """llms.txt: today's date, a live-pages section, Optional moved to the end."""
    t = rd("llms.txt")
    t = re.sub(r"Last updated [A-Za-z]+ 20\d\d\.", f"Last updated {TODAY:%-d %B %Y}.", t)
    t = re.sub(r"\n## Live and seasonal\n.*?(?=\n## )", "", t, flags=re.S)
    live = ["", "## Live and seasonal",
            f"- [What's on at vineyards](https://thatchandtrail.com/guide/whats-on): every upcoming tasting, tour, market and dinner, soonest first, rebuilt daily",
            f"- [Vineyard events this weekend](https://thatchandtrail.com/guide/vineyard-events-this-weekend): Friday to Sunday, rebuilt every publish",
            "- [Dog-friendly vineyards](https://thatchandtrail.com/guide/dog-friendly-vineyards): each estate's own words on dogs"]
    live += [f"- [{c if p.startswith('guide/english') or 'wedding' in p else 'Dog-friendly vineyards in ' + c}](https://thatchandtrail.com/{p})" for p, c in extra]
    live += ["- [Vineyards by train](https://thatchandtrail.com/guide/vineyards-by-train)",
             "- [Vineyard tours](https://thatchandtrail.com/guide/vineyard-tours)",
             "- [Farm shops and pick-your-own](https://thatchandtrail.com/farms/)",
             "- [About and how listings are checked](https://thatchandtrail.com/about)"]
    i = t.find("\n## ", t.find("\n## ") + 1) if "\n## " in t else len(t)
    first = t.find("\n## ")
    t = t[:first] + "\n".join(live) + "\n" + t[first:]
    m = re.search(r"\n## Optional\n.*?(?=\n## |\Z)", t, flags=re.S)
    if m and not t.rstrip().endswith(m.group(0).rstrip()):
        t = t.replace(m.group(0), "") .rstrip() + "\n" + m.group(0).rstrip() + "\n"
    wr("llms.txt", t)


def station_pages():
    """One page per railway station serving 2+ vineyards, built from the by-train guide's station groups."""
    h = rd("guide/vineyards-by-train.html")
    made = []
    for m in re.finditer(r'<div class="stn">\s*<h2><span class="mono">([^<]+)</span>.*?</h2>\s*<div class="grid">(.*?)</div>\s*</div>', h, re.S):
        station = text(m.group(1))
        cards = re.findall(r'<a class="card"[^>]*href="/v/([a-z0-9-]+)">.*?<div class="cname">(.*?)</div>\s*<div class="ctown">(.*?)</div>.*?<div class="crail">(.*?)</div>\s*<p class="chook">(.*?)</p>', m.group(2), re.S)
        slug = "vineyards-near-" + re.sub(r"[^a-z0-9]+", "-", station.lower()).strip("-") + "-station"
        if len(cards) < 5:  # fewer than 5 is too thin for its own page; the by-train guide covers it
            if os.path.exists(os.path.join(SITE, "guide", slug + ".html")):
                GONE[f"guide/{slug}"] = "/guide/vineyards-by-train"
                os.remove(os.path.join(SITE, "guide", slug + ".html"))
            continue
        url = f"{BASE}/guide/{slug}"
        names = [text(c[1]) for c in cards]
        ans = (f"{len(cards)} vineyards can be reached from {station} station: " + ", ".join(names[:6])
               + (", and more." if len(names) > 6 else ".") + " Each row below gives the transfer from the platform.")
        title = f"{station} Station to the Vineyards: {len(cards)} by Taxi or Foot"
        desc = f"{len(cards)} vineyards you can visit from {station} station, with the taxi or walk from the platform and what each estate offers."[:158]
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "description": desc,
               "dateModified": TODAY.isoformat(), "publisher": {"@id": f"{BASE}/#org"},
               "mainEntity": {"@type": "ItemList", "numberOfItems": len(cards), "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "name": text(c[1]), "url": f"{BASE}/v/{c[0]}"} for i, c in enumerate(cards)]}},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": f"Which vineyards can I visit from {station} station?", "acceptedAnswer": {"@type": "Answer", "text": ans}}]}]
        head, foot = shell("guide/vineyards-by-train.html", title, desc, url, f"Vineyards near {station}", ld)
        rows = "".join(f'<tr><td><a href="/v/{c[0]}">{c[1]}</a></td><td>{c[2]}</td><td>{c[3].replace("&#8614;", "").strip()}</td><td>{c[4]}</td></tr>' for c in cards)
        body = ['<main id="main">\n<div class="wrap">',
                '<nav aria-label="Breadcrumb" class="crumb"><a href="/regions/">Vineyards</a> <i>/</i> <a href="/guide/vineyards-by-train">Vineyards by train</a> '
                f'<i>/</i> <span aria-current="page">{html.escape(station)}</span></nav>',
                f'<div class="hubhead">\n<h1>From {html.escape(station)} station to the vineyards</h1>',
                f'<p class="lede">{html.escape(ans)} Updated {TODAY:%-d %B %Y}.</p>\n</div>',
                '<section class="prose"><div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%">'
                '<thead><tr><th style="text-align:left">Vineyard</th><th style="text-align:left">Town</th><th style="text-align:left">From the station</th><th style="text-align:left">What to know</th></tr></thead>'
                f'<tbody>{rows}</tbody></table></div>',
                '<p>Taxis at small stations can be scarce at weekends, so book the transfer when you book the tour. Most estates will tell you the local firm they use.</p>',
                '<p><a href="/guide/vineyards-by-train">← All vineyards by train</a> · <a href="/guide/vineyard-events-this-weekend">What’s on this weekend</a></p>',
                '</section>\n</div>\n']
        wr(f"guide/{slug}.html", head + "\n".join(body) + foot)
        GONE[f"guide/{slug}"] = "/guide/vineyards-by-train"
        made.append(f"guide/{slug}")
    print("station pages:", len(made))
    return made


SEASONS = [("valentines-day-at-vineyards", "Valentine's Day at vineyards", r"valentin"),
           ("mothers-day-at-vineyards", "Mother's Day at vineyards", r"mother'?s day|mothering sunday"),
           ("easter-at-vineyards", "Easter at vineyards", r"\beaster\b"),
           ("new-year-at-vineyards", "New Year at vineyards", r"new year"),
           ("wassails-at-vineyards", "Wassails at vineyards", r"wassail"),
           ("burns-night-at-vineyards", "Burns Night at vineyards", r"burns night"),
           ("lambing-days-at-farms", "Lambing days at farms", r"lambing")]


def event_detail(i):
    """What's included, under the event's name on the seasonal and county calendars (the part of our line after its title)."""
    t, s = i["text"].replace(" (from their website)", "").strip(), short_title(i)
    rest = t if s.endswith("…") else t[len(s):].lstrip(" .:;!?") if t.startswith(s) else t
    return f'<br><small>{html.escape(rest[:1].upper() + rest[1:], quote=False)}</small>' if len(rest) > 12 else ""


def easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e, f = b // 4, b % 4, (b + 8) // 25
    h = (19 * a + b - d - (b - f + 1) // 3 + 15) % 30
    k = (32 + 2 * e + 2 * (c // 4) - h - c % 4) % 7
    m = (a + 11 * h + 22 * k) // 451
    return datetime.date(y, (h + k - 7 * m + 114) // 31, (h + k - 7 * m + 114) % 31 + 1)


def season_note(slug):
    """The date to know this year, and where to look next."""
    day = lambda d: f"{d:%A} {d.day} {d:%B %Y}"
    y = TODAY.year
    nxt = lambda f: f(y) if f(y) >= TODAY else f(y + 1)
    W = datetime.timedelta
    N = {"valentines-day-at-vineyards": lambda: f"Valentine’s Day is on {day(nxt(lambda y: datetime.date(y, 2, 14)))}. Vineyard dining rooms are small, so book the dinner before the babysitter. If it’s sold out, a <a href=\"/guide/how-much-is-a-vineyard-tour\">tour for two</a> or a <a href=\"/guide/vineyard-stays-uk\">night at a vineyard</a> makes a good present.",
         "mothers-day-at-vineyards": lambda: f"Mothering Sunday is on {day(nxt(lambda y: easter(y) - W(21)))}. Lunch and afternoon tea go first. If you can’t get a table, look at <a href=\"/guide/vineyards-with-restaurants\">vineyards with restaurants</a> for the Saturday.",
         "easter-at-vineyards": lambda: f"Easter Sunday is on {day(nxt(easter))}. Plenty of vineyards open for the year around then, so a weekend that was quiet in February gets busy. Bringing children? See <a href=\"/guide/child-friendly-vineyards\">where they’re welcome</a>.",
         "burns-night-at-vineyards": lambda: f"Burns Night is on {day(nxt(lambda y: datetime.date(y, 1, 25)))}. Vineyards tend to hold the supper on the weekend nearest to it. More on <a href=\"/guide/vineyards-in-winter\">which vineyards are open in January</a>.",
         "lambing-days-at-farms": lambda: "Wear wellies, and wash your hands with soap after touching the animals. Pregnant women should stay away from lambing ewes, newborn lambs and their bedding, because of infections that can harm an unborn baby. That’s <a href=\"https://www.gov.uk/guidance/pregnancy-advice-on-contact-with-animals-that-are-giving-birth\" rel=\"noopener\">NHS and government advice</a>. More <a href=\"/farms/\">farm shops and pick-your-own</a>."}
    return f"<p>{N[slug]()}</p>" if slug in N else ""


def season_and_county_pages(items, meta):
    """Pages that appear on their own once there's enough to say: a seasonal page when 3+ upcoming events match,
    and a 'what's on at vineyards in <county>' page when a county has 3+ upcoming events."""
    dated = [i for i in items if i.get("eslug")]
    made = []
    def page(slug, h1, evs, intro):
        url = f"{BASE}/guide/{slug}"
        title = f"{h1}: {len(evs)} Events"
        desc = f"{intro} Dates, what's included and booking links, updated {TODAY:%-d %b %Y}."[:158]
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "url": url, "description": desc,
               "dateModified": TODAY.isoformat(), "publisher": {"@id": f"{BASE}/#org"},
               "mainEntity": {"@type": "ItemList", "numberOfItems": len(evs), "itemListElement": [
                   {"@type": "ListItem", "position": n + 1, "url": f"{BASE}/events/{i['eslug']}"} for n, i in enumerate(evs)]}}]
        head, foot = shell("guide/christmas-at-the-vineyard.html", title, desc, url, h1, ld)
        rows = "".join(f'<tr><td>{html.escape(i["when"])}</td><td><a href="/events/{i["eslug"]}">{html.escape(short_title(i))}</a>{feat(i)}{event_detail(i)}</td>'
                       f'<td><a href="/{i["kind"]}/{i["slug"]}">{html.escape(i["name"])}</a></td><td>{html.escape(i["town"])}</td></tr>' for i in evs)
        body = ['<main id="main">\n<div class="wrap">',
                f'<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <a href="/guide/whats-on">What’s on</a> <i>/</i> <span aria-current="page">{html.escape(h1)}</span></nav>',
                f'<div class="hubhead">\n<h1>{html.escape(h1, quote=False)}</h1>\n<p class="lede">{html.escape(intro, quote=False)} Updated {TODAY:%-d %B %Y}.</p>\n</div>',
                '<section class="prose">' + season_note(slug) + '<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%"><thead><tr>'
                '<th style="text-align:left">When</th><th style="text-align:left">Event</th><th style="text-align:left">Where</th><th style="text-align:left">Town</th></tr></thead>'
                f'<tbody>{rows}</tbody></table></div>',
                '<p>Most events need booking, and popular dates sell out, so book through the estate’s own link on each event page.</p>',
                '<p><a href="/guide/whats-on">← Everything on at vineyards</a></p></section>\n</div>\n']
        wr(f"guide/{slug}.html", head + "\n".join(body) + foot)
        GONE[f"guide/{slug}"] = "/guide/whats-on"
        made.append(f"guide/{slug}")
    for slug, h1, rx in SEASONS:
        evs = [i for i in dated if re.search(rx, (i["text"] + " " + short_title(i)).lower())]
        if len(evs) >= 3:
            page(slug, h1, evs, f"{len(evs)} {h1.split(' at ')[0]} events at vineyards and farms in England and Wales, soonest first.")
        elif os.path.exists(os.path.join(SITE, "guide", slug + ".html")):
            GONE[f"guide/{slug}"] = "/guide/whats-on"
            os.remove(os.path.join(SITE, "guide", slug + ".html"))
    counties = {}
    for i in dated:
        r = meta.get(i["slug"], {}).get("region", "")
        if r:
            counties.setdefault(r, []).append(i)
    for county, evs in counties.items():
        slug = "whats-on-at-vineyards-" + re.sub(r"[^a-z0-9]+", "-", county.lower()).strip("-")
        if len(evs) >= 5:
            page(slug, f"What's on at vineyards in {county}", evs, f"{len(evs)} upcoming tastings, tours, markets and dinners at vineyards in {county}, soonest first.")
        elif os.path.exists(os.path.join(SITE, "guide", slug + ".html")):
            GONE[f"guide/{slug}"] = "/guide/whats-on"
            os.remove(os.path.join(SITE, "guide", slug + ".html"))
    if made:
        h = rd("guide/whats-on.html")
        h = re.sub(r"<!--sea:start-->.*?<!--sea:end-->", "", h, flags=re.S)
        links = " · ".join(f'<a href="/{p}">{html.escape(p.split("/")[1].replace("-", " ").replace("whats on at vineyards ", "").capitalize())}</a>' for p in made)
        h = h.replace("</h1>", f'</h1><!--sea:start--><p style="font-size:.95em">By county and season: {links}</p><!--sea:end-->', 1)
        wr("guide/whats-on.html", h)
    print("season and county pages:", len(made))
    return made


def newsletter_draft(items):
    """data/newsletter-draft.md: this week's 'What's on at vineyards' email, ready to paste into the newsletter tool.
    Not published on the site. Sending waits until Rory has paid the ICO fee and set up the newsletter account."""
    dated = [i for i in items if i.get("eslug")]
    wd = TODAY.weekday()
    fri = TODAY + datetime.timedelta(days=(4 - wd) % 7) if wd < 4 else TODAY - datetime.timedelta(days=wd - 4)
    sun = fri + datetime.timedelta(days=2)
    weekend = [i for i in dated if (i["start"] or TODAY) <= sun and i["until"] >= max(fri, TODAY)]
    later = [i for i in dated if (i["start"] or i["until"]) > sun][:6]
    feat_ = [i for i in dated if i.get("featured")]
    line = lambda i: f'- **{i["when"]}**: [{short_title(i)}]({BASE}/events/{i["eslug"]}), {i["name"]}{" (" + i["town"] + ")" if i["town"] else ""}'
    out = [f"Subject: What's on at vineyards this weekend ({fri:%-d}–{sun:%-d %b})", "",
           "Hello! Here's what's on at vineyards and farms this weekend, and a few things worth booking now.", ""]
    if feat_:
        out += ["## Featured", *[line(i) + " *(Featured)*" for i in feat_[:2]], ""]
    out += ["## This weekend", *([line(i) for i in weekend[:8]] or ["- Quiet weekend: most cellar doors are still open, see the full list."]), ""]
    if later:
        out += ["## Worth booking now", *[line(i) for i in later], ""]
    out += [f"Everything on at vineyards: {BASE}/guide/whats-on", "",
            "Thatch & Trail is an independent guide; every estate's details are checked with the estate itself.",
            "You're getting this because you signed up at thatchandtrail.com. Unsubscribe any time with the link below."]
    open(os.path.join(HERE, "..", "data", "newsletter-draft.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")


def home_guides():
    """Homepage block linking every guide family with plain, searchable anchor text, so Google finds and weighs the new pages."""
    g = sorted(f[:-5] for f in os.listdir(os.path.join(SITE, "guide")) if f.endswith(".html"))
    def nice(slug):
        return slug.replace("-", " ").replace("whats on", "what's on").replace("vineyards near ", "").replace(" station", " station").capitalize()
    groups = [
        ("Live", [("guide/whats-on", "What's on at vineyards"), ("guide/vineyard-events-this-weekend", "Vineyard events this weekend")]
         + [(f"guide/{x}", "What's on at vineyards in " + x[len("whats-on-at-vineyards-"):].replace("-", " ").title()) for x in g if x.startswith("whats-on-at-vineyards-")]
         + [(f"guide/{x}", nice(x)) for x in g if x.endswith("-at-vineyards") or x.endswith("-at-farms")]),
        ("Dogs", [("guide/dog-friendly-vineyards", "Dog-friendly vineyards")]
         + [(f"guide/{x}", "Dog-friendly vineyards in " + x.split("dog-friendly-vineyards-")[1].replace("-", " ").title()) for x in g if x.startswith("dog-friendly-vineyards-")]),
        ("By train", [("guide/vineyards-by-train", "Vineyards by train")]
         + [(f"guide/{x}", "Vineyards near " + x[len("vineyards-near-"):-len("-station")].replace("-", " ").title() + " station") for x in g if x.startswith("vineyards-near-") and x.endswith("-station")]),
        ("English wine", [("guide/english-sparkling-wine-30-or-less", "English fizz for £30 or less"), ("guide/best-english-sparkling-wine", "Best English sparkling wine 2026"), ("guide/best-english-white-wine", "Best English white wine 2026"), ("guide/best-english-rose-wine", "Best English rosé 2026"), ("guide/best-english-red-wine", "Best English red wine 2026"), ("guide/best-english-bacchus", "Best English Bacchus"), ("guide/best-english-pinot-noir", "Best English Pinot Noir")]),
        ("Plan a visit", [("guide/", "All vineyard guides"), ("guide/how-much-is-a-vineyard-tour", "What a vineyard tour costs"), ("guide/vineyards-in-winter", "Vineyards open in winter"), ("guide/self-guided-vineyard-walks", "Vineyard walks"),
                          ("guide/child-friendly-vineyards", "Child-friendly vineyards"), ("guide/vineyard-restaurants-uk", "Vineyard restaurants in the UK"), ("guide/kent-vineyards-with-restaurants", "Kent vineyards with restaurants"), ("guide/the-swan-chapel-down", "The Swan at Chapel Down"), ("guide/chalk-restaurant-wiston", "Chalk at Wiston Estate"), ("guide/the-leaping-hare-wyken", "The Leaping Hare at Wyken"), ("guide/llanerch-sunday-lunch", "Sunday lunch at Llanerch, Wales"), ("guide/vineyard-stays-uk", "Vineyard stays in England and Wales"),
                          ("guide/vineyard-tours", "Vineyard tours"), ("guide/vineyard-wedding-venues", "Vineyard wedding venues"), ("guide/english-vineyards-in-numbers", "English vineyards in numbers"), ("guide/vineyards-with-restaurants", "Sussex vineyards with restaurants"),
                          ("guide/vineyards-with-accommodation", "Sussex vineyard stays"), ("trail/horsham-arun-valley", "Horsham vineyards"), ("trail/rother-wine-triangle", "Rother Wine Triangle"),
                          ("trail/haywards-heath-ditchling", "Vineyards near Haywards Heath"), ("farms/", "Farm shops and pick-your-own")]),
    ]
    rows = "".join(f'<p style="margin:6px 0"><b>{t}:</b> ' + " · ".join(f'<a href="/{u}">{html.escape(a)}</a>' for u, a in links) + "</p>" for t, links in groups if links)
    block = f'<!--hg:start--><section class="wrap" aria-label="Popular guides" style="margin:28px auto"><h2>Popular guides</h2>{rows}</section><!--hg:end-->'
    h = rd("index.html")
    h = re.sub(r"<!--hg:start-->.*?<!--hg:end-->", "", h, flags=re.S)
    h = h.replace("</main>", block + "\n</main>", 1)
    wr("index.html", h)


def whats_on(vs):
    meta = {v["slug"]: v for v in vs}
    items, seen = [], set()
    for p in DIARY_PAGES:
        if not os.path.exists(os.path.join(SITE, p)):
            continue
        for m in LI.finditer(rd(p)):
            until = datetime.date.fromisoformat(m.group(1))
            key = (m.group(4).split("-vineyard")[0], text(m.group(2)))
            if until < TODAY or key in seen:
                continue
            seen.add(key)
            items.append({"until": until, "start": None, "when": text(m.group(2)), "kind": m.group(3), "slug": m.group(4),
                          "name": text(m.group(5)), "town": text(m.group(6)), "text": text(m.group(7)), "src": "", "url": ""})
    try:
        ev = json.load(open(os.path.join(HERE, "..", "data", "events.json"), encoding="utf-8"))["events"]
    except Exception:
        ev = []
    for e in ev:
        until = datetime.date.fromisoformat(e["end"])
        if until < TODAY:
            continue
        v = meta.get(e["slug"], {})
        key = (e["slug"].split("-vineyard")[0], e["when"])
        if key in seen:
            continue
        seen.add(key)
        kind = "v"
        if not v and os.path.exists(os.path.join(SITE, "farms", e["slug"] + ".html")):  # an event at a farm: link to /farms/<slug>
            fh = open(os.path.join(SITE, "farms", e["slug"] + ".html"), encoding="utf-8").read()
            fn = re.search(r"<h1[^>]*>(.*?)</h1>", fh, re.S)
            ft = re.search(r'"addressLocality": "([^"]+)"', fh)
            v = {"name": html.unescape(re.sub(r"<[^>]+>", "", fn.group(1))).strip() if fn else e["slug"].replace("-", " ").title(), "town": ft.group(1) if ft else ""}
            kind = "farms"
        items.append({"until": until, "start": datetime.date.fromisoformat(e["start"]), "when": e["when"], "kind": kind,
                      "slug": e["slug"], "name": v.get("name", e["slug"].replace("-", " ").title()), "town": v.get("town", ""),
                      "text": e["text"] + (" (from their website)" if e.get("src") == "website" else ""), "src": e.get("src"), "url": e.get("url", "")})
    if len(items) < 4:
        print("whats-on: too few events", len(items)); return None
    for i in items:  # a run of dates that began before today: say how long it's on instead
        m = re.match(r"(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) (\d{1,2}) (\w{3})", i["when"])
        if i["start"] is None and m:
            try:
                d0 = datetime.datetime.strptime(f"{m.group(1)} {m.group(2)} {TODAY.year}", "%d %b %Y").date()
            except ValueError:
                continue
            if d0 < TODAY:
                i["when"] = f"Until {i['until']:%a %-d %b}"
    live, boosts = load_partners()
    for i in items:
        st = i["start"].isoformat() if i["start"] else ""
        i["featured"] = i["slug"] in live or (i["slug"], st) in boosts
    def sortkey(it):
        return (not it.get("featured"), it["start"] or it["until"], it["name"])
    items.sort(key=sortkey)
    pages = event_pages(items, meta)
    pages.append(weekend_page(items))
    events_everywhere(items)
    embed_feed(items, meta)
    pages += season_and_county_pages(items, meta)
    newsletter_draft(items)
    week_end = TODAY + datetime.timedelta(days=7)
    soon = [i for i in items if (i["start"] or i["until"]) <= week_end]
    later = [i for i in items if i not in soon]
    month = f"{TODAY:%B %Y}"
    url = f"{BASE}/guide/whats-on"
    title = f"Vineyard Events & What's On: {month}"
    desc = (f"{len(items)} things on at vineyards in England and Wales: tastings, markets, New Year parties and winter tours. "
            f"Updated {TODAY:%-d %b %Y}.")
    def li(i):
        href = f'/events/{i["eslug"]}' if i.get("eslug") else f'/{i["kind"]}/{i["slug"]}'
        town = f' <i>{html.escape(i["town"])}</i>' if i["town"] else ""
        return (f'<li data-until="{i["until"].isoformat()}"><span class="au-when">{html.escape(i["when"])}</span><div>'
                f'<a href="{href}">{html.escape(i["name"])}</a>{feat(i)}{town}<p>{html.escape(i["text"])}</p></div></li>')
    faqs = [("What's on at vineyards this weekend?",
             (f"Coming up in the next seven days: " + "; ".join(f'{i["name"]} ({i["when"]})' for i in soon[:5]) + ".") if soon
             else "Nothing dated in the next seven days yet, but many cellar doors are open; see the full list below."),
            ("Which vineyards have New Year's Eve parties?",
             ", ".join(sorted({i["name"] for i in items if "new year" in i["text"].lower()})) + " list New Year's Eve events this year."
             if any("new year" in i["text"].lower() for i in items) else "None listed yet."),
            ("How up to date is this list?", f"It's rebuilt every day from what estates tell us and what's on their own websites. Past dates drop off automatically. Last updated {TODAY:%-d %B %Y}.")]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "description": desc, "dateModified": TODAY.isoformat()},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    head, foot = shell("guide/christmas-at-the-vineyard.html", title, desc, url, "What's on", ld)
    body = ['<main id="main">\n<div class="wrap">',
            '<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <span aria-current="page">What’s on</span></nav>',
            '<div class="hubhead">\n<p class="eyebrow">Live · updated every day</p>',
            f'<h1>What’s on at vineyards: {month}</h1>',
            f'<p class="lede">Tastings, markets, parties and tours coming up at vineyards across England and Wales, soonest first. '
            f'Everything was confirmed by the estate itself unless it says it’s from their website, and dates drop off once they’ve passed. '
            f'Updated {TODAY:%-d %B %Y}.</p>\n<p><a href="/guide/vineyard-events-this-weekend">Just this weekend →</a></p>\n</div>']
    featured = [i for i in items if i.get("featured")]
    if featured:
        body.append('<section class="au-page-sec" id="featured"><h2>Featured</h2><ol class="au-diary au-diary--page">' + "".join(li(i) for i in featured) + "</ol></section>")
    if soon:
        body.append('<section class="au-page-sec" id="this-week"><h2>This week</h2><ol class="au-diary au-diary--page">' + "".join(li(i) for i in soon) + "</ol></section>")
    if later:
        body.append('<section class="au-page-sec" id="coming-up"><h2>Coming up</h2><ol class="au-diary au-diary--page">' + "".join(li(i) for i in later) + "</ol></section>")
    body.append('<section class="prose"><h2>Before you go</h2><p>Most events need booking, and winter opening is shorter than in summer, '
                'so check the estate’s page before you travel. Estates: if you have an event coming up, reply to any of our emails and we’ll add it free.</p>'
                "<h2>Common questions</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in faqs) +
                '<p>More ideas: <a href="/guide/vineyards-in-winter">vineyards open in winter</a>, '
                '<a href="/guide/how-much-is-a-vineyard-tour">what a tour costs</a> and <a href="/guide/dog-friendly-vineyards">dog-friendly vineyards</a>.</p>'
                '<p class="pfoot"><a href="/regions/">← All vineyards by region</a></p>\n</section>\n</div>\n')
    wr("guide/whats-on.html", head + "\n".join(body) + foot)
    return "guide/whats-on", len(items), soon[:3], pages, ([i for i in items if i.get("eslug")] or items)[:5], items


MONTHS = {m: n for n, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def event_start(i):
    """A real start date for Google, or None when the diary only says 'Before Christmas'."""
    if i["start"]:
        return i["start"]
    m = re.match(r"(?:(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) )?(\d{1,2})(?:[–-]\d{1,2})? (\w{3})", i["when"])
    if m and m.group(2).lower() in MONTHS:
        y = TODAY.year + (1 if MONTHS[m.group(2).lower()] < TODAY.month - 1 else 0)
        try:
            d = datetime.date(y, MONTHS[m.group(2).lower()], int(m.group(1)))
            return d if d >= TODAY else None
        except ValueError:
            return None
    return None


def short_title(i):
    t = re.split(r"(?<=[.!?;])\s|:\s", i["text"].replace(" (from their website)", ""))[0].strip().rstrip(".;")
    return t if len(t) <= 70 else t[:67].rsplit(" ", 1)[0] + "…"


def event_pages(items, meta):
    """One page per dated upcoming event, with schema.org Event markup (how To Do in Sussex ranks)."""
    os.makedirs(os.path.join(SITE, "events"), exist_ok=True)
    for f in os.listdir(os.path.join(SITE, "events")):
        if f.endswith(".html"):
            old = open(os.path.join(SITE, "events", f), encoding="utf-8").read()
            m = re.search(r'<li><b>Where:</b> <a href="(/[a-z]+/[a-z0-9-]+)"', old)
            GONE[f"events/{f[:-5]}"] = m.group(1) if m else "/guide/whats-on"
            os.remove(os.path.join(SITE, "events", f))
    made = []
    for i in items:
        st = event_start(i)
        if not st or "to be confirmed" in i["text"].lower():
            continue
        name = short_title(i)
        words = re.sub(r"[^a-z0-9 ]+", "", name.lower().replace("’", "")).split()
        est = i["slug"].replace("-vineyards", "").replace("-vineyard", "").replace("-wine-estate", "").replace("-estate", "")
        words = [w for w in words if w not in est.split("-") and w not in ("at", "the", "a", "an", "and")][:5]
        es = "-".join(words + [est, f"{st:%Y-%m-%d}"])
        i["eslug"] = es
        v = meta.get(i["slug"], {})
        ep = os.path.join(SITE, i["kind"], i["slug"] + ".html")
        eh = open(ep, encoding="utf-8").read() if os.path.exists(ep) else ""
        region = re.search(r'"addressRegion": "([^"]+)"', eh)
        same = re.search(r'"sameAs": \["(https?://[^"]+)"', eh)
        pic = re.search(r'<img src="(?:\.\./)?(img/[^"]+)"', eh)
        full = name if i["name"].split()[0].lower() in name.lower() else f"{name} at {i['name']}"
        url = f"{BASE}/events/{es}"
        end = i["until"] if i["until"] >= st else st
        when_txt = f"{st:%A %-d %B %Y}" + (f" to {end:%A %-d %B %Y}" if end != st else "")
        title = f"{full} ({st:%-d %b %Y})"
        if len(title) > 60:
            title = f"{name} ({st:%-d %b %Y})"
        if len(title) > 60:
            title = f"{name[:44].rsplit(' ', 1)[0]} ({st:%-d %b %Y})"
        if len(title) < 30:
            title = f"{name} at {i['name']} ({st:%-d %b %Y})"
            if len(title) > 60:
                title = f"{name}, {i['name'][:60 - len(name) - 16].rsplit(' ', 1)[0]} ({st:%-d %b})"
        GONE[f"events/{es}"] = f"/{i['kind']}/{i['slug']}"
        base = f"{name} at {i['name']}{', ' + i['town'] if i['town'] else ''} on {when_txt}."
        desc = next((base + x for x in (" Details, booking and how to get there.", " Details and how to book.", " How to book.") if len(base + x) <= 158), base)  # never stop in the middle of a sentence
        ld = [{"@context": "https://schema.org", "@type": "Event", "name": full,
               "startDate": st.isoformat(), "endDate": end.isoformat(),
               "eventStatus": "https://schema.org/EventScheduled",
               "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
               "description": i["text"],
               "location": {"@type": "Place", "name": i["name"],
                            "address": {"@type": "PostalAddress", "addressLocality": i["town"] or i["name"],
                                        **({"addressRegion": region.group(1)} if region else {}), "addressCountry": "GB"}},
               "organizer": {"@type": "Organization", "name": i["name"],
                             **({"url": same.group(1)} if same else ({"url": i["url"]} if i.get("url") else {}))},
               **({"offers": {"@type": "Offer", "url": i["url"]}} if i.get("url") else {}),
               **({"image": [f"{BASE}/{pic.group(1)}"]} if pic else {}),
               "url": url}]
        head, foot = shell("guide/christmas-at-the-vineyard.html", title, desc, url, name, ld)
        others = [o for o in items if o is not i and o.get("eslug")][:4]
        rel = "".join(f'<li><a href="/events/{o["eslug"]}">{html.escape(short_title(o))}</a>, {html.escape(o["name"])} ({html.escape(o["when"])})</li>' for o in others)
        book = (f'<p><a href="{html.escape(i["url"], quote=True)}" rel="noopener">Details and booking on their website</a></p>' if i.get("url") else "")
        body = ['<main id="main">\n<div class="wrap">',
                f'<nav aria-label="Breadcrumb" class="crumb"><a href="/">Vineyards</a> <i>/</i> <a href="/guide/whats-on">What’s on</a> <i>/</i> <span aria-current="page">{html.escape(name)}</span></nav>',
                f'<div class="hubhead">\n<p class="eyebrow">Event · {html.escape(when_txt)}</p>',
                f'<h1>{html.escape(full)}<span style="display:block;font-size:.55em;font-weight:400;margin-top:.3em">{st:%A %-d %B %Y}</span></h1>',
                f'<p class="lede">{html.escape(i["text"])}</p>\n</div>',
                '<section class="prose">',
                f'<h2>When and where</h2><ul><li><b>When:</b> {html.escape(when_txt)}</li>'
                f'<li><b>Where:</b> <a href="/{i["kind"]}/{i["slug"]}">{html.escape(i["name"])}</a>{", " + html.escape(i["town"]) if i["town"] else ""}'
                f'{" (" + html.escape(v["region"]) + ")" if v.get("region") else ""}</li></ul>',
                book,
                f'<p>Opening days, food, dogs and how to get there without a car are on <a href="/{i["kind"]}/{i["slug"]}">{html.escape(i["name"])}’s page</a>. '
                'Most events need booking, so check with the estate before you travel.</p>',
                f'<p class="pfoot">{"Confirmed by the estate" if i.get("src") == "estate" else "From the estate"} · listed {TODAY:%-d %B %Y}</p>',
                (f'<h2>Also coming up</h2><ul>{rel}</ul>' if rel else ""),
                '<p><a href="/guide/whats-on">← Everything on at vineyards</a></p>\n</section>\n</div>\n']
        wr(f"events/{es}.html", head + "\n".join(body) + foot)
        made.append(f"events/{es}")
    print("event pages:", len(made))
    return made


def sussex_diary(items, meta):
    """The next eight dated events at Sussex vineyards on /sussex/, and the vineyard count for each region there. Rebuilt every publish,
    so the page never shows a date that has passed. No data-until here: this list is written from the events, not read back as one."""
    h0 = h = rd("sussex/index.html")
    evs = [i for i in items if i.get("eslug") and i["kind"] == "v" and "Sussex" in meta.get(i["slug"], {}).get("region", "")][:8]
    if evs:
        li = "".join(f'<li><span class="au-when">{html.escape(i["when"])}</span><div><a href="/events/{i["eslug"]}">{html.escape(short_title(i))}</a> <i>{html.escape(i["name"])}, {html.escape(i["town"])}</i></div></li>' for i in evs)
        h = re.sub(r'(<div class="au-diary"><h3>Dates for the diary</h3>\s*<ol>).*?(</ol>)', lambda m: m.group(1) + li + m.group(2), h, count=1, flags=re.S)
    def count(m):
        f = os.path.join(SITE, m.group(1), "index.html")
        n = len(re.findall(r'"s":"', re.search(r'id="hub-map-data">(.*?)</script>', rd(m.group(1) + "/index.html"), re.S).group(1))) if os.path.exists(f) and 'id="hub-map-data"' in rd(m.group(1) + "/index.html") else 0
        return f'<a href="/{m.group(1)}/"><b>{m.group(2)}</b><span>{n} vineyard{"" if n == 1 else "s"}</span></a>' if n else m.group(0)
    h = re.sub(r'<a href="/([a-z-]+)/"><b>([^<]+)</b><span>\d+ vineyards?</span></a>', count, h)
    if h != h0:
        wr("sussex/index.html", h)
    return len(evs)


def home_strip(top):
    """'What's on this week' near the top of the homepage, and a What's on button in the hero, refreshed every build."""
    h = rd("index.html")
    h = re.sub(r"<!--won:start-->.*?<!--won:end-->", "", h, flags=re.S)
    if top:
        def href(i):
            return f'/events/{i["eslug"]}' if i.get("eslug") else f'/{i["kind"]}/{i["slug"]}'
        lis = "".join(f'<li><b>{html.escape(i["when"])}</b> <a href="{href(i)}">{html.escape(short_title(i))}</a>{feat(i)}, {html.escape(i["name"])}</li>' for i in top)
        block = (f'<!--won:start--><section class="wrap won" aria-label="What’s on at vineyards"><p><b>What’s on at vineyards</b> · updated {TODAY:%-d %b}</p>'
                 f'<ul>{lis}</ul><p><a href="/guide/vineyard-events-this-weekend">This weekend</a> · <a href="/guide/whats-on">Everything on at vineyards →</a></p></section><!--won:end-->')
        anchor = '<section aria-label="What Thatch and Trail helps you find"'
        if anchor in h:
            h = h.replace(anchor, block + "\n" + anchor, 1)
        else:
            i = h.find("</main>")
            h = h[:i] + block + h[i:]
    h = re.sub(r'<a class="btn btn-ghost" href="[^"]*">[^<]*</a>', '<a class="btn btn-ghost" href="/guide/whats-on">What’s on this week</a>', h, count=1)
    h = re.sub(r"(estate-checked · updated )(?:\d{1,2} )?[A-Z][a-z]+ \d{4}", lambda m: m.group(1) + f"{TODAY:%-d %B %Y}", h, count=1)
    if ".won{" not in h:
        h = h.replace("</head>", "<style>.won{margin:28px auto;padding:18px 20px;border:1px solid rgba(0,0,0,.12);border-radius:14px}"
                      ".won ul{margin:8px 0;padding-left:18px}.won li{margin:4px 0}</style></head>", 1)
    wr("index.html", h)
    return True


def gone_redirects():
    """Generated pages come and go (past events, thin county pages). Remember every one ever made, and
    301 any that no longer exist to the most useful live page, so Google and old links never hit a 404."""
    store = os.path.join(HERE, "..", "data", "generated_pages.json")
    try:
        known = json.load(open(store, encoding="utf-8"))
    except Exception:
        known = {}
    known.update(GONE)
    json.dump(dict(sorted(known.items())), open(store, "w", encoding="utf-8"), indent=0)
    lines = [f"/{p}  {t}  301" for p, t in sorted(known.items()) if not os.path.exists(os.path.join(SITE, p + ".html"))]
    r = rd("_redirects")
    r = re.sub(r"\n?# gone:start.*?# gone:end\n?", "\n", r, flags=re.S).rstrip("\n") + "\n"
    r += "# gone:start (written by build_guides.py)\n" + "".join(l + "\n" for l in lines) + "# gone:end\n"
    wr("_redirects", r)
    print("gone redirects:", len(lines))


def page_hygiene():
    """Small fixes the SEO toolkit flagged: a page marked noindex keeps only its noindex tag, and the first
    image inside <main> loads straight away (lazy-loading it delays the main picture Google times)."""
    n = 0
    for root_, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith(".html"):
                continue
            rel = os.path.relpath(os.path.join(root_, f), SITE)
            h = rd(rel); o = h
            if re.search(r'<meta[^>]*name="robots"[^>]*content="noindex|<meta[^>]*content="noindex[^"]*"[^>]*name="robots"', h):
                h = re.sub(r'<meta content="index,follow[^"]*" name="robots"/>\n?', "", h)
            m = re.search(r"<main.*?</main>", h, re.S)
            if m:
                im = re.search(r'<img [^>]*loading="lazy"[^>]*>', m.group(0))
                first = re.search(r"<img [^>]*>", m.group(0))
                if im and first and im.group(0) == first.group(0):
                    new = im.group(0).replace(' loading="lazy"', ' fetchpriority="high"')
                    h = h.replace(im.group(0), new, 1)
            if h != o:
                wr(rel, h); n += 1
    print("page hygiene fixes:", n)


def fix_descriptions():
    """Estate pages written by the agents sometimes cut a description mid-list (",." at the end). Mend it to a whole sentence."""
    n = 0
    for d in ("v", "farms"):
        dp = os.path.join(SITE, d)
        if not os.path.isdir(dp):
            continue
        for f in os.listdir(dp):
            if not f.endswith(".html"):
                continue
            h = rd(f"{d}/{f}")
            m = re.search(r'<meta content="([^"]*?),\." name="description"', h)
            if not m:
                continue
            old = m.group(1) + ",."
            body = m.group(1)
            if ", " in body:
                head, last = body.rsplit(", ", 1)
                if " and " not in head.split(", ")[-1] and ", " in head:
                    a, b = head.rsplit(", ", 1)
                    new = f"{a}, {b} and {last}."
                else:
                    new = f"{head} and {last}."
            else:
                new = body + "."
            h = h.replace(f'content="{old}"', f'content="{new}"')
            wr(f"{d}/{f}", h); n += 1
    print("descriptions mended:", n)


def numbers_page(vs):
    """English vineyards in numbers: a data page built from the guide's own records, refreshed every build,
    with a free CSV so journalists, councils and wine writers can quote and link to it."""
    cards = {}
    for root_, _, files in os.walk(SITE):
        for f in files:
            if f.endswith(".html"):
                for m in re.finditer(r'<a class="card"([^>]*)href="/v/([a-z0-9-]+)"', rd(os.path.relpath(os.path.join(root_, f), SITE))):
                    cards.setdefault(m.group(2), {}).update(dict(re.findall(r'data-([a-z]+)="([^"]*)"', m.group(1))))
    train = rd("guide/vineyards-by-train.html")
    stn = collections.Counter()
    on_train = set()
    for m in re.finditer(r'<div class="stn">\s*<h2><span class="mono">([^<]+)</span>.*?</h2>\s*<div class="grid">(.*?)</div>\s*</div>', train, re.S):
        slugs = set(re.findall(r'href="/v/([a-z0-9-]+)"', m.group(2)))
        stn[text(m.group(1))] += len(slugs); on_train |= slugs
    months = collections.Counter()
    for f in os.listdir(os.path.join(SITE, "events")):
        d = re.search(r"(\d{4})-(\d\d)-\d\d\.html$", f)
        if d:
            months[(int(d.group(1)), int(d.group(2)))] += 1
    rows = collections.OrderedDict()
    for v in vs:
        c = v["region"] if v["region"] not in ("Other", "") else "Other"
        r = rows.setdefault(c, {"n": 0, "ver": 0, "food": 0, "stay": 0, "dog": 0, "train": 0})
        r["n"] += 1; r["ver"] += v["verified"]
        k = cards.get(v["slug"], {})
        r["food"] += k.get("food") == "Yes"; r["stay"] += k.get("stay") == "Yes"
        r["dog"] += "dogs" in v["facts"] and dog_status(v["facts"]["dogs"][0]) == "yes"
        r["train"] += v["slug"] in on_train
    order = sorted(rows.items(), key=lambda x: (-x[1]["n"], x[0]))
    tot = {k: sum(r[k] for r in rows.values()) for k in ("n", "ver", "food", "stay", "dog", "train")}
    sus = rows.get("East Sussex", {}).get("n", 0) + rows.get("West Sussex", {}).get("n", 0)
    top = order[0]
    csv_lines = ["county,vineyards_open_to_visit,estate_verified,with_restaurant_or_cafe,with_places_to_stay,dog_friendly_confirmed,reachable_by_train_sussex_kent"]
    csv_lines += [f'"{c}",{r["n"]},{r["ver"]},{r["food"]},{r["stay"]},{r["dog"]},{r["train"]}' for c, r in order]
    os.makedirs(os.path.join(SITE, "downloads"), exist_ok=True)
    wr("downloads/english-vineyards-by-county.csv", "\n".join(csv_lines) + "\n")
    url = f"{BASE}/guide/english-vineyards-in-numbers"
    title = f"English Vineyards in Numbers: {tot['n']} Open to Visit ({TODAY:%B %Y})"
    if len(title) > 60:
        title = f"English Vineyards in Numbers: {tot['n']} You Can Visit"
    desc = (f"How many vineyards can you visit in England and Wales? {tot['n']} across {len(rows)} counties, "
            f"by county: verified, dog-friendly, food and rooms. Free CSV to download.")
    faq = [
        ("How many vineyards can you visit in England?",
         f"Thatch & Trail lists {tot['n']} vineyards and wineries in England, Wales and the Channel Islands that welcome visitors, "
         f"across {len(rows)} counties. {tot['ver']} of them have confirmed their details directly with us. "
         "It counts places you can actually visit, not every vineyard planted."),
        ("Which county has the most vineyards to visit?",
         f"Sussex, with {sus} ({rows.get('East Sussex', {}).get('n', 0)} in East Sussex and {rows.get('West Sussex', {}).get('n', 0)} in West Sussex), "
         f"followed by Kent with {rows.get('Kent', {}).get('n', 0)} and Hampshire with {rows.get('Hampshire', {}).get('n', 0)}."),
        ("Which station is best for visiting vineyards by train?",
         f"In Sussex and Kent, {stn.most_common(1)[0][0] if stn else 'Pulborough'} is the nearest station to "
         f"{stn.most_common(1)[0][1] if stn else 7} vineyards, more than any other."),
        ("Can I use these figures?",
         "Yes. They're free to quote or republish, including the CSV, as long as you credit Thatch & Trail with a link to this page."),
    ]
    ld = [{"@context": "https://schema.org", "@type": "Dataset", "name": "English vineyards open to visit, by county",
           "description": desc, "url": url, "dateModified": TODAY.isoformat(), "isAccessibleForFree": True,
           "license": "https://creativecommons.org/licenses/by/4.0/",
           "creator": {"@id": f"{BASE}/#org"}, "spatialCoverage": "England, Wales and the Channel Islands",
           "variableMeasured": ["vineyards open to visit", "estate-verified", "with restaurant or café", "with places to stay", "dog-friendly", "reachable by train"],
           "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv",
                             "contentUrl": f"{BASE}/downloads/english-vineyards-by-county.csv"}]},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    head, foot = shell("guide/vineyard-tours.html", title, desc, url, "English vineyards in numbers", ld)
    e = lambda x: html.escape(str(x), quote=False)
    trs = "".join(f'<tr><td>{e(c)}</td><td>{r["n"]}</td><td>{r["ver"]}</td><td>{r["food"]}</td><td>{r["stay"]}</td><td>{r["dog"]}</td></tr>' for c, r in order)
    stl = "".join(f"<li><b>{e(s_)}</b>: {n} vineyard{'s' if n > 1 else ''}</li>" for s_, n in stn.most_common(6))
    mon = "".join(f"<li><b>{datetime.date(y, m_, 1):%B %Y}</b>: {n} event{'s' if n > 1 else ''}</li>" for (y, m_), n in sorted(months.items())[:6])
    th = 'style="text-align:left;padding:6px 10px 6px 0;border-bottom:1px solid currentColor"'
    body = f"""<main id="main">
<div class="wrap">
<nav aria-label="Breadcrumb" class="crumb"><a href="/regions/">Vineyards</a> <i>/</i> <span aria-current="page">English vineyards in numbers</span></nav>
<div class="hubhead"><h1>English vineyards in numbers</h1>
<p class="lede">How many vineyards can you actually visit in England and Wales, and where are they? These figures come from the {tot['n']} vineyards and wineries in our guide that welcome visitors, {tot['ver']} of them checked directly with the estate. Updated automatically; last updated {TODAY:%-d %B %Y}.</p></div>
<section class="prose">
<h2>The headline figures</h2>
<ul>
<li><b>{tot['n']}</b> vineyards and wineries open to visitors, across <b>{len(rows)}</b> counties.</li>
<li><b>{tot['ver']}</b> ({round(100 * tot['ver'] / tot['n'])}%) have confirmed their details directly with Thatch &amp; Trail.</li>
<li><b>Sussex has the most</b>: {sus} vineyards you can visit, then Kent ({rows.get('Kent', {}).get('n', 0)}) and Hampshire ({rows.get('Hampshire', {}).get('n', 0)}).</li>
<li>At least <b>{tot['food']}</b> serve food, from a café to a full restaurant, and at least <b>{tot['stay']}</b> have somewhere to stay on the estate.</li>
<li>At least <b>{tot['dog']}</b> have told us, or say on their own website, that dogs are welcome.</li>
<li><b>{tot['train']}</b> vineyards in Sussex and Kent can be reached from a railway station, on foot or by a short taxi ride.</li>
</ul>
<h2>Vineyards you can visit, by county</h2>
<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums">
<thead><tr><th {th}>County</th><th {th}>Open to visit</th><th {th}>Estate-verified</th><th {th}>Food</th><th {th}>Stay</th><th {th}>Dog-friendly</th></tr></thead>
<tbody>{trs}</tbody></table></div>
<p>Download the table: <a href="/downloads/english-vineyards-by-county.csv">english-vineyards-by-county.csv</a> (free to use with a credit link).</p>
<h2>The best stations for a vineyard day out</h2>
<p>Counting the nearest station to each vineyard in Sussex and Kent (see <a href="/guide/vineyards-by-train">vineyards by train</a>):</p>
<ul>{stl}</ul>
<h2>Vineyard events coming up</h2>
<p>Dated events currently listed in our <a href="/guide/whats-on">What's on</a> calendar:</p>
<ul>{mon}</ul>
<h2>How we count</h2>
<p>A vineyard is counted if it welcomes the public in some way, whether a cellar door, tours, tastings, a restaurant or open days, and is listed on Thatch &amp; Trail. It is not a count of every vineyard planted in Britain: many small vineyards sell their grapes and never open to visitors. "Estate-verified" means the estate has confirmed its details by email. "Dog-friendly" counts only vineyards that say dogs are welcome somewhere on the estate; rules often differ between the vines, the shop and the restaurant, so check each page. "Food" and "Stay" are what each estate offers on site, as recorded in our listings; outside Sussex these records are less complete, so treat every column except the first two as a minimum.</p>
<h2>Using these figures</h2>
<p>You're welcome to quote these numbers or republish the CSV in articles, reports and council or tourism pages. Please credit <b>Thatch &amp; Trail</b> with a link to <a href="{url}">thatchandtrail.com/guide/english-vineyards-in-numbers</a>. For a breakdown we don't show here, email <a href="mailto:rory@thatchandtrail.com">rory@thatchandtrail.com</a>.</p>
<h2>Common questions</h2>
{''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in faq)}
<p class="pfoot"><a href="/regions/">← All vineyards by region</a></p>
</section>
</div>
"""
    wr("guide/english-vineyards-in-numbers.html", head + body + foot)
    print(f"numbers page: {tot['n']} vineyards, {len(rows)} counties, {sum(stn.values())} by train")
    return "guide/english-vineyards-in-numbers"


def main():
    vs = vineyards()
    done = []
    r = dog_guide(vs)
    if r:
        done.append(r[0]); print(f"dog-friendly guide: {r[1]} vineyards")
        print("menu links added:", link_everywhere(r[0] , "Dogs"))
    print("past diary lines removed:", prune_diaries())
    w = whats_on(vs)
    if w:
        done.append(w[0]); print(f"what's on: {w[1]} events")
        print("menu links added:", link_everywhere(w[0], "What's on"))
        print("homepage strip:", home_strip(w[4]))
        print("Sussex diary:", sussex_diary(w[5], {v["slug"]: v for v in vs}))
        done += w[3]
    dogc = dog_county_pages(vs)
    done += station_pages()
    done += dogc
    done.append(about_page(vs))
    done.append(numbers_page(vs))
    if done:
        sitemap(done + ["", "guide/christmas-at-the-vineyard"])
    stamp_pages()
    fix_descriptions()
    page_hygiene()
    home_guides()
    gone_redirects()
    refresh_llms([("guide/english-vineyards-in-numbers", "English vineyards in numbers: counts by county, free CSV"), ("guide/vineyard-wedding-venues", "Vineyard wedding venues in the UK")] + [(p, p.split("dog-friendly-vineyards-")[1].replace("-", " ").title()) for p in dogc])


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
    sys.exit(0)
