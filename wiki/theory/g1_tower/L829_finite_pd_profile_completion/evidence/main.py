"""Finite evidence for the positive pd-profile completion.

From the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L829_finite_pd_profile_completion/evidence/main.py

Domain: every binary word of length 3..10 beginning with 1 and having
at least three ones (968 words). Exact integers; stdlib and tools only.
Every branch is checked, and pd is compared against a second finite orbit
calculation whose cutoff has a uniform infinite-tail proof. The universal
claim rests on the written proof. No convergence or H1 test is made.
Default and --quick agree; a few seconds expected; no files written.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def depth(n: int) -> int:
    return ((n + 1) & -(n + 1)).bit_length() - 1


def carry(word: str) -> int:
    value = 0
    for i, bit in enumerate(map(int, word)):
        value = 3**bit * value + bit * 2**i
    return value


def finite_pd(scores: list[int]) -> list[int]:
    maximum = scores[-1]
    result = []
    for i in reversed(range(len(scores))):
        if scores[i] >= maximum:
            result.append(i)
        maximum = max(maximum, scores[i])
    return list(reversed(result))


def check_profiles(checks: Checker) -> None:
    guards_ok = height_ok = tail_ok = inventory_ok = True
    count = 0
    for length in range(3, 11):
        for tail in product('01', repeat=length - 1):
            prefix = '1' + ''.join(tail)
            ones = prefix.count('1')
            if ones < 3:
                continue
            count += 1
            padding = 3 * ones
            total = length + padding
            cp = carry(prefix)
            modulus = 1 << total
            n = -cp * pow(3**ones, -1, modulus) % modulus
            guards_ok &= 0 < n < modulus
            value = n
            for bit in prefix + '0' * padding:
                guards_ok &= value % 2 == int(bit)
                value = step(value)
            q = value
            height_ok &= (
                q * modulus == 3**ones * n + cp
                and 1 <= q <= 3**ones and total <= 4 * length
            )
            tail_ok &= (
                (q + 1)**3 <= 8 * 27**ones
                and (q + 1)**3 < 1 << (2 * padding)
            )

            # First inventory: the declared finite word, terminated by zero.
            depths = [0] * (length + 1)
            for i in reversed(range(length)):
                depths[i] = depths[i + 1] + 1 if prefix[i] == '1' else 0
            predicted = finite_pd([3 * d - 2 * i for i, d in enumerate(depths)])

            # Second inventory: actual states, with a different certified tail.
            # Beyond N=20(M+L), the bound is <2^(-M-4L)<2^(-2L).
            cutoff = 20 * (total + length)
            value = n
            scores = []
            for i in range(cutoff + 1):
                scores.append(3 * depth(value) - 2 * i)
                value = step(value)
            observed = [i for i in finite_pd(scores) if i <= length]
            inventory_ok &= predicted == observed and length in observed

    checks.check('all 968 prescribed words checked', count == 968)
    checks.check('positive seeds and every actual parity guard', guards_ok)
    checks.check('exact endpoint and four-times length bound', height_ok)
    checks.check('endpoint inequality for the whole infinite future', tail_ok)
    checks.check('finite profiles match the independent cutoff calculation', inventory_ok)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    checks.check('uniform global-cutoff inequality', 27**20 < 2**96)
    checks.check('minimum allowed one-count makes the tail strict', 8 * 27**3 < 64**3)
    check_profiles(checks)
    value = 7
    word = ''
    for _ in range(3):
        word += str(value % 2)
        value = step(value)
    checks.check(
        'an unpadded zero need not be pd',
        word == '111' and value == 26 and depth(value) == 0
        and 3 * depth(step(value)) > 2,
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
