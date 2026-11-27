# evidence: full
"""Exact guard minima in both Gauss branches and cyclic bank controls."""

import importlib.util
import itertools
import json
import random
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

_spec = importlib.util.spec_from_file_location(
    'contact_exact',
    Path(__file__).resolve().parents[2]
    / 'L3453_contact_defect_image_update/evidence/util/exact.py',
)
ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ex)


def case(rows, S, T, E, d, real=False):
    a, b = 2**T, 3**d * (E + 3**S)
    # Include both boundary axes and an interior source-aligned stretch.
    f = F(b, 2 * a)
    kappa = 13 if real else 0

    def metric(v, w):
        return (
            a * a * v[0] * w[0]
            + b * b * v[1] * w[1]
            + kappa * kappa * (v[0] - f * v[1]) * (w[0] - f * w[1])
        )

    v, w = ex.gauss(rows, metric)
    branch = int(ex.bad(v, S, T, E, d))
    selected = (v, w)[branch]
    ex.check(
        not ex.bad(selected, S, T, E, d), 'selected row has no positive integer root'
    )
    if branch:
        C, D = a * w[0] + 3**d * E * w[1], 3 ** (S + d) * w[1]
        ex.check(not D or (C + D) * D > 0, 'second row has no real root at least one')
    for k, l in itertools.product(range(-6, 7), repeat=2):
        if k == l == 0:
            continue
        u = [k * v[j] + l * w[j] for j in range(2)]
        if not ex.bad(u, S, T, E, d):
            ex.check(
                metric(u, u) >= metric(selected, selected),
                'finite exact usable-minimum comparison',
            )
    return branch, selected


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    ex.CHECKER = checker
    rng = random.Random(117)
    tests = 0
    while tests < 200:
        rows = [[rng.randrange(-15, 16), rng.randrange(-15, 16)] for _ in range(2)]
        if not ex.determinant(*rows):
            continue
        S, T, E, d = (
            rng.randrange(4),
            rng.randrange(5),
            rng.randrange(10),
            rng.randrange(1, 4),
        )
        case(rows, S, T, E, d, real=bool(tests % 2))
        tests += 1
    for M in (1, 2, 7, 31):
        for H in (12, 24, 48):
            branch, selected = case([[2**H, 0], [-243 * M, 1]], 0, 0, 0, 5)
            if 243 * M < 2 ** (H // 2):
                ex.check(branch == 1, 'rational bank forces the second branch')
            ex.check(
                M * (abs(selected[0]) + 243 * abs(selected[1])) >= 2**H,
                'positive bank control has no escaping gain',
            )
    # At their actual banks these elementary cycle forms are unusable.
    for A, B, b in ((3, -1, 3), (9, 1, -9), (175, -7, 25)):
        ex.check(A + b * B == 0, 'actual constant-bank cycle vanishes')
    # Boundary L=2D and zero projected bank functional are explicit controls.
    R = [a - b for a, b in zip(ex.conv([1, 1], [0, 1]), ex.conv([0, 1], [1, 0]))]
    ex.check(
        R == [0, 0, 1] and 5 * 2 - 3 * 2 == 4, 'contact 2D can have rank-two evaluation'
    )
    ex.check(ex.dot([1, -2], [16, 8]) == 0, 'cycle bank functional can project to zero')
    ctl = json.loads(
        (Path(__file__).parent / 'assets/rational_digit_control.json').read_text()
    )
    c = ex.digits(200, 256, 6561, 2187)
    ex.full_check(ctl['rows'], c, 32, 58)
    vals = [ex.evaluate(row, 32, 256, 6561) for row in ctl['rows']]
    mod = 2**512
    f = sum(z * pow(256, j, mod) * pow(6561, -j, mod) for j, z in enumerate(c)) % mod
    ex.check((f + 2187) % mod == 0, 'rational digit control at its correct point')
    errors = [ex.v2((A - f * B) % mod) for A, B in vals]
    ex.check(
        min(z for z in errors if z is not None) == 464, 'control exact common precision'
    )
    short = [(A, B) for A, B in vals if abs(A) + 2187 * abs(B) < 2**464]
    ex.check(
        len(short) == 7 and all(A + 2187 * B == 0 for A, B in short),
        'all genuinely short control rows vanish at the actual bank',
    )
    ex.check(
        abs(vals[-1][0]) + 2187 * abs(vals[-1][1]) == 2**464,
        'remaining control row has zero paid margin',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
