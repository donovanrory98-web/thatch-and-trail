"""v69, 31 Dec 2026: the best English Bacchus and the best English Pinot Noir, every medal with what a bottle costs.
Why: a rival's biggest page is its list of English reds, and nobody lists these two grapes with prices. The medal tables that rank are
paywalled, or years old, or don't say what anything costs.
Facts: medals from data/winegb_2026.json. Prices, strengths and tastes from each winery's own online shop, read on 31 December 2026 and kept in
data/bottle_prices.json. Re-read them every quarter: vintages change in spring. Safe to run again.
Uses guide(), table(), faq() and the rest from build_v61_articles.py, so the pages look the same."""
import os, re, json, statistics
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_v61_articles.py'); __file__ = _p
_s = open(_p, encoding='utf-8').read(); exec(compile(_s[:_s.index('# ------------------------------------------------------------------ 1. what a tour costs')], _p, 'exec'))
def cut(a, b): i = _s.index(a); return _s[i:_s.index(b, i)]
exec(cut('VR = [(', 'assert {a for a, _ in VR}')); exec(cut('EL = {', '\n')); exec(cut("TOWN = lambda", '\n'))
mark = lambda k: {'gold': 'Gold', 'silver': 'Silver', 'bronze': 'Bronze'}[k]; who = lambda name, slug: L(slug, name) if slug else E(name)
B = json.load(open(ROOT + '/data/bottle_prices.json', encoding='utf-8')); PB = B['prices']
def visit(slugs): return rows([(s, f'{TOWN(s)}. ' + (EL[s] if s in EL else f'Tour and tasting {"from " if P[s]["from"] else ""}{money(P[s]["price"])}: {P[s]["what"]}.')) for s in slugs])
def cost(k):
    x = PB[k]; a = f'<a href="{x["url"]}" rel="noopener">{money(x["price"])}</a>'
    return a + (f', for the {x["now"]}' if x.get('now') else '') + (', sold out' if x.get('gone') else '')
key = lambda r: f'{r[2]}|{r[1]}'
O = {'gold': 0, 'silver': 1, 'bronze': 2}
def priced(R): return sorted([r for r in R if key(r) in PB], key=lambda r: (O[r[0]], PB[key(r)]['price']))
def others(R): return sorted([r for r in R if key(r) not in PB], key=lambda r: O[r[0]])
nm = lambda r: re.sub(r' 20\d\d$', '', r[1])  # one maker puts the year in the name
def bottles(cap, R): return table(cap, ('Wine', 'Medal', 'Bottle', 'Made by', 'What it’s like'), [(f'{E(nm(r))}<br><small>{r[5] if r[5] != "NV" else "Non-vintage"}</small>', mark(r[0]), cost(key(r)), who(r[2], r[3]) + ', ' + E(r[4]), E(PB[key(r)]['like'])) for r in priced(R)])
def rest(cap, R): return table(cap, ('Wine', 'Medal', 'Made by', 'County'), [(f'{E(nm(r))}<br><small>{r[5]}</small>', mark(r[0]), who(r[2], r[3]), E(r[4])) for r in others(R)])
SHOP = f'Prices are for one bottle from the winery’s own online shop, before delivery, read on {DAY}. The tastes are boiled down from each maker’s notes. '
AWARD = p('The WineGB Awards are run by Wines of Great Britain, the trade body, and only take wine from England and Wales. In 2026 the judges tasted 372 wines and gave out 340 medals. Producers choose what to send in, so a good one can be missing because nobody entered it.')
MEDALS = f'Medals: <a href="https://winegb.co.uk/wines/awards/" rel="noopener">WineGB Awards 2026</a>, read on {DAY}. '

