"""v66, 31 Dec 2026: guides to one named vineyard restaurant each. The Swan at Chapel Down, Chalk at Wiston, The Leaping Hare at Wyken and Roots at Llanerch.
Why: a rival's second biggest page is about a single vineyard restaurant, and people search these two by name with "menu".
Facts: each restaurant's own website and menus, read on 31 December 2026. Re-read the menus each quarter. Safe to run again.
Uses guide(), table(), faq() and the rest from build_v61_articles.py, so the pages look the same."""
import os, re
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_v61_articles.py'); __file__ = _p
_s = open(_p, encoding='utf-8').read(); exec(compile(_s[:_s.index('# ------------------------------------------------------------------ 1. what a tour costs')], _p, 'exec'))
def tab(cap, heads, rr): return table(cap, heads, [(E(r[0]),) + tuple(E(c) for c in r[1:]) for r in rr])
def ul(*t): return '<ul>' + ''.join(f'<li>{X(x)}</li>' for x in t) + '</ul>'
def until(d, t): return f'<p data-until="{d}"><strong>{X(t)}</strong></p>'
LUNCH = ('/guide/vineyard-restaurants-uk', 'More vineyard restaurants')

guide('the-swan-chapel-down', 'The Swan at Chapel Down: Menu, Prices and Opening Times', 'What lunch and dinner cost at The Swan, Chapel Down’s restaurant near Tenterden: set lunch from £28, main menu from £48, Sunday lunch, hours and the stairs.',
 'The Swan at Chapel Down: menu, prices and opening times',
 'Set lunch is £28 for two courses or £35 for three. The main menu and Sunday lunch are £48 or £52. The Swan is open from Wednesday to Sunday, upstairs at [chapel-down-winery|Chapel Down] near Tenterden, and has two AA Rosettes.',
 h2('What it costs') + tab('Menu prices at The Swan', ('Menu', 'Price', 'Good to know'), [
   ('Set lunch', '£28 for two courses, £35 for three', 'Two choices for each course'), ('Main menu, lunch and dinner', '£48 for two courses, £52 for three', 'Four choices for each course. Scallops are £5 extra'), ('Sunday lunch', '£48 for two courses, £52 for three', 'Roast beef is £5 extra, roast lamb isn’t')])
 + p('Sides are £6 to £7.50, bread is £5 and oysters are £3.50 each. A 12.5% tip is suggested and added to the bill. The website doesn’t say which days the set lunch runs, so check it’s on when you book.')
 + h3('What two of you will pay') + ul('<b>Set lunch, two courses each, with a glass of Bacchus:</b> £70, or £78.75 with the tip.', '<b>Main menu, three courses each, with a glass of Brut:</b> £124, or £139.50 with the tip.')
 + p('That’s our sum from the menu. Chapel Down’s Brut is £10 a glass or £39 a bottle in the restaurant. Bacchus is £7 for 175ml.')
 + h2('Opening times') + tab('Opening times at The Swan', ('Day', 'Open'), [('Monday and Tuesday', 'Closed'), ('Wednesday', 'Lunch, 12pm to 3pm'), ('Thursday to Saturday', 'Lunch, 12pm to 3pm, and dinner, 6pm to 9pm'), ('Sunday', 'Lunch, 12pm to 4pm')])
 + h2('What’s on the menu?')
 + p('It’s short and changes with the season. This winter’s starters include sea bass ceviche, crispy Slipcote cheese with beetroot, and confit chicken leg with garlic hummus. Mains include halibut in red wine, Suffolk chicken with mushrooms and kale, and a cauliflower steak in curry sauce for vegetarians.',
     'On Sundays there’s roast sirloin or roast leg of lamb, both with Yorkshire pudding. Cauliflower cheese is £7.50. The menu suggests a wine for each dish, and most are Chapel Down’s own.')
 + p('Just want a drink? The bar and terrace pour Chapel Down’s wines and cocktails, with plates at £12 and oysters at £3.50 each.')
 + h2('Is the £120 Wine and Dine Experience worth it?')
 + p('It’s a guided tour, a tasting of five wines, the three-course set lunch and two glasses of still wine, over about four hours. The tour on its own is from £30 and has the same five-wine tasting. Add the £35 lunch and two glasses of Bacchus and you get to £79, or about £85 with the tip.',
     'So booking the parts yourself could save about £35 each. The £120 ticket does the planning for you and makes an easy present. You can’t get a refund on a ticket, but you can give it to someone else.')
 + h2('Is there a dress code?') + p('The Swan doesn’t publish one. It calls itself “polished yet informal”, so we’d wear what you’d wear to a good pub lunch. If you’re doing the tour first, bring flat shoes.')
 + h2('Before you book') + ul('<b>Stairs.</b> There are 36 of them and no lift, so it isn’t wheelchair accessible.', '<b>Groups.</b> The private room by the kitchen takes 10 to 16. The whole restaurant holds 80.',
     '<b>Getting there.</b> It’s 20 minutes by taxi from Headcorn station or 35 from Ashford International. There’s no Uber and no rank at Headcorn, so book the taxi both ways. Parking is free.', '<b>The shop.</b> It’s open every day from 10am to 5pm, so go before lunch.')
 + h2('Make a day of it') + p('[gusbourne-estate|Gusbourne] at Appledore, [biddenden-vineyards|Biddenden] and [woodchurch-wine-estate|Woodchurch] are the nearest vineyards to pair with it. For lunch somewhere else, here are <a href="/guide/kent-vineyards-with-restaurants">five more Kent vineyards with a restaurant</a>.')
 + faq([('Does The Swan have a Michelin star?', 'No. It has two AA Rosettes, and says the Michelin Guide has named it among the best vineyard restaurants.'), ('Is The Swan open on Mondays?', 'No. It’s closed on Mondays and Tuesdays, though the winery shop is open every day.'), ('Can you walk round the vineyard as well?', 'Yes. Chapel Down has a vineyard walk you can do on your own, and you don’t need to book it.')])
 + src(f'From The Swan’s and Chapel Down’s own websites and menus, read on {DAY}. The Swan calls the menus samples, so dishes and prices can change.')
 + more(('/v/chapel-down-winery', 'Chapel Down: tours and tastings'), ('/guide/chalk-restaurant-wiston', 'Chalk at Wiston, Sussex'), LUNCH),
 ['chapel-down-winery', 'gusbourne-estate', 'biddenden-vineyards', 'woodchurch-wine-estate'], 'The Swan at Chapel Down', ('/kent/', 'Kent vineyards'))

