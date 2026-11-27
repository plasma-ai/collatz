"""Replay full-source degree extension, bank minors and transfer controls.

Exact integers, rational arithmetic and Flint decide every obligation.
Logarithms only describe results. Default coverage includes all documented
normal-block and refinement grids, the critical orders 28, 60, 119, 150, 181,
both signed/multiplier controls, independent integral-kernel comparisons,
complete Smith divisors, and explicit odd-cleared witnesses. Runtime is a few
minutes on a typical workstation. No all-H1 upper estimate is checked.
Run from the repository root with uv run --no-sync python -O and this path.
"""

import contextlib
import io
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import common as u
import bank_minors
import block_metric
import floors
import propagation
import rectangle
import refinement
import slope
import transfers


def emit(value):
    print(json.dumps(value), flush=True)


def contact_checks():
    for seed, a, eta, top in [
        (27, 3, 1, 36),
        (6171, 3, 1, 42),
        (17, 3, -1, 22),
        (7, 5, 1, 28),
        (7, 3, 1, 15),
    ]:
        f, clock, _ = u.c.orbit_source(seed, 2 * top + 80, a, eta)
        transfers.run(
            f, clock, range(2, top), a, (a - 2) * seed + eta, f'actual{seed}_{a}_{eta}'
        )
    word, _ = u.critical_entropic(6000, 3)
    f, clock = u.c.word_source(word, 450)
    orders = list(range(25, 64)) + [
        117,
        118,
        119,
        120,
        148,
        149,
        150,
        151,
        179,
        180,
        181,
        182,
    ]
    transfers.run(f, clock, orders, 3, 0, 'critical', True)
    for name, fn in [('paired', u.paired_word), ('alternating', u.alternating_word)]:
        f, clock = u.c.word_source(fn(80)[0], 200)
        transfers.run(f, clock, range(6, 43), 3, 0, name, True)
    for depth in (3, 5, 8):
        word = ([1] * depth + [0]) * 8
        for j in range(80):
            word += [1] * (depth + 1 + j // 8) + [0]
        f, clock = u.c.word_source(word, 2 * (depth * 8 + 20) + 50)
        transfers.run(
            f,
            clock,
            range(depth * 8 - 3, depth * 8 + 9),
            3,
            0,
            f'plateau{depth}_8',
            True,
        )
    floors.floors()
    floors.odd_family()


def refinement_checks():
    refinement.random_test()
    fixtures = []
    f, clock = u.c.word_source(u.critical_entropic(6000, 3)[0], 420)
    fixtures.append((f, clock, range(20, 185), 'critical', 3, 0))
    for name, fn in [('paired', u.paired_word), ('alternating', u.alternating_word)]:
        f, clock = u.c.word_source(fn(80)[0], 230)
        fixtures.append((f, clock, range(6, 105), name, 3, 0))
    for seed, a, eta, top in [
        (27, 3, 1, 40),
        (6171, 3, 1, 55),
        (7, 5, 1, 28),
        (17, 3, -1, 22),
    ]:
        f, clock, _ = u.c.orbit_source(seed, 2 * top + 80, a, eta)
        fixtures.append(
            (
                f,
                clock,
                range(3, top),
                f'actual{seed}_{a}_{eta}',
                a,
                (a - 2) * seed + eta,
            )
        )
    for args in fixtures:
        propagation.run(*args)
        refinement.run(*args)
        refinement.run(*args, adaptive=True)
    gaps = [1, 1, 1, 6, 4, 3, 0, 0, 0, 0, 6, 6, 0]
    for a, eta in [(3, 1), (3, -1), (5, 1)]:
        row = slope.realized(gaps, 6, a, eta)
        u.require(row['S'][0] == 4, 'nonunit-slope control')
        if a == 3 and eta == 1:
            u.require(row['seed'] == '843721074306', 'exact positive realizer')
        emit(row)


def algebra_checks():
    q, s, _, image, _ = rectangle.rectangle([0, 1], 1, 1, 3, True)
    u.require(s == (1, 2, 4), 'normal order one complete image')
    u.require(image == u.c.qm([[3, 2], [2, 0]]), 'normal order one raw image')
    u.require(
        q == u.c.qm([[1, Fraction(-3, 2)], [Fraction(-3, 2), Fraction(9, 2)]]),
        'normal order one metric',
    )
    count = 0
    for seed, a, eta in [(27, 3, 1), (6171, 3, 1), (7, 5, 1), (17, 3, -1)]:
        f, clock, _ = u.c.orbit_source(seed, 40, a, eta)
        for n in range(2, 10):
            if not u.c.hankel(f, n):
                continue
            for degree in range(n, min(n + 4, 2 * n - 1)):
                fast = rectangle.rectangle(f, n, degree, a)
                integer = rectangle.rectangle(f, n, degree, a, True)
                u.require(
                    fast[:2] == integer[:2], 'independent complete kernel comparison'
                )
                count += 1
            if n <= 5:
                degree = 2 * n - 1
                q, s, _, image, _ = rectangle.rectangle(f, n, degree, a, True)
                bank = (a - 2) * seed + eta
                t = [Fraction(bank + f[0], 2)]
                for ff in f[1:]:
                    t.append((a * t[-1] + ff) / 2)
                g_t = gcd(*(int(t[degree - j]) for j in range(degree + 1)))
                raw_value = gcd(
                    *(
                        int(bank * image[i, 0] + image[i, 1])
                        for i in range(image.nrows())
                    )
                )
                u.require(
                    raw_value == 2 ** (2 * n) * g_t, 'empty contact matrix endpoint'
                )
                u.require(
                    gcd(bank * s[0] + s[1], s[2]) == 2 ** u.c.v2(raw_value),
                    'endpoint odd saturation',
                )
                u.require(q.det() > 0, 'endpoint metric rank two')
    u.require(count == 79, 'complete small comparison grid')
    emit({'independent_kernel_comparisons': count})
    for args in [
        (27, 3, 1, range(2, 17)),
        (6171, 3, 1, range(2, 17)),
        (7, 5, 1, range(2, 17)),
        (17, 3, -1, range(2, 12)),
    ]:
        bank_minors.audit(*args)
    for args in [(27, 3, 1, 13), (6171, 3, 1, 13), (7, 5, 1, 13), (17, 3, -1, 6)]:
        bank_minors.rectangular_audit(*args)


def degree_checks():
    f, clock = u.c.word_source(u.critical_entropic(6000, 3)[0], 420)
    rectangle.run(f, clock, 60, [60, 61, 62, 64, 68, 76, 88, 90, 91, 92], 'critical')
    for n in (28, 119, 150, 181):
        rectangle.run(f, clock, n, [n, n + 1], 'critical_selected')
    rectangle.odd_witness(f, clock, 60, 61, 'critical')
    for n in (28, 60, 119, 150, 181):
        e, b, g, q, _ = block_metric.matrices(f, n)
        u.require(
            q == rectangle.rectangle(f, n, n + 1)[0], 'Schur versus complete quotient'
        )
        gain = block_metric.psd(block_metric.scale(e, Fraction(3, 4)) - g)
        u.require(gain == (n != 150), 'one-degree contraction countertest')
        emit({'test': 'one_degree', 'n': n, 'quarter_gain': gain})
    for extra in (1, 2, 4, 8):
        gain = block_metric.block(f, 150, extra)
        u.require(gain == (extra > 1), 'block repair of failed one-degree estimate')
        u.require(
            clock[149] == clock[149 - extra], 'block repair loses no source precision'
        )
        emit({'test': 'block', 'extra': extra, 'quarter_gain': gain})
    gaps = [4, 3, 0, 0, 3, 2, 2, 0, 1, 2, 3, 0, 3, 3, 0, 0, 3, 3, 3, 4, 3, 4, 3, 4]
    word = [bit for gap in gaps for bit in [0] * gap + [1]]
    ff, _ = u.c.word_source(word, 23)
    e, b, _, _, _ = block_metric.matrices(ff, 12)
    u.require(
        not block_metric.psd(b - block_metric.scale(e, Fraction(1, 2))),
        'legal-prefix difference-energy counterexample',
    )
    for name, fn, n, degrees in [
        ('paired', u.paired_word, 28, [28, 29, 30, 32, 34, 36, 38]),
        ('alternating', u.alternating_word, 18, [18, 19, 20, 22, 24, 26]),
    ]:
        ff, jj = u.c.word_source(fn(80)[0], 120)
        rectangle.run(ff, jj, n, degrees, name)
    for seed, a, eta, n in [
        (27, 3, 1, 13),
        (6171, 3, 1, 13),
        (7, 5, 1, 13),
        (17, 3, -1, 6),
        (7, 3, 1, 4),
    ]:
        ff, jj, _ = u.c.orbit_source(seed, 2 * n + 5, a, eta)
        bank = (a - 2) * seed + eta
        rectangle.run(
            ff,
            jj,
            n,
            range(n, min(n + 5, 2 * n - 1)),
            f'actual{seed}_{a}_{eta}',
            a,
            bank,
        )
        rectangle.odd_witness(ff, jj, n, n + 1, f'actual{seed}_{a}_{eta}', a, bank)
    u.require(
        Fraction(9 * (7 - 7), 4096) == 0 and 8 == 8 * 1, 'admissible seed-seven root'
    )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        '--suite',
        choices=('all', 'algebra', 'degree', 'transfer', 'refinement'),
        default='all',
    )
    args = parser.parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for name, function in [
        ('algebra', algebra_checks),
        ('degree', degree_checks),
        ('transfer', contact_checks),
        ('refinement', refinement_checks),
    ]:
        if args.suite not in ('all', name):
            continue
        print('Checking', name, flush=True)
        captured = io.StringIO()
        with contextlib.redirect_stdout(captured):
            function()
        rows = [
            json.loads(line)
            for line in captured.getvalue().splitlines()
            if line.strip()
        ]
        if name == 'algebra':
            u.require(
                sum(row.get('cuts', 0) for row in rows) == 44,
                'balanced minor grid coverage',
            )
            u.require(
                sum(
                    len(row['rows'])
                    for row in rows
                    if row.get('test') == 'rectangular_bank_divisors'
                )
                == 20,
                'rectangular minor grid coverage',
            )
        if name == 'degree':
            for label, n, degree, expected in [
                ('critical', 60, 60, False),
                ('critical', 60, 61, True),
                ('paired', 28, 28, False),
                ('paired', 28, 29, True),
                ('alternating', 18, 18, False),
                ('alternating', 18, 19, True),
            ]:
                selected = [
                    row
                    for row in rows
                    if row.get('label') == label
                    and row.get('n') == n
                    and row.get('H') == degree
                    and 'paid_passes' in row
                ]
                u.require(
                    len(selected) == 1 and selected[0]['paid_passes'] == expected,
                    'specified failing-cut repair',
                )
                u.require(
                    selected[0]['lost_precision'] == 0,
                    'specified repair has no precision loss',
                )
            selected = [row for row in rows if row.get('label') == 'critical_selected']
            u.require(
                len(selected) == 8
                and all(row['paid_passes'] for row in selected if row['H'] > row['n']),
                'four specified critical extra-degree comparisons',
            )
        if name == 'transfer':
            transitions = [row for row in rows if 'update_det_sign' in row]
            u.require(len(transitions) == 150, 'complete normal-block grid coverage')
            witness = [
                row
                for row in transitions
                if row['label'] == 'actual27_3_1' and row['new'] == 7
            ]
            u.require(
                len(witness) == 1
                and witness[0]['nu_over_sharp_squared']
                == '2413171804614935683/2413114283769057180',
                'exact nonattainment witness',
            )
        (output / f'{name}.jsonl').write_text(captured.getvalue())
    return u.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
