"""Writes the Learn pages with levers (learn/<slug>/index.html, layout: walk) and their pictures
(assets/scene/<slug>/p-<state>.webp) from the specs below.

    python3 -I _plan/pictures/walk_pages.py [--night] <folder with the built pages' PNGs> <folder with the mockups' PNGs> <folder with Protection's PNGs> <folder with Budget's PNGs>

With --night the folders hold the same tests' pictures drawn in the app's dark theme (README.md here
says how). Only pictures are written then, each to its day picture's path under assets/scene/night/,
where assets/js/theme.js looks for it; the pages are the same for both themes.

The words live HERE: change a step's words in its spec and run this again, never in the page.
The pictures are the app's own, drawn by the app repo's test/report_pictures/website_learn_test.dart,
website_mocks_test.dart, website_protection_test.dart and website_budget_test.dart (see
_plan/website-refresh.md).
"""
import os, sys
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
NIGHT = '--night' in sys.argv
LEARN, MOCKS, PROTECT, BUDGET = ([a for a in sys.argv[1:] if a != '--night'] + [None, None, None, None])[:4]
SCENE = os.path.join(ROOT, 'assets', 'scene', *(['night'] if NIGHT else []))
OWN = 'You set this one yourself. Change a lever, or go back to the walk.'

def stops(n): return [str(i) for i in range(n)]

