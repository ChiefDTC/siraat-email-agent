"""Mockups product-survey mail (2 dec 2026): A brief + stemknoppen (Zaymo single-select), B kaartengrid, C platte brief met 'reply met een nummer'.
Alleen voorbeelden, nog niet in Klaviyo/Zaymo. Gebruik: python3 -I build_mockups.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, '..', 'bf-1127', '_tools', 'build.py')
src = open(B).read().split("def product_block")[0]
g = {'__file__': B}; exec(src, g)
p, row, signoff, shell, FIRST = g['p'], g['row'], g['signoff'], g['shell'], g['FIRST']
INK, MUTED, LINE, RED, PANEL, SERIF, SANS = (g[k] for k in ('INK','MUTED','LINE','RED','PANEL','SERIF','SANS'))
OPTS = [('Wood fiber cutting board', 'Light, knife-friendly, dishwasher safe.'),
        ('Stainless steel lunch box', 'With a glass lid. No plastic touching your food.'),
        ('Pasta pot with strainer insert', 'Lift, drain, done. No colander needed.'),
        ('Titanium griddle', 'For pancakes, smash burgers and a full breakfast.'),
        ('Saucepan, sold on its own', 'The one from the 12-piece set, without the set.'),
        ('Something else', 'Tell me what you would want.')]
def h(t, size=34):
    return f'<div class="h2" style="font-family:{SERIF};font-size:{size}px;line-height:{size+4}px;color:{INK};padding:0 0 14px 0;">{t}</div>'
def opt_btn(i, name):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 10px 0;"><tr>'
            f'<td style="border:1.5px solid {INK};border-radius:6px;padding:15px 18px;font-family:{SANS};font-size:16px;line-height:20px;color:{INK};">'
            f'<span style="display:inline-block;width:16px;height:16px;border:1.5px solid {INK};border-radius:50%;vertical-align:-3px;margin-right:12px;"></span>{name}</td></tr></table>')
intro = (p(f'Hey {FIRST},') +
    p('More than 100,000 people now cook on Siraat. Thank you for being one of them. Now I want your help with what comes next.') +
    p('We are planning our next products for 2027, and I would rather build what you actually want than guess. One tap is enough.'))
outro = (p('That is it. I read every answer, and I will share the results with everyone who votes.', pad='14px 0 14px 0') + signoff() +
    p('P.S. No discount for voting, on purpose. I want your honest pick, not the one with a coupon attached.', 15, 23, MUTED, '18px 0 0 0'))
# A
bodyA = row(h('Which one should we make next?') + intro +
            p('<b>Which of these would you want in your kitchen first?</b>', pad='8px 0 14px 0') +
            ''.join(opt_btn(i, n) for i, (n, _) in enumerate(OPTS)) + outro, pad='32px 40px 36px 40px')
# B
def card(n, d):
    return (f'<td width="50%" valign="top" style="padding:6px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            f'<tr><td bgcolor="{PANEL}" style="background:{PANEL};border-radius:8px;padding:22px 18px;height:120px;">'
            f'<div style="font-family:{SERIF};font-size:22px;line-height:26px;color:{INK};padding:0 0 8px 0;">{n}</div>'
            f'<div style="font-family:{SANS};font-size:14px;line-height:20px;color:{MUTED};padding:0 0 14px 0;">{d}</div>'
            f'<div style="font-family:{SANS};font-size:12px;letter-spacing:1.2px;font-weight:700;color:{RED};">VOTE FOR THIS &rarr;</div></td></tr></table></td>')
grid = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + ''.join(
    '<tr>' + card(*OPTS[i]) + card(*OPTS[i+1]) + '</tr>' for i in range(0, 6, 2)) + '</table>'
bodyB = (row(h('You pick what we make next.', 36) + intro + p('<b>Tap the one you would want first:</b>', pad='8px 0 6px 0'), pad='32px 40px 4px 40px') +
         row(grid, pad='0 34px 8px 34px') + row(outro, pad='18px 40px 36px 40px'))
# C
bodyC = row(p(f'Hey {FIRST},') +
    p('Quick question, and I would really like your answer.') +
    p('We are deciding what to make next. Which of these would you want first? Just hit reply with the number.') +
    ''.join(p(f'<b>{i+1}.</b> {n}', pad='0 0 6px 0') for i, (n, _) in enumerate(OPTS)) +
    p('If it is number 6, tell me what you have in mind. I read every reply myself.', pad='14px 0 14px 0') +
    p('Thank you for cooking with us this year.') + signoff(), pad='32px 40px 36px 40px')
out = {'A-brief-stemknoppen': ('Which one should we make next?', 'One tap. Help me pick what Siraat makes in 2027.', bodyA),
       'B-kaartengrid': ('You pick what we make next', 'Six ideas, one vote. Tell me which one you want first.', bodyB),
       'C-platte-brief-reply': ('Quick question from Benjamin', 'Hit reply with one number. I read every answer.', bodyC)}
for k, (t, pre, body) in out.items():
    html = shell(t, pre, body)
    assert '—' not in html
    open(os.path.join(HERE, f'{k}.html'), 'w').write(html)
    pv = html.replace(FIRST, 'Sarah'); pv = re.sub(r'\{%.*?%\}', '#', pv); pv = re.sub(r'\{\{.*?\}\}', '', pv)
    open(os.path.join(HERE, f'.{k}-pv.html'), 'w').write(pv)
print('ok')
