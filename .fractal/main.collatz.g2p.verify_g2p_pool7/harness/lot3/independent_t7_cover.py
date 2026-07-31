#!/usr/bin/env python3
"""Independent exact reproduction of the frozen page's (T7) census.

This is deliberately not a port of the author's ``t7_main.py``.  Primitive
cyclic classes are generated directly as aperiodic binary necklaces by the
FKM prefix recursion (rather than enumerating depth-2 subsets and quotienting
rotations).  ``C_pi`` is evaluated from the closed suffix-sum formula rather
than the author's forward deposit recurrence.  Composite splitting uses
Brent's batched-gcd rho rather than the author's Floyd rho.

All arithmetic is Python integers.  The Miller--Rabin basis set is a proved
deterministic test below 3,317,044,064,679,887,385,961,981.  Larger probable
primes in the optional L=27..32 range are certified by the complete-factor
Lucas criterion: every prime divisor of n-1 gets an explicit witness.
"""

from __future__ import annotations

import argparse
import sys
from functools import lru_cache
from math import gcd, lcm
from typing import Optional


MR_LIMIT = 3_317_044_064_679_887_385_961_981
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
RHO_ATTEMPTS = 80
RHO_STEPS = 2_000_000

# Frozen table columns: patterns, cyclic classes, (T7) classes.
EXPECTED = {
    15: (1_935, 129, 116),
    16: (2_480, 155, 19),
    17: (3_213, 189, 175),
    18: (12_564, 698, 698),
    19: (16_663, 877, 826),
    20: (21_640, 1_082, 307),
    21: (82_131, 3_911, 3_848),
    22: (109_824, 4_992, 1_538),
    23: (145_498, 6_326, 5_012),
    24: (189_720, 7_905, 2_296),
    25: (726_200, 29_048, 26_843),
    26: (971_334, 37_359, 28_403),
    27: (1_285_578, 47_614, 47_590),
    28: (4_789_848, 171_066, 170_251),
    29: (6_474_540, 223_260, 202_661),
    30: (8_654_940, 288_498, 263_826),
    31: (31_621_023, 1_020_033, 1_013_024),
    32: (43_079_456, 1_346_233, 1_019_201),
}


def miller_rabin_passes(n: int) -> bool:
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def is_prime(n: int) -> bool:
    """Exact primality: deterministic MR in range, Lucas certificates above."""
    probable = miller_rabin_passes(n)
    if not probable or n < MR_LIMIT:
        return probable

    # Complete-factor Lucas criterion.  The recursive factors are smaller than
    # n, so this is well-founded; a missing witness fails loudly downstream.
    for q, _ in factor_tuple(n - 1):
        witnessed = False
        for a in range(2, 10_002):
            if pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // q, n) - 1, n) == 1:
                witnessed = True
                break
        if not witnessed:
            return False
    return True


