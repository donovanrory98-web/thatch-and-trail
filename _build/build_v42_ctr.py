"""v42 (1 Dec 2026): push the "nearly on page 1" pages.
Search Console (18 Nov to 1 Dec) shows these pages at average positions 7 to 12
for searches people actually make. Titles and descriptions now say what the
searcher is looking for (place, county, tours, opening, prices), using only
facts already on each page. Footer gains links to the county pages that rank
50 to 90, so every page on the site points at them."""
import json, os, re, subprocess, datetime
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = os.path.join(ROOT, "site")
OV = os.path.join(ROOT, "tools", "seo_overrides.json")
TODAY = datetime.date(2026, 12, 1).isoformat()

new = {
  "v/brecks-vineyard.html": {
    "title": "Brecks Vineyard, Norfolk: Cellar Door, Tours & Tastings",
    "description": "Visiting Brecks Vineyard in the Norfolk Brecks: a weekday cellar door, Slow Sundays, last-Friday evenings in the barn and in-depth tastings.",
    "why": "'brecks vineyard' 72 impr pos 9.2, 'brecks vineyard norfolk' pos 8 (GSC 18 Nov-1 Dec)"},
  "v/brabourne-vineyard.html": {
    "title": "Brabourne Vineyard, Kent: Visiting, Private Tours & Stays",
    "description": "Planning a visit to Brabourne Vineyard near Ashford? It runs private tours for your group only, with Fig Cottage to stay in and animals to meet.",
    "why": "'brabourne vineyard open day' 33 impr pos 8.3; page answers how visits work"},
  "v/beacon-down-vineyard.html": {
    "title": "Beacon Down Vineyard, Heathfield: Tours, Café & Shop",
    "why": "'beacon down vineyard' pos 9.8"},
  "v/bluestone-vineyard.html": {
    "title": "Bluestone Vineyard, Salisbury: Opening Hours & Tours",
    "why": "'bluestone vineyard' pos 10.1; page has confirmed opening hours"},
  "v/black-chalk.html": {
    "title": "Black Chalk Vineyard: Tours, Prices & Lunch, Test Valley",
    "description": "Black Chalk in Hampshire's Test Valley is open seven days a week: a £35 winter tour and tasting with lunch, summer public tours and Friday Night Lates.",
    "why": "'black chalk vineyard prices' 13 impr pos 11.2; page lists tour prices"},
  "v/chapel-down-winery.html": {
    "title": "Chapel Down Winery, Tenterden: Tours, Tasting & Shop",
    "why": "'chapel down winery' and 'chapel down wine tasting' pos 28-29"},
  "v/court-garden-vineyard.html": {
    "title": "Court Garden Vineyard, Ditchling: Tours & Wine Tasting",
    "why": "'court garden sparkling wine' pos 17.7; tour questions pos 5-7"},
  "trail/horsham-arun-valley.html": {
    "h1": "Horsham vineyards & the Arun Valley",
    "why": "'horsham vineyard' 42 impr pos 10.7, 'wine tasting horsham' pos 12: H1 now says it"},
}

ov = json.load(open(OV, encoding="utf-8"))
for k, v in new.items():
    ov.setdefault(k, {}).update(v)
json.dump(ov, open(OV, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
subprocess.run(["python3", os.path.join(ROOT, "tools", "apply_seo.py")], check=True)

# Footer: county pages that rank badly get a sitewide link
OLD = '<li><a href="/kent/">Kent vineyards</a></li>'
ADD = (OLD + '<li><a href="/east-sussex/">East Sussex vineyards</a></li>'
       '<li><a href="/surrey/">Surrey vineyards</a></li>'
       '<li><a href="/hampshire/">Hampshire vineyards</a></li>'
       '<li><a href="/southwest/">Somerset, Devon &amp; the South West</a></li>')
n = 0
for d, _, fs in os.walk(SITE):
    for f in fs:
        if not f.endswith(".html"): continue
        p = os.path.join(d, f); h = open(p, encoding="utf-8").read()
        if OLD in h and '/east-sussex/">East Sussex vineyards</a></li><li><a href="/surrey/"' not in h:
            open(p, "w", encoding="utf-8").write(h.replace(OLD, ADD, 1)); n += 1
print("footer updated on", n, "pages")

# Sitemap: lastmod today for the pages whose snippets changed
sm = os.path.join(SITE, "sitemap.xml"); x = open(sm, encoding="utf-8").read()
for k in new:
    loc = "https://thatchandtrail.com/" + k[:-5]
    x = re.sub(r"(<loc>" + re.escape(loc) + r"</loc><lastmod>)[^<]*", r"\g<1>" + TODAY, x)
open(sm, "w", encoding="utf-8").write(x)
