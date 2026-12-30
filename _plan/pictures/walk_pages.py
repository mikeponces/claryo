"""Writes the Learn pages with levers (learn/<slug>/index.html, layout: walk) and their pictures
(assets/scene/<slug>/p-<state>.webp) from the specs below.

    python3 -I _plan/pictures/walk_pages.py [--night] <folder with the built pages' PNGs> <folder with the mockups' PNGs> <folder with Protection's PNGs> <folder with Budget's PNGs>

With --night the folders hold the same tests' pictures drawn in the app's dark theme (README.md here
says how). Only pictures are written then, each to its day picture's path under assets/scene/night/,
where assets/js/theme.js looks for it; the pages are the same for both themes.

With no folders it cuts no lesson picture: it writes the words, and cuts the tiles again from the
pictures already there. --only=<slug> writes that one lesson, so its folder needs only its own PNGs.

The words live HERE: change a step's words in its spec and run this again, never in the page.
The pictures are the app's own, drawn by the app repo's test/report_pictures/website_learn_test.dart,
website_mocks_test.dart, website_protection_test.dart and website_budget_test.dart (see
_plan/website-refresh.md).
"""
import os, sys
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
NIGHT = '--night' in sys.argv
ONLY = [a[7:] for a in sys.argv if a.startswith('--only=')]
LEARN, MOCKS, PROTECT, BUDGET = ([a for a in sys.argv[1:] if not a.startswith('--')] + [None, None, None, None])[:4]
SCENE = os.path.join(ROOT, 'assets', 'scene', *(['night'] if NIGHT else []))
OWN = 'You picked this one. Change another setting, or go back to the steps.'

def stops(n): return [str(i) for i in range(n)]

