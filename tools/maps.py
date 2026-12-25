"""Draws the map pictures for Thatch & Trail and writes data/pictures.json, which tools/pictures.py reads on every deploy.

    pip install --break-system-packages pillow numpy opencv-python-headless cairocffi pyproj
    python3 tools/maps.py              redraw every page whose list of places has changed
    python3 tools/maps.py kent v/oastbrook   redraw only these pages
    python3 tools/maps.py --all        redraw everything

Pins come from the coordinates already on the site. Hills, towns, rivers and stations come from Ordnance Survey open data."""
import hashlib, html, json, math, os, re, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(HERE, "carto"))
from carto import *

ST = {"sea": "#D3DEDC", "shore": [(13, "#D9E3E0"), (8, "#E0E8E4"), (3.6, "#EAEFEA")],
      "ramp": [(0, "#F6EFDF"), (35, "#F1E8D0"), (90, "#E6DDBB"), (170, "#D6CFA2"), (300, "#C6B98C"), (600, "#B9A27E"), (1000, "#CBBBA2")],
      "relief": .95, "shadow": "#6b5a3a", "glow": 42, "coast": "#9AA79C", "river": "#A9C0C3", "edge": "#7A6A4C", "wash": "#F6F0E2",
      "paper": "#FFFDF8", "halo": "#FBF5E6", "town": "#575142", "town2": "#857B66", "ink": "#2C2A24", "sub": "#6B6154", "title": "#6B2234",
      "pin": "#6B2234", "pinline": "#FFFAF0", "rail": "#3E5B66",
      "f_town": ("karla-600", "karla-500"), "f_pin": "karla-700", "f_num": "karla-800", "f_title": "fraunces-600", "f_sub": "karla-500"}
CRED = "thatchandtrail.com. Contains OS data © Crown copyright 2026"
DESK, PHONE, SHARE = (1440, 700, 1.27), (800, 800, 2.1), (1200, 675, 1.62)
MI = 1609.344


# towns with a "near" page: name, latitude, longitude, miles covered (the same figures the pages were built with)
NEAR = {
    "london": ("London", 51.5074, -0.1278, 40),
    "brighton": ("Brighton", 50.8225, -0.1372, 20),
    "canterbury": ("Canterbury", 51.2802, 1.0789, 20),
    "guildford": ("Guildford", 51.2362, -0.5704, 20),
    "winchester": ("Winchester", 51.0632, -1.308, 20),
    "oxford": ("Oxford", 51.752, -1.2577, 25),
    "cambridge": ("Cambridge", 52.2053, 0.1218, 25),
    "bath": ("Bath", 51.3811, -2.359, 25),
    "bristol": ("Bristol", 51.4545, -2.5879, 25),
    "exeter": ("Exeter", 50.7184, -3.5339, 25),
    "norwich": ("Norwich", 52.6309, 1.2974, 25),
    "tunbridge-wells": ("Tunbridge Wells", 51.1324, 0.2637, 20),
    "chichester": ("Chichester", 50.8365, -0.7792, 20),
    "horsham": ("Horsham", 51.0629, -0.3259, 20),
    "maidstone": ("Maidstone", 51.2704, 0.5227, 20),
    "eastbourne": ("Eastbourne", 50.7684, 0.2903, 20),
    "hastings": ("Hastings", 50.8543, 0.5735, 20),
    "rye": ("Rye", 50.9502, 0.733, 15),
    "ashford": ("Ashford", 51.1465, 0.875, 20),
    "cardiff": ("Cardiff", 51.4816, -3.1791, 25),
    "cheltenham": ("Cheltenham", 51.8994, -2.0783, 25),
    "hereford": ("Hereford", 52.0565, -2.716, 25),
    "reading": ("Reading", 51.4543, -0.9781, 25),
    "southampton": ("Southampton", 50.9097, -1.4044, 20),
    "ipswich": ("Ipswich", 52.0567, 1.1482, 25),
    "dorchester": ("Dorchester", 50.7154, -2.4367, 25),
    "truro": ("Truro", 50.2632, -5.051, 25),
    "plymouth": ("Plymouth", 50.3755, -4.1427, 25),
    "birmingham": ("Birmingham", 52.4862, -1.8904, 30),
    "york": ("York", 53.96, -1.0873, 30),
    "leeds": ("Leeds", 53.8008, -1.5491, 30),
    "manchester": ("Manchester", 53.4808, -2.2426, 30),
    "lewes": ("Lewes", 50.8739, 0.0088, 15),
    "arundel": ("Arundel", 50.8551, -0.553, 15),
    "dorking": ("Dorking", 51.2325, -0.3305, 15),
    "sevenoaks": ("Sevenoaks", 51.2724, 0.1909, 15),
    "petersfield": ("Petersfield", 51.004, -0.9356, 15),
    "haywards-heath": ("Haywards Heath", 50.999, -0.1063, 15),
    "tenterden": ("Tenterden", 51.0693, 0.6866, 12),
}
FARM_PLACE = {"birchington": ("Birchington-on-Sea station", 51.3777, 1.3010), "hayling island": ("Hayling Island", 50.7900, -0.9760), "wimborne": ("Wimborne Minster", 50.8000, -1.9870)}


