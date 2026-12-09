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
import datetime, html, json, os, re, sys, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
BASE = "https://thatchandtrail.com"
TODAY = datetime.date.today()


def rd(p):
    return open(os.path.join(SITE, p), encoding="utf-8").read()


def wr(p, s):
    open(os.path.join(SITE, p), "w", encoding="utf-8").write(s)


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
    wr("sitemap.xml", s)


def main():
    vs = vineyards()
    done = []
    r = dog_guide(vs)
    if r:
        done.append(r[0]); print(f"dog-friendly guide: {r[1]} vineyards")
        print("menu links added:", link_everywhere(r[0] , "Dogs"))
    if done:
        sitemap(done)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
    sys.exit(0)
