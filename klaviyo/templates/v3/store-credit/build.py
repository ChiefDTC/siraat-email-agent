"""Redeemly store credit v2 (3 dec 2026, holidaybeelden Floris): herontwerp van Ali's vijf drafts (R2ZsJs, Vaf22D, SGM5K2, RZ8LLZ, TCi9AG).
Zelfde doel, timing, links en Klaviyo-variabelen; nieuwe opmaak met beeldhero (bestaand merkbeeld als achtergrond,
VML voor Outlook, donkere fallback), vaste header/footer uit partials, productrij (deksel / tweede pan / set).
Copy-fixes: geen "money back" (het is tegoed, geen geld), ondertekening Benjamin / Founder, Siraat,
"Works on top of your discount codes" vervangen door een neutrale regel (open vraag Floris).
Bouwt sc1-rewarded.html ... sc5-scheduled.html en .preview/*.html (voorbeelddata, alleen voor PNG's).
Gebruik: python3 -I build.py"""
import os, re

C = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(C, '..', '..', '..', '..'))
P = os.path.join(REPO, 'klaviyo', 'templates', 'partials')
def urls(p): return {a: b for a, b in (l.split() for l in open(p) if len(l.split()) == 2)}
SH = urls(os.path.join(P, 'shared', 'klaviyo-urls.txt')); AS = urls(os.path.join(P, 'assets', 'klaviyo-urls.txt'))

def partial(n):  # zelfde invulling als v3/campaigns/bf-1127/_tools/build.py
    h = open(os.path.join(P, n)).read()
    h = re.sub(r'\{\{SHARED\}\}/([\w.-]+)', lambda m: SH[m.group(1)], h)
    return re.sub(r'\{\{IMG\}\}/([\w.-]+)', lambda m: AS[m.group(1)], h)

PAGE = '#F8F7F2'; INK = '#282828'; MUTED = '#6B6660'; LINE = '#E5E0D6'; RED = '#B3262C'; GOLD = '#C9A464'; DARK = '#151413'
SERIF = "'Instrument Serif','Times New Roman',Times,serif"; SANS = 'Inter,Arial,Helvetica,sans-serif'
FIRST = "{{ first_name|default:'there' }}"
AMT = '{{ event.formattedAmount }}'
BAL = "{{ person|lookup:'Redeemly Formatted Balance'|default:'Your credit' }}"
EXP = "{{ event.expiresAt|format_date_string|date:'F j' }}"
DAYS = '{{ event.remainingDaysBeforeExpiration }}'
SCHED = "{{ event.scheduledAt|format_date_string|date:'F j' }}"

SITE = 'https://siraatskitchen.com'
def u(path, mid, content):
    return f'{SITE}{path}?utm_source=klaviyo&amp;utm_medium=email&amp;utm_campaign=store-credit&amp;utm_content={mid}-{content}'
ACCOUNT, PANS, SETS, ACC = '/account', '/collections/pans', '/collections/bundles', '/collections/accessories'
LID, DEEP, SET6 = '/products/stainless-steel-lid', '/products/titanium-hammered-deep-pan-pro', '/products/titanium-hammered-pan-set-with-lids-6-pcs'

CDN = 'https://cdn.shopify.com/s/files/1/0907/0877/1156/files/'
def hero_img(n): return f'{CDN}siraat-holiday-{n}.webp?width=1600&amp;format=pjpg'  # holidaybeelden Floris (Shopify Files, 3 dec)
TILE = {  # echte productfoto's van de productpagina's (Shopify), 400x400 voor ~176 px weergave
    'lid': CDN + 'Regular_Hammered_Panttern_Pan_with_lid_02_e1b2d9bb-75a9-41ee-ae7a-f88f008157e1.jpg?width=400&amp;height=400&amp;crop=center&amp;format=pjpg',
    # deksel: geen holidayversie in Shopify Files, dus de gewone productfoto
    'deep': CDN + 'siraat-holiday-product-hammered-deep-pan-pro.webp?width=400&amp;height=400&amp;crop=center&amp;format=pjpg',
    'set6': CDN + 'siraat-holiday-08-tile-cookware-sets.webp?width=400&amp;height=400&amp;crop=center&amp;format=pjpg',  # dichtstbijzijnde: pannenset, geen exacte 6-delige
}

