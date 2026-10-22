"""Finite exact evidence for L827, from the repository root.

uv run --no-sync python \
wiki/theory/g1_tower/L827_positive_anchor_backtrace_bound/evidence/main.py

Enumerate all 2047 words of lengths 0..10, four positive (alpha,beta)
pairs and n=k*3^a for k in {1,2,5}. Check each integral inverse by
actual forward iteration. Default and --quick have the same coverage,
within a few seconds. Dependencies: stdlib and tools; no files written.
This does not test the infinite H1 predicate or prove its exclusion.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def carry(word: tuple[int, ...]) -> int:
    value = 0
    for i, bit in enumerate(word):
        value = 3**bit * value + bit * 2**i
    return value


def iterate(n: int, length: int) -> tuple[int, tuple[int, ...]]:
    bits = []
    for _ in range(length):
        bit = n % 2
        bits.append(bit)
        n = (3 * n + 1) // 2 if bit else n // 2
    return n, tuple(bits)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    words = 0
    integral_cases = 0
    anchor_ok = guards_ok = bound_ok = identities_ok = True
    for length in range(11):
        for word in product((0, 1), repeat=length):
            words += 1
            ones = sum(word)
            modulus = 3**ones
            c = carry(word)
            for alpha, beta in ((2, 1), (4, 1), (3, 2), (5, 5)):
                numerator = 2**length * beta - c
                for k in (1, 2, 5):
                    n = k * modulus
                    full = 2**length * (alpha * n + beta) - c
                    identities_ok &= (full % modulus == numerator % modulus)
                    if full % modulus:
                        continue
                    integral_cases += 1
                    r = numerator // modulus
                    z = full // modulus
                    anchor_ok &= r >= 1 and numerator % modulus == 0
                    if r < 1 or z < 1:
                        guards_ok = False
                    else:
                        guards_ok &= iterate(r, length) == (beta, word)
                        guards_ok &= iterate(z, length) == (
                            alpha * n + beta, word)
                    bound_ok &= beta * (z - 1) >= alpha * n and z > n
                    if (alpha, beta) == (2, 1):
                        bound_ok &= z >= 2 * n + 1

    checks.check('all words of lengths zero through ten', words == 2047)
    checks.check('anchor integrality is the same congruence', identities_ok)
    checks.check('every integral anchor is positive', anchor_ok)
    checks.check('actual parity and endpoint for every integral case', guards_ok)
    checks.check('positive-anchor inequalities in the full finite grid', bound_ok)
    checks.check('empty word attains the companion bound',
                 iterate(19, 0) == (19, ()) and 19 == 2 * 9 + 1)
    checks.check('nonempty anchor witness',
                 carry((1, 0)) == 1
                 and iterate(1, 2) == (1, (1, 0))
                 and iterate(9, 2) == (7, (1, 0)))
    checks.check('alpha below beta defeats the no-lowering corollary',
                 9 % 3 == 0 and iterate(7, 1) == (11, (1,))
                 and 7 < 9)

    n = 492783
    z = 389359
    word = (1, 1, 1, 1, 0)
    checks.check('larger odd depth permits the named smaller predecessor',
                 n % 3 == 0 and n % 9 != 0 and z < n
                 and iterate(z, 5) == (2 * n + 1, word))
    checks.check('negative-carrier control fails the positive conclusion',
                 (3 * 7 - 1) // 2 == 10 and 10 == 9 + 1
                 and 9 % 3 == 0 and 7 < 9)
    print(f'Integral grid cases checked: {integral_cases}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
