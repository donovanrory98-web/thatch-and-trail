# v55 (18 Dec 2026, Wren): Woodchurch corrections from the estate (John, 18 Dec), Burn Valley update (Mathew Abbey, 18 Dec),
# What's on: 9 new events (Aldwick 1, Brecks 2, Burnt House 4, Chet Valley 1, Woodchurch 1). No prices (site rule).
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
V = lambda s: os.path.join(ROOT, 'site/v', s + '.html')
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, t): open(p, 'w', encoding='utf-8').write(t)
def sub1(t, old, new):
    assert t.count(old) == 1, (old[:60], t.count(old)); return t.replace(old, new)
def box(label, h, body): return f'<div class="estate-answer"><span>{label}</span><h3>{h}</h3><p>{body}</p></div>'
C = 'Confirmed by the estate'

# ---- Woodchurch
p = V('woodchurch-wine-estate'); t = rd(p)
seal = re.search(r'<p class="verified-note">.*?</p>', rd(V('burn-valley-vineyard')), re.S).group(0).replace('October 2026', 'December 2026')
t = sub1(t, '<p class="lmeta">Woodchurch · Kent</p>\n', '<p class="lmeta">Woodchurch · Kent</p>\n' + seal + '\n')
t = sub1(t, '<p class="verified-lead">From Woodchurch Wine Estate’s own website, October 2026. We’re checking these details with the estate, so confirm before you travel.</p>',
 '<p class="verified-lead">Checked with Woodchurch Wine Estate in December 2026. The estate is closed from 21 December 2026 and reopens on 14 January 2027.</p>')
t = sub1(t, '<div class="estate-answer"><span>Tours</span><h3>Free walk or a guided tour</h3><p>Pick up a map at the bar for the <strong>free self-guided tour</strong> (about 20 minutes), or book the <strong>guided tour and tasting</strong> (about an hour and a quarter). <strong>Wine flights</strong> need no booking.</p></div>',
 box(C, 'Winter closure', 'Closed from <strong>21 December 2026 to 13 January 2027</strong>, reopening on <strong>14 January 2027</strong>.') +
 box(C, 'Guided tour and tasting', 'The guided tour is <strong>1 hour 30 minutes</strong>, on <strong>Saturdays at 11am</strong>: a vineyard walk and a tutored tasting of four estate wines. <strong>Walk-in wine flights</strong> need no booking.') +
 '<div class="estate-answer"><span>From their website</span><h3>Free self-guided tour</h3><p>Pick up a map at the bar for the <strong>free self-guided tour</strong> (about 20 minutes).</p></div>')
t = sub1(t, '<div class="estate-answer"><span>Food</span><h3>Boards, hot plates and pizza</h3><p>Snacks, <strong>cheese or charcuterie boards</strong> and hot plates, with <strong>stone-baked pizzas Friday to Sunday</strong>. Book ahead to be sure of food.</p></div>',
 box(C, 'Boards, hot plates, pizza and Sunday roasts', 'Snacks, <strong>boards</strong> and hot plates, with <strong>stone-baked pizzas Friday to Sunday</strong>, plus <strong>pre-booked winter Sunday roasts</strong>. Woodchurch won <strong>Gold at the Taste of Kent Awards 2026</strong> (Best Casual Food &amp; Drink Experience).') +
 box(C, 'Dogs on leads are welcome', 'Well-behaved dogs on leads are welcome on the <strong>terrace</strong>, along the <strong>vineyard trail</strong>, and <strong>downstairs inside on cooler days</strong>.') +
 box(C, 'Places to stay', 'There is <strong>no accommodation on site</strong>.'))
t = sub1(t, '<div class="fq"><h3>Can you visit Woodchurch without booking?</h3><p>Yes, for drinks, wine flights and the free self-guided tour. Book the guided tour, and book ahead to guarantee food.</p></div>',
 '<div class="fq"><h3>Can you visit Woodchurch without booking?</h3><p>Yes, for drinks, wine flights and the free self-guided tour. Book the guided tour, and book ahead to guarantee food.</p></div><div class="fq"><h3>Are dogs allowed at Woodchurch Wine Estate?</h3><p>Yes. Well-behaved dogs on leads are welcome on the terrace, along the vineyard trail and downstairs inside on cooler days.</p></div><div class="fq"><h3>Is Woodchurch Wine Estate closed over Christmas?</h3><p>Yes, from 21 December 2026 to 13 January 2027. It reopens on 14 January 2027.</p></div>')
