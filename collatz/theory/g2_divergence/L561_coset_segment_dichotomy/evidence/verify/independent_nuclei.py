#!/usr/bin/env python3
"""Independent exact-arithmetic attack on the L561 and L562 nuclei.

Structurally disjoint from the claims' own nucleus check (`evidence/main.py`)
by construction:

L561 -- the attack computes the coset with modular inverses (`pow(2, -1, m)`,
    `pow(8, -k, m)`) and finds the order by linear search.  This file calls no
    modular-inverse primitive at all: 2^-1 comes from the closed form
    (3^n+1)/2, negative powers of 8 come from 8^(period-k) using the group law,
    the order is certified by the prime-exponent test rather than searched, and
    `<8> = cubes` is settled by exhibiting the cube root 2^j of 8^j plus a
    cardinality count -- a different argument, not a different spelling.
    Coverage is also strictly larger: the duality is checked on EVERY k in every
    full period for n = 2..8 (the attack samples <= 61 per n).

L562 -- the attack decides 00-freeness and block structure with `bin()` string
    operations.  This file uses only bit arithmetic (`x | (x >> 1)` against the
    all-ones mask, shifts and masks for blocks), so the two enumerations cannot
    share a bug class; agreement on exact counts is then citable evidence.  It
    also adds a leg the attack does not have: a bit-by-bit check of the SEAM
    IDENTITY that carries my proof (below), which is where the a = 1 branch's
    valuation actually comes from.

Every quantity is an exact Python integer.  Exits nonzero on any violation.
"""

from __future__ import annotations

import argparse
import sys

violations: list[str] = []


def check(ok: bool, label: str) -> None:
    if not ok:
        violations.append(label)
        print(f"VIOLATION {label}")


# ===========================================================================
# L561: coset-segment dichotomy
# ===========================================================================

