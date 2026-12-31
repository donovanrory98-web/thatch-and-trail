"""v62, 31 Dec 2026: ten Sussex pages that were still a one-line stub now carry what each vineyard's own website says; what a visit
costs on every page with a published price; January closures (they drop off by themselves through refine.py); placeholder wording gone.
Everything here was read on the vineyard's own website on 31 December 2026 unless the page already said otherwise. Safe to run again."""
import re, os, html, json, glob
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'
E = lambda s: html.escape(s, quote=False); DAY = '31 December 2026'
def rd(p): return open(f'{SITE}/{p}', encoding='utf-8').read()
def wr(p, s): open(f'{SITE}/{p}', 'w', encoding='utf-8').write(s)
B = lambda t: re.sub(r'\*(.+?)\*', r'<strong>\1</strong>', E(t))
UTM = '?utm_source=thatchandtrail.com&amp;utm_medium=referral&amp;utm_campaign=listing'
def head_text(h, title=None, desc=None):
    a, b = h.split('</head>', 1)
    if title:
        old = re.search(r'<title>(.*?)</title>', a, re.S).group(1); a = a.replace(f'<title>{old}</title>', f'<title>{E(title)}</title>').replace(f'content="{old}"', f'content="{html.escape(title)}"')
    if desc:
        assert len(desc) <= 160, (len(desc), desc); old = re.search(r'<meta content="([^"]*)" name="description"/>', a).group(1); a = a.replace(f'content="{old}"', f'content="{html.escape(desc)}"')
        for o in {old, html.unescape(old)}: a = a.replace(json.dumps(o, ensure_ascii=False), json.dumps(desc, ensure_ascii=False))
    return a + '</head>' + b