guide('chalk-restaurant-wiston', 'Chalk Restaurant at Wiston: Menu, Prices and Booking', 'What lunch and dinner cost at Chalk, Wiston Estate’s restaurant in West Sussex: mains £28 to £34, the six-course dinner, no-show fees, dogs and getting there.',
 'Chalk at Wiston Estate: menu, prices and booking',
 'Lunch mains are £28 to £34, from Wednesday to Sunday. Dinner is a set six-course menu on Fridays and Saturdays. Chalk is at [wiston-estate|Wiston Estate]’s winery near Washington in West Sussex, and it’s in the Michelin Guide for 2026.',
 until('2027-01-08', 'Chalk is closed until Saturday 9 January 2027 for its winter break.')
 + h2('What lunch costs') + tab('Lunch prices at Chalk', ('Course', 'Price', 'For example'), [
   ('Snacks', '£4.50 to £6', 'Rosemary focaccia with cultured butter'), ('Starters', '£16 to £17', 'Confit duck leg with walnuts and blood plum'), ('Mains', '£28 to £34', 'Wood pigeon from the wood fire, or Crown Prince squash bolognese with pecorino'),
   ('A main for two to share', '£60', 'Baked octopus and lobster rice'), ('Desserts', '£14', 'Tonka bean crème caramel with blackberries'), ('Three cheeses', '£17', 'With quince, honey and sourdough'), ('Children’s mains', '£9 to £11', 'Cheesy gnocchi, fish, or sausage and potatoes')])
 + p('A 12.5% service charge is added, and you can ask for it to come off.')
 + h3('What two of you will pay') + ul('<b>A main and a dessert each:</b> £84 to £96, or £94.50 to £108 with service.', '<b>Three courses each:</b> £116 to £130, or £130.50 to £146.25 with service.')
 + p('That’s our sum from November’s sample menu, before drinks. You can bring your own bottle for £25 corkage.')
 + h2('Dinner') + p('The Estate Menu is six courses, using food grown, farmed and foraged on the estate and along the south coast. The menu online doesn’t give a price. Harden’s guide lists dinner at £85, so check when you book.', 'November’s had scallop, smoked salmon with brown butter, duck from the wood fire, pear sorbet and chocolate with cobnut ice cream. There’s a vegetarian version.')
 + h3('Taste of Chalk, £130') + p('On some Fridays in February and March you can add the winery. You start at 5pm with a cocktail, a tour and four vintage wines, then sit down to the six courses at about 6.30pm. Order taxis for 9pm. Drinks with dinner are extra. It’s for over-18s, in groups of up to six, and the kitchen can’t cater for vegans that night.')
 + h2('Opening times') + tab('Opening times at Chalk', ('', 'Days', 'Time'), [('Coffee and pastries', 'Wednesday to Sunday', '9.30am to 11.30am'), ('Lunch', 'Wednesday to Sunday', 'À la carte'), ('Dinner', 'Friday and Saturday', 'Set six-course menu'), ('Wine shop', 'Wednesday to Sunday', '10am to 4pm')])
 + h2('Booking, and the no-show fee')
 + ul('Tables open six months ahead. They take walk-ins, but say to book.', 'You give card details to book. If you don’t turn up, or cancel with less than 48 hours to go, it’s £25 each at lunch and £45 each at dinner.', 'It’s card only. They don’t take cash.', 'For more than eight at lunch or six at dinner, email first. The private room seats ten.')
 + h2('Dogs, children and access')
 + ul('<b>Dogs</b> can’t come into the restaurant. They’re welcome at the courtyard tables, which are shut until summer.', '<b>Children</b> have their own menu, and ice cream is £2.50 a scoop.', '<b>Wheelchairs:</b> the restaurant is fully accessible, with parking close by and a covered drop-off.')
 + h2('Getting there') + p('Chalk is at North Farm, RH20 4BB. It’s a 20-minute taxi from Worthing or Horsham station, and both are under an hour and a half from London Victoria. You can also get an Uber there and back.')
 + h2('Make a day of it') + p('Wiston’s [wiston-estate|winery tour and tasting] is £30 with four wines, and you can walk 58km of paths on the estate for nothing. [nutbourne-vineyard|Nutbourne] and [kinsbrook-vineyard|Kinsbrook] are close enough for the same day. Here are <a href="/guide/vineyards-with-restaurants">twelve more Sussex vineyards with food</a>.')
 + faq([('Does Chalk have a Michelin star?', 'No. It’s recommended in the Michelin Guide for 2026, which isn’t the same as a star. It was also Restaurant of the Year at the Beautiful South Awards for 2025 to 2026.'), ('Is Chalk open on Mondays?', 'No. It’s closed on Mondays and Tuesdays.'), ('Can you just go for coffee?', 'Yes. Coffee and pastries run from 9.30am to 11.30am, Wednesday to Sunday.')])
 + src(f'From Wiston Estate’s own website and Chalk’s November 2026 menus, read on {DAY}. The dinner price is from Harden’s. Menus change often, so treat the dishes as examples.')
 + more(('/v/wiston-estate', 'Wiston Estate: tours and walks'), ('/guide/the-swan-chapel-down', 'The Swan at Chapel Down, Kent'), LUNCH),
 ['wiston-estate', 'nutbourne-vineyard', 'kinsbrook-vineyard'], 'Chalk at Wiston', ('/west-sussex/', 'West Sussex vineyards'))