def page_file(u):
    p = u.strip("/")
    for q in ([p + ".html", p + "/index.html"] if p else ["index.html"]):
        if os.path.isfile(os.path.join(SITE, q)): return os.path.join(SITE, q)


def estates():
    h = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    out = {}
    for x in re.findall(r'\{"s":"[a-z0-9-]+","n":.*?\}', h):
        d = json.loads(x); d["e"], d["nn"] = en(d["lat"], d["lng"]); d["full"] = d["n"]
        d["n"] = re.sub(r"\s*\(.*?\)", "", d["n"]).strip(); out[d["s"]] = d
    return out


def main_of(t):
    a = t.find("<main"); a = a if a >= 0 else t.find("<body"); b = t.find("</main>", a)
    return t[a:b if b > 0 else len(t)]


def h1(t):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", m.group(1)))).strip() if m else ""


def box_of(P, pad=.0, least=30000):
    xs = [p["e"] for p in P]; ys = [p["nn"] for p in P]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = max(x1 - x0, least), max(y1 - y0, least * .6); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return cx - w / 2 * (1 + pad), cy - h / 2 * (1 + pad), cx + w / 2 * (1 + pad), cy + h / 2 * (1 + pad)


def plan(u, E):
    """What goes on this page's map: places in page order, title, and the area to show."""
    t = open(page_file(u), encoding="utf-8").read(); m = main_of(t); H = h1(t)
    d = re.search(r'id="hub-map-data">(.*?)</script>', t, re.S)
    links = [s for s in dict.fromkeys(re.findall(r'href="(?:\.\./|/|https://thatchandtrail\.com/)?v/([a-z0-9-]+)', m)) if s in E]
    if d:
        want = [x["s"] for x in json.loads(d.group(1)) if x["s"] in E]
        slugs = [s for s in links if s in want] + [s for s in want if s not in links]
    else: slugs = links
    return {"u": u, "h1": H, "slugs": slugs, "t": t, "m": m, "hub": bool(d)}


AREA = {"/kent/": ["Kent"], "/hampshire/": ["Hampshire"], "/surrey/": ["Surrey"], "/devon/": ["Devon"], "/west-sussex/": ["West Sussex"], "/east-sussex/": ["East Sussex"],
        "/sussex/": ["West Sussex", "East Sussex"], "/thames/": ["Berkshire", "Buckinghamshire", "Oxfordshire"], "/north/": ["Yorkshire"], "/wales/": ["North Wales", "Mid and West Wales", "South Wales"],
        "/east/": ["Essex", "Suffolk", "Norfolk"]}
WORDS = [("sussex", ["West Sussex", "East Sussex"]), ("kent", ["Kent"]), ("hampshire", ["Hampshire"]), ("surrey", ["Surrey"]), ("devon", ["Devon"]), ("berkshire", ["Berkshire"]), ("suffolk", ["Suffolk"])]


def area_for(u, P):
    if u in AREA: return AREA[u]
    if u.startswith("/guide/"):
        for w in ("west-sussex", "east-sussex"):
            if w in u: return AREA["/" + w + "/"]
        for w, a in WORDS:
            if re.search(r"-" + w + r"(-|$)", u): return a
    if u in ("/midlands/", "/southwest/", "/west/"):
        return sorted({c for c in (county_of(p["e"], p["nn"]) for p in P) if c})
    return None


