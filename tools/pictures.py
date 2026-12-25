"""Puts the map pictures on the pages and tells Google about every page's picture. Runs last on every deploy.

For each page in the sitemap it
  1. adds the map as a real <img> with a description, a caption and links on the pins (from data/pictures.json, drawn by tools/maps.py)
  2. gives the page its own share picture (og:image, twitter:image and primaryImageOfPage), a photo of the place first, its map second
  3. lists the page's pictures in sitemap.xml
A page nobody has drawn a map for yet still gets a safe share picture. Safe to run twice."""
import html, json, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); SITE = os.path.join(ROOT, "site")
BASE = "https://thatchandtrail.com"
MAN = json.load(open(os.path.join(ROOT, "data/pictures.json"), encoding="utf-8"))
GENERIC = ("/img/hero-1.jpg", "/img/hero-autumn.jpg", "/img/hero-2.jpg", "/img/hero-3.jpg")
KEEP_HERO = ("/",)                                    # the home page keeps its photograph
SET = {"/channel-islands/": ("/img/reservoir-view-vineyard-1.jpg", "Vines at Reservoir View Vineyard in Jersey")}
FALLBACK = MAN.get("/regions/", {})
CREDIT = "Contains OS data © Crown copyright and database right 2026."
esc = lambda s: html.escape(html.unescape(str(s)), quote=True)


def page_file(u):
    p = u.strip("/")
    for q in ([p + ".html", p + "/index.html"] if p else ["index.html"]):
        if os.path.isfile(os.path.join(SITE, q)): return os.path.join(SITE, q)


_sz = {}