guide('the-leaping-hare-wyken', 'The Leaping Hare at Wyken: Opening Times, Menu and Prices', 'When The Leaping Hare near Bury St Edmunds opens for breakfast, lunch and dinner, what the restaurant, Sunday and café menus cost, and when the market is on.',
 'The Leaping Hare at Wyken: opening times, menu and prices',
 'The Leaping Hare is open from Wednesday to Sunday, 9am to 5pm, with dinner on Fridays and Saturdays. Mains in the restaurant are £18 to £32. It’s at [wyken-vineyards|Wyken Vineyards] near Bury St Edmunds, and it has held a Michelin Bib Gourmand for more than 20 years.',
 until('2027-01-06', 'It’s closed until Thursday 7 January 2027 for its winter break.')
 + h2('Opening times') + tab('Opening times at The Leaping Hare', ('', 'When', 'Booking'), [('Breakfast', 'Wednesday to Saturday 9am to 11.30am, Sunday 9am to 11am', 'You can’t book'), ('Lunch in the restaurant', 'Wednesday to Saturday, 12pm to 2.30pm', 'Book'),
   ('Lunch in the café', 'Wednesday to Saturday, 12pm to 4pm', 'You can’t book'), ('Sunday lunch', '12pm to 3pm', 'Book. Both rooms serve the same menu'), ('Cake and scones', 'Wednesday to Sunday, 2.30pm to 5pm', 'You don’t need to'), ('Dinner', 'Friday and Saturday, 6.30pm to 8.45pm', 'Book well ahead'), ('Farmers’ market', 'Saturday, 9am to 1pm', 'Just turn up')])
 + p('It’s closed on Mondays and Tuesdays.')
 + h2('What it costs') + tab('Prices at The Leaping Hare', ('Menu', 'Price', 'Good to know'), [('Restaurant', 'Starters £9 to £14, mains £18 to £32', 'Sides are £4.85 to £5.75'), ('Sunday lunch', 'Starters £9 to £14.50, mains £16 to £32', 'Cottage pie is £18, and venison sausages with mash are £17'),
   ('Café', 'Lighter plates £9 to £15.50, mains £16 to £31', 'A croque monsieur is £13'), ('Breakfast', '£7.50 to £16', 'Scrambled eggs are £10, and eggs Benedict is £13')])
 + p('They add 12.5% for service. It’s optional, and they say all of it goes to the staff. The restaurant and café prices come from summer menus and the Sunday ones from 6 December, so expect the dishes to have changed.')
 + h3('What two of you will pay') + ul('<b>Restaurant, two courses each:</b> £54 to £92, or £60.75 to £103.50 with service.', '<b>Sunday lunch, two courses each:</b> £50 to £93, or £56.25 to £104.63 with service.', '<b>Café, a croque monsieur and a cappuccino each:</b> £34, or £38.25 with service.')
 + p('That’s our sum, before wine.')
 + h2('What’s on the menu?') + p('A lot of the meat comes off the estate: venison, pheasant, partridge, Belted Galloway beef and pork from its own pigs. The Sunday menu in December had pheasant with braised lentils, hake in a curried sauce, and roast pumpkin with white beans if you don’t eat meat.',
   'It isn’t a place for roast beef and Yorkshire pudding, though. There wasn’t a classic roast on that Sunday menu.')
 + p('Wyken’s own Bacchus is £9.50 for 175ml or £34 a bottle. Moonshine, its sparkling wine, is £12 a glass or £39 a bottle.')
 + h2('Go on a Saturday') + p('The farmers’ market runs from 9am to 1pm in the old stables and car park, with bread, cheese, vegetables, fish and chocolate. You could have breakfast at 9am, shop, and still be first in for lunch. It’s also one of the two nights they do dinner. Wooster’s, the bakery on site, shuts at 1pm on Saturdays and 4pm from Wednesday to Friday.')
 + h2('Before you go') + ul('<b>Dogs</b> can’t come into the restaurant. They can sit with you on the terrace, or in the café if the staff agree.', '<b>The gardens</b> are closed until spring 2027. The woodland walk opens when the ground is dry enough.', '<b>Parking:</b> use the overflow field on market days. There’s disabled parking by the barns.', '<b>Finding it:</b> Wyken Road, Stanton, IP31 2DW.')
 + h2('Another lunch nearby') + p('[burnt-house-vineyard|Burnt House Vineyard] near Stowmarket is about ten miles away and does small plates from Thursday to Sunday. [flint-vineyard|Flint] in south Norfolk starts two-course roasts for £29.50 on 17 January.')
 + faq([('Do you need to book The Leaping Hare?', 'Yes, for lunch and dinner in the restaurant. You can’t book breakfast or the café. On Sundays you can book a table in either room.'), ('Does The Leaping Hare have a Michelin star?', 'No. It has a Bib Gourmand, which Michelin gives for good cooking at a fair price.'), ('Can you have afternoon tea at Wyken?', 'There’s cake and scones from 2.30pm to 5pm. A scone with jam and clotted cream is £6.50.')])
 + src(f'From Wyken Vineyards’ own website and menus, read on {DAY}. The menus are samples, so check with the restaurant before you travel.')
 + more(('/v/wyken-vineyards', 'Wyken: tours and the market'), ('/guide/the-swan-chapel-down', 'The Swan at Chapel Down, Kent'), LUNCH),
 ['wyken-vineyards', 'burnt-house-vineyard', 'flint-vineyard'], 'The Leaping Hare at Wyken', ('/east/', 'East of England vineyards'))