PAGES = [
  dict(
    slug='foundation', order=1, pillar='home', pill='Home', title='Foundation First',
    description='Which money goal comes first? Home lists six, in order. Start at the bottom and work your way up.',
    lead='Which money goal comes first? Home lists six, in order. Start at the bottom and work your way up.',
    closing='In Claryo, the six steps use your own numbers.',
    src=('learn', 'home-{}'), crop=(0, 0, 780, 868), card=True, keys=['g'],   # the steps card alone: the household over it does not change
    # The last step is never ticked: the app counts its days and sets no target for them.
    states={**{str(i): (f'Home with {i} of its six steps done', f'{i} of 6 steps done') for i in range(6)},
            '6': ('Home with five steps done and all 30 days of a month paid for', '5 of 6 steps done, and all 30 days paid for')},
    steps=[
      # Each stop is headed by the step the card has open, the one it draws large (founder, 2026-12-29).
      ('0', 'Give every peso a job', 'Decide where each paycheck goes before you spend it. Mike has no plan yet, so this is his first step.'),
      ('1', 'Clear consumer debt', 'Consumer debt is money you owe on things like credit cards and car loans. Interest eats into every paycheck, so this goes next. Mike owes 1.2 months of income.'),
      ('2', 'Hold a 3 to 6 month emergency fund', 'An emergency fund is cash for bad surprises, like a lost job. Mike\'s debt is gone, so he can build one now. He has less than half a month of expenses saved.'),
      ('3', 'Protect your household', 'Insurance helps your family if you die or get very sick. Mike\'s fund can now pay for 4 months, so this comes next. Savings alone would support his family for about 2 years. He wants 15.'),
      ('4', 'Invest 15% of your income', 'Mike\'s family would now have money for all 15 years, so he can start to invest. To invest is to buy things that can grow or pay you. The goal is 15% of his income, and he is at 0%.'),
      ('5', 'Let assets pay the bills', 'Assets are things you own that can pay you, like shares or a flat you rent out. Mike now invests 15.8% of his income. What he owns pays for 6 days of each month.'),
      ('6', 'Reach all 30 days', 'What Mike owns now pays for a whole month. If he stopped working, it could still pay a usual month\'s bills. The app never ticks this step off. It keeps counting the days.'),
    ],
    over='Jump to a step', levers=[('g', 'Step you\'re on', ['1', '2', '3', '4', '5', '6', '30 days'])],
  ),
  dict(
    slug='paycheck', order=3, pillar='budget', pill='Budget', title='One Paycheck, Plan to Done',
    description='Plan a paycheck before it arrives, then tick off each part as you do it. Here is how Mike does it with ₱60,000.',
    lead='Plan a paycheck before it arrives, then tick off each part as you do it. Here is how Mike does it with ₱60,000.',
    closing='In Claryo, every paycheck you plan gets a page like this one.',
    # From the paycheck's own tag down, so the entries ticked at each stop are in the picture.
    src=('learn', 'paycheck-{}'), crop=(0, 336, 780, 1688), keys=['g'],
    states={str(i): (f'A paycheck\'s page: {s}', s[0].upper() + s[1:]) for i, s in enumerate(['planned, two days before payday', 'payday, with 0 of 8 entries done', '1 of 8 entries done', '4 of 8 entries done', '5 of 8 entries done', '6 of 8 entries done', '7 of 8 entries done', 'all 8 entries done'])},
    # The order is the founder's (2026-12-29): the debt, the essentials, the fund, the earmark, investing, then personal spending.
    steps=[
      ('0', 'Plan it before payday', 'Payday is two days away. Mike has already split his ₱60,000 five ways: Save, Repay, Spend, Earmark and Invest. No money has moved yet, so the gate is shut.'),
      ('1', 'Payday arrives', 'The money is here, so the gate opens. Mike doesn\'t have to work out where it goes. He decided two days ago, and now he has a list of 8 things to do.'),
      ('2', 'Pay the debt first', 'Mike pays ₱5,000 toward his debt and ticks it off. He pays it first so the money can\'t get spent on something else.'),
      ('3', 'Pay the essentials', 'Next come housing, transportation and food. The family can\'t do without these, so they come before any extras. That makes 4 of 8 done.'),
      ('4', 'Add to the emergency fund', 'Mike moves ₱4,000 into the emergency fund. The family can use this cash if something goes wrong, like a lost job.'),
      ('5', 'Set the earmark aside', 'An earmark is cash you set aside for a bill you know is coming. Mike puts away ₱4,720 for school tuition. When the bill comes, the cash is ready.'),
      ('6', 'Invest', 'Mike invests ₱11,280. He won\'t need this money for years, so he puts it where it can grow. Now there is one thing left on his list.'),
      ('7', 'Leave personal spending for last', 'Mike keeps ₱2,500 for himself. He can enjoy it, because everything else is done. All ₱60,000 went where he planned.'),
    ],
    over='Jump to a moment', levers=[('g', 'Entries done', ['Planned', 'Payday', '1', '4', '5', '6', '7', 'All 8'])],
  ),
  # The five jobs: each on the paycheck (v 0), and the page its money goes to (v 1).
  dict(
    slug='five-jobs', order=3.4, pillar='budget', pill='Budget', title='The Five Jobs of a Paycheck',
    description='Every peso in a paycheck can do one of five jobs: Repay, Spend, Save, Earmark or Invest. Pick a job and see where its money goes.',
    lead='Every peso in a paycheck can do one of five jobs: Repay, Spend, Save, Earmark or Invest. Pick a job and see where its money goes.',
    closing='In Claryo, you pick the job for each amount when you plan a paycheck.',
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
      ('0-0', 'Give every peso one of five jobs', 'It\'s easy to lose track of money that has no job. So Mike gives all ₱60,000 a job before payday. The jobs are Save, Repay, Spend, Earmark and Invest.'),
      ('1-1', 'Repay goes to a debt', 'Repay is money for what you owe. Mike\'s family owes ₱164,000 on two debts. This paycheck puts ₱5,000 toward them.'),
      ('2-1', 'Spend pays the month\'s costs', 'Spend is what it costs to live this month: housing, food, transportation and some fun. Mike\'s family spends about ₱70,000 a month. That is 51% of what comes in.'),
      ('3-1', 'Save goes to the emergency fund', 'Save is cash you keep for bad surprises, like a lost job. This paycheck adds ₱4,000. The fund holds ₱336,000, enough for about 4 months of expenses.'),
      ('4-1', 'Earmark waits for an expense', 'Earmark is cash for a bill you know is coming. This paycheck adds ₱4,720 for tuition. The bill is ₱56,640, and Mike has set aside ₱37,760 so far.'),
      ('5-1', 'Invest buys assets', 'Assets are things you own that can grow or pay you. This paycheck puts ₱11,280 in an index fund, which owns a small piece of many companies. Over the past year, Mike invested 15.8% of his income.'),
      ('0-1', 'Add the five up for the month', 'Here is a whole month at once. About half goes to spending. The rest builds savings, buys investments, pays off debt and waits for bills.'),
    ],
    over='Pick a job yourself',
    levers=[('j', 'Job', ['All five', 'Repay', 'Spend', 'Save', 'Earmark', 'Invest']), ('v', 'Show', ['On the paycheck', 'Where it goes'])],
  ),
  # The kinds of money that come in, and why a withdrawal is not one of them.
  dict(
    slug='income', order=3.7, pillar='budget', pill='Budget', title='What Counts as Income',
    description='A paycheck is income. So is money your investments pay you. Taking money out of savings is not, because it was already yours.',
    lead='A paycheck is income. So is money your investments pay you. Taking money out of savings is not, because it was already yours.',
    closing='In Claryo, you pick the kind when you add the money.',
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
      ('0', 'Start with the month', 'Money comes in on five days this December. The office blocks mark two paychecks, on the 14th and 29th. The crates mark three payments from investments.'),
      ('1', 'A paycheck is income', 'A paycheck is money you earn by working. Mike gets ₱60,000 and plans where all of it goes before it arrives.'),
      ('2', 'Portfolio income is income too', 'This is what your investments pay you, like interest, rent or dividends. A dividend is a share of a company\'s profit. Mike gets ₱8,000 on the 5th and saves it all.'),
      ('3', 'A withdrawal is not income', 'A withdrawal is money you take out of your own savings or investments. Mike takes out ₱40,000 for housing. It was already his, so it isn\'t new money.'),
      ('4', 'The month\'s income leaves it out', 'Mike\'s family made ₱136,800 this month. Adding the ₱40,000 would make the month look better than it was, so the app leaves it out.'),
      ('5', 'Withdraw from investments', 'Mike took the ₱40,000 out of his investments. So the app takes it off what he invested. He drops from 15.8% to 13.4%, below the 15% goal, and the number turns red.'),
      ('6', 'Withdraw from the emergency fund', 'This time Mike takes ₱30,000 from the emergency fund. The app takes it off what he saved. What he invested stays at 15.8%.'),
    ],
    over='Jump to a step',
    levers=[('g', 'Show', ['The month', 'Paycheck', 'Portfolio income', 'Withdrawal', 'Summary', 'From investments', 'From the fund'])],
  ),
  dict(
    slug='cash-flow', order=4, pillar='cash', pill='Cash Flow', title='Where a Month\'s Income Goes',
    description='Where does a month\'s pay go? Here are four families who each earn ₱120,000 a month from work. The water shows what they do with it.',
    lead='Where does a month\'s pay go? Here are four families who each earn ₱120,000 a month from work. The water shows what they do with it.',
    closing='In Claryo, the picture shows your own usual month.',
    src=('learn', 'cashflow-{}'), crop=(0, 300, 780, 1490), keys=['g'],
    states={str(i): (f'The Cash Flow tab for a household that {s}', s) for i, s in enumerate(['spends everything', 'is repaying debt and starting a fund', 'has no debt and a full fund', 'invests a quarter of its income'])},
    steps=[
      ('0', 'Everything is spent', 'This family spends all ₱120,000 it earns. It has no savings and no investments, and it owes 1.4 months of income. One lost paycheck would be a big problem.'),
      ('1', 'Repay, and start a fund', 'This family spends less, ₱88,000 a month. That frees up 17% of its income for debt and 10% for an emergency fund. The fund could pay for about 3 weeks.'),
      ('2', 'The debt is gone', 'With no debt to pay, that money can do other work. The fund can pay for 4 months. The family invests ₱16,000 a month and sets aside ₱8,000 for tuition.'),
      ('3', 'Invest more of it', 'This family\'s investments pay it ₱16,800 a month on top of its salary. It invests a quarter of all that comes in. The fund can pay for 6 months.'),
    ],
    over='Jump to a household', levers=[('g', 'The household', ['Spends it all', 'Repaying', 'Debt-free', 'Investing'])],
  ),
  dict(
    slug='emergency-fund', order=5, pillar='cash', pill='Cash Flow', title='How Long the Fund Lasts',
    description='If your pay stopped today, how long could your family keep going? An emergency fund buys you that time. Aim for 3 to 6 months of expenses.',
    lead='If your pay stopped today, how long could your family keep going? An emergency fund buys you that time. Aim for 3 to 6 months of expenses.',
    closing='In Claryo, your own savings fill the pool.',
    # The test draws half months (fund-0 … fund-16); the page uses the whole ones.
    src=('mocks', 'fund-{}'), pic=lambda k: [int(k) * 2], crop=(0, 80, 780, 1290), keys=['g'],
    states={str(i): (f'The Emergency Fund page at {i}.0 months of expenses', f'{i}.0 months of expenses') for i in range(9)},
    steps=[
      ('0', 'Start with no fund', 'An emergency fund is cash you keep for bad surprises, like a lost job. This family has none. If its pay stopped, it might have to borrow.'),
      ('1', 'Hold one month', 'The family spends ₱80,000 in a usual month. So ₱80,000 gives it one month to find new work. The pool has a red edge because the goal is at least 3 months.'),
      ('3', 'Reach three months', 'With ₱240,000, the family could go 3 months without pay. That is the low end of the goal, so the red goes away.'),
      ('4', 'Hold four months', 'The fund is now ₱320,000. The family could go 4 months without pay, which is inside the goal.'),
      ('6', 'Reach six months', 'The fund is now ₱480,000, or 6 months of expenses. The pool is full. New money can go to other goals, like investing.'),
      ('8', 'Go past six months', 'The family has ₱640,000, or 8 months of expenses. The pool was already full at 6, so only the number goes up. The extra cash could do another job.'),
    ],
    over='Change the months yourself', levers=[('g', 'Months of expenses', ['0', '1', '2', '3', '4', '5', '6', '7', '8'])],
  ),
  dict(
    slug='earmarks', order=5.5, pillar='cash', pill='Cash Flow', title='Set Aside Before a Bill Comes',
    description='Some big bills come every year, like school tuition. An earmark is cash you set aside for one of them, a little from each paycheck.',
    lead='Some big bills come every year, like school tuition. An earmark is cash you set aside for one of them, a little from each paycheck.',
    closing='In Claryo, your own paychecks fill each earmark.',
    src=('mocks', 'earmark-{}'), crop=(0, 110, 780, 1300), keys=['g'],
    states={str(i): (f'The Earmarks page with {s}', s[0].upper() + s[1:]) for i, s in enumerate(['nothing set aside yet', 'a tuition earmark just named, ₱0 of ₱56,640', '₱18,880 of ₱56,640 set aside for tuition', '₱37,760 of ₱56,640 set aside for tuition', 'the tuition earmark full at ₱56,640', '₱122,640 set aside for four things'])},
    steps=[
      ('0', 'Start with nothing set aside', 'Tuition of ₱56,640 is due in six months. Mike has set nothing aside for it yet. If he waits, the bill will eat almost a whole paycheck.'),
      ('1', 'Name the earmark', 'Mike names it Tuition, then enters the amount and the month it is due. The app does the math: ₱9,440 a month for 6 months.'),
      ('2', 'Add to it each paycheck', 'Mike gets paid twice a month, and he puts in ₱4,720 each time. After two months he has ₱18,880. A small amount each payday is easier than one big bill.'),
      ('3', 'Watch it fill', 'After four months, Mike has ₱37,760. That is 67% of the bill, with two months to go. He is right on time.'),
      ('4', 'Fill it before the bill is due', 'All ₱56,640 is there. When the bill comes in June, Mike can pay it, and the rest of his plan stays the same.'),
      ('5', 'Keep one for each expense', 'The family now has ₱122,640 set aside for four things. Three are costs that keep coming back, and one is a holiday. Car upkeep has no set bill, so it has no target.'),
    ],
    over='Jump to a moment', levers=[('g', 'The tuition earmark', ['Nothing', 'Named', '2 months', '4 months', 'Full', 'Three more'])],
  ),
  dict(
    slug='debt', order=6, pillar='cash', pill='Cash Flow', title='Which Debt to Clear First',
    description='If you owe money in four places, which debt do you pay off first? Claryo puts the small ones first, because you can finish them sooner.',
    lead='If you owe money in four places, which debt do you pay off first? Claryo puts the small ones first, because you can finish them sooner.',
    closing='In Claryo, the four parts hold your own debts.',
    src=('mocks', 'debt-{}'), crop=(0, 80, 780, 1560), keys=['g'],
    states={str(i): (f'The Consumer Debt page with {i} of four debts cleared', f'{i} of 4 debts cleared') for i in range(5)},
    steps=[
      ('0', 'Start with four debts', 'The family owes ₱207,000, or 1.5 months of income. Claryo sorts the debts by size and by interest, which is what a lender charges you. It says to pay off the Store card first.'),
      ('1', 'Clear the small, costly one', 'The Store card was small and charged high interest. Now it\'s gone, and the family owes ₱183,000. The Dental plan is next.'),
      ('2', 'Clear the other small one', 'The Dental plan is gone too. Two big debts are left, ₱164,000 in all. The Credit card goes next because it charges more interest.'),
      ('3', 'Clear the big, costly one', 'The Credit card is paid off. Only the Car loan is left. The family owes ₱110,000, which is less than one month of income.'),
      ('4', 'Clear the last one', 'The family owes nothing. The money that went to debt each month can now go to savings and investing.'),
    ],
    over='Jump to a moment', levers=[('g', 'Debts cleared', ['None', '1', '2', '3', 'All 4'])],
    note='When two debts are the same size, the one with higher interest goes first.',
  ),
  dict(
    slug='protection', order=7, pillar='protect', pill='Protection', title='Which Risks Get Through',
    description='What could go wrong for a family that counts on Mike\'s pay? Add three kinds of insurance, one at a time, and see which problems each one stops.',
    lead='What could go wrong for a family that counts on Mike\'s pay? Add three kinds of insurance, one at a time, and see which problems each one stops.',
    closing='In Claryo, the picture shows your own family\'s insurance.',
    src=('protect', 'protection-L{}-H{}-M{}'), crop=(0, 285, 780, 1425), keys=['l', 'h', 'm'],
    states={f'{l}-{h}-{m}': (
        'The Protection tab for Mike with ' + ('no life coverage', 'life coverage short of the goal', 'life coverage that meets the goal')[l]
        + f', critical illness coverage {"held" if h else "not held"} and medical coverage {"held" if m else "not held"}',
        'Nothing gets through' if n == 0 else f'{n} risks get through')
      for (l, h, m), n in {(0,0,0):7,(0,0,1):5,(0,1,0):6,(0,1,1):3,(1,0,0):7,(1,0,1):5,(1,1,0):6,(1,1,1):3,(2,0,0):4,(2,0,1):2,(2,1,0):3,(2,1,1):0}.items()},
    steps=[
      ('0-0-0', 'Start with no coverage', 'Coverage is how much your insurance would pay. Mike has none, so all seven risks can reach his family. If he died, their savings would last about 2 years.'),
      ('0-0-1', 'Add medical coverage', 'This helps pay the hospital. Mike\'s pays up to ₱1,000,000 a year. The fence goes up, and Flu and Accident go to sleep. Five risks can still get in.'),
      ('0-1-1', 'Add critical illness coverage', 'This pays Mike one large sum if he gets very sick. After the hospital bill, his family could live on the rest for about 6 months. Three risks can still get in.'),
      ('1-1-1', 'Add life coverage', 'This pays Mike\'s family if he dies. With savings, they would have money for 12 years. He wants 15, so the stone wall has a gap. Three risks can still get in.'),
      ('2-1-1', 'Raise life coverage to the goal', 'Mike adds more life coverage, and the wall closes. His family would now have money for about 16 years. None of the seven risks can get in.'),
    ],
    over='Change the coverage yourself',
    levers=[('m', 'Medical coverage', ['No', 'Yes']), ('h', 'Critical illness coverage', ['No', 'Yes']), ('l', 'Life coverage', ['None', 'Short of the goal', 'Meets the goal'])],
    note='Try critical illness coverage without medical coverage. The hospital bill uses it all up, so nothing is left for time off work.',
  ),
  dict(
    slug='life-coverage', order=8, pillar='protect', pill='Protection', title='How Many Years Are Funded',
    description='If Mike died today, how many years could his family keep going? Add life insurance and watch the stone wall close around the 15 years he wants.',
    lead='If Mike died today, how many years could his family keep going? Add life insurance and watch the stone wall close around the 15 years he wants.',
    closing='In Claryo, the years come from your own income, savings and insurance.',
# v: the wall (0) or the page scrolled to its year by year table (1).
    src=('learn', lambda k: ('life-years-{}' if k.endswith('-1') else 'life-{}').format(k.split('-')[0])), crop=(0, 160, 780, 1290), keys=['g', 'v'],
    states={f'{i}-{v}': (f'The life coverage page{view} with {s}', f'{s[0].upper() + s[1:]}{own}')
      for i, s in enumerate(['no life policy: 2.4 of 15 years funded', 'a ₱3.0M policy: 5.1 of 15 years funded', 'a ₱6.0M policy: 8.0 of 15 years funded', 'a ₱9.7M policy: 12.0 of 15 years funded', 'a ₱13.0M policy: all 15 years funded'])
      for v, (view, own) in enumerate([('', ''), ('\'s year by year table', ', year by year')])},
    steps=[
      ('0-0', 'Start with no policy', 'Without life insurance, Mike\'s family would have only savings to live on. The ₱3,086,000 would last about 2 years. Dashed stones are years with no money.'),
      ('1-0', 'Hold ₱3.0M of coverage', 'A life insurance policy pays your family if you die. This one pays ₱3.0M. If Mike died today, his insurance and savings would support his family for about 5 years. He wants 15.'),
      ('2-0', 'Raise coverage to ₱6.0M', 'Twice the insurance would support the family for 8 years. That is just over half of what Mike wants.'),
      ('3-0', 'Raise coverage to ₱9.7M', 'Now the family would have money for 12 years. Three years are still missing.'),
      ('3-1', 'Read it year by year', 'This list shows the money year by year. First it pays Mike\'s debts and the legal costs after a death. Then the family uses one year of income at a time. The money runs out in year 13.'),
      ('4-0', 'Meet the goal at ₱13.0M', 'Now all 15 years have money, and the wall has no gaps. Mike\'s family would have the time he wanted to give them.'),
    ],
    over='Jump to an amount',
    levers=[('g', 'Mike\'s life coverage', ['None', '₱3.0M', '₱6.0M', '₱9.7M', '₱13.0M']), ('v', 'Show', ['The wall', 'Year by year'])],
    note='This family wants 15 years at 75% of its income. In the app, you can change both.',
  ),
  # Health Coverage, from run 10's mockup of it (item 26; the app's page is still the older design).
  dict(
    slug='critical-illness', order=8.5, pillar='protect', pill='Protection', title='How Many Months Off Work',
    description='If you get very sick, you could face a big hospital bill and months without pay. Critical illness coverage helps with both. The app calls it Health coverage.',
    lead='If you get very sick, you could face a big hospital bill and months without pay. Critical illness coverage helps with both. The app calls it Health coverage.',
    closing='In Claryo, the months come from your own insurance, savings and income.',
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
      ('0-1-0', 'Start with medical coverage only', 'Mike gets very sick, and the hospital bill is ₱2,000,000. His medical insurance pays half. Savings pay ₱336,000. The family still has to find ₱664,000.'),
      ('1-1-0', 'Add ₱500,000 of coverage', 'Critical illness coverage pays you one large sum if you get very sick. Here the hospital takes all of it. The family still has to find ₱164,000.'),
      ('2-1-0', 'Raise coverage to ₱1.5M', 'Now the bill is paid and ₱836,000 is left. Mike could rest for about 6 months while his family lives on that money.'),
      ('2-1-1', 'Read it month by month', 'This list shows the money month by month. The hospital gets paid first. Then the family uses ₱136,800 a month, its usual income. The money runs out in month 7.'),
      ('3-1-0', 'Raise coverage to ₱3.0M', 'Now Mike could take about 17 months off. That is more than a year to get well without worrying about pay.'),
      ('2-0-0', 'Take the medical coverage away', 'Without medical coverage, the family pays the whole ₱2,000,000 bill. It uses up the ₱1.5M and all the savings, and ₱164,000 is still unpaid. Each kind of coverage does its own job.'),
    ],
    over='Change the coverage yourself',
    levers=[('l', 'Critical illness coverage', ['None', '₱500K', '₱1.5M', '₱3.0M']), ('m', 'Medical coverage', ['None', '₱1.0M a year']), ('v', 'Show', ['The drawing', 'Month by month'])],
    note='The ₱2,000,000 bill is an example. In the app, you can change it.',
  ),
  dict(
    slug='portfolio-income', order=9, pillar='growth', pill='Growth', title='Days Your Portfolio Pays For',
    description='Your investments can pay you while you own them. Claryo counts how many days of the month that money pays for. Watch the count climb to 30.',
    lead='Your investments can pay you while you own them. Claryo counts how many days of the month that money pays for. Watch the count climb to 30.',
    closing='In Claryo, the count comes from what your own investments paid you.',
    src=('learn', 'growth-{}'), crop=(0, 185, 780, 1325), keys=['g'],
    states={str(i): (f'The Growth tab with the portfolio paying for {d} of 30 days', f'{d} of 30 days') for i, d in enumerate([0, 3, 6, 12, 18, 24, 30])},
    steps=[
      ('0', 'Nothing paid yet', 'A portfolio is all the investments you own. This family has some, but they haven\'t paid it anything yet. The count is 0 of 30 days.'),
      ('1', 'The first income', 'Now the investments pay ₱8,400 a month. Some is interest, some is rent and some is dividends, which are shares of a company\'s profit. That pays for 3 days.'),
      ('3', 'Twelve days', 'The family spends ₱80,000 a month, and its investments pay ₱33,600. That is enough for 12 days. A job has to pay for the other 18.'),
      ('4', 'Past half the month', 'At ₱49,728 a month, the investments pay for 18 days. More than half the month no longer depends on a job. The app only counts full days.'),
      ('6', 'All thirty days', 'At ₱82,320 a month, the investments pay for all the family spends. Now work is a choice.'),
    ],
    over='Jump to a count', levers=[('g', 'Days paid for', ['0', '3', '6', '12', '18', '24', '30'])],
  ),
  dict(
    slug='projected-wealth', order=10, pillar='growth', pill='Growth', title='What Investing Could Grow To',
    description='What could your investments be worth in 10, 20, 30 or 40 years? Change how much you invest and watch the trees grow.',
    lead='What could your investments be worth in 10, 20, 30 or 40 years? Change how much you invest and watch the trees grow.',
    closing='In Claryo, this starts from your own investments and income.',
    # p 4 is the page scrolled to its year by year table.
    src=('mocks', 'wealth-{}-{}'), crop=(0, 80, 780, 1620), keys=['r', 'p'],
    states={f'{r}-{p}': (f'The Projected Wealth page with {share} of income invested, at {years} years: {fig}', f'{share} invested, {years} years: {fig}')
      for r, (share, figs) in enumerate([('10%', ['₱7.9M', '₱18.2M', '₱39.0M', '₱78.4M']), ('15%', ['₱9.1M', '₱21.8M', '₱47.4M', '₱95.2M']), ('20%', ['₱10.3M', '₱25.4M', '₱55.7M', '₱112M'])])
      for p, (years, fig) in enumerate(zip([10, 20, 30, 40], figs))}
      | {f'{r}-4': (f'The Projected Wealth page\'s year by year table with {share} of income invested', f'{share} invested, year by year') for r, share in enumerate(['10%', '15%', '20%'])},
    steps=[
      ('1-0', 'Look ten years ahead', 'This family has ₱2,750,000 and invests 15% of its income. In ten years, it could have ₱9.1M. Prices will rise too, so that would buy what ₱6.8M buys today.'),
      ('1-1', 'Look twenty years ahead', 'In twenty years, it could have ₱21.8M, or ₱12.1M in today\'s money. The growth from past years is now growing too. This is called compounding.'),
      ('1-2', 'Look thirty years ahead', 'Ten more years could more than double it, to ₱47.4M. That is ₱19.5M in today\'s money.'),
      ('1-3', 'Look forty years ahead', 'Ten more years could double it again, to ₱95.2M. That is ₱29.2M in today\'s money. Time does most of the work, so it helps to start early.'),
      ('2-2', 'Invest 20% for thirty years', 'What if the family invests 20% and not 15%? At thirty years, it could have ₱55.7M. That is ₱8.3M more.'),
      ('0-2', 'Invest 10% for thirty years', 'What if it invests only 10%? At thirty years, it could have ₱39.0M. That is ₱8.4M less than at 15%.'),
      ('1-4', 'Read it year by year', 'This list shows one year at a time. In 2027, the family adds ₱246,240 and growth adds ₱206,854. By 2036, it could have ₱9,078,269.'),
    ],
    over='Change the projection yourself',
    levers=[('r', 'Share of income invested', ['10%', '15%', '20%']), ('p', 'Years ahead', ['10', '20', '30', '40', 'Year by year'])],
    note='No one can promise these numbers. They assume your money grows 7% a year, prices rise 3% a year, and you invest until 2056. Real life will be different.',
  ),
  dict(
    slug='investment-portfolio', order=11, pillar='growth', pill='Growth', title='A Core and Its Satellites',
    description='Keep most of your money in the investments you know best. Claryo calls that your core. The rest sits on small islands beside it, called satellites.',
    lead='Keep most of your money in the investments you know best. Claryo calls that your core. The rest sits on small islands beside it, called satellites.',
    closing='In Claryo, the islands hold your own investments.',
    src=('mocks', 'portfolio-{}'), crop=(0, 80, 780, 1688), keys=['g'],
    states={str(i): (f'The Investment Portfolio page with {s} picked', f'{s[0].upper() + s[1:]} picked') for i, s in enumerate(['the core', 'Valuables', 'Speculation'])},
    steps=[
      ('0', 'Start with the core', 'The core is the big island. This family keeps ₱2,450,000 here, in a fund, shares, bonds and a bank deposit. A share is a small piece of a company. A bond is a loan that pays you interest.'),
      ('1', 'Pick Valuables', 'A satellite is for something outside your core. This one holds ₱250,000 in gold bars and a watch. They may gain value, but they pay nothing while you own them.'),
      ('2', 'Pick Speculation', 'To speculate is to bet that a price will go up. This family keeps that part small: ₱300,000 in tech shares and Bitcoin. If it lost it all, it would still have its core.'),
    ],
    over='Pick an island', levers=[('g', 'Show', ['Core', 'Valuables', 'Speculation'])],
  ),
]

