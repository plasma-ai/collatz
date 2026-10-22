"""Exact controls for the actual-power inventory's padded-run test.

From the repository root, use uv run --no-sync python with this path.
Checks prefixes B_1...B_N for 1<=N<=16, every factor in each prefix,
and the corresponding positive finite completions with their whole-tail
pd certificate. Uses stdlib and tools only, writes no files, and should
finish in seconds. Default and --quick domains agree. This is no test
of divergence, cofinal integer-orbit H2, or fixed-orbit event supply.
"""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def blocks(count: int) -> tuple[str, list[int], list[int]]:
    """Build the prescribed prefix and its shallow and deep positions."""
    word = ''
    checkpoints = []
    records = []
    for j in range(1, count + 1):
        checkpoints.append(len(word))
        records.append(len(word) + 8 * j)
        word += '1110' * (2 * j) + '1' * (j + 3) + '0'
    return word, checkpoints, records


def carry(word: str) -> int:
    """Return the affine carry from the word's literal branches."""
    value = 0
    for i, bit in enumerate(map(int, word)):
        value = 3**bit * value + bit * 2**i
    return value


def depth(value: int) -> int:
    """Return the exact valuation of the positive successor."""
    successor = value + 1
    return (successor & -successor).bit_length() - 1


def step(value: int) -> int:
    """Apply the actual positive shortcut map."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def finite_profile(word: str) -> list[int]:
    """Compute remaining one-run lengths, terminated by a zero."""
    result = [0] * (len(word) + 1)
    for i in reversed(range(len(word))):
        result[i] = result[i + 1] + 1 if word[i] == '1' else 0
    return result


def main() -> int:
    """Check finite words, actual completions and universal-tail inputs."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    sizes = spacing = density = avoiding = pd = records_ok = True
    seeds_ok = guards = endpoints = profiles = tail = distinct = True
    all_seeds: list[int] = []
    factor_count = checkpoint_count = 0

    for count in range(1, 17):
        word, checkpoints, records = blocks(count)
        length, ones = len(word), word.count('1')
        padding, total = 3 * ones, length + 3 * ones
        sizes &= 2 * length == 9 * count**2 + 17 * count
        sizes &= 2 * ones == 7 * count**2 + 13 * count
        sizes &= total == 15 * count**2 + 28 * count
        zeros = [i for i, bit in enumerate(word) if bit == '0']
        spacing &= all(right - left >= 4 for left, right in pairwise(zeros))
        prefix_ones = [0]
        for bit in word:
            prefix_ones.append(prefix_ones[-1] + int(bit))
        for left in range(length):
            for right in range(left + 1, length + 1):
                size = right - left
                weight = prefix_ones[right] - prefix_ones[left]
                density &= 4 * weight >= 3 * size - 4
                if size > 12:
                    avoiding &= 3 * weight > 2 * size
                factor_count += 1

        expected_depths = finite_profile(word)
        scores = [3 * value - 2 * i for i, value in enumerate(expected_depths)]
        for p in checkpoints:
            pd &= expected_depths[p] == 3
            pd &= scores[p] == max(scores[p:])
            checkpoint_count += 1
        records_ok &= [expected_depths[a] for a in records] == list(range(4, count + 4))
        records_ok &= max(expected_depths) == count + 3

        cp = carry(word)
        modulus = 1 << total
        seed = -cp * pow(3**ones, -1, modulus) % modulus
        all_seeds.append(seed)
        seeds_ok &= 0 < seed < modulus and seed % 2 == 1
        value = seed
        actual_depths = []
        for i, bit in enumerate(word + '0' * padding):
            guards &= value % 2 == int(bit)
            if i <= length:
                actual_depths.append(depth(value))
            value = step(value)
        q = value
        profiles &= actual_depths == expected_depths
        endpoints &= 1 <= q <= 3**ones and q * modulus == 3**ones * seed + cp
        tail &= (q + 1) ** 3 < 1 << (2 * padding)
        # This inequality feeds the proved universal tail estimate; it is
        # not a declaration that a finite orbit scan checked the whole tail.
        tail &= 8 * 27**ones < 64**ones

        for later_seed in all_seeds[:-1]:
            distinct &= seed != later_seed

    checks.check('sixteen prefixes, exact length/weight/total formulas', sizes)
    checks.check(
        'every finite factor in the declared domain was visited',
        factor_count
        == sum(
            ((9 * n * n + 17 * n) // 2) * ((9 * n * n + 17 * n) // 2 + 1) // 2
            for n in range(1, 17)
        ),
    )
    checks.check(
        'zero spacing and the uniform all-factor odd-count bound', spacing and density
    )
    checks.check(
        'no factor longer than twelve has slope at least three halves', avoiding
    )
    checks.check(
        '136 shallow checkpoints satisfy the full finite pd profile',
        pd and checkpoint_count == 136,
    )
    checks.check('every declared exceptional run and maximum depth', records_ok)
    checks.check(
        'positive completion seeds and every actual branch guard', seeds_ok and guards
    )
    checks.check(
        'actual depths equal the word profiles through the terminating zero', profiles
    )
    checks.check('exact endpoint and its uniform height bound', endpoints)
    checks.check('strict whole-tail certificate at every completion endpoint', tail)
    checks.check(
        'different prefix lengths have different positive seeds',
        distinct and len(set(all_seeds)) == 16,
    )

    word, _, _ = blocks(1)
    checks.check(
        'short factors need the length fence', '110' in word and 2 * 3 == 3 * 2
    )
    checks.check(
        'changing the completed seed by one breaks the first branch',
        all((seed + 1) % 2 == 0 for seed in all_seeds) and word[0] == '1',
    )
    checks.check(
        'the all-tail estimate uses a strict contraction', 27 < 32 and 8 * 27**3 < 64**3
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
