"""Exact finite regressions for the formal-constant palette obstruction."""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(value, odd):
    return (3 * value + 1) / 2 if odd else value / 2


def residue(word):
    a, b, r, modulus = 1, 0, 0, 1
    for letter in word:
        odd = letter == "O"
        lift = (int(odd) - b) % 2
        r += modulus * lift
        b += a * lift
        if odd:
            a, b = 3 * a, 3 * b + 1
        b //= 2
        modulus *= 2
    return r, modulus


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    cases = [(0, "EOOO", Fraction(-151, 16)),
             (1, "OOO", Fraction(-85, 4)),
             (2, "OEEOOOO", Fraction(-275, 32))]
    for s, prefix, endpoint in cases:
        b = Fraction(-7)
        for letter in prefix:
            b = step(b, letter == "O")
            check(b < -1, "strict prefix constant")
        check(b == endpoint <= -7, "exact prefix endpoint")
        seen = set()
        for blocks in product(("OEO", "OOE"), repeat=6):
            word = prefix + "".join(blocks)
            x, modulus = residue(word)
            check((x + 7) % 2**s == 0, "source scaling integral")
            z = (x + 7) // 2**s
            check(z % 2 == 1, "odd parameter")
            seen.add(z % (modulus // 2**s))
            z += modulus // 2**s
            a, b = Fraction(2**s), Fraction(-7)
            value = Fraction(2**s * z - 7)
            for letter in word:
                odd = letter == "O"
                check(value.denominator == 1 and
                      (value.numerator % 2 == 1) == odd,
                      "native positive lift")
                value = step(value, odd)
                a *= Fraction(3 if odd else 1, 2)
                b = step(b, odd)
                check(value == a * z + b and value > 0 and b < -1,
                      "affine identity and strict separation")
        check(len(seen) == 64, "distinct six-block cylinders")
    for word in product((False, True), repeat=10):
        b = Fraction(-1)
        for odd in word:
            b = step(b, odd)
            check(b >= -1, "minus-one companion interval")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
