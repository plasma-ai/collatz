"""Prescribed graded-image and relative-content controls.

No word census is performed. The first family is the explicit period
1^t 0^t at t=4,8,12, with exact mod-five and mod-25 arithmetic and
saturated integer contact kernels. The second family has a saturated
constant span, a large relative-gcd lift there, and a cheap polynomial
replacement that removes every determinant root. A third family distinguishes
constant factor extraction from a cheap polynomial pair reduction. All constants are here.
Finite checks supplement the proofs; they do not infer an infinite cover.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import gcd

from flint import fmpz_mat, fmpz_poly, nmod_poly
from util.repair_controls import (
    at,
    contact,
    height,
    homogeneous,
    integer_kernel,
    representative,
)
from util.root_descent_controls import degree, determinant, root_order

from tools import Checker


def residue(polynomial: fmpz_poly, point: int, modulus: int) -> int:
    """Exact polynomial evaluation in the specified residue ring."""
    value = 0
    for coefficient in reversed(polynomial.coeffs()):
        value = (value * point + int(coefficient)) % modulus
    return value


def lattice_rows(rows: list[list[int]]) -> list[list[int]]:
    """A canonical basis for the entire integer row lattice."""
    return [row for row in fmpz_mat(rows).hnf().tolist() if any(row)]


def binary_values(bits: list[int], order: int) -> list[int]:
    """The declared periodic binary word, through contact order minus one."""
    values = [1]
    for index in range(order - 1):
        values.append(values[-1] << bits[index % len(bits)])
    return values


def image_delay_controls(checks: Checker) -> None:
    """Check the obstruction, true-image exclusion, and a degree-M lift."""
    z = fmpz_poly([0, 1])
    for depth, run, order in ((6, 4, 32), (8, 8, 48), (12, 12, 80)):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point = Fraction(x, den)
        point25 = x * pow(den, -1, 25) % 25
        gamma = 2**run
        a = fmpz_poly([2 ** min(i, run) for i in range(2 * run)])
        b = 1 - gamma * z ** (2 * run)
        t_poly = (1 - z) * (1 - 2 * z)
        a0 = z + (1 - 2 * z) * (1 + z**run)
        b0 = t_poly * (1 + z**run)
        a0mod, b0mod = (
            nmod_poly([int(c) for c in polynomial.coeffs()], 5)
            for polynomial in (a0, b0)
        )
        values = binary_values([1] * run + [0] * run, order)
        prefix = fmpz_poly(values)
        cap = 5 * order // 8
        row = (z ** (cap - 2 * run) * a, z ** (cap - 2 * run) * b)
        av, bv = residue(a, point25, 25), residue(b, point25, 25)
        divided_residue = (
            residue(a0, point25, 5) * (bv // 5) - residue(b0, point25, 5) * (av // 5)
        ) % 5
        checks.check(
            f'graded image t={run}: binary contact and exact reduced-model identities',
            t_poly * a == z * (1 - gamma * z**run) + (1 - 2 * z) * b
            and a0 * b - b0 * a == (gamma - 1) * z ** (run + 1)
            and a0mod.gcd(b0mod).degree() == 0
            and contact(row, prefix, order)
            and degree(row) == cap
            and height(*row) == gamma,
        )
        checks.check(
            f'graded image t={run}: division by five leaves the necessary line',
            point25 % 5 in (2, 4)
            and av % 5 == bv % 5 == 0
            and divided_residue == ((gamma - 1) // 5) * point25 % 5 != 0
            and all(homogeneous(f, point, cap) % 5 == 0 for f in row),
        )

        for tested_degree in (cap, order - run - 3):
            kernel = integer_kernel(values, tested_degree)
            rows = []
            for coefficients in kernel.tolist():
                q_poly = fmpz_poly(coefficients)
                product = q_poly * prefix
                p_poly = fmpz_poly([int(product[i]) for i in range(tested_degree + 1)])
                rows.append((p_poly, q_poly))
            image = [[homogeneous(f, point, tested_degree) for f in r] for r in rows]
            target = [homogeneous(f, point, tested_degree) // 5 for f in row]
            checks.check(
                f'graded image M={order}, j={tested_degree}: whole integer kernel rejects target',
                all(contact(r, prefix, order) for r in rows)
                and all(
                    (
                        residue(a0, point25, 5) * pair[1]
                        - residue(b0, point25, 5) * pair[0]
                    )
                    % 5
                    == 0
                    for pair in image
                )
                and lattice_rows(image) != lattice_rows([*image, target]),
            )

        target_m = [homogeneous(f, point, order) // 5 for f in row]
        inverse = pow(5, -1, x**order)
        scale = (5 * inverse - 1) // (x**order)
        lifted = tuple(
            inverse * f - scale * target * z**order
            for f, target in zip(row, target_m, strict=True)
        )
        checks.check(
            f'graded image M={order}: explicit degree-M lift without a height claim',
            degree(lifted) <= order
            and contact(lifted, prefix, order)
            and [homogeneous(f, point, order) for f in lifted] == target_m,
        )

        bits = [1] * run + [0] * run
        models = []
        for start in range(2 * run):
            rotated = bits[start:] + bits[:start]
            numerator = fmpz_poly(binary_values(rotated, 2 * run))
            models.append(
                -(1 - Fraction(2**depth, den)) * at(numerator, point) / at(b, point)
            )
        past_good = True
        gap = x.bit_length() - 1 - depth
        for index, model in enumerate(models):
            predecessor = models[(index - 1) % len(models)]
            previous_bit = bits[(index - 1) % len(bits)]
            congruence = model + Fraction(1, 2 ** (gap + previous_bit))
            past_good &= model.denominator % 3 != 0 and model.numerator % 3 != 0
            past_good &= (
                congruence.denominator % 3 != 0 and congruence.numerator % den == 0
            )
            past_good &= predecessor == 2**previous_bit * point * model - (
                1 - Fraction(2**depth, den)
            )
            past_good &= abs(model) < 2
        checks.check(
            f'graded image t={run}: all cyclic models have the correct bounded past',
            past_good,
        )

    # Controls where a defining hypothesis is absent; no exclusion is asserted.
    for depth, run in ((6, 20), (10, 4)):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point25 = x * pow(den, -1, 25) % 25
        a = fmpz_poly([2 ** min(i, run) for i in range(2 * run)])
        b = 1 - 2**run * z ** (2 * run)
        av, bv = residue(a, point25, 25), residue(b, point25, 25)
        checks.check(
            f'graded image boundary d={depth}, t={run}: the exclusion hypothesis matters',
            (run == 20 and (2**run - 1) % 25 == 0 and av % 5 == bv % 5 == 0)
            or (depth == 10 and point25 % 5 == 3 and av % 5 != 0),
        )

    exponents = [(3**d).bit_length() - 3 + d for d in range(6, 66)]
    checks.check(
        'actual plateau residues: the elementary increment argument has its stated boundaries',
        all(b - a in (2, 3) for a, b in pairwise(exponents))
        and all(
            any(e % 4 in (1, 2) for e in exponents[i : i + 3])
            for i in range(len(exponents) - 2)
        ),
    )


def relative_lift_controls(checks: Checker) -> None:
    """Check saturated spans and the entire primitive-factor replacement."""
    z = fmpz_poly([0, 1])
    for depth, half, extra, multiplicity in (
        (6, 12, 2, 1),
        (8, 24, 4, 2),
        (10, 48, 8, 4),
    ):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point, root = Fraction(x, den), den * z - x
        order = 2 * half
        cap = half + extra + multiplicity
        prefix = fmpz_poly([1] * half + [2] * half)
        a = (fmpz_poly([1] * half), 1 - 2 * z**half)
        b = (1 + z**half, 1 - z)
        c_poly = representative(1, extra, x, den)
        factor = 1 - z**extra + root**multiplicity * z ** (extra - multiplicity)
        v = tuple(
            factor * f + root**multiplicity * g for f, g in zip(a, b, strict=True)
        )
        w = tuple(
            (factor + 2 * c_poly) * f + root**multiplicity * (1 + c_poly) * g
            for f, g in zip(a, b, strict=True)
        )
        n = den**extra - x**extra
        common = den**multiplicity
        target = [common * homogeneous(f, point, half) for f in a]
        checks.check(
            f'relative content mu={multiplicity}: contact, determinant and exact target',
            contact(v, prefix, order)
            and contact(w, prefix, order)
            and degree(v) == half + extra
            and degree(w) == cap
            and determinant(v, w)
            == 2 * c_poly * root**multiplicity * (factor - 2) * z**order
            and root_order(determinant(v, w), root) == multiplicity
            and [homogeneous(f, point, cap) for f in v]
            == [n * value for value in target]
            and [homogeneous(f, point, cap) for f in w]
            == [(n + 2) * value for value in target],
        )

        coordinates = [
            [int(f[i]) for f in row for i in range(cap + 1)] for row in (v, w)
        ]
        minor_gcd = 0
        for i in range(len(coordinates[0])):
            for j in range(i):
                minor_gcd = gcd(
                    minor_gcd,
                    coordinates[0][i] * coordinates[1][j]
                    - coordinates[0][j] * coordinates[1][i],
                )
            if minor_gcd == 1:
                break
        checks.check(
            f'relative content mu={multiplicity}: constant span already saturated',
            minor_gcd == 1,
        )

        good = True
        for h in (-3, -1, 1, 3):
            coefficient_w = (1 - n * h) // 2
            coefficient_v = h - coefficient_w
            lifted = tuple(
                coefficient_v * f + coefficient_w * g for f, g in zip(v, w, strict=True)
            )
            good &= [homogeneous(f, point, cap) for f in lifted] == target
            good &= int(lifted[0][cap]) == coefficient_w * den**multiplicity * int(
                c_poly[extra]
            )
            good &= height(*lifted) >= den**multiplicity * (n - 1) // 2
        checks.check(
            f'relative content mu={multiplicity}: exact coefficient forcing in both signs',
            good,
        )

        difference = tuple(g - f for f, g in zip(v, w, strict=True))
        primitive = tuple(
            2 * f + root**multiplicity * g for f, g in zip(a, b, strict=True)
        )
        quotient = tuple((2 - factor) * f for f in b)
        poly_gcd = difference[0].gcd(difference[1])
        cheap_lift = tuple(c_poly * f for f in a)
        checks.check(
            f'relative content mu={multiplicity}: primitive factor extraction and full root repair',
            poly_gcd in (c_poly, -c_poly)
            and all(f == c_poly * g for f, g in zip(difference, primitive, strict=True))
            and all(
                2 * f - factor * g == root**multiplicity * h
                for f, g, h in zip(v, primitive, quotient, strict=True)
            )
            and contact(primitive, prefix, order)
            and contact(quotient, prefix, order)
            and determinant(primitive, quotient) == 4 * (2 - factor) * z**order
            and at(determinant(primitive, quotient), point) != 0
            and degree(primitive) <= cap
            and degree(quotient) <= cap
            and height(*quotient) <= 2 * (2 + (den + x) ** multiplicity)
            and degree(cheap_lift) <= cap
            and contact(cheap_lift, prefix, order)
            and [homogeneous(f, point, cap) for f in cheap_lift] == target
            and height(*cheap_lift) <= (extra + 1) * (den + 2),
        )

        delta, beta = degree(primitive), degree(v)
        fh = homogeneous(primitive[1], point, delta)
        gh = homogeneous(v[1], point, beta)
        available = cap - delta
        spare = cap - beta
        cap_divisor = gcd(fh, gh * den**spare)
        minimal_scale = fh // cap_divisor
        centered = representative(gh * den**spare // cap_divisor, available, x, den)
        kappa = Fraction(abs(fh), cap_divisor) + Fraction(
            abs(gh), cap_divisor * den ** (beta - delta)
        )
        eta = Fraction(den, 2) * (
            available + sum((point**j for j in range(1, available + 1)), Fraction(0))
        )
        rho = abs(minimal_scale) + sum(abs(int(c)) for c in centered.coeffs())
        price = max(
            Fraction(1),
            Fraction(2 + sum(abs(int(c)) for c in factor.coeffs()), den - x),
        )
        initial_height = max(height(*primitive), height(*v))
        current = tuple(2 * f - factor * g for f, g in zip(v, primitive, strict=True))
        full_descent = True
        for index in range(multiplicity):
            current = tuple(f // root for f in current)
            full_descent &= contact(current, prefix, order) and degree(current) <= cap
            full_descent &= height(*current) <= initial_height * price
            full_descent &= (
                root_order(determinant(primitive, current), root)
                == multiplicity - index - 1
            )
        checks.check(
            f'fixed cap mu={multiplicity}: exact arithmetic scale and complete product price',
            gcd(n, 6) == 1
            and cap == 5 * order // 8
            and factor.degree() > beta - delta
            and factor.degree() + delta == cap
            and minimal_scale == 2
            and fh // gcd(fh, gh) == 2 * den**multiplicity
            and at(centered, point) * at(primitive[1], point) == 2 * at(v[1], point)
            and kappa <= rho <= kappa + eta
            and full_descent
            and current == quotient,
        )


def graded_lift_controls(checks: Checker) -> None:
    """Run the three prescribed families and their hypothesis controls."""
    image_delay_controls(checks)
    relative_lift_controls(checks)
    polynomial_pair_controls(checks)


def polynomial_pair_controls(checks: Checker) -> None:
    """Constant factor extraction can be costly when polynomial elimination is cheap."""
    z = fmpz_poly([0, 1])
    for depth, extra, inner in ((6, 8, 3), (8, 16, 7), (10, 24, 11)):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        root, point = den * z - x, Fraction(x, den)
        half, order, cap = 4 * extra, 8 * extra, 5 * extra
        a = (fmpz_poly([1] * half), 1 - 2 * z**half)
        b = (1 + z**half, 1 - z)
        prefix = fmpz_poly([1] * half + [2] * half)
        v = tuple(
            (1 + z**extra) * f + root * z ** (extra - inner) * g
            for f, g in zip(a, b, strict=True)
        )
        w = tuple(z**inner * f + root * g for f, g in zip(a, b, strict=True))
        bound = den + x + 4
        checks.check(
            f'polynomial selector s={extra}: short binary input and sole nonzero root',
            contact(v, prefix, order)
            and contact(w, prefix, order)
            and degree(v) == cap
            and degree(w) == half + inner
            and height(*v, *w) <= bound
            and determinant(v, w) == 2 * root * z**order,
        )

        coordinates = [
            [int(f[i]) for f in row for i in range(cap + 1)] for row in (v, w)
        ]
        minor_gcd = 0
        for i in range(len(coordinates[0])):
            for j in range(i):
                minor_gcd = gcd(
                    minor_gcd,
                    coordinates[0][i] * coordinates[1][j]
                    - coordinates[0][j] * coordinates[1][i],
                )
            if minor_gcd == 1:
                break
        ordinary = True
        for m, n in ((1, 0), (0, 1), (1, 1), (1, -1), (x, 1)):
            h = tuple(m * f + n * g for f, g in zip(v, w, strict=True))
            expected = z if m == x * n else fmpz_poly(1)
            ordinary &= h[0].gcd(h[1]) in (expected, -expected)
        checks.check(
            f'polynomial selector s={extra}: saturated span and constant-combination boundary',
            minor_gcd == 1 and ordinary,
        )

        scalar_v = x**inner * den ** (extra - inner)
        scalar_w = -(den**extra + x**extra)
        h = tuple(scalar_v * f + scalar_w * g for f, g in zip(v, w, strict=True))
        quotient = tuple(f // root for f in h)
        lower = Fraction(den**extra, 2 * height(*v, *w) * (den + x))
        checks.check(
            f'polynomial selector s={extra}: unique primitive root combination is large',
            gcd(scalar_v, scalar_w) == 1
            and h[0].gcd(h[1]) in (root, -root)
            and all(at(f, point) == 0 for f in h)
            and all(f == root * g for f, g in zip(h, quotient, strict=True))
            and height(*quotient) >= lower,
        )
        first = tuple(f - z ** (extra - inner) * g for f, g in zip(v, w, strict=True))
        second = tuple(
            (f - z**inner * g) // root for f, g in zip(w, first, strict=True)
        )
        checks.check(
            f'polynomial selector s={extra}: two cheap operations restore independence',
            first == a
            and second == b
            and degree(first) <= cap
            and degree(second) <= cap
            and contact(first, prefix, order)
            and contact(second, prefix, order)
            and at(determinant(first, second), point) != 0
            and height(*first, *second) <= 2,
        )
