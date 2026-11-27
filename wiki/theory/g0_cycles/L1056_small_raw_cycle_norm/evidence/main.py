"""Exact author evidence for L1056.

Recomputes the complete (61,97) word, conductor, numerator, gcd, exact odd norm before and after a unit transform, rational cyclic bounds, level decoration, 21-term support, and sample integer monomial correction controls. The proof extends the support and multiplicativity conclusions to arbitrary coefficients; the samples alone do not establish those universal statements.

Uses integers and fractions, the standard library, and tools.Checker.
Default coverage is full; expected runtime is seconds to a minute.
From the repository root: uv run --no-sync python wiki/theory/g0_cycles/L1056_small_raw_cycle_norm/evidence/main.py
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


def primitive(word):
    pi = [0] * len(word)
    for i in range(1, len(word)):
        j = pi[i - 1]
        while j and word[i] != word[j]:
            j = pi[j - 1]
        if word[i] == word[j]:
            j += 1
        pi[i] = j
    period = len(word) - pi[-1]
    return period == len(word) or len(word) % period != 0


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


def multiplicative_counterexample():
    word = [
        1,
        2,
        1,
        2,
        2,
        1,
        2,
        1,
        2,
        1,
        2,
        2,
        2,
        1,
        2,
        2,
        1,
        1,
        2,
        1,
        2,
        2,
        2,
        1,
        2,
        1,
        2,
        2,
        1,
        2,
        1,
        2,
        2,
        1,
        1,
        2,
        1,
        3,
        1,
        1,
        2,
        1,
        2,
        2,
        1,
        2,
        1,
        2,
        2,
        1,
        2,
        2,
        1,
        1,
        2,
        2,
        2,
        1,
        2,
        2,
        1,
    ]
    k, a = (len(word), sum(word))
    require(
        (k, a) == (61, 97) and primitive(word), '(k, a) == (61, 97) and primitive(word)'
    )
    rho, delta = data(word)
    require(
        rho == 2652452537590595843768498026207, 'rho == 2652452537590595843768498026207'
    )
    require(
        delta == 31282850202880064644204601069, 'delta == 31282850202880064644204601069'
    )
    require(
        0 < delta < 3**k and gcd(rho, delta) == 1,
        '0 < delta < 3 ** k and gcd(rho, delta) == 1',
    )
    normalized, derivative, nf = cycle_checks(word, show=False)
    require(
        nf == 8410066209171275866270308341683 > delta,
        'nf == 8410066209171275866270308341683 > delta',
    )
    current = rho
    lo = hi = current
    max_one_run = one_run = 0
    for e in word + word:
        lo, hi = (min(lo, current), max(hi, current))
        one_run = one_run + 1 if e == 1 else 0
        max_one_run = max(max_one_run, one_run)
        require(
            (3 * current + delta) % (1 << e) == 0,
            '(3 * current + delta) % (1 << e) == 0',
        )
        current = 3 * current + delta >> e
    require(
        current == rho and lo > 16 * delta and (hi < 16 * lo),
        'current == rho and lo > 16 * delta and (hi < 16 * lo)',
    )
    require(max_one_run <= 2, 'max_one_run <= 2')
    prefix = 0
    bits = []
    for i, e in enumerate(word):
        bits.append(prefix - i * a // k)
        prefix += e
    require(set(bits) == {0, 1}, 'set(bits) == {0, 1}')
    require(
        sum((x * x for x in derivative)) == 21, 'sum((x * x for x in derivative)) == 21'
    )
    require(nf % 3 != 0, 'nf % 3 != 0')
    b = a - k
    for j in range(k):
        column = [Fraction(0)] * k
        column[j] = -3
        shifted = alpha_shift([Fraction(int(i == j)) for i in range(k)], b)
        column = [x + 2 * y for x, y in zip(column, shifted)]
        require(
            sum((bool(x) for x in column)) == 2, 'sum((bool(x) for x in column)) == 2'
        )
        for coefficient in (-5, -2, -1, 1, 2, 5):
            changed = [x + coefficient * y for x, y in zip(derivative, column)]
            require(
                all((x * x >= y * y for x, y in zip(changed, derivative))),
                'all((x * x >= y * y for x, y in zip(changed, derivative)))',
            )
            require(changed != derivative, 'changed != derivative')
    print(
        'multiplicative norm counterexample',
        {
            'minimum_floor': lo // delta,
            'maximum_floor': hi // delta,
            'max_one_run': max_one_run,
            'level_one_positions': [i for i, b in enumerate(bits) if b],
            'normalized_coefficients': normalized,
            'normalized_derivative': derivative,
            'norm': nf,
            'Delta': delta,
        },
    )
    require(lo > 56 * delta and hi < 158 * delta, 'rational orbit interval (56,158)')
    require(
        sum((bool(c) for c in derivative)) == 21
        and all((abs(c) <= 1 for c in derivative)),
        '21 ternary derivative coefficients',
    )


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    multiplicative_counterexample()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
