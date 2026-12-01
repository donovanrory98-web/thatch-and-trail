"""v43 (1 Dec 2026): make the Kent and Sussex county pages answer the searches they
are shown for ("wine tasting in kent", "sussex vineyards", "vineyard tours in sussex")
at positions 60 to 90. Adds a "Common questions" block with FAQPage data, built only
from the site's own estate cards (food, rooms, regular opening, nearest station).
Safe to re-run: replaces its own block."""
import glob, html, json, os, re
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
def rd(p): return open(os.path.join(SITE, p), encoding="utf-8").read()
def wr(p, s): open(os.path.join(SITE, p), "w", encoding="utf-8").write(s)

EST = json.loads(re.search(r'id="hub-map-data">(.*?)</script>', rd("regions/index.html"), re.S).group(1))
CARD = {}
for p in glob.glob(SITE + "/**/*.html", recursive=True):
    for m in re.finditer(r'<a class="card"([^>]*)href="/v/([a-z0-9-]+)">(.*?)</a>', open(p, encoding="utf-8").read(), re.S):
        a, s, body = m.groups()
        if "data-food" not in a: continue
        if s in CARD and "Verified" in CARD[s]["body"]: continue
        rail = re.search(r'class="crail">&#8614;\s*([^<]*)<', body)
        CARD[s] = {"food": 'data-food="Yes"' in a, "stay": 'data-stay="Yes"' in a,
                   "open": 'data-visit="open"' in a, "body": body,
                   "rail": html.unescape(rail.group(1)).strip() if rail else ""}

def names(lst, k=6):
    lst = sorted(lst, key=lambda e: (not e["v"], e["n"]))
    out = ", ".join(e["n"] for e in lst[:k])
    return out + (f" and {len(lst) - k} more" if len(lst) > k else "")

def faq_block(region, label, extra_links):
    es = [e for e in EST if e["r"] == region and e["s"] in CARD]
    ver = [e for e in es if e["v"]]
    food = [e for e in es if CARD[e["s"]]["food"]]
    stay = [e for e in es if CARD[e["s"]]["stay"]]
    opn = [e for e in es if CARD[e["s"]]["open"]]
    rail = [e for e in es if CARD[e["s"]]["rail"] and not CARD[e["s"]]["rail"].lower().startswith("check")]
    def stn(t):
        if re.search(r"\bfrom\b", t): return None
        t = re.split(r"[(,/]| or | then", t)[0]
        t = t.replace(" Intl", " International").replace(" pick-up", "").strip()
        return t if t and t[0].isupper() and not re.search(r"\d|Walk|Check", t) else None
    stations = {x for x in (stn(CARD[e["s"]]["rail"]) for e in rail) if x}
    stations = sorted(x for x in stations if x + " International" not in stations and x + " West" not in stations)
    qa = [
      (f"How many vineyards can you visit in {label}?",
       f"{len(es)} vineyards in {label} welcome visitors, and {len(ver)} of them have confirmed their details with Thatch & Trail directly."),
      (f"Where can I go wine tasting in {label}?",
       f"{len(opn)} of the {label} vineyards we list welcome visitors for tastings, tours or a cellar door visit (some by appointment), including {names(opn)}. Each page has the days, how to book and what's included."),
      (f"Which {label} vineyards serve food?",
       f"{len(food)} have food on site, including {names(food)}."),
      (f"Can you stay at a vineyard in {label}?",
       f"{len(stay)} have somewhere to stay on the estate, including {names(stay)}." if stay else f"None of the {label} vineyards we list has rooms on the estate, but most are within a short drive of a town with places to stay."),
      (f"Can you visit {label} vineyards without a car?",
       f"Yes. {len(rail)} are reachable from a railway station, with a walk or a short taxi ride: stations include {', '.join(stations[:10])}. See the vineyards by train guide for routes from London."),
    ]
    details = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in qa)
    links = " · ".join(f'<a href="{h}">{html.escape(t)}</a>' for h, t in extra_links)
    block = (f'<!-- v43faq --><section class="prose"><h2>Common questions</h2><div class="faq">{details}</div>'
             f'<p><b>Nearby:</b> {links}</p><p>Opening times change through the year, especially in winter, so check each estate\'s page before you set off. Updated December 2026.</p></section><!-- /v43faq -->')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
    ldtag = '<script type="application/ld+json" id="v43faq">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    return block, ldtag

def put(page, block, ldtag, anchor_before):
    h = rd(page)
    h = re.sub(r"<!-- v43faq -->.*?<!-- /v43faq -->", "", h, flags=re.S)
    h = re.sub(r'<script type="application/ld\+json" id="v43faq">.*?</script>', "", h, flags=re.S)
    i = h.find(anchor_before); assert i > 0, (page, anchor_before)
    h = h[:i] + block + h[i:]
    h = h.replace("</head>", ldtag + "</head>", 1)
    wr(page, h)

# Kent: replace the stray "back to Sussex" footer line with the questions
k = rd("kent/index.html")
k = k.replace('<section class="prose">\n<p class="pfoot"><a href="/">← The Sussex vineyards</a></p>\n</section>', "")
wr("kent/index.html", k)
b, l = faq_block("kent", "Kent", [("/near/canterbury", "vineyards near Canterbury"), ("/near/ashford", "near Ashford"),
                                  ("/near/maidstone", "near Maidstone"), ("/guide/vineyards-by-train", "Kent vineyards by train"),
                                  ("/sussex/", "Sussex vineyards")])
put("kent/index.html", b, l, "</main>")

# Sussex: questions above the county links; fix the stale county counts
s = rd("sussex/index.html")
for slug, lab in (("east-sussex", "East Sussex"), ("west-sussex", "West Sussex")):
    n = len(set(re.findall(r'<a class="card"[^>]*href="/v/([a-z0-9-]+)"', rd(slug + "/index.html"))))
    s = re.sub(r'(<a href="/' + slug + r'/">' + lab + r' vineyards )\(\d+\)', r"\g<1>(" + str(n) + ")", s)
wr("sussex/index.html", s)
b, l = faq_block("sussex", "Sussex", [("/east-sussex/", "East Sussex vineyards"), ("/west-sussex/", "West Sussex vineyards"),
                                      ("/trail/", "Sussex wine trails"), ("/guide/vineyards-with-restaurants", "vineyards with restaurants"),
                                      ("/guide/vineyards-with-accommodation", "vineyard stays"), ("/kent/", "Kent vineyards")])
put("sussex/index.html", b, l, '<div class="wrap"><p class="nearby-towns county-links">')
print("done")
