"""Finite evaluated-content, unequal-degree and quadratic repair tests.

Every pair or polynomial is evaluated at the same original alternating bank.
These bounded grids make no assertion about later orders or other families.
"""

from fractions import Fraction as F
from math import factorial, gcd, lcm

from flint import fmpq, fmpq_mat, fmpz_mat

from .released import character_minimum

H = F(2, 3) ** 8
Z = F(2**25, 3**23)
C = F(2**11, 3**10)


def valuation(value, prime):
    """Exact valuation, with zero deliberately excluded."""
    value = F(value)
    if not value:
        raise ArithmeticError('valuation of zero')

    def order(integer):
        integer = abs(integer)
        if prime == 2:
            return (integer & -integer).bit_length() - 1
        result = 0
        while integer % prime == 0:
            integer //= prime
            result += 1
        return result

    return order(value.numerator) - order(value.denominator)


def primitive(values):
    """Return the fully primitive evaluations and their common scale."""
    denominator = lcm(*(value.denominator for value in values))
    integers = [int(denominator * value) for value in values]
    content = gcd(*integers)
    if not content:
        return [], F(0), 0
    return [value // content for value in integers], F(denominator, content), content


def coefficient(q0, q1, k):
    """Coefficient of Q0 F0+c Q1 F1, retaining rational normalization."""
    return sum(
        q0[j] * Z ** (k - j) * H ** ((k - j) * (k - j - 1))
        + C * q1[j] * (Z * H) ** (k - j) * H ** ((k - j) * (k - j - 1))
        for j in range(min(k, len(q0) - 1) + 1)
    )


def check_repairs(checker, coefficients, bank_mod, gaussian, quick=False):
    """Replay the declared finite grids and certify their complete tails."""

    def check(label, condition):
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    def pair(q0, q1, m, cancel):
        check('repair equal multiplier evaluations', sum(q0) == sum(q1))
        for k in range(m, m + cancel):
            check('repair coefficient cancellation', coefficient(q0, q1, k) == 0)
        raw = [sum(coefficient(q0, q1, k) for k in range(m)), sum(q0)]
        values, scale, _ = primitive(raw)
        check('repair nonzero evaluation denominator', values and values[1] != 0)
        n = len(q0) - 1
        k0 = m + cancel
        limit = k0 + 4 * n + 20
        while k0 < limit and not coefficient(q0, q1, k0):
            k0 += 1
        check('repair nonzero first remainder', k0 < limit)
        error = valuation(scale * coefficient(q0, q1, k0), 2)
        stop = None
        for k in range(k0 + 1, limit):
            bounds = []
            for j in range(n + 1):
                if q0[j]:
                    bounds.append(
                        valuation(scale * q0[j], 2)
                        + 25 * (k - j)
                        + 8 * (k - j) * (k - j - 1)
                    )
                if q1[j]:
                    bounds.append(
                        valuation(scale * C * q1[j], 2)
                        + 33 * (k - j)
                        + 8 * (k - j) * (k - j - 1)
                    )
            if min(bounds) > error:
                stop = k
                break
            value = coefficient(q0, q1, k)
            check(
                'repair finite omitted tail',
                not value or valuation(scale * value, 2) > error,
            )
        # Each individual summand's valuation is increasing from this point.
        check('repair complete omitted tail', stop is not None and stop > n)
        tape = [j % 2 for j in range(6 * (m + 2 * n) + 50)]
        bank = bank_mod(tape, error + 1)
        a, b = values
        check(
            'repair original reset-bank error',
            (b * bank - a) % 2 ** (error + 1) == 2**error,
        )
        return values, error

    def unequal(n0, n1, m):
        exponents = list(range(0, 2 * n0 + 1, 2)) + list(range(-1, 2 * n1, 2))
        nodes = [H ** (-r) for r in exponents]
        weights = []
        for i, node in enumerate(nodes):
            denominator = F(1)
            for j, other in enumerate(nodes):
                if i != j:
                    denominator *= node - other
            weights.append(node ** (-m) / denominator)
        bases = []
        for t in (0, 1):
            data = {
                r: w * y**t for r, w, y in zip(exponents, weights, nodes, strict=True)
            }
            q0 = [data[2 * j] * Z**j * H ** (-j * (j + 1)) for j in range(n0 + 1)]
            q1 = [
                data[2 * j - 1] * (Z * H) ** j * H ** (-j * (j + 1)) / C
                for j in range(n1 + 1)
            ]
            q0 += [F(0)] * (max(n0, n1) - n0)
            q1 += [F(0)] * (max(n0, n1) - n1)
            bases.append((q0, q1, sum(q1) - sum(q0)))
        check('unequal nonzero evaluation constraint', bases[1][2] != 0)
        q0 = [
            bases[1][2] * a - bases[0][2] * b
            for a, b in zip(bases[0][0], bases[1][0], strict=True)
        ]
        q1 = [
            bases[1][2] * a - bases[0][2] * b
            for a, b in zip(bases[0][1], bases[1][1], strict=True)
        ]
        (a, b), error = pair(q0, q1, m, n0 + n1)
        return error - (abs(a) + 243 * abs(b)).bit_length()

    count = 0
    for n, expected, expected_pair in (
        ((3, -109, (2, 3)),)
        if quick
        else (
            (3, -109, (2, 3)),
            (4, -212, (2, 4)),
            (6, -529, (3, 6)),
            (8, -976, (4, 8)),
        )
    ):
        rows = []
        for smaller in sorted({0, 1, n // 2, n - 1, n}):
            for n0, n1 in sorted({(n, smaller), (smaller, n)}):
                for m in sorted({n + 1, 2 * n, 3 * n}):
                    margin = unequal(n0, n1, m)
                    check('unequal finite negative margin', margin < 0)
                    rows.append((margin, n0, n1, m))
        best = max(rows)
        check('unequal retained maximum', best == (expected, *expected_pair, n + 1))
        count += len(rows)
        print(f'unequal degrees max N={n}: {len(rows)} cases, best margin={best[0]}')
    check('unequal retained case count', count == (21 if quick else 102))

    # Reconstruct full evaluated content without a presumed factorization.
    for n in (2, 3) if quick else (2, 3, 4, 6, 8, 12):
        observed_fives = []
        for m in (n + 1, 2 * n, 3 * n):
            bases = []
            g = gaussian(2 * n + 1, H)
            for t in range(3):
                w = Z * H ** (2 * (m - t))
                q0 = [
                    -(H ** (m - t)) * g[2 * j + 1] * H ** (j * j) * w**j
                    for j in range(n + 1)
                ]
                q1 = [g[2 * j] * H ** (j * (j - 1)) * w**j / C for j in range(n + 1)]
                bases.append((q0, q1, sum(q1) - sum(q0)))
            pairs, content_bits, row_heights = [], [], []
            ak = 3 ** (8 * (2 * n + 1)) - 2 ** (8 * (2 * n + 1))
            for t in (0, 1):
                q0 = [
                    bases[2][2] * a - bases[t][2] * b
                    for a, b in zip(bases[t][0], bases[2][0], strict=True)
                ]
                q1 = [
                    bases[2][2] * a - bases[t][2] * b
                    for a, b in zip(bases[t][1], bases[2][1], strict=True)
                ]
                raw = [sum(coefficient(q0, q1, k) for k in range(m)), sum(q0)]
                values, _, content = primitive(raw)
                check('content nonzero evaluated pair', values and values[1] != 0)
                odd = content // (content & -content)
                check('finite Gaussian content divisor', odd % ak == 0)
                if t == 0:
                    check('finite extra content divisor', odd % (ak * 6817) == 0)
                observed_fives.append(valuation(odd // ak, 5))
                pairs.append(values)
                content_bits.append(odd.bit_length())
                row_heights.append(max(abs(v).bit_length() for v in values))
            matrix = fmpz_mat([[a, 243 * b] for a, b in pairs])
            hnf, transform = matrix.hnf(transform=True)
            check(
                'content image HNF witness',
                transform * matrix == hnf and abs(int(transform.det())) == 1,
            )
            result = character_minimum(
                [[int(hnf[i, j]) for j in range(2)] for i in range(2)], check
            )
            error = 8 * m * m + (32 * n + 1) * m + 16 * n * n - 6 * n - 9
            bank = bank_mod([j % 2 for j in range(6 * (m + 2 * n) + 50)], error + 1)
            check(
                'full-content original-bank errors',
                all((b * bank - a) % 2 ** (error + 1) == 2**error for a, b in pairs),
            )
            margin = error - result['norm'].bit_length()
            if m == 2 * n:
                check(
                    'finite pencil positive image margin',
                    margin == {2: 14, 3: 35, 4: 69, 6: 167, 8: 306, 12: 717}[n],
                )
            if n == 12 and m == 24:
                check(
                    'retained full contents and coordinate heights',
                    (content_bits, row_heights, error)
                    == ([367, 355], [20275, 19680], 16071),
                )
                check('retained kernel first Gauss row', result['basis'][0][0] % 3 == 0)
        check(
            'finite five-power base',
            min(observed_fives) == n + valuation(factorial(n), 5),
        )
    print('full evaluated contents and actual image margins reproduced')

    def nullspace(rows):
        matrix = fmpq_mat(
            [[fmpq(v.numerator, v.denominator) for v in row] for row in rows]
        )
        reduced, rank = matrix.rref()
        pivots = [
            next(j for j in range(matrix.ncols()) if reduced[i, j]) for i in range(rank)
        ]
        solutions = []
        for j in range(matrix.ncols()):
            if j in pivots:
                continue
            vector = [F(0)] * matrix.ncols()
            vector[j] = F(1)
            for i, pivot in enumerate(pivots):
                value = reduced[i, j]
                vector[pivot] = -F(int(value.numerator), int(value.denominator))
            check(
                'quadratic exact nullspace',
                all(
                    sum(x * y for x, y in zip(row, vector, strict=True)) == 0
                    for row in rows
                ),
            )
            solutions.append(vector)
        return solutions

    def quadratic(n, m, control=None):
        cancel = 2 * n + 1
        length = m + cancel + 6 * n + 40
        if control is not None:
            p, eta, depth, gap = control
            c = [
                F(243 * eta * (2**gap - 1), p**depth)
                * F(2 ** (depth + gap), p**depth) ** k
                for k in range(length)
            ]
        else:
            tape = [j % 2 for j in range(length + 4)]
            c = coefficients(tape, length)
            clocks = [valuation(value, 2) for value in c]
        powers = [
            c,
            [sum(c[j] * c[k - j] for j in range(k + 1)) for k in range(length)],
        ]
        rows = [
            [
                powers[i][k - j] if k >= j else F(0)
                for i in range(2)
                for j in range(n + 1)
            ]
            for k in range(m, m + cancel)
        ]
        solutions = nullspace(rows)
        check('quadratic declared nullity', len(solutions) == (6 if control else 1))
        results = []
        # The declared control experiment uses the first three canonical
        # RREF nullspace vectors, not the whole six-dimensional kernel.
        for vector in solutions[:3] if control else solutions:
            qs = [vector[: n + 1], vector[n + 1 :]]

            def product(k, multipliers=qs):
                return sum(
                    multipliers[i][j] * powers[i][k - j]
                    for i in range(2)
                    for j in range(min(n, k) + 1)
                )

            values = [-sum(product(k) for k in range(m))] + [sum(q) for q in qs]
            polynomial, scale, _ = primitive(
                [value * (-243) ** i for i, value in enumerate(values)]
            )
            check('quadratic nonzero evaluated polynomial', polynomial)
            if control is not None:
                check('quadratic actual cyclic root', sum(polynomial) == 0)
                results.append(None)
                continue
            check(
                'quadratic no residue root',
                all(
                    sum(value * r**i for i, value in enumerate(polynomial)) % 3 != 0
                    for r in range(3)
                ),
            )
            k0 = m + cancel
            while k0 < length and not product(k0):
                k0 += 1
            check('quadratic nonzero first remainder', k0 < length)
            error = valuation(scale * product(k0), 2)
            stop = None
            for k in range(k0 + 1, length):
                bounds = []
                for i in range(2):
                    degree = i + 1
                    for j in range(n + 1):
                        if qs[i][j]:
                            a, r = divmod(k - j, degree)
                            bounds.append(
                                valuation(scale * qs[i][j], 2)
                                + (degree - r) * clocks[a]
                                + r * clocks[a + 1]
                            )
                if min(bounds) > error:
                    stop = k
                    break
                value = product(k)
                check(
                    'quadratic finite omitted tail',
                    not value or valuation(scale * value, 2) > error,
                )
            # The balanced convolution lower bound increases with k-j.
            check('quadratic complete omitted tail', stop is not None and stop > n)
            modulus = 2 ** (error + 1)
            rho = -bank_mod(tape, error + 1) * pow(243, -1, modulus) % modulus
            check(
                'quadratic original reset-bank error',
                sum(value * pow(rho, i, modulus) for i, value in enumerate(polynomial))
                % modulus
                == 2**error,
            )
            height = sum(abs(value) for value in polynomial).bit_length()
            results.append((error - height, error, height, m))
        return results

    count, gains = 0, []
    for n in (1, 2) if quick else (1, 2, 3, 4, 6, 8):
        results = []
        for m in sorted({n + 1, 2 * n, 3 * n, 4 * n}):
            results += quadratic(n, m)
        count += len(results)
        gains += [
            (n, m, error, height) for margin, error, height, m in results if margin > 0
        ]
        best = max(results)
        check(
            'quadratic retained best margin',
            best[0] == {1: 6, 2: -28, 3: -138, 4: -328, 6: -1178, 8: -2717}[n],
        )
        if n > 1:
            check('quadratic retained best truncation', best[3] == n + 1)
        print(f'quadratic N={n}: {len(results)} cases, best margin={best[0]}')
    check('quadratic retained case count', count == (7 if quick else 23))
    check(
        'quadratic two finite positive gains',
        gains == [(1, 2, 67, 61), (1, 3, 101, 95)],
    )
    controls = sum(
        len(quadratic(3, 4, control))
        for control in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3))
    )
    check('quadratic nine cyclic controls', controls == 9)
    print('all nine nonzero cyclic-control polynomials vanish at the original bank one')
