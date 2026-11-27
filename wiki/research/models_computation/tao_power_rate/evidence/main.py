#!/usr/bin/env python3
"""Replay finite height-transfer, phase and integer-passage diagnostics.

From the repository root:
uv run --no-sync python wiki/research/models_computation/tao_power_rate/evidence/main.py

Dependencies are the repository environment, NumPy and SciPy. Full coverage:
2,262 exact binomial convolutions and one exact plateau counterexample;
637 rational cyclic-record products; all primitive frequencies at n=6,8,10,
two proportional splits and four twists; selected actual frequencies at
n=40,80,120,160 and three L1155 resonances; central-height words through
m=10; positive integer passage tests at x=100000 and 1000000, k=6, m=1,2,3.
Expected runtime below one minute on one thread, memory below 1 GiB.
--quick keeps n=6,8, selected n=40, central words through m=4, and x=100000.

Congruences, binomial identities and cyclic products use exact arithmetic.
Phase sums and harmonic counts use complex/double floats with documented
truncation tails; they check implementations and report observations only.
No fitted decay, maximum over unsampled twists, or asymptotic conclusion is
certified. All failure paths remain active under python -O.
Disposable output is written beside this file under output/diagnostics.json.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from tools import Checker, evidence_parser

from util import head_phase, passage, passage_lines, transfer


def main() -> int:
    """Run the full declared domains unless --quick is requested."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    exact = transfer.exact_countermodel()
    checker.check(
        'exact geometric convolutions and plateau counterexample',
        exact['negative_binomial_convolutions'] == 2262
        and exact['plateau_counterexample']['rhs_probability_upper']
        == '8244773/268435456',
    )
    cyclic_count = passage.exact_cyclic()
    checker.check('637 exact cyclic record products', cyclic_count == 637)

    levels = (6, 8) if args.quick else (6, 8, 10)
    census = []
    for tau in (0.0, math.pi / 8, math.pi / 4, math.pi / 2):
        distributions = head_phase.laws(max(levels), tau)
        for n in levels:
            for k in (n // 2, 3 * n // 4):
                census.append(head_phase.scan(n, k, tau, distributions))
    count = sum(row['frequencies'] for row in census)
    expected = 38880 if args.quick else 353808
    max_error = max(row['composition_error'] for row in census)
    checker.check(
        'full primitive-frequency census and independent composition check',
        count == expected and max_error < 5e-13,
        f'coverage={count}, max absolute discrepancy={max_error}',
    )

    selected = []
    for n in (40,) if args.quick else (40, 80, 120, 160):
        K = int(n * math.log2(3)) - 6
        for label, xi in (
            ('power', 2**K),
            ('odd_one', 1),
            ('near_power_core', 2**K + (-1 if K & 1 else 1)),
        ):
            if xi % 3 == 0:
                continue
            row = transfer.coherence(n, xi)
            row['family'] = label
            selected.append(row)
    resonances = ((53, 84),) if args.quick else ((53, 84), (106, 168), (159, 252))
    for n, D in resonances:
        q = 3**n
        r = 2**D - q
        d1 = (q // (128 * abs(r))).bit_length() - 1
        d2 = ((3 ** (n - 4)) // 128).bit_length() - 1
        l1 = 3 + d1
        l2 = l1 + D
        e2 = l2 - d2
        if not (d1 >= 0 and d2 >= 0 and e2 - 6 >= 2 and e2 - 6 != 3 and e2 > l1):
            raise ArithmeticError('Invalid L1155 test parameters')
        xi = r * 2 ** (l1 - 1) % q
        if xi != pow(2, l2 - 1, q):
            raise ArithmeticError('L1155 frequency did not reduce to its dyadic power')
        row = transfer.coherence(n, xi)
        row.update(family='L1155', D=D, d1=d1, d2=d2, l1=l1, l2=l2, e2=e2)
        selected.append(row)
    checker.check(
        'selected head/tail compositions',
        all(row['composition_max_error'] < 2e-13 for row in selected),
    )

    leading = [
        passage.leading_character(m)
        for m in ((1, 2, 3, 4) if args.quick else (1, 2, 3, 4, 6, 8, 10))
    ]
    checker.check(
        'central-height word domains and record means',
        all(
            row['words_at_height_2m'] == math.comb(2 * row['m'] - 1, row['m'] - 1)
            and abs(row['full_average_record_gap'] - math.log(4 / 3)) < 5e-13
            for row in leading
        ),
    )

    x = 100_000 if args.quick else 1_000_000
    distributions = head_phase.laws(6, 0.0)
    pushforward = [
        row
        for m in (1, 2, 3)
        for row in passage.finite_pushforward(m, distributions, x=x)
    ]
    isolation = passage_lines.isolation_test(x=x)
    line_tests = [
        passage_lines.test(size, 6, m)
        for size in ((100_000,) if args.quick else (100_000, 1_000_000))
        for m in (1, 2, 3)
    ]
    checker.check(
        'integer endpoint pushforwards and branch isolation are finite',
        all(
            row['Z'] > 0
            and row['input_l1'] > 0
            and np.isfinite(row['full_endpoint_norm_ratio'])
            for row in pushforward
        )
        and isolation['max_weight_error'] <= isolation['simple_error_bound'],
    )
    output = {
        'scope': 'finite exact identities and exploratory floating diagnostics',
        'quick': args.quick,
        'exact_transfer': exact,
        'exact_cyclic_words': cyclic_count,
        'head_census': census,
        'selected_coherence': selected,
        'leading_character': leading,
        'pushforward': pushforward,
        'line_tests': line_tests,
        'isolation': isolation,
    }
    destination = Path(__file__).resolve().parent / 'output'
    destination.mkdir(exist_ok=True)
    (destination / 'diagnostics.json').write_text(json.dumps(output, indent=2) + '\n')
    print(f'Finite census: {count} instances; composition discrepancy {max_error:.3g}.')
    print('Output: evidence/output/diagnostics.json; no asymptotic rate certified.')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