EVENTS = ("/guide/whats-on", "/guide/vineyard-events-this-weekend", "/guide/valentines-day-at-vineyards", "/guide/easter-at-vineyards",
          "/guide/new-year-at-vineyards", "/guide/christmas-at-the-vineyard")
# pages where the picture is only used for sharing and search, because the page is a tool or a list that needs no map
QUIET = EVENTS + ("/", "/about", "/verified", "/guide/find-a-vineyard")


def clean_title(H):
    H = H.replace(" you can visit", "").replace(" to visit", "")
    H = re.split(r"[:,]| in \d{4}", H)[0].strip()
    H = re.sub(r"^Vineyards near Haywards Heath & Ditchling$", "Haywards Heath & Ditchling", H)
    return H if len(H) <= 44 else H[:44].rsplit(" ", 1)[0]


def many(job):
    """A page that lists several vineyards."""
    u, P, H, area, centre, name = job[:6]
    n = len(P); numbered = n <= 45
    out = {"slugs": [p["s"] for p in P], "numbered": numbered, "links": [[("/" + p["h"].strip("/")) if p.get("h") else "/v/" + p["s"], p["n"]] for p in P], "quiet": u in QUIET, "events": u.startswith("/guide/whats-on-at"), "title": clean_title(H), "area": area, "near": name}
    rings = county(*area) if area else None
    for kind, (W, Ht, k) in (("desk", DESK), ("phone", PHONE), ("share", SHARE)):
        if centre:
            r = centre[2] * MI * 1.03; box = (centre[0] - r, centre[1] - r, centre[0] + r, centre[1] + r)
            room = {"desk": (.02, .03, .02, .03), "phone": (.02, .02, .02, .02), "share": (.02, .03, .02, .03)}[kind]
        else:
            box = poly_bbox(rings) if rings else box_of(P, .06)
            if rings:                                 # never cut off a pin that sits just over the county line
                b2 = box_of(P); box = (min(box[0], b2[0]), min(box[1], b2[1]), max(box[2], b2[2]), max(box[3], b2[3]))
            room = {"desk": (.05, .05, .05, .06), "phone": (.05, .05, .05, .08), "share": (.05, .06, .05, .07)}[kind]
        if n > 45 and kind != "phone" and not rings:  # the whole country, with the title beside it when shared
            room = (.05, .03, .05, .04) if kind == "desk" else (.34, .03, .02, .04)
        M = Map(box, W, Ht, ST, k, room).base()
        if M.k > 8e-4: M.rivers(1.0 if M.k > .004 else .7)
        if rings: M.focus(rings, .5, 1.5)
        else: M.edges(list(Data.get("county").values()), .7, .38)
        if centre:
            for q in {12: (6, 12), 15: (5, 10, 15), 20: (5, 10, 20), 25: (5, 15, 25), 30: (10, 20, 30), 40: (10, 20, 40)}[centre[2]]: M.ring(centre[0], centre[1], q, f"{q} miles")
        small = n > 24
        r = (8.6 if small else 10.5) if numbered else (4.6 if kind != "phone" else 4.0)
        pins = M.place_pins([{"e": p["e"], "nn": p["nn"], "n": p["n"], "num": i + 1} for i, p in enumerate(P)], r=r, numbered=numbered)
        out[kind + "_pins"] = pins
        if kind == "share":
            T = clean_title(H); sub = job[7] if len(job) > 7 else (f"{n} vineyards" if n > 1 else P[0]["n"])
            w, h = M.plate_size(T, sub, sb=30, ss=15); cn = "tl" if n > 45 and not rings else M.best_corner(w, h); M.title(T, sub, cn, sb=30, ss=15, reserve_only=True)
            sc = "bl" if cn == "br" else "br"
        else: sc = "br"
        M.scalebar(sc, reserve_only=True)
        if centre: M.ringlabels()
        if centre: M.place(centre[0], centre[1], name)
        if numbered:
            if rings: M.towns(want=7 if kind == "desk" else 5, area=rings, kinds="CT")
            else: M.towns(want=6 if kind == "desk" else 4, kinds="C")
            if kind == "desk" or (kind == "share" and n <= 12) or (kind == "phone" and n <= 7): M.name_pins(size=12.2 if small else 12.8)
            if rings: M.towns(want=10 if kind == "desk" else 4, area=rings)
            M.towns(want=9 if kind == "desk" else 4, faint=bool(rings))
        else: M.towns(want=16 if kind == "desk" else 9, kinds="C", sizes=(12.5, 11, 10), faint=True)
        M.draw_pins()
        if kind == "share": M.title(T, sub, cn, sb=30, ss=15)
        M.scalebar(sc); M.credit(CRED, corner="br" if sc == "br" else "br")
        f = {"desk": f"img/maps/{job[6]}-map.webp", "phone": f"img/maps/{job[6]}-map-phone.webp", "share": f"img/share/{job[6]}-map.jpg"}[kind]
        out[kind] = f; out[kind + "_kb"] = M.save(os.path.join(SITE, f), {"desk": 72, "phone": 70, "share": 74}[kind]) // 1024
    return u, out


