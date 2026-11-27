"""Exact variable-window, finite-transport, and one-bit-defect checks."""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm

from flint import fmpq, fmpq_mat


def valuation(value, prime):
    value = F(value)
    if not value:
        raise ArithmeticError('valuation of zero')
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def fq(value):
    return fmpq(value.numerator, value.denominator)


def rational(value):
    return F(int(value.numerator), int(value.denominator))


def clocks(index):
    return 2 * index**2 + 8 * index, 2 * index**2 + 7 * index


def check_transport(checker, bits, coefficients, bank_mod, gaussian, quick=False):
    """Recompute the displayed finite witnesses; no asymptotic inference."""

    def check(label, condition):
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    @lru_cache(None)
    def affine_pair(m, n):
        q, z = F(16, 81), F(1024, 19683)
        gs = gaussian(n, q)
        qs = [(-1) ** j * q ** ((m - 1) * j) * gs[j] for j in range(n + 1)]

        def coefficient(k):
            return sum(
                qs[j] * q ** ((k - j) * (k - j - 1) // 2) for j in range(min(k, n) + 1)
            )

        for k in range(m, m + n):
            check('variable Gaussian cancellation', coefficient(k) == 0)
        J = 2 * (m * m + n * n - m + n) + 5 * (m - 1)
        E = 2 * m * m + 4 * m * n + 8 * m + 6 * n
        a = 3**J * sum(coefficient(k) * z**k for k in range(m))
        b = 3**J * sum(qs[j] * z**j for j in range(n + 1))
        check('variable pair integral', a.denominator == b.denominator == 1)
        a, b = int(a), int(b)
        t = m - n
        check('variable numerator three-unit', valuation(a, 3) == 0)
        check(
            'variable denominator content',
            valuation(b, 3) == 2 * t * (t - 1) + 5 * (t - 1),
        )
        check(
            'variable error formula',
            valuation(coefficient(m + n) * z ** (m + n), 2) == E,
        )
        common = gcd(a, b)
        return a // common, b // common, E

    def transported_pair(m, n, support):
        a, b, E = affine_pair(m, n)
        k, p = len(support), max(support, default=0)
        r = F(0)
        for j in range(p):
            T, U = clocks(j)
            count = sum(s <= j for s in support)
            r += (F(2, 3) ** count - F(2, 3) ** k) * F(2**T, 3**U)
        if p:
            R = 2 * p * (p - 1) + 5 * (p - 1) + k
            check('transport correction denominator', valuation(r, 3) == -R)
        numerator = F(2, 3) ** k * a + b * r
        L = numerator.denominator
        aa, bb = int(L * numerator), L * b
        common = gcd(aa, bb)
        check('least transport clearing is primitive', common == 1)
        if p:
            t = m - n
            delta = clocks(p - 1)[1] - clocks(t - 1)[1]
            expected = k + max(0, delta) - int(p == t)
            check('exact ternary transport resonance', L == 3**expected)
            check(
                'transport denominator lower bound',
                valuation(bb, 3) >= clocks(p - 1)[1] + k - 1,
            )
        return aa, bb, E, k, L

    def transport(m, n, support, full_bits):
        aa, bb, E, k, L = transported_pair(m, n, support)
        precision = E + k + 100
        error = (bb * bank_mod(full_bits, precision) - aa) % (1 << precision)
        return valuation(error, 2), max(abs(aa).bit_length(), abs(bb).bit_length()), L

    alternating = [j % 2 for j in range(128)]
    check(
        'alternating transported counterexample',
        transport(2, 1, [1], alternating) == (39, 21, 1),
    )
    for m, n, next_support in ((9, 8, 15), (21, 11, 30)):
        for support in ([], [j for j in range(1, next_support) if bits[j]]):
            aa, bb, E, k, _ = transported_pair(m, n, support)
            check('dyadic resonance clock equality', E == clocks(next_support)[0])
            tape = list(bits)
            tape[next_support] = 1
            for j in range(next_support):
                tape[j] = int(j in support)
            precision = E + k + 20
            error = (bb * bank_mod(tape, precision) - aa) % (1 << precision)
            check(
                'exact dyadic transport resonance',
                valuation(error, 2) == E + k + 1 + n % 2,
            )
        print(f'dyadic resonance m={m}, n={n}: bonus={1 + n % 2}')
    for n in (4,) if quick else (2, 4, 6, 8):
        support = [n]
        tape = [int(j == n) for j in range(128)]
        E, H, L = transport(2 * n, n, support, tape)
        check('resonant transport normalization', L == 1)
        check('resonant transport valuation', E == 16 * n * n + 22 * n + 1)
        print(
            f'transport n={n}, support={support}: valuation={E}, height_bits={H}, clearing={L}'
        )
        transported_pair(2 * n, n, [j for j in range(1, n) if bits[j]] + [n])

    check('sparse support positive quadratic coefficient', 2**435 > 3**274)
    check('multiplier five does not meet comparison', 2**435 < 5**274)
    for p in (8,) if quick else (8, 16):
        n = 7 * p // 8
        # A periodic support gap of the indicated size is not presumed:
        # these are finite witnesses for the transport formula only.
        tape = [int(j in (p, 21 * p // 8)) for j in range(128)]
        E, H, _ = transport(p + n, n, [p], tape)
        check('sparse transport strict finite gain', E > H)

    def direct(tape, m, n):
        cs = coefficients(tape, m + n + 2)
        matrix = fmpq_mat(
            [[fq(cs[k - j]) for j in range(1, n + 1)] for k in range(m, m + n)]
        )
        rhs = fmpq_mat([[-fq(cs[k])] for k in range(m, m + n)])
        solution = matrix.solve(rhs)
        qs = [F(1)] + [rational(solution[j, 0]) for j in range(n)]

        def product(k):
            return sum(qs[j] * cs[k - j] for j in range(min(k, n) + 1))

        for k in range(m, m + n):
            check('variable perturbed cancellation', product(k) == 0)
        a, b = sum(product(k) for k in range(m)), sum(qs)
        L = lcm(a.denominator, b.denominator)
        a, b = int(L * a), int(L * b)
        common = gcd(a, b)
        a, b = a // common, b // common
        H = max(abs(a).bit_length(), abs(b).bit_length())
        precision = max(H + 100, 8 * (m + n + 5) ** 2)
        error = (b * bank_mod(tape, precision) - a) % (1 << precision)
        E = valuation(error, 2)
        return E - H, m, E, H

    expected = {
        ('alternating', 4): (14, 9, 411, 397),
        ('alternating', 6): (-45, 11, 642, 687),
        ('alternating', 8): (-176, 15, 1114, 1290),
        ('binary', 4): (10, 9, 411, 401),
        ('binary', 6): (-144, 12, 722, 866),
        ('binary', 8): (-434, 15, 1116, 1550),
    }
    for name, tape in (('alternating', alternating), ('binary', bits)):
        for n in (4,) if quick else (4, 6, 8):
            rows = [direct(tape, m, n) for m in range(n + 1, 3 * n + 1)]
            best = max(rows)
            check(f'variable window maximum {name}/{n}', best == expected[name, n])
            print(f'variable window {name}, n={n}: best (margin,m,error,height)={best}')

    def unit_det(tape, m, n):
        cs = coefficients(tape, m + n + 2)
        matrix = fmpq_mat(
            [[fq(cs[k - j]) for j in range(1, n + 1)] for k in range(m, m + n)]
        )
        det = rational(matrix.det())
        unit = det * F(2) ** (-valuation(det, 2)) * F(3) ** (-valuation(det, 3))
        check('normalized determinant integer', unit.denominator == 1)
        return abs(unit.numerator)

    for n in (4,) if quick else (4, 6, 8):
        m, q = 2 * n, F(16, 81)
        for p in (n, n + 1, 2 * n, 3 * n - 1, 3 * n):
            defect = fmpq_mat(
                [
                    [
                        fq(q ** (-k * j) / 2 if k - j < p <= k else F(0))
                        for j in range(1, n + 1)
                    ]
                    for k in range(m, m + n)
                ]
            )
            check('one-bit defect rank', defect.rref()[1] == max(0, n - abs(p - m)))
        base = unit_det([0] * 128, m, n)
        changed = unit_det([int(j == m) for j in range(128)], m, n)
        observed = (
            base.bit_length(),
            changed.bit_length(),
            gcd(base, changed).bit_length(),
        )
        check(
            'central defect common content',
            observed == {4: (63, 66, 1), 6: (221, 226, 5), 8: (530, 538, 1)}[n],
        )
        print(f'central defect n={n}: (base,changed,gcd) bit lengths={observed}')