def size(rel):
    """Width and height of a jpg, png or webp in the site folder."""
    p = os.path.join(SITE, rel.lstrip("/"))
    if p in _sz: return _sz[p]
    r = None
    if os.path.isfile(p):
        b = open(p, "rb").read(400000)
        if b[:2] == b"\xff\xd8":
            i = 2
            while i < len(b) - 9:
                if b[i] != 0xFF: i += 1; continue
                m = b[i + 1]
                if m in (0xC0, 0xC1, 0xC2, 0xC3): h, w = struct.unpack(">HH", b[i + 5:i + 9]); r = (w, h); break
                if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7 or m == 0xFF: i += 2 if m != 0xFF else 1; continue
                i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
        elif b[:8] == b"\x89PNG\r\n\x1a\n": r = struct.unpack(">II", b[16:24])
        elif b[:4] == b"RIFF" and b[8:12] == b"WEBP":
            k = b[12:16]
            if k == b"VP8X": r = (1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little"))
            elif k == b"VP8 ": r = tuple(v & 0x3FFF for v in struct.unpack("<HH", b[26:30]))
            elif k == b"VP8L": n = int.from_bytes(b[21:25], "little"); r = ((n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1)
    _sz[p] = r
    return r


def names(L, k=4):
    L = [x[1] for x in L]
    if len(L) <= k + 1: return (", ".join(L[:-1]) + " and " + L[-1]) if len(L) > 1 else "".join(L)
    return ", ".join(L[:k]) + f" and {len(L) - k} more"


def words(u, m):
    """Description for people who can't see the picture, and the caption under it."""
    if "one" in m:
        n, w, c = m["one"], m["where"], m.get("county") or ""
        w2 = w if not c or c.lower() in w.lower() or "Wales" in c else f"{w}, {c}"
        near = [x[1] for x in m["desk_links"][:3]]
        alt = f"Map showing where {n} is, {'in ' if not w.lower().startswith(('near', 'the ')) else ''}{w2}"
        if m.get("station"): alt += f", with {m['station']} station"
        if near: alt += (" and" if m.get("station") else ", with") + " the vineyards nearby: " + ", ".join(near)
        cap = (f"The pin marks the village or town {n} gives as its address." if m.get("farm") else f"Where to find {n}.")
        if m.get("station"): cap += f" {m['station']} station is marked too."
        if m["desk_links"]: cap += " The small dots are other vineyards you can visit, so pick one to make a day of it."
        cap += " Follow their own directions for the last mile."
        return alt, cap
    n = len(m["links"]); T = m["title"]
    if u == "/farms/": what = f"{n} farm shops and pick-your-own farms"
    elif u == "/near/": what = f"{n} towns and cities with vineyards nearby"
    else: what = f"{n} vineyards"
    if m.get("near"):
        alt = f"Map of {n} vineyards near {m['near']}: {names(m['links'])}"; cap = "Rings show the distance in a straight line."
    else:
        alt = f"Map for {T}: {names(m['links'])}" if m["numbered"] else f"Map of {what} in England and Wales" if not m.get("area") else f"Map of {what}, {T}"
        cap = ""
    if not m["numbered"]: cap = "Each dot is a vineyard you can visit. The Channel Islands are not shown."
    if m.get("events"): cap = "The vineyards in this area. Dates are listed below."
    if m["numbered"]: cap = (cap + " Pick a number to open that " + ("town." if u == "/near/" else "farm." if u == "/farms/" else "guide.")).strip()
    return alt, cap


def pins(m):
    """Links laid over the pins. Positions differ between the wide and the tall version."""
    out = []
    if "one" in m:
        P = {}
        for k, a, b in (("desk", "--x", "--y"), ("phone", "--p", "--q")):
            for (h, n), (x, y) in zip(m[k + "_links"], m[k + "_pins"]): P.setdefault((h, n), {}).update({a: x, b: y})
        for (h, n), v in P.items():
            cls = "tp" + ("" if "--x" in v else " tp-p") + ("" if "--p" in v else " tp-d")
            out.append(f'<a class="{cls}" href="{h}" style="' + ";".join(f"{a}:{round(b * 100, 2)}%" for a, b in v.items()) + f'"><span>{esc(n)}</span></a>')
    elif m["numbered"]:
        for (h, n), (x, y), (p, q) in zip(m["links"], m["desk_pins"], m["phone_pins"]):
            out.append(f'<a class="tp" href="{h}" style="--x:{round(x * 100, 2)}%;--y:{round(y * 100, 2)}%;--p:{round(p * 100, 2)}%;--q:{round(q * 100, 2)}%"><span>{esc(n)}</span></a>')
    return "".join(out)


def figure(u, m, first, live=""):
    alt, cap = words(u, m); d, p = size(m["desk"]), size(m["phone"])
    if not d or not p: return ""
    key = ""
    if m.get("numbered") and len(m["links"]) > 3:
        key = '<details class="tkey"><summary>Names on this map</summary><ol>' + "".join(f'<li><a href="{h}">{esc(n)}</a></li>' for h, n in m["links"]) + "</ol></details>"
    btn = '<button type="button" class="tlive">Zoom in on a live map</button>' if live else ""
    return (f'<!--pic--><figure class="tmap"><div class="tmap-f"><picture><source media="(max-width:640px)" srcset="/{m["phone"]}" width="{p[0]}" height="{p[1]}"/>'
            f'<img src="/{m["desk"]}" width="{d[0]}" height="{d[1]}" alt="{esc(alt)}" ' + ('fetchpriority="high"' if first else 'loading="lazy"') + ' decoding="async"/></picture>'
            f'{pins(m)}</div>{live}<figcaption>{esc(cap)} <small>{CREDIT}</small>{btn}</figcaption>{key}</figure>' + ('<script defer src="/tap.js"></script>' if 'class="tp' in pins(m) else "") + "<!--/pic-->")


def end_div(t, i):
    """Index just after the </div> that closes the <div at i."""
    d = 0
    for x in re.finditer(r"<div\b|</div>", t[i:]):
        d += 1 if x.group(0) != "</div>" else -1
        if d == 0: return i + x.end()
    return -1


def place(u, t, m):
    if m.get("quiet"): return t, False
    x = re.search(r'<div class="hub-map" id="hub-map"[^>]*>.*?</div>', t, re.S)
    if x:
        lab = re.search(r'aria-label="([^"]*)"', x.group(0)); lab = lab.group(1) if lab else "Map"
        live = f'<!--hub--><div class="hub-map" id="hub-map" role="region" aria-label="{lab}" hidden></div><!--/hub-->'
        f = figure(u, m, True, live)
        return (t[:x.start()] + f + t[x.end():], True) if f else (t, False)
    a = t.find("<main"); photo = "one" in m and "<img" in t[a:t.find("</main>")]
    if photo:
        i = t.find("</article>"); f = figure(u, m, False)
        return (t[:i] + f + t[i:], True) if i > 0 and f else (t, False)
    for c in ("hubhead", "lhead"):
        i = t.find(f'<div class="{c}"')
        if i > 0:
            j = end_div(t, i); f = figure(u, m, True)
            return (t[:j] + f + t[j:], True) if j > 0 and f else (t, False)
    return t, False


def undo(t):
    t = re.sub(r"<!--pic-->.*?<!--/pic-->", lambda x: (re.search(r"<!--hub-->(.*?)<!--/hub-->", x.group(0), re.S) or [None, ""])[1].replace(" hidden>", ">"), t, flags=re.S)
    return re.sub(r"<!--pichead-->.*?<!--/pichead-->", "", t, flags=re.S)


def head(u, t, m):
    """One share picture per page: its own photograph if it has one, else its map."""
    cur = re.search(r'<meta (?:content="([^"]+)" property="og:image"|property="og:image" content="([^"]+)")', t)
    cur = (cur.group(1) or cur.group(2)).replace(BASE, "") if cur else ""
    main = t[t.find("<main"):t.find("</main>")]; pic = alt = None
    if cur and (cur not in GENERIC or u in KEEP_HERO) and size(cur):
        pic = cur; stem = re.sub(r"\.\w+$", "", os.path.basename(cur))
        x = next((i for i in re.findall(r"<img\b[^>]*>", main) if stem in i), "")
        a = re.search(r'alt="([^"]*)"', x); alt = html.unescape(a.group(1)) if a else ""
        if not alt: alt = html.unescape(re.sub("<[^>]+>", "", re.search(r"<title>(.*?)</title>", t, re.S).group(1)))
    if u in SET and size(SET[u][0]): pic, alt = SET[u]
    if not pic:
        x = next((i for i in re.findall(r'<img\b[^>]*src="(?:\.\./|/)?(img/[a-z0-9-]+\.jpg)"[^>]*>', main) if "/" + i not in GENERIC and size(i) and size(i)[0] >= 1000), None)
        if x and u.startswith(("/v/", "/farms/")):
            pic = "/" + x; a = re.search(r'<img\b[^>]*' + re.escape(x) + r'[^>]*>', main).group(0); a = re.search(r'alt="([^"]*)"', a); alt = html.unescape(a.group(1)) if a else ""
    if not pic:
        q = m or FALLBACK
        if not q: return t, []
        pic = "/" + q["share"]; alt = words(u, q)[0]
    w, h = size(pic)
    t = re.sub(r'\s*<meta [^>]*(?:property|name)="(?:og:image(?::\w+)?|twitter:image(?::\w+)?)"[^>]*/?>', "", t)
    if 'name="twitter:card"' not in t: tw = '<meta name="twitter:card" content="summary_large_image"/>'
    else: tw = ""; t = re.sub(r'<meta content="summary" name="twitter:card"/>', '<meta content="summary_large_image" name="twitter:card"/>', t)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": BASE + u + "#webpage", "url": BASE + u,
          "primaryImageOfPage": {"@type": "ImageObject", "url": BASE + pic, "contentUrl": BASE + pic, "width": w, "height": h, "caption": alt}}
    b = (f'<!--pichead--><meta property="og:image" content="{BASE}{pic}"/><meta property="og:image:width" content="{w}"/><meta property="og:image:height" content="{h}"/>'
         f'<meta property="og:image:alt" content="{esc(alt)}"/><meta name="twitter:image" content="{BASE}{pic}"/><meta name="twitter:image:alt" content="{esc(alt)}"/>{tw}'
         f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script><!--/pichead-->')
    return t.replace("</head>", b + "</head>", 1), [pic]


def main():
    sp = os.path.join(SITE, "sitemap.xml"); sm = open(sp, encoding="utf-8").read(); done = figs = 0; pics = {}
    sm = re.sub(r"\s*<image:image>.*?</image:image>", "", sm, flags=re.S)
    for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
        u = loc.replace(BASE, "") or "/"; f = page_file(u)
        if not f: continue
        t = undo(open(f, encoding="utf-8").read()); m = MAN.get(u); L = []
        t, L = head(u, t, m)
        if m:
            t, ok = place(u, t, m)
            if ok: L.append("/" + m["desk"]); figs += 1
        for i in re.findall(r'<img\b[^>]*src="(?:\.\./|/)?(img/[A-Za-z0-9_/.-]+\.(?:jpg|webp|png))"', t[t.find("<main"):t.find("</main>")]):
            if size(i) and size(i)[0] >= 600: L.append("/" + i)
        open(f, "w", encoding="utf-8").write(t); pics[loc] = list(dict.fromkeys(L))[:12]; done += 1
    if "xmlns:image" not in sm: sm = sm.replace("<urlset ", '<urlset xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" ', 1)
    def add(x):
        L = pics.get(x.group(2), [])
        return x.group(1) + "".join(f"<image:image><image:loc>{BASE}{p}</image:loc></image:image>" for p in L) + "</url>"
    sm = re.sub(r"(<url>\s*<loc>([^<]+)</loc>.*?)</url>", add, sm, flags=re.S)
    open(sp, "w", encoding="utf-8").write(sm)
    print(f"pictures: {done} pages, {figs} maps on pages, {len({p for v in pics.values() for p in v})} different pictures in the sitemap")


if __name__ == "__main__": main()