CSS = f'''@import url("https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;600&display=swap");
body{{margin:0;padding:0;-webkit-text-size-adjust:100%;}} table{{border-collapse:collapse;}} img{{border:0;display:block;}}
@media only screen and (max-width:620px){{
.wrap{{width:100%!important;}} .pad{{padding-left:22px!important;padding-right:22px!important;}}
.navhide{{display:none!important;}} .hero-in{{padding:44px 22px 40px 22px!important;}}
.amt{{font-size:68px!important;line-height:72px!important;}} .amt-s{{font-size:50px!important;line-height:56px!important;}}
.hl{{font-size:24px!important;line-height:30px!important;}} .h2{{font-size:26px!important;line-height:31px!important;}}
.btnw{{width:100%!important;}} .tile{{padding:0 4px!important;}} .tname{{font-size:12px!important;line-height:16px!important;}} .tline{{display:none!important;}}
}}'''

def shell(title, preheader, body):
    pre = preheader + '&#847;&zwnj;&nbsp;' * 60
    return f'''<!DOCTYPE html>
<html lang="en" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><title>{title}</title>
<style>{CSS}</style></head>
<body style="margin:0;padding:0;background:#FFFFFF;">
<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;color:transparent;">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" style="background-color:#FFFFFF;"><tr><td align="center" style="padding:8px 0 0 0;">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" bgcolor="{PAGE}" style="width:600px;background-color:{PAGE};">
{partial('header.html')}
{body}
{partial('footer.html')}
</table></td></tr></table></body></html>'''

def p(t, size=17, lh=27, color=INK, pad='0 0 16px 0', align='left', extra=''):
    return f'<div style="font-family:{SANS};font-size:{size}px;line-height:{lh}px;color:{color};text-align:{align};padding:{pad};{extra}">{t}</div>'
def a(t, href, color=RED):
    return f'<a href="{href}" style="color:{color};font-weight:600;text-decoration:underline;">{t}</a>'
def row(inner, pad='0 44px', bg=PAGE, align='left'):
    return f'<tr><td class="pad" align="{align}" bgcolor="{bg}" style="padding:{pad};background-color:{bg};">{inner}</td></tr>\n'

def btn(label, href, dark=True, width=340):
    bg, fg = (INK, '#FFFFFF') if dark else ('#FFFFFF', INK)
    return (f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" href="{href}" style="height:56px;v-text-anchor:middle;width:{width}px;" arcsize="6%" stroke="f" fillcolor="{bg}">'
            f'<center style="color:{fg};font-family:Arial,sans-serif;font-size:15px;font-weight:bold;letter-spacing:1px;">{label.upper()}</center></v:roundrect><![endif]-->'
            f'<!--[if !mso]><!--><table role="presentation" class="btnw" width="{width}" cellpadding="0" cellspacing="0" border="0" style="width:{width}px;margin:0 auto;">'
            f'<tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:3px;">'
            f'<a href="{href}" style="display:block;padding:19px 20px;font-family:{SANS};font-size:15px;line-height:18px;font-weight:600;letter-spacing:1.2px;'
            f'text-transform:uppercase;color:{fg};text-decoration:none;">{label} &rarr;</a></td></tr></table><!--<![endif]-->')