SRC = {'learn': LEARN, 'mocks': MOCKS, 'protect': PROTECT, 'budget': BUDGET}

def esc(s): return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')

# The picture on a lesson's tile (the Learn index, and the previous and next lesson under a lesson):
# a 4:3 band of one of its pictures, from this row down. Chosen by eye to hold the drawing. A third
# number is the band's height where 4:3 across the whole width would cut a row or a label: a taller
# band has the picture's own edges carried out to the sides, a shorter one is cut in from both sides.
# No band's top or foot runs through words or a head (2026-12-31); a pointer line may run off it.
COVERS = {
    'foundation': ('3', 0, 868), 'paycheck': ('3', 0, 540), 'cash-flow': ('3', 412), 'emergency-fund': ('4', 270), 'debt': ('0', 362, 705),
    'protection': ('2-1-1', 372), 'life-coverage': ('3-0', 395, 685), 'portfolio-income': ('4', 300), 'projected-wealth': ('1-2', 270),
    'investment-portfolio': ('0', 280), 'earmarks': ('5', 255, 590), 'five-jobs': ('0-1', 270, 745), 'income': ('0', 325, 700), 'critical-illness': ('2-1-0', 400, 650),
    # five-jobs shows the month's summary, all five jobs: the paycheck lesson has the paycheck.
}

