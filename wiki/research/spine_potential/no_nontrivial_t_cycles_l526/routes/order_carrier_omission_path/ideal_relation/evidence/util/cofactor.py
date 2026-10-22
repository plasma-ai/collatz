"""Exact cofactor identities and the complete-carrier vanishing control.

Integer/Fraction arithmetic constructs each literal orbit and synthetic
quotient independently. SymPy performs exact small resultants and polynomial
gcds; it computes no numerical roots and factors no large integer. The
largest gcd has degree 432. Universal conclusions use the owner's proofs.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from itertools import pairwise
from math import gcd

import sympy as sp

from tools import Checker

T = sp.Symbol('T')


def valuation(number: int) -> int:
    """The dyadic valuation of a nonzero integer."""
    number = abs(number)
    if not number:
        raise ValueError('A zero integer has no finite valuation.')
    return (number & -number).bit_length() - 1


def literal(word: tuple[int, ...], forcing: int = 1) -> dict:
    """Original numerator, all exact rational rows, and synthetic cofactor."""
    prefix = total = rho = 0
    prefixes = []
    for exponent in word:
        prefixes.append(prefix)
        rho = 3 * rho + 2**prefix
        prefix += exponent
        total += exponent
    delta = 2**total - 3 ** len(word)
    value = Fraction(forcing * rho, delta)
    a, q = value.numerator, value.denominator
    rows = []
    for exponent in word:
        rows.append(value)
        value = (3 * value + forcing) / 2**exponent
    f = [a] + [forcing * q * 2**e for e in prefixes]
    f[-1] -= a * 2**total
    b = [a]
    for coefficient in f[1:-1]:
        b.append(3 * b[-1] + coefficient)
    return {
        'K': len(word),
        'A': total,
        'rho': rho,
        'delta': delta,
        'g': gcd(delta, rho),
        'q': q,
        'a': a,
        'prefixes': prefixes,
        'rows': rows,
        'last': value,
        'f': f,
        'b': b,
        'remainder': f[-1] + 3 * b[-1],
    }


def newton_slopes(prefixes: list[int]) -> list[Fraction]:
    """Lower polygon of the exact points (j,E_j), with slope multiplicity."""
    hull: list[tuple[int, int]] = []
    for point in enumerate(prefixes):
        while len(hull) >= 2:
            left, middle = hull[-2:]
            old = Fraction(middle[1] - left[1], middle[0] - left[0])
            new = Fraction(point[1] - middle[1], point[0] - middle[0])
            if old < new:
                break
            hull.pop()
        hull.append(point)
    slopes = []
    for left, right in pairwise(hull):
        width = right[0] - left[0]
        slopes.extend([Fraction(right[1] - left[1], width)] * width)
    return slopes


def decorated_word(p: int, q: int) -> tuple[int, ...]:
    """Literal two-channel decoration, independently of the polynomial gcd."""
    d = 2 * p * q
    bits = [
        int((j % 2 == 0 and j // 2 % p == 0) or (j % 2 == 1 and (j - 1) // 2 % q == 0))
        for j in range(d)
    ]
    return tuple(e for j in range(d) for e in (2, 1, 2 + bits[(j + 1) % d] - bits[j]))


def check_cofactor_controls(checker: Checker) -> None:
    """All signs, original moduli, power-basis indices and small eliminations."""
    controls = [
        ('original-g5', (1, 1, 1, 2, 1, 4), 1, 5, 59),
        ('near-trivial-g1', (1,) + (2,) * 7, 1, 1, 26207),
        ('negative-plus', (1, 1, 1, 2, 1, 1, 4), 1, 139, 1),
        ('positive-minus', (1, 1, 1, 2, 1, 1, 4), -1, 139, 1),
        ('trivial', (2,), 1, 1, 1),
        ('trivial-repeated', (2,) * 5, 1, 781, 1),
    ]
    identities = indices = rotations = resultants = curvature = True
    annuli = discriminants = True
    for label, word, forcing, expected_g, expected_q in controls:
        data = literal(word, forcing)
        K, A, q, a = (data[key] for key in ('K', 'A', 'q', 'a'))
        b, prefixes, rows = (data[key] for key in ('b', 'prefixes', 'rows'))
        identities &= (
            (data['g'], q) == (expected_g, expected_q)
            and q == abs(data['delta']) // data['g']
            and data['last'] == rows[0]
            and data['remainder'] == 0
            and b == [q * 2**e * x for e, x in zip(prefixes, rows, strict=True)]
            and reduce(gcd, b) == 1
            and [valuation(coefficient) for coefficient in b] == prefixes
            and all(x.denominator == q and x.numerator % 2 for x in rows)
            and all(
                b[j + 1] - 3 * b[j] == forcing * q * 2 ** prefixes[j]
                for j in range(K - 1)
            )
            and 2**A * a - 3 * b[-1] == forcing * q * 2 ** prefixes[-1]
        )
        d = gcd(K, A)
        k, cell_a = K // d, A // d
        r = 0 if k == 1 else pow(cell_a, -1, k)
        s = (1 - r * cell_a) // k
        positions = {
            (cell_a * j % k, (-s * j - r * (cell_a * j // k)) % d) for j in range(K)
        }
        indices &= len(positions) == K and (
            2 * sum(cell_a * j // k for j in range(K)) == A * K - A - K + d
        )
        Q = sp.Poly.from_list(b, T)
        S = sp.Poly(T**K - 2**A, T)
        next_data = literal(word[1:] + word[:1], forcing)
        Q1 = sp.Poly.from_list(next_data['b'], T)
        rotations &= next_data['q'] == q and 2 ** word[0] * Q1 == T * Q - a * S
        if K >= 2:
            resultants &= 2 ** (word[0] * (K - 1)) * sp.resultant(Q, Q1) == (-1) ** (
                K - 1
            ) * a ** (K - 2) * sp.resultant(S, Q)
            curvature &= all(
                b[j] * b[j + 2] - b[j + 1] ** 2
                == forcing
                * q
                * 2 ** (2 * prefixes[j] + word[j])
                * (rows[j].numerator - rows[j + 1].numerator)
                for j in range(K - 2)
            )
        if a > 0 and forcing == 1 and K >= 2:
            cut = rows.index(min(rows))
            least = literal(word[cut:] + word[:cut])
            a, b = least['a'], least['b']
            n = K - 1
            R = Fraction(3 * a + q, a)
            annuli &= (
                least['q'] == q
                and all(3 * b[j] < b[j + 1] <= R * b[j] for j in range(n))
                and b[-1] <= a * R**n
            )
            if n >= 2:
                slopes = newton_slopes(least['prefixes'])
                lower = 2 * sum((n - 1 - i) * v for i, v in enumerate(slopes))
                disc = int(sp.discriminant(sp.Poly.from_list(b, T)))
                discriminants &= (
                    len(slopes) == n
                    and sum(slopes) == least['prefixes'][-1]
                    and lower <= (n - 1) * least['prefixes'][-1]
                    and 2 ** least['prefixes'][-1] <= R**n
                    and (disc == 0 or valuation(disc) >= lower)
                    and abs(disc) <= a ** (2 * n - 2) * n**n * R ** (n * (n - 1))
                )
        if label == 'original-g5':
            checker.check(
                'named exact unit-gap cofactor retains denominator 59',
                data['b'] == [149, 506, 1636, 5144, 15904, 49600],
            )
    checker.check(
        'six signed cofactor controls preserve original gcds and all gaps', identities
    )
    checker.check('all torsion positions and the exact power-basis index', indices)
    checker.check('cyclic cofactor rotation includes every closing edge', rotations)
    checker.check(
        'adjacent cofactor resultants equal the charged full norm', resultants
    )
    checker.check(
        'quadratic cofactor curvature equals adjacent orbit differences', curvature
    )
    checker.check('minimum-rotation annulus and coefficient-height hypotheses', annuli)
    checker.check(
        'Newton and discriminant bounds have the displayed unsaved cost', discriminants
    )


def check_cofactor_failures(checker: Checker) -> None:
    """Exact relaxed countercontrols and the small conditional threshold."""
    K = 4096
    checker.check(
        'trivial repetitions violate the minimum bound outside the primitive strict cell',
        K**128 < 2**K,
    )
    degree, dyadic_value = 4096, 6555
    checker.check(
        'annulus and coprime Newton slope do not force the cofactor height',
        3**degree < 2**dyadic_value < 4**degree
        and gcd(degree, dyadic_value) == 1
        and (degree + 1) ** 128 < 2 ** (degree + 1),
    )
    n = 512
    K = 6 * n * (n + 1)
    checker.check(
        'proved L725 numerator bound refutes dropping the exact unit multiplier',
        (3 * K * K) ** 64 * 2 ** (640 * (2 * n + 1)) < 295**64 * 2**K,
    )
    checker.check(
        'dyadic threshold base and induction increment for the conditional consumer',
        2 ** (15 - 6) > 10 + 17 * (15 + 1) and 10 + 17 * (15 + 1) > 17,
    )


def check_vanishing_components(checker: Checker) -> None:
    """Literal gcds and the exact conductor lost by projection, not by sampling."""
    exact_gcd = ranks = conductor = True
    for p, q in ((2, 3), (3, 4), (8, 9)):
        word = decorated_word(p, q)
        data = literal(word)
        K, A = data['K'], data['A']
        B = sp.Poly.from_list([2**e for e in data['prefixes']], T)
        S = sp.Poly(T**K - 2**A, T)
        Q = sp.Poly.from_list(data['b'], T)
        U = sp.Poly(T ** (6 * p) - 32 ** (2 * p), T)
        V = sp.Poly(T ** (6 * q) - 32 ** (2 * q), T)
        W = sp.Poly(T**6 - 32**2, T)
        active = U.exquo(W) * V
        common = S.exquo(active)
        actual = sp.gcd(S, B)
        exact_gcd &= actual == common and sp.gcd(S, Q) == common
        ranks &= common.degree() == 6 * (p - 1) * (q - 1) and (
            K - common.degree() == 6 * (p + q - 1)
        )
        B0 = B.exquo(common)
        G3 = int(common.eval(3))
        L = (32 ** (2 * p) - 27 ** (2 * p)) * (32 ** (2 * q) - 27 ** (2 * q)) // 295
        reduced_gcd = gcd(L, int(B0.eval(3)))
        conductor &= (
            G3 > 0
            and data['delta'] == G3 * L
            and abs(int(active.eval(3))) == L
            and data['rho'] == G3 * int(B0.eval(3))
            and data['g'] == G3 * reduced_gcd
            and data['q'] == L // reduced_gcd
        )
        if (p, q) == (8, 9):
            primitive = all(
                word != word[:ell] * (K // ell) for ell in range(1, K) if K % ell == 0
            )
            checker.check(
                'primitive strict-cell control has rank 96 and kernel dimension 336',
                (K, A) == (432, 720)
                and K < A < 2 * K
                and primitive
                and active.degree() == 96
                and common.degree() == 336
                and data['q'].bit_length() == 162
                and Fraction(29, 10) < data['rows'][0] < 3,
            )
            checker.check(
                'discarded vanishing factors retain an exponential original-gcd factor',
                2 ** (A - 10 * (p + q) - 1) < G3
                and data['g'] > reduced_gcd
                and common.degree() > 0,
            )
    checker.check(
        'three literal family polynomials have exactly the predicted common factor',
        exact_gcd,
    )
    checker.check(
        'complete-carrier multiplication ranks retain every vanishing component', ranks
    )
    checker.check(
        'projected gcd times discarded factor equals the original gcd exactly',
        conductor,
    )


def check_cofactors(checker: Checker) -> None:
    """Run every cofactor check; no infinite assertion follows from the samples."""
    check_cofactor_controls(checker)
    check_cofactor_failures(checker)
    check_vanishing_components(checker)
