"""Replay exact price-repair witnesses for the fixed Thue depth tape.

Domain: the cyclotomic, branch, simultaneous, transport, width, content,
weighted and backward-local cases listed on the owning evidence page.
Arithmetic: exact integers, fractions, polynomial and matrix operations.
Run from the repository root with uv run --no-sync python and this path.
Expected runtime: several minutes, memory below 4 GiB. No quick mode.
--select isolates one declared group; the default runs the entire domain.
Finite failures of returned forms do not refute a cofinal supplier.
"""

from __future__ import annotations

import json
from contextlib import redirect_stdout
from io import StringIO

from util import (
    branch,
    cyclotomic,
    local_content,
    past,
    pencil_kernel,
    simultaneous,
    transport,
    weighted,
    width,
)
from util.checks import CHECKER, require

from tools import evidence_parser


def capture(function, *args):
    """Collect exact reconstructed records, without loading cached output."""
    buffer = StringIO()
    with redirect_stdout(buffer):
        function(*args)
    return [json.loads(line) for line in buffer.getvalue().splitlines()]


def check_cyclotomic():
    """Check full-pencil factors, specialized prices and fixed kernel limits."""
    rows = capture(cyclotomic.run)
    require('ten exact cyclotomic divisibilities retained', len(rows) == 15)
    for row in rows[:10]:
        require('regular representation has rank n-1', row['max_rank'] == row['n'] - 1)
    for row, degree, power, factors in zip(
        rows[10:12],
        (47, 165),
        (39, 147),
        (
            {'1': 3, '2': 1, '3': 1, '6': 1},
            {'1': 7, '2': 1, '3': 1, '4': 1, '6': 1, '12': 1},
        ),
    ):
        require(
            'complete polynomial content',
            (row['deg'], row['qval'], row['rest'], row['mult'])
            == (degree, power, 0, factors),
        )
    require(
        'primitive specialized determinant prices',
        [(r['V'], r['H']) for r in rows[12:]]
        == [(604, 693), (2856, 3705), (16448, 23225)],
    )
    for n in (5, 9, 17, 33, 65, 129):
        require(
            'no constant common left kernel',
            capture(pencil_kernel.run, n)[0]['nullity'] == 0,
        )
    for n in (5, 9, 17, 33):
        row = capture(pencil_kernel.pencil_kernel, n, 4)[0]
        require(
            'bounded polynomial left-kernel test',
            row.get('degree') == 2 if n == 5 else row['nullity'] == 0,
        )


def check_branch():
    """Check the binary identities and primitive terminal truncations."""
    rows = capture(branch.run)
    require(
        'six terminal prices',
        [r['margin'] for r in rows[:6]] == [-1, -8, -24, -89, -327, -1257],
    )
    require('parity decomposition domain', rows[-1]['cases'] == 50)


def check_simultaneous():
    """Check the stated canonical simultaneous rows, without optimality."""
    expected = {
        3: (-18, -84, -239, -501, -1543, -3395),
        6: (-32, -184, -437, -880, -2225, -4807),
    }
    for index, k in enumerate((1, 2, 3, 4, 6, 8)):
        for ratio in (1, 3, 6):
            row = capture(simultaneous.run, k, ratio * k)[0]
            require(
                'unpaid simultaneous rows', all(r['margin'] < 0 for r in row['rows'])
            )
            if ratio != 1:
                require(
                    'nondegenerate simultaneous rows have the same sign',
                    all(r['positive'] for r in row['rows']),
                )
            else:
                require(
                    'degenerate monomial rows lose all contact after division',
                    all(r['V'] == 0 and r['H'] == 8 for r in row['rows']),
                )
            expected_margin = -8 if ratio == 1 else expected[ratio][index]
            require(
                'canonical simultaneous price',
                max(r['margin'] for r in row['rows']) == expected_margin,
            )


