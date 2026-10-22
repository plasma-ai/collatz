"""Exact finite controls for L875; default and --quick agree.

Run from the repository root with uv run --no-sync python and this path.
Uses stdlib integers and tools.Checker, writes no files, and runs in
seconds. Checks 256 inverse edges and all capped parity words of length
one through seven for B=1,2,3, each with every seven-bit leading word.
The infinite theorem is proved in the accompanying text.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the shortcut map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return v_2(x+1)."""
    y = x + 1
    return (y & -y).bit_length() - 1


def inverse_chain(size: int) -> tuple[list[int], list[int]]:
    """Construct the specified least-exponent chain."""
    values, exponents = [1], []
    for _ in range(size):
        y = values[-1]
        choices = [
            v
            for v in range(3, 9)
            if (2**v * y - 1) % 3 == 0 and (2**v * y - 1) % 9 != 0
        ]
        if not choices:
            raise ValueError('inverse exponent missing')
        v = min(choices)
        values.append((2**v * y - 1) // 3)
        exponents.append(v)
    return values, exponents


def main() -> int:
    """Check certificates and propagate the explicit verdict."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    values, exponents = inverse_chain(256)
    edges = growth = survivors = True
    for j, v in enumerate(exponents):
        y, x = values[j], values[j + 1]
        edges &= 3 * x + 1 == 2**v * y and y % 2 == 1
        growth &= 3 * x >= 7 * y
        survivors &= depth(x) == 1 and x % 3 != 0
        z = x
        for _ in range(v):
            survivors &= depth(z) <= 1
            z = step(z)
        edges &= z == y
    checks.check('256 actual inverse edges lead to the preceding odd value', edges)
    checks.check('each inverse edge grows by at least 7/3', growth)
    checks.check(
        'chain endpoints and intervening values have full depth cap one',
        survivors and values[0] == 1 and depth(1) == 1,
    )
    leading = {x >> (x.bit_length() - 7) for x in values if x.bit_length() >= 7}
    checks.check(
        'the finite S_1 chain contains all 64 leading seven-bit words',
        leading == set(range(64, 128)),
    )

    expected = {1: 86, 2: 175, 3: 222}
    total_pairs = maximum_hit = 0
    all_itineraries = all_depths = all_endpoints = all_prefixes = True
    for bound in range(1, 4):
        count = 0
        complete = True
        for size in range(1, 8):
            for word in product((0, 1), repeat=size):
                if '1' * (bound + 1) in ''.join(map(str, word)):
                    continue
                count += 1
                ones = sum(word)
                carry = sum(
                    3 ** sum(word[i + 1 :]) * 2**i for i in range(size) if word[i]
                )
                modulus = 3**ones
                order = 2 * 3 ** (ones - 1) if ones else 1
                logs = (
                    {pow(2, a, modulus): a for a in range(2, 2 + order)} if ones else {}
                )
                seen: set[int] = set()
                for j, y in enumerate(values):
                    a = (
                        logs[carry * pow(2**size * y, -1, modulus) % modulus]
                        if ones
                        else 2
                    )
                    while 2 ** (size + a) * y <= carry:
                        a += order
                    numerator = 2 ** (size + a) * y - carry
                    n, remainder = divmod(numerator, modulus)
                    all_endpoints &= remainder == 0 and n > 0
                    z = n
                    actual = []
                    for _ in range(size):
                        actual.append(z % 2)
                        all_depths &= depth(z) <= bound
                        z = step(z)
                    all_itineraries &= tuple(actual) == word
                    all_endpoints &= z == 2**a * y and a >= 2
                    # The even tail reaches y; its remaining orbit is certified above.
                    all_depths &= z >> a == y and z % 2**a == 0
                    if n.bit_length() >= 7:
                        prefix = n >> (n.bit_length() - 7)
                        all_prefixes &= bin(n)[2:].startswith(bin(prefix)[2:])
                        seen.add(prefix)
                    if seen == set(range(64, 128)):
                        maximum_hit = max(maximum_hit, j)
                        break
                complete &= seen == set(range(64, 128))
                total_pairs += len(seen)
        checks.check(
            f'B={bound}: pinned count of capped parity words through length 7',
            count == expected[bound],
            f'words {count}',
        )
        checks.check(
            f'B={bound}: each word realizes every leading seven-bit prefix', complete
        )
    checks.check(
        'all completed seeds follow the actual prescribed parity word', all_itineraries
    )
    checks.check(
        'all finite prefixes and certified infinite tails keep their cap', all_depths
    )
    checks.check(
        'every exact endpoint leads by halvings into the inverse chain', all_endpoints
    )
    checks.check(
        'joint prefix coverage and largest first-cover index are pinned',
        all_prefixes and total_pairs == 30912 and maximum_hit == 148,
        f'pairs {total_pairs}; largest index {maximum_hit}',
    )
    checks.check(
        'mutation: 7 begins with 111 and violates the depth-two cap', depth(7) == 3
    )
    checks.check(
        'the 110 return map used in the bounded-potential obstruction',
        all(step(step(step(n))) == (9 * n + 5) // 8 for n in range(3, 2**12, 8))
        and 9 > 8,
    )
    equal_zeros = True
    for repeat in range(9):
        exponent = 10 + 54 * repeat
        n = (2**exponent - 133) // 81
        m = (2 ** (exponent - 3) - 11) // 9
        equal_zeros &= step(step(step(n))) == m and m > n
        equal_zeros &= n.bit_length() == m.bit_length() == 4 + 54 * repeat
        equal_zeros &= n.bit_count() == m.bit_count() == 3 + 27 * repeat
        z = n
        prefix = []
        for _ in range(7):
            prefix.append(z % 2)
            equal_zeros &= depth(z) <= 2
            z = step(z)
        equal_zeros &= prefix == [1, 1, 0, 1, 0, 0, 1] and z == 2 ** (exponent - 7)
    checks.check(
        'equal-zero-count growing returns n_r to m_r for r=0,...,8', equal_zeros
    )
    checks.check(
        'complementary blocks underlying the infinite digit-count proof',
        all(
            ((2**54 - 1) // d).bit_count() == 27 and pow(2, 27, d) == d - 1
            for d in (9, 81)
        ),
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
