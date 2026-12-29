"""Writes mockup 4's three ways from one set of words. Every word is a placeholder for the copy pass."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
PAIRS = [
    ('purple', 'Where did the paycheck go?', 'Every paycheck has a job before it arrives.'),
    ('teal', 'What if the income stops?', 'Three to six months of expenses, already set aside.'),
    ('peri', 'Would they be all right without me?', 'You know how many years your coverage pays for.'),
    ('amber', 'Will I always work for every bill?', 'Your assets pay for more days of each month.'),
]
HEAD = 'Know your household is covered'
SUB = 'Four worries a plan puts to rest.'
DL = '''<div class="dl">
      <h3>Start with your next paycheck</h3>
      <p><b>₱999, paid once.</b> No subscription. Every feature is open from the first launch.</p>
      <div class="badges"><img src="../../../../assets/badges/app-store.svg" alt="Download on the App Store"><img src="../img/google-play-trim.png" alt="Get it on Google Play"></div>
    </div>'''
def page(title, style, body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Mockup 4 · {title}</title>
<link rel="stylesheet" href="../../shared/mock.css">
<style>{style}</style>
</head>
<body>
{body}
</body>
</html>
'''

# A: worries crossed off, one under the other
rows = '\n'.join(f'      <li><span class="w">{w}</span><span class="a"><i class="tick">✓</i>{a}</span></li>' for _, w, a in PAIRS)
open(os.path.join(HERE, 'a.html'), 'w').write(page('A · Worries, crossed off', '''
  .sec { display: grid; grid-template-columns: 1fr 400px; column-gap: 72px; align-items: center; }
  ul { list-style: none; margin: 30px 0 0; padding: 0; display: grid; row-gap: 22px; }
  .w { display: block; font-weight: 800; font-size: 27px; letter-spacing: -0.025em; line-height: 1.15; color: #A29FB0; text-decoration: line-through; text-decoration-thickness: 2px; text-decoration-color: #6B6779; }
  .a { margin-top: 7px; display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: 19px; letter-spacing: -0.01em; }
  .dl { background: #fff; border-radius: 28px; padding: 30px 28px; box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); }
  @media (max-width: 720px) { .sec { grid-template-columns: 1fr; row-gap: 30px; } .w { font-size: 21px; } .a { font-size: 16.5px; align-items: flex-start; } ul { row-gap: 18px; margin-top: 22px; } .dl { padding: 24px 20px; } .dl h3 { font-size: 25px; } }
''', f'''<section class="sec">
  <div>
    <h2 class="t">{HEAD}</h2>
    <p class="p">{SUB}</p>
    <ul>
{rows}
    </ul>
  </div>
  {DL}
</section>'''))

# B: without a plan / with Claryo, side by side
rows = '\n'.join(f'      <div class="w">{w}</div><div class="a"><i class="tick">✓</i>{a}</div>' for _, w, a in PAIRS)
open(os.path.join(HERE, 'b.html'), 'w').write(page('B · Without a plan, with Claryo', '''
  .head { text-align: center; } .head .p { margin-left: auto; margin-right: auto; }
  .two { margin: 30px auto 0; max-width: 980px; background: #fff; border-radius: 30px; padding: 8px 34px 14px; display: grid; grid-template-columns: 1fr 1fr; box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); }
  .two > * { padding: 17px 0; border-top: 1px solid var(--line); display: flex; align-items: center; gap: 10px; font-size: 19px; letter-spacing: -0.01em; }
  .two .k { border-top: 0; font-weight: 700; font-size: 14px; color: var(--muted); letter-spacing: 0.02em; }
  .two .w { color: #8A8799; font-weight: 600; padding-right: 26px; } .two .a { font-weight: 700; padding-left: 26px; border-left: 1px solid var(--line); }
  .two .k + .k { padding-left: 26px; border-left: 1px solid var(--line); color: var(--ink); }
  .dl { margin-top: 38px; text-align: center; } .badges { justify-content: center; }
  @media (max-width: 720px) { .head { text-align: left; } .two { grid-template-columns: 1fr; padding: 4px 20px 10px; border-radius: 26px; } .two .k { display: none; } .two > * { font-size: 16.5px; padding: 14px 0; } .two .w { padding: 16px 0 2px; } .two .a { border: 0; padding: 4px 0 16px; align-items: flex-start; } .two .w:first-of-type { border-top: 0; } .dl { text-align: left; margin-top: 30px; } .badges { justify-content: flex-start; } .dl h3 { font-size: 25px; } }
''', f'''<section class="sec">
  <div class="head">
    <h2 class="t">{HEAD}</h2>
    <p class="p">{SUB}</p>
  </div>
  <div class="two">
      <div class="k">Without a plan</div><div class="k">With Claryo</div>
{rows}
  </div>
  {DL}
</section>'''))

# C: the household at rest, at night, and the download on the same sky
cols = '\n'.join(f'      <li style="--c:var(--{c})"><span class="w">{w}</span><span class="a">{a}</span></li>' for c, w, a in PAIRS)
open(os.path.join(HERE, 'c.html'), 'w').write(page('C · The household, at rest', '''
  body { background: #101A2C; }
  .night { background: linear-gradient(#0E1728, #1A2947 62%, #223457); color: #fff; }
  .sec { text-align: center; padding-top: 52px; padding-bottom: 52px; }
  .t { color: #fff; } .p { color: rgba(255, 255, 255, 0.78); margin-left: auto; margin-right: auto; }
  .family { position: relative; width: 300px; margin: 22px auto 0; }
  .family::before { content: ""; position: absolute; inset: -18% -40% 6%; background: radial-gradient(closest-side, rgba(255, 236, 196, 0.26), rgba(255, 236, 196, 0)); }
  .family img { position: relative; width: 100%; }
  ul { list-style: none; margin: 20px 0 0; padding: 0; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: 26px; text-align: left; }
  li { padding-top: 14px; border-top: 3px solid var(--c); }
  .w { display: block; font-size: 15px; color: rgba(255, 255, 255, 0.6); text-decoration: line-through; }
  .a { display: block; margin-top: 6px; font-weight: 700; font-size: 18.5px; line-height: 1.3; letter-spacing: -0.01em; }
  .dl { margin-top: 38px; } .dl p { color: rgba(255, 255, 255, 0.82); } .badges { justify-content: center; }
  @media (max-width: 720px) { .sec { text-align: left; } .p { margin-left: 0; } .family { width: 250px; } ul { grid-template-columns: 1fr; row-gap: 16px; } .a { font-size: 17px; } .dl h3 { font-size: 25px; } .badges { justify-content: flex-start; } }
''', f'''<div class="night">
<section class="sec">
  <h2 class="t">{HEAD}</h2>
  <p class="p">{SUB}</p>
  <div class="family"><img src="../../02-order/img/family-cut.png" alt="The Sanchez family: Mia, Michael, Maria and Leo"></div>
  <ul>
{cols}
  </ul>
  {DL}
</section>
</div>'''))
print('04 written')
