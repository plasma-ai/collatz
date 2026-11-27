# evidence: full
"""Fixed contact release retains odd seven; a paid positive pair succeeds."""

import importlib.util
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


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    ex.CHECKER = checker
    for k in (2, 3, 5, 8):
        D = 4 * k
        c = [0] * (16 * k + 30)
        for j in range(len(c)):
            e = k * (j + j // 3)
            if e >= len(c):
                break
            c[e] = 2**j
        for released in sorted(set((0, 1, k - 1, k))):
            L = 8 * k - released
            K = ex.kernel(c, D, L)
            ex.full_check(K, c, D, L)
            idx = ex.index(ex.image(K, D))
            ex.check(idx > 0, 'full rational image rank two')
            if released < k:
                ex.check(idx % 7 == 0, 'fixed release retains odd seven')
            else:
                ex.check(
                    ex.oddpart(idx) == 1, 'tested release k removes the odd factor'
                )
        P, Q = [0] * (D + 1), [0] * (D + 1)
        for j, z in ((0, 1), (k, 2), (2 * k, 4)):
            P[j] = z
        Q[0], Q[D] = 1, -8
        ex.pair_check(P + Q, c, D, 8 * k)
        A, B = ex.evaluate(P + Q, D)
        ex.check(
            0 < A < 3 * 3**D and 0 < B < 3**D,
            'positive evaluated guard and full size bound',
        )
        ex.check(
            F(2 ** (8 * k + 6), A + 27 * B) > F(64, 30) * F(256, 81) ** k,
            'exact paid exponential lower bound',
        )
        # Change the next gap: the first two complete blocks still determine
        # the claimed precision lower bound. This is not an infinite realizer.
        depths = [3, k, k, 2 * k, k, k, 2 * k, 3 * k]
        gaps = [1] * 6 + [3]
        source = ex.prefix_series(depths, gaps, 11 * k - 1)
        cp = ex.conv(Q, source)
        err = [z - (P[j] if j <= D else 0) for j, z in enumerate(cp)]
        ex.check(
            all(j + ex.v2(z) >= 8 * k + 6 for j, z in enumerate(err) if z),
            'precision survives a changed next reset toll',
        )
        bank = ex.realize(depths, gaps)
        ex.check(
            ex.v2(A + 27 * bank['M'] * B) >= 8 * k + 6,
            'paid pair evaluated at its actual positive finite bank',
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