# The pictures the page's frame cuts mid-list, faded out at the foot as the landing page's five are
# (`both` fades the top too, where the page was scrolled). A picture not named here ends clean.
FADES = {
    'paycheck': lambda k: 'foot', 'five-jobs': lambda k: 'foot', 'debt': lambda k: 'foot', 'earmarks': lambda k: 'foot',
    'income': lambda k: 'foot', 'investment-portfolio': lambda k: 'foot',
    'life-coverage': lambda k: 'both' if k.endswith('-1') else '', 'critical-illness': lambda k: 'both' if k.endswith('-1') else 'foot',
    'projected-wealth': lambda k: 'both' if k.endswith('-4') else '',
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
    if os.path.isdir(out):
        state, top, tall = (COVERS[slug] + (w * 3 // 4,))[:3]
        cut = Image.open(os.path.join(out, f'p-{state}.webp')).convert('RGB').crop((0, top, w, top + tall))
        if tall > w * 3 // 4:
            wide = Image.new('RGB', (tall * 4 // 3, tall))
            side = (wide.width - w) // 2
            wide.paste(cut.crop((0, 0, 1, tall)).resize((side, tall)), (0, 0))
            wide.paste(cut.crop((w - 1, 0, w, tall)).resize((wide.width - w - side, tall)), (side + w, 0))
            wide.paste(cut, (side, 0))
            cut = wide
        elif tall < w * 3 // 4:
            side = (w - tall * 4 // 3) // 2
            cut = cut.crop((side, 0, w - side, tall))
        cut.resize((640, 480), Image.LANCZOS).save(os.path.join(out, 'cover.webp'), quality=82, method=6)
    if NIGHT:
        print(f'{slug:22} {len(page["states"]):3} night pictures {sum(os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)) // 1024:5} KB')
        return
    url = lambda key: "{{ '/assets/scene/%s/p-%s.webp' | relative_url }}" % (slug, key)
    first = page['steps'][0][0]
    fade = lambda k: (' cut-' + FADES[slug](k)) if slug in FADES and FADES[slug](k) else ''
    shots = '\n'.join(
        f'    <img class="shot{fade(k)}{" on" if k == first else ""}" data-s="{k}" {"src" if k == first else "data-src"}="{url(k)}" width="{w}" height="{h}" data-own="{esc(own)}" alt="{esc(alt)}">'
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
    if not ONLY or page['slug'] in ONLY: write(page)
