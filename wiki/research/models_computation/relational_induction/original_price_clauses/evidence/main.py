"""Original-price clauses: native escapes, fixed core and exact failure witnesses.

Uses only Python integers/Fraction and tools.Checker; writes no files.
Default runs every declared check (normally a few minutes). --quick keeps
all theorem-critical constants and witnesses, reducing only small-price
forward comparisons. Finite checks do not prove universal coverage.
"""

from __future__ import annotations

import json

from util.centers import bank_checks, copy_checks
from util.common import (
    CHECK,
    PBAD,
    B,
    V,
    affine,
    crt_native,
    follow,
    head_orbit,
    require,
    step,
)
from util.escape import (
    CORE,
    controls,
    core_family,
    escape,
    finite_bank_shadow,
    terminal_family,
)
from util.incoming import incoming_checks
from util.ladder import ladder_checks
from util.suppliers import peak, recursive_supplier, validate
from util.transport import freedom_checks, transport_failures

from tools import evidence_parser


def three_run_checks(limit):
    comparisons = 0
    for price in range(2, limit + 1):
        expect = set()
        for m in range(1, price, 2):
            x, previous, runs = m, 'E', 0
            while True:
                bit = 'O' if x & 1 else 'E'
                if bit == 'O' and previous == 'E':
                    runs += 1
                if runs > 3:
                    break
                x = step(x)
                if x >= price:
                    expect.add(x)
                previous = bit
        maximum = price - 1
        for _ in range(3):
            maximum = max(maximum, peak(max(price, maximum // 2 + 1)))
        require(max(expect, default=0) <= maximum, 'three-run forward height bound')
        for x in range(price, maximum + 1):
            got, _ = recursive_supplier(x, price, 3)
            require(
                bool(got) == (x in expect),
                'complete forward/reverse three-run comparison',
            )
            comparisons += 1
    return dict(price_limit=limit, comparisons=comparisons)


def bounded_counterexample():
    W = 'OOE' + V * 37 + B * 7 + PBAD
    n = crt_native(W + 'OOOEO' + 'OEO' * 10 + 'E')
    k = follow(n, W)
    u = (9 * (k + 1) // 8 - 1) // 4
    x = 9 * u + 2
    require(follow(k, 'OOOEO') == x, 'exact source-conditioned mixed endpoint')
    got, stats = recursive_supplier(x, n, 3)
    require(got is None, 'no original-paid supplier with at most three odd runs')
    require(n.bit_length() == 859, 'exact least native witness size')
    b = n.bit_length() - 1
    current = n
    for _ in range(b):
        current = step(current)
        require(current >= n, 'hard original bounded-supplier witness')
    require(len(head_orbit(n - 2**b)) - 1 == 4886, 'entire original head certificate')
    word = 'OOE' * 8 + CORE
    A, C, D = affine(word)
    numerator = D * (2 * k + 1) - C
    require(numerator % A == 0, 'unrestricted incoming repair is integral')
    m = numerator // A
    full = word + 'OOOOEE'
    require(
        0 < m < n and follow(m, full) == x,
        'longer incoming language repairs the same original',
    )
    odd_runs = sum(
        bit == 'O' and (j == 0 or full[j - 1] == 'E') for j, bit in enumerate(full)
    )
    return dict(
        n=str(n),
        source_endpoint=str(x),
        paid_helper=str(m),
        word=full,
        helper_odd_runs=odd_runs,
        complete_search=stats,
    )


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--section',
        choices=(
            'all',
            'escape',
            'terminal',
            'core',
            'transport',
            'suppliers',
            'center_copy',
            'center_bank',
            'ladder',
            'incoming',
        ),
        default='all',
    )
    args = parser.parse_args()
    out = {'section': args.section, 'quick': args.quick}
    if args.section in ('all', 'center_copy'):
        out['center_copy'] = copy_checks()
    if args.section in ('all', 'center_bank'):
        out['center_bank'] = bank_checks()
    if args.section in ('all', 'ladder'):
        out['ladder'] = ladder_checks()
    if args.section in ('all', 'incoming'):
        out['incoming'] = incoming_checks()
    if args.section in ('all', 'escape'):
        cases = [
            (37, 1, 2, 0),
            (38, 1, 2, 0),
            (80, 1, 2, 0),
            (80, 1, 2, 11),
            (150, 2, 5, 30),
            (38, 2, 10, 20),
            (37, 4, 2, 8),
            (80, 1, 2, 64),
            (80, 1, 2, 128),
        ]
        out['escapes'] = [escape(*case) for case in cases]
        require(
            not out['escapes'][2]['paid'],
            'omitting original price has an actual counterexample',
        )
        require(
            all(row['paid'] for j, row in enumerate(out['escapes']) if j != 2),
            'declared paid examples',
        )
        out['controls'] = controls()
    if args.section in ('all', 'core'):
        out['core'] = core_family()
    if args.section in ('all', 'terminal'):
        out['terminal'] = terminal_family()
        out['finite_bank'] = finite_bank_shadow()
    if args.section in ('all', 'transport'):
        out['finite_word_lifts'] = freedom_checks()
        out['transport_counterexamples'] = transport_failures()
    if args.section in ('all', 'suppliers'):
        out['two_run_calibration'] = validate(20 if args.quick else 40)
        out['three_run_calibration'] = three_run_checks(15 if args.quick else 30)
        out['bounded_incoming_counterexample'] = bounded_counterexample()
    print(json.dumps(out, indent=2))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