guide('llanerch-sunday-lunch', 'Llanerch Vineyard Sunday Lunch: Roots Menu, Prices & Times', 'Sunday lunch at Roots, Llanerch Vineyard’s restaurant: £40 for three courses or £25 for a roast, what’s on the menu, when it’s served, dogs and service.',
 'Sunday lunch at Llanerch Vineyard: menu, prices and times',
 'Three courses are £40 at Roots, the restaurant at [llanerch-vineyard|Llanerch Vineyard] in the Vale of Glamorgan. A roast on its own is £25. It’s served every Sunday from noon and again in the evening, two minutes from Junction 34 of the M4.',
 h2('What it costs') + tab('Sunday lunch prices at Roots, Llanerch', ('', 'Price', 'Good to know'), [
   ('Three courses', '£40', 'Any starter, main and dessert'), ('A roast or another main', '£25', 'Every main is the same price'), ('A starter or a dessert', '£10', 'Cheese is £10 too'), ('Sides', '£6 to £7', 'Cauliflower cheese is £7. Sides aren’t part of the £40'), ('Llanerch sparkling, white or rosé', '£9 a glass, £45 a bottle', 'A 175ml glass of the still white is £9.50')])
 + p('Two courses come to £35, so having a third only costs you £5 more. They add 12.5% for service, which is optional. It’s card only.')
 + h3('What two of you will pay') + ul('<b>Three courses each and a glass of Llanerch sparkling:</b> £98, or £110.25 with service.', '<b>A roast each and a 175ml glass of white:</b> £69, or £77.63 with service.')
 + p('That’s our sum from the menu.')
 + h2('What’s on the menu?')
 + p('Three roasts: braised featherblade of beef, slow-cooked shoulder of lamb with red onion jam, and stuffed free-range turkey. They all come with Yorkshire pudding, roast potatoes and vegetables. There’s also fish of the day with creamy mash.',
     'To start, it’s things like oxtail ragu on brioche, a smoked haddock croquette or firecracker prawns. Afterwards there’s sticky toffee pudding, crumble, cheesecake or Welsh cheese.')
 + p('If you don’t eat meat, there are two mains: gnocchi with smoked beetroot, and a chickpea and polenta cake with mushroom gravy. The menu marks a vegan starter but no vegan main, so ask when you book.')
 + h2('When is it served?') + p('The website gives two sets of times. One says noon to 4pm and 6pm to 8pm, and the menu says noon to 4.30pm and 6.30pm to 9pm. Book for between noon and 4pm, or 6.30pm and 8pm, and you’ll be right either way.', 'Roasts are only served inside. You can have a drink on the terrace before or after, looking over the vines.')
 + h2('Can you bring the dog?') + p('There’s a dog-friendly part of the restaurant for lunch from Monday to Saturday, and dogs can come into the bar and onto the terrace. The Sunday page doesn’t mention them, so check before you turn up with one.')
 + h2('Lunch on other days') + p('Lunch runs from noon to 4pm, Monday to Saturday. The winter 2027 menu has braised beef with smoked cheddar mash, hake in a chowder with chorizo, Welsh sirloin, and a miso aubergine curry that’s vegan. The kitchen has two AA Rosettes.',
     'It doesn’t show prices for the mains. The hotel’s dinner offers allow £50 each for three courses, so use that as a guide.')
 + h2('Make a day of it') + ul('<b>A tasting:</b> £25 for an hour to an hour and a half with three of its Cariad wines, all year. Book your table for at least 90 minutes after it starts.', '<b>A walk:</b> there’s a short one through the woods and round two lakes on the estate.', '<b>Stay over:</b> on some Sundays there’s a room, breakfast and £40 each towards the three courses as one package. It isn’t on over bank holidays, and you book dinner separately.')
 + p('[glyndwr-vineyard|Glyndwr] near Cowbridge has a Saturday tour with lunch and llamas, and [st-hilary-vineyard|St Hilary] has a cottage by the vines.')
 + faq([('Do you need to book Sunday lunch at Llanerch?', 'Book if you can. The website takes bookings online for Sundays, and it’s where they ask about any allergies.'), ('Is Llanerch open for Sunday dinner?', 'Yes. The roast menu is served again in the evening.'), ('Where is Llanerch Vineyard?', 'At Hensol in the Vale of Glamorgan, CF72 8GG, two minutes’ drive from Junction 34 of the M4.')])
 + src(f'From Llanerch Vineyard’s own website and menus, read on {DAY}. The Sunday menu is a sample, so dishes change.')
 + more(('/v/llanerch-vineyard', 'Llanerch: tastings and rooms'), ('/guide/chalk-restaurant-wiston', 'Chalk at Wiston, Sussex'), LUNCH),
 ['llanerch-vineyard', 'glyndwr-vineyard', 'st-hilary-vineyard'], 'Sunday lunch at Llanerch', ('/wales/', 'Welsh vineyards'))

