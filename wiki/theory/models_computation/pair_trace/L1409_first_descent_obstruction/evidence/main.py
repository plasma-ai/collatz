"""Exact finite certificates for L1409's first-descent construction.

Checks the specified positive witnesses, not the infinite theorem.
All inputs are below; no files, floating logarithms or external data.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def valuation(x, prime):
    if x <= 0:
        raise ValueError("valuation requires a positive integer")
    count = 0
    while x % prime == 0:
        x //= prime
        count += 1
    return count


def witness(length, check):
    counts = [0]
    odd_count = 0
    for j in range(1, length + 1):
        while 3**odd_count < 2**j:
            odd_count += 1
        counts.append(odd_count)
    check.check(f"last two ceiling increments {length}",
                counts[-1] == counts[-2] + 1 == counts[-3] + 2)
    counts[-1] -= 1
    word = [counts[j + 1] - counts[j] for j in range(length)]
    check.check(f"word endpoints {length}",
                word[:3] == [1, 1, 0] and word[-2:] == [1, 0]
                and set(word) <= {0, 1})
    residue = intercept = odd_count = 0
    for j, bit in enumerate(word):
        numerator = 3**odd_count * residue + intercept
        if numerator % 2**j:
            raise ValueError("invalid partial parity residue")
        if (numerator // 2**j) % 2 != bit:
            residue += 2**j
        intercept = 3 * intercept + 2**j if bit else intercept
        odd_count += bit
    divisor = 2**length - 3**odd_count
    if divisor <= 0:
        raise ValueError("last prefix is not contracting")
    threshold = intercept // divisor + 1
    k0 = max(0, (threshold - residue + 2**length - 1) // 2**length)
    for k in range(k0, k0 + 6):
        m = residue + 2**length * k
        numerator = 3**odd_count * m + intercept
        if numerator % 2**length:
            raise ValueError("final affine image is not integral")
        y = numerator // 2**length
        if y % 2 == 0 and (m + 1) % 3 != 0:
            break
    else:
        raise ValueError("modulo-six choice unavailable")
    check.check(f"positive size bounds {length}", 1 <= y < m < 3 * y and m < 4**length)
    check.check(f"fixed valuation pairs {length}",
                (valuation(m + 1, 2), valuation(m + 1, 3),
                 valuation(y + 1, 2), valuation(y + 1, 3)) == (2, 0, 0, 0))
    x = m
    for j, bit in enumerate(word):
        check.check(f"proper prefix {length} {j}",
                    (x == m if j == 0 else x > m) and x % 2 == bit)
        check.check(f"expanding affine prefix {length} {j}", 3**counts[j] >= 2**j)
        x = step(x)
    check.check(f"first landing {length}", x == y)
    check.check(f"intercept bound {length}", 3 * intercept <= length * 3**odd_count)
    tax = Fraction(2 * odd_count - length, 2)
    print("length", length, "odds", odd_count, "centered count", tax,
          "initial bits", m.bit_length())
    return odd_count, tax


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    brackets = ((5, 8, 7, 11), (41, 65, 53, 84), (306, 485, 359, 569))
    for a, b, c, d in brackets:
        check.check(f"one-sided rational certificate {b}",
                    b * c - a * d == 1 and d > b
                    and 3**a < 2**b and 3**c > 2**d)
        odds, tax = witness(b, check)
        check.check(f"approximant matches word {b}", odds == a)
        check.check(f"centered count {b}", tax == Fraction(2 * a - b, 2))
    for length in (13, 21, 51, 100, 254, 501, 1002, 2002):
        witness(length, check)
    print("Finite exact witnesses passed; the infinite conclusion uses the written proof.")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
