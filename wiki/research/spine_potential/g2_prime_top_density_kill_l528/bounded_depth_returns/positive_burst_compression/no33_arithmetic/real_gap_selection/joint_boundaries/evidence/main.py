"""Exact evidence for joint profile boundaries and original-image selection.

Default coverage: sharp edge constructions through order 16; both boundary
charts on every local word through order 4; formal lifts through order 10;
all 5460 narrow-rectangle words through order 6; finite mod-two quadratic-cutoff
screens at orders 4 and 5; 42 two-row constant-block
constructions, including two fixed infinite words through order 32; eight
whole-body rank-one certificates through order 24; four exact small-slack
counterexamples and their repairs; full-prefix native-three/five prices at
orders 10 and 12; nine field-first selections and a paid specialization mask;
the unchanged dimension-60/66 fixture, expensive lifts and positive cycles;
26 primitive circuits and twelve exact cancellation families at TM orders 4-7.
All guards survive python -O. No files are written. Only python-flint and the
repository tools are needed. A full run takes a few minutes, single threaded,
under a 4 GiB ceiling. Finite evidence does not prove the uniform supplier.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly as Poly

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent
sys.path.insert(0, str(BASE / 'coefficient_profiles/evidence/util'))
sys.path.insert(0, str(HERE / 'util'))

from bottom import bottom, formal
from circuits import check as circuit_check
from coefficients import rk2, system
from constant_blocks import check as constant_check
from core import (
    ONE,
    ZERO,
    evaluate,
    full_pair,
    integer_T,
    phi_bits,
    poly_kernel_ok,
    require,
    words,
)
from edges import repair
from eliminate import eliminate
from field_selection import run as field_selection
from mask import run as mask_control
from narrow import check as narrow_check
from pair_witnesses import run as pair_witnesses, structured_repairs
from point import depth, price, recover
from periodic import original_columns
from prices import run as native_prices
from top import top
from traps import run as trap_certificates

ctx.threads = 1


def edge_rows():
    for n in (2, 3, 4, 6, 8, 10, 12, 16):
        for side in ('left', 'right'):
            result = repair(n, side)
            require(result['min_strict_surplus'] > 0, 'Paid exact edge repair')
    # The sparse fixed word has exactly one left-edge bit at each power of two.
    for n in (4, 8, 16, 32, 64):
        positions = {6 * 2**j + 1 for j in range(10)}
        require(
            positions.intersection(range(6 * n + 1, 9 * n)) == {6 * n + 1},
            'One unchanged sparse word realizes the edge obstruction',
        )


def quadratic_screen():
    for n in (4, 5):
        cutoff = n * (n - 1) // 2
        for mask in range(1 << (3 * n - 1)):
            bits = [0] * (9 * n + 2)
            bits[6 * n + 1 : 9 * n] = [(mask >> i) & 1 for i in range(3 * n - 1)]
            ph = phi_bits(n, bits)
            dims = []
            for t in (cutoff - 1, cutoff):
                coords, equations = system(n, ph, t)
                dims.append(len(coords) - rk2(equations.values()))
            require(
                dims[1] - dims[0] == n + 1,
                'Finite mod-two cutoff screen, not an integral lift',
            )


def boundary_charts():
    for n in (2, 3, 4):
        for mask in range(1 << (3 * n - 1)):
            bits = [0] * (9 * n + 2)
            bits[6 * n + 1 : 9 * n] = [(mask >> i) & 1 for i in range(3 * n - 1)]
            _, b, ev, fr, a0 = bottom(n, bits)
            inv = a0.inv()
            require(
                all(
                    x.denominator == 1 and abs(int(x)) <= 1
                    for row in inv.tolist()
                    for x in row
                ),
                'Integral bottom inverse with entries zero or signed one',
            )
            for f in fr:
                v = [
                    -sum(inv[j, i] * int(b[i][f] == 0) for i in range(n))
                    for j in range(n)
                ]
                require(
                    all(x.denominator == 1 and abs(int(x)) <= 2 for x in v),
                    'Small bottom jets',
                )
            top(n, bits)
    for n in (4, 6, 8, 10):
        for name in ('zero', 'tm', 'rand1', 'center'):
            bits = words(n, name, seed=1 if name == 'rand1' else 0)
            _, _, residual = formal(n, bits, n * n)
            if name == 'tm' and n == 10:
                require(
                    residual == [101] * 11,
                    'Formal truncation is not an exact polynomial lift',
                )
    info, _ = eliminate(4, words(4, 'tm'), 1)
    require(
        info['residual_rows'] == 4 and info['free'] == 10 and info['maxentry'] == 97,
        'Unit-only elimination does not close the exact body',
    )
    for name, expected in (('tm', 31), ('center', 28)):
        info, rows = eliminate(6, words(6, name), 15)
        require(
            info['residual_rows'] == expected and rows,
            'Both charts leave nonunit closure equations',
        )


def narrow_rectangles():
    count = 0
    for n in range(1, 7):
        for mask in range(1 << (2 * n)):
            narrow_check(n, mask)
            count += 1
    require(count == 5460, 'Complete narrow-rectangle grid')
    require(
        narrow_check(1, 1) == ('10', 1),
        'The exceptional central transition is necessary at n=1',
    )

    bits = [0] * 11
    bits[7] = 1
    matrix = integer_T(1, phi_bits(1, bits), range(1, 2), 3)
    _, _, a, b = original_columns(1, 8, 2, bits)
    require(
        fmpz_mat(matrix).rank() == 1 and fmpz_mat(matrix + [a, b]).rank() == 2,
        'Exact rational rank-one exceptional original image',
    )


def constant_blocks():
    count = 0
    for n in (2, 3, 4, 6, 8, 12):
        for a in sorted({0, (n - 1) // 2, n - 1}):
            for bit in (0, 1):
                constant_check(n, a, bit)
                count += 1
    expected = {0: [357, 1254, 4679, 18048], 1: [371, 1279, 4723, 18132]}
    for i, n in enumerate((4, 8, 16, 32)):
        for bit in (0, 1):
            data = constant_check(n, 0, bit, True)
            require(
                data['prices'][0]['min_strict'] == expected[bit][i],
                'Full fixed-prefix native-three price',
            )
            count += 1
    require(count == 42, 'Complete constant-block grid')


def controls():
    for k in (8, 2**64):
        rows, _ = recover([[Poly([2 * k]), ONE, ZERO], [Poly([k]), ZERO, ONE]])
        for row in rows:
            x, y, z = (int(p[0]) for p in row)
            require(x == k * (2 * y + z), 'Retained expensive-lift equation')
            require(
                z % 2 == 0 or abs(x) >= k, 'Odd quotient direction remains expensive'
            )
    for n in (5, 6, 10, 16):
        bits = words(n, 'zero')
        ph = phi_bits(n, bits)
        a, b = 2 ** (24 * n + 7), 3 ** (16 * n + 5)
        rows = []
        for j in range(3):
            w = depth(n, j)
            row = [b * x - a * y for x, y in zip([ZERO] + w, w + [ZERO])]
            require(
                poly_kernel_ok(n, ph, row), 'Retained zero-pair coefficient equations'
            )
            require(
                full_pair(n, evaluate(row), bits) == (0, 0),
                'Paid partial point rank can have zero original image',
            )
            rows.append(row)
        require(
            fmpz_mat([evaluate(row) for row in rows]).rank() == 3,
            'Three independent point directions',
        )
        require(price(n, rows) > 0, 'Retained zero-pair family is paid')
    for prime, sign, seed in (
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
        (5, 1, 17),
    ):
        x, seen = seed, set()
        while x not in seen and len(seen) < 100:
            seen.add(x)
            x = x // 2 if x % 2 == 0 else (prime * x + sign) // 2
        require(
            x == seed and min(seen) > 0 and len(seen) < 100,
            'Retained positive signed-three/quinary cycle',
        )
    command = [sys.executable]
    if sys.flags.optimize:
        command.append('-O')
    command.append(str(BASE / 'ghost_recovery/evidence/main.py'))
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    require(
        result.returncode == 0,
        'All six proper-module equations and dimension 60/66: '
        + result.stdout
        + result.stderr,
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, check in (
        (
            'primitive circuit specialization and exact degree cancellation',
            circuit_check,
        ),
        ('sharp edge cutoffs and paid integral repairs', edge_rows),
        (
            'both exact boundary charts, formal bounds and nontermination',
            boundary_charts,
        ),
        (
            'narrow original rectangles and the exceptional transition',
            narrow_rectangles,
        ),
        ('two paid original directions on constant blocks', constant_blocks),
        ('whole-body rank-one dimension certificates', trap_certificates),
        ('larger-slack repairs of the structured rank-one words', structured_repairs),
        ('finite mod-two screen at the repaired quadratic cutoff', quadratic_screen),
        (
            'literal small-slack counterexamples and repaired full original pairs',
            pair_witnesses,
        ),
        ('fast exact coefficient kernels and native-three/five prices', native_prices),
        ('field-first selection, exact minors and jet deficiencies', field_selection),
        ('paid full field rank with point rank one', mask_control),
        (
            'proper-module, expensive-lift, zero-pair and positive-cycle controls',
            controls,
        ),
    ):
        try:
            check()
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, repr(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
