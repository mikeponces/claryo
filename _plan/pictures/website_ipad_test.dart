// The public website's pictures of the app on an iPad (`../claryo/assets/scene/ipad-*.webp`): the
// same invented household as website_screens_test, in pesos, on an iPad Air 11-inch on its side
// (1180x820 points, written at 2x). The website's `_plan/pictures/README.md` says how to run it.
//
//   flutter test --dart-define=REPORT_PICTURES=<folder> --dart-define=WEBSITE_FONTS=<fonts> \
//     --dart-define=WEBSITE_TODAY=2026-12-29T21:00:00 test/report_pictures/website_ipad_test.dart
//
// Add --dart-define=WEBSITE_DARK=true for the night twins.
import 'package:claryo/data/supabase_data_source.dart'
    show TrackedAccountPurpose;
import 'package:claryo/domain/enums.dart';
import 'package:claryo/domain/signal_id.dart';
import 'package:claryo/pages/home/life_scene_page.dart';
import 'package:claryo/providers/commitment_providers.dart';
import 'package:claryo/providers/data_providers.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/misc.dart' show Override;
import 'package:flutter_test/flutter_test.dart';
import 'package:go_router/go_router.dart';

import '../helpers/cash_flow_households.dart';
import '../helpers/earmark_homes.dart' show AnEarmark, HandedEarmarks;
import '../helpers/fund_homes.dart' show fundDatabase;
import '../helpers/protection_households.dart';
import '../helpers/real_tabs.dart';
import '../helpers/report_picture.dart';
import 'website_kit.dart';

const _side = Size(1180, 820);

/// The year lit on Life's wall and in its table: --dart-define=IPAD_YEAR=0 lights none.
const _year = int.fromEnvironment('IPAD_YEAR', defaultValue: 3);

DateTime _due(int months) => DateTime(siteNow.year, siteNow.month + months, 20);

/// The household's four earmarks, the Learn page's own (website_mocks_test): 122,640 set aside.
final _earmarks = [
  AnEarmark(
    'Tuition',
    const [56640],
    target: 56640,
    due: _due(1),
    recurs: true,
    currency: sitePhp,
  ),
  AnEarmark(
    'Insurance premiums',
    const [24000],
    target: 48000,
    due: _due(5),
    recurs: true,
    currency: sitePhp,
  ),
  const AnEarmark('Car upkeep', [12000], recurs: true, currency: sitePhp),
  AnEarmark(
    'Family holiday',
    const [30000],
    target: 90000,
    due: _due(8),
    currency: sitePhp,
  ),
];

CommitmentListItem _item(AnEarmark e) => CommitmentListItem(
  commitmentId: e.name,
  kind: e.kind,
  name: e.name,
  cadence: e.recurs || e.target == null
      ? CommitmentCadence.annual
      : CommitmentCadence.once,
  status: CommitmentStatus.active,
  icon: e.icon,
  targetAmount: e.target,
  currentDue: e.due,
  accounts: e.accounts,
  balanceHome: e.held.fold(0, (a, b) => a + b),
);

final _withEarmarks = cashHousehold(
  plans: siteCash.plans,
  accounts: [
    ...siteCash.accounts,
    for (final e in _earmarks) ...e.accounts,
  ],
  debts: siteCash.debts,
  purposes: {
    for (final e in _earmarks)
      for (final a in e.accounts)
        a.id: TrackedAccountPurpose(e.kind.purposeCategory, const {}, {e.name}),
  },
);

/// The household's twelve months with its payouts on their real beats: the flat pays every month,
/// the shares every third (18,000) and the bonds twice a year (16,800). A year's total, the usual
/// month (136,800) and each stream's share are the kit's; only the months differ, so Income's
/// Month by month has a shape.
final _uneven = siteCashOf(
  plans: [
    ...sitePlansOf(payouts: 0),
    for (var back = 0; back < 12; back++) ...[
      sitePayout(_ago(back, 5), 'Rental flat', 8000),
      if (back % 3 == 0) sitePayout(_ago(back, 10), 'Shares', 18000),
      if (back % 6 == 1) sitePayout(_ago(back, 20), 'Bonds', 16800),
    ],
  ],
);

DateTime _ago(int back, int day) =>
    DateTime(siteNow.year, siteNow.month - back, day);

/// The app's own router on [tab], on the site's household, on an iPad on its side.
Future<void> _open(
  WidgetTester tester,
  NavTab tab, {
  CoveredHousehold? home,
  String? push,
  List<Override> also = const [],
}) async {
  tester.view.display.size = _side;
  tester.view.display.devicePixelRatio = 1;
  addTearDown(tester.view.display.reset);
  await pumpRealTab(
    tester,
    tab,
    dark: siteDark,
    size: _side,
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
    'income',
    (t) => _open(
      t,
      NavTab.cashFlow,
      home: siteHousehold(const [], null, _uneven),
      push: '/income',
    ),
  );
  _shot(
    'earmarks',
    (t) => _open(
      t,
      NavTab.cashFlow,
      home: siteHousehold(const [], null, _withEarmarks),
      push: '/earmarks',
      also: [
        commitmentsListProvider.overrideWith(
          () => HandedEarmarks((
            active: [for (final e in _earmarks) _item(e)],
            closed: const [],
          )),
        ),
      ],
    ),
  );
  _shot('cash-flow', (t) async {
    await _open(t, NavTab.cashFlow);
    await t.tap(find.textContaining('Housing, Food').first, warnIfMissed: false);
    await t.pumpAndSettle();
  });
}
