"""Exact author evidence for L1053.

Checks the balanced (41,65) unit collapse, exact quotient/orbit coefficient identities on three specified words, and normalized integer norms for the negative 3x+1 and positive 5x+1 control cycles. Bareiss elimination uses exact integers. The proof, not this finite check, establishes the general norm interface.

Uses integers and fractions, the standard library, and tools.Checker.
Default coverage is full; expected runtime is seconds to a minute.
From the repository root: uv run --no-sync python wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface/evidence/main.py
The associated proof supplies every infinite reduction; these checks
alone do not establish an infinite theorem or independent verification.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    """Record obligations without optimization-sensitive asserts."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def data(word, multiplier=3, offset=1):
    rho = 0
    power = 1
    for e in word:
        rho = multiplier * rho + offset * power
        power <<= e
    return (rho, power - multiplier ** len(word))


def valuation2(value):
    value = Fraction(value)
    require(value, 'value')
    numerator = abs(value.numerator)
    denominator = value.denominator
    return (numerator & -numerator).bit_length() - (
        denominator & -denominator
    ).bit_length()


def alpha_shift(coefficients, exponent):
    k = len(coefficients)
    result = [Fraction(0)] * k
    for j, value in enumerate(coefficients):
        quotient, residue = divmod(j + exponent, k)
        result[residue] += value * Fraction(2) ** quotient
    return result


def normalize(coefficients):
    k = len(coefficients)
    v = min((k * valuation2(c) + j for j, c in enumerate(coefficients) if c))
    result = alpha_shift(coefficients, -v)
    require(
        all((c.denominator == 1 for c in result)),
        'all((c.denominator == 1 for c in result))',
    )
    result = [int(c) for c in result]
    require(result[0] % 2 == 1, 'result[0] % 2 == 1')
    return (result, v)


def shell(word):
    k, a = (len(word), sum(word))
    require(gcd(k, a) == 1, 'gcd(k, a) == 1')
    result = [Fraction(0)] * k
    prefix = 0
    for i, e in enumerate(word):
        quotient, residue = divmod(k * prefix - a * i, k)
        require(result[residue] == 0, 'result[residue] == 0')
        result[residue] = Fraction(2) ** quotient
        prefix += e
    return result


def bareiss(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    sign, previous = (1, 1)
    for k in range(n - 1):
        if a[k][k] == 0:
            target = next((j for j in range(k + 1, n) if a[j][k]), None)
            if target is None:
                return 0
            a[k], a[target] = (a[target], a[k])
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                require(numerator % previous == 0, 'numerator % previous == 0')
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def norm(coefficients):
    k = len(coefficients)
    columns = [alpha_shift(coefficients, j) for j in range(k)]
    require(
        all((c.denominator == 1 for col in columns for c in col)),
        'all((c.denominator == 1 for col in columns for c in col))',
    )
    return bareiss([[int(columns[j][i]) for j in range(k)] for i in range(k)])


def extended_gcd(a, b):
    if b == 0:
        return (a, 1, 0)
    d, x, y = extended_gcd(b, a % b)
    return (d, y, x - a // b * y)


def gamma_value(k, a, delta):
    d, u, v = extended_gcd(k, a)
    require(d == 1, 'd == 1')
    gamma = pow(2, u, delta) * pow(3, v, delta) % delta
    require(pow(gamma, k, delta) == 2 % delta, 'pow(gamma, k, delta) == 2 % delta')
    require(pow(gamma, a, delta) == 3 % delta, 'pow(gamma, a, delta) == 3 % delta')
    return gamma


def evaluate_mod(coefficients, gamma, delta):
    total = 0
    for value in reversed(coefficients):
        value = Fraction(value)
        total = (
            total * gamma + value.numerator * pow(value.denominator, -1, delta)
        ) % delta
    return total


def cycle_checks(word, show=True):
    k, a = (len(word), sum(word))
    rho, delta = data(word)
    require(gcd(k, a) == 1 and delta > 1, 'gcd(k, a) == 1 and delta > 1')
    gamma = gamma_value(k, a, delta)
    raw = shell(word)
    require(
        evaluate_mod(raw, gamma, delta) == rho * pow(3, 1 - k, delta) % delta,
        'evaluate_mod(raw, gamma, delta) == rho * pow(3, 1 - k, delta) % delta',
    )
    normalized, v = normalize(raw)
    nf = abs(norm(normalized))
    require(nf % 2 == 1, 'nf % 2 == 1')
    require(nf % gcd(rho, delta) == 0, 'nf % gcd(rho, delta) == 0')
    derivative = [x - y for x, y in zip(alpha_shift(normalized, 1), normalized)]
    derivative, dv = normalize(derivative)
    require(abs(norm(derivative)) == nf, 'abs(norm(derivative)) == nf')
    if show:
        print(
            {
                'word': word,
                'K': k,
                'A': a,
                'Delta': delta,
                'rho': rho,
                'gcd': gcd(rho, delta),
                'norm': nf,
                'norm_ge_Delta': nf >= delta,
                'derivative_l2': sum((x * x for x in derivative)),
                'derivative_terms': sum((bool(x) for x in derivative)),
            }
        )
    return (normalized, derivative, nf)


def norm_controls():
    cases = [
        (3, [1], -1),
        (3, [1, 2], -5),
        (3, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, [1, 1, 5], 13),
        (5, [1, 3, 3], 17),
    ]
    for multiplier, word, expected in cases:
        rho, delta = data(word, multiplier=multiplier)
        require(rho == expected * delta, 'rho == expected * delta')
        normalized, _ = normalize(shell(word))
        nf = abs(norm(normalized))
        require(nf % abs(delta) == 0, 'nf % abs(delta) == 0')
        print('norm control', multiplier, word, expected, 'Delta', delta, 'norm', nf)


def quotient_identity():
    for word in ([1, 1, 2, 2, 2], [3, 3, 3, 1, 1], [1, 1, 1, 2, 1, 1, 4]):
        k, a = (len(word), sum(word))
        p, shift = normalize(shell(word))
        numerator = [Fraction(0)] * k
        for t in range(k):
            term = alpha_shift(p, a * t)
            numerator = [x + 3 ** (k - 1 - t) * y for x, y in zip(numerator, term)]
        rho, delta = data(word)
        coefficient_orbit = [Fraction(0)] * k
        prefix = 0
        current = rho
        for i, e in enumerate(word):
            exponent = k * prefix - a * i - shift
            quotient, residue = divmod(exponent, k)
            coefficient_orbit[residue] = Fraction(2) ** quotient * current
            require(
                (3 * current + delta) % (1 << e) == 0,
                '(3 * current + delta) % (1 << e) == 0',
            )
            current = 3 * current + delta >> e
            prefix += e
        require(
            current == rho and numerator == coefficient_orbit,
            'current == rho and numerator == coefficient_orbit',
        )
    print('exact quotient/orbit coefficient identity checked')


def balanced_control():
    k, a = 41, 65
    word = [(i + 1) * a // k - i * a // k for i in range(k)]
    p, derivative, value = cycle_checks(word, show=False)
    require(p == [1] * k and value == 1, 'balanced norm and coefficients')
    require(derivative == [1] + [0] * (k - 1), 'balanced unit collapse')


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    balanced_control()
    norm_controls()
    quotient_identity()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
