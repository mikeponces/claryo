"""Mockup 5, way A (one list, the price first), built better two ways."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from words import QA, COST_Q
FACTS = ['No subscription', 'No in-app purchases', 'Every feature open', 'Updates included']
MAIL = 'hello@claryoapp.com'
# Abby's price answer (COST_A) with the four facts lifted out into ticks, so nothing is said twice.
COST_REST = "You pay once, when you download it. There's no free version or trial. Outside the Philippines, the App Store or Google Play shows your country's price."

def page(title, style, body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Mockup 5 · {title}</title>
<link rel="stylesheet" href="../../shared/mock.css">
<style>
  .qa p {{ margin: 0 0 10px; font-size: 16px; line-height: 1.5; color: #3D3A50; }}
  summary {{ list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 18px; padding: 17px 0; font-weight: 700; font-size: 18px; letter-spacing: -0.01em; }}
  summary::-webkit-details-marker {{ display: none; }}
  summary::after {{ content: "+"; flex: none; width: 28px; height: 28px; border-radius: 50%; background: #ECE8F1; display: grid; place-items: center; font-weight: 500; font-size: 19px; }}
  details[open] summary::after {{ content: "–"; }}
  details .qa {{ padding: 0 46px 12px 0; }}
  /* The price answer: the figure first, the sentence and its facts beside it. */
  .cost {{ display: grid; grid-template-columns: auto 1fr; column-gap: 34px; align-items: center; padding: 2px 0 18px; }}
  .fig2 {{ line-height: 1; }}
  .fig2 b {{ display: block; font-weight: 800; font-size: 64px; letter-spacing: -0.045em; }}
  .fig2 span {{ display: block; margin-top: 6px; font-weight: 700; font-size: 16px; color: var(--muted); }}
  .cost p {{ margin: 0 0 12px; font-size: 16px; line-height: 1.5; color: #3D3A50; }}
  .facts {{ list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 9px 20px; }}
  .facts li {{ display: flex; align-items: center; gap: 8px; font-weight: 600; font-size: 15px; }}
  .facts .tick {{ width: 20px; height: 20px; font-size: 11px; }}
  .mail {{ display: inline-flex; align-items: center; height: 44px; padding: 0 18px; border-radius: 22px; background: var(--tag); color: #fff; font-weight: 700; font-size: 15px; }}
  @media (max-width: 720px) {{ summary {{ font-size: 16.5px; padding: 15px 0; }} details .qa {{ padding-right: 0; }}
    .cost {{ grid-template-columns: 1fr; row-gap: 14px; }} .fig2 b {{ font-size: 54px; }} .facts {{ display: grid; grid-template-columns: 1fr 1fr; gap: 9px 10px; }} .facts li {{ font-size: 13.5px; gap: 6px; white-space: nowrap; }} .facts .tick {{ width: 18px; height: 18px; }} }}
{style}</style>
</head>
<body>
{body}
</body>
</html>
'''
facts = ''.join(f'<li><i class="tick">✓</i>{f}</li>' for f in FACTS)
cost = (f'    <details open><summary>{COST_Q}</summary><div class="cost"><div class="fig2"><b>₱999</b><span>paid once</span></div>'
        f'<div><p>{COST_REST}</p><ul class="facts">{facts}</ul></div></div></details>')
def det(q, a):
    return f'    <details><summary>{q}</summary><div class="qa">' + ''.join(f'<p>{p}</p>' for p in a) + '</div></details>'
rows = cost + '\n' + '\n'.join(det(q, a) for q, a in QA)

# A1: the same list on the page's ground; the empty left column gets a way to ask.
open(os.path.join(HERE, 'a1.html'), 'w').write(page('A1 · The list, finished', '''
  .sec { display: grid; grid-template-columns: 300px 1fr; column-gap: 72px; align-items: start; }
  .side .p { font-size: 17px; margin: 14px 0 18px; }
  details { border-top: 1px solid var(--line); } details:last-child { border-bottom: 1px solid var(--line); }
  details:first-child { border-top: 0; } details:first-child summary { padding-top: 6px; }
  @media (max-width: 720px) { .sec { grid-template-columns: 1fr; row-gap: 22px; } .side { display: contents; } .side .ask { order: 3; } .side .p { margin-top: 0; } }
''', f'''<section class="sec">
  <div class="side">
    <h2 class="t">Questions</h2>
    <div class="ask"><p class="p">Not answered here? Write to us and a person will reply.</p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></div>
  </div>
  <div>
{rows}
  </div>
</section>'''))

# A2: the list in one white panel, the way the app holds its rows; the heading above it.
open(os.path.join(HERE, 'a2.html'), 'w').write(page('A2 · The list in one panel', '''
  .sec { max-width: 940px; }
  .t { text-align: center; }
  .panel { margin-top: 26px; background: #fff; border-radius: 28px; padding: 6px 30px; box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); }
  details + details { border-top: 1px solid var(--line); }
  .ask { margin-top: 22px; display: flex; align-items: center; justify-content: center; gap: 16px; font-size: 16.5px; color: #3D3A50; }
  @media (max-width: 720px) { .t { text-align: left; } .panel { padding: 2px 18px; border-radius: 24px; margin-top: 18px; } .ask { flex-direction: column; align-items: flex-start; gap: 12px; } }
''', f'''<section class="sec">
  <h2 class="t">Questions</h2>
  <div class="panel">
{rows}
  </div>
  <div class="ask"><span>Not answered here? Write to us and a person will reply.</span><a class="mail" href="mailto:{MAIL}">{MAIL}</a></div>
</section>'''))
print('05-a written')
