"""Exact carry-weight specialization defects and their tested repairs.

No input assets. Polynomial identities and finite positive-orbit controls
support the all-order block proof; no infinite height rate is inferred.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

import sympy as sp
from flint import fmpq, fmpq_mat
from util.lift import check_bivariate_lifts

from tools import Checker, evidence_parser

X, Q = sp.symbols('x q')
H = Q**3 + X * Q**4 + X**2 * Q**6 + X**3 * Q**9
P0 = 2 + Q - 2 * Q**2 - 4 * Q**3 + 4 * Q**4
B0 = 2 * Q**3 + 5 * Q**4
PR = 1 + Q - 2 * Q**3
BR = Q**3 + 3 * Q**4 + 2 * Q**5 + 2 * Q**6


def coefficients(poly: sp.Expr, length: int) -> list[sp.Expr]:
    """Retain every coefficient in the stated interval, including zeros."""
    data = sp.Poly(poly, Q)
    return [data.nth(i) for i in range(length)]


def source(scale: int, order: int, weight: int = 2, eta: int = 1) -> list[int]:
    """The complete fixed-chart prefix, not a restarted source."""
    result = [0] * order
    for j, k in enumerate(
        (1, 1 + 3 * scale, 1 + 4 * scale, 1 + 6 * scale, 1 + 9 * scale)
    ):
        if k < order:
            result[k] = eta * weight**j
    return result


def constraints(c: list[int], n: int, order: int) -> fmpq_mat:
    """P coefficients determine B, leaving precisely these middle rows."""
    return fmpq_mat([[c[k - i] for i in range(n + 1)] for k in range(n + 1, order)])


def kernel_images(c: list[int], n: int, order: int, a: int) -> tuple[int, int]:
    """Compute the whole rational kernel and its exact rational-point image."""
    rr, rank = constraints(c, n, order).rref()
    pivots = [next(j for j in range(n + 1) if rr[i, j]) for i in range(rank)]
    images = []
    for free in range(n + 1):
        if free in pivots:
            continue
        p = [fmpq(int(i == free)) for i in range(n + 1)]
        for i, pivot in enumerate(pivots):
            p[pivot] = -rr[i, free]
        b = [
            sum((p[i] * c[k - i] for i in range(k + 1)), fmpq(0)) for k in range(n + 1)
        ]
        images.append(
            [
                sum((p[i] * fmpq(2, a) ** i for i in range(n + 1)), fmpq(0)),
                sum((b[i] * fmpq(2, a) ** i for i in range(n + 1)), fmpq(0)),
            ]
        )
    return n + 1 - rank, fmpq_mat(images).rref()[1] if images else 0


def symbolic_checks(checker: Checker) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    """Check the transverse jet and every polynomial pair used in the proof."""
    c = coefficients(H, 10)
    t = sp.Matrix([[c[k - i] for i in range(5)] for k in range(5, 10)])
    v, w = sp.Matrix([2, 1, -2, -4, 4]), sp.Matrix([4, -4, -2, 1, 2])
    checker.check('simple exact determinant', sp.expand(t.det() + X**6 * (X - 2)) == 0)
    checker.check('right kernel', t.subs(X, 2) * v == sp.zeros(5, 1))
    checker.check('left kernel', w.T * t.subs(X, 2) == sp.zeros(1, 5))
    checker.check('first-jet obstruction', (w.T * t.diff(X).subs(X, 2) * v)[0] == -8)
    r = sp.Matrix([[X * c[k - i] for i in range(6)] for k in range(6, 10)])
    cc = coefficients(1 + X * H, 10)
    u = sp.Matrix([[cc[k - i] for i in range(6)] for k in range(5, 10)])
    checker.check(
        'regular four-row minor', sp.expand(r[:, :4].det() - X**11 * (X - 1)) == 0
    )
    checker.check('regular five-row block', (w.T * u.subs(X, 2)[:, 5])[0] == 14)
    checker.check(
        'specialized pair determinant', sp.expand(P0 * BR - PR * B0 - 8 * Q**10) == 0
    )
    p1 = (
        X
        + (X**2 + X - 1) * Q
        - X**3 * Q**3
        - X**2 * (X - 1) * Q**4
        + X**3 * (X - 1) * Q**5
    )
    b1 = X * Q**3 + (2 * X**2 + X - 1) * Q**4 + (X**3 + X**2 - X) * Q**5
    p2 = (X + 2) * Q + X * Q**2 - X**2 * Q**3 - 2 * X**2 * Q**4 + X**3 * Q**5
    b2 = (X + 2) * Q**4 + (X**2 + 3 * X) * Q**5
    checker.check(
        'generic pair determinant',
        sp.expand(p1 * b2 - p2 * b1 - X**4 * (X - 2) * Q**10) == 0,
    )
    for i, (p, b) in enumerate(((p1, b1), (p2, b2), (P0, B0), (PR, BR))):
        h = H if i < 2 else H.subs(X, 2)
        checker.check(
            f'pair {i}: order ten',
            all(sp.expand(v) == 0 for v in coefficients(p * h - b, 10)),
        )
    checker.check(
        'surviving specialized direction',
        sp.expand((p1 - p2).subs(X, 2) - P0) == 0
        and sp.expand((b1 - b2).subs(X, 2) - B0) == 0,
    )
    pa = X + 1 + X * Q - X**2 * Q**2 - X**2 * Q**3
    ba = (X + 1) * Q**3 + (X**2 + 2 * X) * Q**4
    pb = 1 + Q - X * Q**2 - X**2 * Q**4
    bb = Q**3 + (X + 1) * Q**4
    checker.check(
        'earlier-order repair determinant',
        sp.expand(pa * bb - pb * ba - X**3 * (X + 2) * Q**8) == 0,
    )
    for p, b in ((pa, ba), (pb, bb)):
        checker.check(
            'earlier-order repair equations',
            all(sp.expand(v) == 0 for v in coefficients(p * H - b, 8)),
        )
    return t, r, u


def check_blocks(checker: Checker, t: sp.Matrix, r: sp.Matrix, u: sp.Matrix) -> None:
    """Verify the direct-sum structure, including all off-block entries."""
    for scale in range(2, 9):
        n, order = 5 * scale + 1, 10 * scale + 1
        c = coefficients(Q + X * Q * H.subs(Q, Q**scale), order)
        whole = sp.Matrix(
            [[c[k - i] for i in range(n + 1)] for k in range(n + 1, order)]
        )
        squares = 0
        for residue in range(scale):
            rows = [k - n - 1 for k in range(n + 1, order) if k % scale == residue]
            cols = [i for i in range(n + 1) if i % scale == (residue - 1) % scale]
            block = whole.extract(rows, cols)
            expected = r if residue == 1 else u if residue == 2 % scale else X * t
            squares += int(expected == X * t)
            checker.check(f'L={scale},r={residue}: exact block', block == expected)
            checker.check(
                f'L={scale},r={residue}: off-block zero',
                all(
                    whole[i, j] == 0
                    for i in rows
                    for j in range(n + 1)
                    if j not in cols
                ),
            )
        checker.check(f'L={scale}: simple defect count', squares == scale - 2)
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            specialized = source(scale, order, eta=eta)
            checker.check(
                f'L={scale},a={a},eta={eta}: specialized dimension/image',
                kernel_images(specialized, n, order, a) == (scale + 1, 1),
            )
            checker.check(
                f'L={scale},a={a},eta={eta}: exact degree repair',
                kernel_images(specialized, 6 * scale, order, a) == (2 * scale + 1, 2),
            )
            checker.check(
                f'L={scale},a={a},eta={eta}: earlier-order repair',
                kernel_images(specialized, 4 * scale + 1, 8 * scale + 1, a)[1] == 2,
            )
        generic_sample = source(scale, order, weight=3)
        checker.check(
            f'L={scale}: generic rank attained at x=3',
            kernel_images(generic_sample, n, order, 3) == (3, 2),
        )


def odd_deposits(seed: int, count: int, a: int, eta: int) -> list[int]:
    """Run a single positive integer and extract its whole source prefix."""
    x, evens, previous, result = seed, 0, 0, []
    while len(result) < count:
        if x % 2 == 0:
            x //= 2
            evens += 1
        else:
            result.append(eta * (2**evens - 2**previous))
            previous = evens
            x = (a * x + eta) // 2
    return result


def v2(n: int) -> int:
    """The caller excludes zero."""
    return (abs(n) & -abs(n)).bit_length() - 1


def eval_cleared(poly: sp.Expr, degree: int, a: int) -> int:
    """Evaluate at 2/a after clearing the whole polynomial degree."""
    data = sp.Poly(poly, Q)
    return sum(int(data.nth(i)) * 2**i * a ** (degree - i) for i in range(degree + 1))


def check_integer_prefixes(checker: Checker) -> None:
    """Compare the symbolic forms with individual positive integer realizers."""
    checker.check(
        'seed 71 source', odd_deposits(71, 10, 3, 1) == [0, 0, 0, 1, 2, 0, 4, 0, 0, 8]
    )
    aa, bb = 8 * eval_cleared(P0, 4, 3), eval_cleared(B0, 4, 3)
    content = gcd(aa, bb)
    checker.check(
        'seed 71 complete primitive form', (aa // content, bb // content) == (7, 1)
    )
    checker.check('seed 71 exact value', (aa // content) * 9 + bb // content == 64)
    for scale in range(2, 9):
        order = 10 * scale + 1
        z = Q**scale
        p = P0.subs(Q, z)
        b = Q * (p + 2 * B0.subs(Q, z))
        pr = 7 * PR.subs(Q, z) - 2 * z**2 * p
        br = 7 * Q * (PR.subs(Q, z) + 2 * BR.subs(Q, z)) - 2 * z**2 * b
        checker.check(
            f'L={scale}: specialized basis determinant',
            sp.expand(p * br - pr * b - 112 * Q**order) == 0,
        )
        checker.check(
            f'L={scale}: exact degrees',
            (sp.degree(p, Q), sp.degree(b, Q), sp.degree(pr, Q), sp.degree(br, Q))
            == (4 * scale, 4 * scale + 1, 6 * scale, 5 * scale + 1),
        )
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            c = source(scale, order, eta=eta)
            modulus = 2 ** (order + 5)
            y = (
                -sum(
                    v * pow(2, j, modulus) * pow(a, -j, modulus)
                    for j, v in enumerate(c)
                )
                % modulus
            )
            y += (
                next(k for k in range(a - 2) if (y + k * modulus - eta) % (a - 2) == 0)
                * modulus
            )
            seed, bank = (y - eta) // (a - 2), y // 2
            tag = f'L={scale},a={a},eta={eta}'
            checker.check(
                f'{tag}: positive fixed chart',
                seed > 0 and bank % 2 == 1 and y == 2 * bank,
            )
            checker.check(
                f'{tag}: complete actual source', odd_deposits(seed, order, a, eta) == c
            )
            forms = []
            values = []
            for pp, bpart, degree in ((p, b, 4 * scale + 1), (pr, br, 6 * scale)):
                aa, bb = (
                    2 * eval_cleared(pp, degree, a),
                    eta * eval_cleared(bpart, degree, a),
                )
                content = gcd(aa, bb)
                value = aa * bank + bb
                checker.check(
                    f'{tag}: retained prefix divisibility', value % (2**order) == 0
                )
                checker.check(
                    f'{tag}: complete coefficient content',
                    content > 0 and gcd(aa // content, bb // content) == 1,
                )
                if value:
                    checker.check(
                        f'{tag}: exact primitive valuation',
                        v2(value // content) == v2(value) - v2(content),
                    )
                    checker.check(
                        f'{tag}: integer ceiling',
                        2 ** v2(value // content)
                        <= bank * (abs(aa // content) + abs(bb // content)),
                    )
                forms.append((aa, bb))
                values.append(value)
            checker.check(
                f'{tag}: cleared pair determinant',
                forms[0][0] * forms[1][1] - forms[1][0] * forms[0][1]
                == eta * 224 * 2**order,
            )
            checker.check(f'{tag}: pair avoids every exact root', any(values))
            if eta == 1:
                checker.check(
                    f'{tag}: single negative root', all(v > 0 for v in forms[0])
                )
        checker.check(
            f'L={scale}: positive root test range',
            Fraction(2, 3) ** scale <= Fraction(4, 9),
        )


def main() -> int:
    """Run the exact identities, controls, and finite lifting tests."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    t, r, u = symbolic_checks(checker)
    check_blocks(checker, t, r, u)
    check_integer_prefixes(checker)
    check_bivariate_lifts(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