PAGES = [
  dict(
    slug='foundation', order=1, pillar='home', pill='Home', title='Foundation First',
    description='Home lists six steps, with the first at the foot. Go up them one at a time and see what the household has at each one.',
    lead='Home lists six steps, with the first at the foot. Go up them one at a time and see what the household has at each one.',
    closing='In Claryo, these six steps are worked out from your own household.',
    src=('learn', 'home-{}'), crop=(0, 0, 780, 868), card=True, keys=['g'],   # the steps card alone: the household over it does not change
    # The last step is never ticked: the app counts its days and sets no target for them.
    states={**{str(i): (f'Home with {i} of its six steps done', f'{i} of 6 steps done') for i in range(6)},
            '6': ('Home with five steps done and all 30 days of a month paid for', '5 of 6 steps done, and all 30 days paid for')},
    steps=[
      # Each stop is headed by the step the card has open, the one it draws large (founder, 2026-12-29).
      ('0', 'Give every peso a job', 'Nothing is planned yet, so the first step is open at the foot of the card. It reads 0 paychecks planned, with Plan your first paycheck under it.'),
      ('1', 'Clear consumer debt', 'Marco has planned his paychecks, so the first step reads Planned and this one opens. The debt is 1.2 months of income.'),
      ('2', 'Hold a 3 to 6 month emergency fund', 'The debt is paid off and reads Debt-free, so this step opens. The fund holds 0.4 months of expenses.'),
      ('3', 'Protect your household', 'The fund now holds 4.2 months of expenses, so this step opens. Savings alone would fund 2.4 of the 15 years.'),
      ('4', 'Invest 15% of your income', 'Life coverage now funds all 15 years, so this step opens. 0% of income is invested.'),
      ('5', 'Let assets pay the bills', '15.8% of income is invested, so only the last step is left. It never opens on the card: it counts the days the portfolio pays for, 6 of 30.'),
      ('6', 'Reach all 30 days', 'The portfolio pays for all 30 days of a month. This last step is never ticked: the app counts the days and sets no target for them.'),
    ],
    over='Jump to a step', levers=[('g', 'Step you\'re on', ['1', '2', '3', '4', '5', '6', '30 days'])],
  ),
  dict(
    slug='paycheck', order=3, pillar='budget', pill='Budget', title='One Paycheck, Plan to Done',
    description='You plan a paycheck before it arrives and tick each entry done after. Step through one of ₱60,000.',
    lead='You plan a paycheck before it arrives and tick each entry done after. Step through one of Marco\'s.',
    closing='In Claryo, every paycheck you plan has a page like this one.',
    # From the paycheck's own tag down, so the entries ticked at each stop are in the picture.
    src=('learn', 'paycheck-{}'), crop=(0, 336, 780, 1688), keys=['g'],
    states={str(i): (f'A paycheck\'s page: {s}', s[0].upper() + s[1:]) for i, s in enumerate(['planned, two days before payday', 'payday, with 0 of 8 entries done', '1 of 8 entries done', '4 of 8 entries done', '5 of 8 entries done', '6 of 8 entries done', '7 of 8 entries done', 'all 8 entries done'])},
    # The order is the founder's (2026-12-29): the debt, the essentials, the fund, the earmark, investing, then personal spending.
    steps=[
      ('0', 'Plan it before payday', 'Two days before payday, Marco has given the ₱60,000 five jobs: Save, Repay, Spend, Earmark and Invest. The gate is shut and nothing has moved.'),
      ('1', 'Payday arrives', 'The gate opens, because payday has come. Nothing has run down yet, and the page counts 0 of 8 done.'),
      ('2', 'Pay the debt first', 'Marco ticks the ₱5,000 debt payment first, because the household is clearing its debt. Water runs down the Repay channel, and the count reads 1 of 8 done.'),
      ('3', 'Pay the essentials', 'Marco ticks housing, transportation and food next. Water runs down the Spend channel, and the count reads 4 of 8 done.'),
      ('4', 'Add to the emergency fund', 'The ₱4,000 for the emergency fund is ticked, and the Save channel fills. The count reads 5 of 8 done.'),
      ('5', 'Set the earmark aside', 'The ₱4,720 for tuition is ticked. It waits in its earmark until the bill is due. The count reads 6 of 8 done.'),
      ('6', 'Invest', 'The ₱11,280 for investing is ticked. The count reads 7 of 8 done, and only personal spending is left.'),
      ('7', 'Leave personal spending for last', 'Personal spending, ₱2,500, is ticked last, and the paycheck shows a green check. All ₱60,000 went where Marco planned it.'),
    ],
    over='Jump to a moment', levers=[('g', 'Entries done', ['Planned', 'Payday', '1', '4', '5', '6', '7', 'All 8'])],
  ),
  # The five jobs: each on the paycheck (v 0), and the page its money goes to (v 1).
  dict(
    slug='five-jobs', order=3.4, pillar='budget', pill='Budget', title='The Five Jobs of a Paycheck',
    description='You give every peso of a paycheck one of five jobs: Repay, Spend, Save, Earmark or Invest. Pick a job and see where its money goes.',
    lead='You give every peso of a paycheck one of five jobs: Repay, Spend, Save, Earmark or Invest. Pick a job and see where its money goes.',
    closing='In Claryo, you give each entry its job when you plan the paycheck.',
    # j follows the walk's order, the founder's for a paycheck (2026-12-29): all five, then Repay, Spend,
    # Save, Earmark, Invest. The test draws the paycheck's jobs in the page's channel order (jobs-1 is
    # Save, 2 Repay, 3 Spend, 4 Earmark, 5 Invest).
    src=('budget', lambda k: {
        '0-1': ('budget', 'summary-none'), '1-1': ('mocks', 'debt-site'), '2-1': ('budget', 'made-cashFlow-none'),
        '3-1': ('mocks', 'fund-site'), '4-1': ('mocks', 'earmark-3'), '5-1': ('budget', 'made-growth-none'),
      }.get(k, 'jobs-%d' % [0, 2, 3, 1, 4, 5][int(k.split('-')[0])])),
    top=lambda k: {'0-1': 150, '1-1': 80, '2-1': 300, '3-1': 80, '4-1': 110, '5-1': 185}.get(k),
    crop=(0, 336, 780, 1566), keys=['j', 'v'],
    states={f'{j}-{v}': (alt, own) for j, pair in enumerate([
        [('A paycheck of ₱60,000 planned across five jobs', 'All five, on the paycheck'), ('The month\'s summary: what came in, by job', 'All five, in the month\'s summary')],
        [('The paycheck with its Repay entry done', 'Repay, on the paycheck'), ('The Consumer Debt page with ₱164,000 owed', 'Repay, on the Consumer Debt page')],
        [('The paycheck with its four Spend entries done', 'Spend, on the paycheck'), ('The Cash Flow tab, with ₱70,000 spent in a usual month', 'Spend, on Cash Flow')],
        [('The paycheck with its Save entry done', 'Save, on the paycheck'), ('The Emergency Fund page at 4.2 months of expenses', 'Save, on the Emergency Fund page')],
        [('The paycheck with its Earmark entry done', 'Earmark, on the paycheck'), ('The Earmarks page with ₱37,760 set aside for tuition', 'Earmark, on the Earmarks page')],
        [('The paycheck with its Invest entry done', 'Invest, on the paycheck'), ('The Growth tab, with 15.8% of income invested', 'Invest, on Growth')],
      ]) for v, (alt, own) in enumerate(pair)},
    steps=[
      ('0-0', 'Give every peso one of five jobs', 'Marco has split his ₱60,000 paycheck among five jobs: Save, Repay, Spend, Earmark and Invest. Each job has a channel on the page, and every entry belongs to one job.'),
      ('1-1', 'Repay goes to a debt', 'Repay is money that pays down what the household owes. It owes ₱164,000 on two debts, and this paycheck puts ₱5,000 toward them.'),
      ('2-1', 'Spend pays the month\'s costs', 'Spend is what the month costs: housing, food, transportation and personal spending. In a usual month it is ₱70,000, or 51% of what comes in.'),
      ('3-1', 'Save goes to the emergency fund', 'Save is cash kept for an emergency. This paycheck adds ₱4,000 to a fund that holds ₱336,000, which is 4.2 months of expenses.'),
      ('4-1', 'Earmark waits for an expense', 'Earmark is money set aside for an expense that is coming, so it is spending paid ahead of time. This paycheck adds ₱4,720 to Tuition, which holds ₱37,760 of its ₱56,640.'),
      ('5-1', 'Invest buys assets', 'Invest is money that buys assets which can grow or pay income. This paycheck puts ₱11,280 into the index fund. Over twelve months, 15.8% of income was invested.'),
      ('0-1', 'Add the five up for the month', 'This month\'s plan gives ₱136,800 of income its jobs: 51% to Spend, 18% to Save, 17% to Invest, 7% to Repay and 7% to Earmark.'),
    ],
    over='Pick a job yourself',
    levers=[('j', 'Job', ['All five', 'Repay', 'Spend', 'Save', 'Earmark', 'Invest']), ('v', 'Show', ['On the paycheck', 'Where it goes'])],
    note='The Emergency Fund, Consumer Debt and Earmarks pages are drawn from designs the app has not shipped yet.',
  ),
  # The kinds of money that come in, and why a withdrawal is not one of them.
  dict(
    slug='income', order=3.7, pillar='budget', pill='Budget', title='What Counts as Income',
    description='A paycheck and a payment from the portfolio are income. A withdrawal is money the household already had. Step through one of each.',
    lead='A paycheck and a payment from the portfolio are income. A withdrawal is money the household already had. Step through one of each.',
    closing='In Claryo, you name the kind when you add the money.',
    src=('budget', lambda k: ['month-none', 'jobs-0', 'income-payout', 'taken-page', 'taken-summary', 'made-growth-draw-invest', 'made-growth-draw-keep'][int(k)]),
    top=lambda k: [150, 160, 160, 160, 150, 185, 185][int(k)],
    crop=(0, 160, 780, 1390), keys=['g'],
    states={str(i): (alt, own) for i, (alt, own) in enumerate([
      ('The Budget tab: December, with five days when money comes in', 'The month'),
      ('A paycheck\'s page: Employment, ₱60,000', 'A paycheck'),
      ('A payment\'s page: Portfolio Income, ₱8,000', 'Portfolio income'),
      ('A withdrawal\'s page: ₱40,000, all of it to Spend', 'A withdrawal'),
      ('The month\'s summary: ₱136,800 income, the withdrawal left out', 'The month\'s summary'),
      ('The Growth tab after a withdrawal from investments: 13.4% invested', 'A withdrawal from investments'),
      ('The Growth tab after a withdrawal from the emergency fund: 15.8% invested', 'A withdrawal from the fund'),
    ])},
    steps=[
      ('0', 'Start with the month', 'December has five days when money comes in. The office blocks on the 14th and 29th are paychecks, and the crates on the 5th, 10th and 20th are payments from the portfolio.'),
      ('1', 'A paycheck is income', 'Employment is money from work. Marco plans its ₱60,000 across the five jobs before it arrives.'),
      ('2', 'Portfolio income is income too', 'Portfolio income is what investments pay: interest, dividends and rent. On the 5th it pays ₱8,000, marked with a crate of oranges, and Marco plans all of it to Save.'),
      ('3', 'A withdrawal is not income', 'On the 22nd Marco adds a withdrawal of ₱40,000 for housing, marked with a bucket of water. A withdrawal can go only to Spend or Repay, and this one goes to Spend.'),
      ('4', 'The month\'s income leaves it out', 'The summary still reads ₱136,800 of income, from 2 paychecks and 3 payments. The ₱40,000 is money the household already had, so it is not counted again.'),
      ('5', 'Withdraw from investments', 'Marco took the ₱40,000 out of his investments, so the app sets it against what he invested. Growth reads Invested 13.4%, red under its 15% target. It read 15.8% before.'),
      ('6', 'Withdraw from the emergency fund', 'A withdrawal of ₱30,000 from the emergency fund leaves Growth at Invested 15.8%. The app sets that one against what was saved, and what was invested is untouched.'),
    ],
    over='Jump to a step',
    levers=[('g', 'Show', ['The month', 'Paycheck', 'Portfolio income', 'Withdrawal', 'Summary', 'From investments', 'From the fund'])],
  ),
  dict(
    slug='cash-flow', order=4, pillar='cash', pill='Cash Flow', title='Where a Month\'s Income Goes',
    description='Cash Flow draws a usual month as water. Four households with ₱120,000 a month from work show how the drawing changes.',
    lead='Cash Flow draws a usual month as water. Four households with the same pay show how the drawing changes.',
    closing='In Claryo, this drawing is your own usual month.',
    src=('learn', 'cashflow-{}'), crop=(0, 300, 780, 1490), keys=['g'],
    states={str(i): (f'The Cash Flow tab for a household that {s}', s) for i, s in enumerate(['spends everything', 'is repaying debt and starting a fund', 'has no debt and a full fund', 'invests a quarter of its income'])},
    steps=[
      ('0', 'Everything is spent', '₱120,000 comes in and ₱120,000 is spent. The fund\'s place is empty, the debt stands at 1.4 months of income, and nothing is invested.'),
      ('1', 'Repay, and start a fund', 'Spending falls to ₱88,000 a month. 17% of the income repays the debt and 10% starts the emergency fund, which holds 0.7 of 3 months of expenses.'),
      ('2', 'The debt is gone', 'With nothing owed, the fund holds 4.0 months of expenses. ₱16,000 a month is invested and ₱8,000 is earmarked for tuition.'),
      ('3', 'Invest more of it', '₱136,800 comes in now, because the portfolio pays ₱16,800 a month. A quarter of it is invested, and the fund holds 6.0 months.'),
    ],
    over='Jump to a household', levers=[('g', 'The household', ['Spends it all', 'Repaying', 'Debt-free', 'Investing'])],
  ),
  dict(
    slug='emergency-fund', order=5, pillar='cash', pill='Cash Flow', title='How Long the Fund Lasts',
    description='An emergency fund is counted in months of expenses. Fill the pool and watch it pass its 3 and 6 month marks.',
    lead='An emergency fund is counted in months of expenses. Fill the pool and watch it pass its 3 and 6 month marks.',
    closing='In Claryo, your own accounts fill the pool.',
    # The test draws half months (fund-0 … fund-16); the page uses the whole ones.
    src=('mocks', 'fund-{}'), pic=lambda k: [int(k) * 2], crop=(0, 80, 780, 1290), keys=['g'],
    states={str(i): (f'The Emergency Fund page at {i}.0 months of expenses', f'{i}.0 months of expenses') for i in range(9)},
    steps=[
      ('0', 'Start with no fund', 'The pool\'s place is marked out and empty. The page reads: No fund yet, short of 3 months of expenses.'),
      ('1', 'Hold one month', 'This household spends ₱80,000 in a usual month, so ₱80,000 is 1.0 months. It is short of the 3 month mark, and the rim is red.'),
      ('3', 'Reach three months', 'At ₱240,000 the water meets the 3 month mark, and the red goes.'),
      ('4', 'Hold four months', '₱320,000 is 4.0 months of expenses, between the two marks.'),
      ('6', 'Reach six months', 'At ₱480,000 the water meets the 6 month mark.'),
      ('8', 'Go past six months', '₱640,000 is 8.0 months of expenses. The pool is full at six months, so only the figure changes.'),
    ],
    over='Change the months yourself', levers=[('g', 'Months of expenses', ['0', '1', '2', '3', '4', '5', '6', '7', '8'])],
  ),
  dict(
    slug='earmarks', order=5.5, pillar='cash', pill='Cash Flow', title='Set Aside Before a Bill Comes',
    description='An earmark is cash set aside for an expense you know is coming. Fill one for a tuition bill, month by month, until it is due.',
    lead='An earmark is cash set aside for an expense you know is coming. Fill one for a tuition bill, month by month, until it is due.',
    closing='In Claryo, your own paychecks fill each earmark.',
    src=('mocks', 'earmark-{}'), crop=(0, 110, 780, 1300), keys=['g'],
    states={str(i): (f'The Earmarks page with {s}', s[0].upper() + s[1:]) for i, s in enumerate(['nothing set aside yet', 'a tuition earmark just named, ₱0 of ₱56,640', '₱18,880 of ₱56,640 set aside for tuition', '₱37,760 of ₱56,640 set aside for tuition', 'the tuition earmark full at ₱56,640', '₱122,640 set aside for four things'])},
    steps=[
      ('0', 'Start with nothing set aside', 'The page reads Nothing set aside yet over an empty plot. Tuition of ₱56,640 is due in six months, and no money is kept for it so far.'),
      ('1', 'Name the earmark', 'Marco names an earmark, Tuition, with ₱56,640 due in June. The page draws it a tank with a flag and works out the pace: ₱9,440 a month for 6 months.'),
      ('2', 'Add to it each paycheck', 'Two months on, ₱18,880 is set aside. Each of Marco\'s two paychecks a month puts in ₱4,720, and the pace stays ₱9,440 a month.'),
      ('3', 'Watch it fill', 'After four months the tank holds ₱37,760. The page reads 67% covered, with 2 months to go.'),
      ('4', 'Fill it before the bill is due', 'The tank is full at ₱56,640 and the page reads Fully covered. When the bill comes in June, the money for it is already there.'),
      ('5', 'Keep one for each expense', 'The household now holds four earmarks and ₱122,640: three recurring expenses and a family holiday. Car upkeep has no target, so the page draws it as a pool with no wall.'),
    ],
    over='Jump to a moment', levers=[('g', 'The tuition earmark', ['Nothing', 'Named', '2 months', '4 months', 'Full', 'Three more'])],
  ),
  dict(
    slug='debt', order=6, pillar='cash', pill='Cash Flow', title='Which Debt to Clear First',
    description='Consumer Debt sorts what a household owes by size and cost and names the one to pay off first. Clear four debts in that order.',
    lead='Consumer Debt sorts what a household owes by size and by cost, and names the one to pay off first. Clear four debts in that order.',
    closing='In Claryo, the quarters hold your own debts.',
    src=('mocks', 'debt-{}'), crop=(0, 80, 780, 1560), keys=['g'],
    states={str(i): (f'The Consumer Debt page with {i} of four debts cleared', f'{i} of 4 debts cleared') for i in range(5)},
    steps=[
      ('0', 'Start with four debts', '₱207,000 is owed, 1.5 months of income. Each debt sits in a quarter: small or big, cheap or costly. The page says to pay off the Store card first.'),
      ('1', 'Clear the small, costly one', 'The Store card is paid off and its quarter turns green. ₱183,000 is left, and the Dental plan is next.'),
      ('2', 'Clear the other small one', 'The Dental plan is cleared. ₱164,000 is left on two big debts, and the Credit card is next because it costs more.'),
      ('3', 'Clear the big, costly one', 'The Credit card is paid off. One debt is left, the Car loan: ₱110,000, or 0.8 months of income.'),
      ('4', 'Clear the last one', 'Nothing is owed. The hole is gone, and the four debts are listed under Behind you.'),
    ],
    over='Jump to a moment', levers=[('g', 'Debts cleared', ['None', '1', '2', '3', 'All 4'])],
    note='The order is the app\'s own: small debts first, and the costlier of two alike.',
  ),
  dict(
    slug='protection', order=7, pillar='protect', pill='Protection', title='Which Risks Get Through',
    description='Three kinds of coverage ring a household. Add medical, critical illness and life coverage and see which of seven risks each one keeps out.',
    lead='Three kinds of coverage stand round a household as three rings. Add each one and see which risks it keeps out.',
    closing='In Claryo, this drawing is built from your own household\'s policies.',
    src=('protect', 'protection-L{}-H{}-M{}'), crop=(0, 285, 780, 1425), keys=['l', 'h', 'm'],
    states={f'{l}-{h}-{m}': (
        'The Protection tab for Marco with ' + ('no life coverage', 'life coverage short of the goal', 'life coverage that meets the goal')[l]
        + f', critical illness coverage {"held" if h else "not held"} and medical coverage {"held" if m else "not held"}',
        'Nothing gets through' if n == 0 else f'{n} risks get through')
      for (l, h, m), n in {(0,0,0):7,(0,0,1):5,(0,1,0):6,(0,1,1):3,(1,0,0):7,(1,0,1):5,(1,1,0):6,(1,1,1):3,(2,0,0):4,(2,0,1):2,(2,1,0):3,(2,1,1):0}.items()},
    steps=[
      ('0-0-0', 'Start with no coverage', 'Seven risks stand round the house, awake, and an awake risk gets through. Savings alone would fund 2.4 of the 15 years Marco wants funded.'),
      ('0-0-1', 'Add medical coverage', 'The fence goes up. It pays hospital bills up to ₱1,000,000 a year, so Flu and Accident fall asleep. Five risks still get through.'),
      ('0-1-1', 'Add critical illness coverage', 'The hedge grows, labelled Health. Its lump sum funds 6.1 months off work once the hospital bill is paid, so Critical illness and Long recovery fall asleep.'),
      ('1-1-1', 'Add life coverage', 'The stone wall goes up, but 12 of the 15 years are funded, so the wall has a gap. Lost income, Debts and Estate costs all get through it.'),
      ('2-1-1', 'Raise life coverage to the goal', 'The wall closes and every risk is asleep. The app now says: Marco has secured 16.4 years for the family, and 6.1 months if seriously ill.'),
    ],
    over='Change the coverage yourself',
    levers=[('m', 'Medical coverage', ['None', 'Held']), ('h', 'Critical illness coverage', ['None', 'Held']), ('l', 'Life coverage', ['None', 'Short of the goal', 'Meets the goal'])],
    note='With critical illness coverage and no medical coverage, the hospital bill takes this household\'s whole lump sum, so the app reads 0.0 months off work and Long recovery gets through.',
  ),
  dict(
    slug='life-coverage', order=8, pillar='protect', pill='Protection', title='How Many Years Are Funded',
    description='Life coverage is counted in the years it would fund for the family. Raise it and watch the stone wall close round 15 years.',
    lead='Life coverage is counted in the years it would fund for the family. Raise Marco\'s and watch the stone wall close round his 15 years.',
    closing='In Claryo, the years are worked out from your own income, savings and policies.',
# v: the wall (0) or the page scrolled to its year by year table (1).
    src=('learn', lambda k: ('life-years-{}' if k.endswith('-1') else 'life-{}').format(k.split('-')[0])), crop=(0, 160, 780, 1290), keys=['g', 'v'],
    states={f'{i}-{v}': (f'The life coverage page{view} with {s}', f'{s[0].upper() + s[1:]}{own}')
      for i, s in enumerate(['no life policy: 2.4 of 15 years funded', 'a ₱3.0M policy: 5.1 of 15 years funded', 'a ₱6.0M policy: 8.0 of 15 years funded', 'a ₱9.7M policy: 12.0 of 15 years funded', 'a ₱13.0M policy: all 15 years funded'])
      for v, (view, own) in enumerate([('', ''), ('\'s year by year table', ', year by year')])},
    steps=[
      ('0-0', 'Start with no policy', 'Savings of ₱3,086,000 alone would fund 2.4 of the 15 years. The dashed stones are the years with no money to fund them.'),
      ('1-0', 'Hold ₱3.0M of coverage', 'The policy and the savings fund 5.1 of the 15 years, so five stones are solid. The figure turns red because a policy is held and falls short.'),
      ('2-0', 'Raise coverage to ₱6.0M', '8.0 of the 15 years are funded. Seven stones are still dashed.'),
      ('3-0', 'Raise coverage to ₱9.7M', '12.0 of the 15 years are funded. Three years are left to fund.'),
      ('3-1', 'Read it year by year', 'Under the wall, the page lists the money year by year. Debts and estate costs come out of the ₱12,746,000 first, then a year of income each year. It runs out in year 13.'),
      ('4-0', 'Meet the goal at ₱13.0M', 'All 15 years are funded. The wall is whole, and the three risks beside it are asleep.'),
    ],
    over='Jump to an amount',
    levers=[('g', 'Marco\'s life coverage', ['None', '₱3.0M', '₱6.0M', '₱9.7M', '₱13.0M']), ('v', 'Show', ['The wall', 'Year by year'])],
    note='This household asks for 15 years at 75% of its income. Both are settings on the page, and the years change with them.',
  ),
  # Health Coverage, from run 10's mockup of it (item 26; the app's page is still the older design).
  dict(
    slug='critical-illness', order=8.5, pillar='protect', pill='Protection', title='How Many Months Off Work',
    description='Critical illness coverage is counted in months off work. The hospital bill is paid first, and what is left pays for the months.',
    lead='Critical illness coverage, which the app calls Health coverage, is counted in months off work. The hospital bill is paid first, and what is left pays for the months.',
    closing='In Claryo, the months are worked out from your own policies, savings and income.',
    # l: what the critical illness policy pays; m: the medical policy; v: the drawing (0) or the month by month table (1).
    src=('mocks', lambda k: 'health-{}-{}'.format(*k.split('-')[:2])), crop=(0, 120, 780, 1290), top=lambda k: 1630 if k.endswith('-1') else None, keys=['l', 'm', 'v'],
    states={f'{l}-{m}-{v}': (f'The Health Coverage page{view} with {lump} and {med}: {fig[m]}', f'{fig[m][0].upper() + fig[m][1:]}{own}')
      for l, (lump, fig) in enumerate([
        ('no critical illness coverage', ['₱1,664,000 still to pay', '₱664,000 still to pay']),
        ('₱500,000 of critical illness coverage', ['₱1,164,000 still to pay', '₱164,000 still to pay']),
        ('₱1.5M of critical illness coverage', ['₱164,000 still to pay', '6.1 months off work']),
        ('₱3.0M of critical illness coverage', ['9.8 months off work', '17.1 months off work'])])
      for m, med in enumerate(['no medical coverage', 'medical coverage of ₱1.0M a year'])
      for v, (view, own) in enumerate([('', ''), ('\'s month by month table', ', month by month')])},
    steps=[
      ('0-1-0', 'Start with medical coverage only', 'The fence is medical coverage. It pays ₱1,000,000 of a ₱2,000,000 hospital bill, and the other ₱1,000,000 gets past it. Savings pay ₱336,000, so ₱664,000 is still to pay.'),
      ('1-1-0', 'Add ₱500,000 of coverage', 'The bill takes all of the ₱500,000 as well, and ₱164,000 is still to pay. Critical illness falls asleep because a policy is held, but no month off work is paid for.'),
      ('2-1-0', 'Raise coverage to ₱1.5M', 'The bill is paid in full and ₱836,000 is left. At ₱136,800 of income a month, that is 6.1 months off work, and the hedge grows a section for each month.'),
      ('2-1-1', 'Read it month by month', 'Under the drawing, the page lists the same money a month at a time. The bill comes out first, then ₱136,800 for each month off work. The money runs out in month 7.'),
      ('3-1-0', 'Raise coverage to ₱3.0M', '17.1 months off work are paid for. The hedge runs all the way round the house, and a board marks one year.'),
      ('2-0-0', 'Take the medical coverage away', 'With no medical coverage, the whole ₱2,000,000 bill falls on the ₱1.5M and the savings. The bill takes both, and ₱164,000 is still to pay.'),
    ],
    over='Change the coverage yourself',
    levers=[('l', 'Critical illness coverage', ['None', '₱500K', '₱1.5M', '₱3.0M']), ('m', 'Medical coverage', ['None', '₱1.0M a year']), ('v', 'Show', ['The drawing', 'Month by month'])],
    note='The ₱2,000,000 bill and the income replaced are settings on the page. The app calls critical illness coverage Health coverage: a policy that pays a lump sum on diagnosis.',
  ),
  dict(
    slug='portfolio-income', order=9, pillar='growth', pill='Growth', title='Days Your Portfolio Pays For',
    description='Growth counts how many days of a month the portfolio\'s income pays for. Raise that income and watch the count climb to 30.',
    lead='Growth counts how many days of a month the portfolio\'s income pays for. Raise that income and watch the count climb to 30.',
    closing='In Claryo, the count comes from what your own holdings paid.',
    src=('learn', 'growth-{}'), crop=(0, 185, 780, 1325), keys=['g'],
    states={str(i): (f'The Growth tab with the portfolio paying for {d} of 30 days', f'{d} of 30 days') for i, d in enumerate([0, 3, 6, 12, 18, 24, 30])},
    steps=[
      ('0', 'Nothing paid yet', 'Money is invested, but it has paid no income so far. Three bare patches stand where interest, rent and dividends will show. The count is 0 of 30 days.'),
      ('1', 'The first income', 'Interest, rent and dividends now pay ₱8,400 a month, so the bare patches become a coop, a room to let and crates of oranges. That pays for 3 of 30 days.'),
      ('3', 'Twelve days', '₱33,600 a month pays for 12 of 30 days. The days are that income set against ₱80,000 of expenses a month.'),
      ('4', 'Past half the month', '₱49,728 a month pays for 18 of 30 days. The app counts whole days and rounds down.'),
      ('6', 'All thirty days', 'At ₱82,320 a month the tab reads: Your portfolio now pays for all 30 days.'),
    ],
    over='Jump to a count', levers=[('g', 'Days paid for', ['0', '3', '6', '12', '18', '24', '30'])],
  ),
  dict(
    slug='projected-wealth', order=10, pillar='growth', pill='Growth', title='What Investing Could Grow To',
    description='Projected Wealth draws four trees, ten years apart. Change the share of income invested and the years ahead, and the figure follows.',
    lead='Projected Wealth draws four trees, ten years apart. Change the share of income invested and the years ahead, and the figure follows.',
    closing='In Claryo, the projection starts from your own holdings and income.',
    # p 4 is the page scrolled to its year by year table.
    src=('mocks', 'wealth-{}-{}'), crop=(0, 80, 780, 1620), keys=['r', 'p'],
    states={f'{r}-{p}': (f'The Projected Wealth page with {share} of income invested, at {years} years: {fig}', f'{share} invested, {years} years: {fig}')
      for r, (share, figs) in enumerate([('10%', ['₱7.9M', '₱18.2M', '₱39.0M', '₱78.4M']), ('15%', ['₱9.1M', '₱21.8M', '₱47.4M', '₱95.2M']), ('20%', ['₱10.3M', '₱25.4M', '₱55.7M', '₱112M'])])
      for p, (years, fig) in enumerate(zip([10, 20, 30, 40], figs))}
      | {f'{r}-4': (f'The Projected Wealth page\'s year by year table with {share} of income invested', f'{share} invested, year by year') for r, share in enumerate(['10%', '15%', '20%'])},
    steps=[
      ('1-0', 'Look ten years ahead', 'This household starts from ₱2,750,000 and invests 15% of its income. At ten years the projection is ₱9.1M, or ₱6.8M in today\'s money, with inflation taken out.'),
      ('1-1', 'Look twenty years ahead', 'At twenty years the projection is ₱21.8M, or ₱12.1M in today\'s money.'),
      ('1-2', 'Look thirty years ahead', 'At thirty years the projection is ₱47.4M, or ₱19.5M in today\'s money.'),
      ('1-3', 'Look forty years ahead', 'At forty years the projection is ₱95.2M, or ₱29.2M in today\'s money.'),
      ('2-2', 'Invest 20% for thirty years', 'A larger share changes every tree. At thirty years the projection is ₱55.7M, where 15% gave ₱47.4M.'),
      ('0-2', 'Invest 10% for thirty years', 'A smaller share gives ₱39.0M at thirty years, or ₱16.1M in today\'s money.'),
      ('1-4', 'Read it year by year', 'Further down, the page lists the years one by one. In 2027 the household adds ₱246,240 and 7% growth adds ₱206,854, for a total of ₱3,203,094. By 2036 it is ₱9,078,269.'),
    ],
    over='Change the projection yourself',
    levers=[('r', 'Share of income invested', ['10%', '15%', '20%']), ('p', 'Years ahead', ['10', '20', '30', '40', 'Year by year'])],
    note='These figures use the page\'s own settings: 7% growth a year, 3% inflation and investing until 2056. Real returns will differ.',
  ),
  dict(
    slug='investment-portfolio', order=11, pillar='growth', pill='Growth', title='A Core and Its Satellites',
    description='The Investment Portfolio page draws the core as one island and each satellite as a smaller island beside it. Pick each one to see what it holds.',
    lead='The Investment Portfolio page draws the core as one island and each satellite as a smaller island beside it. Pick each one to see what it holds.',
    closing='In Claryo, the islands hold your own investments.',
    src=('mocks', 'portfolio-{}'), crop=(0, 80, 780, 1688), keys=['g'],
    states={str(i): (f'The Investment Portfolio page with {s} picked', f'{s[0].upper() + s[1:]} picked') for i, s in enumerate(['the core', 'Valuables', 'Speculation'])},
    steps=[
      ('0', 'Start with the core', 'The core is the investing a household knows best, and the largest part of its portfolio. This one holds ₱4,500,000 in five holdings.'),
      ('1', 'Pick Valuables', 'The first satellite, Valuables, holds ₱608,000 in two things: a dress watch and gold bars.'),
      ('2', 'Pick Speculation', 'The second satellite holds ₱492,000 in two holdings: tech shares and Bitcoin.'),
    ],
    over='Pick an island', levers=[('g', 'Show', ['Core', 'Valuables', 'Speculation'])],
  ),
]