STN = None


def station_near(txt, e, nn):
    """The station the page itself names, if Ordnance Survey has one of that name within 25 miles."""
    global STN
    if STN is None: STN = [(n, x * 100, y * 100) for n, x, y in Data.get("names")["stations"]]
    best = None
    for part in re.split(r"\(|,|/|;| or | and |–| to ", txt):
        q = part.strip().replace("’", "'").lower()
        if len(q) < 3: continue
        for n, x, y in STN:
            a = n.lower().replace("’", "'")
            if a == q or a == q.replace(" station", "") or a.replace("-", " ") == q.replace("-", " "):
                d = math.hypot(x - e, y - nn)
                if d < 25 * MI and (best is None or d < best[0]): best = (d, n, x, y)
        if best: break
    return best


def one(job):
    """A page about one place: where it is, its station, and the vineyards around it."""
    u, me, others, stn, H, sub, key = job
    out = {"slugs": [], "numbered": False, "station": stn[1] if stn else None, "one": me["n"], "where": sub, "county": county_of(me["e"], me["nn"]), "farm": key.startswith("farm-")}
    for kind, (W, Ht, k), wide in (("desk", (1440, 600, 1.27), 52000), ("phone", (800, 720, 2.1), 30000), ("share", SHARE, 46000)):
        if stn and math.hypot(stn[2] - me["e"], stn[3] - me["nn"]) * 2.5 > wide:
            wide = min(math.hypot(stn[2] - me["e"], stn[3] - me["nn"]) * 2.7, 90000)
        asp = Ht / W
        box = (me["e"] - wide / 2, me["nn"] - wide * asp / 2, me["e"] + wide / 2, me["nn"] + wide * asp / 2)
        M = Map(box, W, Ht, ST, k, (0, 0, 0, 0)).base().rivers(1.3)
        M.edges(list(Data.get("county").values()), .9, .42)
        v = M.view(-1200)
        near = [o for o in others if v[0] < o["e"] < v[2] and v[1] < o["nn"] < v[3] and math.hypot(o["e"] - me["e"], o["nn"] - me["nn"]) > 250]
        near.sort(key=lambda o: math.hypot(o["e"] - me["e"], o["nn"] - me["nn"]))
        x, y = M.xy(me["e"], me["nn"]); R = 15 * k
        M.take((x - R, y - R * 2.5, x + R, y + 4 * k))
        if kind == "share":
            w, h = M.plate_size(H, sub, sb=27, ss=15); M._pins = ([], [(x, y)], 0, {}, None, False)
            cn = "bl"; M.title(H, sub, cn, sb=27, ss=15, reserve_only=True)
        M.scalebar("br", reserve_only=True)
        # name of this place, next to the big pin
        f = font("karla-800", (17 if kind != "phone" else 16) * k); w, h, b = M.size(me["n"], f); spot = None
        for tx, ty in ((x + R + 5 * k, y - R * 1.6 - h / 2), (x - R - 5 * k - w, y - R * 1.6 - h / 2), (x - w / 2, y + 9 * k), (x - w / 2, y - R * 2.6 - h - 6 * k)):
            B = (tx - 3 * k, ty - 3 * k, tx + w + 3 * k, ty + h + 3 * k)
            if M.free(B): M.take(B); spot = (tx, ty); break
        if stn: M.ink(); M.stations([stn[1]], size=12.5)
        sel = []
        for o in near:                                # leave out any that would sit under the scale, the title or this pin
            px, py = M.xy(o["e"], o["nn"]); q = 8 * k
            if len(sel) < (14 if kind == "desk" else 7) and M.free((px - q, py - q, px + q, py + q)): sel.append(o)
        pins = M.place_pins([dict(o) for o in sel], r=5.2, numbered=False)
        out[kind + "_pins"] = pins; out[kind + "_links"] = [["/v/" + o["s"], o["n"]] for o in sel]
        M.towns(want=5, kinds="CT")
        M.name_pins(size=12.2 if kind != "share" else 11.5)
        if me.get("village"): M.towns(want=1, kinds="", keep=(me["village"],))
        M.towns(want=8 if kind == "desk" else 5, kinds="CT"); M.towns(want=14 if kind == "desk" else 6, kinds="V", faint=True, minbig=6000)
        M.draw_pins()
        # the big pin itself
        M.cairo_again(); c = M.c; cy = y - R * 1.45
        c.save(); c.translate(x, y); c.scale(1, .36); c.arc(0, 0, R * .55, 0, 7); c.restore(); c.set_source_rgba(0, 0, 0, .25); c.fill()
        c.move_to(x, y); c.curve_to(x - R * .35, y - R * .6, x - R, cy + R * .55, x - R, cy); c.arc(x, cy, R, math.pi, 2 * math.pi)
        c.curve_to(x + R, cy + R * .55, x + R * .35, y - R * .6, x, y); c.close_path()
        c.set_source_rgb(*rgb(ST["pin"])); c.fill_preserve(); c.set_line_width(1.8 * k); c.set_source_rgb(*rgb(ST["pinline"])); c.stroke()
        c.arc(x, cy, R * .36, 0, 7); c.set_source_rgb(*rgb(ST["pinline"])); c.fill(); M.ink()
        if spot: M.text(spot[0], spot[1], me["n"], f, ST["title"], ST["halo"], 3 * k, b)
        if kind == "share": M.title(H, sub, cn, sb=27, ss=15)
        M.scalebar("br"); M.credit(CRED)
        fn = {"desk": f"img/maps/{key}-map.webp", "phone": f"img/maps/{key}-map-phone.webp", "share": f"img/share/{key}-map.jpg"}[kind]
        out[kind] = fn; out[kind + "_kb"] = M.save(os.path.join(SITE, fn), {"desk": 70, "phone": 68, "share": 72}[kind]) // 1024
    return u, out


