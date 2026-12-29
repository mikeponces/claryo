"""Mockup 6: the Protection page of Learn, three ways. The twelve pictures are the app's own Protection
tab for one household (Marco's), one for each state the three levers can reach, drawn by the app
repo's test/report_pictures/website_protection_test.dart. Every word is Claude's placeholder."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
# risks that get through, by life (none, short, met), then critical illness (off, on), then medical (off, on)
RISKS = {(0,0,0):7,(0,0,1):5,(0,1,0):6,(0,1,1):3,(1,0,0):7,(1,0,1):5,(1,1,0):6,(1,1,1):3,(2,0,0):4,(2,0,1):2,(2,1,0):3,(2,1,1):0}
TITLE = 'What gets through'
LEAD = 'Three kinds of coverage stand round a household like three rings. Change each one and see which risks it stops.'
LEVERS = [
    ('m', 'Medical coverage', 'The fence. It pays the hospital bill.', ['Not held', 'Held']),
    ('h', 'Critical illness coverage', 'The hedge. It replaces income while you recover.', ['Not held', 'Held']),
    ('l', 'Life coverage', 'The stone wall. It funds the years your family would need.', ['None', 'Short of the goal', 'Meets the goal']),
]
def alt(L, H, M):
    life = ('no life coverage', 'life coverage short of the goal', 'life coverage that meets the goal')[L]
    return f'The Protection tab with {life}, critical illness coverage {"held" if H else "not held"} and medical coverage {"held" if M else "not held"}: {RISKS[(L,H,M)] or "no"} risks get through'
PICS = '\n'.join(f'        <img class="shot" data-s="{L}-{H}-{M}" src="../img/p-{L}-{H}-{M}.webp" width="780" height="1140" alt="{alt(L,H,M)}">' for L in range(3) for H in (0,1) for M in (0,1))
def lever(key, name, says, stops):
    btns = ''.join(f'<button type="button" data-k="{key}" data-v="{i}" aria-pressed="false">{s}</button>' for i, s in enumerate(stops))
    return f'''      <div class="lever">
        <div class="lw"><b>{name}</b><span>{says}</span></div>
        <div class="seg" role="group" aria-label="{name}">{btns}</div>
      </div>'''
PANEL = '\n'.join(lever(*l) for l in LEVERS)
TOP = '''<div class="top">
  <a class="brand" href="#"><img src="../../../../assets/icon-512.png" alt="">Claryo</a>
  <nav class="nav"><a class="plain" href="#">Learn</a><a class="plain" href="#">Support</a></nav>
</div>'''
BASE = '''
  body { background: linear-gradient(#C9CEEA, #E6E6F3 420px, var(--ground) 760px) no-repeat var(--ground); }
  .wrapp { max-width: 1180px; margin: 0 auto; padding: 8px 32px 56px; }
  .blk.protect { height: 28px; }
  h1 { font-size: 50px; margin-top: 12px; }
  .lead { max-width: 34em; margin: 14px 0 0; }
  .stage { position: relative; aspect-ratio: 780 / 1140; border-radius: 30px; overflow: hidden; box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.08), 0 24px 48px -18px rgba(27, 24, 48, 0.3); background: #C9CEEA; }
  .shot { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; transition: opacity 300ms var(--inout); }
  .shot.on { opacity: 1; }
  .lever { display: grid; row-gap: 10px; padding: 16px 0; border-top: 1px solid var(--line); }
  .lever:first-child { border-top: 0; }
  .lw b { display: block; font-weight: 800; font-size: 18px; letter-spacing: -0.015em; }
  .lw span { display: block; margin-top: 2px; font-size: 15px; color: #3D3A50; }
  .seg { display: inline-flex; padding: 3px; border-radius: 14px; background: #E7E3EE; gap: 2px; justify-self: start; }
  .seg button { all: unset; cursor: pointer; padding: 8px 14px; border-radius: 11px; font: 700 14.5px Figtree, sans-serif; color: #3D3A50; white-space: nowrap; }
  .seg button[aria-pressed="true"] { background: var(--tag); color: #fff; }
  .seg button:focus-visible { outline: 2px solid var(--peri); outline-offset: 2px; }
  .count { font-weight: 800; letter-spacing: -0.03em; }
  .count b { font-size: 56px; line-height: 1; }
  .count span { font-size: 19px; margin-left: 8px; letter-spacing: -0.01em; }
  .count.none b { color: #1FA971; }
  @media (max-width: 720px) { .wrapp { padding: 4px 16px 40px; } h1 { font-size: 36px; } .seg button { padding: 8px 11px; font-size: 13.5px; } .count b { font-size: 44px; } }
'''
JS = '''<script>
  // Mockup only. The state is three numbers: life (0 none, 1 short, 2 met), critical illness, medical.
  (function () {
    var risks = %s, s = { l: 0, h: 0, m: 0 }, walk = %s, at = 0;
    var q = new URLSearchParams(location.search).get('s');
    if (q) { var p = q.split('-'); s = { l: +p[0], h: +p[1], m: +p[2] }; }
    var w = new URLSearchParams(location.search).get('step');
    function show() {
      var key = s.l + '-' + s.h + '-' + s.m;
      document.querySelectorAll('.shot').forEach(function (i) { i.classList.toggle('on', i.dataset.s === key); });
      document.querySelectorAll('.seg button').forEach(function (b) { b.setAttribute('aria-pressed', String(s[b.dataset.k] === +b.dataset.v)); });
      var n = risks[key], c = document.getElementById('count');
      if (c) { c.classList.toggle('none', n === 0); c.innerHTML = n === 0 ? '<b>Nothing</b><span>gets through</span>' : '<b>' + n + '</b><span>' + (n === 1 ? 'risk gets' : 'risks get') + ' through</span>'; }
      document.querySelectorAll('[data-step]').forEach(function (e) { e.classList.toggle('on', +e.dataset.step === at); });
      var no = document.getElementById('stepno'); if (no) no.textContent = (at + 1) + ' of ' + walk.length;
    }
    function step(n) { at = Math.max(0, Math.min(walk.length - 1, n)); var p = walk[at]; s = { l: p[0], h: p[1], m: p[2] }; show(); }
    document.querySelectorAll('.seg button').forEach(function (b) { b.addEventListener('click', function () { s[b.dataset.k] = +b.dataset.v; show(); }); });
    var prev = document.getElementById('prev'), next = document.getElementById('next');
    if (prev) { prev.addEventListener('click', function () { step(at - 1); }); next.addEventListener('click', function () { step(at + 1); }); }
    if (walk.length && w !== null) step(+w); else if (walk.length && !q) step(0); else show();
  })();
</script>'''
def page(title, style, body, walk='[]'):
    risks = '{' + ','.join(f'"{L}-{H}-{M}":{n}' for (L,H,M), n in RISKS.items()) + '}'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Mockup 6 · {title}</title>
<link rel="stylesheet" href="../../shared/mock.css">
<style>{BASE}{style}</style>
</head>
<body>
{TOP}
{body}
{JS % (risks, walk)}
</body>
</html>
'''

# A: the bench. The drawing on one side, the three levers on the other, the count over them.
open(os.path.join(HERE, 'a.html'), 'w').write(page('A · The bench', '''
  .bench { margin-top: 26px; display: grid; grid-template-columns: 400px 1fr; column-gap: 56px; align-items: center; }
  .panel { background: #fff; border-radius: 28px; padding: 10px 26px 12px; box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); margin-top: 18px; }
  @media (max-width: 720px) { .bench { grid-template-columns: 1fr; row-gap: 18px; margin-top: 18px; } .stage { width: 320px; max-width: 100%; margin: 0 auto; } .panel { padding: 6px 18px 8px; border-radius: 24px; } }
''', f'''<main class="wrapp">
  <span class="blk protect">Protection</span>
  <h1>{TITLE}</h1>
  <p class="lead">{LEAD}</p>
  <div class="bench">
    <div class="stage">
{PICS}
    </div>
    <div>
      <p class="count" id="count"></p>
      <div class="panel">
{PANEL}
      </div>
    </div>
  </div>
</main>'''))

# B: the walk. Five steps in the order a household would add coverage, one sentence each; the levers stay free under it.
STEPS = [
    ((0,0,0), 'Start with nothing held', 'Every risk reaches the household. One hospital stay is paid from savings, and one death leaves the family on savings alone.'),
    ((0,0,1), 'Add medical coverage', "The fence closes. The hospital bill for a flu or an accident is no longer the household's to pay."),
    ((0,1,1), 'Add critical illness coverage', 'The hedge grows. A long recovery no longer stops the income the household lives on.'),
    ((1,1,1), 'Add life coverage', 'The stone wall goes up, but it is short: the coverage funds 12 of the 15 years this family would need.'),
    ((2,1,1), 'Raise it to the goal', 'The wall closes. Every risk is asleep, and the household is covered.'),
]
steps = '\n'.join(f'      <div class="st" data-step="{i}"><b>{h}</b><p>{p}</p></div>' for i, (_, h, p) in enumerate(STEPS))
walk = '[' + ','.join(f'[{a},{b},{c}]' for (a,b,c), _, _ in STEPS) + ']'
open(os.path.join(HERE, 'b.html'), 'w').write(page('B · The walk', '''
  .bench { margin-top: 26px; display: grid; grid-template-columns: 400px 1fr; column-gap: 56px; align-items: center; }
  .st { display: none; } .st.on { display: block; }
  .st b { display: block; font-weight: 800; font-size: 30px; letter-spacing: -0.025em; line-height: 1.1; }
  .st p { margin: 12px 0 0; font-size: 18px; line-height: 1.5; color: #3D3A50; max-width: 26em; min-height: 5.2em; }
  .nav2 { margin-top: 18px; display: flex; align-items: center; gap: 12px; }
  .nav2 button { all: unset; cursor: pointer; height: 46px; padding: 0 20px; border-radius: 23px; font: 700 15.5px Figtree, sans-serif; background: var(--tag); color: #fff; }
  .nav2 #prev { background: #E7E3EE; color: var(--ink); }
  .nav2 span { font-size: 14.5px; color: var(--muted); font-weight: 600; }
  .free { margin-top: 30px; padding-top: 6px; border-top: 1px solid var(--line); }
  .free > p { margin: 14px 0 0; font-weight: 700; font-size: 14px; color: var(--muted); letter-spacing: 0.02em; }
  .free .lever { grid-template-columns: 1fr auto; align-items: center; column-gap: 16px; padding: 12px 0; }
  .free .lw span { display: none; }
  @media (max-width: 720px) { .bench { grid-template-columns: 1fr; row-gap: 18px; margin-top: 18px; } .stage { width: 320px; max-width: 100%; margin: 0 auto; } .st b { font-size: 24px; } .st p { font-size: 16.5px; } .free .lever { grid-template-columns: 1fr; row-gap: 8px; } }
''', f'''<main class="wrapp">
  <span class="blk protect">Protection</span>
  <h1>{TITLE}</h1>
  <p class="lead">{LEAD}</p>
  <div class="bench">
    <div class="stage">
{PICS}
    </div>
    <div>
{steps}
      <div class="nav2"><button type="button" id="prev">Back</button><button type="button" id="next">Next</button><span id="stepno"></span></div>
      <div class="free">
        <p>Or change them yourself</p>
{PANEL}
      </div>
    </div>
  </div>
</main>''', walk))

# C: the drawing first. The picture large in the middle, the levers in one row under it, few words.
open(os.path.join(HERE, 'c.html'), 'w').write(page('C · The drawing first', '''
  .wrapp { text-align: center; } .lead { margin-left: auto; margin-right: auto; }
  .stage { width: 440px; max-width: 100%; margin: 26px auto 0; }
  .count { margin-top: 20px; }
  .row { margin: 14px auto 0; max-width: 1000px; display: grid; grid-template-columns: repeat(3, auto); justify-content: center; column-gap: 34px; text-align: left; }
  .lever { border: 0; padding: 0; }
  .lw span { display: none; } .lw b { font-size: 15px; color: var(--muted); letter-spacing: 0.01em; font-weight: 700; }
  @media (max-width: 720px) { .wrapp { text-align: left; } .lead { margin-left: 0; } .stage { width: 320px; } .row { grid-template-columns: 1fr; row-gap: 14px; justify-content: start; } .count { text-align: center; } }
''', f'''<main class="wrapp">
  <span class="blk protect">Protection</span>
  <h1>{TITLE}</h1>
  <p class="lead">{LEAD}</p>
  <div class="stage">
{PICS}
  </div>
  <p class="count" id="count"></p>
  <div class="row">
{PANEL}
  </div>
</main>'''))
print('06 written')