SRC = {'learn': LEARN, 'mocks': MOCKS, 'protect': PROTECT, 'budget': BUDGET}

def esc(s): return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')

# The picture on a lesson's tile (the Learn index, and the previous and next lesson under a lesson):
# a 4:3 band of one of its pictures, from this row down. Chosen by eye to hold the drawing. A third
# number is the band's height where it has to be taller than 4:3; the picture's own edges are then
# carried out to the sides.
COVERS = {
    'foundation': ('3', 0), 'paycheck': ('3', 0), 'cash-flow': ('3', 412), 'emergency-fund': ('4', 270), 'debt': ('0', 465),
    'protection': ('2-1-1', 372), 'life-coverage': ('3-0', 350), 'portfolio-income': ('4', 300), 'projected-wealth': ('1-2', 270),
    'investment-portfolio': ('0', 285), 'earmarks': ('5', 235), 'five-jobs': ('0-1', 250, 770), 'income': ('0', 330), 'critical-illness': ('2-1-0', 405),
    # five-jobs shows the month's summary, all five jobs: the paycheck lesson has the paycheck.
}

def card_of(im, h):
    """Home's steps card, cut from 12px over its top edge. The card stands lower the fewer lines it has,
    so a fixed band would cut the household's feet in above it; the sky under it is carried down instead."""
    mid = im.width // 2
    # The card is the lightest thing under the household by day; at night it is one flat colour (#22365A).
    card = (lambda c: all(abs(a - b) <= 2 for a, b in zip(c, (0x22, 0x36, 0x5A)))) if NIGHT else (lambda c: all(a >= b for a, b in zip(c, (240, 246, 248))))
    top = next(y for y in range(500, im.height) if card(im.getpixel((mid, y)))) - 12
    return band(im, top, h)