def village_of(ctown, cty):
    """Grid reference of the village or town a farm gives as its address, from Ordnance Survey's list of place names."""
    T = Data.get("names")["towns"]; box = None
    for part in re.split(r",| near | / |\bnear\b", ctown):
        q = part.strip().replace("’", "'").lower()
        if len(q) < 3: continue
        if q in FARM_PLACE:
            e, n = en(*FARM_PLACE[q][1:]); return [FARM_PLACE[q][0], "V", e / 100, n / 100]
        c = [t for t in T if t[0].lower().replace("’", "'") == q]
        if cty: c2 = [t for t in c if county_of(t[2] * 100, t[3] * 100) == cty or cty in str(t[6])]; c = c2 or (c if len(c) == 1 else [])
        if c:
            c.sort(key=lambda t: ("CTV".index(t[1]), -t[4])); return c[0]
    return None


def jobs():
    E = estates(); all_e = list(E.values()); J = []; note = []
    sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
    U = [u.replace("https://thatchandtrail.com", "") for u in re.findall("<loc>([^<]+)", sm)]
    fi = open(os.path.join(SITE, "farms/index.html"), encoding="utf-8").read()
    F = {a: (html.unescape(b), html.unescape(c), html.unescape(d)) for a, b, c, d in re.findall(r'href="/farms/([a-z0-9-]+)">\s*<div class="ctrail">([^<]+)</div>\s*<div class="cname">([^<]+)</div>\s*<div class="ctown">([^<]+)</div>', fi)}
    for u in U:
        if not page_file(u): continue
        if u.startswith("/v/"):
            s = u[3:]
            if s not in E or E[s]["nn"] < 5000: note.append(("off the map", u)); continue
            t = open(page_file(u), encoding="utf-8").read(); me = dict(E[s])
            m = re.search(r"<dt>(?:Nearest station|Station|By train)</dt><dd[^>]*>(.*?)</dd>", t, re.S)
            stn = station_near(html.unescape(re.sub("<[^>]+>", "", m.group(1))), me["e"], me["nn"]) if m else None
            J.append(("one", (u, me, [o for o in all_e if o["s"] != s], stn, me["n"], me["t"].replace(" / ", ", "), s)))
        elif u.startswith("/farms/") and u != "/farms/":
            s = u[7:]
            if s not in F: note.append(("not on the farms page", u)); continue
            cty, name, town = F[s]; q = village_of(town, cty)
            if not q: note.append(("no village match", u, town, cty)); continue
            me = {"s": s, "n": name, "e": q[2] * 100, "nn": q[3] * 100, "village": None}
            t = open(page_file(u), encoding="utf-8").read()
            J.append(("one", (u, me, all_e, None, name, town, "farm-" + s)))
        else:
            p = plan(u, E); area = centre = name = sub = None; P = [E[x] for x in p["slugs"]]
            if u == "/near/": P = [dict(s=k, n=v[0], h="/near/" + k, **dict(zip(("e", "nn"), en(v[1], v[2])))) for k, v in NEAR.items() if page_file("/near/" + k)]; sub = f"{len(P)} towns and cities"
            elif u == "/farms/":
                P = []
                for k, (cty, nm, town) in F.items():
                    q = village_of(town, cty)
                    if q: P.append(dict(s=k, n=nm, h="/farms/" + k, e=q[2] * 100, nn=q[3] * 100))
                sub = f"{len(P)} farms"
            elif u in ("/about", "/guide/english-vineyards-in-numbers"): P = all_e
            elif u.startswith("/guide/whats-on-at-vineyards-") or u in EVENTS:
                # the dates on these pages change every week, so the picture shows every vineyard in the area instead
                area = area_for(u, []) if u not in EVENTS else None
                P = [e for e in all_e if county_of(e["e"], e["nn"]) in area] if area else all_e
                sub = "Dates from the vineyards themselves"
            elif u == "/trail/": P = [e for e in all_e if county_of(e["e"], e["nn"]) in ("West Sussex", "East Sussex")]; area = ["West Sussex", "East Sussex"]; sub = "Seven trails"
            if u.startswith("/near/") and u != "/near/":
                v = NEAR[u[6:]]; name = v[0]; centre = en(v[1], v[2]) + (v[3],); sub = f"{len(P)} within {v[3]} miles"
            area = area or (None if centre else area_for(u, P))
            if area and not p["hub"] and u != "/trail/":   # leave out links to vineyards over the border
                P = [e for e in P if county_of(e["e"], e["nn"]) in area] or P
            P = [e for e in P if e["nn"] > 5000]          # Jersey is off the edge of Ordnance Survey's data
            if not P or (len(P) < 2 and not area) or u == "/channel-islands/": note.append(("no map for this page", u, p["slugs"])); continue
            key = (u.strip("/").replace("/", "-") or "england-and-wales") + ("" if "vineyard" in u or "trail" in u else "-vineyards")
            J.append(("many", (u, P, "Vineyards near " + name if centre else p["h1"], area, centre, name, key) + ((sub,) if sub else ())))
    return J, note