def check_transport():
    """Check the unique minimizing Hasse term in every transport witness."""
    expected = (
        (25, 145, 57, 107, 2),
        (47, 520, 148, 494, 3),
        (47, 3504, 336, 3413, 7),
        (103, 3680, 522, 4349, 5),
    )
    for (period, n), result in zip(((2, 3), (4, 4), (4, 8), (8, 6)), expected):
        row = capture(transport.run, period, n, period)[0]
        require(
            'complete transport witness',
            tuple(
                row[key]
                for key in ('E', 'Vperiodic', 'Vtrue', 'H', 'unique_winning_jet')
            )
            == result,
        )
        if (period, n) == (2, 3):
            require(
                'first higher-jet counterexample',
                row['hasse_orders'] == [145, 61, 7, 0],
            )
        if (period, n) == (4, 8):
            require(
                'seventh-jet counterexample',
                row['hasse_orders'] == [3504, 2422, 1580, 955, 520, 238, 76, 7, 0],
            )


def check_width():
    """Check four-state assignments, small minor ideals and prefix divisors."""
    rows = capture(width.assignments)
    require('assignment domain complete', rows[0]['cases'] == 276)
    for args, expected in zip(((4, 4, 1), (16, 6, 1), (16, 8, 2)), (32, 114, 144)):
        row = capture(width.divisor, *args)[0]
        require('full-prefix guaranteed divisor', row['G'] == expected)


def check_content():
    """Recompute complete coordinate-ideal valuations by local Smith."""
    for args in ((4, 4, 1), (16, 6, 1), (16, 8, 2)):
        capture(local_content.run, *args)
    expected = {
        8: (2445, 543, 528),
        12: (2466, 802, 768),
        16: (2493, 1053, 992),
        24: (2570, 1530, 1392),
        32: (2681, 1979, 1728),
    }
    for h in (8, 12, 16, 24, 32):
        widths = (1,) if h == 32 else sorted({1, h // 8, h // 4, h // 2, h - 1})
        for r in widths:
            row = capture(local_content.run, 64, h, r)[0]
            require(
                'complete coordinate content',
                (row['vu'], row['vv'], row['G']) == expected[h],
            )


def check_weighted():
    """Check actual weighted returned forms and all of their contact equations."""
    domain = ((16, 8, 2), (16, 16, 4), (64, 16, 4), (64, 24, 6))
    expected = ((322, 326), (536, 559), (3189, 3810), (3768, 4234))
    count = 0
    for args, price in zip(domain, expected):
        row = capture(weighted.run, *args)[0]
        require(
            'same-sign unpaid weighted rows',
            all(r['positive'] and r['margin'] < 0 for r in row['rows']),
        )
        best = max(row['rows'], key=lambda r: r['margin'])
        require('weighted returned price', (best['W'], best['H']) == price)
        count += len(row['rows'])
    require('weighted row domain', count == 40)


def check_past():
    """Refute the simple ternary formula using the bounded backward block."""
    expected = {
        (4, 4): (72, 35, 2),
        (16, 8): (400, 159, 82),
        (16, 16): (576, 285, 6),
        (64, 32): (4672, 1979, 714),
        (64, 64): (6912, 3446, 20),
    }
    for args, result in expected.items():
        row = capture(past.run, *args)[0]
        require(
            'backward block attains universal index', row['vdet'] == row['expected_det']
        )
        require(
            'full common ternary content',
            (row['vdet'], row['common'], row['primitive']) == result,
        )
        # The backward block contains 3^(K*q)*(3^S,E) times a 3-adic unit.
        # Its slope ideal has order at least S. The vertical ideal therefore
        # contains 3^(K*q), which absorbs the remaining forward intercept.
        from util.prefix import prefix

        S, _, _, d = prefix(args[0])
        require('backward image contains the needed vertical ideal', row['vu'] >= S)
        require(
            'raw index has the stated backward factor',
            row['vdet'] == S + (d - 1) * args[1],
        )
    require(
        'guessed primitive exponent refuted at 64', expected[(64, 64)][2] != 2 * 8 - 2
    )


GROUPS = {
    name: globals()['check_' + name]
    for name in (
        'cyclotomic',
        'branch',
        'simultaneous',
        'transport',
        'width',
        'content',
        'weighted',
        'past',
    )
}


def main():
    """Run every requested declared group and report an honest finite result."""
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        '--select', choices=tuple(GROUPS), help='run just this declared group'
    )
    args = parser.parse_args()
    for name, function in GROUPS.items():
        if args.select is None or args.select == name:
            print('Checking ' + name, flush=True)
            function()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
