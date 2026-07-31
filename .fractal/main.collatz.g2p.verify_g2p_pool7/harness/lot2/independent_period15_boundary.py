#!/usr/bin/env python3
"""Disjoint exact reproduction of the period-32 census and period-15 row.

The table's pattern/class columns are computed through period 32 by recursive
period subtraction, without enumerating words.  The full period-15 boundary is
then rebuilt by brute forcing all 2^15 masks and walking a *reverse-coordinate*
transversal (second CRT coordinate eliminated first), rather than the pinned
gate's necklace generator and first-coordinate HNF box.
"""

from __future__ import annotations

import argparse
import sys
from functools import lru_cache
from itertools import product
from math import comb, gcd, lcm


EXPECTED_COUNTS = {
    15: (1_935, 129),
    16: (2_480, 155),
    17: (3_213, 189),
    18: (12_564, 698),
    19: (16_663, 877),
    20: (21_640, 1_082),
    21: (82_131, 3_911),
    22: (109_824, 4_992),
    23: (145_498, 6_326),
    24: (189_720, 7_905),
    25: (726_200, 29_048),
    26: (971_334, 37_359),
    27: (1_285_578, 47_614),
    28: (4_789_848, 171_066),
    29: (6_474_540, 223_260),
    30: (8_654_940, 288_498),
    31: (31_621_023, 1_020_033),
    32: (43_079_456, 1_346_233),
}


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(maxsize=None)
def primitive_fixed_weight(length: int, weight: int) -> int:
    """Primitive words by subtracting every proper repeated root."""
    total = comb(length, weight)
    common = gcd(length, weight) if weight else length
    for repetitions in divisors(common):
        if repetitions > 1:
            total -= primitive_fixed_weight(
                length // repetitions, weight // repetitions
            )
    assert total >= 0
    return total


def is_supercritical(length: int, twos: int) -> bool:
    delta = length + twos
    shift = 2 * length + twos
    return 3**delta > 2**shift


def table_census(expect_l15_patterns: int) -> None:
    for length, recorded in EXPECTED_COUNTS.items():
        words = sum(
            primitive_fixed_weight(length, twos)
            for twos in range(length + 1)
            if is_supercritical(length, twos)
        )
        classes, remainder = divmod(words, length)
        assert remainder == 0
        expected_words, expected_classes = recorded
        if length == 15:
            expected_words = expect_l15_patterns
        assert (words, classes) == (expected_words, expected_classes), (
            length,
            words,
            classes,
            expected_words,
            expected_classes,
        )
    print("PASS disjoint census: recursive period subtraction matches pattern/class rows L=15..32")


def least_period(word: tuple[int, ...]) -> int:
    length = len(word)
    for period in divisors(length):
        if period < length and all(word[i] == word[i % period] for i in range(length)):
            return period
    return length


def rotations(word: tuple[int, ...]):
    for j in range(len(word)):
        yield word[j:] + word[:j]


def brute_period15_classes() -> list[tuple[int, ...]]:
    length = 15
    representatives = []
    primitive_words = 0
    for mask in range(1 << length):
        word = tuple(2 if mask >> i & 1 else 1 for i in range(length))
        twos = bin(mask).count("1")
        if not is_supercritical(length, twos) or least_period(word) != length:
            continue
        primitive_words += 1
        if word == min(rotations(word)):
            representatives.append(word)
    assert primitive_words == 1935
    assert len(representatives) == 129
    return representatives


def factorint(n: int) -> dict[int, int]:
    """Deterministic 6k+-1 trial factorization; all period-15 inputs are small."""
    assert n >= 1
    factors: dict[int, int] = {}
    for p in (2, 3):
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
    candidate = 5
    step = 2
    while candidate * candidate <= n:
        while n % candidate == 0:
            factors[candidate] = factors.get(candidate, 0) + 1
            n //= candidate
        candidate += step
        step = 6 - step
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def phi(n: int) -> int:
    result = n
    for p in factorint(n):
        result = result // p * (p - 1)
    return result


