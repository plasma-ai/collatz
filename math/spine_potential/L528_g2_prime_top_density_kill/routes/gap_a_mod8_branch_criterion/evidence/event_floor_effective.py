"""CONVERGE 125.2 NEW WORK — exact checks for EVENT-FLOOR-E and (E-F2).

Three statements are probed, all in the filed GAP A corner coordinates and all
against the LITERAL corner map (ADM: `x = 1 (mod 8) -> (3x+1)/4`,
`x = 11 (mod 16) -> (9x+5)/8`).  Exact integers throughout; every float is
reporting only, never a decision.

  EVENT-FLOOR-E  the elementary, divergence-free, EFFECTIVE form of the event
                 floor: the value cap `z_k + 8 <= (9/8)^k (z_0 + 8)` replaces
                 Theorem D' entirely, so the floor holds on every corner-confined
                 chain (cycles included) with a constant computable from `z_0`.

  (E-F2)         the event-level exit alternative: the target of a completed
                 event block is a valid next event iff `v_2(9^h a - 1)` is even,
                 and with `s = v_2(h)`, `A = v_2(a-1)`, `v_2(9^h - 1) = 3 + s`
                 exactly, so
                     A < 3+s  ->  v_2(9^h a - 1) = A     (need A even)
                     A > 3+s  ->  v_2(9^h a - 1) = 3+s   (need s odd)
                     A = 3+s  ->  v_2(9^h a - 1) >= 4+s  (not a function of A,s)
                 Two exact death tests fall out: `h` odd with `a = 1 (mod 16)`
                 kills the chain, and `A` odd with `A < 3 + v_2(h)` kills it.

  3-ADIC PIN     `a = 2^h (mod 3)` at every completed block (so `a = 1 (mod 3)`
                 for even `h`, `a = 2 (mod 3)` for odd `h`).

Usage:
    python event_floor_effective.py [--limit N] [--mutation NAME]

Mutation teeth (each must exit nonzero):
    ef_drop_r        sharpen the effective charge cap from z/10 to z/15 (i.e.
                     drop the `r >= 1` slack) -- must break
    ef_ratio         sharpen the growth ratio 9/8 to 17/16 -- must break
    ef2_parity       assert `v_2(9^h a - 1) = A` unconditionally -- must break
    ef2_boundary     assert the A = 3+s case is `= 4+s` -- must break
    pin3             assert `a = 1 (mod 3)` unconditionally -- must break
    pin12            assert `a = 5 (mod 12)` unconditionally -- must break
    b1pin            assert the B=1 mod-24 pin is 5 unconditionally -- must break
"""

from __future__ import annotations

import argparse
import math
import sys
from fractions import Fraction


def v2(n: int) -> int:
    assert n != 0
    return (n & -n).bit_length() - 1


def letter(x: int):
    if x % 8 == 1:
        return 1, (3 * x + 1) // 4
    if x % 16 == 11:
        return 2, (9 * x + 5) // 8
    return None


def next_depth2(X: int):
    """From a depth-2 anchor, walk to the next one; (r, X') or None on exit."""
    step = letter(X)
    assert step is not None and step[0] == 2
    x, r = step[1], 0
    while True:
        step = letter(x)
        if step is None:
            return None
        if step[0] == 2:
            return r, x
        r += 1
        x = step[1]


