"""Apply tools/seo_overrides.json to the built site: <title>, meta description,
og/twitter copies, and the first <h1>. Safe to run repeatedly."""
import html, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, "..", "site")
rules = json.load(open(os.path.join(here, "seo_overrides.json"), encoding="utf-8"))
def esc(s): return html.escape(s, quote=True)
changed = 0
# "{n}" in a title/description/h1 = live count of vineyards on that page, so counts never go stale
try:
    _reg = open(os.path.join(root, "regions", "index.html"), encoding="utf-8").read()
    _EST = json.loads(re.search(r'id="hub-map-data">(.*?)</script>', _reg, re.S).group(1))
except Exception:
    _EST = []
def live_count(page, h):
    n = len(set(re.findall(r'<a class="card"[^>]*href="/v/([a-z0-9-]+)"', h)))
    if n: return n
    region = page.split("/")[0]
    return sum(1 for e in _EST if e.get("r") == region)
for page, r in rules.items():
    if page.startswith("_"): continue
    p = os.path.join(root, page)
    if not os.path.exists(p):
        print("missing", page); continue
    h = open(p, encoding="utf-8").read(); o = h
    if any("{n}" in str(v) for v in r.values()):
        n = str(live_count(page, h)); r = {k: (v.replace("{n}", n) if isinstance(v, str) else v) for k, v in r.items()}
    if "title" in r:
        t = esc(r["title"]).replace("&#x27;", "'")
        h = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", h, count=1, flags=re.S)
        for prop in ('property="og:title"', 'name="twitter:title"'):
            h = re.sub(r'(<meta[^>]*content=")[^"]*("[^>]*' + re.escape(prop) + ')', lambda m: m.group(1) + t + m.group(2), h)
            h = re.sub(r'(<meta[^>]*' + re.escape(prop) + r'[^>]*content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), h)
    if "description" in r:
        d = esc(r["description"]).replace("&#x27;", "'")
        for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            h = re.sub(r'(<meta[^>]*content=")[^"]*("[^>]*' + re.escape(prop) + ')', lambda m: m.group(1) + d + m.group(2), h)
            h = re.sub(r'(<meta[^>]*' + re.escape(prop) + r'[^>]*content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), h)
    if "h1" in r:
        h = re.sub(r"(<h1[^>]*>).*?(</h1>)", lambda m: m.group(1) + esc(r["h1"]).replace("&#x27;", "'") + m.group(2), h, count=1, flags=re.S)
    if h != o:
        open(p, "w", encoding="utf-8").write(h); changed += 1; print("updated", page)
# Vineyard pages: the estate's own site always wins the click for its name, so our
# title has to offer what theirs doesn't: an independent visitor guide (1 Dec 2026).
# Only rewrites the old generated pattern; hand-picked titles above are left alone.
def set_title(h, t):
    t = esc(t).replace("&#x27;", "'")
    h = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", h, count=1, flags=re.S)
    for prop in ('property="og:title"', 'name="twitter:title"'):
        h = re.sub(r'(<meta[^>]*content=")[^"]*("[^>]*' + re.escape(prop) + ')', lambda m: m.group(1) + t + m.group(2), h)
        h = re.sub(r'(<meta[^>]*' + re.escape(prop) + r'[^>]*content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), h)
    return h
vdir = os.path.join(root, "v"); vchanged = 0
for f in sorted(os.listdir(vdir)) if os.path.isdir(vdir) else []:
    if not f.endswith(".html") or ("v/" + f) in rules: continue
    p = os.path.join(vdir, f); h = open(p, encoding="utf-8").read()
    m = re.search(r"<title>(.*?)</title>", h, re.S)
    if not m: continue
    old = html.unescape(m.group(1)).strip()
    mm = re.match(r"^(.*?): tours & tastings(?: in (.*))?$", old)
    if not mm: continue
    name, county = mm.group(1), mm.group(2)
    for cand in ([f"{name}, {county}: Tours, Tastings & Visitor Guide"] if county else []) + \
                [f"{name}: Tours, Tastings & Visitor Guide", f"{name}: Visitor Guide"]:
        if len(cand) <= 60: break
    open(p, "w", encoding="utf-8").write(set_title(h, cand)); vchanged += 1
print(changed, "pages updated;", vchanged, "vineyard titles set to the visitor-guide pattern")
