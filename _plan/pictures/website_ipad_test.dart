// The public website's pictures of the app on an iPad (`../claryo/assets/scene/ipad-*.webp`): the
// same invented household as website_screens_test, in pesos, on an iPad Air 11-inch (1180x820
// points, written at 2x): three tabs standing upright, and a page behind each on its side. The website's `_plan/pictures/README.md` says how to run it.
//
//   flutter test --dart-define=REPORT_PICTURES=<folder> --dart-define=WEBSITE_FONTS=<fonts> \
//     --dart-define=WEBSITE_TODAY=2026-12-29T21:00:00 test/report_pictures/website_ipad_test.dart
//
// Add --dart-define=WEBSITE_DARK=true for the night twins.
import 'package:claryo/domain/enums.dart';
import 'package:claryo/domain/models/income_plan.dart';
import 'package:claryo/domain/models/tracked_account.dart';
import 'package:claryo/domain/signal_id.dart';
import 'package:claryo/pages/home/life_scene_page.dart';
import 'package:claryo/providers/data_providers.dart';
import 'package:claryo/providers/home_providers.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/misc.dart' show Override;
import 'package:flutter_test/flutter_test.dart';
import 'package:go_router/go_router.dart';

import '../helpers/cash_flow_households.dart';
import '../helpers/fund_homes.dart' show fundDatabase;
import '../helpers/protection_households.dart';
import '../helpers/real_tabs.dart';
import '../helpers/report_picture.dart';
import 'website_kit.dart';

const _side = Size(1180, 820);

/// The year lit on Life's wall and in its table: --dart-define=IPAD_YEAR=0 lights none.
const _year = int.fromEnvironment('IPAD_YEAR', defaultValue: 3);

const _up = Size(820, 1180);

/// The Investment Portfolio's household, the Learn page's own (website_mocks_test `_portfolio`): a
/// core of 2,450,000, Valuables and Speculation. The three that pay keep the kit's account ids, so
/// the household's own payouts land on them.
TrackedAccount _held(
  String id,
  String name,
  double balance,
  AccountType type, {
  String? at,
  String? role,
  AssetCategory? what,
  List<Map<String, dynamic>> ledger = const [],
}) => TrackedAccount(
  id: id,
  userId: 'u',
  name: name,
  accountType: type,
  currency: sitePhp,
  startingBalance: balance,
  heldAt: at,
  portfolioRole: role,
  assetCategory: what,
  transactions: ledger,
  lastValuedOn: DateTime(siteNow.year, siteNow.month, 20),
  createdAt: DateTime(siteNow.year, siteNow.month - 11, 2),
  updatedAt: siteNow.subtract(const Duration(days: 1)),
);

Map<String, dynamic> _added(int monthsAgo, double amount) {
  final on = DateTime(siteNow.year, siteNow.month - monthsAgo, 4);
  String two(int n) => '$n'.padLeft(2, '0');
  return {
    'date': '${on.year}-${two(on.month)}-${two(on.day)}',
    'amount': amount,
    'type': 'deposit',
  };
}

final _holdings = [
  _held('Index fund', 'Index fund', 1450000, AccountType.indexFund, at: 'Kestrel'),
  // The holding the picture opens: what was added to it comes to its 500,000.
  _held(
    'Shares',
    'Dividend shares',
    440000,
    AccountType.stocks,
    at: 'Harbor',
    ledger: [_added(6, 20000), _added(3, 20000), _added(0, 20000)],
  ),
  _held('Bonds', 'Government bonds', 400000, AccountType.bonds, at: 'Northbank'),
  _held('deposit', 'Five-year deposit', 100000, AccountType.timeDeposit, at: 'Coastal'),
  _held('Rental flat', 'Rental flat', 0, AccountType.realEstate, what: AssetCategory.condo),
  _held('gold', 'Gold bars', 160000, AccountType.collectibles,
      at: 'Pioneer', role: 'Valuables', what: AssetCategory.preciousMetals),
  _held('watch', 'Dress watch', 90000, AccountType.collectibles,
      role: 'Valuables', what: AssetCategory.watches),
  _held('tech', 'Tech shares', 180000, AccountType.stocks, at: 'Harbor', role: 'Speculation'),
  _held('bitcoin', 'Bitcoin', 120000, AccountType.crypto, at: 'Meridian', role: 'Speculation'),
];