# links from the guides that already list them
for q, old, new in (('guide/vineyard-restaurants-uk.html', '<td>The Swan</td>', '<td><a href="/guide/the-swan-chapel-down">The Swan</a></td>'), ('guide/kent-vineyards-with-restaurants.html', 'The Swan', '<a href="/guide/the-swan-chapel-down">The Swan</a>'),
                    ('guide/vineyard-restaurants-uk.html', '<td>Chalk</td>', '<td><a href="/guide/chalk-restaurant-wiston">Chalk</a></td>'), ('guide/vineyards-with-restaurants.html', 'Chalk', '<a href="/guide/chalk-restaurant-wiston">Chalk</a>'),
                    ('guide/vineyard-restaurants-uk.html', '<td>The Leaping Hare</td>', '<td><a href="/guide/the-leaping-hare-wyken">The Leaping Hare</a></td>'),
                    ('guide/vineyard-restaurants-uk.html', '<td>Roots Restaurant</td>', '<td><a href="/guide/llanerch-sunday-lunch">Roots Restaurant</a></td>'), ('v/llanerch-vineyard.html', 'Roots Restaurant', '<a href="/guide/llanerch-sunday-lunch">Roots Restaurant</a>')):
    s = rd(q); i = s.find('<main')
    if new in s: continue
    j = s.find(old, s.find('</h1>', i)); k = j
    while k > 0 and re.search(r'<a\b[^>]*$|<a\b[^>]*>[^<]*$', s[max(0, k - 300):k]): k = s.find(old, k + 5)
    if k > 0: wr(q, s[:k] + new + s[k + len(old):])
    print(q, 'linked' if k > 0 else 'NO PLACE FOUND')
for k, v_ in MADE.items(): print(k, v_)
