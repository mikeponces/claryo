"""Mockup 4, way B, redrawn three ways for personality. One set of words feeds all three:
Abby's set B (her pick), 2026-12-29. Her other two sets are in the plan."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
# pillar, its name, the worry, what replaces it
PAIRS = [
    ('purple', 'budget', 'Budget', 'Payday was Friday. Where did it go?', 'Every job you gave it, before it arrived.'),
    ('teal', 'cash', 'Cash Flow', 'If I lost my job, how long do we have?', 'The months of expenses your emergency fund holds.'),
    ('peri', 'protect', 'Protection', 'Would they be all right without me?', 'The years your life coverage funds, against your goal.'),
    ('amber', 'growth', 'Growth', 'Will I ever get to stop working?', 'The days of each month your portfolio pays for.'),
]
HEAD = 'Know your household is covered'
SUB = 'Four worries a plan puts to rest.'
LEFT, RIGHT = 'At 2 a.m.', 'In Claryo'
DL_HEAD = 'Start with your next paycheck'
DL_LINE = '<b>₱999, paid once.</b> No subscription, no in-app purchases, every feature open.'
FAMILY = '<img src="../../02-order/img/family-cut.png" alt="The Sanchez family: Mia, Michael, Maria and Leo">'
BADGES = '<div class="badges"><img src="../../../../assets/badges/app-store.svg" alt="Download on the App Store"><img src="../img/google-play-trim.png" alt="Get it on Google Play"></div>'
DL = f'<div class="dl">\n      <h3>{DL_HEAD}</h3>\n      <p>{DL_LINE}</p>\n      {BADGES}\n    </div>'
COMMON = '''
  .card { box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); }
  .mk { flex: none; width: 26px; height: 26px; border-radius: 8px; background: var(--c); color: #fff; display: inline-grid; place-items: center; font-size: 14px; font-weight: 800; font-style: normal; }
  .dl.mid { margin-top: 36px; text-align: center; } .dl.mid .badges { justify-content: center; }
  @media (max-width: 720px) { .dl h3 { font-size: 25px; } .dl.mid { text-align: left; margin-top: 28px; } .dl.mid .badges { justify-content: flex-start; } }
'''
def page(title, style, body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Mockup 4 · {title}</title>
<link rel="stylesheet" href="../../shared/mock.css">
<style>{COMMON}{style}</style>
</head>
<body>
{body}
</body>
</html>
'''
MID = DL.replace('class="dl"', 'class="dl mid"')

# B1: night and day. The worry is a thought at night; the answer is the same household by day.
rows = '\n'.join(f'    <div class="n">“{w}”</div><div class="d" style="--c:var(--{c})"><i class="mk">✓</i>{a}</div>' for c, _, _, w, a in PAIRS)
open(os.path.join(HERE, 'b1.html'), 'w').write(page('B1 · Night and day', '''
  .sec { padding-top: 40px; }
  .wrap { max-width: 1040px; margin: 0 auto; }
  .head { display: grid; grid-template-columns: 1fr 1fr; align-items: end; }
  .head .words { padding: 0 34px 28px 0; }
  .fam { justify-self: end; width: 236px; margin: 0 44px 8px 0; }
  .two { position: relative; border-radius: 30px; overflow: hidden; display: grid; grid-template-columns: 1fr 1fr; }
  .two::before, .two::after { content: ""; position: absolute; top: 0; bottom: 0; width: 50%; }
  .two::before { left: 0; background:
      radial-gradient(1.5px 1.5px at 12% 18%, #fff 50%, transparent 51%), radial-gradient(1.5px 1.5px at 78% 9%, #fff 50%, transparent 51%),
      radial-gradient(1px 1px at 46% 30%, #fff 50%, transparent 51%), radial-gradient(1.5px 1.5px at 88% 52%, #fff 50%, transparent 51%),
      radial-gradient(1px 1px at 64% 76%, #fff 50%, transparent 51%), radial-gradient(1.5px 1.5px at 93% 90%, #fff 50%, transparent 51%),
      radial-gradient(1px 1px at 30% 94%, #fff 50%, transparent 51%),
      linear-gradient(#0E1728, #1A2947 62%, #263A5F); }
  .two::after { right: 0; background: linear-gradient(#B9D6E8, #E4EEF2 58%, #F4F8F8); }
  .two > * { position: relative; z-index: 1; padding: 20px 34px; display: flex; align-items: center; gap: 12px; font-size: 19px; letter-spacing: -0.01em; line-height: 1.3; }
  .n { color: rgba(255, 255, 255, 0.92); font-weight: 600; border-top: 1px solid rgba(255, 255, 255, 0.13); }
  .d { font-weight: 700; border-top: 1px solid rgba(27, 24, 48, 0.10); }
  .two .k { border-top: 0; padding-top: 18px; padding-bottom: 14px; font-weight: 700; font-size: 14px; letter-spacing: 0.02em; }
  .k.n { color: rgba(255, 255, 255, 0.72); } .k.d { color: var(--ink); }
  .moon { width: 15px; height: 15px; border-radius: 50%; box-shadow: inset -5px -2px 0 0 #F2E3B6; transform: rotate(-28deg); }
  .sun { width: 13px; height: 13px; border-radius: 50%; background: #FFB74D; box-shadow: 0 0 0 4px rgba(255, 183, 77, 0.3); margin: 0 3px; }
  @media (max-width: 720px) {
    .sec { padding-top: 30px; }
    .head { grid-template-columns: 1fr; } .head .words { padding: 0 0 6px; }
    .fam { justify-self: center; width: 190px; margin: 6px 0 10px; }
    .two { grid-template-columns: 1fr; border-radius: 26px; } .two::before, .two::after { display: none; }
    .two .k { display: none; }
    .two > * { padding: 14px 20px; font-size: 16.5px; border: 0; align-items: flex-start; }
    .n { background: #17243F; padding-top: 16px !important; } .d { background: #E4EEF2; padding-bottom: 16px !important; }
    .n:not(.k) ~ .n { border-top: 3px solid var(--ground); }
  }
''', f'''<section class="sec"><div class="wrap">
  <div class="head">
    <div class="words">
      <h2 class="t">{HEAD}</h2>
      <p class="p">{SUB}</p>
    </div>
    <div class="fam">{FAMILY}</div>
  </div>
  <div class="two card">
    <div class="k n"><i class="moon"></i>{LEFT}</div><div class="k d"><i class="sun"></i>{RIGHT}</div>
{rows}
  </div>
  {MID}
</div></section>'''))

# B2: the four places. Each row turns on its tab's own drawing.
rows = '\n'.join(f'''    <div class="row" style="--c:var(--{c})">
      <div class="w">{w}</div>
      <div class="pic"><img src="../img/{k}.webp" alt=""></div>
      <div class="a"><span class="chip">{n}</span>{a}</div>
    </div>''' for c, k, n, w, a in PAIRS)
open(os.path.join(HERE, 'b2.html'), 'w').write(page('B2 · The four places', '''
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
  .a { font-weight: 700; font-size: 19px; letter-spacing: -0.01em; line-height: 1.3; }
  .chip { display: table; margin-bottom: 6px; padding: 3px 9px; border-radius: 7px; background: var(--c); color: #fff; font-weight: 700; font-size: 12.5px; letter-spacing: 0; }
  @media (max-width: 720px) {
    .sec { padding-top: 32px; } .head { text-align: left; }
    .two { padding: 4px 18px 6px; border-radius: 26px; margin-top: 22px; } .keys { display: none; }
    .row { grid-template-columns: 62px 1fr; column-gap: 14px; padding: 14px 0; align-items: start; }
    .pic { width: 62px; height: 62px; grid-row: 1 / span 2; grid-column: 1; margin-top: 3px; box-shadow: 0 0 0 2px #fff, 0 0 0 4.5px var(--c); }
    .w { grid-column: 2; text-align: left; font-size: 15px; } .a { grid-column: 2; font-size: 16.5px; margin-top: 6px; }
    .chip { display: none; }
  }
''', f'''<section class="sec">
  <div class="head">
    <h2 class="t">{HEAD}</h2>
    <p class="p">{SUB}</p>
  </div>
  <div class="two card">
    <div class="keys"><div>{LEFT}</div><div></div><div>{RIGHT}</div></div>
{rows}
  </div>
  {MID}
</section>'''))

# B3: the table stays quiet; the household stands in the download.
rows = '\n'.join(f'      <div class="w">{w}</div><div class="a" style="--c:var(--{c})"><i class="mk">✓</i>{a}</div>' for c, _, _, w, a in PAIRS)
open(os.path.join(HERE, 'b3.html'), 'w').write(page('B3 · The household at the door', '''
  .sec { padding-top: 44px; }
  .head { text-align: center; } .head .p { margin-left: auto; margin-right: auto; }
  .two { margin: 26px auto 0; max-width: 1040px; background: #fff; border-radius: 30px; padding: 6px 34px 10px; display: grid; grid-template-columns: 1fr 1fr; }
  .two > * { padding: 15px 0; border-top: 1px solid var(--line); display: flex; align-items: center; gap: 12px; font-size: 19px; letter-spacing: -0.01em; line-height: 1.3; }
  .two .k { border-top: 0; font-weight: 700; font-size: 14px; color: var(--muted); letter-spacing: 0.02em; }
  .two .w { color: #8A8799; font-weight: 600; padding-right: 26px; } .two .a { font-weight: 700; padding-left: 26px; border-left: 1px solid var(--line); }
  .two .k + .k { padding-left: 26px; border-left: 1px solid var(--line); color: var(--ink); }
  .band { margin: 64px auto 0; max-width: 1040px; border-radius: 30px; background: linear-gradient(#B9D6E8, #E4EEF2 70%, #F1F6F6); display: grid; grid-template-columns: 300px 1fr; column-gap: 26px; align-items: end; padding: 0 44px; }
  .band .fam { width: 268px; margin: -46px 0 0; justify-self: center; }
  .band .dl { align-self: center; padding: 30px 0; }
  @media (max-width: 720px) {
    .sec { padding-top: 32px; } .head { text-align: left; }
    .two { grid-template-columns: 1fr; padding: 4px 20px 10px; border-radius: 26px; margin-top: 22px; } .two .k { display: none; }
    .two > * { font-size: 16.5px; padding: 14px 0; } .two .w { padding: 16px 0 2px; font-size: 15px; } .two .a { border: 0; padding: 4px 0 16px; align-items: flex-start; }
    .two .w:first-of-type { border-top: 0; }
    .band { grid-template-columns: 1fr; padding: 0 20px; margin-top: 56px; border-radius: 26px; }
    .band .fam { width: 200px; margin-top: -40px; } .band .dl { padding: 12px 0 24px; }
  }
''', f'''<section class="sec">
  <div class="head">
    <h2 class="t">{HEAD}</h2>
    <p class="p">{SUB}</p>
  </div>
  <div class="two card">
      <div class="k">{LEFT}</div><div class="k">{RIGHT}</div>
{rows}
  </div>
  <div class="band card">
    <div class="fam">{FAMILY}</div>
    {DL}
  </div>
</section>'''))
print('04-b written')