@lru_cache(maxsize=None)
def multiplicative_order(a: int, modulus: int) -> int:
    assert modulus > 1 and gcd(a, modulus) == 1
    candidate = phi(modulus)
    for prime in factorint(candidate):
        while candidate % prime == 0 and pow(a, candidate // prime, modulus) == 1:
            candidate //= prime
    assert pow(a, candidate, modulus) == 1
    for prime in factorint(candidate):
        assert pow(a, candidate // prime, modulus) != 1
    return candidate


def v3(n: int) -> int:
    exponent = 0
    while n % 3 == 0:
        exponent += 1
        n //= 3
    return exponent


def data(word: tuple[int, ...]) -> dict[str, object]:
    length = len(word)
    delta = sum(word)
    shift = length + delta
    c = 0
    s = 0
    forced = 0
    positions = []
    for depth in word:
        s += 1 + depth
        c = 3**depth * c + 2**s
        forced |= 1 << (s - 1)
        positions.append(s - 1)
    f = 3**delta - 2**shift
    g = gcd(c, f)
    modulus = f // g
    assert f > 0 and modulus > 1 and gcd(modulus, 3) == 1
    return {
        "word": word,
        "length": length,
        "delta": delta,
        "shift": shift,
        "c": c,
        "g": g,
        "modulus": modulus,
        "forced": forced,
        "positions": positions,
    }


def order_q_2(order_m_2: int, r: int) -> int:
    return order_m_2 if r == 0 else lcm(order_m_2, 2 * 3 ** (r - 1))


def phase_kills_all_r(row: dict[str, object], order_m_2: int) -> bool:
    shift = int(row["shift"])
    positions = list(row["positions"])
    for r in range(2 + v3(shift)):
        g = gcd(shift, order_q_2(order_m_2, r))
        if {position % g for position in positions} != set(range(g)):
            return False
    return True


def order_q_b(order_m_b: int, r: int, shift: int) -> int:
    if r == 0:
        return order_m_b
    raw = 2 * 3 ** (r - 1)
    order_3part = raw // gcd(raw, shift)
    return lcm(order_m_b, order_3part)


def tail_threshold(modulus: int, delta: int, shift: int, omega: int) -> int:
    a = v3(omega)
    sigma = v3(shift)
    r = 1 + a + sigma
    while 2 ** (delta * shift) * (modulus * 3**r) ** delta >= (
        omega * 3 ** (r - 1 - sigma - a)
    ) ** shift:
        r += 1
    return r


def coarse_count(q: int, delta: int, shift: int) -> int:
    best = None
    k = 1
    while True:
        block = 1 << (k * shift)
        value = (1 << (k * delta)) * ((q + block - 1) // block)
        best = value if best is None else min(best, value)
        if block >= q:
            return int(best)
        k += 1


def modular_orbit_escapes(n0: int, q: int, shift: int, forced: int) -> tuple[bool, int]:
    """Use modular B^{-1} stepping; recover the digit from B*n'-n."""
    block = 1 << shift
    inverse = pow(block, -1, q)
    n = n0
    for depth in range(1_000_001):
        next_n = n * inverse % q
        digit_numerator = block * next_n - n
        assert digit_numerator % q == 0
        digit = digit_numerator // q
        assert 0 <= digit < block
        if digit & forced:
            return True, depth
        n = next_n
        if n == n0:
            return False, depth + 1
    raise RuntimeError("walk cap exhausted")


def reverse_transversal_walk(
    row: dict[str, object], r: int, order_m_3: int, order_m_b: int
) -> tuple[int, int]:
    """Eliminate the 3^r exponent coordinate first (reverse HNF)."""
    modulus = int(row["modulus"])
    shift = int(row["shift"])
    delta = int(row["delta"])
    c = int(row["c"])
    g_cancel = int(row["g"])
    forced = int(row["forced"])
    tail_modulus = 3**r
    q = modulus * tail_modulus
    exponent_group = 1 if r == 0 else 2 * 3 ** (r - 1)

    h = gcd(exponent_group, shift)
    return_time = exponent_group // h
    first_pivot = gcd(order_m_3, return_time * delta)
    orbit_count = first_pivot * h
    expected_index = order_m_3 * exponent_group // order_q_b(order_m_b, r, shift)
    assert orbit_count == expected_index

    coset_base = c // (2 * g_cancel)
    assert gcd(coset_base, modulus) == 1
    worst = 0
    for exponent_m in range(first_pivot):
        residue_m = coset_base * pow(3, exponent_m, modulus) % modulus
        for exponent_3 in range(h):
            if tail_modulus == 1:
                n = residue_m
            else:
                residue_3 = pow(2, exponent_3, tail_modulus)
                n = residue_m + modulus * (
                    (residue_3 - residue_m) * pow(modulus, -1, tail_modulus)
                    % tail_modulus
                )
            assert 0 < n < q and gcd(n, q) == 1
            escaped, depth = modular_orbit_escapes(n, q, shift, forced)
            assert escaped, (row["word"], r, n, "survivor")
            worst = max(worst, depth)
    return orbit_count, worst


def artificial_transversal_audit() -> int:
    checks = 0
    for order_a in range(1, 13):
        for order_b in range(1, 13):
            for delta in range(1, order_a + 2):
                for shift in range(1, order_b + 2):
                    unseen = set(product(range(order_a), range(order_b)))
                    orbits = []
                    while unseen:
                        start = min(unseen)
                        orbit = set()
                        point = start
                        while point not in orbit:
                            orbit.add(point)
                            point = (
                                (point[0] + delta) % order_a,
                                (point[1] + shift) % order_b,
                            )
                        unseen -= orbit
                        orbits.append(orbit)

                    h = gcd(order_b, shift)
                    return_time = order_b // h
                    first_pivot = gcd(order_a, return_time * delta)
                    reverse_box = {
                        (a, b) for a in range(first_pivot) for b in range(h)
                    }
                    assert len(reverse_box) == len(orbits)
                    assert all(len(orbit & reverse_box) == 1 for orbit in orbits)
                    checks += 1
    return checks


def full_period15() -> None:
    rows = [data(word) for word in brute_period15_classes()]
    phase = finite_r = criterion = exact = orbit_count = 0
    worst = 0
    for row in rows:
        modulus = int(row["modulus"])
        shift = int(row["shift"])
        delta = int(row["delta"])
        order_m_2 = multiplicative_order(2 % modulus, modulus)
        if phase_kills_all_r(row, order_m_2):
            phase += 1
            continue
        order_m_3 = multiplicative_order(3 % modulus, modulus)
        order_m_b = multiplicative_order(pow(2, shift, modulus), modulus)
        assert order_m_b == order_m_3 // gcd(order_m_3, delta)
        r0 = tail_threshold(modulus, delta, shift, order_m_b)
        finite_r += r0
        for r in range(r0):
            q = modulus * 3**r
            if coarse_count(q, delta, shift) < order_q_b(order_m_b, r, shift):
                criterion += 1
            else:
                got, depth = reverse_transversal_walk(row, r, order_m_3, order_m_b)
                exact += 1
                orbit_count += got
                worst = max(worst, depth)
    observed = (len(rows), phase, finite_r, criterion, exact, orbit_count)
    expected = (129, 116, 756, 506, 250, 4176)
    assert observed == expected, (observed, expected)
    print(
        "PASS disjoint period-15 boundary: "
        f"classes={len(rows)} phase={phase} finite_r={finite_r} "
        f"criterion={criterion} exact={exact} reverse-orbits={orbit_count} "
        f"max_escape_depth={worst} survivors=0 unresolved=0"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expect-l15-patterns", type=int, default=1935)
    args = parser.parse_args()
    table_census(args.expect_l15_patterns)
    transversal_checks = artificial_transversal_audit()
    print(f"PASS reverse-transversal audit: {transversal_checks} artificial group cases")
    full_period15()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