# ---------- ten stubs, rewritten. boxes: (label, heading, text with *bold*). facts: At-a-glance rows
S = {
'henners-vineyard': dict(url='https://www.henners.com/visit', btn='Book a tour at Henners', title='Henners Vineyard: Tours, Prices & Opening Times', desc='Henners at Herstmonceux: £29 tours with five wines, a cellar door from Thursday to Sunday, dogs welcome, and when it reopens in January 2027.',
  hook='Sparkling wine at Herstmonceux, five miles from the sea. £29 tours with five wines, and a cellar door with a terrace over the Pevensey Levels.', lead='Drop in for a glass from Thursday to Sunday, or book a Saturday tour. You can do both.',
  boxes=[('Opening', 'Thursday to Sunday in winter', '*Thursday and Sunday 11am to 4pm, Friday and Saturday 11am to 5pm.* It stays open later from April to September, when food trucks visit. No booking needed for a drink.'), ('Tours', 'Ninety minutes and five wines', 'A walk through the vines, a look round the winery, then *five wines*, sparkling first. *£29 a person*, at 11am or 12pm. Winter tours run on Saturdays, and on Sundays too the rest of the year. Over-18s only.'), ('Food', 'Cheese or charcuterie with a tour', 'Add a board when you book: *£80 for two* with cheese, or *£85* with cheese and charcuterie. Allow an extra hour.'), ('Dogs and children', 'Dogs can come on the tour', 'Well-behaved dogs on leads are welcome on tours and in the tasting rooms. Children are fine at the cellar door, but *not on tours or in the winery*.')],
  go='Polegate is the nearest station, then a taxi. The postcode is *BN27 1RJ*.', faq=[('How much is a tour at Henners?', '£29 a person for an hour and a half, with five wines. Everyone pays the same, drinking or not.'), ('Can you visit Henners without booking?', 'Yes, for a glass or a bottle at the cellar door. Tours need a booking.'), ('Can you take a dog to Henners?', 'Yes, on a lead, and on the tour as well.')],
  facts=[('Where', 'Herstmonceux, East Sussex · BN27 1RJ'), ('Tours & tastings', '£29pp, 90 minutes, five wines; Saturdays in winter'), ('Opening', 'Thu 11–4, Fri–Sat 11–5, Sun 11–4 (winter)'), ('Food on site', 'Cheese and charcuterie with a tour; food trucks in summer'), ('Children', 'At the cellar door, not on tours'), ('Dogs', 'Welcome on leads, tours included'), ('Nearest station', 'Polegate, then a taxi')]),
'mountfield-winery': dict(url='https://mountfieldwinery.com/tours.html', btn='See dates at Mountfield Winery', title='Mountfield Winery: Open Days, Tastings & the Cabin', desc='Mountfield Winery near Robertsbridge: walk the vines yourself, taste three sparkling wines in the old stables, or stay in the cabin. How and when to visit.',
  hook='A family vineyard at Mountfield Court. Walk the vines yourself, then taste three sparkling wines in the old stables. There’s a cabin for two.', lead='Come on an open day and you don’t need to book. The dates for 2027 go on its events page.',
  boxes=[('Open days', 'Walk round, then taste', 'You wander the vines and the working winery *at your own pace*, then sit down to a served tasting in the restored stables. Allow *an hour and a half to two hours*. No need to book on open days. Picnics and special events do need one.'), ('The wines', 'Three sparkling wines, one with 96 points', 'Classic Cuvée, Rosé Reserve and Blanc de Blancs, all traditional method. The *Blanc de Blancs scored 96 points* at the Decanter World Wine Awards in 2026. The vines went in on a south-facing slope in 2012.'), ('Staying', 'A cabin for two', 'There’s a *cabin to rent* on the estate.'), ('With other vineyards', 'By minibus', 'The Rother Wine Triangle tour visits three vineyards with lunch, from *Rye or Robertsbridge station*. It runs from May to October and costs *£130 a person*.')],
  go='Robertsbridge station, on the line from London Charing Cross, is about eight minutes away by car. The postcode is *TN32 5JP*.', faq=[('Do you need to book Mountfield Winery?', 'Not on open days. Check its events page for dates.'), ('How long does a visit take?', 'An hour and a half to two hours, with the walk and the tasting.'), ('Can you stay at Mountfield Winery?', 'Yes, in a cabin that sleeps two.')],
  facts=[('Where', 'Mountfield Court, near Robertsbridge, East Sussex · TN32 5JP'), ('Tours & tastings', 'Self-guided walk and a served tasting, on open days'), ('Booking', 'Not needed on open days'), ('Stay on site', 'A cabin for two'), ('Nearest station', 'Robertsbridge (8 min by car)')]),
'coes-farm': dict(url='https://www.coesfarm.co.uk/whats-on/vineyard-tour', btn='Book a tour at Coes Farm', title='Coes Farm: Natural Wine Tours & Stays, East Sussex', desc='Coes Farm near Rotherfield: £25 natural wine tours from May to September, four places to stay, and an indoor pool, hot tub and sauna for guests.',
  hook='A small organic vineyard on a 500-year-old farm near Rotherfield. £25 tours in summer, natural wines, and four places to stay with an indoor pool.', lead='It’s a summer visit for tours, and an all-year one if you’re staying.',
  boxes=[('Tours', 'Selected Fridays and Saturdays', 'Tours and tastings run on *selected Fridays or Saturdays from May to the end of September*. *£25 a person.*'), ('The wines', 'Natural, and made on site', 'Seven of the farm’s 50 acres are vineyard and orchard. The wines are made in a tiny winery with wild yeast, no filtering and *no added sulphur*. The first ones from its own grapes were picked in 2025.'), ('Staying', 'A cottage, a studio and two huts', '*The Granary* is a one-bedroom cottage by the pond and *The Orangery* a studio with a terrace. *Pigeon Hole* is a shepherd’s hut in the woods, and *The Sett* another with a view of the vines. Guests can use the *indoor pool, hot tub, sauna, games room and tennis court*.'), ('Swimming', 'You can hire the pool', 'An hour in the heated saltwater pool is *£12 a person*. Over-18s only, because it’s deep.')],
  go='Uckfield is about 20 minutes away by car. The postcode is *TN6 3RU*.', faq=[('How much is a tour at Coes Farm?', '£25 a person, from May to September.'), ('Can you stay at Coes Farm?', 'Yes. There’s a cottage, a studio and two shepherd’s huts, and guests share the pool, hot tub and sauna.'), ('Is Coes Farm organic?', 'Yes. The vineyard is organic and the wines are made with no added sulphur.')],
  facts=[('Where', 'Dewlands Hill, Rotherfield, East Sussex · TN6 3RU'), ('Tours & tastings', '£25pp, selected Fri or Sat, May–Sep'), ('Stay on site', 'Cottage, studio and two shepherd’s huts; indoor pool'), ('Swimming', '£12pp an hour, over-18s'), ('Nearest station', 'Uckfield (20 min by car)')]),
'blackdown-ridge-estate': dict(url='https://www.blackdownridge.co.uk/', btn='Visit Blackdown Ridge’s website', title='Blackdown Ridge Estate: How to Visit, West Sussex', desc='Blackdown Ridge, a vineyard and winery in the Sussex Weald near Haslemere. Visits are by arrangement: how to book, open days and how to find it.',
  hook='Vines and a winery on high ground in the Sussex Weald near Haslemere. Tours and tastings by arrangement, and open days with wine at trade prices.', lead='Don’t just turn up. Tours and tastings are by arrangement only.',
  boxes=[('Tours and tastings', 'Arrange it first', 'Email or ring to book a *tour or tasting*. There are also *open days*, when you can buy the wines at wholesale prices.'), ('The winery', 'Built for 30,000 bottles', 'The first vines went in in 2010. The winery on site makes *still and sparkling wine*, with Kieron Atkinson as winemaker.')],
  go='It says itself that it’s *tricky to find*, so use the directions on its website and not a sat nav. Haslemere is the nearest station, about 15 minutes away by car.', faq=[('Can you visit Blackdown Ridge without booking?', 'No. Contact the vineyard first, or go to an open day.'), ('Where is Blackdown Ridge?', 'Near Haslemere, on the West Sussex side. Follow the directions on its website, because sat navs get it wrong.')],
  facts=[('Where', 'Near Haslemere, West Sussex'), ('Tours & tastings', 'By arrangement; open days too'), ('Planted', '2010'), ('Nearest station', 'Haslemere (15 min by car)')]),
'albourne-estate': dict(url='https://albourneestate.co.uk/visit-us/', btn='See dates at Albourne Estate', title=None, desc=None, keep_desc=True,
  hook='A family vineyard eight miles from Brighton, with a tour that ends in Sussex wine and cheese, and a tasting room open at weekends from May to September.', lead='A summer visit for most people. The tasting room is shut for the winter, though private tours carry on all year.',
  boxes=[('Tasting Room', 'Weekends, May to September', 'Open *11am to 5pm on Saturdays and Sundays*, from early May until the end of September. You can collect wine you’ve ordered online from Monday to Friday all year.'), ('Tours', 'With Sussex wine and cheese', 'The tour ends with a wine and cheese tasting. It’s sold for two, from *£64*. Dates for 2027 come out in January. Over-18s, and the ground is rough, so wear sensible shoes.'), ('On your own', 'The Vineyard Trail', 'Pick up a map from the Tasting Room and walk round for nothing.'), ('In winter', 'Private tours only', 'Private tours and tastings run *all year* if you ask.')],
  go='Hassocks is the nearest station, about ten minutes by car. The postcode is *BN6 9DX*.', faq=[('Is Albourne Estate open in winter?', 'The Tasting Room isn’t. It’s closed until spring. You can still arrange a private tour or collect an online order on a weekday.'), ('Can you walk round Albourne on your own?', 'Yes, on the Vineyard Trail, when the Tasting Room is open.')],
  facts=[('Where', 'Shaves Wood Lane, Albourne, West Sussex · BN6 9DX'), ('Tours & tastings', '11am and 2pm most Saturdays, May–September; 2pm Sundays in July and August'), ('Tasting Room', 'Sat–Sun 11am–5pm, May–September'), ('Self-guided walk', 'Free, with a map'), ('Nearest station', 'Hassocks (10 min by car)')]),
'ashling-park-estate': dict(url='https://ashlingpark.co.uk/book/', btn='Book at Ashling Park', title='Ashling Park Estate: Tours, Lunch, Gin & Lodges', desc='Ashling Park near Chichester: £25 tours with five tastings, a café open every day, Sunday roasts, gin-making and lodges among the vines.',
  hook='A vineyard near Chichester where you can fill a weekend: a £25 tour with five tastings, a café every day, Sunday roasts, gin-making and lodges.', lead='You can walk in for coffee any day. Book for the tour, the restaurant and the gin.',
  boxes=[('Tours', 'Thursday to Sunday, £25', '*Ninety minutes and five tastings*: still wine, a classic cuvée, a rosé, a blanc de blancs and a splash of Pinot Noir gin. You go out into the vines, then into the Experience Room. *No under-18s.*'), ('Café', 'Every day, no booking', '*Monday to Friday 9am to 3pm, weekends 9am to 4pm.*'), ('Restaurant', 'Lunch Thursday to Sunday', 'Lunch is from *12 to 3pm, Thursday to Sunday*, with a choice of two roasts on Sundays. Dinner is on *Thursday, Friday and Saturday from 6pm*. The balcony looks over the vines, and the meat comes from a farm less than a mile away.'), ('Gin and cocktails', 'On Saturdays', 'The gin class lasts about three hours and you leave with *two bottles of your own recipe*. The cocktail class is at 5pm, an hour, *£80 a couple*.'), ('Staying', 'Lodges', 'Five lodges among the vines, so nobody has to drive.')],
  go='Nutbourne is the nearest station, about eight minutes away by car. The postcode is *PO18 9DJ*.', faq=[('Can you eat at Ashling Park without doing a tour?', 'Yes. The café is open every day and doesn’t take bookings. Book the restaurant for lunch or dinner.'), ('Can children go on the tour?', 'No. Tours are for over-18s, and it may ask for proof of age.')],
  facts=[('Where', 'West Ashling, near Chichester, West Sussex · PO18 9DJ'), ('Tours & tastings', '£25pp, 90 minutes, five tastings; Thu–Sun'), ('Food on site', 'Café daily; restaurant Thu–Sun, dinner Thu–Sat'), ('Stay on site', 'Five lodges'), ('Gin-making', 'Saturdays, about three hours'), ('Weddings', 'Yes'), ('Nearest station', 'Nutbourne (8 min by car)')]),
'bluebell-vineyard-estate': dict(url='https://bluebellwines.com/pages/visit-us', btn='Plan a visit to Bluebell', title='Bluebell Vineyard: Free Trails, Tours & Opening Times', desc='Bluebell Vineyard near Uckfield: three free woodland and vineyard trails, a tasting room from Thursday to Sunday, £25 tours, and bluebells in spring.',
  hook='Three free trails through vines and bluebell woods on the edge of Ashdown Forest, a tasting room from Thursday to Sunday, and tours from £25.', lead='One of the easiest in Sussex to drop in on. The trails need no booking and the tasting room pours by the glass.',
  boxes=[('Walks', 'Three trails, no booking', 'They take from *15 minutes to an hour*, start at the Tasting Room and are signposted. Open every day in the growing season. *Children are welcome, and dogs on leads.* It can be muddy.'), ('Tasting Room and Cellar Door', 'Thursday to Sunday', '*Thursday and Friday 11am to 4pm, Saturday and Sunday 11am to 5pm.* Have a self-guided tasting, or a glass on the terrace over the vines and the lake.'), ('Tours', 'Guided, from £25', 'Tours of the vineyard and winery with a tasting, booked ahead. *Over-18s only.*'), ('In spring', 'Bluebells', 'The woods are carpeted with them, which is where the name comes from.'), ('Staying', 'On the estate', 'There’s one place to stay in the grounds, booked through Airbnb.')],
  go='Haywards Heath station is about *15 minutes by taxi*. The Bluebell Railway and Sheffield Park are close by.', faq=[('When is Bluebell Vineyard open?', 'The Tasting Room is open from Thursday to Sunday. The vineyard and woods are normally open every day.'), ('Can you take a dog to Bluebell Vineyard?', 'Yes, on a lead.'), ('Do you have to pay to walk round?', 'No. The three trails are free and you don’t need to book.')],
  facts=[('Where', 'Furners Green, near Uckfield, East Sussex'), ('Tours & tastings', 'Tours from £25, pre-booked; tastings Thu–Sun'), ('Opening', 'Thu–Fri 11am–4pm, Sat–Sun 11am–5pm'), ('Walks', 'Three free trails, 15 minutes to an hour'), ('Stay on site', 'One, through Airbnb'), ('Children', 'Welcome on the trails; tours are 18+'), ('Dogs', 'Welcome on leads'), ('Nearest station', 'Haywards Heath (15 min taxi)')]),
'highweald-wine-estate': dict(url='https://highwealdwine.com/pages/tours-tastings', btn='Book a tour at Highweald', title='Highweald Wine Estate: Garden Bar, Tours & Prices', desc='Highweald near Haywards Heath reopens on 5 March 2027: a garden bar over the vines from Friday to Sunday, £25 tours, picnics and dogs welcome.',
  hook='A garden bar over 63 acres of vines near Haywards Heath, where you can bring a picnic. Tours from £25. Reopens on 5 March 2027.', lead='Closed for the winter. From 5 March 2027 you can turn up from Friday to Sunday and find a table.',
  boxes=[('Garden Bar', 'Friday to Sunday, 11am to 5pm', 'From *5 March 2027*. It doesn’t take bookings, so find a spot. There’s *no restaurant, and picnics are welcome*. Drink by the glass or the bottle.'), ('Tours', '£25, or £35 with the winemaker', '*Ninety minutes with four wines for £25*: the vines, the winery and how the bubbles get in. The longer one is *two hours with the winemaker and cheese, £35*. Fridays, Saturdays, Sundays and bank holidays.'), ('Dogs', 'Welcome', 'The estate says it’s dog friendly.'), ('Cellar door', 'Cheaper than online', 'Some wines are only sold here, and the prices are lower than on the website.')],
  go='Haywards Heath is the nearest station. The postcode is *RH17 5JB* and the car park is free.', faq=[('When does Highweald reopen?', 'On 5 March 2027, Friday to Sunday, 11am to 5pm.'), ('Is there food at Highweald?', 'No restaurant, but you can bring a picnic to the garden bar.'), ('How much is a tour at Highweald?', '£25 for 90 minutes with four wines, or £35 for two hours with the winemaker and cheese.')],
  facts=[('Where', 'Deak’s Lane, Haywards Heath, West Sussex · RH17 5JB'), ('Tours & tastings', 'From £25; garden bar Fri–Sun 11am–5pm, from 5 March 2027'), ('Food on site', 'No restaurant; bring a picnic'), ('Dogs', 'Welcome'), ('Weddings', 'Yes'), ('Parking', 'Free'), ('Nearest station', 'Haywards Heath')]),
'kingscote-estate': dict(url='https://kingscoteestate.com/pages/tours-and-tastings', btn='Book a tour at Kingscote', title='Kingscote Vineyard: Tours, Lunch, Walks & Stays', desc='Kingscote near East Grinstead: open every day from 10am, hot food in the Tithe Barn, £25 tours from Friday to Sunday, and under-12s go free.',
  hook='A 150-acre estate beside the Bluebell Railway. Open every day, with lunch in a 14th-century barn, a walking trail and £25 tours that children can join.', lead='Open 10am to 5pm, seven days a week, and you don’t need to book unless you want a tour.',
  boxes=[('Food', 'The Tithe Barn, every day', 'Hot food from *10am to 3pm* and drinks until 5pm. No bookings.'), ('Tours', 'Friday to Sunday, £25', '*Ninety minutes and five wines*, starting with a glass in your hand among the vines and finishing in the winery. Add a cream tea (*£33*) or lunch (*£40*).'), ('Children', 'Under-12s go free on tours', 'From 13 to 17 there’s a lower price. The estate does warn that it’s pitched at adults.'), ('Tastings', 'Just ask', 'You can have an impromptu tasting on any day.'), ('Walks and fishing', 'Round the lakes', 'There’s a walking trail and fishing lakes on the estate.'), ('Staying', 'The Coach House', 'You can rent it for a night or longer.')],
  go='East Grinstead is the nearest station. Parking is free.', faq=[('Is Kingscote open every day?', 'Yes, from 10am to 5pm. Hot food is served from 10am to 3pm.'), ('Can children go on a Kingscote tour?', 'Yes. Under-12s are free and there’s a lower price from 13 to 17.'), ('Do you need to book Kingscote?', 'Only for a tour. The barn and tastings are walk-in.')],
  facts=[('Where', 'Near East Grinstead, West Sussex'), ('Tours & tastings', '£25pp, 90 minutes, five wines; Fri–Sun'), ('Opening', 'Every day, 10am–5pm'), ('Food on site', 'Tithe Barn, hot food 10am–3pm'), ('Children', 'Welcome on tours; under-12s free'), ('Stay on site', 'The Coach House'), ('Weddings', 'Yes'), ('Nearest station', 'East Grinstead')]),
'upperton-vineyards': dict(url='https://www.uppertonvineyards.co.uk/tours-events/', btn='Visit Upperton’s website', title='Upperton Vineyards: Shop Hours & Private Tours', desc='Upperton Vineyards near Petworth: a shop open on Fridays and Saturdays, and £15 private tours with the owner for ten or more on the Downs.',
  hook='A family sparkling wine vineyard near Petworth, with a view of the South Downs. The shop opens on Fridays and Saturdays, and groups can book the owner for a tour.', lead='Good for a group. Get ten people together and the owner, Andy Rogers, shows you round himself.',
  boxes=[('Shop', 'Friday and Saturday, 10am to 5pm', 'You can taste before you buy. Ring if you’d like to come on another day.'), ('Private tours', 'Ten people or more, £15', '*Forty-five minutes to an hour* with the owner, then *two sparkling wines on the terrace*. Ask about a cheese and cracker platter to finish.')],
  go='Pulborough is the nearest station, about 15 minutes by car.', faq=[('Can two people tour Upperton?', 'Not on their own. Private tours need at least ten. You can visit the shop on Fridays and Saturdays.'), ('How much is a tour at Upperton?', '£15 a person for a private group, with two sparkling wines.')],
  facts=[('Where', 'Near Petworth, West Sussex'), ('Tours & tastings', 'Private groups of 10+, £15pp'), ('Shop', 'Fri–Sat 10am–5pm'), ('Nearest station', 'Pulborough (15 min by car)')]),
}
def stub(slug, d):
    p = f'v/{slug}.html'; h = rd(p); i = h.index('<div class="cols">'); j = h.index('</article>', i); old = h[i:j]
    trail = re.search(r'<div><dt>Trail</dt><dd>.*?</dd></div>', old, re.S); also = re.search(r'<div class="sec"><h2>Also (?:on|in).*?</ul></div>', old, re.S); cost = re.search(r'<div class="sec"><h2>What it costs</h2>.*?</p></div>', old, re.S)
    boxes = ''.join(f'<div class="estate-answer"><span>{E(a)}</span><h3>{E(b)}</h3><p>{B(c)}</p></div>\n' for a, b, c in d['boxes'])
    faq = ''.join(f'<div class="fq"><h3>{E(q)}</h3><p>{E(a)}</p></div>' for q, a in d['faq'])
    facts = (trail.group(0) if trail else '') + ''.join(f'<div><dt>{E(k)}</dt><dd' + (' class="mono"' if k == 'Nearest station' else '') + f'>{E(v)}</dd></div>' for k, v in d['facts'])
    new = (f'<div class="cols">\n<div>\n<div class="sec">\n<h2>The visit</h2>\n<p class="verified-lead">{E(d["lead"])}</p>\n{boxes}<div class="visit"><div class="lbl">Getting there</div><p>{B(d["go"])}</p></div>\n'
           f'<a class="btn" href="{d["url"]}{UTM}" rel="noopener">{E(d["btn"])} →</a>\n<p class="wsrc" style="margin-top:12px">From {E(re.sub("<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S).group(1)).replace("&amp;", "&"))}’s own website, read on {DAY}.</p>\n</div>\n<div class="sec">\n<h2>Common questions</h2>\n{faq}\n</div>\n</div>\n<div>\n<div class="sec">\n<h2>At a glance</h2>\n<dl class="facts">{facts}</dl>\n</div>\n'
           + (cost.group(0) + '\n' if cost else '') + (also.group(0) + '\n' if also else '') + '</div>\n</div>\n')
    h = h[:i] + new + h[j:]; h = re.sub(r'(<p class="lhook">).*?(</p>)', lambda m: m.group(1) + E(d['hook']) + m.group(2), h, count=1, flags=re.S)
    wr(p, head_text(h, d['title'], d['desc'])); return d['hook']