def sig(j):
    return hashlib.md5(json.dumps([j[0], [x if not isinstance(x, (list, tuple, dict)) else json.dumps(x, sort_keys=True, default=str) for x in j[1] if not (j[0] == "one" and isinstance(x, list))]], default=str).encode()).hexdigest()[:12]


def run(j):
    try: return (many if j[0] == "many" else one)(j[1]) + (sig(j),)
    except Exception as e:
        import traceback; traceback.print_exc(); return j[1][0], None, None


if __name__ == "__main__":
    a = sys.argv[1:]; J, note = jobs(); mf = os.path.join(ROOT, "data/pictures.json")
    man = json.load(open(mf)) if os.path.exists(mf) else {}
    for n in note: print("skipped:", *n)
    if "--all" not in a:
        pick = {x.strip("/") for x in a}
        J = [j for j in J if (j[1][0].strip("/") in pick or (j[1][0] == "/" and "home" in pick)) ] if pick else [j for j in J if man.get(j[1][0], {}).get("sig") != sig(j)]
    print(len(J), "pages to draw")
    with Pool(2) as p:
        for u, o, g in p.imap_unordered(run, J, chunksize=4):
            if o: o["sig"] = g; man[u] = o
    json.dump(man, open(mf, "w"), ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    print("done", len(man))