def hero(img, pos, eyebrow, amount, small, line, pill, cta, cta_href, note):
    """Beeldhero: achtergrond = bestaand merkbeeld (donker, dus ook zonder overlay leesbaar), donkere verloopoverlay
    waar de client die ondersteunt, bgcolor-fallback, VML voor Outlook. Alle tekst is live tekst."""
    H = 470
    amt_cls, amt_px = ('amt-s', 72) if small else ('amt', 104)
    vp = (58, 50) if pill else (84, 76)  # zonder pil iets meer lucht, zodat alle hero's even hoog ogen
    inner = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td class="hero-in" align="center" style="padding:{vp[0]}px 44px {vp[1]}px 44px;text-align:center;">'
             f'<div style="font-family:{SANS};font-size:12px;line-height:16px;letter-spacing:2.6px;font-weight:600;color:{GOLD};text-transform:uppercase;">{eyebrow}</div>'
             f'<div style="width:44px;height:1px;line-height:1px;font-size:1px;background-color:{GOLD};margin:16px auto 6px auto;">&nbsp;</div>'
             f'<div class="{amt_cls}" style="font-family:{SERIF};font-size:{amt_px}px;line-height:{amt_px + 6}px;color:#FFFFFF;text-shadow:0 2px 18px rgba(0,0,0,.55);">{amount}</div>'
             f'<div class="hl" style="font-family:{SERIF};font-style:italic;font-size:30px;line-height:36px;color:#FFFFFF;padding:2px 0 20px 0;text-shadow:0 2px 12px rgba(0,0,0,.6);">{line}</div>'
             + (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:0 auto 26px auto;"><tr><td style="border:1px solid rgba(255,255,255,.45);border-radius:40px;padding:8px 18px;'
                f'font-family:{SANS};font-size:13px;line-height:17px;letter-spacing:.4px;color:#FFFFFF;background-color:rgba(0,0,0,.35);">{pill}</td></tr></table>' if pill else '')
             + btn(cta, cta_href, dark=False, width=300)
             + f'<div style="font-family:{SANS};font-size:12px;line-height:18px;color:#D9D4CB;padding-top:12px;text-shadow:0 1px 8px rgba(0,0,0,.6);">{note}</div>'
             '</td></tr></table>')
    return (f'<tr><td class="hero" align="center" valign="middle" background="{img}" bgcolor="{DARK}" '
            f'style="background-color:{DARK};background-image:url(\'{img}\');'
            f'background-image:linear-gradient(180deg,rgba(12,8,8,.58) 0%,rgba(12,8,8,.66) 55%,rgba(12,8,8,.82) 100%),url(\'{img}\');'
            f'background-size:cover;background-position:{pos};background-repeat:no-repeat;">'
            f'<!--[if gte mso 9]><v:rect xmlns:v="urn:schemas-microsoft-com:vml" fill="true" stroke="false" style="width:600px;height:{H}px;">'
            f'<v:fill type="frame" src="{img}" color="{DARK}" /><v:textbox inset="0,0,0,0"><![endif]-->'
            f'<div>{inner}</div>'
            '<!--[if gte mso 9]></v:textbox></v:rect><![endif]--></td></tr>\n')

def letter(paras, mid, ps):
    body = p(f'Hi {FIRST},') + ''.join(p(x) for x in paras)
    body += p('Benjamin<br><span style="color:#6B6660;font-size:14px;">Founder, Siraat</span>', pad='6px 0 0 0')
    body += p(ps, 15, 23, MUTED, '20px 0 0 0')
    return row(body, '40px 44px 30px 44px')

def steps(mid, step3):
    def s(n, t):
        return (f'<tr><td valign="top" width="34" style="padding:0 0 14px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td align="center" width="26" height="26" bgcolor="{INK}" style="width:26px;height:26px;border-radius:13px;background-color:{INK};font-family:{SANS};font-size:12px;font-weight:600;color:#FFFFFF;">{n}</td></tr></table></td>'
                f'<td valign="top" style="padding:2px 0 14px 8px;font-family:{SANS};font-size:15px;line-height:22px;color:{INK};">{t}</td></tr>')
    inner = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" style="background-color:#FFFFFF;border:1px solid {LINE};border-radius:6px;">'
             f'<tr><td style="padding:22px 24px 8px 24px;">'
             f'<div style="font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:2px;font-weight:600;color:{RED};padding-bottom:16px;">HOW TO USE IT</div>'
             f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
             + s(1, f'{a("Sign in", u(ACCOUNT, mid, "step-signin"))} with this email address. That is where your credit lives.')
             + s(2, f'Pick what you want: {a("pans", u(PANS, mid, "step-pans"))}, {a("sets", u(SETS, mid, "step-sets"))}, {a("lids", u(LID, mid, "step-lids"))}, {a("accessories", u(ACC, mid, "step-acc"))}.')
             + s(3, step3)
             + '</table></td></tr></table>')
    return row(inner, '0 44px 34px 44px')

