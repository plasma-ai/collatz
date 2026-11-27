import sys
from pathlib import Path

AREA = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(AREA / 'L3469_pd_reciprocal_mass/evidence/util'))

from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""Finite actual-trajectory test of charging a shallow valley to pd endpoints.

The designated deep runs are pd in the specified formal H1 extension.
No finite integer realizer is claimed to have that infinite extension.
"""
import json
from fractions import Fraction as F
from pathlib import Path
from exit_count import affine

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)


def run(bits, n):
    values = []
    for bit in bits:
        ck(n % 2 == bit, 'n % 2 == bit')
        values.append(n)
        n = (3 * n + 1) // 2 if bit else n // 2
    return (values, n)


def main():
    out = []
    for d in [20, 40, 80, 160, 320, 640]:
        g = 3 * d // 5
        h = d // 4
        bits = (1,) * d + (0,) * g + (1, 1, 0) * h + (1,) * d + (0,)
        mult, const = affine(bits)
        modulus = 2 ** len(bits)
        n = -const * pow(mult, -1, modulus) % modulus
        n += modulus**2
        xs, last = run(bits, n)
        valley = xs[d + g]
        right = xs[d + g + 3 * h]
        ratio = F(1, valley) / (F(1, n) + F(1, right))
        down = F(3, 2) ** d / 2**g
        recover = F(9, 8) ** h
        ideal = 1 / (down + 1 / recover)
        ck(down < 1 and down * recover > 1, 'down < 1 and down * recover > 1')
        ck(abs(ratio / ideal - 1) < F(1, 2**d), 'abs(ratio / ideal - 1) < F(1, 2 ** d)')
        Q = 3 * d - 2 * (g + 3 * h)
        ck(Q == 3 * d // 10, 'Q == 3 * d // 10')
        for k in range(h):
            ck(6 - 2 * (g + 3 * k) < Q, '6 - 2 * (g + 3 * k) < Q')
        ck(2 * valley < n + right, '2 * valley < n + right')
        out.append(
            dict(
                depth=d,
                gap=g + 3 * h,
                clearance=Q,
                left=n,
                valley=valley,
                right=right,
                exact_charge_ratio=[ratio.numerator, ratio.denominator],
                homogeneous_ratio=[ideal.numerator, ideal.denominator],
            )
        )
        print(
            'D',
            d,
            'Q',
            Q,
            'valley/endpoint reciprocal charge',
            float(ratio),
            flush=True,
        )
    (HERE / 'gap_transfer.json').write_text(json.dumps(out, indent=1) + '\n')
