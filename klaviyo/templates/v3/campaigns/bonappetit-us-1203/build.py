"""US 'As seen in Bon Appétit' tekstbrief (dec 2026), naar INTL-mail 26 nov (SgEp5D). Geen korting (sale voorbij).
Pure tekstbrief zonder header/footer (Floris 2 dec), alleen minimale afmeldregel, tekst van Benjamin, daaronder alleen de Bon Appétit-afbeelding. Gebruik: python3 -I build.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, '..', 'bf-1127', '_tools', 'build.py')
g = {'__file__': B}; exec(open(B).read().split("def product_block")[0], g)
p, row, signoff, shell, FIRST, MUTED, RED = g['p'], g['row'], g['signoff'], g['shell'], g['FIRST'], g['MUTED'], g['RED']
SITE = 'https://siraatskitchen.com'
def L(path, c): return f'{SITE}{path}?utm_source=klaviyo&utm_medium=email&utm_campaign=bonappetit-us-1203&utm_content={c}'
def a(t, href): return f'<a href="{href}" style="color:#1155CC;text-decoration:underline;">{t}</a>'
HERO = 'https://cdn.klaviyomail.com/company/TdtTzz/images/ef465d44-311b-4bdb-9114-55508825f679.jpeg'
COOK = '/collections/cookware'
quote = ('<div style="border-left:3px solid #282828;padding:4px 0 4px 16px;margin:4px 0 18px 0;font-family:Inter,Arial,Helvetica,sans-serif;'
         'font-size:17px;line-height:27px;color:#282828;font-style:italic;">&ldquo;No better gift for the home chef than a stellar, non-toxic cooking surface. '
         'Siraat&rsquo;s Hammered Titanium Cookware serves up zero coatings, impeccable quality &amp; trusted by 100K+ customers.&rdquo;</div>')
body = row(
    p(f'Hey {FIRST},') +
    p('I want to share something with you that I am still a little proud of.') +
    p('When I started Siraat, the idea was simple: cookware with no coatings, so nothing from your pan ends up in your food. A lot of people told me nobody would care what their pan is made of.') +
    p('Then Bon Appétit reached out to us. One of the most iconic food magazines in the world wanted Siraat in their Holiday 2026 issue. The issue people read right when they decide what to cook with this season, and what to give.') +
    p('Here is what they wrote:', pad='0 0 8px 0') + quote +
    p('Three words in there matter most to me: <b>zero coatings</b>.') +
    p('Most pans in American kitchens are coated. The coating is what makes them slick, and it is also what wears down. A scratch here, a chip there, and after a few years it is time for a new pan.') +
    p('Our pans have a pure titanium cooking surface. There is nothing on top of it to peel or flake, so there is nothing to wear off into your food. That cooking surface was tested free from PFAS by Light Labs, report no. 25895. It is also why we can cover every pan for 75 years.') +
    p('And the last part, &ldquo;trusted by 100K+ customers&rdquo;? That is you. You were on this path before any magazine was. Thank you.') +
    p(f'If someone on your list loves to cook, this is the gift we would give. &#128073; {a("See the cookware Bon Appétit wrote about", L(COOK, "text"))}', pad='4px 0 18px 0') +
    signoff() +
    p(f'P.S. Every order ships free, and you have 30 days to return it unused. {a("Read the lab report", L("/pages/third-party-testing", "ps"))}.', 15, 23, MUTED, '18px 0 0 0'),
    pad='32px 40px 24px 40px') + row(
    f'<a href="{L(COOK, "image")}"><img src="{HERO}" width="560" alt="As seen in Bon Appétit, the Holiday 2026 issue: &ldquo;This holiday, cook with the best.&rdquo;" '
    f'style="display:block;width:100%;max-width:560px;height:auto;border:0;margin:20px 0 8px 0;"></a>', pad='0 40px 36px 40px')
foot = p('Siraats Kitchen &middot; {{ organization.full_address }}<br><a href="{% unsubscribe_link %}" style="color:#6B6660;">Unsubscribe</a> &middot; <a href="{% manage_preferences_link %}" style="color:#6B6660;">Preferences</a>', 12, 18, MUTED, '8px 0 0 0')
PRE = 'What they wrote about our pans, and why it matters to me.' + '&#847;&zwnj;&nbsp;' * 60
inner = re.sub(r'</?tr>|<td[^>]*>|</td>', '', body)
h = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>As seen in Bon App&eacute;tit</title></head>
<body style="margin:0;padding:0;background:#FFFFFF;">
<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;color:transparent;">{PRE}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" style="padding:0;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;"><tr><td style="padding:24px 20px 32px 20px;">
{inner}{foot}
</td></tr></table></td></tr></table></body></html>"""
assert '—' not in h and 'BONAPPETIT10' not in h
open(os.path.join(HERE, 'us.html'), 'w').write(h)
pv = h.replace(FIRST, 'Sarah'); pv = re.sub(r'\{%.*?%\}', '#', pv); pv = re.sub(r'\{\{.*?\}\}', '', pv)
open(os.path.join(HERE, '.us-pv.html'), 'w').write(pv); print('ok')