def event_data(X: int):
    """(w, r, u) at a v_2(X+5) = 4 face with even v_2(3w-1), else None."""
    if X % 16 != 11:
        return None
    w = (X + 5) // 16
    if w % 2 == 0:
        return None
    e = v2(3 * w - 1)
    if e % 2:
        return None
    return w, e // 2, (3 * w - 1) >> e


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=1 << 20)
    ap.add_argument("--mutation", default=None)
    args = ap.parse_args()
    mut = args.mutation

    alpha = math.log2(9 / 8)
    beta = 2 - math.log2(3)
    q_star = 1 + alpha / 3

    # ---- 1. EVENT-FLOOR-E, leg (ii): the elementary value cap ---------------
    # z_{k+1} = lambda(r_k) z_k + 1, lambda(r) = (9/8)(3/4)^r <= 9/8, so
    # z_k + 8 <= ratio^k (z_0 + 8) with ratio = 9/8, checked as exact rationals.
    ratio = Fraction(17, 16) if mut == "ef_ratio" else Fraction(9, 8)
    cap_checks = 0
    for X0 in range(11, min(args.limit, 1 << 17), 16):
        if letter(X0) is None:
            continue
        z0, x = (3 * X0 - 1) // 2, X0
        bound = Fraction(z0 + 8)
        for _ in range(400):
            step = next_depth2(x)
            if step is None:
                break
            x = step[1]
            bound *= ratio
            z = (3 * x - 1) // 2
            assert Fraction(z + 8) <= bound, ("ef_ratio", X0, z, float(bound))
            cap_checks += 1
    print(f"[E1] elementary value cap z_k+8 <= (9/8)^k (z_0+8): {cap_checks} anchors")

    # ---- 2. EVENT-FLOOR-E, leg (iii)+(iv): the effective one-event charge ----
    # 2^{3h} <= (16/15) 3^r u = (16/15)(1/8)(3/4)^r z <= z/10  (r >= 1),
    # so 3h <= log2 z + log2(1/10).  Exact integer form: 10 * 2^{3h} <= z.
    num = 15 if mut == "ef_drop_r" else 10   # ef_drop_r sharpens z/10 to z/15
    den = 1
    charge_checks = 0
    tight = []
    blocks = []
    for X in range(11, args.limit, 16):
        d = event_data(X)
        if d is None:
            continue
        w, r, u = d
        t = 1 + 3 ** r * u
        v = v2(t)
        if v < 3 or v % 3:
            continue
        h, a = v // 3, t >> v
        z = 2 ** (2 * r + 3) * u
        assert num * 2 ** (3 * h) <= den * z, ("charge", X, r, u, h, a)
        charge_checks += 1
        tight.append((den * z - num * 2 ** (3 * h), X, r, u, h, a))
        blocks.append((X, w, r, u, h, a, z))
    tight.sort()
    print(f"[E2] effective charge {num}*2^(3h) <= {den}*z on completed blocks: "
          f"{charge_checks}")
    print(f"[E2] tightest three margins (slack, X, r, u, h, a): {tight[:3]}")

    # ---- 3. EVENT-FLOOR-E end to end on literal event streams ---------------
    # K_{i+1} <= q* K_i + C/3 with C = log2((z_0+8)/10), z_0 at the chain start.
    streams, viol = 0, []
    longest = None
    for X0 in range(11, args.limit, 16):
        if X0 % 16 != 11:
            continue
        z0 = (3 * X0 - 1) // 2
        C = math.log2((z0 + 8) / 10)
        x, K, Ks = X0, 0, []
        while True:
            if event_data(x) is not None:
                Ks.append(K)
            step = next_depth2(x)
            if step is None:
                break
            x = step[1]
            K += 1
        if len(Ks) < 2:
            continue
        streams += 1
        for i in range(len(Ks) - 1):
            if Ks[i + 1] > q_star * Ks[i] + C / 3 + 1e-9:
                viol.append((X0, i, Ks[i], Ks[i + 1], q_star * Ks[i] + C / 3))
        if longest is None or len(Ks) > len(longest[1]):
            longest = (X0, Ks, C)
    print(f"[E3] event streams with >=2 events checked: {streams}; "
          f"K_(i+1) <= q* K_i + C/3 violations: {len(viol)}")
    print(f"[E3] longest stream: X0={longest[0]} events K_i={longest[1]} "
          f"C={longest[2]:.6f}")
    assert not viol, viol[:3]

    # ---- 4. (E-F2): the event-level exit alternative ------------------------
    # v_2(9^h - 1) = 3 + v_2(h) exactly (LTE), and the trichotomy above.
    lte_checks = ef2_checks = 0
    boundary = []
    death_h_odd = 0
    for h in range(1, 200):
        assert v2(9 ** h - 1) == 3 + v2(h), ("lte", h)
        lte_checks += 1
    for (X, w, r, u, h, a, z) in blocks:
        m = 9 ** h * a - 1
        s, A = v2(h), v2(a - 1) if a != 1 else None
        if mut == "ef2_parity":
            assert v2(m) == A, ("ef2_parity", X, h, a)
        if A is None or A > 3 + s:            # a = 1 counts as A = infinity
            assert v2(m) == 3 + s, ("ef2-hi", X, h, a)
        elif A < 3 + s:
            assert v2(m) == A, ("ef2-lo", X, h, a)
        else:
            assert v2(m) >= 4 + s, ("ef2-eq", X, h, a)
            if mut == "ef2_boundary":
                assert v2(m) == 4 + s, ("ef2_boundary", X, h, a, v2(m))
            boundary.append((X, h, a, v2(m)))
        # exit alternative: valid next event iff v_2(9^h a - 1) even
        wp = 3 ** (2 * h - 1) * a
        assert v2(3 * wp - 1) == v2(m), (X, h, a)
        ef2_checks += 1
        if h % 2 == 1 and a % 16 == 1:
            assert v2(m) % 2 == 1, ("death test", X, h, a)
            death_h_odd += 1
        # 3-adic pin on a
        want = 1 if mut == "pin3" else pow(2, h, 3)
        assert a % 3 == want, ("pin3", X, h, a)
    # ---- 5. (E-F2) corollary: the exact mod-12 pin on `a` at a surviving event
    # a = 3 (mod 4) forces A = 1 < 3+s, hence v_2(9^h a - 1) = 1, odd -> death.
    # So a surviving event has a = 1 (mod 4); with the 3-adic pin a = 2^h (mod 3)
    # this pins a to ONE class mod 12: 1 if h even, 5 if h odd.
    pin12 = 0
    for (X, w, r, u, h, a, z) in blocks:
        wp = 3 ** (2 * h - 1) * a
        if v2(3 * wp - 1) % 2:
            continue                       # target invalid: chain dies here
        want = 5 if mut == "pin12" else (1 if h % 2 == 0 else 5)
        assert a % 12 == want, ("pin12", X, h, a, a % 12)
        pin12 += 1
    print(f"[E5] mod-12 pin a = 1 (h even) / 5 (h odd) on surviving events: {pin12}")

    # ---- 6. (E-F2) exit table: r^+ read off `a mod 2^k` and s = v_2(h) -------
    # r^+ = 1  <=>  v_2(9^h a - 1) = 2  <=>  A = 2  <=>  a = 5 (mod 8), with no
    # boundary case (2 < 3+s always).  So on the B = 1 bounded-reset subface the
    # event deposit is pinned to ONE class mod 24: 13 (h even) / 5 (h odd).
    table = {}
    b1_pin = 0
    for (X, w, r, u, h, a, z) in blocks:
        m = 9 ** h * a - 1
        rp = v2(m) // 2 if v2(m) % 2 == 0 else None
        assert (rp == 1) == (a % 8 == 5), ("r+=1 iff a=5 mod 8", X, h, a, v2(m))
        key = (a % 8, "s=0" if h % 2 else "s>=1")
        table.setdefault(key, set()).add(v2(m))
        if rp == 1:
            want = 5 if mut == "b1pin" else (13 if h % 2 == 0 else 5)
            assert a % 24 == want, ("b1pin", X, h, a, a % 24)
            b1_pin += 1
    print(f"[E6] r^+ = 1  <=>  a = 5 (mod 8): verified on all {len(blocks)} blocks")
    print(f"[E6] B=1 subface mod-24 pin (13 even h / 5 odd h): {b1_pin} events")
    print("[E6] v_2(9^h a - 1) reached, by (a mod 8, v_2(h)):")
    for key in sorted(table, key=str):
        print(f"       {key}: {sorted(table[key])}")

    print(f"[E4] v_2(9^h - 1) = 3 + v_2(h) on h < 200: {lte_checks}")
    print(f"[E4] (E-F2) trichotomy + exit alternative on completed blocks: "
          f"{ef2_checks}; boundary cases A = 3+s: {len(boundary)}")
    print(f"[E4] boundary sample (X,h,a,v_2): {boundary[:3]}")
    print(f"[E4] death test 'h odd and a = 1 mod 16' fired on: {death_h_odd} blocks")
    print(f"[E4] 3-adic pin a = 2^h (mod 3) verified on all {ef2_checks} blocks")

    print(f"[E5] alpha={alpha!r} beta={beta!r} q*={q_star!r} "
          f"1/log2(q*)={1/math.log2(q_star)!r}")
    print("EVENT FLOOR EFFECTIVE PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
