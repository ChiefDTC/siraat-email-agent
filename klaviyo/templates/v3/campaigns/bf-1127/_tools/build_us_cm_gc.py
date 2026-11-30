"""Cyber Monday US ma 30 nov 12:00 lokaal: tekstbrief Floris (bedankt, Cyber Monday verlengd, + $20 gift card per order, CS stuurt na). Codes LUCKY499, FLASH119, FLASHWOK, FLASHDEEP, FLASHROAST, FLASHBOARD.
Afgeleid van build_us_text.py (US vr 27 nov 08:00 (vervangt HS Email 15 US): tekstbrief Benjamin, copy v4 uit ../us-0800-text-copy.md.
Links met code per product (BF499, PANPRO15, WOKDEEP10), alleen via de mail. Op verzoek Floris 27 nov: platte tekst, geen header/logo/footer, alleen minimale afmeldregel.
Gebruik: python3 -I build_us_text.py"""
import os, re
T = os.path.dirname(os.path.abspath(__file__)); C = os.path.dirname(T)
src = open(os.path.join(T, 'build.py')).read().split("os.makedirs(os.path.join(T, '.preview')")[0]
g = {'__file__': os.path.join(T, 'build.py')}; exec(src, g)
p, a, btn, row, signoff, shell, FIRST, MUTED, SANS, INK = (g[k] for k in ('p','p','btn','row','signoff','shell','FIRST','MUTED','SANS','INK'))
SITE = 'https://siraatskitchen.com'
def a(t, href): return f'<a href="{href}" style="color:#1155CC;text-decoration:underline;">{t}</a>'
CODE = {'/products/titanium-hammered-cookware-set': 'LUCKY499', '/products/original-siraat-100-pure-titanium-pan-with-hammered-pattern': 'FLASH119',
        '/products/titanium-hammered-wok-pan-pro': 'FLASHWOK', '/products/titanium-hammered-deep-pan-pro': 'FLASHDEEP',
        '/products/titanium-hammered-roasting-pan': 'FLASHROAST', '/products/titanium-cutting-board-v2': 'FLASHBOARD'}
def L(path, c): return f'{SITE}/discount/{CODE[path]}?redirect={path}&utm_source=klaviyo&utm_medium=email&utm_campaign=cm-1130-us-giftcard&utm_content={c}'
SET = '/products/titanium-hammered-cookware-set'
STD = '/products/original-siraat-100-pure-titanium-pan-with-hammered-pattern'
WOK = '/products/titanium-hammered-wok-pan-pro'
DEEP = '/products/titanium-hammered-deep-pan-pro'
ROAST = '/products/titanium-hammered-roasting-pan'
BOARD = '/products/titanium-cutting-board-v2'
def head(t): return p(f'<b>{t}</b>', pad='10px 0 4px 0')
GC = ' + a $20 gift card'
body = (p(f'Hey {FIRST},') +
    p('First, thank you. This was the biggest Black Friday weekend Siraat has ever had, and that&rsquo;s because of you.') +
    p('But today is Monday. And this Monday isn&rsquo;t just any day. It&rsquo;s Cyber Monday.') +
    p('So I sat down with the team and asked one question: how do we make people happy one more time?') +
    p('Here&rsquo;s what we decided. We&rsquo;re extending the sale for Cyber Monday, and we&rsquo;re making it better than Black Friday. On top of the price, every order below comes with a $20 gift card for the holiday season, emailed to you after your order. Use it yourself, or give it away.') +
    head(f'{a("THE 12-PIECE SET", L(SET,"set-title"))}: <s>$649</s> $499{GC}') +
    p('3 frying pans, 2 saucepans and a stockpot, all with lids.', pad='0 0 4px 0') +
    p(f'&#128073; {a("Get the set for $499", L(SET, "set-button"))}', pad='0 0 12px 0') +
    head(f'{a("THE HAMMERED PAN PRO STANDARD (11&quot;)", L(STD,"std-title"))}: <s>$149</s> $119{GC}') +
    p('The pan Siraat started with.', pad='0 0 4px 0') +
    p(f'&#128073; {a("Get the Pan Pro for $119", L(STD, "std-button"))}', pad='0 0 12px 0') +
    head(f'{a("THE WOK PAN PRO", L(WOK,"wok"))}: from $99{GC}') +
    head(f'{a("THE DEEP PAN PRO", L(DEEP,"deep"))}: from $99{GC}') +
    head(f'{a("THE ROASTING PAN", L(ROAST,"roast"))}: $149{GC}') +
    head(f'{a("THE CUTTING BOARD", L(BOARD,"board"))}: from $69{GC}') +
    p('Every price is already applied when you tap a link in this email. No code needed. Free shipping. 30-day returns. 100,000+ happy customers.', 14, 21, MUTED, '12px 0 14px 0') +
    p('This is only for Cyber Monday. Tonight at midnight ET, it&rsquo;s over.') +
    p('Thank you for trusting us with your kitchen.') +
    signoff() +
    p(f'P.S. Every pan and pot has a pure titanium cooking surface with no coatings. Nothing to wear off, which is why it&rsquo;s covered for 75 years. {a("Get the set for $499", L(SET,"ps"))}.', 15, 23, MUTED, '18px 0 0 0'))
PRE = 'Better than Black Friday, plus a $20 gift card. Ends tonight at midnight ET.' + '&#847;&zwnj;&nbsp;' * 60
foot = p('Siraats Kitchen &middot; {{ organization.full_address }}<br><a href="{% unsubscribe_link %}" style="color:#6B6660;">Unsubscribe</a> &middot; <a href="{% manage_preferences_link %}" style="color:#6B6660;">Preferences</a>', 12, 18, MUTED, '28px 0 0 0')
h = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Monday isn&rsquo;t just a Monday</title></head>
<body style="margin:0;padding:0;background:#FFFFFF;">
<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;color:transparent;">{PRE}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" style="padding:0;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;"><tr><td style="padding:24px 20px 32px 20px;">
{body}{foot}
</td></tr></table></td></tr></table></body></html>'''
assert '—' not in h and '80%' not in h
open(os.path.join(C, 'us-1130-cm-giftcard.html'), 'w').write(h)
pv = h.replace(FIRST, 'Sarah')
for t in ['{% unsubscribe_link %}', '{% manage_preferences_link %}', '{% web_view_link %}']: pv = pv.replace(t, '#')
pv = re.sub(r'\{%.*?%\}', '', pv).replace('{{ organization.name }}', 'Siraats Kitchen').replace('{{ organization.full_address }}', 'Address').replace('{{ sk_ref }}', '')
os.makedirs(os.path.join(T, '.preview'), exist_ok=True)
open(os.path.join(T, '.preview', 'us-1130-cm-giftcard.html'), 'w').write(pv)
print('ok', len(h))
