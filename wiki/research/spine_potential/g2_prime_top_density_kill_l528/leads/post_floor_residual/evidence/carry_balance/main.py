"""Exact controls for the failed carry-balance construction.

Run: uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/evidence/carry_balance/main.py

Stdlib integers plus tools.Checker; no inputs, outputs or caches. Checks 512
odd rows, translated odd chains, 32 halving segments, 16 shared-bank families
and dynamic expiry on seeds 1..256. Runtime is under two seconds. Universal
conclusions use the displayed proofs. No payment bound is checked, and dynamic
completion is never substituted for the delayed fixed horizon K.
"""

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def depth(x):
    value = x + 1
    return (value & -value).bit_length() - 1


def walls(x):
    value = x ^ (x << 1)
    return {i for i in range(value.bit_length()) if (value >> i) & 1}


def union(x):
    return walls(x) | walls(step(x))


def horizon(x):
    odd_part = (x + 1) >> depth(x)
    left, right, k = 64, 27 * odd_part**3, 1
    while left <= right:
        left *= 32
        right *= 27
        k += 1
    return k


def expired(value, d, elapsed):
    return (value + 1) ** 3 < (1 << (3 * d + 2 * elapsed + 1))


def row_identities(x):
    bits = [(x >> i) & 1 for i in range(x.bit_length() + 4)]
    carries, sigma, tau = [1], [], []
    valid = True
    for i, bit in enumerate(bits):
        previous = bits[i - 1] if i else 0
        c = carries[-1]
        nxt = (bit + previous + c) // 2
        carries.append(nxt)
        sigma.append(bit ^ previous)
        tau.append(nxt ^ c)
        valid &= (bit - c) ** 2 + (previous - c) ** 2 - (bit - previous) ** 2 == 2 * (
            nxt ^ c
        )
    adjacent = sum(sigma[i] * sigma[i - 1] for i in range(1, len(bits)))
    interaction = sigma[0] + sum(sigma[i] * tau[i - 1] for i in range(1, len(bits)))
    predicted = 2 * len(walls(x)) + 1 + sum(tau) - 2 * adjacent - 2 * interaction
    return valid and len(walls(step(x))) == predicted


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    checker.check(
        '512 majority and interrow identities',
        all(row_identities(x) for x in range(1, 1024, 2)),
    )
    checker.check(
        'unpaid birth-only formula fails', len(walls(step(3))) != 2 * len(walls(3)) + 1
    )
    for j in range(7):
        a = 3**j
        offsets = {-1, 0} | walls(a - 1) | {i - 1 for i in walls(3 * a - 1)}
        valid = True
        for length in range(j + 3, j + 19):
            h = length - j
            x = a * (1 << h) - 1
            valid &= union(x) == {0} | {h + s for s in offsets}
            valid &= sum(union(x)) == len(offsets) * h + sum(offsets)
        checker.check(f'j={j}: exact union and first moment', valid)
    checker.check(
        'affine growth for L=4..64',
        all(
            len(union((1 << n) - 1)) == 4
            and len(union(step((1 << n) - 1))) == 6
            and sum(union(step((1 << n) - 1))) - sum(union((1 << n) - 1)) == 2 * n
            for n in range(4, 65)
        ),
    )
    for r in range(1, 33):
        end = 3 * r
        values = [1 << (4 * r - t) for t in range(end + 1)]
        checker.check(
            f'r={r}: dynamic completions at zero income',
            all(step(values[t]) == values[t + 1] for t in range(end))
            and all(x % 2 == 0 and x >= 1 << r for x in values)
            and all(expired(values[end], 0, end - k) for k in range(3 * r // 2)),
        )
        checker.check(
            f'r={r}: fixed-K completions absent',
            all(k + horizon(values[k]) > end for k in range(end + 1)),
        )
    for k in range(1, 17):
        q = 5 * k
        modulus = 1 << q
        m = modulus + (5 * pow(9**k, -1, modulus) % modulus)
        n = 8**k * m - 5
        values = [n]
        for _ in range(8 * k):
            values.append(step(values[-1]))
        z = (9**k * m - 5) // modulus
        checker.check(
            f'k={k}: shared-bank high values and mass bound',
            values[-1] == z
            and 9**k <= z < 2 * 9**k
            and min(values) >= 9**k
            and n > 1 << (8 * k)
            and sum(x & 1 for x in values[:-1]) == 2 * k
            and all(x >= n for x in values[:-1] if x & 1),
        )
        valid = True
        for j in range(k):
            t = 3 * j
            valid &= depth(values[t]) == 2
            valid &= all(
                3 * depth(values[s]) <= 6 + 2 * (s - t) for s in range(t, len(values))
            )
            valid &= (z + 1) ** 3 <= 1 << (6 + 2 * (8 * k - t))
        checker.check(f'k={k}: pd prefix and future cube certificate', valid)
    valid = True
    for x in range(1, 257):
        k, d = horizon(x), depth(x)
        values = [x]
        for _ in range(k):
            values.append(step(values[-1]))
        expiry = next(
            (t for t, value in enumerate(values) if expired(value, d, t)), None
        )
        if expiry is None:
            valid = False
            continue
        before = all(3 * depth(values[t]) <= 3 * d + 2 * t for t in range(1, expiry))
        fixed = all(3 * depth(values[t]) <= 3 * d + 2 * t for t in range(1, k))
        valid &= before == fixed
    checker.check('sharp expiry and K decision, seeds 1..256', valid)
    checker.check(
        'nonstrict-expiry mutation fires at 2 -> 1',
        (step(2) + 1) ** 3 == 1 << (3 * depth(2) + 3)
        and 3 * depth(step(2)) > 3 * depth(2) + 2,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