hooks = {k: stub(k, d) for k, d in S.items()}

# ---------- short lines on cards across the site
n = 0
for f in glob.glob(SITE + '/**/*.html', recursive=True):
    h0 = h = open(f, encoding='utf-8').read()
    for k, t in hooks.items():
        short = t if len(t) < 175 else t[:t.rfind('.', 0, 175) + 1]
        h = re.sub(r'(<a class="card"[^>]*href="/v/' + k + r'">(?:(?!</a>).)*?<p class="chook">).*?(</p>)', lambda m: m.group(1) + E(short) + m.group(2), h, flags=re.S)
        h = re.sub(r'(<a href="/v/' + k + r'">[^<]*</a></h3><p class="vc-town">[^<]*</p><p class="vc-hook">).*?(</p>)', lambda m: m.group(1) + E(short) + m.group(2), h, flags=re.S)
    if h != h0: open(f, 'w', encoding='utf-8').write(h); n += 1
print('pages with new card lines', n)

# ---------- opening hours that had gone out of date. Each pair is (what the page said, what the vineyard's website says now)
def fix(slug, pairs, hook=None, desc=None, title=None):
    p = f'v/{slug}.html'; h = rd(p)
    for a, b in pairs:
        if a in h and not (b and b in h and a in b): h = h.replace(a, b)
        else: assert b in h, (slug, a[:90])
    if hook: h = re.sub(r'(<p class="lhook">).*?(</p>)', lambda m: m.group(1) + E(hook) + m.group(2), h, count=1, flags=re.S)
    wr(p, head_text(h, title, desc) if (title or desc) else h)
