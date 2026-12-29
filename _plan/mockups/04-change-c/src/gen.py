"""Mockup 4, final round. The founder picked B2's table (each row turns on a picture) with B3's download
(the household in it), asked for pictures that are not the dashboards, and named the household:
dad, mom, a small child, a bigger child, one grandparent, one dog. Three kinds of picture.
Words: Abby's set B. Pictures: stand-ins from src/assets.py."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
# pillar colour, pillar name, the worry, what replaces it, then one picture per way: a face, a thing, a figure
PAIRS = [
    ('purple', 'Budget', 'Payday was Friday. Where did it go?', 'Every job you gave it, before it arrived.',
     ('dad', 'Dad'), ('gate', "A paycheck's gate and its flows"), ('100%', 'planned')),
    ('teal', 'Cash Flow', 'If I lost my job, how long do we have?', 'The months of expenses your emergency fund holds.',
     ('mom', 'Mom'), ('pool', 'The emergency fund, a pool with its gauge'), ('4.2', 'months')),
    ('peri', 'Protection', 'Would they be all right without me?', 'The years your life coverage funds, against your goal.',
     ('kids', 'The two children'), ('house', 'The house'), ('31.7', 'years')),
    ('amber', 'Growth', 'Will I ever get to stop working?', 'The days of each month your portfolio pays for.',
     ('nana', 'Grandmother'), ('tree', 'The tree'), ('18', 'of 30 days')),
]
HEAD = 'Know your household is covered'
SUB = 'Four worries a plan puts to rest.'
LEFT, RIGHT = 'At 2 a.m.', 'In Claryo'
DL_HEAD = 'Start with your next paycheck'
DL_LINE = '<b>₱999, paid once.</b> No subscription, no in-app purchases, every feature open.'
# who stands where in family6.png, as a share of its width
CAST = [('Nana', 10), ('Michael', 25), ('Maria', 41), ('Mia', 56), ('Leo', 71), ('Biscuit', 88)]
names = ''.join(f'<i style="left:{x}%">{n}</i>' for n, x in CAST)
BAND = f'''<div class="band card">
    <div class="fam"><img src="../img/family6.png" alt="A household of six: a grandmother, a father, a mother, a girl, a boy and their dog"><div class="names">{names}</div></div>
    <div class="dl">
      <h3>{DL_HEAD}</h3>
      <p>{DL_LINE}</p>
      <div class="badges"><img src="../../../../assets/badges/app-store.svg" alt="Download on the App Store"><img src="../img/google-play-trim.png" alt="Get it on Google Play"></div>
    </div>
  </div>'''
CSS = '''
  .card { box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); }
  .sec { padding-top: 44px; }
  .head { text-align: center; } .head .p { margin-left: auto; margin-right: auto; }
  .two { margin: 26px auto 0; max-width: 1040px; background: #fff; border-radius: 30px; padding: 6px 38px 8px; }
  .row { display: grid; grid-template-columns: 1fr 86px 1fr; column-gap: 30px; align-items: center; padding: 11px 0; border-top: 1px solid var(--line); }
  .row:first-of-type { border-top: 0; }
  .keys { display: grid; grid-template-columns: 1fr 86px 1fr; column-gap: 30px; padding: 16px 0 6px; font-weight: 700; font-size: 14px; letter-spacing: 0.02em; color: var(--muted); }
  .keys :first-child { text-align: right; } .keys :last-child { color: var(--ink); }
  .w { text-align: right; color: #8A8799; font-weight: 600; font-size: 19px; letter-spacing: -0.01em; }
  .pic { width: 86px; height: 86px; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 3px #fff, 0 0 0 6px var(--c); }
  .pic img { width: 100%; height: 100%; object-fit: cover; }
  .pic.num { display: grid; place-content: center; text-align: center; background: color-mix(in srgb, var(--c) 18%, #fff); line-height: 1; }
  .pic.num b { font-weight: 800; font-size: 25px; letter-spacing: -0.04em; } .pic.num span { margin-top: 3px; font-weight: 700; font-size: 10.5px; color: #3D3A50; }
  .a { font-weight: 700; font-size: 19px; letter-spacing: -0.01em; line-height: 1.3; }
  .chip { display: table; margin-bottom: 6px; padding: 3px 9px; border-radius: 7px; background: var(--c); color: #fff; font-weight: 700; font-size: 12.5px; letter-spacing: 0; }
  .band { margin: 70px auto 0; max-width: 1040px; border-radius: 30px; background: linear-gradient(#B9D6E8, #E4EEF2 70%, #F1F6F6); display: grid; grid-template-columns: 372px 1fr; column-gap: 34px; align-items: end; padding: 0 44px; }
  .fam { width: 372px; margin: -52px 0 0; padding-bottom: 14px; }
  .names { position: relative; height: 22px; margin-top: 6px; }
  .names i { position: absolute; top: 0; transform: translateX(-50%); padding: 3px 8px; border-radius: 10px; background: var(--tag); color: #fff; font-style: normal; font-weight: 700; font-size: 11px; white-space: nowrap; }
  .band .dl { align-self: center; padding: 30px 0; }
  @media (max-width: 720px) {
    .sec { padding-top: 32px; } .head { text-align: left; }
    .two { padding: 4px 18px 6px; border-radius: 26px; margin-top: 22px; } .keys { display: none; }
    .row { grid-template-columns: 62px 1fr; column-gap: 14px; padding: 14px 0; align-items: start; }
    .pic { width: 62px; height: 62px; grid-row: 1 / span 2; grid-column: 1; margin-top: 3px; box-shadow: 0 0 0 2px #fff, 0 0 0 4.5px var(--c); }
    .pic.num b { font-size: 19px; } .pic.num span { font-size: 8.5px; }
    .w { grid-column: 2; text-align: left; font-size: 15px; } .a { grid-column: 2; font-size: 16.5px; margin-top: 6px; }
    .chip { display: none; }
    .band { grid-template-columns: 1fr; padding: 0 16px; margin-top: 60px; border-radius: 26px; }
    .fam { width: 100%; max-width: 326px; margin-top: -44px; justify-self: center; padding-bottom: 4px; }
    .names i { font-size: 9.5px; padding: 3px 6px; }
    .band .dl { padding: 12px 4px 24px; } .dl h3 { font-size: 25px; }
  }
'''
def pic(way, face, thing, fig):
    if way == 'p3': return f'<div class="pic num"><b>{fig[0]}</b><span>{fig[1]}</span></div>'
    k, alt = face if way == 'p1' else thing
    return f'<div class="pic"><img src="../img/{k}.webp" alt="{alt}"></div>'
for way, title in (('p1', 'P1 · The household'), ('p2', 'P2 · One thing from each place'), ('p3', 'P3 · The figure itself')):
    rows = '\n'.join(f'''    <div class="row" style="--c:var(--{c})">
      <div class="w">{w}</div>
      {pic(way, face, thing, fig)}
      <div class="a"><span class="chip">{n}</span>{a}</div>
    </div>''' for c, n, w, a, face, thing, fig in PAIRS)
    open(os.path.join(HERE, way + '.html'), 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Mockup 4 · {title}</title>
<link rel="stylesheet" href="../../shared/mock.css">
<style>{CSS}</style>
</head>
<body>
<section class="sec">
  <div class="head">
    <h2 class="t">{HEAD}</h2>
    <p class="p">{SUB}</p>
  </div>
  <div class="two card">
    <div class="keys"><div>{LEFT}</div><div></div><div>{RIGHT}</div></div>
{rows}
  </div>
  {BAND}
</section>
</body>
</html>
''')
print('04-c written')
