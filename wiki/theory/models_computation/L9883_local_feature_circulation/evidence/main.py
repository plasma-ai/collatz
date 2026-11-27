"""Exact local-feature returns and a positive count-balanced circulation.

From the repository root run:
  uv run --no-sync python wiki/theory/models_computation/L9883_local_feature_circulation/evidence/main.py
Both modes check all 579 weighted literal edges, two local returns, three
pattern returns, four valuation-domain fixtures, and four control cycles.
Arithmetic is integral. Runtime is normally under five seconds. The finite
circulation implies the stated universal exclusion by the proof's summation;
no search for divergent orbits or all-input descent is performed.
"""

from __future__ import annotations

import json
from collections import Counter
from itertools import pairwise
from pathlib import Path

from util.model import (
    CONTROL_CYCLES,
    observations,
    require,
    step,
    ternary,
    transition_table,
)

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def local_returns() -> dict[str, int]:
    """Replay literal segments whose complete local tuples return."""
    for segment, expected in (
        ((1097, 1646, 823, 1235, 1853), (79, 11, 0, 1, 0)),
        ((22082, 11041, 16562), (33, 15, 1, 0, 2)),
    ):
        require(all(n > 1 and n % 3 for n in segment), 'active unit return')
        require(
            all(step(n) == m for n, m in pairwise(segment)), 'literal return successors'
        )
        require(
            observations(segment[0])[0] == observations(segment[-1])[0] == expected,
            'complete local tuple returns',
        )
    records = json.loads((HERE / 'assets/pattern_returns.json').read_text())
    require(len(records) == 3, 'three declared pattern returns')
    for record in records:
        segment, width = record['segment'], record['width']
        require(all(n > 1 and n % 3 for n in segment), 'pattern return active units')
        require(
            all(step(n) == m for n, m in pairwise(segment)),
            'pattern return literal successors',
        )

        def feature(n: int, width: int = width) -> tuple:
            digits = ternary(n)
            blocks = Counter(
                tuple(digits[i : i + width]) for i in range(len(digits) - width + 1)
            )
            return observations(n)[0], blocks

        require(feature(segment[0]) == feature(segment[-1]), 'joint pattern return')
    return {'local_returns': 2, 'pattern_returns': 3}


def circulation() -> dict[str, int]:
    """Recompute both zero balances from the positive integer weights."""
    terms = json.loads((HERE / 'assets/circulation.json').read_text())
    require(len(terms) == len({n for n, _ in terms}) == 579, '579 distinct sources')
    feature_balance: Counter[tuple] = Counter()
    count_balance: Counter[int] = Counter()
    for n, weight in terms:
        m = step(n)
        require(n > 1 and n % 3 and m > 1 and m % 3, 'literal active unit edge')
        require(isinstance(weight, int) and weight > 0, 'positive integer weight')
        for sign, point in ((1, n), (-1, m)):
            feature, counts = observations(point)
            feature_balance[feature] += sign * weight
            for transition, count in counts.items():
                count_balance[transition] += sign * weight * count
    require(
        all(value == 0 for value in feature_balance.values()), 'feature divergence zero'
    )
    require(
        all(value == 0 for value in count_balance.values()), 'full count balance zero'
    )
    require(max(n for n, _ in terms) == 7874, 'maximum witness source')
    return {'weighted_edges': len(terms), 'max_source': 7874}


def guards_and_controls() -> dict[str, int]:
    """Recheck boundary fixtures and the exact signed/quinary cycles."""
    fixtures = (
        (514, (118, 10, 1, 0, 2), (14, 9, 0, 1, 0)),
        (560, (76, 10, 4, 0, 1), (35, 9, 3, 0, 1)),
        (517, (29, 10, 0, 1, 0), (76, 10, 3, 0, 1)),
        (523, (35, 10, 0, 2, 0), (301, 10, 0, 1, 0)),
    )
    for n, source, target in fixtures:
        require(
            observations(n)[0] == source and observations(step(n))[0] == target,
            'source and quotient guard fixture',
        )
    for multiplier, offset, cycle in CONTROL_CYCLES:
        require(all(n > 1 and n % multiplier for n in cycle), 'control unit/halt guard')
        require(
            all(
                step(n, multiplier, offset) == cycle[(i + 1) % len(cycle)]
                for i, n in enumerate(cycle)
            ),
            'control literal cycle',
        )
    table = transition_table()
    reset = set(range(len(table)))
    for _ in range(8):
        reset = {table[q][2] for q in reset}
    require(reset == {41} and table[41][2] == 41, 'eight-2 reset from every state')
    return {'guard_fixtures': 4, 'control_cycles': 4, 'reset_states': len(table)}


def main() -> int:
    """Run the declared complete finite certificate."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, function in (
        ('local returns', local_returns),
        ('circulation', circulation),
        ('guards and controls', guards_and_controls),
    ):
        try:
            print(json.dumps(function(), sort_keys=True))
            checker.check(name, True)
        except (ArithmeticError, ValueError, KeyError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