def order_certificate(a: int, modulus: int, claimed: int) -> bool:
    """ord(a) == claimed, by the prime-exponent test (not a linear search)."""
    if pow(a, claimed, modulus) != 1:
        return False
    for p in (2, 3):                       # claimed = 2 * 3^(n-2)
        if claimed % p == 0 and pow(a, claimed // p, modulus) == 1:
            return False
    return True


def coset_no_inverses(n: int) -> tuple[int, list[int]]:
    """The full-period list [M_n(0), ..., M_n(period-1)], inverse-free.

    2^-1 = (3^n + 1)/2 in closed form; 8^-k = 8^(period-k) by the group law.
    """
    modulus = 3 ** n
    period = 2 * 3 ** (n - 2)
    half = (modulus + 1) // 2              # closed-form 2^-1 mod 3^n
    assert (2 * half) % modulus == 1       # cheap self-audit of the closed form
    powers = [1] * period
    for k in range(1, period):
        powers[k] = (powers[k - 1] * 8) % modulus
    values = []
    for k in range(period):
        m = (half * powers[(period - k) % period]) % modulus
        values.append(m if m else modulus)
    return period, values


def check_l561(nmax: int) -> tuple[int, int]:
    period_points = duality_points = 0
    minima: dict[int, int] = {}
    for n in range(2, nmax + 1):
        modulus = 3 ** n
        period, values = coset_no_inverses(n)

        # (i) the order assertion, by certificate
        check(order_certificate(8, modulus, period),
              f"L561 n={n}: ord_(3^n)(8) != 2*3^(n-2)")

        # (ii) <8> is exactly the cube subgroup.  Route: every 8^j is the cube
        # of 2^j (constructive), and the cubes number exactly |<8>|, so the
        # inclusion is an equality by counting.
        sub = {pow(8, j, modulus) for j in range(period)}
        check(len(sub) == period, f"L561 n={n}: |<8>| != period")
        for j in range(period):
            check(pow(pow(2, j, modulus), 3, modulus) == pow(8, j, modulus),
                  f"L561 n={n},j={j}: 8^j is not (2^j)^3")
        cubes = {pow(u, 3, modulus) for u in range(1, modulus) if u % 3}
        check(len(cubes) == period, f"L561 n={n}: |cubes| != period")
        check(sub == cubes, f"L561 n={n}: <8> != cubes")

        # (iii) the coset sits in 4,5 mod 9, so 1,2,3 are excluded
        for k, m in enumerate(values):
            check(m % 9 in (4, 5), f"L561 n={n},k={k}: M mod 9 = {m % 9}")
            check(1 <= m < modulus, f"L561 n={n},k={k}: M out of range")
        period_points += period

        # (iv) minimum 4, attained uniquely at k == -1 (mod period)
        check(min(values) == 4, f"L561 n={n}: min != 4")
        argmin = [k for k, m in enumerate(values) if m == 4]
        check(argmin == [period - 1], f"L561 n={n}: minimizers {argmin} != [-1]")

        # (v) the duality, EXHAUSTIVELY over the whole period.  t is obtained by
        # exact division and its dyadic congruence checked as 3^n t = -1
        # (mod 2^e) -- no modular inverse is computed anywhere.
        for k in range(period):
            m = values[k]
            e = 3 * k + 1
            num = (2 ** e) * m - 1
            check(num > 0 and num % modulus == 0,
                  f"L561 n={n},k={k}: 3^n does not divide 2^e M - 1")
            t = num // modulus
            check(0 < t < 2 ** e, f"L561 n={n},k={k}: t out of (0, 2^e)")
            check((modulus * t + 1) % (2 ** e) == 0,
                  f"L561 n={n},k={k}: 3^n t != -1 mod 2^e")
            check(m == (1 + modulus * t) // (2 ** e),
                  f"L561 n={n},k={k}: duality quotient mismatch")
            check((1 + modulus * t) % (2 ** e) == 0,
                  f"L561 n={n},k={k}: displayed quotient is not an integer")
            duality_points += 1

        minima[n] = min(values)

    # (vi) the consequence sentence is its own claim surface.  The right test is
    # that the full-period minimum does NOT grow with the conductor: it is the
    # same constant 4 for every n, while 3^n grows without bound.  (My first
    # formulation compared 4 against 3^(n-1), which is simply false at n=2 and
    # tested nothing about growth.)
    check(set(minima.values()) == {4},
          f"L561: full-period minima vary with the conductor: {minima}")
    check(all(minima[n] == minima[2] for n in minima),
          "L561: full-period minimum is conductor-dependent")
    return period_points, duality_points


# ===========================================================================
# L562: saturated-stretch survival law   (bit arithmetic only)
# ===========================================================================

def is_00_free_bits(x: int) -> bool:
    """No two adjacent zero bits below the leading one -- no string ops."""
    return (x | (x >> 1)) == (1 << x.bit_length()) - 1


def blocks_msb_to_lsb(x: int) -> list[int]:
    """Run lengths of ones, most significant first, by shifting."""
    out, run, started = [], 0, False
    for i in range(x.bit_length() - 1, -1, -1):
        if (x >> i) & 1:
            run += 1
            started = True
        elif started:
            out.append(run)
            run = 0
    out.append(run)
    return out


def v2_bits(y: int) -> int:
    return (y & -y).bit_length() - 1


def syr(x: int) -> tuple[int, int]:
    y = 3 * x + 1
    v = v2_bits(y)
    return y >> v, v


def seam_bits(x: int) -> int:
    """3x+1 as PREDICTED by the seam identity, rebuilt bit by bit.

    For odd 00-free x of bit length L:  y_0 = 0;  y_i = [x_i == x_(i-1)] for
    1 <= i <= L-1;  y_L = 0;  y_(L+1) = 1.
    """
    L = x.bit_length()
    y = 1 << (L + 1)
    for i in range(1, L):
        if ((x >> i) & 1) == ((x >> (i - 1)) & 1):
            y |= 1 << i
    return y


def saturated(x: int) -> bool:
    """Positionally saturated: odd, >= 3, 00-free, shape 1^a (01)^m."""
    if x < 3 or not x & 1 or not is_00_free_bits(x):
        return False
    return all(b == 1 for b in blocks_msb_to_lsb(x)[1:])


def check_l562(bound: int) -> tuple[int, int, int, int]:
    total = survivors = 0
    max_sat_stretch = max_free_stretch = 0
    for x in range(3, bound, 2):
        if not is_00_free_bits(x):
            continue
        total += 1
        bl = blocks_msb_to_lsb(x)
        a, m = bl[0], len(bl) - 1

        # the seam identity -- the load-bearing lemma of the proof
        check(seam_bits(x) == 3 * x + 1, f"L562 x={x}: seam identity fails")

        sx, v = syr(x)
        shape = all(b == 1 for b in bl[1:])
        # the dichotomy, both directions, on every input
        check(is_00_free_bits(sx) == shape, f"L562 x={x}: dichotomy fails")
        if not shape:
            continue
        survivors += 1
        if a >= 2:
            check(v == 2 * m + 1, f"L562 x={x}: v != 2m+1 on a>=2")
            check(sx == 3 * 2 ** (a - 1) - 1, f"L562 x={x}: S(x) formula on a>=2")
            check(sx == (1 << a) + (1 << (a - 1)) - 1,
                  f"L562 x={x}: 10 1^(a-1) binary form")
            check(blocks_msb_to_lsb(sx) == ([1, a - 1] if a >= 2 else [1]),
                  f"L562 x={x}: image block form")
        else:
            check(a == 1 and m >= 1, f"L562 x={x}: a=1 branch shape")
            check(x == (2 ** (2 * m + 2) - 1) // 3, f"L562 x={x}: a=1 closed form")
            check(3 * x + 1 == 2 ** (2 * m + 2), f"L562 x={x}: 3x+1 != 2^(2m+2)")
            check(v == 2 * m + 2, f"L562 x={x}: v != 2m+2 on a=1")
            check(sx == 1, f"L562 x={x}: S(x) != 1 on a=1")
            # the FALSE unrestricted formula must really be false here
            check(v != 2 * m + 1, f"L562 x={x}: a=1 does NOT refute v=2m+1")

        # re-entry only at a = 2
        check(saturated(sx) == (a == 2), f"L562 x={x}: re-entry not exactly a=2")

        # stretch bound under the saturated reading
        stretch, y = 1, sx
        while y > 1 and saturated(y):
            stretch += 1
            y = syr(y)[0]
        check(stretch <= 2, f"L562 x={x}: saturated stretch {stretch} > 2")
        max_sat_stretch = max(max_sat_stretch, stretch)

        # robustness: the same bound under the weaker reading of
        # "positionally saturated" as merely 00-free (the nucleus does not
        # define the phrase, so both readings are tested)
        run, y = 1, sx
        while y > 1 and is_00_free_bits(y):
            run += 1
            y = syr(y)[0]
        check(run <= 2, f"L562 x={x}: 00-free stretch {run} > 2")
        max_free_stretch = max(max_free_stretch, run)

    # the named witnesses and boundary cases, exactly as the nucleus states them
    for x, v, img in ((5, 4, 1), (21, 6, 1), (85, 8, 1), (341, 10, 1)):
        check(syr(x) == (img, v), f"L562 witness x={x}")
        mm = len(blocks_msb_to_lsb(x)) - 1
        check(v == 2 * mm + 2 and 2 * mm + 1 != v,
              f"L562 witness x={x}: claimed 2m+1 not refuted")
    check([syr(13)[0], syr(53)[0]] == [5, 5], "L562 tightness 13,53 -> 5")
    check(saturated(13) and saturated(53) and saturated(5),
          "L562 tightness: 13,53,5 all saturated")
    boundary = [5]
    for _ in range(3):
        boundary.append(syr(boundary[-1])[0])
    check(boundary == [5, 1, 1, 1], "L562 boundary orbit 5,1,1,1")
    check(not saturated(1) and syr(1) == (1, 2),
          "L562 boundary: 1 excluded and fixed")
    return total, survivors, max_sat_stretch, max_free_stretch


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bound", type=int, default=2 ** 22)
    ap.add_argument("--nmax", type=int, default=8)
    args = ap.parse_args()

    pp, dp = check_l561(args.nmax)
    print(f"L561: n=2..{args.nmax}, full-period points={pp}, "
          f"duality points={dp} (EXHAUSTIVE over every k, inverse-free route)")
    total, surv, sat, free = check_l562(args.bound)
    print(f"L562: odd 00-free x in [3,{args.bound})={total}, "
          f"survival-shape={surv}, max saturated stretch={sat}, "
          f"max 00-free stretch={free} (bit-arithmetic route + seam identity)")
    if violations:
        print(f"INDEPENDENT CHECK FAILED: {len(violations)} violation(s)")
        sys.exit(1)
    print("INDEPENDENT CHECK PASS: zero violations, exact integer arithmetic")


if __name__ == "__main__":
    main()