# ------------------------------------------------------------------ Bacchus
BA = MED['bacchus']; pb = priced(BA); v = sorted(PB[key(r)]['price'] for r in pb); bn = len(v); mid = statistics.median(v)
assert len(BA) == 28 and bn == 18 and (v[0], v[-1], mid) == (16, 36, 20.5) and sum(x < 20 for x in v) == 8, (bn, v, mid)
bv = list(dict.fromkeys(r[3] for r in BA if r[3])); yrs = {y: sum(r[5] == y for r in BA) for y in ('2025', '2024', '2023')}; assert yrs == {'2025': 15, '2024': 10, '2023': 3}, yrs
guide('best-english-bacchus', 'Best English Bacchus: 28 Medal Winners of 2026, with Prices', 'Every English Bacchus with a medal at the 2026 WineGB Awards, what a bottle costs at the winery (from £16), what it tastes like and where you can try it.',
 'The best English Bacchus: every 2026 medal winner, with prices', '[balfour-winery|Balfour]’s Liberty’s Bacchus 2025, from Kent, is the best one on the 2026 results. It won gold, 96 points and a trophy at the WineGB Awards, and it’s £25. [chapel-down-winery|Chapel Down]’s is £16. Here are all 28 with a medal, and what 18 of them cost.',
 h2('Which should you buy?') + picks([
  ('The winner:', 'Liberty’s Bacchus 2025 from [balfour-winery|Balfour], £25. Crisp apple, rose and a bit of spice from a touch of barrel ageing.'),
  ('Under £20:', 'there are eight. Two Beacons in Worcestershire and [chapel-down-winery|Chapel Down] in Kent are the cheapest at £16.'),
  ('If you like Sauvignon Blanc:', 'The Gregarious Goose from [birchden-vineyards|Birchden], £19.95. Lemon, pear and a hint of elderflower.'),
  ('For a special dinner:', 'Kit’s Coty from [chapel-down-winery|Chapel Down], £36. It’s aged in French oak, so it’s more pineapple than hedgerow.'),
  ('With the cheese:', 'Entice from [hattingley-valley|Hattingley Valley], £27. It’s the one sweet wine here, and it’s made for blue cheese.'),
  ('Organic:', '[winklestone-vineyard|Winklestone] in Ashdown Forest, £19.50.'),
  ('One to keep:', 'Darnibole 2023 from [camel-valley|Camel Valley], £19.95. Camel Valley recommends ageing it, and says its slope is the only single vineyard in the UK with a protected name of its own.')])
 + h2(f'What a bottle costs: {bn} of the 28') + p(f'The middle price is £20.50. They run from £16 to £36, and each one links to the winery’s shop. Producers with a link have their own page here too.')
 + bottles('English Bacchus wines with a 2026 WineGB medal and their price', BA)
 + h2(f'The other {len(BA) - bn} with a medal') + p('These won a medal as well. They aren’t in a shop we could read, so there’s no price.') + rest('More English Bacchus wines with a 2026 WineGB medal', BA)
 + h2('What does Bacchus taste like?') + p('Hedgerow, mostly. Elderflower turns up in seven of the 18 makers’ notes and grapefruit in five, with nettle, gooseberry, lime and peach behind them. Nearly all of it is dry and sharp. [chapel-down-winery|Chapel Down] and [camel-valley|Camel Valley] both call theirs England’s answer to Sauvignon Blanc, and that’s a fair way in.',
  'It isn’t strong. The ones above run from 11% to 13%. If a label says fumé, or mentions oak or barrels, expect less flower and more weight.')
 + h2('What to eat with it') + p('Fish. Seven of the makers suggest seafood, from prawns to grilled fish. [balfour-winery|Balfour] says asparagus, artichoke or goat’s cheese. Two Beacons puts its £16 bottle next to a curry, and [woodchester-valley|Woodchester Valley] goes for a Thai chicken dish.')
 + h2('Which year should you look for?') + p(f'Fifteen of the 28 medals went to 2025, ten to 2024 and three to 2023. Several shops have already moved on a year. Chapel Down won its medal with the 2024 and now sells the 2025, so check the label if you’re after the exact wine.')
 + h2('Where to taste them') + visit(bv)
 + h2('How the awards work') + AWARD
 + faq([('What’s the best English Bacchus?', '[balfour-winery|Balfour]’s Liberty’s Bacchus 2025, on the 2026 WineGB results. It also took the trophy for best still white that isn’t Chardonnay.'), ('How much is a bottle of English Bacchus?', 'About £20 from the winery. Of the 18 we could price, eight are under £20 and only one is over £30.'), ('Is Bacchus sweet or dry?', 'Dry, nearly always. Hattingley Valley’s Entice is the exception on this page.'), ('Is Bacchus an English grape?', 'It was bred in Germany in 1933, from Silvaner, Riesling and Müller-Thurgau. It ripens early, which is why it took to England.')])
 + src(MEDALS + SHOP + OWN) + more(('/guide/best-english-pinot-noir', 'Best English Pinot Noir'), ('/guide/best-english-white-wine', 'Best English white wine'), ('/guide/best-english-sparkling-wine', 'Sparkling gold medals')), bv, 'English Bacchus')

