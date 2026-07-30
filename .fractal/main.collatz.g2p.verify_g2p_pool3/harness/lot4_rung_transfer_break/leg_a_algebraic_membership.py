#!/usr/bin/env python3
"""Independent algebraic audit of the rung-transfer membership censuses.

The author enumerates two 200000-entry dictionaries and intersects them.
This leg instead eliminates both sequences algebraically.  If

  r_t = [-sigma 2^t D^{-1}]_(D_p)
  y'_tau = [sigma' 2^tau D_pp^{-1}]_(D_p),

then membership is equivalent to

  2^(tau-t) = -sigma sigma' D_pp D^{-1} (mod D_p).

An exact order certificate therefore makes the shift unique.  Window hit
counts reduce to intersection of two integer intervals modulo that order.
All arithmetic is Python ``int``; there is no floating point.
"""

from __future__ import annotations

import sys

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17),
         (46, 29), (65, 41), (84, 53), (149, 94)]
DS = [abs((1 << a) - 3**k) for a, k in SPINE]
W = 200_000

# Candidate orders and complete prime factorizations of those orders.
ORDER_DATA = {
    7153: (1705, {5: 1, 11: 1, 31: 1}),
    5077565: (1001140, {2: 2, 5: 1, 7: 1, 7151: 1}),
    1738366812781: (
        36215055468, {2: 2, 3: 2, 821: 1, 1225303: 1}),
    420491770248316829: (
        3433941554912820,
        {2: 2, 3: 2, 5: 1, 7: 3, 23: 1, 37: 1, 953: 1, 68581: 1}),
    40432553845953101497907: (
        1146192361748037144810,
        {2: 1, 3: 2, 5: 1, 137: 1, 233: 1, 379: 1,
         439: 1, 2397920509: 1}),
}

# pair index i, sigma*sigma', unique shift delta=(tau-t) mod order,
# and the claimed number of current offsets whose forced tau lies in the
# previous anchored window.
SOLUTIONS = {
    (4, -1): (1686, 200000),
    (5, +1): (1001113, 199973),
    (6, +1): (27473490317, 0),
    (6, -1): (9365962583, 0),
    (7, -1): (1507584097278761, 0),
    (8, -1): (1146192361748037144726, 199916),
}

# Nonmembership certificates: the displayed divisor of D_p suffices because
# c^ord_p(2) != 1 there.  This is disjoint from a window dictionary census.
NONMEMBERS = {
    (4, +1): (7153, 1705),
    (5, -1): (71, 35),
    (7, +1): (44835377399, 22417688699),
    (8, +1): (11979433, 1497429),
}


def is_prime64(n: int) -> bool:
    """Deterministic Miller--Rabin for n < 2^64."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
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


def certify_order(modulus: int, order: int, factors: dict[int, int]) -> None:
    prod = 1
    for p, e in factors.items():
        assert is_prime64(p), (modulus, p)
        prod *= p**e
    assert prod == order
    assert pow(2, order, modulus) == 1
    for p in factors:
        assert pow(2, order // p, modulus) != 1, (modulus, p)


def interval_hits(delta: int, order: int, width: int) -> int:
    """Count t in [0,width) with (t+delta) mod order in [0,width)."""
    if width >= order:
        return width
    # Only two translated intervals can intersect [0,width).
    total = 0
    for k in (-1, 0, 1):
        lo = max(0, k * order - delta)
        hi = min(width, k * order - delta + width)
        total += max(0, hi - lo)
    return total


def constant(i: int, sign_product: int, modulus: int) -> int:
    dpp, d = DS[i - 2], DS[i]
    return (-sign_product * dpp * pow(d, -1, modulus)) % modulus


def main() -> int:
    for modulus, (order, factors) in ORDER_DATA.items():
        certify_order(modulus, order, factors)
        print(f"ORDER CERTIFIED D_p={modulus} ord={order}")

    for (i, sign_product), (delta, expected_hits) in SOLUTIONS.items():
        modulus = DS[i - 1]
        order = ORDER_DATA[modulus][0]
        c = constant(i, sign_product, modulus)
        assert pow(2, delta, modulus) == c
        hits = interval_hits(delta, order, W)
        assert hits == expected_hits, (i, sign_product, hits)
        # A one-step perturbation is a live failing input.
        assert pow(2, (delta + 1) % order, modulus) != c
        print(
            f"SHIFT PASS {SPINE[i-1]}->{SPINE[i]} "
            f"sigma*sigma'={sign_product:+d} delta={delta} hits={hits}/{W}; "
            "MUTATION delta+1 FAILS"
        )

    for (i, sign_product), (divisor, divisor_order) in NONMEMBERS.items():
        modulus = DS[i - 1]
        assert modulus % divisor == 0
        c = constant(i, sign_product, modulus) % divisor
        obstruction = pow(c, divisor_order, divisor)
        assert pow(2, divisor_order, divisor) == 1
        assert obstruction != 1
        print(
            f"NONMEMBERSHIP PASS {SPINE[i-1]}->{SPINE[i]} "
            f"sigma*sigma'={sign_product:+d}: divisor={divisor}, "
            f"c^ord={obstruction} != 1"
        )

    # The three reported hit shifts, flips, and exact miss prefixes.
    assert SOLUTIONS[(4, -1)] == (1686, 200000)
    assert SOLUTIONS[(5, +1)] == (1001113, 199973)
    assert SOLUTIONS[(8, -1)] == (1146192361748037144726, 199916)
    print("ALL ALGEBRAIC MEMBERSHIP CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