def tiles(mid, heading):
    items = [('lid', LID, 'Stainless Steel Lid', 'The lid your pan is missing'),
             ('deep', DEEP, 'Hammered Deep Pan Pro', 'Room for sauces and braises'),
             ('set6', SET6, '6-Pcs Pan Set', 'Three pans, three lids. A gift.')]
    cells = ''
    for key, path, name, line in items:
        href = u(path, mid, f'tile-{key}')
        cells += (f'<td class="tile" width="33.33%" valign="top" style="padding:0 6px;">'
                  f'<a href="{href}" style="text-decoration:none;"><img src="{TILE[key]}" width="176" alt="{name}" style="display:block;width:100%;max-width:176px;height:auto;border:0;border-radius:6px;margin:0 auto;"></a>'
                  f'<div class="tname" style="font-family:{SANS};font-size:14px;line-height:19px;font-weight:600;color:{INK};padding-top:12px;text-align:center;"><a href="{href}" style="color:{INK};text-decoration:none;">{name}</a></div>'
                  f'<div class="tline" style="font-family:{SANS};font-size:13px;line-height:18px;color:{MUTED};padding-top:4px;text-align:center;">{line}</div></td>')
    inner = (f'<div class="h2" style="font-family:{SERIF};font-style:italic;font-size:32px;line-height:38px;color:{INK};text-align:center;padding:0 0 22px 0;">{heading}</div>'
             f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{cells}</tr></table>')
    return (f'<tr><td bgcolor="#FFFFFF" style="background-color:#FFFFFF;border-top:1px solid {LINE};border-bottom:1px solid {LINE};padding:36px 18px 34px 18px;">{inner}</td></tr>\n')

def closer(mid, label, href, friction):
    inner = btn(label, href) + p(friction, 12, 18, '#727272', '12px 0 0 0', 'center')
    return row(inner, '34px 44px 40px 44px', align='center')

FRICTION = 'No code needed. Free shipping. 30-day returns. 75-year warranty.'
STEP3 = 'Your credit shows up at checkout, ready to use.'
SIGNIN_NOTE = 'Sign in with this email address to see it at checkout.'

# ------------------------------------------------------------ A1 rewarded (+2 uur)
def sc1():
    m = 'a1'
    b = hero(hero_img('05-pan-case-hero-desktop'), '88% 50%', 'You&rsquo;ve got store credit', AMT, False, 'is yours to spend',
             f'Valid until {EXP}', 'Use my credit', u(ACCOUNT, m, 'hero-btn'), SIGNIN_NOTE)
    b += letter([f'Thank you for your order. It earned you <b>{AMT} in store credit</b>, and it&rsquo;s already in your account. No code, nothing to copy.',
                 f'Sign in with this email address and your credit is there at checkout. Put it toward {a("a lid that fits", u(LID, m, "body-lid"))}, '
                 f'{a("a second pan", u(PANS, m, "body-pan"))} or {a("a set to give this season", u(SETS, m, "body-gift"))}.'],
                m, f'P.S. Your credit is valid until {EXP}. After that it expires. {a("See your balance", u(ACCOUNT, m, "ps"))}.')
    b += steps(m, STEP3)
    b += tiles(m, 'A few good places to spend it')
    b += closer(m, 'Use my credit', u(ACCOUNT, m, 'btn'), FRICTION)
    return shell('Store credit added', f'{AMT} is in your account. No code needed.', b)

# ------------------------------------------------------------ A2 still unused (+4 dagen)
def sc2():
    m = 'a2'
    b = hero(hero_img('04-bundles-banner-desktop'), '68% 50%', 'Still in your account', BAL, True, 'unused, and ready at checkout',
             '', 'Spend my credit', u(ACCOUNT, m, 'hero-btn'), SIGNIN_NOTE)
    b += letter(['Quick one. Your store credit is still sitting in your account, unused.',
                 f'{a("Add a second pan", u(PANS, m, "body-pan"))}, {a("grab the lid", u(LID, m, "body-lid"))}, '
                 f'{a("stock up on accessories", u(ACC, m, "body-acc"))} or {a("send a set as a gift", u(SETS, m, "body-gift"))}. '
                 'Whatever you pick, your credit comes off the total at checkout.'],
                m, 'P.S. Your credit has an end date. We&rsquo;ll remind you before it expires.')
    b += steps(m, STEP3)
    b += tiles(m, 'Not sure what to get?')
    b += closer(m, 'Spend my credit', u(ACCOUNT, m, 'btn'), FRICTION)
    return shell('Your store credit is still here', 'Your store credit is waiting. Spend it before it expires.', b)

# ------------------------------------------------------------ B1 expiring (7 dagen over)
def sc3():
    m = 'b1'
    b = hero(hero_img('02-home-hero-smoke-desktop'), '62% 50%', f'{DAYS} days left', AMT, False, 'in store credit, still unused',
             f'Expires {EXP}', 'Use it before it expires', u(ACCOUNT, m, 'hero-btn'), SIGNIN_NOTE)
    b += letter([f'Heads up. Your <b>{AMT} in store credit</b> expires on {EXP}. After that it&rsquo;s gone.',
                 f'Plenty of time to use it well. {a("Pick a pan", u(PANS, m, "body-pan"))}, {a("add a lid", u(LID, m, "body-lid"))}, '
                 f'{a("grab an accessory", u(ACC, m, "body-acc"))} or {a("gift a set", u(SETS, m, "body-gift"))}. Your credit covers part of it.'],
                m, f'P.S. One more reminder comes 2 days before it expires. Or {a("use it now", u(ACCOUNT, m, "ps"))} and skip it.')
    b += steps(m, STEP3)
    b += tiles(m, 'Where to put it')
    b += closer(m, 'Use my credit', u(ACCOUNT, m, 'btn'), FRICTION)
    return shell('Your store credit expires soon', f'{DAYS} days left on your store credit.', b)

# ------------------------------------------------------------ B2 last call (2 dagen over)
def sc4():
    m = 'b2'
    b = hero(hero_img('chestnuts-pan-fireplace-16x9'), '80% 50%', 'Last call &middot; 2 days left', BAL, True, 'expires on ' + EXP,
             '', 'Use my credit now', u(ACCOUNT, m, 'hero-btn'), SIGNIN_NOTE)
    b += letter([f'Last reminder. Your store credit expires on <b>{EXP}</b>. After that we can&rsquo;t bring it back.',
                 f'{a("Pans", u(PANS, m, "body-pan"))}. {a("Lids", u(LID, m, "body-lid"))}. {a("Accessories", u(ACC, m, "body-acc"))}. '
                 f'{a("Gift sets", u(SETS, m, "body-gift"))}. Two minutes, and it&rsquo;s spent.'],
                m, f'P.S. This is the last email about it. {a("Your balance is here", u(ACCOUNT, m, "ps"))}.')
    b += steps(m, STEP3)
    b += tiles(m, 'Quick picks')
    b += closer(m, 'Use my credit now', u(ACCOUNT, m, 'btn'), FRICTION)
    return shell('Last call on your store credit', 'Your store credit expires in 2 days.', b)

# ------------------------------------------------------------ C1 scheduled
def sc5():
    m = 'c1'
    b = hero(hero_img('set-garland-shelf-kitchen-16x9'), '82% 50%', 'Store credit on its way', AMT, False, 'lands in your account soon',
             f'Available from {SCHED}', 'Browse the shop', u(PANS, m, 'hero-btn'), 'No code needed. It&rsquo;s tied to this email address.')
    b += letter([f'Your order earned you <b>{AMT} in store credit</b>. It unlocks on {SCHED}, and we&rsquo;ll email you the moment it&rsquo;s ready.',
                 f'Meanwhile, start your list: {a("pans", u(PANS, m, "body-pan"))}, {a("lids", u(LID, m, "body-lid"))}, {a("accessories", u(ACC, m, "body-acc"))}.'],
                m, 'P.S. No code needed. The credit sits in your account, tied to this email address.')
    b += steps(m, 'Once it unlocks, your credit shows up at checkout, ready to use.')
    b += tiles(m, 'Start your list')
    b += closer(m, 'Browse the shop', u(PANS, m, 'btn'), 'Questions? Reply and our team will help.')
    return shell('Store credit on its way', 'Your store credit is scheduled. Here is when it lands.', b)

SAMPLE = {FIRST: 'Sarah', AMT: '$15.00', BAL: '$15.00', EXP: 'January 2', DAYS: '7', SCHED: 'December 17',
          '{% unsubscribe_link %}': '#', '{% manage_preferences_link %}': '#', '{% web_view_link %}': '#',
          '{{ organization.name }}': "Siraat's Kitchen", '{{ organization.full_address }}': 'Address', '{{ sk_ref }}': ''}

MAILS = (('sc1-rewarded', sc1), ('sc2-unused', sc2), ('sc3-expiring', sc3), ('sc4-lastcall', sc4), ('sc5-scheduled', sc5))
if __name__ == '__main__':
    os.makedirs(os.path.join(C, '.preview'), exist_ok=True)
    for name, fn in MAILS:
        h = fn()
        assert '—' not in h and '&mdash;' not in h, name
        assert 'money back' not in h.lower() and 'discount code' not in h.lower() and "Siraat's Kitchen</span>" not in h, name
        assert 'Founder, Siraat<' in h, name
        open(os.path.join(C, name + '.html'), 'w').write(h)
        pv = h
        for k, v in SAMPLE.items(): pv = pv.replace(k, v)
        pv = re.sub(r"\{% today .*?%\}", '', pv)
        left = re.findall(r'\{\{.*?\}\}|\{%.*?%\}', pv)
        assert not left, (name, left)
        open(os.path.join(C, '.preview', name + '.html'), 'w').write(pv)
        print(name, len(h))