def glance(slug, rows):
    p = f'v/{slug}.html'; h = rd(p)
    for k, v in rows.items():
        pat = re.compile(r'(<div><dt>' + re.escape(E(k)) + r'</dt><dd[^>]*>).*?(</dd></div>)', re.S)
        if pat.search(h): h = pat.sub(lambda m: m.group(1) + E(v) + m.group(2), h, count=1)
        else: h = re.sub(r'(<dl class="facts">(?:(?!</dl>).)*)(</dl>)', lambda m: m.group(1) + f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' + m.group(2), h, count=1, flags=re.S)
    wr(p, h)
W = 'From their website'; C = 'Confirmed by the estate'; ea = lambda lab, hd, t: f'<div class="estate-answer"><span>{lab}</span><h3>{hd}</h3><p>{t}</p></div>'
fix('bailey-hills', [
  ('Bailey Hills is an easy one from London or Cambridge: tours run all year, and Friday opening runs into the evening.', 'Bailey Hills is an easy one from London or Cambridge. In summer it stays open until 9pm, and food vans come on Fridays.'),
  (ea(C, 'Opening hours', 'In winter: <strong>Friday 11am to 9pm</strong> and <strong>Saturday 11am to 5pm</strong>. In summer, longer hours on Saturdays, and <strong>Thursdays</strong> too. There are also <strong>ticketed special events</strong> through the year.'), ea(W, 'Opening hours in 2027', '<strong>February to April: Saturday 11am to 5pm.</strong> May to September: <strong>Thursday, Friday and Saturday, 11am to 9pm</strong>. You can turn up without a ticket.')),
  (ea(C, 'Tours all year', 'The <strong>Vineyard Tour &amp; Sparkling Wine Tasting</strong> runs <strong>all year on Fridays and Saturdays at 12:30pm and 3pm</strong>.'), ea(W, 'Tours, £25', 'A walk among the vines, a look at the winery and a sparkling wine tasting, for <strong>£25 a person</strong>. Tours go ahead in the rain, and you book online.') + '\n' + ea(W, 'Children and dogs', 'Children are welcome, though it says tours and tastings are really for adults. <strong>Dogs on leads</strong> are fine outside, but not in the winery or visitor centre.')),
  ('When are Bailey Hills’ tours?</h3><p>All year on Fridays and Saturdays at 12:30pm and 3pm.', 'When is Bailey Hills open?</h3><p>On Saturdays from 11am to 5pm between February and April, then Thursday to Saturday from 11am to 9pm between May and September. It’s closed in January 2027.')],
  hook='A Hertfordshire vineyard a short taxi from Bishop’s Stortford, with £25 tours and sparkling tastings, summer evenings until 9pm and food vans on Fridays.', desc='Bailey Hills near Bishop’s Stortford: £25 tours with a sparkling tasting, 2027 opening hours, summer evenings until 9pm, dogs, children and how to get there.')
glance('bailey-hills', {'Open': 'Sat 11am–5pm, Feb–Apr; Thu–Sat 11am–9pm, May–Sep', 'Tours': '£25pp, booked online', 'Dogs': 'On leads outside', 'Children': 'Welcome'})
fix('lyme-bay-winery', [
  ('Lyme Bay is a weekday-and-Saturday visit; in January to March the cellar door opens Monday to Friday only.', 'Lyme Bay is a weekday visit. The cellar door opens from Tuesday to Friday, and you can taste before you buy.'),
  (ea(C, 'Cellar door hours', '<strong>Monday to Saturday, 10am to 4:30pm</strong>, closed for lunch from 12:30 to 1:15, and closed on Sundays. From <strong>January to March</strong> it’s <strong>Monday to Friday only</strong>.'), ea(W, 'Cellar door hours', '<strong>Tuesday to Friday, 10am to 4:30pm</strong>, closed for lunch from 12:30 to 1:15.')),
  (ea(C, 'Gold Guided Tastings', '<strong>Fridays and Saturdays at 1:30pm, all year</strong> (Fridays only from January to March).'), ea(W, 'Gold Guided Tastings, £35', 'Generally <strong>Fridays and Saturdays at 1:30pm</strong>, depending on the season. About two and a half hours with seven wines and nibbles, for <strong>£35 a person</strong>. Book ahead.')),
  ('No. The cellar door is open Monday to Saturday, and Monday to Friday only from January to March.', 'No. The cellar door is open from Tuesday to Friday, 10am to 4:30pm, and shuts for lunch from 12:30 to 1:15.')],
  hook='An East Devon winery near Axminster making wine, mead and spirits, with a cellar door open from Tuesday to Friday and £35 guided tastings.', desc='Lyme Bay Winery near Axminster: a cellar door open from Tuesday to Friday, £35 guided tastings with seven wines, mead, spirits, and how to book.')
glance('lyme-bay-winery', {'Cellar door': 'Tue–Fri 10am–4:30pm, closed 12:30–1:15', 'Tastings': 'Gold Guided Tasting £35pp, Fri or Sat 1:30pm, booked ahead'})
fix('langham-wine-estate', [
  ('Langham’s core hours are Wednesday to Sunday, with Tuesdays added in summer; check its website for tour dates, which change next year.', 'Langham is open from Tuesday to Sunday, with lunch at Smiths Kitchen, and late on Fridays.'),
  (ea(C, 'Opening hours', 'Generally <strong>Wednesday to Sunday, 10am to 5pm</strong>, and <strong>Tuesday to Sunday from June to September</strong>. Hours vary by season, so check the website.'), ea(W, 'Opening hours', '<strong>Tuesday to Sunday, 10am to 5pm</strong>, and until <strong>9pm on Fridays</strong>. Closed on Mondays.')),
  (ea(C, 'Tours', 'Tour dates are <strong>changing next year</strong>: check the website for details.'), ea(W, 'Tours', 'Guided tours take up to 24 people and need booking online. You can also do a <strong>self-guided tour</strong> of the vines.') + '\n' + ea('WineGB Awards 2026', 'The top-scoring wine in the country', 'Its Corallian Classic Cuvée scored <strong>99 points</strong> and was named best sparkling wine. Langham was Supreme Champion for the second year running, with <a href="/guide/best-english-sparkling-wine">five gold medals for sparkling</a>.')),
  ('Generally Wednesday to Sunday, 10am to 5pm, and Tuesday to Sunday from June to September.', 'Tuesday to Sunday, 10am to 5pm, and until 9pm on Fridays. It’s closed on Mondays.')],
  hook='The Dorset estate that made 2026’s top-scoring English wine. Open from Tuesday to Sunday near Dorchester, with tours and lunch at Smiths Kitchen.', desc='Langham near Dorchester made the UK’s top-scoring wine of 2026. Open from Tuesday to Sunday, with guided and self-guided tours and lunch at Smiths Kitchen.')
glance('langham-wine-estate', {'Open': 'Tue–Sun 10am–5pm, Fri until 9pm', 'Tours': 'Guided, booked online; self-guided too'})
fix('hanwell-wine-estate', [
  (ea(C, 'Hosted Tours &amp; Tastings', '<strong>April</strong>: some Saturdays. <strong>May to September</strong>: every Friday and Saturday afternoon. <strong>October to Christmas</strong>: some Saturdays. <strong>None from Christmas to March</strong>. The estate’s pick for first-timers.'), ea(W, 'Hosted Tours &amp; Tastings, £32', 'The first of 2027 are on <strong>Saturdays 13 February, 6 March and 27 March</strong>, then every Saturday in April, and Fridays and Saturdays in May. All start at 1pm. <strong>£32 a person</strong>, and the estate’s pick for first-timers.')),
  ('From April to Christmas, most often on Friday and Saturday afternoons from May to September. There are no tours from Christmas to March.', 'Hosted tours start again on Saturday 13 February 2027 at 1pm, with two more in March. They run every Saturday in April and on Fridays and Saturdays from May.')])
glance('hanwell-wine-estate', {'Hosted tours': '£32pp, Saturdays from 13 February; Fri & Sat from May'})
fix('biddenden-vineyards', [
  (ea('The shop', 'Seasonal opening hours', 'The <strong>Vineyard Shop</strong> keeps seasonal hours. This autumn, up to 21 November, it opened <strong>Monday to Friday 9am to 5pm</strong> and <strong>Saturday 11am to 4pm</strong>, closed on Sundays. Check its website for the winter hours.'), ea('The shop', 'Weekdays only until 21 February', 'From 11 January to 21 February 2027 it’s open <strong>Monday to Friday 9am to 5pm</strong>. From 22 February to 30 April it opens on <strong>Saturdays and bank holidays too, 11am to 4pm</strong>. Closed on Sundays.'))])
glance('biddenden-vineyards', {'Shop': 'Mon–Fri 9am–5pm; Saturdays too from 22 February'})
fix('rathfinny-wine-estate', [
  (ea('No tour required', 'Cellar Door and The Hut', 'Guests can turn up for a short informal Cellar Door tasting. The al fresco Hut serves deli items, wines and hot and soft drinks.'), ea('No tour required', 'Cellar Door and The Hut', 'Turn up for a short, informal tasting. The Cellar Door is open <strong>every day from 10am to 5pm</strong>, or 4pm on Sundays from November to March. The Hut outside serves deli food, wine and hot and soft drinks.'))])
glance('rathfinny-wine-estate', {'Turn-up tasting': 'Cellar Door, every day from 10am'})

# ---------- shut in January. tools/refine.py drops each box by itself the day after
SHUT = {'bailey-hills': ('2027-01-31', 'Closed for January', 'It’s shut all month for upgrades and reopens in February.'),
 'artelium-wine-estate': ('2027-01-21', 'Closed from 1 to 21 January', 'Normal hours are back from <strong>Friday 22 January 2027</strong>.'),
 'lyme-bay-winery': ('2027-01-26', 'Closed until 26 January', 'The cellar door reopens on <strong>Wednesday 27 January 2027</strong>.'),
 'hambledon-vineyard': ('2027-01-12', 'Closed from 4 to 12 January', 'It reopens for dinner on <strong>Wednesday 13 January 2027</strong>.'),
 'kenton-park-estate': ('2027-01-18', 'Closed until 19 January', 'It reopens on <strong>Tuesday 19 January 2027</strong>.'),
 'wiston-estate': ('2027-01-07', 'Cellar Door closed until 8 January', 'It reopens on <strong>Friday 8 January 2027</strong>.'),
 'westwell-wine-estates': ('2027-01-22', 'Cellar door closed until 23 January', 'It reopens after its winter break on <strong>Saturday 23 January 2027</strong>.'),
 'rathfinny-wine-estate': ('2027-01-05', 'Cellar Door closed from 1 to 5 January', 'Usual hours are back on <strong>Wednesday 6 January 2027</strong>.'),
 'woodchurch-wine-estate': ('2027-01-13', 'Closed until 14 January', 'It reopens on <strong>Thursday 14 January 2027</strong>.')}
for slug, (until, hd, t) in SHUT.items():
    p = f'v/{slug}.html'; h = re.sub(r'<div class="estate-answer" data-until="[\d-]+"><span>This January</span>.*?</div>\s*', '', rd(p), flags=re.S)
    m = re.search(r'<h2>The visit</h2>\s*(?:<p class="verified-lead">.*?</p>|<p style="margin:0">.*?</p>)', h, re.S); assert m, slug
    wr(p, h[:m.end()] + f'\n<div class="estate-answer" data-until="{until}"><span>This January</span><h3>{hd}</h3><p>{t}</p></div>' + h[m.end():])

# ---------- what it costs, on every page with a price we've read
T = json.load(open(ROOT + '/data/tour_prices_all.json', encoding='utf-8')); K = 0
for slug, d in T['tours'].items():
    if not d.get('rows'): continue
    p = f'v/{slug}.html'; h = h0 = rd(p)
    block = ('<div class="sec"><h2>What it costs</h2><div class="priced">' + ''.join(f'<div><span class="pl">{E(a)}</span><span class="pr">{E(b[:1].upper() + b[1:])}</span></div>' for a, b in d['rows'])
             + f'</div><p class="wsrc" style="margin-top:12px">From the vineyard’s own website, checked {T["checked"]}. <a href="/guide/how-much-is-a-vineyard-tour">Compare {sum(v.get("tour", True) for v in T["tours"].values())} vineyards by price</a>.</p></div>')
    h = re.sub(r'\s*<div class="sec">\s*<h2>What it costs</h2>\s*<div class="priced">.*?</div>\s*</div>\s*(?:<p class="wsrc"[^>]*>.*?</p>\s*)?</div>', '', h, flags=re.S)
    m = re.search(r'<h2>At a glance</h2>.*?</dl>\s*</div>', h, re.S)
    if not m: print('no glance', slug); continue
    h = h[:m.end()] + '\n' + block + h[m.end():]
    if h != h0: wr(p, h); K += 1
print('price blocks written', K)

# ---------- placeholder wording, gone from every page
SWAP = [(r'<p class="gap"[^>]*>Official website being confirmed with the estate\.</p>\s*', ''), (r' ?We.re checking these details with the estate, so confirm before you travel\.', ''),
 (r'<span class="ak-pin ak-pin--o" aria-hidden="true"></span>Details being confirmed', '<span class="ak-pin ak-pin--o" aria-hidden="true"></span>From its own website'),
 (r' Their details come from each estate.s own website and are still being checked with the estates\.', ' Their details come from each estate’s own website.')]
DASH = '<td class="dash">&ndash;</td>'; n = 0
for f in glob.glob(SITE + '/**/*.html', recursive=True):
    h0 = h = open(f, encoding='utf-8').read()
    for a, b in SWAP: h = re.sub(a, b, h)
    h = re.sub(r'<td>(?:Ask the estate|Not stated|Check website|See the estate|Ask first|Being checked with the winery|2027 dates coming soon)</td>', DASH, h)
    if h != h0: open(f, 'w', encoding='utf-8').write(h); n += 1
print('pages with placeholder wording removed', n)
for slug, k in (('oastbrook-estate', 'Dogs'), ('the-b58-winery', 'Dogs'), ('the-b58-winery', '2027 events'), ('rowton-vineyard', 'Tours')):
    p = f'v/{slug}.html'; h = rd(p); h = re.sub(r'<div><dt>' + re.escape(k) + r'</dt><dd[^>]*>(?:Ask the estate|Being checked with the winery|Dates to be confirmed|2027 dates coming soon)</dd></div>', '', h); wr(p, h)
fix('the-b58-winery', [(' Its 2027 event dates aren’t fixed yet.', ''), (' The 2027 dates aren’t confirmed yet.', ''), (', and the 2027 dates are still to be confirmed.', '.')])
fix('ham-street-wines', [('Walk-in weekends only (dates TBC)', 'Walk-in weekends in summer'), ('2027 dates aren’t set yet, but Ham Street is <strong>hoping to open two weekends a month</strong>. Dates go on the website as soon as they’re fixed.', 'Ham Street hopes to open <strong>two weekends a month</strong> in 2027. It puts the dates on its website.')])
fix('rowton-vineyard', [(', and the 2027 tour and tasting dates are coming to the estate’s website soon.', '. It lists its tour and tasting days on its website.'), (', and 2027 tour and tasting dates are coming to the estate’s website soon.', ', and there are tour and tasting days listed on its website.')])
fix('rowton-vineyard', [], desc='Rowton Vineyard near Shrewsbury, run by twins: Solaris and Pinot Noir Précoce, a cellar door at Rowton Barns by appointment, and tour and tasting days.')
p = 'guide/vineyard-wedding-venues.html'; h = rd(p); h = re.sub(r'(<td>Winery, Vineyard Green, Woodland Pavilion</td><td[^>]*>[^<]*</td>)<td class="dash">&ndash;</td>', r'\1<td>Two cottages, from 2027</td>', h); wr(p, h)

# ---------- Ridgeview now closes on Tuesdays and Wednesdays (its opening hours page, read 31 December 2026)
fix('ridgeview-wine-estate', [
 ('Ridgeview is open every day and works either as a booked tour or a relaxed drop-in for a glass, a plate and a wander through the vines. Tours and tastings run all year round.', 'Ridgeview opens from Thursday to Monday, for a booked tour or a relaxed drop-in: a glass, a plate and a wander through the vines. Tours and tastings run all year round.'),
 ('<span>Open every day</span>', '<span>Thursday to Monday</span>'),
 ('For a relaxed taste, drop into the Winery Shop cellar door — no booking needed.', 'For a relaxed taste, drop into the Cellar Door between <strong>10am and 4pm</strong>. You don’t need to book. It’s closed on Tuesdays and Wednesdays.'),
 ('Following a renovation in October, The Rows &amp; Vine restaurant is moving into a new space <strong>upstairs above the Winery Shop</strong> for winter — likely open Thursday–Monday, with hours to be confirmed. Tours and tastings continue all year, alongside Cellar Tours and festive events.', 'The Rows &amp; Vine restaurant has moved indoors at the winery. It’s open from noon on <strong>Monday, Thursday and Friday</strong> (last sitting 3pm), <strong>Saturday</strong> (last sitting 7.30pm) and <strong>Sunday</strong> (last sitting 5pm). Tours and tastings carry on all year.'),
 ('Drop-in tastings in the Winery Shop need no booking. The restaurant moves upstairs above the Winery Shop for winter after an October renovation.', 'Drop-in tastings at the Cellar Door need no booking, from Thursday to Monday between 10am and 4pm. The restaurant is indoors at the winery for the winter.')],
 hook='A Sussex sparkling house whose wines have been poured at royal banquets, open from Thursday to Monday, with a roof terrace looking over the Chardonnay vines to the South Downs beyond.')
glance('ridgeview-wine-estate', {'Open': 'Thu–Mon 10am–4pm; closed Tue and Wed', 'Food on site': 'The Rows & Vine, Thu–Mon from noon'})
h = rd('sussex/index.html'); h0 = h
h = h.replace('Open every day, tours all year (18+), drop-in tastings at the Winery Shop, a free 30-minute self-guided vineyard walk and free parking with EV bays.', 'Open from Thursday to Monday, with tours all year (18+), drop-in tastings at the Cellar Door, a free 30-minute vineyard walk and free parking with EV bays.')
h = h.replace('A Sussex sparkling house poured at royal banquets, open every day, with a rooftop restaurant and a free self-guided walk through the vines.', 'A Sussex sparkling house poured at royal banquets, open from Thursday to Monday, with a restaurant over the vines and a free self-guided walk.')
if h != h0: wr('sussex/index.html', h)
for f in glob.glob(SITE + '/**/*.html', recursive=True):
    h0 = h = open(f, encoding='utf-8').read()
    h = re.sub(r'(href="/v/ridgeview-wine-estate"[^>]*>(?:(?!</a>).)*?<p class="chook">).*?(</p>)', lambda m: m.group(1) + 'Poured at royal banquets. Open from Thursday to Monday, with tours all year, a free walk through the vines and a restaurant that looks over them.' + m.group(2), h, flags=re.S)
    if h != h0: open(f, 'w', encoding='utf-8').write(h)
h = rd('guide/vineyard-wedding-venues.html'); h = h.replace("“Ask the estate” means the estate doesn't publish a number, not that there isn't one. Guest numbers change with the layout, so confirm them for your date.", 'A dash means the estate doesn’t publish it, not that there isn’t one. Guest numbers change with the layout, so confirm them for your date.'); wr('guide/vineyard-wedding-venues.html', h)
fix('artelium-wine-estate', [('<span class="pl">Private tour</span><span class="pr">ask the estate</span>', '<span class="pl">Private tour</span><span class="pr">by quote</span>')])
