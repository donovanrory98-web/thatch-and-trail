"""v58, 22 Dec 2026: detailed "which vineyard" pages. Facts: each estate's own website read on 22 December 2026, or what the
estate confirmed to us (already on its /v/ page). Never add a fact that isn't on one of those two."""
import re, os, html, json, glob
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SITE = ROOT + '/site'
rd = lambda p: open(f'{SITE}/{p}', encoding='utf-8').read()
def wr(p, s): open(f'{SITE}/{p}', 'w', encoding='utf-8').write(s)
E = lambda s: html.escape(s, quote=False)
CHK = '22 December 2026'
N = {}
for f in glob.glob(SITE + '/v/*.html'):
    N[os.path.basename(f)[:-5]] = html.unescape(re.sub('<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', open(f, encoding='utf-8').read(), re.S).group(1))).strip()
def L(slug, label=None): assert slug in N, slug; return f'<a href="/v/{slug}">{E(label or N[slug])}</a>'
def X(t): return re.sub(r'\[([a-z0-9-]+)(?:\|([^\]]+))?\]', lambda m: L(m.group(1), m.group(2)), t)   # [slug|label] links

FOOD = [  # slug, place, table(food, days, evenings, booking, dogs), prose, their page
 ('rathfinny-wine-estate', 'East', 'Alfriston', ('Seasonal restaurant and an outdoor wine bar', 'Dinner Wed–Sat, Sunday lunch, set lunch Fri–Sat', 'Wed–Sat', 'Book dinner and Sundays; set lunch takes walk-ins', 'Yes'),
  "The Flint Barns Dining Room does dinner from 6pm to 10pm, Wednesday to Saturday, and lunch every Sunday. New this winter is a three-course set lunch and snack menu on Fridays and Saturdays from noon, and that one takes walk-ins. On the sample winter dinner menu, starters are £10 to £14 and mains such as pork chop, lamb chump and squash orecchiette are £21 to £32, with a £24 wine flight to match. The kitchen caters for all diets if you tell them ahead. For something lighter, The Hut serves toasties and cake outside: weekends only from November to March, daily from March to October.", 'https://rathfinnyestate.com/dine/flint-barns-dining-room/'),
 ('ridgeview-wine-estate', 'East', 'Ditchling Common', ('Seasonal sharing plates, inside the winery in winter', 'Thu–Mon', 'Saturday', 'Book ahead', 'Yes'),
  "The Rows & Vine moves with the weather: indoors at the winery from autumn to spring, outside among the vines in summer. It opens at noon on Monday, Thursday and Friday (last sitting 3pm), Saturday (last sitting 7.30pm) and Sunday (last sitting 5pm). It's closed on Tuesdays and Wednesdays. Burgess Hill station is a five-minute taxi or about half an hour on foot, so it's one of the easier lunches to reach without a car.", 'https://www.ridgeview.co.uk/visit/visiting-us/the-rows-vine-restaurant/'),
 ('tillingham-estate', 'East', 'Peasmarsh, near Rye', ('À la carte restaurant, plus the Dutch Barn for pizza', 'Dutch Barn daily; restaurant Wed–Sun', 'Wed–Sun', 'Book the restaurant', 'Dutch Barn, bar and grounds'),
  "Two places to eat. The upstairs restaurant serves dinner from Wednesday to Sunday and lunch on Fridays and Saturdays, with a Sunday roast at £40 for two courses or £45 for three. The Dutch Barn is the easy option, open every day from noon to 8pm, and the bar runs from 11am to 11pm. One thing to know before you book: the restaurant doesn't take children under 12, babies included.", 'https://tillingham.com/visit/'),
 ('artelium-wine-estate', 'East', 'Streat, near Ditchling', ('Small and large plates to share', 'Fri–Sun', 'Fri and Sat', 'Book; walk-ins if there’s room', 'Yes, on a lead'),
  "Artelium Kitchen opens Friday and Saturday from noon to 10pm and Sunday from noon to 6pm, with Thursdays added in summer. Plates are built for sharing, and once a month there's a tasting menu. There's no children's menu, though children are welcome. Plumpton station is a walk of just under 30 minutes across the fields. It closes from 1 to 21 January 2027.", 'https://www.artelium.com/artelium-kitchen'),
 ('sedlescombe-organic', 'East', 'Cripps Corner, near Battle', ('Charcuterie boards, ploughman’s and snacks', 'Wed–Sun, 10am–5pm', 'No', 'No need', 'Shop, tasting room and gardens, on a lead'),
  "A café bar rather than a restaurant: charcuterie boards, ploughman's, snacks and wine by the glass, on the patio or in the tasting room, with board games to borrow. You don't need to book. The kitchen will adapt boards for vegans and vegetarians, and every wine is certified vegan.", 'https://www.sedlescombeorganic.com/pages/cafe-bar-kitchew'),
 ('beacon-down-vineyard', 'East', 'near Heathfield', ('Lunch platters, cakes and picnics', 'Tue–Sun', 'No', 'No need for the café', 'Yes'),
  "The café is open Tuesday to Saturday, 9am to 6pm, and Sunday, 10am to 5pm, a little shorter in winter. Lunch is a platter of Sussex cheeses, local charcuterie or smoked salmon. You can also order a picnic for £15 a head, with a vegetarian version, to eat with the view towards the South Downs.", 'https://www.beacondown.co.uk/vineyard-tour-tasting-picnic'),
 ('wiston-estate', 'West', 'Washington', ('À la carte lunch, six-course set dinner', 'Wed–Sun', 'Fri and Sat', 'Strongly advised', 'Courtyard'),
  "Chalk is the one to book for an occasion. It has kept its place in the MICHELIN Guide for 2026. Lunch is à la carte, Wednesday to Sunday, and dinner is a set six courses on Fridays and Saturdays only. There's coffee from 9.30am, a children's menu, step-free access throughout, and no cash. It's shut over Christmas and reopens on 9 January 2027.", 'https://www.wistonestate.com/chalk-restaurant/'),
 ('bolney-wine-estate', 'West', 'Bolney, near Haywards Heath', ('Upstairs restaurant and a daily café', 'Café daily; restaurant Wed–Sun', 'Friday', 'Restaurant yes, café no', 'Café and wine bar only'),
  "The restaurant upstairs has a balcony over the vines and opens Wednesday to Sunday from 9am, with breakfast until 11am and last food orders at 3pm. On Fridays it stays open to 10pm, last orders 8.30pm. Downstairs, the café and wine bar is open every day for sandwiches, cake and wine flights, and it's walk-in only.", 'https://bolneywineestate.com/bolney-restaurant'),
 ('tinwood-estate', 'West', 'Halnaker, near Chichester', ('Self-service small plates; Sunday roast boards', 'Every day, 9am–5.30pm', 'No', 'Only for Sunday roast', 'Yes, on a lead'),
  "The Vineyard Kitchen is open every day of the week from 9am to 5.30pm and takes no bookings: choose small plates at the counter and carry them out to the vines. The estate suggests three to five plates each. From October to April there's also a Sunday roast to share, £38 a head for two courses, at noon or 3pm. That does need booking, and it can be made vegetarian, vegan, dairy-free or gluten-free with 48 hours' notice.", 'https://www.tinwoodestate.com/eat/vineyard-kitchen/'),
 ('ashling-park-estate', 'West', 'West Ashling, near Chichester', ('Farm-to-table restaurant and a café', 'Café daily; restaurant Thu–Sun', 'Thu–Sat', 'Advised, drop-ins welcome', 'Café'),
  "The restaurant serves lunch from noon to 3pm, Thursday to Sunday, and dinner from 6pm, Thursday to Saturday, with a choice of two roasts on Sundays. The meat comes from a farm less than a mile away, and there are tables on the balcony over the vines. The Vineyard Café is the relaxed option, open every day from 9am for coffee, cheese and charcuterie boards.", 'https://ashlingpark.co.uk/restaurant/'),
 ('leonardslee-wine-estate', 'West', 'near Horsham', ('A Michelin-starred tasting menu, or a relaxed kitchen', 'Brunch Wed–Sun; dinner Wed–Sat', 'Wed–Sat', 'Interlude always; Kitchen advised', 'Most of the estate, not Interlude'),
  "Two very different meals, ten minutes apart by car. The Vineyard Kitchen at Mannings Heath does brunch from Wednesday to Sunday, afternoon tea and dinner from Wednesday to Saturday, and a Sunday roast with vegan, vegetarian and gluten-free versions. Its autumn and winter dinner is £34 for two courses or £39.50 for three. Restaurant Interlude, in the house at Leonardslee Gardens, holds a MICHELIN star and a Green Star and serves a tasting menu built on the gardens and woods around it.", 'https://shop.leonardslee.co.uk/pages/kitchen'),
 ('kinsbrook-vineyard', 'West', 'Thakeham, near Pulborough', ('Small plates, a pasta bar and a deli', 'Every day', 'No regular evenings listed', 'Thu–Sun advised; Mon–Wed walk-in', 'Yes, everywhere'),
  "Open seven days, but it changes through the week. Monday to Wednesday it's a walk-in café with breakfast and a pasta bar. Thursday to Sunday it becomes the full restaurant, with small plates grown largely in its own market garden, and roasts on Sundays. The deli downstairs does coffee and pastries any day. Dogs are welcome throughout, and there's a lift to the restaurant.", 'https://www.kinsbrookvineyard.com/visit'),
 ('kingscote-estate', 'West', 'near East Grinstead', ('Simple lunches in a restored tithe barn', 'Every day, 10am–5pm', 'No', 'Not needed', 'Shop and gardens, on a lead'),
  "Lunch and a glass of wine in the tithe barn, every day of the week, without booking. Hot food is served from 10am to 3pm. The kitchen adapts for vegans, vegetarians and allergies. The Bluebell Railway runs right beside the estate, so the two make an easy day together.", 'https://kingscoteestate.com/pages/dine-with-us'),
]
STAY = [  # slug, kind, sleeps, price/nights, dogs, prose, url
 ('rathfinny-wine-estate', 'B&B, cottage and lodge', '2 to 10', 'Packages from £299.50 for two; cottage from £750', 'Yes', "Flint Barns has ten en-suite rooms with the restaurant downstairs, so you can walk from the tasting to dinner to bed. Short-break packages, Wednesday to Sunday, start at £299.50 for two with dinner and a tour. Groups can take Rathfinny Cottage (sleeps 4, up to three dogs) or the Lodge (sleeps 10, up to four dogs) for three, four or seven nights.", 'https://rathfinnyestate.com/stay/'),
 ('tinwood-estate', 'Eight vineyard lodges', '2 each', 'See the estate', 'Yes', "Eight lodges facing west over the vines, each with a two-person jacuzzi bath, a barrel sauna and a private deck. Breakfast arrives in a hamper at 9am and can be vegan, dairy-free or gluten-free. Guests get 20% off the tour.", 'https://www.tinwoodestate.com/stay/'),
 ('tillingham-estate', 'Eleven rooms and two bell tents', '2 to 3', 'See the estate', 'Some rooms: ask first', "Eleven doubles in an old hop barn, with a farmhouse breakfast, a Roberts radio instead of a television, and a MICHELIN Key. The two bell tents open from April to September. It doesn't take children under 12.", 'https://tillingham.com/make-a-reservation/book-a-room/'),
 ('leonardslee-wine-estate', 'Vineyard hotel, or a country house', '2 per room', 'See the estate', 'Ask first', "The Vineyard Hotel has nine rooms in the woods on the wine estate, close to the Kitchen and the golf. Leonardslee House, ten minutes away by car, has ten rooms, a MICHELIN Key and a starred restaurant downstairs. Horsham station is about ten minutes by taxi.", 'https://shop.leonardslee.co.uk/pages/stay-at-leonardslee'),
 ('ashling-park-estate', 'Lodges by the vines', 'See the estate', 'See the estate', 'Ask first', "Lodges on the estate, with the restaurant, the café and gin-making sessions a stroll away. The estate puts it at about 90 minutes from London.", 'https://ashlingpark.co.uk/'),
 ('wiston-estate', 'Self-catering cottage', '2 to 4', '3, 4 or 7 nights', 'Two', "The Pump House is a cottage tucked under the South Downs with views to Chanctonbury Ring. It has a king-size bed on the mezzanine, a sofa bed and a terrace, with a wood-fired hot tub and e-bikes at extra cost. A bottle of Wiston Brut is in the fridge when you arrive.", 'https://www.wistonestate.com/visit-us/pumphouse/'),
 ('oxney-organic-estate', 'Shepherd’s huts, a house and barns', '2 to 10', 'Two-night midweek packages', 'Yes', "Two shepherd's huts among the organic vines, each with its own shower room and small kitchen, and a tour and picnic included. The Vineyard House next to them has five bedrooms and sleeps ten. The Oxney Barns, with seven more bedrooms, are a seven-mile drive away at Stone. The estate sleeps 28 in all.", 'https://www.oxneyestate.com/stay/'),
 ('oastbrook-estate', 'Unusual self-catering', 'See the estate', 'From £500 or £700 for two nights', 'Ask first', "The estate told us stays can be packaged with a tour and tasting, and quoted from £700 for two nights in the Hobbit House and from £500 in Avalon, depending on the season. Its own tip is to get up for sunrise over the vines.", 'https://oastbrook.com'),
 ('mousehall-distillery-and-vineyard', 'Converted oast house', '6', 'From £850 for three nights', 'No', "An 18th-century oast with three en-suite bedrooms, a wood-burner and a wood-fired hot tub, beside a vineyard that also distils gin. Three nights start at £850 off-peak, £1,060 in spring and October, and £1,320 from May to September. It takes guests aged 12 and over, and no pets.", 'https://www.mousehall.com/pages/stay'),
 ('kingscote-estate', 'Two-bedroom cottage', 'Two bedrooms', 'See the estate', 'Ask first', "The Coach House is a refurbished, detached two-bedroom cottage in the middle of the estate, next to the Bluebell Railway. The tithe barn serves lunch every day.", 'https://kingscoteestate.com/pages/stay-with-us'),
 ('charles-palmer-vineyards', 'Two wings of a manor', 'See the estate', 'See the estate', 'Ask first', "Two private wings of Wickham Manor, the family's 16th-century house above Winchelsea, a mile from the sea. The cellar door is on the doorstep, Wednesday to Sunday.", 'https://www.charlespalmer-vineyards.co.uk/pages/stay-with-us'),
 ('sedlescombe-organic', 'Three-bedroom house', 'Three bedrooms', 'Booked on Airbnb', 'Ask first', "The Nest is a detached house in the woods beside the UK's oldest organic vineyard. The estate says it books up well ahead.", 'https://www.sedlescombeorganic.com/pages/stay-at-sedlescombe-organic'),
 ('the-secret-vineyard', 'Lake cabin, hut or cottage', 'See the estate', 'Booked on Airbnb', 'Ask first', "A mirrored glass cabin on the lake with its own hot tub and jetty, a shepherd's hut above ancient woodland, or a cottage. The cabin and the hut come with use of the lake and sauna.", 'https://thesecretvineyard.com'),
]
TOUR = [  # price sort, slug, price, length, what, when
 (20, 'beacon-down-vineyard', '£20', '90 min', 'Led by the owners, ends with a tasting', 'Most Saturdays, more days in 2027'),
 (21, 'tinwood-estate', '£21', '90 min', 'Three sparkling wines; table kept for 2½ hours', 'Daily'),
 (23, 'charles-palmer-vineyards', '£23', 'Ask', 'Winery tour and three wines (£28 for four, £33 with cheese)', 'Wed–Sat 11am; longer tastings to Sunday'),
 (25, 'sedlescombe-organic', '£25', 'Ask', 'Tour and tutored tasting; children go along at no charge', 'Changes with the season'),
 (25.1, 'highweald-wine-estate', '£25', '90 min', 'Four wines; £35 for two hours with the winemaker and cheese', 'Fri–Sun from 5 March 2027: check dates'),
 (27.5, 'court-garden-vineyard', '£27.50', 'Morning or afternoon', 'Four sparkling wines; £37.50 with four wines and four cheeses', 'April–October'),
 (30, 'artelium-wine-estate', '£30', '1½–2 hrs', 'Vines, sculpture and three wines; dogs can come', 'Fri–Sun'),
 (30.1, 'kinsbrook-vineyard', '£30', '1½–2 hrs', 'Welcome glass, three wines and a small plate', 'Daily, 11am'),
 (30.2, 'mousehall-distillery-and-vineyard', '£30', '90 min', 'Tidebrook wines; £40 to add the spirits', 'Wed, Fri and Sat, by appointment'),
 (30.3, 'roebuck-estates', '£30 in 2027', 'Ask', 'Small groups, dogs welcome on a lead', 'May–September'),
 (30.4, 'bolney-wine-estate', '£30, or £40 Fri–Sun', '90 min up', 'Wine pairing tour and tasting; over-18s', 'Daily, book ahead'),
 (30.5, 'wiston-estate', '£30', '90 min', 'The winery and four wines, all under cover; over-18s', 'Wed–Sun, fewer in winter'),
 (32, 'albourne-estate', '£64 for two, as a voucher', '1 hr 45', 'Four wines with Sussex cheeses, 22 people at most', 'Most Saturdays, May–September; Sundays in July and August'),
 (35, 'ridgeview-wine-estate', '£35', '90 min', 'Winery, cellar and four wines; £20 for the tasting alone', 'All year'),
 (35.1, 'nutbourne-vineyard', '£35', 'Morning', 'Coffee and cake, alpacas, winery and tasting', 'Saturdays, 17 April–25 September 2027'),
 (36.5, 'leonardslee-wine-estate', '£36.50', 'Ask', 'Round the vines by electric buggy, then a tasting', 'Wed–Sun, noon (3pm too, April–October)'),
 (40, 'rathfinny-wine-estate', '£40', '1 hr 45', 'Winery and bottling hall, four wines; £30 for six wines without the tour', 'All year, times vary'),
 (40.1, 'tillingham-estate', '£40', '90 min', 'Four wines, never more than seven people', 'Daily at 11am, 2pm or 4pm'),
 (50, 'nyetimber', '£50', 'Open days', 'The only way in: there’s no cellar door', '2027 dates out in early 2027'),
]
BL = {  # one or two sentences: why you'd choose it. Used on the trail pages and the chooser.
 'nyetimber': "Go if you want to see England's best-known sparkling house and you can plan ahead. Open Day Tours at £50 are the only way in, 2026 sold out, and the 2027 dates come out early in the new year, to the newsletter first.",
 'bolney-wine-estate': "The safest choice if you haven't booked anything. The café and shop are open every day, a Cellar Door tasting starts at £20 without a tour, and the grounds are open to wander.",
 'nutbourne-vineyard': "The best walk. Pick up the illustrated map, follow the self-guided trail and climb the windmill, Monday to Saturday, 10am to 5pm. Saturday tours are £35 from 17 April 2027, and there are burger and fizz evenings on alternate Fridays from 11 June.",
 'leonardslee-wine-estate': "The one with everything: a £36.50 buggy tour round the vines, a £15 walk-in tasting flight, two restaurants and two places to sleep. Horsham station is about ten minutes by taxi.",
 'kinsbrook-vineyard': "Best with a dog, or for lunch on a Monday. Tours run every day at 11am for £30, the kitchen is open seven days, and dogs are welcome everywhere.",
 'stopham-vineyard': "A small estate near Pulborough with tours on most Saturdays. We haven't confirmed the details with the owners yet, so check their site before you set off.",
 'albourne-estate': "Good with friends who like cheese: the tour ends with a Sussex wine and cheese tasting. It's closed to the public over winter, and 2027 dates are due in January.",
 'ambriel-redfold-vineyards': "The easiest to book at short notice. There's space most days all year, for a tasting, a tour, or a private tour with the owner or winemaker.",
 'ridgeview-wine-estate': "Best by train, at five minutes in a taxi or half an hour's walk from Burgess Hill. A 45-minute tasting is £20 and the full tour £35. The Cellar Door is closed on Tuesdays and Wednesdays.",
 'artelium-wine-estate': "Choose it for a long lunch, sculpture in the vines, and a walk over the fields from Plumpton station. Open Friday to Sunday, and dogs can even come on the £30 tour.",
 'court-garden-vineyard': "A family farm with two guided tours from April to October, a winery experience through the winter to the end of March, and picnic lunches on summer Saturdays. The self-guided tour suits children and dogs on leads.",
 'highweald-wine-estate': "Bring a picnic: there's no restaurant, and the estate is happy for you to eat your own with a bottle from the garden bar. Tours are £25. It reopens on 5 March 2027, Friday to Sunday.",
 'sugrue-south-downs': "For people who already love English fizz. Groups are eight at most, on Thursdays, Fridays and Saturdays at 11am or 2.30pm, right through the winter.",
 'everflyht': "Workshops and events rather than daily opening, so look at its calendar first.",
 'tinwood-estate': "The best value: £21 for a 90-minute tour with three wines, every day of the week. You can sleep over in a lodge, and the kitchen is walk-in from 9am.",
 'ashling-park-estate': "Best for dinner. The restaurant opens Thursday to Saturday evenings, and there are lodges, gin-making and a café that welcomes dogs.",
 'roebuck-estates': "A summer afternoon place. The wine bar takes walk-ins from 1pm on Saturdays and Sundays, and Sunset Sipping is £75 for two with a grazing board and a bottle. May to September.",
 'upperton-vineyards': "Handy if you're in Petworth: the shop opens Tuesday to Saturday and the bar on Fridays and Saturdays.",
 'weyborne': "Rare and lovely: one Saturday a month from April, with a tour and picnic until September.",
 'blackdown-ridge-estate': "Open on selected dates only, so check before you travel.",
 'wiston-estate': "Choose it for food and walking. Chalk is in the MICHELIN Guide, and there are 58km of footpaths and bridleways across the estate. Closed on Mondays and Tuesdays.",
 'highdown-vineyard': "Groups only, by appointment. It suits a party or a wedding more than a day out for two.",
 'kingscote-estate': "Open every day for a tasting or lunch in the tithe barn without booking, with 90-minute tours at the weekend. Pair it with the Bluebell Railway next door.",
 'busi-jacobsohn-wine-estate': "Hosted by the owners, for groups of six or more by email. For the cellar door, phone before you come.",
 'wildwood-vineyard': "The one you can walk to: 12 minutes from Eridge station. Open 10am to 5pm on most weekends from May to September, with tours at noon and 2pm.",
 'rowfant-vineyard': "A small working vineyard with two rescue donkeys. Tours are pre-booked, on selected summer weekends. No dogs, and no facilities on site.",
 'birchden-vineyards': "Arrive by steam train. The 12.30 Saturday tour is timed to meet the Spa Valley Railway from Tunbridge Wells. The café is open Tuesday to Sunday.",
 'rathfinny-wine-estate': "The full day out: a £40 tour, a 5km trail that's open all year, a restaurant and rooms, close to the coast at Seaford.",
 'beacon-down-vineyard': "The friendliest first visit. The owners lead the £20 tour themselves, and the café is open Tuesday to Sunday.",
 'hidden-spring': "Turn up and sit outside. Open Wednesday to Sunday in summer and Thursday to Sunday in winter, with weekend tours from April to November and music evenings in summer.",
 'off-the-line-vineyard': "Come by bike. There's a gate straight off the Cuckoo Trail, open from Thursday lunchtime to Sunday evening. Fridays are fondue nights until spring.",
 'henners-vineyard': "We haven't been able to confirm its opening, so check with the estate first.",
 'the-secret-vineyard': "Something different: a lake, a sauna, open-air theatre and pop-up dinners, with tours once a month from 2027.",
 'tickerage-vineyard': "Open days only, usually at Easter, in summer and before Christmas, plus private tastings.",
 'tilsmore': "Tours on selected Saturdays from June to September. The garden opens for the National Garden Scheme on 22 and 23 May 2027.",
 'bluebell-vineyard-estate': "The shop opens Tuesday to Saturday, and tours need booking.",
 'winklestone-vineyard': "Tours from May to September with homemade nibbles, on the edge of Ashdown Forest. Dogs are welcome.",
 'newick-wine-estate': "One of the newest. Tours at 11.30am on Fridays and Saturdays, May to September 2027, with cheese and charcuterie.",
 'mousehall-distillery-and-vineyard': "Wine and gin in one visit: £40 for both. You can drop in for a glass and a sharing board, Monday to Saturday, 9am to 4pm.",
 'coes-farm': "New to visitors in 2026, so check with the farm before you go.",
 'tillingham-estate': "Best for a night away. Daily tours for seven people at most, two places to eat, and eleven rooms in the hop barn.",
 'oxney-organic-estate': "The organic specialist. Drop in for a wine flight, Tuesday to Saturday in winter and Tuesday to Sunday in summer. Saturday tours run from May to October.",
 'oastbrook-estate': "Drop in for a tasting in summer, any day but Monday and Tuesday, or stay in the Hobbit House. Saturday winery tours carry on through winter.",
 'charles-palmer-vineyards': "The best cellar door for a winter's day: a log burner, sea views, and tastings from £23, Wednesday to Sunday.",
 'sedlescombe-organic': "Best with children, who can join the tour at no charge. £25 for adults, Wednesday to Sunday, and drop-in flights from around £15.",
 'carr-taylor-vineyard': "A shop and tours near Hastings. Check times with the estate first.",
 'mountfield-winery': "Open on event dates through the year. You walk the vines at your own pace, then taste in the old stables.",
}
def picks(rows): return '<ul class="wpicks">' + ''.join(f'<li><b>{E(a)}</b> {X(b)}</li>' for a, b in rows) + '</ul>'
def table(cap, heads, rows):
    return (f'<div class="cmpwrap" tabindex="0" role="region" aria-label="{E(cap)}"><table class="cmp"><thead><tr>' + ''.join(f'<th scope="col">{E(h)}</th>' for h in heads)
            + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{E(c)}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>')
def faq(qs): return '<h2>Common questions</h2>' + ''.join(f'<h3>{E(q)}</h3><p>{X(a)}</p>' for q, a in qs)
def src(what='each estate’s own website'): return f'<p class="wsrc">Prices, days and hours come from {what}, read between 22 and 28 December 2026, or from what the estate told us. They change with the season, so check before you travel.</p>'
def block(slug, prose, url, link): return f'<article class="wblock" id="{slug}"><h3>{L(slug)}</h3><p>{X(prose)}</p><p class="wgo"><a href="/v/{slug}">Everything about a visit</a> <a href="{url}" rel="noopener">{E(link)}</a></p></article>'

def rebuild(path, title, desc, h1, lede, body, names, crumb):
    h = rd(path); a, b = h.find('<main'), h.find('</main>'); head, foot = h[:a], h[b:]; url = 'https://thatchandtrail.com/' + path[:-5]
    t, d = E(title), html.escape(desc)
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t}</title>', head, count=1, flags=re.S)
    for k in ('name="description"', 'property="og:description"'): head = re.sub(r'<meta content="[^"]*" ' + k + '/>', lambda m: f'<meta content="{d}" {k}/>', head)
    head = re.sub(r'<meta content="[^"]*" property="og:title"/>', lambda m: f'<meta content="{t}" property="og:title"/>', head)
    head = re.sub(r'<link href="[^"]*" rel="canonical"/>', f'<link href="{url}" rel="canonical"/>', head); head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url}" property="og:url"/>', head)
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "description": desc, "url": url, "dateModified": "2026-12-28", "mainEntity": {"@type": "ItemList", "numberOfItems": len(names), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": N[s], "url": "https://thatchandtrail.com/v/" + s} for i, s in enumerate(names)]}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Sussex vineyards", "item": "https://thatchandtrail.com/sussex/"}, {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}]
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', head, count=1, flags=re.S)
    main = (f'<main id="main">\n<div class="wrap">\n<nav aria-label="Breadcrumb" class="crumb"><a href="/sussex/">Sussex vineyards</a> <i>/</i> <span aria-current="page">{E(crumb)}</span></nav>\n'
            f'<div class="hubhead">\n<p class="eyebrow">Checked December 2026</p>\n<h1>{E(h1)}</h1>\n<p class="lede">{X(lede)}</p>\n</div>\n<section class="prose wide">\n{body}\n</section>\n</div>\n')
    wr(path, head + main + foot)

# ---------------- food
ftab = [(L(s) + f'<br><small>{E(pl)}</small>',) + t for s, _, pl, t, _, _ in FOOD]
fb = lambda side: ''.join(block(s, p, u, 'Menus and booking') for s, sd, _, _, p, u in FOOD if sd == side)
rebuild('guide/vineyards-with-restaurants.html', 'Sussex Vineyards with Restaurants: Which of 13 to Book',
 'Which Sussex vineyard should you eat at? 13 compared on menus, prices, days and dogs, from a Michelin star to walk-in lunches. Checked December 2026.',
 'Sussex vineyards with restaurants: which one to book',
 'Thirteen Sussex vineyards will feed you properly, from a Michelin-starred tasting menu to a platter you can walk in for on a Tuesday. Here is what each one serves, when it opens, what it costs where the estate says, and which suits the day you have in mind.',
 '<h2>Which one should you book?</h2>' + picks([
  ('For Sunday lunch:', '[tinwood-estate|Tinwood] (£38 for two courses, October to April), [tillingham-estate|Tillingham] (£40 or £45), [ashling-park-estate|Ashling Park], [kinsbrook-vineyard|Kinsbrook], [leonardslee-wine-estate|Leonardslee] or [rathfinny-wine-estate|Rathfinny].'),
  ('Without booking:', '[tinwood-estate|Tinwood] and [kingscote-estate|Kingscote] every day, the café at [bolney-wine-estate|Bolney], [sedlescombe-organic|Sedlescombe] Wednesday to Sunday, and [kinsbrook-vineyard|Kinsbrook] Monday to Wednesday.'),
  ('For dinner:', '[rathfinny-wine-estate|Rathfinny] and [leonardslee-wine-estate|Leonardslee] (Wednesday to Saturday), [tillingham-estate|Tillingham] (Wednesday to Sunday), [ashling-park-estate|Ashling Park] (Thursday to Saturday), [wiston-estate|Wiston] and [artelium-wine-estate|Artelium] (Friday and Saturday).'),
  ('For a special occasion:', 'Restaurant Interlude at [leonardslee-wine-estate|Leonardslee], which has a MICHELIN star and a Green Star, or Chalk at [wiston-estate|Wiston], which is in the MICHELIN Guide.'),
  ('On a Monday:', '[tinwood-estate|Tinwood], [kingscote-estate|Kingscote], [ridgeview-wine-estate|Ridgeview], [kinsbrook-vineyard|Kinsbrook], the cafés at [bolney-wine-estate|Bolney] and [ashling-park-estate|Ashling Park], or the Dutch Barn at [tillingham-estate|Tillingham].'),
  ('With a dog:', '[kinsbrook-vineyard|Kinsbrook], [artelium-wine-estate|Artelium], [rathfinny-wine-estate|Rathfinny] and [tinwood-estate|Tinwood] all let dogs in where you eat.'),
  ('Without a car:', '[ridgeview-wine-estate|Ridgeview] (Burgess Hill station) or [artelium-wine-estate|Artelium] (Plumpton station), both about half an hour on foot.'),
  ('If you’re vegan or vegetarian:', 'the Sunday roasts at [tinwood-estate|Tinwood] and [leonardslee-wine-estate|Leonardslee] have plant-based versions, and [kingscote-estate|Kingscote] and [sedlescombe-organic|Sedlescombe] adapt their menus. Tell the kitchen when you book.')])
 + '<h2>All 13 side by side</h2>' + table('Sussex vineyard restaurants compared', ['Vineyard', 'What you’ll eat', 'Days', 'Evenings', 'Booking', 'Dogs'], ftab)
 + '<h2 id="east">East Sussex vineyards with restaurants</h2>' + fb('East') + '<h2 id="west">West Sussex vineyards with restaurants</h2>' + fb('West')
 + '<h2>Vineyards where you bring your own, or eat now and then</h2><p>' + X("[highweald-wine-estate|Highweald] has no restaurant but welcomes picnics at its garden bar, open again from 5 March 2027. [nutbourne-vineyard|Nutbourne] serves sharing platters in summer and does burgers with a half bottle of fizz for £25 on alternate Fridays from 11 June 2027. [court-garden-vineyard|Court Garden] has picnic lunches on Saturdays from May to September. [sugrue-south-downs|Sugrue South Downs] runs Cellar Table dinners with visiting chefs. [mousehall-distillery-and-vineyard|Mousehall] does cheese and charcuterie boards, Monday to Saturday.") + '</p>'
 + faq([('Which Sussex vineyard has a Michelin star?', 'Restaurant Interlude at [leonardslee-wine-estate|Leonardslee], near Horsham, says it holds a MICHELIN star and a Green Star. Chalk at [wiston-estate|Wiston Estate] is in the MICHELIN Guide 2026.'),
        ('Can you have lunch at a vineyard without doing a tour?', 'Yes, at all 13 on this page. A tour is always a separate booking.'),
        ('How much is Sunday lunch at a Sussex vineyard?', 'Of the estates that print a price, [tinwood-estate|Tinwood] is £38 for two courses, and [tillingham-estate|Tillingham] is £40 for two or £45 for three.'),
        ('Are children welcome?', 'At most of them. [wiston-estate|Wiston] has a children’s menu. [tillingham-estate|Tillingham] doesn’t take under-12s in its restaurant.')])
 + '<p>Next: <a href="/guide/which-sussex-vineyard">which Sussex vineyard should you visit?</a> · <a href="/guide/vineyards-with-accommodation">vineyards where you can stay</a> · <a href="/guide/vineyards-open-to-visit">tours compared by price</a></p>' + src(),
 [x[0] for x in FOOD], 'Vineyards with restaurants')

# ---------------- stays
stab = [(L(s), k, sl, pr, dg) for s, k, sl, pr, dg, _, _ in STAY]
rebuild('guide/vineyards-with-accommodation.html', 'Sussex Vineyard Stays: Which of 15 to Choose (2027)',
 'Sussex vineyards with accommodation, compared: lodges, shepherd’s huts, hop-barn rooms and a manor. Who each suits, published prices, dogs and dinner.',
 'Sussex vineyard stays: which one to choose',
 'Stay the night and nobody has to drive home. Fifteen Sussex vineyards have somewhere to sleep, from a glass cabin on a lake to two wings of a 16th-century manor. Here’s who each one suits.',
 '<h2>Which stay suits you?</h2>' + picks([
  ('For a couple:', '[tinwood-estate|Tinwood], for the jacuzzi bath and sauna in every lodge, or the lake cabin at [the-secret-vineyard|The Secret Vineyard].'),
  ('For dinner without a taxi:', '[rathfinny-wine-estate|Rathfinny], [tillingham-estate|Tillingham], [leonardslee-wine-estate|Leonardslee] and [ashling-park-estate|Ashling Park] all serve dinner on site.'),
  ('For a group:', '[oxney-organic-estate|Oxney]’s Vineyard House and Rathfinny Lodge both sleep ten. [mousehall-distillery-and-vineyard|Mousehall Oast] sleeps six.'),
  ('With a dog:', '[tinwood-estate|Tinwood], [rathfinny-wine-estate|Rathfinny], [oxney-organic-estate|Oxney] and [wiston-estate|Wiston].'),
  ('With the tour included:', 'the shepherd’s huts at [oxney-organic-estate|Oxney], or a short-break package at [rathfinny-wine-estate|Rathfinny].'),
  ('For walking:', '[wiston-estate|Wiston], with 58km of paths across the estate, or [rathfinny-wine-estate|Rathfinny], with its own 5km trail.')])
 + '<h2>The stays side by side</h2>' + table('Sussex vineyard stays compared', ['Vineyard', 'What it is', 'Sleeps', 'Price or nights', 'Dogs'], stab)
 + '<h2>What each one is like</h2>' + ''.join(block(s, p, u, 'See availability') for s, _, _, _, _, p, u in STAY)
 + '<h2>Two more to ask about</h2><p>' + X('[mountfield-winery|Mountfield Winery], near Robertsbridge, and [coes-farm|Coes Farm], near Rotherfield, also list places to stay. We haven’t confirmed the details with them yet, so ask them directly.') + '</p>'
 + faq([('Which Sussex vineyards have accommodation?', 'Fifteen that we know of: ' + ', '.join(f'[{x[0]}]' for x in STAY) + ', [mountfield-winery] and [coes-farm].'),
        ('How much does it cost to stay at a Sussex vineyard?', 'Published prices start at £299.50 for two at [rathfinny-wine-estate|Rathfinny], with dinner and a tour, £500 for two nights at [oastbrook-estate|Oastbrook] and £850 for three nights at [mousehall-distillery-and-vineyard|Mousehall Oast], which sleeps six.'),
        ('Is there a vineyard hotel in Sussex?', 'Yes. The Vineyard Hotel at [leonardslee-wine-estate|Leonardslee], near Horsham, has nine rooms on the wine estate.')])
 + '<p>Next: <a href="/guide/vineyards-with-restaurants">where to eat</a> · <a href="/guide/vineyards-open-to-visit">tours compared by price</a> · <a href="/guide/which-sussex-vineyard">which Sussex vineyard?</a></p>' + src(),
 [x[0] for x in STAY] + ['mountfield-winery', 'coes-farm'], 'Vineyard stays in Sussex')

# ---------------- tours
old = rd('guide/vineyards-open-to-visit.html'); open_ = list(dict.fromkeys(re.findall(r'class="card"[^>]*href="/v/([a-z0-9-]+)"', old))) or json.loads(open(ROOT + '/_build/v58_open.json').read())
open(ROOT + '/_build/v58_open.json', 'w').write(json.dumps(open_))
NUM = {16: 'Sixteen', 17: 'Seventeen', 18: 'Eighteen', 19: 'Nineteen', 20: 'Twenty', 21: 'Twenty-one', 22: 'Twenty-two'}
ttab = [(L(s), p, ln, w, wh) for _, s, p, ln, w, wh in sorted(TOUR)]
rest = [s for s in open_ if s not in {t[1] for t in TOUR}]
nt = len(set(open_) | {t[1] for t in TOUR})
rebuild('guide/vineyards-open-to-visit.html', f'Sussex Vineyard Tours Compared: Prices, Days & Tastings',
 f'Which Sussex vineyard tour should you book? {len(TOUR)} compared by price, from £20 to £50, with length, wines and days, plus {len(rest)} more you can visit.',
 'Sussex vineyard tours and tastings, compared',
 f'{NUM[len(TOUR)]} Sussex vineyards publish a tour price, from £20 to £50 a head. Here they are in order, with what you get for it, followed by {len(rest)} more you can visit.',
 '<h2>Which tour should you book?</h2>' + picks([
  ('Best value:', '[tinwood-estate|Tinwood], £21 for 90 minutes and three sparkling wines, every day.'),
  ('With the owners:', '[beacon-down-vineyard|Beacon Down], £20, where the couple who planted the vines show you round.'),
  ('In a small group:', '[tillingham-estate|Tillingham] takes seven at most, and [sugrue-south-downs|Sugrue South Downs] eight.'),
  ('In winter:', '[wiston-estate|Wiston], where the whole tour is under cover, or [tinwood-estate|Tinwood], [ridgeview-wine-estate|Ridgeview], [rathfinny-wine-estate|Rathfinny], [kinsbrook-vineyard|Kinsbrook], [sugrue-south-downs|Sugrue South Downs] and [ambriel-redfold-vineyards|Ambriel] all keep going.'),
  ('In a wheelchair:', '[wiston-estate|Wiston], where the tour is fully accessible, with lifts.'),
  ('With children:', '[sedlescombe-organic|Sedlescombe] and [kinsbrook-vineyard|Kinsbrook] welcome them on tours. [bolney-wine-estate|Bolney] is strictly over-18s.'),
  ('With a dog:', '[artelium-wine-estate|Artelium], [beacon-down-vineyard|Beacon Down], [roebuck-estates|Roebuck], [tinwood-estate|Tinwood] and [kinsbrook-vineyard|Kinsbrook].'),
  ('Just a tasting:', 'walk in for a £15 flight at [leonardslee-wine-estate|Leonardslee] or [tillingham-estate|Tillingham], or book the £20 tasting at [ridgeview-wine-estate|Ridgeview].')])
 + '<h2>Tours by price</h2>' + table('Sussex vineyard tours by price', ['Vineyard', 'Per person', 'How long', 'What you get', 'When'], ttab)
 + f'<h2>{len(rest)} more vineyards you can visit</h2><p>These don’t publish a price, or open in a different way.</p>' + '<ul class="wlist">' + ''.join(f'<li><b>{L(s)}</b> {X(BL[s])}</li>' for s in rest) + '</ul>'
 + faq([('How much is a vineyard tour in Sussex?', 'Most cost between £20 and £40 a head with a tasting of three or four wines. The cheapest we’ve found is £20 at [beacon-down-vineyard|Beacon Down], and the dearest is £50 at [nyetimber|Nyetimber], on open days only.'),
        ('How long does a vineyard tour take?', 'Usually 90 minutes. [rathfinny-wine-estate|Rathfinny] allows an hour and three quarters, and [artelium-wine-estate|Artelium] suggests keeping two hours free.'),
        ('Which Sussex vineyards run tours every day?', '[tinwood-estate|Tinwood], [kinsbrook-vineyard|Kinsbrook] and [tillingham-estate|Tillingham]. [ambriel-redfold-vineyards|Ambriel] has space most days.'),
        ('Do you need to book?', 'For a tour, yes. For a glass or a tasting flight, several cellar doors take walk-ins.')])
 + '<p>Next: <a href="/guide/vineyards-with-restaurants">where to have lunch</a> · <a href="/guide/vineyards-with-accommodation">where to stay</a> · <a href="/guide/vineyards-by-train">vineyards by train</a></p>' + src(),
 [t[1] for t in sorted(TOUR)] + rest, 'Tours and tastings')

# ---------------- the chooser (new page)
wr('guide/which-sussex-vineyard.html', rd('guide/vineyards-with-restaurants.html'))
TR = [('horsham-arun-valley', 'Horsham and the Arun Valley'), ('haywards-heath-ditchling', 'Haywards Heath and Ditchling'), ('chichester-petworth', 'Chichester and Petworth'), ('worthing-downs', 'Worthing and the Downs'), ('east-grinstead-high-weald', 'East Grinstead and the High Weald'), ('wealden-wine-trail', 'The Wealden trail'), ('rother-wine-triangle', 'Rye, Battle and the Rother Triangle')]
def on(t): return list(dict.fromkeys(re.findall(r'class="card"[^>]*href="/v/([a-z0-9-]+)"', rd(f'trail/{t}.html'))))
allv = [s for t, _ in TR for s in on(t)]; allv = list(dict.fromkeys(allv))
miss = [s for s in allv if s not in BL]; assert not miss, miss
rebuild('guide/which-sussex-vineyard.html', 'Which Sussex Vineyard Should You Visit? 47 Compared' if len(allv) == 47 else f'Which Sussex Vineyard Should You Visit? {len(allv)} Compared',
 f'Not sure which Sussex vineyard to visit? Pick by budget, food, dogs, trains, children or weather, then see what makes each of the {len(allv)} different.',
 'Which Sussex vineyard should you visit?',
 f'Sussex has {len(allv)} vineyards on this guide, and they’re not interchangeable. Some need booking months ahead, some let you wander in with a dog on a Monday. Start with the kind of day you want.',
 '<h2>Start with the day you want</h2>' + picks([
  ('First time at a vineyard:', '[beacon-down-vineyard|Beacon Down], where the owners show you round for £20, or [tinwood-estate|Tinwood], £21 and open daily.'),
  ('Haven’t booked anything:', '[bolney-wine-estate|Bolney], [kingscote-estate|Kingscote] and [tinwood-estate|Tinwood] are open every day for walk-ins.'),
  ('A really good lunch:', 'Chalk at [wiston-estate|Wiston], The Rows & Vine at [ridgeview-wine-estate|Ridgeview], or <a href="/guide/vineyards-with-restaurants">all 13 places to eat</a>.'),
  ('A night away:', '[tillingham-estate|Tillingham], [rathfinny-wine-estate|Rathfinny] and [tinwood-estate|Tinwood], or <a href="/guide/vineyards-with-accommodation">all 15 stays</a>.'),
  ('By train:', '[wildwood-vineyard|Wildwood] is 12 minutes’ walk from Eridge station. [artelium-wine-estate|Artelium] (Plumpton) and [ridgeview-wine-estate|Ridgeview] (Burgess Hill) are about half an hour on foot.'),
  ('With the dog:', '[kinsbrook-vineyard|Kinsbrook], [artelium-wine-estate|Artelium] and [off-the-line-vineyard|Off The Line]. More in <a href="/guide/dog-friendly-vineyards-sussex">dog-friendly Sussex vineyards</a>.'),
  ('With children:', '[sedlescombe-organic|Sedlescombe], for tours they can join, or [nutbourne-vineyard|Nutbourne], for the alpacas and the windmill.'),
  ('A cold, wet Saturday:', '[charles-palmer-vineyards|Charles Palmer] has a log burner, and [leonardslee-wine-estate|Leonardslee]’s kitchen has open fires.'),
  ('For the walk:', '[rathfinny-wine-estate|Rathfinny]’s 5km trail, or [wiston-estate|Wiston]’s 58km of paths.'),
  ('For fizz people:', '[nyetimber|Nyetimber] if you can get a ticket, [sugrue-south-downs|Sugrue South Downs] for a group of eight at most.')])
 + ''.join(f'<h2>{E(lbl)}</h2><ul class="wlist">' + ''.join(f'<li><b>{L(s)}</b> {X(BL[s])}</li>' for s in on(t)) + f'</ul><p><a href="/trail/{t}">See them side by side</a></p>' for t, lbl in TR)
 + faq([('What is the best vineyard to visit in Sussex?', 'It depends on the day. For a first visit we’d pick [tinwood-estate|Tinwood] or [beacon-down-vineyard|Beacon Down]; for lunch, [wiston-estate|Wiston]; for a weekend, [rathfinny-wine-estate|Rathfinny] or [tillingham-estate|Tillingham].'),
        ('Can you do two Sussex vineyards in a day?', 'Easily, if you stay on one trail. [ridgeview-wine-estate|Ridgeview], [court-garden-vineyard|Court Garden] and [artelium-wine-estate|Artelium] are close together around Ditchling, and [nutbourne-vineyard|Nutbourne] and [kinsbrook-vineyard|Kinsbrook] are both near Pulborough. Someone has to drive, or book a taxi ahead.'),
        ('Which Sussex vineyards are open all year?', '[bolney-wine-estate|Bolney], [tinwood-estate|Tinwood], [kingscote-estate|Kingscote], [kinsbrook-vineyard|Kinsbrook], [nutbourne-vineyard|Nutbourne], [rathfinny-wine-estate|Rathfinny] and [ambriel-redfold-vineyards|Ambriel] are among those that carry on through winter.')])
 + src(), allv, 'Which Sussex vineyard?')

# ---------------- trail pages: "which one" section, and the old rough edges
LABEL = dict(TR)
for t, lbl in TR:
    p = f'trail/{t}.html'; h = rd(p); vs = on(t)
    sec = (f'<section class="prose wide wsec" id="which"><h2>Which {"of these " if len(vs) > 2 else "one of these "}vineyards should you choose?</h2><ul class="wlist">' + ''.join(f'<li><b>{L(s)}</b> {X(BL[s])}</li>' for s in vs) + '</ul>'
           '<p>Compare <a href="/guide/vineyards-open-to-visit">tours by price</a>, <a href="/guide/vineyards-with-restaurants">places to eat</a>, <a href="/guide/vineyards-with-accommodation">stays</a>, or see <a href="/guide/which-sussex-vineyard">every Sussex vineyard by the kind of day you want</a>.</p>' + src() + '</section>')
    h = re.sub(r'<section class="prose wide wsec" id="which">.*?</section>\n?', '', h, flags=re.S)
    i = h.find('<div class="grid">', h.find('<main')); j = h.find('</div>\n<section class="prose', i)
    assert i > 0 and j > 0, p
    h = h[:j + 7] + sec + '\n' + h[j + 7:]
    h = re.sub(r'<h2>Getting to the ', '<h2>Getting to ', h); h = h.replace(' — ', ', ')
    wr(p, h)

# ---------------- Highweald and Nyetimber have no restaurant; tidy hooks that were cut off mid-word
FIX = {'rathfinny-wine-estate': 'Tours for £40, a restaurant and ten rooms at Flint Barns, and a 5km trail to walk, close to the coast.', 'ridgeview-wine-estate': 'A £35 tour, a £20 tasting, and The Rows & Vine restaurant from Thursday to Monday.', 'tillingham-estate': 'Daily tours for up to seven, a restaurant and pizza barn, and eleven rooms in an old hop barn.',
 'wiston-estate': 'Chalk restaurant, in the MICHELIN Guide, with 58km of paths over the Downs and a cottage to stay in.', 'bolney-wine-estate': 'Open every day, with a walk-in café, a restaurant over the vines and tastings from £20.', 'tinwood-estate': 'A £21 tour every day, a walk-in kitchen and eight lodges among the vines.', 'kingscote-estate': 'Open daily for lunch in the tithe barn, with weekend tours, beside the Bluebell Railway.',
 'ashling-park-estate': 'Restaurant dinners from Thursday to Saturday, a daily café, gin-making, and lodges to stay in.', 'leonardslee-wine-estate': 'Buggy tours of the vines, two restaurants (one with a MICHELIN star) and two places to stay.', 'highweald-wine-estate': 'A garden bar over the vines where you can bring a picnic, and tours from £25. Reopens 5 March 2027.',
 'stopham-vineyard': 'A small estate near Pulborough with tours on most Saturdays.', 'albourne-estate': 'Tours that end with a Sussex wine and cheese tasting. 2027 dates are due in January.', 'charles-palmer-vineyards': 'Tastings from £23, a cellar door with a log burner, and stays in a 16th-century manor.', 'mountfield-winery': 'Walk the vines, then taste in the old stables. Open on event dates.'}
n = 0
for f in glob.glob(SITE + '/**/*.html', recursive=True):
    h0 = h = open(f, encoding='utf-8').read()
    def cardfix(m):
        c, s = m.group(0), m.group(1)
        if s in FIX and '…</p>' in c or s in ('highweald-wine-estate',): c = re.sub(r'<p class="chook">.*?</p>', lambda _: f'<p class="chook">{E(FIX[s])}</p>', c, flags=re.S)
        if s in ('highweald-wine-estate', 'nyetimber'): c = c.replace('data-food="Yes"', 'data-food="No"').replace('<span class="tag on">Lunch</span>', '')
        return c
    h = re.sub(r'<a class="card"[^>]*href="/v/([a-z0-9-]+)">(?:(?!</a>).)*</a>', cardfix, h, flags=re.S)
    if h != h0: open(f, 'w', encoding='utf-8').write(h); n += 1
print('pages with cards tidied', n)
p = 'v/highweald-wine-estate.html'; h = rd(p)
h = re.sub(r'(<dt>Food on site</dt><dd[^>]*>)Yes(</dd>)', r'\1No restaurant; bring a picnic\2', h); h = re.sub(r'(<dt>Tours &amp; tastings</dt><dd[^>]*>)Check website(</dd>)', r'\1From £25; garden bar Fri–Sun 11am–5pm, from 5 March 2027\2', h)
h = re.sub(r'<div class="fq"><h3>Is there food at Highweald Wine Estate\?</h3><p>.*?</p></div>', '<div class="fq"><h3>Is there food at Highweald Wine Estate?</h3><p>There’s no restaurant, but the estate welcomes picnics at its garden bar.</p></div>', h, flags=re.S)
h = re.sub(r'(<h3>Can you visit Highweald Wine Estate\?</h3><p>).*?(</p>)', r'\1Yes. The garden bar and cellar door open Friday to Sunday, 11am to 5pm, from 5 March 2027. A 90-minute tour with four wines is £25, or £35 for two hours with the winemaker and cheese.\2', h, flags=re.S)
wr(p, h)
# menu and css
css = rd('style.css')
if '/* which:start */' not in css:
    css += '''
/* which:start */
.prose.wide{max-width:none}.prose.wide>p,.prose.wide>h2,.prose.wide>h3,.prose.wide>.wpicks,.prose.wide>.wlist,.prose.wide>.wblock{max-width:74ch}
.wpicks,.wlist{list-style:none;padding:0;margin:14px 0 28px}
.wpicks li,.wlist li{padding:11px 0;border-top:1px solid var(--line);line-height:1.6}
.wpicks li:last-child,.wlist li:last-child{border-bottom:1px solid var(--line)}
.wlist li b{display:block}
.wblock{padding:4px 0 10px}.wblock h3{margin-bottom:4px;scroll-margin-top:90px}
.wgo a{margin-right:18px;font-weight:700}
.wsrc{font-size:.92rem;margin-top:26px}
.wsec{margin-block:clamp(24px,4vw,44px)}
.prose.wide .cmpwrap{margin-bottom:28px}
/* which:end */
'''; wr('style.css', css)
sm = rd('sitemap.xml')
if 'guide/which-sussex-vineyard<' not in sm: wr('sitemap.xml', sm.replace('</urlset>', '<url><loc>https://thatchandtrail.com/guide/which-sussex-vineyard</loc><lastmod>2026-12-22</lastmod></url></urlset>'))
h = rd('sussex/index.html')
if 'which-sussex-vineyard' not in h:
    a = h.find('Not sure where to start?'); a = h.find('</h2>', a) + 5; assert a > 10
    h = h[:a] + '<p><a href="/guide/which-sussex-vineyard">Which Sussex vineyard should you visit? Pick by the kind of day you want.</a></p>' + h[a:]; print('sussex hub linked'); wr('sussex/index.html', h)
lt = rd('llms.txt')
if 'which-sussex-vineyard' not in lt: wr('llms.txt', lt.rstrip() + '\n- https://thatchandtrail.com/guide/which-sussex-vineyard : which Sussex vineyard to visit, by kind of day\n')
print('rest', len(rest), 'open', len(open_), 'all', len(allv), 'nt', nt)