def band(im, top, h):
    """The picture's rows from [top], [h] of them. Past its foot the last row is carried down."""
    cut = im.crop((0, top, im.width, min(top + h, im.height)))
    if cut.height == h: return cut
    whole = Image.new('RGB', (im.width, h))
    whole.paste(cut, (0, 0))
    whole.paste(cut.crop((0, cut.height - 1, cut.width, cut.height)).resize((cut.width, h - cut.height)), (0, cut.height))
    return whole

def write(page):
    slug, keys = page['slug'], page['keys']
    kind, pattern = page['src']
    x0, y0, x1, y1 = page['crop']
    w, h = x1 - x0, y1 - y0
    out = os.path.join(SCENE, slug)
    if SRC[kind]:
        os.makedirs(out, exist_ok=True)
        for key in page['states']:
            name = pattern(key) if callable(pattern) else pattern.format(*page.get('pic', lambda k: k.split('-'))(key))
            folder = SRC[kind]
            if isinstance(name, tuple): folder, name = SRC[name[0]], name[1]   # a state drawn by another test
            im = Image.open(os.path.join(folder, name + '.png')).convert('RGB')
            top = page.get('top', lambda k: None)(key)
            cut = card_of(im, h) if page.get('card') else band(im, y0 if top is None else top, h)
            cut.save(os.path.join(out, f'p-{key}.webp'), quality=84, method=6)
        state, top, tall = (COVERS[slug] + (w * 3 // 4,))[:3]
        cut = Image.open(os.path.join(out, f'p-{state}.webp')).convert('RGB').crop((0, top, w, top + tall))
        if tall > w * 3 // 4:
            wide = Image.new('RGB', (tall * 4 // 3, tall))
            side = (wide.width - w) // 2
            wide.paste(cut.crop((0, 0, 1, tall)).resize((side, tall)), (0, 0))
            wide.paste(cut.crop((w - 1, 0, w, tall)).resize((wide.width - w - side, tall)), (side + w, 0))
            wide.paste(cut, (side, 0))
            cut = wide
        cut.resize((640, 480), Image.LANCZOS).save(os.path.join(out, 'cover.webp'), quality=82, method=6)
    if NIGHT:
        print(f'{slug:22} {len(page["states"]):3} night pictures {sum(os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)) // 1024:5} KB')
        return
    url = lambda key: "{{ '/assets/scene/%s/p-%s.webp' | relative_url }}" % (slug, key)
    first = page['steps'][0][0]
    shots = '\n'.join(
        f'    <img class="shot{" on" if k == first else ""}" data-s="{k}" {"src" if k == first else "data-src"}="{url(k)}" width="{w}" height="{h}" data-own="{esc(own)}" alt="{esc(alt)}">'
        for k, (alt, own) in page['states'].items())
    steps = '\n'.join(f'''      <li class="st{" on" if i == 0 else ""}" data-s="{k}">
        <h2>{esc(head)}</h2>
        <p>{esc(text)}</p>
        <noscript><img src="{url(k)}" width="{w}" height="{h}" loading="lazy" alt="{esc(page['states'][k][0])}"></noscript>
      </li>''' for i, (k, head, text) in enumerate(page['steps']))
    levers = ''
    for key, name, labels in page.get('levers', []):
        btns = ''.join(f'<button type="button" data-k="{key}" data-v="{i}" aria-pressed="false">{esc(l)}</button>' for i, l in enumerate(labels))
        levers += f'''      <div class="lever">
        <b id="lv-{key}">{esc(name)}</b>
        <div class="seg" role="group" aria-labelledby="lv-{key}">{btns}</div>
      </div>\n'''
    free = ''
    if levers:
        note = f'\n      <p class="note">{esc(page["note"])}</p>' if page.get('note') else ''
        free = f'''    <div class="free" hidden>
      <p class="over">{esc(page['over'])}</p>
{levers.rstrip()}{note}
    </div>'''
    text = f'''---
layout: walk
title: {page['title'] if "'" not in page['title'] and ':' not in page['title'] else '"' + page['title'] + '"'}
description: "{page['description'].replace('"', "'")}"
lead: "{page['lead'].replace('"', "'")}"
closing: "{page['closing'].replace('"', "'")}"
pillar: {page['pillar']}
pill: {page['pill']}
ratio: {w} / {h}
order: {page['order']}
cover: /assets/scene/{slug}/cover.webp
doc: false
play: true
---
{{%- comment %}}Written by _plan/pictures/walk_pages.py from its spec. Change the words there and run it again.{{% endcomment %}}
  <div class="stage" data-keys="{' '.join(keys)}">
{shots}
  </div>
  <div class="side">
    <ol class="steps" aria-live="polite">
{steps}
      <li class="st own" hidden>
        <h2></h2>
        <p>{OWN}</p>
      </li>
    </ol>
    <div class="walknav" hidden><button type="button" class="prev">Back</button><button type="button" class="next">Next</button><span class="stepno"></span></div>
{free}
  </div>
'''
    os.makedirs(os.path.join(ROOT, 'learn', slug), exist_ok=True)
    open(os.path.join(ROOT, 'learn', slug, 'index.html'), 'w').write(text)
    size = sum(os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)) // 1024 if os.path.isdir(out) else 0
    print(f'{slug:22} {len(page["states"]):3} pictures {size:5} KB  {len(page["steps"])} steps')

for page in PAGES:
    write(page)