# ------------------------------------------------------------------ Pinot Noir
PN = [r for r in MED['red'] if r[6] in ('Pinot Noir', 'Pinot Noir Précoce')]; pp = priced(PN); w = sorted(PB[key(r)]['price'] for r in pp); pn = len(w); pmid = statistics.median(w)
pc = [sum(r[0] == k for r in PN) for k in O]; prec = sum(r[6] != 'Pinot Noir' for r in PN); py = {y: sum(r[5] == y for r in PN) for y in ('2025', '2024', '2022')}
assert len(PN) == 25 and pn == 15 and pc == [2, 14, 9] and prec == 4 and (w[0], w[-1], pmid) == (19.99, 42, 28), (len(PN), pn, pc, prec, w, pmid)
assert py == {'2025': 2, '2024': 14, '2022': 7}, py
VRD = dict(VR); pv = list(dict.fromkeys(r[3] for r in PN if r[3])); kent = sum(r[4] == 'Kent' for r in PN); assert kent == 8, kent
guide('best-english-pinot-noir', 'Best English Pinot Noir: 25 Medal Winners of 2026 & Prices', 'All 25 English Pinot Noir reds with a medal at the 2026 WineGB Awards, what 15 of them cost at the winery (£19.99 to £42) and where you can taste them.',
 'The best English Pinot Noir: every 2026 medal winner, with prices', '[simpsons-wine-estate|Simpsons]’ Rabbit Hole 2024, from near Canterbury, was named Best Still Pinot Noir at the 2026 WineGB Awards. The only other gold went to [flint-vineyard|Flint]’s Précoce 2024, from Norfolk, and that’s £20. Here are all 25 with a medal, and what 15 of them cost.',
 h2('Which should you buy?') + picks([
  ('The one with the trophy:', 'Rabbit Hole from [simpsons-wine-estate|Simpsons]. The shop has moved on to the 2025, at £32.'),
  ('A gold for £20:', 'Précoce 2024 from [flint-vineyard|Flint]. It’s the cheapest one here you can buy today.'),
  ('Light, for a summer lunch:', 'Oasthouse from [warehorne-vineyard|Warehorne] on Romney Marsh, £22. Raspberry, cranberry and baked peach.'),
  ('With a bit more behind it:', 'the 2024 Précoce from Two Beacons in Worcestershire, £24. Half of it spent time in oak.'),
  ('To put away:', '[lyme-bay-winery|Lyme Bay]’s 2024, £27.50. The winery says it will keep getting better for years.'),
  ('Organic:', 'Woodhouse Pinot from [oxney-organic-estate|Oxney], £27. It’s a mix of years, topped up each harvest.'),
  ('From a supermarket:', 'the 2024 Pinot Noir that [balfour-winery|Balfour] makes for Marks &amp; Spencer. It won silver.')])
 + h2(f'What a bottle costs: {pn} of the 25') + p('The middle price is £28, which is £7.50 more than an English <a href="/guide/best-english-bacchus">Bacchus</a>. Each price links to the winery’s shop.')
 + bottles('English Pinot Noir wines with a 2026 WineGB medal and their price', PN)
 + h2(f'The other {len(PN) - pn} with a medal') + p('No price here, because we couldn’t find that exact wine in the winery’s own shop.') + rest('More English Pinot Noir wines with a 2026 WineGB medal', PN)
 + h2('What’s English Pinot Noir like?') + p('Light. The makers’ notes are full of cherry, raspberry and cranberry, with pepper or spice now and then. The bottles we could check are 11% to 13%. [balfour-winery|Balfour] and [burnt-house-vineyard|Burnt House] both tell you to serve theirs slightly chilled.',
  'It goes with chicken, pork, duck, mushrooms and lamb. If you want a big, dark red for a steak, this isn’t it.')
 + h2('What does Précoce mean?') + p(f'It’s an early-ripening Pinot Noir. The grapes are ready sooner, which is a real help in an English September. Four of the 25 are Précoce, from [flint-vineyard|Flint], [three-choirs-vineyard|Three Choirs], [burnt-house-vineyard|Burnt House] and Two Beacons.')
 + h2('Which year, and which county?') + p('Fourteen of the 25 are 2024s and seven are 2022s. Just two are from 2025, which was very young when they were judged. Kent has eight of the medals, far more than anywhere else.')
 + h2('Where to taste them') + rows([(s, VRD.get(s) or EL.get(s) or f'{TOWN(s)}. Weekend tastings with small plates, from £45.') for s in pv])
 + h2('How the awards work') + AWARD
 + faq([('What’s the best English Pinot Noir?', '[simpsons-wine-estate|Simpsons]’ Rabbit Hole 2024, which won gold and the Best Still Pinot Noir trophy in 2026.'), ('Is English Pinot Noir any good?', 'Twenty-five of them won a medal in 2026. Go in expecting something light, with cherry and raspberry, and you won’t be let down.'), ('How much does it cost?', 'From £19.99 to £42 at the winery, with £28 in the middle.'), ('What other reds does England make?', 'Rondo, Dornfelder, Divico and Gamay, among others. They’re all on our list of <a href="/guide/best-english-red-wine">the best English red wine</a>.')])
 + src(MEDALS + SHOP + OWN) + more(('/guide/best-english-bacchus', 'Best English Bacchus'), ('/guide/best-english-red-wine', 'All 37 reds with a medal'), ('/guide/best-english-sparkling-wine', 'Sparkling gold medals')), pv, 'English Pinot Noir')
for k, (a, w_) in MADE.items(): print(f'{w_:5} words  {k}')