t = sub1(t, '<div><dt>Food on site</dt><dd>Boards, hot plates, pizza Fri–Sun</dd></div>',
 '<div><dt>Food on site</dt><dd>Boards, hot plates, pizza Fri–Sun, winter Sunday roasts (pre-book)</dd></div><div><dt>Dogs</dt><dd>On leads: terrace, vineyard trail, downstairs on cooler days</dd></div><div><dt>Stay on site</dt><dd>No accommodation</dd></div><div><dt>Closed</dt><dd>21 Dec 2026 to 13 Jan 2027</dd></div>')
t = sub1(t, '<div><dt>Tours &amp; tastings</dt><dd>Free self-guided tour; guided tours to book</dd></div>', '<div><dt>Tours &amp; tastings</dt><dd>Free self-guided tour; guided tour Saturdays 11am (1 hr 30)</dd></div>')
wr(p, t)

# ---- Burn Valley
p = V('burn-valley-vineyard'); t = rd(p)
t = sub1(t, 'Estate-verified · October 2026', 'Estate-verified · December 2026')
anchor = '<div class="estate-answer"><span>Confirmed by the estate</span><h3>February and March</h3>'
assert t.count(anchor) == 1
t = t.replace(anchor,
 box(C, 'Formal tastings in 2027', 'Formal tastings run <strong>every Saturday after Easter</strong>, and on <strong>Thursdays in July and August</strong>.') +
 box(C, 'Easter weekend', 'Two tasting options run over Easter weekend, with <strong>different food on each day</strong>.') +
 box(C, 'Still to come', 'Steak nights and secret suppers are due to be released in <strong>February</strong>, along with a <strong>seafood festival on a bank holiday weekend in May</strong>. A summer party is also available.') + anchor)
t = sub1(t, '<div class="fq"><h3>When does Burn Valley’s wine bar reopen?</h3>', '<div class="fq"><h3>When are Burn Valley’s formal tastings in 2027?</h3><p>Every Saturday after Easter, and on Thursdays in July and August.</p></div><div class="fq"><h3>When does Burn Valley’s wine bar reopen?</h3>')
wr(p, t)

# ---- Events
fp = os.path.join(ROOT, 'data/events.json'); d = json.load(open(fp, encoding='utf-8'))
def ev(slug, day, when, text, src, url, end=None):
    d['events'].append({'slug': slug, 'start': day, 'end': end or day, 'when': when, 'text': text, 'src': src, 'url': url})
BH = 'https://www.burnthousevineyard.co.uk/upcoming-events'
ev('woodchurch-wine-estate', '2027-01-14', 'Thu 14 Jan', 'Woodchurch reopens: the estate is back after its winter break, open Thursday to Sunday.', 'estate', 'https://woodchurchwine.co.uk/pages/visit-us')
ev('aldwick-estate', '2027-01-10', 'Sun 10 Jan, 11am to 3pm', 'Wedding open day at Aldwick Estate: explore the barns and grounds and meet the team and suppliers. Free entry; reserve a place.', 'website', 'https://aldwickestate.co.uk/whatson')
ev('brecks-vineyard', '2026-12-20', 'Sun 20 Dec, 11am to 4pm', 'Slow Sunday at Brecks Vineyard: no tickets and no rush. Wander the vines with a glass of Brecks Bacchus, coffee or something to eat. Family and dog friendly.', 'website', 'https://brecksvineyard.com/events/')
ev('brecks-vineyard', '2027-01-31', 'Sun 31 Jan, 4pm to 6pm', 'Wine masterclass, winter warmer reds: an informative, relaxed tasting of rich, spicy red wines with Jim Gore from the Global Wine Academy.', 'website', 'https://brecksvineyard.com/events/')
for day, when, name in [('2027-01-07', 'Thu 7 Jan', 'Posh Crisps & Nostalgic Favourites'), ('2027-01-21', 'Thu 21 Jan', 'Hidden Gems of English Wine'),
                        ('2027-02-11', 'Thu 11 Feb', 'Chocolate & Wine'), ('2027-02-25', 'Thu 25 Feb', 'Bacchus & Friends')]:
    ev('burnt-house-vineyard', day, when, f'{name}: a ticketed Thursday evening event at Burnt House Vineyard in Suffolk. Book ahead.', 'website', BH)
ev('chet-valley-vineyard', '2027-01-23', 'Sat 23 Jan, 6pm to 9pm', 'Burns Night at Chet Valley Vineyard, from 6pm to 9pm. Book ahead.', 'website', 'https://chetvineyard.co.uk/product/burns-night-23rd-january-2027-6-9pm/')
json.dump(d, open(fp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(ROOT, 'data/events_cursor.txt'), 'w').write('extonparkvineyard\n')
print('ok', len(d['events']))
