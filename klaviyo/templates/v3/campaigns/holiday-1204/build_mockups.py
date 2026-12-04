"""Holiday season start (4 dec 2026): A budget-tegels, B cadeau per bestedingsniveau, C brief van Benjamin. Voorbeelden, nog niet in Klaviyo.
Gebruik: python3 -I build_mockups.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, '..', 'bf-1127', '_tools', 'build.py')
src = open(B).read().split("def product_block")[0]
g = {'__file__': B}; exec(src, g)
p, row, signoff, shell, FIRST, btn, topbar, a = (g[k] for k in ('p','row','signoff','shell','FIRST','btn','topbar','a'))
INK, MUTED, LINE, RED, PANEL, SERIF, SANS = (g[k] for k in ('INK','MUTED','LINE','RED','PANEL','SERIF','SANS'))
_btn = btn
def btn(label, href):  # ronde knop (pill), Floris 4 dec
    return _btn(label, href).replace('border-radius:4px;', 'border-radius:999px;').replace('style="display:block;', 'style="display:block;border-radius:999px;')
SITE = 'https://siraatskitchen.com'
def L(path, content): return f'{SITE}{path}{"&" if "?" in path else "?"}utm_source=klaviyo&utm_medium=email&utm_campaign=holiday-1204&utm_content={content}'
def IMG(kind, name, w=600): return f'https://cdn.shopify.com/s/files/1/0907/0877/1156/{kind}/{name}?width={w}&format=pjpg'
SALE = '/collections/black-friday-sale-70-off-copy'
GUIDE = '/pages/gift-guide'
TIERS = [
 ('Under $100', 'From $19. Utensils, trivets, aprons, and the Titanium Pan Pro at $99.', SALE + '?filter.v.price.lte=99.99&sort_by=price-descending', IMG('files', 'siraat-holiday-couple-unwrapping-board-fireplace-4x5.webp')),
 ('Under $200', 'The Hammered Pan Pro, our #1 seller, at $144.', SALE + '?filter.v.price.lte=199.99&sort_by=price-descending', IMG('files', 'siraat-holiday-gift-guide-hammered-pan-pro-gift-unwrapping-4x5.webp')),
 ('Under $500', 'The 6-piece pan set with lids at $349.', SALE + '?filter.v.price.lte=499.99&sort_by=price-descending', IMG('files', 'siraat-holiday-set-inside-green-gift-box-4x5.webp')),
 ('$500 and up', 'The 12-piece set at $649. A whole kitchen in one box.', SALE + '?filter.v.price.gte=500&sort_by=price-descending', IMG('files', 'siraat-holiday-gift-guide-12pc-cookware-set-christmas-morning-4x5.webp')),
]
HERO = IMG('collections', 'siraat-holiday-hero-product-trio-desktop-16x9.webp', 1200)
def h(t, size=40, pad='0 0 14px 0', align='left'):
    return f'<div class="h2" style="font-family:{SERIF};font-size:{size}px;line-height:{size+4}px;color:{INK};padding:{pad};text-align:{align};">{t}</div>'
def kicker(t, align='left'):
    return f'<div style="font-family:{SANS};font-size:12px;letter-spacing:2px;font-weight:700;color:{RED};padding:0 0 10px 0;text-align:{align};">{t}</div>'
def hero(src, href, alt):
    return f'<a href="{href}"><img src="{src}" width="600" alt="{alt}" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></a>'
HERO_A = 'https://cdn.klaviyomail.com/company/TdtTzz/images/68d5197c-06e1-4562-ae5a-dbf613c8159d.jpeg'  # A-hero.jpg in Klaviyo, image 416298457
TRUST = p('30-day returns, also after the holidays &middot; 75-year warranty &middot; 100,000+ cooks', 13, 19, MUTED, '12px 0 0 0', 'center')

# ---------- A: budget-tegels
def tile(t, d, href, img, c):
    return (f'<td width="50%" valign="top" style="padding:6px;"><a href="{L(href, c)}" style="text-decoration:none;">'
            f'<img src="{img}" width="270" alt="{t}" style="display:block;width:100%;height:auto;border:0;border-radius:8px;"></a>'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="padding:12px 2px 0 2px;">'
            f'<div style="font-family:{SERIF};font-size:26px;line-height:30px;color:{INK};">{t}</div>'
            f'<div style="font-family:{SANS};font-size:14px;line-height:20px;color:{MUTED};padding:6px 0 8px 0;">{d}</div>'
            f'<a href="{L(href, c)}" style="font-family:{SANS};font-size:12px;letter-spacing:1.2px;font-weight:700;color:{RED};text-decoration:none;">SHOP {t.upper()} &rarr;</a>'
            f'</td></tr></table></td>')
grid = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + ''.join(
    '<tr>' + tile(*TIERS[i], f'tier{i+1}') + tile(*TIERS[i+1], f'tier{i+2}') + '</tr>' for i in (0, 2)) + '</table>'
bodyA = (topbar('HOLIDAY SALE &middot; UP TO 72% OFF') +
    '<tr><td bgcolor="#FFFFFF" style="padding:0;">' + hero(HERO_A, L(GUIDE, 'hero'), 'The holiday season has started. A gift for every budget.') + '</td></tr>\n' +
    row(p(f'Hey {FIRST}, the holiday sale is on, with up to 72% off. Not everyone has the same budget this year, so we sorted our gift guide by price. Every gift on it comes with the same 75-year warranty.', 16, 25, INK, '0 0 6px 0', 'center'), pad='32px 40px 18px 40px') +
    row(grid, pad='0 34px 10px 34px') +
    row(btn('Shop the gift guide', L(GUIDE, 'cta')) + TRUST + p('', pad='0'), pad='14px 40px 18px 40px') +
    row(p('Not sure what they want? A digital gift card arrives instantly and never goes out of style. ' + a('Get a gift card', L('/products/e-gift-card', 'giftcard')) + '.', 15, 23, INK, '0 0 14px 0') + signoff(), pad='8px 40px 36px 40px'))

# ---------- B: cadeau per bestedingsniveau (drempels nog invullen: [X] en [Y])
def gift_row(level, title, worth, img, c):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {LINE};border-radius:8px;margin:0 0 12px 0;"><tr>'
            f'<td width="160" valign="middle" style="padding:0;"><img src="{img}" width="160" alt="{title}" style="display:block;width:160px;height:auto;border:0;border-radius:8px 0 0 8px;"></td>'
            f'<td valign="middle" style="padding:16px 18px;">'
            f'<div style="font-family:{SANS};font-size:12px;letter-spacing:1.5px;font-weight:700;color:{RED};">{level}</div>'
            f'<div style="font-family:{SERIF};font-size:26px;line-height:30px;color:{INK};padding:6px 0 4px 0;">{title}</div>'
            f'<div style="font-family:{SANS};font-size:14px;line-height:20px;color:{MUTED};">{worth}</div></td></tr></table>')
bodyB = (topbar('HOLIDAY SALE &middot; UP TO 72% OFF + FREE GIFTS') +
    row(hero(HERO, L(SALE, 'hero'), 'Siraat titanium pans ready for the holidays'), pad='0') +
    row(kicker('THE HOLIDAY SEASON HAS STARTED') + h('The more you give, the more you get', 38) +
        p(f'Hey {FIRST}, the holiday sale is live: up to 72% off. On top of that, every order unlocks a free gift. Spend a little more and the gift gets bigger. It is added at checkout automatically.', 16, 25), pad='32px 40px 10px 40px') +
    row(gift_row('ORDERS OVER $[X]', 'Free Titanium Cutting Board', 'Worth $99', TIERS[0][3], 'gift1') +
        gift_row('ORDERS OVER $[Y]', 'Free Hammered Pizza Steel', 'Worth $149', IMG('files', 'siraat-holiday-friends-flash-kitchen-party-4x5.webp'), 'gift2'), pad='6px 40px 6px 40px') +
    row(h('Where to start', 28, '10px 0 8px 0') +
        ''.join(p(f'<b>{t}</b> &middot; {d} ' + a('Shop', L(href, f'tier{i+1}')), 15, 23, INK, '0 0 8px 0') for i, (t, d, href, _) in enumerate(TIERS)), pad='4px 40px 10px 40px') +
    row(btn('Shop the holiday sale', L(SALE, 'cta')) + TRUST, pad='10px 40px 18px 40px') +
    row(signoff(), pad='8px 40px 36px 40px'))

# ---------- C: brief van Benjamin
bodyC = (row(p(f'Hey {FIRST},') +
    p('The holiday season has officially started, and so has our holiday sale: up to 72% off everything on the site.') +
    p('I know this year a lot of people are watching what they spend. So instead of telling you what to buy, here is the whole gift guide sorted by budget:') +
    ''.join(p(f'<b>{a(t, L(href, f"tier{i+1}"))}</b> &middot; {d}', 16, 25, INK, '0 0 8px 0') for i, (t, d, href, _) in enumerate(TIERS)) +
    p('Whatever you pick, it gets the same 75-year warranty as our biggest set. And if it is not right, you have 30 days to send it back, also after the holidays.', pad='14px 0 14px 0') +
    p('Thank you for cooking with us this year.') + signoff(), pad='32px 40px 20px 40px') +
    row(hero(IMG('files', 'siraat-holiday-gift-guide-hammered-pan-pro-holiday-dinner-4x5.webp'), L(GUIDE, 'image'), 'Holiday dinner cooked in a Siraat Hammered Pan Pro') +
        p('P.S. The full gift guide, with photos, is ' + a('right here', L(GUIDE, 'ps')) + '.', 15, 23, MUTED, '16px 0 0 0'), pad='0 40px 36px 40px'))

out = {'A-budget-tegels': ('A gift for every budget, up to 72% off', 'The holiday season has started. Our gift guide, sorted by price.', bodyA),
       'B-cadeau-per-niveau': ('The holiday season has started: free gifts inside', 'Up to 72% off, plus a free gift that grows with your order.', bodyB),
       'C-brief-benjamin': ('Our gift guide, sorted by budget', 'From $19 to the full 12-piece set. All up to 72% off.', bodyC)}
for k, (t, pre, body) in out.items():
    html = shell(t, pre, body)
    assert '—' not in html
    open(os.path.join(HERE, f'{k}.html'), 'w').write(html)
    pv = html.replace(FIRST, 'Sarah'); pv = re.sub(r'\{%.*?%\}', '#', pv); pv = re.sub(r'\{\{.*?\}\}', '', pv)
    open(os.path.join(HERE, f'.{k}-pv.html'), 'w').write(pv)
print('ok')
