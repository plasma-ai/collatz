#!/usr/bin/env python3
"""The arming rule and the reserve rule of campaign/guides/captain.md "Spend
rules" and "Each launch", computed before a launch and pasted into the ledger
row.

Arming: never arm when  S + M + E + R_close > C, where
  C       the campaign cap named to the captain at launch,
  S       the campaign spend so far (recorded actuals, armed caps of active
          runs, the probe rows; all estimates),
  M       the new run's --max-cost,
  E       the exposure beyond the cap: k x r x T, with r the largest main-step
          rate the ledger has recorded for the station in USD per minute (the
          captain's starting estimate until one is observed), T the
          substantive step ceiling in minutes (work_timeout; 360 at the
          station preset) and k the number of Codex nodes of this campaign
          that can be running on the machine after the arming: the new root
          plus its admitted children, plus every other active root of this
          campaign and its admitted children (S books those runs at their
          armed caps only, so their one-step overshoot is booked here or
          nowhere),
  R_close the closeout reserve, a tenth of C.
Launch stop: nothing is armed once S passes 0.80 x C.
Reserve: reserve_budget >= r x D (D the parent's estimate in minutes of the
node's longest substantive step) and >= the largest single Codex step the
ledger has recorded for the node's retained step kinds at its work_timeout
(--largest-step; the starting estimate the maintainer names at launch until
one is recorded).

Every figure is an estimate. Exit 0 when the arming passes, 1 when it fails,
2 on bad arguments.

Usage: cap_check.py --cap C --spent S --max-cost M --rate r [--ceiling-min 360]
                    [--concurrent 1] [--closeout-share 0.10] [--stop-share 0.80]
                    [--largest-step 0] [--expected-min D]
"""

import argparse
import sys

p = argparse.ArgumentParser()
p.add_argument('--cap', type=float, required=True)
p.add_argument('--spent', type=float, required=True)
p.add_argument('--max-cost', type=float, required=True)
p.add_argument(
    '--rate',
    type=float,
    required=True,
    help='the largest main-step rate the ledger has recorded for the station, USD per minute',
)
p.add_argument('--ceiling-min', type=float, default=360.0)
p.add_argument(
    '--concurrent',
    type=int,
    default=1,
    help='every Codex node of this campaign that can be running after the arming, active roots and their children included',
)
p.add_argument('--closeout-share', type=float, default=0.10)
p.add_argument('--stop-share', type=float, default=0.80)
p.add_argument(
    '--largest-step',
    type=float,
    default=0.0,
    help="the largest single Codex step the ledger has recorded for the node's retained step kinds at its work_timeout",
)
p.add_argument('--expected-min', type=float, default=None)
a = p.parse_args()
if a.cap <= 0 or a.concurrent < 1 or a.rate <= 0:
    print('cap and rate must be positive and concurrent at least 1', file=sys.stderr)
    sys.exit(2)

exposure = a.concurrent * a.rate * a.ceiling_min
r_close = a.closeout_share * a.cap
total = a.spent + a.max_cost + exposure + r_close
stop_line = a.stop_share * a.cap
ok = total <= a.cap and a.spent <= stop_line

print(f'campaign cap C = {a.cap:.2f} (estimates throughout)')
print(
    f'spent S = {a.spent:.4f}; launch stop at {a.stop_share:.0%} of C = {stop_line:.2f}: '
    f'{"under" if a.spent <= stop_line else "PASSED (arm nothing)"}'
)
print(
    f'exposure E = {a.concurrent} x {a.rate:.3f} USD/min x {a.ceiling_min:.0f} min = {exposure:.2f} '
    f'(k = every Codex node of the campaign that can be running after this arming)'
)
print(f'closeout reserve R_close = {a.closeout_share:.0%} x C = {r_close:.2f}')
print(
    f'arming: S + M + E + R_close = {a.spent:.4f} + {a.max_cost:.2f} + {exposure:.2f} + {r_close:.2f} = {total:.2f} '
    f'{"<=" if total <= a.cap else ">"} {a.cap:.2f}: {"PASS" if total <= a.cap else "FAIL"}'
)
floor = a.largest_step
if a.expected_min is not None:
    floor = max(floor, a.rate * a.expected_min)
    print(
        f'reserve floor: max({a.largest_step:.2f}, {a.rate:.3f} x {a.expected_min:.0f} min) = {floor:.2f}'
    )
else:
    print(
        f'reserve floor: {floor:.2f} (the largest recorded Codex step; pass --expected-min for the rate term)'
    )
print(
    f'--reserve-budget must be at least {floor:.2f} (absolute), and --max-cost {a.max_cost:.2f} must exceed it '
    f'by the real work expected: {"ok" if a.max_cost > floor else "CAP AT OR UNDER THE RESERVE FLOOR"}'
)
print(
    f'hard worst case for this run: max_cost + one Codex step = {a.max_cost:.2f} + {a.rate * a.ceiling_min:.2f} = {a.max_cost + a.rate * a.ceiling_min:.2f}'
)
sys.exit(0 if ok else 1)
