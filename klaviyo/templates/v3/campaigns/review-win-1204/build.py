"""Review golf 4 (4 dec 2026): 'Win a free 12-piece set' voor klanten die nog nooit een reviewvraag kregen. Varianten A (prijs voorop, sterren), B (brief Benjamin), C (kort, een knop). Gebruik: python3 -I build.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, '..', 'bf-1127', '_tools', 'build.py')
g = {'__file__': B}; exec(open(B).read().split("def product_block")[0], g)
p, row, signoff, shell, FIRST, _btn, topbar, a = (g[k] for k in ('p','row','signoff','shell','FIRST','btn','topbar','a'))
INK, MUTED, LINE, RED, PANEL, SERIF, SANS = (g[k] for k in ('INK','MUTED','LINE','RED','PANEL','SERIF','SANS'))
def btn(label, href): return _btn(label, href).replace('border-radius:4px;', 'border-radius:999px;').replace('style="display:block;', 'style="display:block;border-radius:999px;')
UTM = 'utm_source=klaviyo&utm_medium=email&utm_campaign=review-win-1204'
TP = 'https://www.trustpilot.com/evaluate/siraatskitchen.com'
def exp(r, v): return f'https://siraatskitchen.com/pages/your-experience?rating={r}&{UTM}&utm_content={v}-stars{r}'
SET_IMG = 'https://cdn.shopify.com/s/files/1/0907/0877/1156/files/12pcsset.webp?v=1781591412&width=1200&height=1060&crop=bottom&format=pjpg'
DEADLINE, DRAW = 'Sunday, December 13', 'December 14'
def h(t, size=40, align='center', pad='0 0 14px 0'):
    return f'<div class="h2" style="font-family:{SERIF};font-size:{size}px;line-height:{size+4}px;color:{INK};padding:{pad};text-align:{align};">{t}</div>'
def kicker(t, align='center'):
    return f'<div style="font-family:{SANS};font-size:12px;letter-spacing:2px;font-weight:700;color:{RED};padding:0 0 10px 0;text-align:{align};">{t}</div>'
def full_img(src, href, alt):
    return f'<tr><td bgcolor="#FFFFFF" style="padding:0;"><a href="{href}"><img src="{src}" width="600" alt="{alt}" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></a></td></tr>\n'
def stars(v):
    rows = ''
    for n in (5, 4, 3, 2, 1):
        href = TP if n >= 4 else exp(n, v)
        s = '&#9733;' * n
        rows += (f'<tr><td align="center" style="padding:14px 0;border-bottom:1px solid {LINE};"><a href="{href}" style="font-family:Arial,Helvetica,sans-serif;'
                 f'color:{RED};font-size:30px;line-height:30px;letter-spacing:6px;text-decoration:none;">{s}</a></td></tr>')
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid {LINE};">{rows}</table>'
FINE = p(f'One winner, picked at random on {DRAW} and contacted by email. Every review counts the same, whatever the rating. Open to customers who received this email.', 12, 18, MUTED, '16px 0 0 0', 'center')

bodyA = (topbar('REVIEW &amp; WIN &middot; ONE FREE 12-PIECE SET') +
    full_img(SET_IMG, TP, 'The Siraat 12-piece titanium cookware set') +
    row(kicker('LEAVE A REVIEW, WIN THE SET') + h('Win our 12-piece cookware set') +
        p(f'Hey {FIRST}, you have been cooking with Siraat for a while now, and we would love to hear how it is going. Leave a review before {DEADLINE} and you are in the draw for our full 12-piece titanium set, worth $2,047.', 16, 25, INK, '0 0 22px 0', 'center') +
        h('How would you rate your Siraat?', 24, 'center', '0 0 12px 0') + stars('a') + FINE, pad='32px 40px 20px 40px') +
    row(signoff(), pad='8px 40px 36px 40px'))

bodyB = (row(p(f'Hey {FIRST},', 17, 27, INK, '0 0 14px 0') +
        p('A quick favor. We are a small team, and honest reviews from people who actually cook with our pans are what help new customers trust us.', 17, 27, INK, '0 0 14px 0') +
        p(f'So here is our thank-you: everyone who leaves a review before {DEADLINE} gets a chance to win our 12-piece titanium cookware set. That is the whole kitchen, worth $2,047. Good review or honest critique, every review counts the same.', 17, 27, INK, '0 0 18px 0') +
        p('Just tap how many stars you would give us:', 17, 27, INK, '0 0 10px 0') + stars('b') +
        p('Thank you for cooking with us.', 17, 27, INK, '22px 0 14px 0') + signoff(), pad='36px 40px 20px 40px') +
    row(f'<a href="{TP}"><img src="{SET_IMG}" width="520" alt="The 12-piece set you can win" style="display:block;width:100%;height:auto;border:0;border-radius:8px;"></a>' +
        p(f'P.S. The winner is picked at random on {DRAW}. We will email you if it is you.', 15, 23, MUTED, '14px 0 0 0'), pad='0 40px 36px 40px'))

bodyC = (topbar('ONE REVIEW &middot; ONE CHANCE TO WIN $2,047') +
    full_img(SET_IMG, TP, 'Win the Siraat 12-piece titanium cookware set') +
    row(h('One review could win you the whole kitchen', 36) +
        p(f'{FIRST}, write a short review of your Siraat before {DEADLINE} and you are entered to win our 12-piece titanium set. Two minutes is all it takes.', 16, 25, INK, '0 0 22px 0', 'center') +
        btn('Write my review', TP) + FINE, pad='32px 40px 20px 40px') +
    row(signoff(), pad='8px 40px 36px 40px'))

# INT: zelfde als A, zonder dollarbedrag (INT-mails tonen geen $)
bodyA_int = bodyA.replace('our full 12-piece titanium set, worth $2,047.', 'our full 12-piece titanium set. That is the whole kitchen.')
assert bodyA_int != bodyA and '$' not in bodyA_int

out = {'A-prijs-sterren': ('Win our 12-piece cookware set', 'Leave a review, any rating, and you are in the draw.', bodyA),
       'A-prijs-sterren-int': ('Win our 12-piece cookware set', 'Leave a review, any rating, and you are in the draw.', bodyA_int),
       'B-brief-benjamin': ('A small favor (and a $2,047 thank-you)', 'Every review is a chance to win our 12-piece set.', bodyB),
       'C-kort-een-knop': ('One review. One chance at the whole kitchen.', 'Win our 12-piece titanium set, worth $2,047.', bodyC)}
for k, (t, pre, body) in out.items():
    html = shell(t, pre, body); assert '—' not in html
    open(os.path.join(HERE, f'{k}.html'), 'w').write(html)
    pv = html.replace(FIRST, 'Sarah'); pv = re.sub(r'\{%.*?%\}', '#', pv); pv = re.sub(r'\{\{.*?\}\}', '', pv)
    open(os.path.join(HERE, f'.{k}-pv.html'), 'w').write(pv)
print('ok')
