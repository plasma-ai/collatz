"""Exact area-family formulas and full-source bounds, without asymptotic fitting.

Default orders are 6,10,20,40,80; --quick uses 6,10,20. The proof, not
this finite grid, establishes H1 and the all-order quadratic area law.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction as F
from pathlib import Path

from tools import evidence_parser

SPEC = importlib.util.spec_from_file_location(
    'source_area_evidence',
    Path(__file__).resolve().parents[2]
    / 'L3350_root_pinned_quotient/evidence/util/core.py',
)
c = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c)


def family(n, g, count):
    word = [1] * n + [0, 1] + [0] * g
    d = n
    anchors = []
    while len(word) < count:
        anchors.append((len(word), d))
        word += [1] * d + [0]
        d = (3 * d + 1) // 2
    for (t, d), (tn, dn) in zip(anchors, anchors[1:]):
        c.check(
            3 * dn - 2 * tn - (3 * d - 2 * t) == 3 * dn - 5 * d - 2 < 0,
            'formal run-start potential decreases',
        )
        c.check(3 * dn - 2 > 0, 'positive future-depth clearance')
    return word


def main():
    args = evidence_parser(__doc__).parse_args()
    for n in (6, 10, 20) if args.quick else (6, 10, 20, 40, 80):
        g = (3**n).bit_length() - 1 - n - 2
        c.check(
            g >= 1 and 2 ** (g + n + 2) <= 3**n < 2 ** (g + n + 3),
            'logarithmic gap chosen by exact integer comparison',
        )
        b = 2 * (2**g - 1)
        word = family(n, g, 10 * n + 1000)
        f, _ = c.word_source(word, 4 * n)
        c.check(f[n] == 1 and f[n + 1] == b, 'two exact source deposits')
        c.check(
            all(f[k] == 0 for k in range(2 * n + 1) if k not in (n, n + 1)),
            'no discarded deposit at the selected cut',
        )
        c.check(abs(c.hankel(f, n)) == 1, 'entire source Hankel determinant is a unit')
        u, v = [(-b) ** j for j in range(n)] + [0], [0] * n + [1]
        for a in (3, 5):
            for eta in (1, -1):
                source = [eta * x for x in f]
                pu, pv = (
                    c.convolution(u, source, 2 * n),
                    c.convolution(v, source, 2 * n),
                )
                c.check(
                    all(x == 0 for x in pu[n + 1 :] + pv[n + 1 :]),
                    'entire kernel basis has the required contact',
                )
                c.check(
                    pu[: n + 1] == [0] * n + [eta] and pv[: n + 1] == [0] * (n + 1),
                    'exact constant polynomials',
                )
                wu, wv = c.image(u, pu[: n + 1], n, a), c.image(v, pv[: n + 1], n, a)
                determinant = wu[0] * wv[1] - wu[1] * wv[0]
                c.check(
                    determinant == -eta * 4**n,
                    'complete odd image index is already saturated',
                )
                c.check(c.dot(u, v, n, a) == 0, 'coefficient basis is orthogonal')
                area2 = c.norm2(u, n, a) * c.norm2(v, n, a)
                formula = (2 * a) ** (2 * n) * sum(
                    F(2 * b, a) ** (2 * j) for j in range(n)
                )
                c.check(
                    area2 == formula,
                    'exact metric area formula for both multiplier controls',
                )
        q = F(2, 3)
        upper = (
            q**n + b * q ** (n + 1) + 2 ** (g + 1) * q ** (2 * n + 1) / (1 - 2 * q**n)
        )
        c.check(upper < 1, 'geometric bound pays the entire infinite source')
        c.check(
            sum(F(x) * q**k for k, x in enumerate(f)) <= upper,
            'finite full-source prefix respects infinite upper bound',
        )
        c.check(
            2 ** (g + 1) * q**n <= F(1, 2), 'uniform positive source bound ingredient'
        )
        c.check(
            word[:n] == [1] * n, 'integer-bank obstruction retains initial odd depth'
        )
    return c.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
