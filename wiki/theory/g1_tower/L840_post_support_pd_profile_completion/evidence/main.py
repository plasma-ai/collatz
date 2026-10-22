"""Exact post-support realization of finite pd profiles.

From the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L840_post_support_pd_profile_completion/evidence/main.py

Domain: every Boolean word beginning with one of lengths 1 through 8
(255 words), plus the staircases with parameters (a,N)=(3,7),(10,10).
Exact integers; stdlib and tools only. No orbit cutoff certifies pd:
the proof's whole-future inequality is checked at its finite endpoint.
Default and --quick have identical scope. Expected runtime: seconds.
No files are written. Universal quantifiers rest on the written proof.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser

EXPONENTS = {
    1: (2, 4), 2: (3, 7), 4: (2, 6),
    5: (3, 5), 7: (4, 6), 8: (5, 7),
}


def step(value: int) -> int:
    return (3 * value + 1) // 2 if value % 2 else value // 2


def depth(value: int) -> int:
    return ((value + 1) & -(value + 1)).bit_length() - 1


def construct(word: str) -> tuple[int, int, int, int, list[int], int, int]:
    ones = word.count('1')
    padding = 3 * ones + 3
    modulus = 1 << (len(word) + padding)
    carry = 0
    for j, bit in enumerate(map(int, word)):
        carry = 3**bit * carry + bit * (1 << j)
    target = (-carry * pow(3**ones, -1, modulus)) % modulus
    if target % 3 == 0:
        target += modulus
    initial = target
    factor = 1
    exponents = []
    while factor <= target:
        e = EXPONENTS[initial % 9][0]
        initial = ((1 << e) * initial - 1) // 3
        exponents.append(e)
        factor *= 3
    return initial, sum(exponents), target, carry, exponents, padding, factor


def word_depths(word: str) -> list[int]:
    result = [0] * (len(word) + 1)
    for i in range(len(word) - 1, -1, -1):
        result[i] = result[i + 1] + 1 if word[i] == '1' else 0
    return result


def verify_word(word: str) -> tuple[list[bool], bool]:
    seed, shift, target, carry, exponents, padding, factor = construct(word)
    length, ones = len(word), word.count('1')
    modulus = 1 << (length + padding)
    domains = (
        target > 0 and target % 2 == 1 and target % 3 != 0
        and target < 2 * modulus and seed > 0 and seed % 2 == 1
        and factor > target and factor // 3 <= target
    )
    value = target
    inverse_guards = True
    for e in exponents:
        quotient, remainder = divmod((1 << e) * value - 1, 3)
        inverse_guards &= (
            2 <= e <= 7 and remainder == 0 and quotient > 0
            and quotient % 2 == 1 and quotient % 3 != 0
            and depth(quotient) == 1
        )
        value = quotient
    inverse_guards &= value == seed
    # Reversing the construction replays the entire prelude literally.
    value = seed
    for e in reversed(exponents):
        inverse_guards &= depth(value) == 1
        for j in range(e):
            inverse_guards &= value % 2 == int(j == 0)
            value = step(value)
    inverse_guards &= value == target
    bound = (
        seed < 1 << shift and seed.bit_length() <= shift
        and shift <= 7 * len(exponents) <= 7 * (length + padding + 1)
        and 7 * (length + padding + 1) <= 28 * length + 28
        and seed >> shift == 0
    )
    guards = True
    actual_depths = []
    for i, bit in enumerate(word + '0' * padding):
        if i <= length:
            actual_depths.append(depth(value))
        guards &= value % 2 == int(bit)
        value = step(value)
    endpoint = value
    endpoint_bound = (
        endpoint * modulus == 3**ones * target + carry
        and 1 <= endpoint <= 2 * 3**ones
        and (endpoint + 1)**3 <= 27**(ones + 1)
        and 1 << (2 * padding) == 64**(ones + 1)
        and 27 < 32 and 27 < 64
    )
    expected_depths = word_depths(word)
    # Compare two separate suffix-maximum implementations, including the
    # terminal zero; the endpoint inequality certifies the infinite remainder.
    scores = [3 * d - 2 * i for i, d in enumerate(actual_depths)]
    actual_pd = [i for i, score in enumerate(scores) if score == max(scores[i:])]
    suffix = -2 * length
    expected_pd = []
    for i in range(length, -1, -1):
        score = 3 * expected_depths[i] - 2 * i
        if score >= suffix:
            expected_pd.append(i)
        suffix = max(suffix, score)
    flags = (
        actual_depths == expected_depths
        and actual_pd == expected_pd[::-1]
        and length in actual_pd and actual_depths[-1] == 0
    )
    lifted = target >= modulus
    return [domains, inverse_guards, bound, guards, endpoint_bound, flags], lifted


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    checks.check(
        'the mod-nine inverse table is exact on all six unit classes',
        all(
            tuple(
                e for e in range(2, 8)
                if ((1 << e) * residue - 1) % 3 == 0
                and ((1 << e) * residue - 1) % 9 != 0
            ) == exponents
            for residue, exponents in EXPONENTS.items()
        ),
    )
    words = [
        '1' + ''.join(tail)
        for length in range(1, 9)
        for tail in product('01', repeat=length - 1)
    ]
    checks.check('all 255 short profiles are covered', len(words) == 255)
    clauses = [True] * 6
    lift_seen = {False: False, True: False}
    for word in words:
        result, lifted = verify_word(word)
        clauses = [old and new for old, new in zip(clauses, result, strict=True)]
        lift_seen[lifted] = True
    names = [
        'positive odd ternary-unit inputs and exact stopping rule',
        'every inverse guard and literal forward prelude',
        'support exhausted within the stated linear time bound',
        'every prescribed parity including all padded zeros',
        'endpoint inequality controlling every later score',
        'all finite-profile depth and pd flags including the pd zero',
    ]
    for name, result in zip(names, clauses, strict=True):
        checks.check(f'255 profiles: {name}', result)
    checks.check('both ternary-unit lift cases occur', all(lift_seen.values()))
    for a, count in [(3, 7), (10, 10)]:
        word = '0'.join('1' * (5 * (a + i)) for i in range(count))
        result, _ = verify_word(word)
        checks.check(f'larger staircase {a},{count}: all six clauses', all(result))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
