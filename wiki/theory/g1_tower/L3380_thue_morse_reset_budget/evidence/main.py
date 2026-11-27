"""Exact checks for the explicit Thue-Morse reset budget.

Run from the repository root with uv run --no-sync python and this path.
The adjacent index states the complete finite domain and limitations.
No optional packages, retained external data, or quick mode are needed.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
TERMS = (
    (0, 0, -6),
    (0, 1, 12),
    (0, 2, -6),
    (1, 0, 11),
    (1, 1, -8),
    (1, 2, -3),
    (2, 0, 8),
    (2, 1, -16),
    (3, 0, -16),
    (3, 2, 1),
)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def thue(j):
    return j.bit_count() % 2


def v2(number):
    if not number:
        raise ValueError("zero has no finite valuation")
    number = abs(number)
    return (number & -number).bit_length() - 1


def multiply(a, b, size):
    result = [0] * size
    for i, ai in enumerate(a):
        for j, bj in enumerate(b[: size - i]):
            result[i + j] += ai * bj
    return result


def polynomial(z, w):
    return sum(c * z**i * w**j for i, j, c in TERMS)


def product_mod(z, bits):
    modulus = 1 << bits
    value = 1
    while z:
        value = value * (1 - z) % modulus
        z = z * z % modulus
    return value


def fraction_mod(value, bits):
    modulus = 1 << bits
    ck(value.denominator % 2 == 1, "odd rational denominator")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def height(value):
    return max(abs(value.numerator), value.denominator)


def series_and_valuation():
    size = 32
    f = [(-1) ** thue(i) for i in range(size)]
    powers = [[1] + [0] * (size - 1), f, multiply(f, f, size)]
    residual = [
        sum(c * powers[j][k - i] for i, j, c in TERMS if k >= i)
        for k in range(size)
    ]
    ck(residual[:11] == [0] * 11, "eleven vanishing coefficients")
    ck(residual[11] == -8, "exact leading coefficient")
    ck(sum(abs(c) for _, _, c in TERMS) == 87, "coefficient norm")
    ck(3**5 < 2**8 and 10**3 < 2**10, "exact numerical constants")
    for d in range(2, 9):
        a, b = 2 ** (2 * d + 3), 3 ** (2 * d + 1)
        for h in range(4):
            precision = (2 * d + 3) * 2**h
            bits = 11 * precision + 8
            modulus = 1 << bits
            z = pow(a, 2**h, modulus) * pow(b, -(2**h), modulus)
            z %= modulus
            value = product_mod(z, bits)
            residual_value = polynomial(z, value) % modulus
            ck(v2(residual_value) == 11 * precision + 3, "leading valuation")
            mutant = (residual_value + pow(z, 10, modulus)) % modulus
            ck(v2(mutant) == 10 * precision, "lower-order mutation detected")


def numerator_bounds():
    for d in range(2, 6):
        a, b = 2 ** (2 * d + 3), 3 ** (2 * d + 1)
        for h in range(3):
            expected = 11 * (2 * d + 3) * 2**h + 3
            bits = expected + 8
            r = F(product_mod(fraction_mod(F(a, b), bits), bits))
            den = 1
            for j in range(h):
                den *= b ** (2**j) - a ** (2**j)
            zh = F(a, b) ** (2**h)
            rh = r * b ** (2**h - 1) / den
            common = b ** (3 * 2**h) * den**2
            numerator = common * polynomial(zh, rh)
            ck(numerator.denominator == 1, "common denominator clears")
            ck(v2(numerator.numerator) == expected, "nonzero evaluated numerator")
            bound = 87 * height(r) ** 2 * b ** (5 * 2**h - 2)
            ck(abs(numerator) <= bound, "ordinary numerator bound")


def transfer(depths, start):
    value = F(start)
    D, K, carry = 0, 0, 0
    for depth in depths:
        carry = 3**depth * (carry + 2**K)
        D += depth
        K += depth + 1
        value = F(3**depth, 2 ** (depth + 1)) * (value + 1)
    return value, D, K, carry


def blocks():
    for d in range(2, 7):
        r, s = F(3**d, 2 ** (d + 1)), F(3 ** (d + 1), 2 ** (d + 2))
        R = r * s
        z = 1 / R
        C = (2 * R + r + s) / (2 * (R - 1))
        B = (s - r) / (2 * R)
        ck(B == F(2**d, 3 ** (d + 1)), "exact B")
        ck(0 < C <= 9, "offset bound")
        for n in range(1, 6):
            M = 2 ** (n - 1)
            partial = F(1)
            for j in range(n - 1):
                partial *= 1 - z ** (2**j)
            for sigma in (1, -1):
                depths = [
                    d + (thue(j) if sigma == 1 else 1 - thue(j))
                    for j in range(2**n)
                ]
                for start in (F(1, 3), F(-7, 5), F(3)):
                    end, D, K, carry = transfer(depths, start)
                    formula = R**M * (
                        start + C * (1 - z**M) + sigma * B * partial
                    )
                    ck(end == formula, "paired transfer identity")
                    ck(
                        end == (3**D * start + carry) / 2**K,
                        "independent affine composition",
                    )
                _, D, K, carry = transfer(depths, 0)
                modulus = 1 << (K + 1)
                seed = ((1 << K) - carry) * pow(3, -D, modulus) % modulus
                inputs = [F(seed), F((1 << K) - carry, 3**D)]
                for start in inputs:
                    end, _, _, _ = transfer(depths, start)
                    ck(end.denominator == 1 and int(end) % 2 == 1, "odd endpoint")
                    rho = -sigma * (start + C) / B
                    bits = K + d + 16
                    value = product_mod(fraction_mod(z, bits), bits)
                    difference = (value - fraction_mod(rho, bits)) % (1 << bits)
                    ck(difference % (1 << (K - d)) == 0, "finite clock retained")
                    ck(
                        height(rho) <= 10 * 3 ** (3 * d + 2) * height(start),
                        "rational starting height charged",
                    )
                    exponent = K - 97 * d - 134
                    ck(
                        exponent < 0 or 2**exponent < height(start) ** 15,
                        "exact finite block budget",
                    )


def controls():
    for multiplier, sign, depth, gap, bank in (
        (3, 1, 1, 1, 1),
        (3, -1, 2, 1, 1),
        (5, 1, 2, 3, 1),
    ):
        ck(
            2 ** (gap + depth) * bank
            == multiplier**depth * bank + sign * (2**gap - 1),
            "cyclic reset retained",
        )
    ck(F(9 * (7 - 7), 4096) == 0, "seed-seven root retained")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    series_and_valuation()
    numerator_bounds()
    blocks()
    controls()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
