"""Writes mockup 5's three ways. The questions and answers are today's site, word for word;
only the price answer is new (999 pesos), and it is a placeholder for the copy pass."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
QA = [
    ('How is Claryo different from a budgeting or expense-tracking app?',
     ['Most apps record each purchase after it happens. In Claryo, you plan each paycheck before it arrives and track your balances once a month, which keeps the bigger picture in view. You direct your money instead of letting it direct you.',
      "Claryo also goes past the budget. It covers three pillars, built in order: Cash Flow (your cash reserves and debt), Protection (life, health and medical insurance) and Growth (your investments and the income they pay). Together they show whether all your household's financial bases are covered."]),
    ("If Claryo is for breadwinners, can I use it if I'm single or have no dependents?",
     ["Yes. To us, a breadwinner is anyone who takes responsibility for their household's financial future, and a household can be just you. If you put in the effort, think long-term and want to keep improving, Claryo is for you."]),
    ('Can I use Claryo if my income is irregular?',
     ["Yes. We recommend a fixed payday schedule even when your income is irregular, because the same paycheck on the same days makes your plan consistent and predictable. An employer sets an employee's salary. If you're self-employed, you set your own.",
      "Estimate what you'll earn this year and pay yourself the same amount each payday, sized to that estimate. When a month falls short, withdraw the difference from your cash reserves. When a large payment comes in, replenish your reserves again."]),
    ('Do I need to know a lot about finance to use it?',
     ["No. Claryo tracks the few numbers that matter most to your household, in order: plan your paycheck first, then build Cash Flow, Protection and Growth one at a time, moving on as your understanding grows. Each tab also has a short tutorial. You don't need to know a lot today, but you will learn as you go."]),
    ('Is my financial data safe?',
     ['Claryo never asks for bank logins, account or card numbers, or government IDs. There are no ads and no tracking, and your data is never sold. What you enter is stored on Supabase servers, encrypted in transit and at rest, and each account can read only its own data.']),
    ('How do I get help, report a bug or suggest a feature?',
     ["Email us at hello@claryoapp.com, or post on the feedback board in Settings › Support, where you can also vote on other people's posts. Other users can see board posts, but not who wrote them."]),
]
COST_Q = 'How much does Claryo cost?'
COST_A = ["₱999, paid once when you download it. Every feature is open from the first launch. There's no subscription, no in-app purchases, and no free version or trial. Updates are included."]
FACTS = ['Paid once', 'No subscription', 'No in-app purchases', 'Every feature open', 'Updates included']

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
  details {{ border-top: 1px solid var(--line); }} details:last-child {{ border-bottom: 1px solid var(--line); }}
  summary {{ list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 18px; padding: 17px 0; font-weight: 700; font-size: 18px; letter-spacing: -0.01em; }}
  summary::-webkit-details-marker {{ display: none; }}
  summary::after {{ content: "+"; flex: none; width: 28px; height: 28px; border-radius: 50%; background: #E9E5EF; display: grid; place-items: center; font-weight: 500; font-size: 19px; }}
  details[open] summary::after {{ content: "–"; }}
  details .qa {{ padding: 0 46px 10px 0; }}
  .price {{ font-weight: 800; font-size: 76px; letter-spacing: -0.045em; line-height: 1; }}
  .once {{ font-weight: 700; font-size: 19px; margin-left: 8px; letter-spacing: -0.01em; }}
  .facts {{ list-style: none; margin: 0; padding: 0; }}
  .facts li {{ display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: 16.5px; }}
  @media (max-width: 720px) {{ summary {{ font-size: 16.5px; padding: 15px 0; }} details .qa {{ padding-right: 0; }} .price {{ font-size: 60px; }} }}
{style}</style>
</head>
<body>
{body}
</body>
</html>
'''
def det(q, a, is_open=False):
    return f'    <details{" open" if is_open else ""}><summary>{q}</summary><div class="qa">' + ''.join(f'<p>{p}</p>' for p in a) + '</div></details>'
facts = '\n'.join(f'      <li><i class="tick">✓</i>{f}</li>' for f in FACTS)

# A: one list, the price answered first and standing open
open(os.path.join(HERE, 'a.html'), 'w').write(page('A · One list, the price first', '''
  .sec { display: grid; grid-template-columns: 300px 1fr; column-gap: 72px; align-items: start; }
  @media (max-width: 720px) { .sec { grid-template-columns: 1fr; row-gap: 18px; } }
''', '<section class="sec">\n  <div><h2 class="t">Questions</h2></div>\n  <div>\n' + det(COST_Q, COST_A, True) + '\n' + '\n'.join(det(q, a) for q, a in QA) + '\n  </div>\n</section>'))

# B: the price as a strip, then every answer standing open in two columns
cells = '\n'.join(f'    <div class="qa"><h3>{q}</h3>' + ''.join(f'<p>{p}</p>' for p in a) + '</div>' for q, a in QA)
open(os.path.join(HERE, 'b.html'), 'w').write(page('B · Everything open', '''
  .strip { margin-top: 24px; background: #fff; border-radius: 26px; padding: 22px 30px; display: flex; align-items: center; gap: 34px; box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); }
  .strip .price { font-size: 58px; }
  .strip .facts { display: flex; flex-wrap: wrap; gap: 10px 26px; }
  .cols { margin-top: 30px; columns: 2; column-gap: 56px; }
  .cols .qa { break-inside: avoid; padding: 16px 0 8px; border-top: 1px solid var(--line); }
  .cols h3 { margin: 0 0 8px; font-weight: 700; font-size: 18px; letter-spacing: -0.01em; }
  .cols .qa p { font-size: 15.5px; }
  @media (max-width: 720px) { .strip { flex-direction: column; align-items: flex-start; gap: 14px; padding: 20px; } .strip .facts { display: grid; gap: 8px; } .cols { columns: 1; } }
''', '<section class="sec">\n  <h2 class="t">Questions</h2>\n  <div class="strip"><div><span class="price">₱999</span><span class="once">once</span></div><ul class="facts">\n' + facts + '\n  </ul></div>\n  <div class="cols">\n' + cells + '\n  </div>\n</section>'))

# C: the price in its own card, the other six questions beside it
open(os.path.join(HERE, 'c.html'), 'w').write(page('C · The price in its own card', '''
  .sec { display: grid; grid-template-columns: 372px 1fr; column-gap: 64px; align-items: start; }
  .card { margin-top: 22px; background: #fff; border-radius: 28px; padding: 28px 28px 26px; box-shadow: 0 0 0 1px rgba(27, 24, 48, 0.06), 0 18px 40px -16px rgba(27, 24, 48, 0.22); }
  .card .k { margin: 0 0 6px; font-weight: 700; font-size: 14px; color: var(--muted); letter-spacing: 0.02em; }
  .card .facts { margin-top: 20px; display: grid; gap: 11px; }
  .list { margin-top: 8px; }
  @media (max-width: 720px) { .sec { grid-template-columns: 1fr; row-gap: 22px; } .card { margin-top: 16px; padding: 22px 20px; } .list { margin-top: 0; } }
''', '<section class="sec">\n  <div>\n    <h2 class="t">Questions</h2>\n    <div class="card"><p class="k">' + COST_Q + '</p><div><span class="price">₱999</span><span class="once">once</span></div><ul class="facts">\n' + facts + '\n    </ul></div>\n  </div>\n  <div class="list">\n' + '\n'.join(det(q, a, i == 0) for i, (q, a) in enumerate(QA)) + '\n  </div>\n</section>'))
print('05 written')