/// What each paycheck of a calendar month spends over or under the kit's 40,000. The twelve add up
/// to nothing and each kind keeps its share of the swing, so the usual month (80,000) and every
/// kind's share are the kit's; only the months differ, so Expenses' Month by month has a shape.
/// The index fund takes the other side, so a paycheck is still planned to the last peso.
const _swing = [-3000, 1000, -2000, 4000, -1000, -4000, 2000, 0, 5000, -3000, -1000, 2000];

IncomePlan _swung(DateTime day) {
  final d = _swing[day.month - 1].toDouble();
  return householdPlan(
    day,
    60000,
    currency: sitePhp,
    spend: {
      ExpenseCategory.housing: 20000,
      ExpenseCategory.food: 9000 + d * 0.5,
      ExpenseCategory.transportation: 3500 + d * 0.2,
      ExpenseCategory.personal: 2500 + d * 0.3,
      ExpenseCategory.debt: 5000,
    },
    entries: [
      (SavingsCategory.emergencyFund, 'Emergency Fund', 4000, 'Main fund'),
      (SavingsCategory.sinkingFund, 'Tuition', 4720, null),
      (SavingsCategory.retirement, 'Index fund', 11280 - d, 'Index fund'),
    ],
  );
}

final _uneven = siteCashOf(
  plans: sitePlansOf(
    paycheck: _swung,
    open: siteHalfDone(_swung(DateTime(siteNow.year, siteNow.month, siteNow.day))),
  ),
);

/// The app's own router on [tab], on the site's household, on an iPad on its side.
Future<void> _open(
  WidgetTester tester,
  NavTab tab, {
  CoveredHousehold? home,
  String? push,
  List<Override> also = const [],
  Size size = _side,
}) async {
  tester.view.display.size = size;
  tester.view.display.devicePixelRatio = 1;
  addTearDown(tester.view.display.reset);
  await pumpRealTab(
    tester,
    tab,
    dark: siteDark,
    size: size,
    cash: (home ?? siteHome).cash,
    covered: home ?? siteHome,
    home: sitePhp,
    now: siteNow,
    ownSteps: true,
    goals: (g) => g.copyWith(horizonYears: 15),
    also: [
      supabaseDataSourceProvider.overrideWithValue(
        fundDatabase((home ?? siteHome).cash.accounts),
      ),
      ...also,
    ],
  );
  if (push != null) {
    GoRouter.of(
      tester.element(find.byType(Scaffold).first),
    ).push<void>(push).ignore();
    await tester.pumpAndSettle();
  }
}

void _shot(String name, Future<void> Function(WidgetTester t) open) =>
    testWidgets(name, (t) async {
      debugDisableShadows = false;
      try {
        await open(t);
        await saveReportPicture(t, find.byKey(kRealTabKey), 'ipad-$name');
        await closeRealTab(t);
      } finally {
        debugDisableShadows = true;
      }
    });

void main() {
  setUpAll(loadSiteFonts);

  // A tap on a row lights its stone and moves no scroll, so the settings stay in view.
  _shot('life', (t) async {
    await _open(t, NavTab.protection, push: '/life-coverage');
    if (_year > 0) {
      await t.tap(find.byKey(lifeYearKey(_year)), warnIfMissed: false);
      await t.pumpAndSettle();
    }
  });
  _shot(
    'expenses',
    (t) => _open(
      t,
      NavTab.cashFlow,
      home: siteHousehold(const [], null, _uneven),
      push: '/expenses',
    ),
  );
  // The holding open beside the core is one that pays, so its pane has its payouts to show.
  _shot('portfolio', (t) async {
    await _open(
      t,
      NavTab.growth,
      home: siteHousehold(
        const [],
        null,
        cashHousehold(accounts: _holdings, plans: sitePlans),
      ),
      push: '/investment-portfolio',
      also: [
        // What a tablet's pane reads: a holding it can't find closes on itself.
        for (final a in _holdings)
          trackedAccountByIdProvider(a.id).overrideWith((_) => a),
      ],
    );
    // Its row is below the fold: scroll to it, tap it, and put the page back at its top.
    final row = find.text('Dividend shares').last;
    await t.ensureVisible(row);
    await t.pumpAndSettle();
    final list = Scrollable.of(t.element(row)).position;
    await t.tap(row, warnIfMissed: false);
    await t.pumpAndSettle();
    list.jumpTo(0);
    await t.pumpAndSettle();
  });
  _shot('cash-flow-up', (t) => _open(t, NavTab.cashFlow, size: _up));
  _shot('protection-up', (t) => _open(t, NavTab.protection, size: _up));
  _shot('growth-up', (t) => _open(t, NavTab.growth, size: _up));
}
