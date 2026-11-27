"""Exact finite evidence for adaptive contacts and L12222--L12225.

Run from the repository root with:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence/main.py

Uses Python integers/Fraction and python-flint integer LLL, HNF and Smith form.
The full deterministic run takes a few seconds on a laptop. It checks
complete saturated coefficient kernels, original-image identities, integral
odd-cleared lifts, full coefficient gcds, uniform conductors, explicit minimum
thresholds, one bounded minimum enumeration, the reset Schur identity, and
signed/quinary/seed-seven controls. It proves no all-H1 coverage or height bound.
No cached output, floating-point comparison, external file or Lean is consumed.
"""

from fractions import Fraction as Q
from math import gcd

from flint import fmpz_mat

from tools import Checker, evidence_parser
from util.contact import (
    Contact,
    evaluate,
    norm,
    odd_saturation,
    rational,
    require,
    row_basis,
    rows,
    schur_replay,
    smith_exponents,
    source,
    translate,
    v2,
)


def complete_image_case(p, h, r, m, ell, exit_depth=0):
    a, k, B = 2**r, 2**h, p**h
    A, b = a - 1, k * m - 1
    require(m > 0 and ell > 0 and m % 2 and ell % 2, 'positive odd banks')
    require(
        B * m + 1 == 2 * k**3 * ell and v2(B**3 * ell - 1) == 1, 'exact reset geometry'
    )
    require(b % (p - 2) == 0, 'integer source for multiplier')
    x = a * b // (p - 2)
    C = (p - 2) * x + 1
    if exit_depth:
        require(
            p == 3 and C % 3**exit_depth == 0, 'actual preceding odd-run divisibility'
        )
        previous = 2**exit_depth * (C // 3**exit_depth) - 1
        for _ in range(exit_depth):
            require(previous > 0 and previous % 2 == 1, 'preceding positive odd state')
            previous = (3 * previous + 1) // 2
        require(previous == x, 'preceding run reaches the fixed source')
    N = 4 * h + 1
    c = source(x, N + 3, p)
    expected = [0] * N
    expected[0], expected[h], expected[4 * h] = A, a, 2 * a
    require(c[:N] == expected, 'literal even letters, including shallow reset')
    image = Contact(c, h + 1, N, multiplier=p)
    predicted = [
        [-k * a**3 // 2, B * a**2 // 2, 0, -k, 0],
        [0, -k * a, B, 0, 0],
        [0, 0, -k * a, B, 0],
        [0, 0, 0, -k * a, B],
        [0, 0, 0, 0, 2],
    ]
    translated = [translate(poly, A) for poly in image.images]
    require(
        row_basis(translated) == row_basis(predicted), 'complete D=h integral image'
    )
    require(
        abs(int(fmpz_mat(predicted).det())) == 2 ** (4 * h + 6 * r), 'full determinant'
    )
    require(
        smith_exponents(predicted) == [0, 0, 0, 2 * r - 1, 4 * h + 4 * r + 1],
        'coupled Smith constraints',
    )
    U = -(C + A)
    W = 2 * r + 5 * h + 1
    require(
        r >= h and gcd(*(evaluate(poly, U) for poly in predicted)) == 2**W,
        'full actual value ideal',
    )
    q = [B * A**2 + k * a * A, 2 * B * A + k * a, B, 0, 0]
    target = 2**W * m * ell
    require(
        norm(q, C) == evaluate(q, C) == target and gcd(*q) == 1,
        'positive quadratic and complete content',
    )
    image.odd_lift([coefficient * (-1) ** j for j, coefficient in enumerate(q)])
    qsize = k**2 * m * (B * m + 1)
    H2 = qsize // b**2
    conditions = [
        C**3 > target,
        Q(a, 2) > Q(B * qsize, b) + (2 * B + k) * H2,
        2 ** (4 * h + 1) * a**2 > qsize + Q(H2 * (B + k), B),
    ]
    if not all(conditions):
        require(
            (p, h, r, m, ell) == (3, 1, 5, 5, 1),
            'only declared small exception to threshold A',
        )
        small_minimum(image, C, target, q, a, B, k, h, r)
    # Widen at the same source and contact order, with full p^D clearing.
    widened = Contact(c, 2 * h + 1, N, multiplier=p)
    K0 = k**4 * a**2
    ideal = [
        [K0, 0, 0, 0, 0],
        [-2 * k * a, 2 * B, 0, 0, 0],
        [-(k**2) * a**2, 0, B**2, 0, 0],
        [0, -(k**2) * a**2, 0, B**2, 0],
        [0, 0, -(k**2) * a**2, 0, B**2],
    ]
    second = odd_saturation([translate(poly, A) for poly in widened.images])
    require(second == odd_saturation(ideal), 'complete widened image ideal')
    require(
        smith_exponents(second) == [0, 0, 0, 1, 2 * r + 4 * h],
        'widened Smith constraints',
    )
    W2 = r + 4 * h + 2
    require(
        gcd(*(evaluate(poly, U) for poly in second)) == 2**W2,
        'widened uniform actual value conductor',
    )
    linear = [2 * B * A + 2 * k * a, 2 * B, 0, 0, 0]
    require(
        norm(linear, C) == evaluate(linear, C) == 2**W2 * ell, 'affine original norm'
    )
    require(gcd(*linear) == 2, 'affine primitive binary debit')
    M0 = 4 * k**4 * ell
    require(
        C**2 > M0 * a and k**4 * a > M0 * (B + Q(B + k, b)),
        'complete minimum threshold B',
    )
    linear_y = [coefficient * (-1) ** j for j, coefficient in enumerate(linear)]
    for degree in range(h + 1, 2 * h + 1):
        middle = Contact(c, degree + 1, N, multiplier=p)
        middle.odd_lift(linear_y)
        enlarged = odd_saturation(middle.images + widened.images)
        require(
            enlarged == odd_saturation(widened.images), 'intermediate image inclusion'
        )
    # Exact economical unequal-band representative z(U-a z^h).
    unequal = Contact(c, h + 2, N, bands=[1, -1, -1, -1], multiplier=p)
    require(len(unequal.kernel) == 1, 'economical unequal-band kernel')
    only = unequal.images[0]
    require(
        only[1] != 0 and all(only[j] == 0 for j in range(2, 5)),
        'unequal affine support',
    )
    require(
        only[0] * linear_y[1] == only[1] * linear_y[0],
        'unequal band gives the same prefix class',
    )
    # The first quotient test keeps the prefix guard and actual-value guard separate.
    saturated = odd_saturation(widened.images)
    theta = Q(A) + Q(k * a, B)
    require(C >= theta, 'original norm dominates rational prefix evaluation')
    prefix_values = [evaluate(poly, theta) for poly in saturated]
    require(
        min(
            v2(value.numerator) - v2(value.denominator)
            for value in prefix_values
            if value
        )
        == 2 * r + 4 * h,
        'exact prefix quotient ideal',
    )
    reduced = fmpz_mat(
        [
            [coefficient * C**j for j, coefficient in enumerate(poly)]
            for poly in saturated
        ]
    ).lll()
    guarded = []
    for row in rows(reduced):
        require(
            all(value % C**j == 0 for j, value in enumerate(row)),
            'original metric unscaling',
        )
        poly = [value // C**j for j, value in enumerate(row)]
        prefix_value, actual_value = evaluate(poly, theta), evaluate(poly, -C)
        if prefix_value:
            require(norm(poly, C) >= Q(K0, B**4), 'prefix quotient norm bound')
            widened.odd_lift(poly)
            if actual_value:
                guarded.append(norm(poly, C))
    require(guarded, 'at least one tested class satisfies both distinct guards')
    print(
        f'  source p={p}, h={h}, r={r}, m={m}, l={ell}: W={W}, Wwide={W2}, minimum factors={m * ell}/{ell}'
    )


def small_minimum(image, C, target, q, a, B, k, h, r):
    """Exhaust all coefficients below the norm bound using the exact image inverse."""
    require(C**3 > target, 'enumeration reduces to quadratic degree')
    inverse = fmpz_mat(row_basis(image.images)).inv()
    constant_coordinates = fmpz_mat([[1, 0, 0, 0, 0]]) * inverse
    modulus = 2 ** (4 * h + 4 * r + 1)
    require(2 * target < modulus, 'at most two constant representatives per residue')
    minimizers = []
    for c2 in range(-target // C**2 - 1, target // C**2 + 2):
        for c1 in range(-target // C - 1, target // C + 2):
            room = target - abs(c1) * C - abs(c2) * C**2
            if room < 0 or ((2 * B * (a - 1) + k * a) * c2 - B * c1) % (a**2 // 2):
                continue
            base = fmpz_mat([[0, -c1, c2, 0, 0]]) * inverse
            residue, mod = 0, 1
            compatible = True
            for j in range(5):
                u, v = rational(constant_coordinates[0, j]), rational(base[0, j])
                den = max(u.denominator, v.denominator)
                require(den & (den - 1) == 0, 'pure binary inverse denominators')
                aa, bb = int(u * den), int(v * den)
                common = gcd(aa, den)
                if bb % common:
                    compatible = False
                    break
                mm = den // common
                rr = (-bb // common * pow(aa // common, -1, mm)) % mm if mm > 1 else 0
                if mm >= mod:
                    if rr % mod != residue:
                        compatible = False
                        break
                    residue, mod = rr, mm
                elif residue % mm != rr:
                    compatible = False
                    break
            if not compatible:
                continue
            require(mod == modulus, 'full constant intersection modulus')
            for c0 in (residue, residue - mod):
                poly = [c0, c1, c2, 0, 0]
                if abs(c0) <= room and evaluate(poly, C):
                    require(norm(poly, C) == target, 'no smaller nonroot polynomial')
                    minimizers.append(poly)
    require(
        sorted(minimizers) == sorted([q, [-x for x in q]]),
        'only the two signed quadratic minimizers',
    )


def isolated_cases():
    for h in (6, 10, 16):
        for m in (1, 3):
            x = 2 * (2**h * m - 1)
            C = x + 1
            contact = Contact(source(x, 2 * h), h, 2 * h - 2)
            translated = [translate(poly, 1) for poly in contact.images]
            require(all(poly[0] == 0 for poly in translated), 'isolated prefix root')
            actual = row_basis([poly[1:] for poly in translated])
            expected = [
                [(2 ** (h - 2) if i == 0 else 1) if i == j else 0 for j in range(4)]
                for i in range(4)
            ]
            require(
                actual == expected == odd_saturation(actual),
                'entire isolated-gap integral image',
            )
            values = [evaluate(poly, -C) for poly in contact.images]
            require(
                gcd(*values) == 2 ** (2 * h - 1) * m,
                'isolated complete value gcd including odd bank',
            )


def weighted_family(kind, count=4):
    blocks = [
        (
            8 + (j.bit_length() - 1) // (1 if kind == 'paired' else 2),
            2 if kind == 'paired' else 2 + j.bit_count() % 2,
        )
        for j in range(1, count + 1)
    ]
    even_counts, odds = [0], 0
    for depth, gap in blocks:
        for odd_step in [1] * depth + [0, 1] + [0] * gap:
            if odd_step:
                odds += 1
                even_counts.append(0)
            else:
                even_counts[odds] += 1
    evens, coefficients = 0, []
    for length in even_counts:
        coefficients.append(2**evens * (2**length - 1))
        evens += length
    first = next(i for i, value in enumerate(coefficients) if value)
    content = gcd(*coefficients)
    return [value // content for value in coefficients[first:]]


def first_tests():
    G = [
        8 ** (i // 10) if i % 10 == 0 else 6 * 8 ** (i // 10) if i % 10 == 1 else 0
        for i in range(80)
    ]
    # The exact half-border refutation: Q=1-8z^10, R=1+6z.
    require(
        G[31 - 10] == 384 and (-8 * G[21]) % 2 == 0,
        'L10761 even residual and odd constant',
    )
    for label, coefficients, bands, expected_index in (
        ('weighted equal', G, [11, 11, 11, 11], 33),
        ('weighted unequal', G, [15, 11, 9, 7], 33),
        ('paired unequal', weighted_family('paired'), [16, 11, 8, 5], 33),
        ('four unequal', weighted_family('four'), [16, 11, 8, 5], 35),
    ):
        contact = Contact(coefficients, 12, 27, bands=bands)
        saturated = odd_saturation(contact.images)
        require(
            v2(fmpz_mat(saturated).det()) == expected_index,
            f'{label}: complete original image index',
        )
        determinant, dimension = schur_replay(coefficients, [11] + bands, 27)
        require(
            determinant == 1 and dimension == len(contact.kernel),
            f'{label}: Schur is a paid basis change',
        )
        contact.odd_lift(saturated[0])
    # A genuine nonunit pivot block: no denominator is discarded.
    determinant, _ = schur_replay(source(88, 60), [11, 16, 11, 8, 5], 27)
    require(determinant == 7**5, 'nonunit reset pivot denominator')
    # The first crossing control yields scalar residue images; this is finite scope.
    for D, N, exponent in ((8, 16, 17), (8, 20, 22), (10, 22, 24), (12, 24, 26)):
        contact = Contact(source(510, 90), D + 1, N)
        saturated = odd_saturation(contact.images)
        require(
            smith_exponents(saturated) == [0, 0, 0, 0, exponent],
            'crossing scalar Smith form',
        )
        require(
            all(evaluate(poly, -511) % 2**exponent == 0 for poly in saturated),
            'full scalar actual congruence',
        )
        contact.odd_lift([2**exponent, 0, 0, 0, 0])
    # A fixed nonliteral control obeys the real envelope and has no strict
    # original-image margin. Actual-source unequal bands can change the image.
    bounded, value = [], -3
    for _ in range(90):
        coefficient = 1 if value % 2 else 2
        bounded.append(coefficient)
        value = 3 * (value - coefficient) // 2
    for N in (30, 42):
        for bands in ([15] * 4, [20, 15, 10, 5]):
            contact = Contact(bounded, 16, N, bands=bands)
            saturated = odd_saturation(contact.images)
            require(
                smith_exponents(saturated) == [0, 0, 0, 0, N],
                'bounded control full source modulus',
            )
            require(
                all(evaluate(poly, -3) % 2**N == 0 for poly in saturated),
                'bounded control actual congruence',
            )
            contact.odd_lift([2**N, 0, 0, 0, 0])
    fixed_C = 3**12 * 5
    c_fixed = source(fixed_C - 1, 100)
    for N, expected_pair in ((30, (46, 46)), (42, (70, 72))):
        for bands, exponent in zip(([15] * 4, [20, 15, 10, 5]), expected_pair):
            contact = Contact(c_fixed, 16, N, bands=bands)
            saturated = odd_saturation(contact.images)
            require(
                smith_exponents(saturated) == [0, 0, 0, 0, exponent],
                'actual unequal-band image index',
            )
            require(
                all(evaluate(poly, -fixed_C) % 2**exponent == 0 for poly in saturated),
                'actual unequal-band source congruence',
            )
            contact.odd_lift([2**exponent, 0, 0, 0, 0])
    # The next shallow block is included at the same fixed integer.
    c = source(66152562688, 18)
    require(c[14] != 0, 'next shallow block retained')
    for D, smith, conductor in ((3, [0, 0, 0, 70, 111], 64), (6, [0, 0, 0, 3, 60], 40)):
        contact = Contact(c, D + 1, 15)
        saturated = odd_saturation(contact.images)
        require(smith_exponents(saturated) == smith, 'next shallow complete Smith form')
        require(
            v2(gcd(*(evaluate(poly, -66152562689) for poly in saturated))) == conductor,
            'next shallow actual uniform conductor',
        )


def controls():
    for multiplier, sign, x, dimension in (
        (3, 1, 2, 44),
        (3, -1, 10, 40),
        (5, 1, 8, 40),
    ):
        C = sign * ((multiplier - 2) * x + sign)
        contact = Contact(
            source(x, 40, multiplier, sign), 12, 24, multiplier=multiplier
        )
        require(len(contact.kernel) == dimension, 'complete cycle kernel dimension')
        require(
            all(evaluate(poly, -C) == 0 for poly in contact.images),
            'signed/quinary actual cycle root retained',
        )
    for bands in ([15] * 4, [20, 15, 10, 5]):
        contact = Contact(source(7, 50), 16, 42, bands=bands)
        require(len(contact.kernel) == 40, 'seed-seven full kernel dimension')
        require(
            all(evaluate(poly, -8) == 0 for poly in contact.images),
            'seed-seven actual root retained',
        )
    delta = lambda s: Q(9 * (s - 7), 4096)
    require(
        delta(7) == 0 and delta(8) == Q(9, 4096), 'native residual Delta(s)=9(s-7)/4096'
    )
    # Exact rational separators for the equal-band margin, without log rounding.
    require(3**5 < 2**10 and Q(2) ** 2 < 5, 'log2(3)<2<sqrt(5)')
    require(Q(9, 4) ** 2 > 5 and 5**4 > 2**9, 'sqrt(5)<9/4<log2(5)')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    cases = [
        (3, 1, 5, 5, 1, 0),
        (3, 1, 9, 5, 1, 0),
        (3, 3, 24, 493, 13, 0),
        (5, 1, 12, 35, 11, 0),
        (3, 3, 48, 386380269, 10187761, 12),
        (3, 1, 20, 5445, 1021, 1),
    ]
    jobs = [
        ('isolated-gap full images', isolated_cases),
        ('reset Schur and retained weighted fixtures', first_tests),
        ('signed, five and actual-root controls', controls),
    ]
    jobs += [
        (f'complete coupled image {case}', lambda case=case: complete_image_case(*case))
        for case in cases
    ]
    for label, job in jobs:
        try:
            job()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
