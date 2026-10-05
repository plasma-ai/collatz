#!/usr/bin/env python3
"""Leg B -- JUMP_X layer parametrization, attacked by modular arithmetic.

Re-derives the z_t data of the displayed statement from first principles
(CRT solve of 3z == -1 mod 2^(t+1) plus the odd-w branch pick) and checks
the author's closed form z_t = (2^(t+1) r_t - 1)/3 with r_t = 1 (t odd),
5 (t even) against it, across shallow and very deep t. Full-period
enumeration at small t; exact modular spot checks at big t (up to t = 200,
members far beyond any window). Exact integer arithmetic only; no floats.

Would-fail inputs: a wrong r_t parity rule, a z_t that is not the odd-w
branch, a layer that is not exactly one class mod 2^(t+2), or a z_t + 1
with nu2 != 1 (which would break the K = 1 CLIMB/JUMP_X disjointness pin).
"""

import sys

FAILURES = []


def check(name, ok):
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
    if not ok:
        FAILURES.append(name)


def nu2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def z_crt(t):
    """Representative of {z : nu2(3z+1) = t+1} mod 2^(t+2), CRT route."""
    mod = 1 << (t + 1)
    z0 = (-pow(3, -1, mod)) % mod
    for z in (z0, z0 + mod):
        w, rem = divmod(3 * z + 1, mod)
        if rem == 0 and w % 2 == 1:
            return z
    raise AssertionError(f"no odd-w branch at t={t}")


def z_closed(t):
    """The author's displayed closed form (fails loudly if not integral)."""
    r_t = 1 if t % 2 == 1 else 5
    num = (1 << (t + 1)) * r_t - 1
    assert num % 3 == 0, f"closed form not integral at t={t}"
    return num // 3


def main():
    ts = list(range(1, 25)) + [40, 99, 100, 199, 200]

    ok = all(
        ((1 << (t + 1)) * (1 if t % 2 == 1 else 5)) % 3 == 1 for t in ts
    )
    check("B1 r_t parity law: 2^(t+1) r_t == 1 mod 3, r_t = 1/5 by "
          "parity of t", ok)

    ok = True
    for t in ts:
        zc = z_closed(t)
        ok &= zc == z_crt(t) % (1 << (t + 2))
        ok &= zc % 2 == 1
    check("B2 closed form z_t = (2^(t+1) r_t - 1)/3 is an odd integer "
          "and equals the CRT/odd-branch representative", ok)

    ok = all(nu2(3 * z_closed(t) + 1) == t + 1 for t in ts)
    check("B3 nu2(3 z_t + 1) = t + 1 exactly", ok)

    ok = all(nu2(z_closed(t) + 1) == 1 for t in ts)
    check("B4 nu2(z_t + 1) = 1 (the K = 1 CLIMB/JUMP_X disjointness "
          "pin: no member has nu2(x+1) >= t_min)", ok)

    ok = True
    for t in range(1, 13):
        period = 1 << (t + 3)
        zt = z_closed(t) % (1 << (t + 2))
        layer = {z for z in range(1, period + 1)
                 if nu2(3 * z + 1) == t + 1}
        cls = {z for z in range(1, period + 1)
               if z % (1 << (t + 2)) == zt}
        ok &= layer == cls and len(layer) == 2
    check("B5 full-period t <= 12: {z : nu2(3z+1) = t+1} is exactly one "
          "class mod 2^(t+2)", ok)

    ok = True
    for t in (40, 99, 100, 199, 200):
        zt = z_closed(t)
        for j in (0, 1, 2, 7):
            ok &= nu2(3 * (zt + j * (1 << (t + 2))) + 1) == t + 1
        ok &= nu2(3 * (zt + (1 << (t + 1))) + 1) >= t + 2
        ok &= nu2(3 * (zt + 1) + 1) <= t
        ok &= nu2(3 * (zt + (1 << t)) + 1) <= t
    check("B6 deep-t spot checks (t up to 200): in-class members hit "
          "depth exactly, half-period shift overshoots, off-class "
          "members undershoot", ok)

    if FAILURES:
        print(f"\nleg_b: {len(FAILURES)} FAILURE(S)")
        return 1
    print("\nleg_b: all checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