def brent_factor(n: int) -> int:
    """Return a nontrivial factor, with explicit attempt and step fuses."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for attempt in range(1, RHO_ATTEMPTS + 1):
        y = (2 + attempt * attempt) % n
        c = (1 + 2 * attempt) % n
        m = 64
        g = r = q = 1
        steps = 0
        x = ys = 0
        while g == 1 and steps < RHO_STEPS:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
                steps += m
            r <<= 1
        if g == n:
            while steps < RHO_STEPS:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
                steps += 1
                if g > 1:
                    break
        if 1 < g < n:
            return g
    raise RuntimeError(f"Brent rho fuse exhausted at n={n}")


@lru_cache(maxsize=None)
def factor_tuple(n: int) -> tuple[tuple[int, int], ...]:
    """Certified full factorization, returned canonically."""
    if n < 1:
        raise ValueError(n)
    if n == 1:
        return ()
    stack = [n]
    primes: list[int] = []
    while stack:
        m = stack.pop()
        if is_prime(m):
            primes.append(m)
        else:
            d = brent_factor(m)
            stack.extend((d, m // d))
    primes.sort()
    out: list[tuple[int, int]] = []
    for p in primes:
        if out and out[-1][0] == p:
            out[-1] = (p, out[-1][1] + 1)
        else:
            out.append((p, 1))
    product = 1
    for p, e in out:
        assert is_prime(p)
        product *= p**e
    assert product == n
    return tuple(out)


def factor_dict(n: int) -> dict[int, int]:
    return dict(factor_tuple(n))


def divisorial_factor(n: int, ambient: dict[int, int]) -> dict[int, int]:
    """Factor a known divisor n using the certified factorization of ambient."""
    out: dict[int, int] = {}
    m = n
    for p, cap in ambient.items():
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        assert e <= cap
        if e:
            out[p] = e
    assert m == 1, (n, ambient, m)
    return out


def multiplicative_order_2(n: int, factors: dict[int, int]) -> int:
    assert n > 1 and gcd(n, 2) == 1
    order = 1
    for p, e in factors.items():
        pe = p**e
        local = (p - 1) * p ** (e - 1)
        for q, qe in factor_tuple(local):
            for _ in range(qe):
                if local % q == 0 and pow(2, local // q, pe) == 1:
                    local //= q
                else:
                    break
        assert pow(2, local, pe) == 1
        for q, _ in factor_tuple(local):
            assert pow(2, local // q, pe) != 1
        order = lcm(order, local)
    assert pow(2, order, n) == 1
    return order


_ORDER_CACHE: dict[int, int] = {}


def cached_order_2(n: int, factors: dict[int, int]) -> int:
    if n not in _ORDER_CACHE:
        _ORDER_CACHE[n] = multiplicative_order_2(n, factors)
    return _ORDER_CACHE[n]


def primitive_binary_necklaces(n: int):
    """FKM direct generator; each yielded word is one primitive cyclic class."""
    a = [0] * (n + 1)

    def visit(t: int, p: int):
        if t > n:
            if p == n:  # aperiodic/primitive necklaces only
                yield tuple(a[1 : n + 1])
            return
        a[t] = a[t - p]
        yield from visit(t + 1, p)
        for bit in range(a[t - p] + 1, 2):
            a[t] = bit
            yield from visit(t + 1, t)

    yield from visit(1, 1)


def v3(n: int) -> int:
    out = 0
    while n % 3 == 0:
        n //= 3
        out += 1
    return out


def explicit_data(bits: tuple[int, ...]):
    """Compute page data using an explicit suffix sum, not deposit recursion."""
    depths = tuple(1 + bit for bit in bits)
    L = len(depths)
    delta = sum(depths)
    S = L + delta
    prefixes: list[int] = []
    running = 0
    for d in depths:
        running += 1 + d
        prefixes.append(running)
    suffix_depth = 0
    C = 0
    for i in range(L - 1, -1, -1):
        C += (1 << prefixes[i]) * 3**suffix_depth
        suffix_depth += depths[i]
    F = 3**delta - (1 << S)
    assert F > 0
    forced = tuple(x - 1 for x in prefixes)
    return delta, S, C, F, forced


def phase_covers_all_r(forced: tuple[int, ...], S: int, ord_m: int) -> bool:
    for r in range(0, 2 + v3(S)):
        order_q = ord_m if r == 0 else lcm(ord_m, 2 * 3 ** (r - 1))
        g = gcd(S, order_q)
        if len({f % g for f in forced}) != g:
            return False
    return True


def census(L: int) -> tuple[int, int, int]:
    classes = 0
    killed = 0
    pattern_count = 0
    layer_factor: dict[tuple[int, int], dict[int, int]] = {}
    for bits in primitive_binary_necklaces(L):
        K = sum(bits)
        delta = L + K
        S = 2 * L + K
        if 3**delta <= 1 << S:
            continue
        classes += 1
        pattern_count += L
        got_delta, got_S, C, F, forced = explicit_data(bits)
        assert (got_delta, got_S) == (delta, S)
        key = (delta, S)
        if key not in layer_factor:
            layer_factor[key] = factor_dict(F)
        G = gcd(C, F)
        M = F // G
        assert M > 1
        fM = divisorial_factor(M, layer_factor[key])
        ord_m = cached_order_2(M, fM)
        if phase_covers_all_r(forced, S, ord_m):
            killed += 1
    return pattern_count, classes, killed


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-period", type=int, required=True)
    parser.add_argument("--mutate-count", action="store_true")
    args = parser.parse_args(argv)
    if not 15 <= args.max_period <= 32:
        parser.error("--max-period must lie in [15,32]")

    expected = dict(EXPECTED)
    if args.mutate_count:
        p, c, t = expected[15]
        expected[15] = (p, c, t + 1)

    subtotal_classes = subtotal_killed = 0
    try:
        for L in range(15, args.max_period + 1):
            got = census(L)
            want = expected[L]
            assert got == want, f"L={L}: got={got}, frozen={want}"
            subtotal_classes += got[1]
            subtotal_killed += got[2]
            print(
                f"PASS independent (T7) L={L}: patterns={got[0]} "
                f"classes={got[1]} phase_killed={got[2]}"
            )
        if args.max_period == 26:
            assert (subtotal_classes, subtotal_killed) == (92_671, 70_081)
            print(
                "PASS independent subtotal L=15..26: "
                "classes=92671 phase_killed=70081"
            )
        print(
            "PASS method split: FKM aperiodic-necklace generation, explicit "
            "suffix-sum C_pi, Brent factor splitting; exact integer arithmetic"
        )
        return 0
    except AssertionError as exc:
        print(f"FAIL independent (T7) count tooth: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
