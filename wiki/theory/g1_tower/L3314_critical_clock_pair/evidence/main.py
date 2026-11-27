"""Exact author checks of L3314's original-bank cancellation.

The full finite domain is j=5,...,64 and j=96,128. No quick mode,
cached input or floating point guard is used. Infinite conclusions
require the written proof. Runtime is a few seconds.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
XI = F(2, 3)


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def p(j):
    return j * (j + 13) // 2


def clock(j):
    return (3 ** p(j)).bit_length() - 1 - p(j) - 2 * j


def gap(j):
    return clock(j + 1) - clock(j)


def coefficient(j):
    return (2 ** gap(j) - 1) * 2 ** clock(j)


def order_two(x):
    require(x != 0, 'valuation input nonzero')
    return (abs(x) & -abs(x)).bit_length() - 1


def case(j):
    s, degree, contact = j + 6, p(j - 1) + 1, p(j) + j + 6
    n = degree + 6
    b0 = 2 ** gap(j - 1) - 1
    b1 = -(2 ** gap(j - 1)) * (2 ** gap(j) - 1)
    denominator = {0: b0, s: b1}
    product = {}
    for k in range(j + 4):
        for shift, value in denominator.items():
            index = p(k) + shift
            product[index] = product.get(index, 0) + value * coefficient(k)
    numerator = {k: a for k, a in product.items() if k <= degree and a}
    require(max(numerator) == degree, 'exact numerator degree')
    require(s <= degree, 'denominator degree allowed')
    require(product[p(j)] == 0, 'future coefficient canceled')
    require(
        all(not a for k, a in product.items() if degree < k < contact),
        'all intervening coefficients vanish',
    )
    require(product[contact] != 0 and contact == p(j + 1) - 1, 'exact contact')
    bv = sum((a * XI**k for k, a in denominator.items()), F(0))
    av = sum((a * XI**k for k, a in numerator.items()), F(0))
    partial = sum((coefficient(k) * XI ** p(k) for k in range(j - 1)), F(0))
    require(
        av == bv * partial + b0 * coefficient(j - 1) * XI ** p(j - 1),
        'positive finite-sum identity',
    )
    ratio = F(coefficient(j), coefficient(j - 1)) * XI**s
    require(gap(j - 1) >= 3 and ratio < F(6, 7), 'decreasing weighted terms')
    require(bv > F(b0, 7) and av > 0, 'positive real image')
    require(
        coefficient(j) * XI ** p(j) < F(2187, 512) * F(3, 8) ** j,
        'geometric majorant at the boundary',
    )
    u = sum(a * 2**k * 3 ** (n - k) for k, a in denominator.items())
    v = sum(a * 2 ** (k + 6) * 3 ** (degree - k) for k, a in numerator.items())
    price = sum(abs(a) * 2**k * 3 ** (n - k) for k, a in denominator.items())
    price += sum(abs(a) * 2 ** (k + 6) * 3 ** (degree - k) for k, a in numerator.items())
    require(u == 3**n * bv and v == 2**6 * 3**degree * av, 'original clearing')
    require(u > 0 and v > 0 and u + v <= price, 'same positive-bank form')
    valuation = 6 + min(
        contact + clock(j) + gap(j - 1), p(j + 1) + clock(j + 1)
    )
    require(
        min(k + order_two(a) + 6 for k, a in product.items() if k > degree and a)
        >= valuation,
        'all reconstructed tail terms respect the valuation',
    )
    require(price < 3**n * 2 ** (gap(j - 1) + 2), 'complete coefficient price bound')
    require(2 ** (2 * valuation) > price**2 * 2 ** (j + 10), 'saving exceeds j/2+5')


def controls():
    # For seed seven, form the full original source, not a tail-bank replacement.
    source = [0] * 65
    x, odd, even = 7, 0, 0
    while odd < len(source):
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            source[odd] += 2**even
            x //= 2
            even += 1
    numerator = [source[k] - (2 * source[k - 1] if k else 0) for k in range(65)]
    degree = max(k for k, a in enumerate(numerator) if a)
    require(degree < 16, 'seed-seven exact rational numerator range')
    u = 3**degree - 2 * 2 * 3 ** (degree - 1)
    v = sum(a * 2**k * 3 ** (degree - k) for k, a in enumerate(numerator[: degree + 1]))
    require(u != 0 and 8 * u + v == 0, 'seed-seven original root retained')
    # Minus-three: Phi=1/(1-2Z^2), original shift two.
    u, v = 9 - 2 * 4, 4
    require(u > 0 and v > 0 and 4 * u - v == 0, 'minus-sign cyclic root retained')
    # Plus-five: Phi=7/(1-8Z^2), evaluated at 2/5.
    u, v = 25 - 8 * 4, 7 * 4
    require(4 * u + v == 0, 'plus-five cyclic root retained')
    require(8 * F(2, 5) ** 2 > 1, 'plus-five decreasing-term hypothesis fails')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for j in [*range(5, 65), 96, 128]:
        case(j)
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
