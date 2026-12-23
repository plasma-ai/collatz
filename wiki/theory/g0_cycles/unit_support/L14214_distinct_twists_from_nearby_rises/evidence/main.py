"""Check the short pairs of rises in L14214.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence/main.py
Allow a few seconds. Use exact integers and the repository's Syracuse
map on starts 3 mod 4 below 32768, or below 2048 with --quick. Check
the scaled factors, first doubling valuations and recovery of the two
product classes outside the exceptional primes. No data files needed.
The spacing, twist count and dimension bounds require the paper proof.
"""

from __future__ import annotations

from itertools import combinations
from math import prod

from tools import Checker, evidence_parser, syr_step, v2


def support(values: tuple[int, ...], bad: int) -> set[int]:
    """Factor each entry and return the odd exponent support away from bad."""
    primes = set()
    for n in values:
        p = 2
        while p * p <= n:
            while n % p == 0:
                n //= p
                if bad % p:
                    primes.symmetric_difference_update((p,))
            p = 3 if p == 2 else p + 2
        if n > 1 and bad % n:
            primes.symmetric_difference_update((n,))
    return primes


def check_pairs(checker: Checker, quick: bool) -> None:
    """Compare both cubic labels with the table for every retained start."""
    limit = 2048 if quick else 32768
    counts = [0] * 8
    witnesses = {}
    for x in range(3, limit, 4):
        sites = [x]
        gaps = []
        for _ in range(4):
            site, gap = syr_step(sites[-1])
            sites.append(site)
            gaps.append(gap)
        a = gaps[1]
        j = 1 if a == 1 else 2
        if a > 8 or gaps[j] != 1:
            continue

        if j == 1:
            origin = 27 * x
            shifts = (0, 9, 15, 19)
            scales = (3, 2)
        else:
            origin = 81 * x
            t = 2 ** (a + 1)
            shifts = (0, 27, 45, 45 + 3 * t, 45 + 5 * t)
            scales = (9, t)
        entries = tuple(origin + u for u in shifts)
        bad = 6 * prod(v - u for u, v in combinations(shifts, 2))
        labels = []
        for k, scale in zip((0, j), scales, strict=True):
            u = 9 * sites[k]
            factors = (u, u + 3, u + 5)
            value = prod(factors)
            b = gaps[k + 1]
            if (
                gaps[k] != 1
                or tuple(scale * n for n in factors) != entries[k : k + 3]
                or value != 108 * 2**b * prod(sites[k : k + 3])
                or v2((u * u - 15) ** 2) - v2(4 * value) != -2 - b
            ):
                checker.check(f'Rise factors and doubling at {x}, offset {k}', False)
                return
            labels.append(support(factors, bad))

        left, right = labels
        if j == 1:
            decoded = (left ^ right, left & right)
            pairs = ((0, 3), (1, 2))
        else:
            decoded = (left - right, right - left)
            pairs = ((0, 1), (3, 4))
        sums = [shifts[i] + shifts[k] for i, k in pairs]
        actual = tuple(support((entries[i], entries[k]), bad) for i, k in pairs)
        if bad <= 0 or sums[0] == sums[1] or decoded != actual:
            checker.check(f'Product classes at {x}, gap {a}', False)
            return
        counts[a - 1] += 1
        if x in (7, 19):
            witnesses[x] = (j, a, entries)

    expected = [4096, 1024, 512, 256, 128, 64, 32, 16]
    if quick:
        expected = [256, 64, 32, 16, 8, 4, 2, 1]
    checker.check(
        f'Both labels and decoded classes below {limit}, counts {counts}',
        counts == expected,
    )
    checker.check(
        'One adjacent pair and one pair with intervening gap three',
        witnesses
        == {
            7: (1, 1, (189, 198, 204, 208)),
            19: (2, 3, (1539, 1566, 1584, 1632, 1664)),
        },
    )


def main() -> int:
    """Run the finite pattern checks."""
    args = evidence_parser('Check the twist table for nearby rises.').parse_args()
    checker = Checker()
    check_pairs(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
