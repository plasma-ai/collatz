#!/usr/bin/env python3
"""Reviewer's independent leg for L594 (fresh-context review of 2026-09-17).

Route: the direct anchor recurrence.  Starting from the first anchor of each
seed's positive T-orbit, iterate (d, m) -> (g, d', m') by exact integer
arithmetic on the hop identity's ingredients (never walking the orbit value by
value, never building depth/score arrays), stopping at the anchor 1.  This is a
different enumeration primitive from the author's probe, which walks T step by
step, detects anchors from a depth array, and reads mantissas off the orbit.

Counts reproduced independently:  anchor hops, generalized exits, the three
exit classes, and the cofactor identity gcd(m, m') | 2^g - 1 on every hop
(with coprimality at g = 1 asserted directly, not via divisibility of 1).

Also: the R-2 bracket m' < m < 4 m' on every hop with g = 1 and
2^(d'-1) < 3^d < 2^d', checked exactly for the constructed per-window family
at d = 1..300 (the author's probe prints the bracket at five d values without
asserting it); and a census of hops with g = 1 and m' = m (the eventually
constant case), which the Diophantine step says can only be (d, m) = (1, 1).
"""

from __future__ import annotations

import sys
from collections import Counter
from math import gcd


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def first_anchor(seed: int) -> int:
    x = seed
    while x % 2 == 0:
        x //= 2
    return x


def hops_from(x: int):
    """Yield (d, m, g, d', m') along the anchor stream from odd x until 1."""
    while x != 1:
        d = v2(x + 1)
        m = (x + 1) >> d
        y = 3**d * m - 1
        g = v2(y)
        xp = y >> g
        dp = v2(xp + 1)
        mp = (xp + 1) >> dp
        yield d, m, g, dp, mp
        x = xp


def corpus(seed_max: int = 100_000) -> list[int]:
    seeds = set(range(1, seed_max))
    seeds |= {
        27, 703, 26_623, 908_577_341, 670_617_279,
        2**20 - 1, 2**20 - 3, 2**20 - 5, 2**24 - 3, 2**24 - 5,
        2**31 - 1, 2**61 - 1, 2**89 - 1, 2**101 - 1, 2**127 - 1,
        46_856_990_301_342_269,
    }
    seeds |= {
        2**n - off
        for n in range(2, 201)
        for off in (1, 3, 5)
        if 2**n - off >= 1 and (2**n - off) % 2 == 1
    }
    return sorted(seeds)


def census() -> Counter:
    c: Counter = Counter()
    constant_g1: Counter = Counter()
    for seed in corpus():
        for d, m, g, dp, mp in hops_from(first_anchor(seed)):
            c["anchor_hops"] += 1
            # THEOREM U re-derived from the coordinates just computed.
            assert mp * 2 ** (dp + g) == 3**d * m + 2**g - 1, (seed, d, m)
            s = gcd(m, mp)
            assert (2**g - 1) % s == 0, ("cofactor", seed, d, m, g, s)
            if g == 1:
                assert s == 1, ("coprime_at_g1", seed, d, m, mp)
                if mp == m:
                    constant_g1[(d, m)] += 1
            if s > 1:
                c["hops_with_s_gt_1"] += 1
                if (2**g + 1) % s:
                    c["wrong_divisor_plus_fires"] += 1
            if g == 1 and mp <= m:
                c["regime_hops"] += 1
                continue
            c["generalized_exits"] += 1
            if g >= 2 and mp > m:
                c["exit_class:joint"] += 1
            elif g >= 2:
                c["exit_class:g_ge_2_only"] += 1
            else:
                c["exit_class:bank_increase_g1"] += 1
    c["constant_g1_hops_keys"] = len(constant_g1)
    print("constant-mantissa gap-1 hops by (d, m):", dict(constant_g1))
    return c


def bracket_family(d_max: int = 300) -> None:
    """Per-window family: least odd m with v2(3^d m + 1) = d' + 1."""
    for d in range(1, d_max + 1):
        p3 = 3**d
        dp = (p3 - 1).bit_length()           # ceil(log2 3^d), exact
        assert 2 ** (dp - 1) < p3 < 2**dp
        mod = 2 ** (dp + 1)
        m = (-pow(p3, -1, mod)) % mod
        while v2(p3 * m + 1) != dp + 1:
            m += mod
        assert m % 2 == 1
        g = v2(p3 * m - 1)
        assert g == 1, (d, g)
        mp = (p3 * m + 1) >> (dp + 1)
        assert mp % 2 == 1
        assert mp < m < 4 * mp, (d, m, mp)
        assert m >= 3
    print(f"bracket m' < m < 4m' holds on the per-window family for d = 1..{d_max}")


def staircase(d0: int = 3, steps: int = 12) -> None:
    """Iterated near-critical staircase depths; bracket per hop for any odd m
    realizing the hop with g = 1 is the same inequality, so check the depth
    landing 2^(d'-1) < 3^d < 2^d' along the iteration."""
    d = d0
    for _ in range(steps):
        dp = (3**d - 1).bit_length()
        assert 2 ** (dp - 1) < 3**d < 2**dp
        d = dp
    print(f"staircase from d={d0}: {steps} landings all near-critical")


def catalan() -> None:
    sols = [(a, b) for a in range(1, 400) for b in range(1, 260) if 2**a - 3**b == 1]
    assert sols == [(2, 1)], sols
    print("2^a - 3^b = 1 with 1<=a<400, 1<=b<260: only (a, b) = (2, 1)")


def main() -> int:
    bracket_family()
    staircase()
    catalan()
    c = census()
    pinned = {
        "anchor_hops": 1_888_645,
        "generalized_exits": 1_354_874,
        "exit_class:g_ge_2_only": 790_842,
        "exit_class:joint": 197_827,
        "exit_class:bank_increase_g1": 366_205,
    }
    ok = True
    for k, want in pinned.items():
        good = c[k] == want
        ok &= good
        print(f"{'MATCH' if good else 'MISMATCH'} {k}: independent={c[k]} pinned={want}")
    print("regime_hops:", c["regime_hops"],
          "hops_with_s_gt_1:", c["hops_with_s_gt_1"],
          "wrong_divisor_plus_fires:", c["wrong_divisor_plus_fires"])
    print("RESULT", "MATCH" if ok else "MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
