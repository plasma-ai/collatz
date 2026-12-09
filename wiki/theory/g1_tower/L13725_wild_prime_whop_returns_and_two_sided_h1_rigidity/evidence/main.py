#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact integer verification for L13725.

Verifies:
  1. Clause (a): exact affine-line realizers m_0(t) for W = 1, 2, 3.
  2. Clause (b): 2 - alpha = 0.4150374992..., exact W = 1 equal-bank returns
     for d_0 <= 40 (3 solutions), and bridge-vector 3^{e_3} cancellation.
  3. Clause (c): C_rig(2/5) = 49.8235426128..., B_0 < A_0, and live L1452
     composed-identity + sharp stretch-toll verification on Collatz orbits.
"""

from __future__ import annotations

import math
import sys
import time
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 60

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    if n == 0:
        raise RuntimeError('v2(0) undefined')
    return (abs(n) & -abs(n)).bit_length() - 1


def step_anchor(d: int, m: int) -> tuple[int, int, int]:
    """Execute one consecutive-anchor hop returning (g, d_next, m_next)."""
    val = (3**d) * m - 1
    g = v2(val)
    rem = (val >> g) + 1
    d_next = v2(rem)
    m_next = rem >> d_next
    return g, d_next, m_next


def check_affine_line(d0: int, m0: int, w_hops: int) -> bool:
    """Verify exact affine-line parameterization for a W-hop anchor chain."""
    ds = [d0]
    gs: list[int] = []
    ms = [m0]
    for _ in range(w_hops):
        g, dn, mn = step_anchor(ds[-1], ms[-1])
        gs.append(g)
        ds.append(dn)
        ms.append(mn)
    a_list = [gs[i] + ds[i + 1] for i in range(w_hops)]
    a_tot = sum(a_list)
    mod = 1 << (a_tot + 1)
    m0_min = m0 % mod
    if m0_min % 2 == 0:
        return False
    # Recompute minimal chain
    min_ms = [m0_min]
    for i in range(w_hops):
        g, dn, mn = step_anchor(ds[i], min_ms[-1])
        if g != gs[i] or dn != ds[i + 1]:
            return False
        min_ms.append(mn)
    # Test t = 0..5
    for t in range(6):
        mt = m0_min + mod * t
        cur_m = mt
        pref_a = 0
        pref_d = 0
        for i in range(w_hops):
            expected_mi = min_ms[i] + (3**pref_d) * (1 << (a_tot + 1 - pref_a)) * t
            if cur_m != expected_mi or cur_m % 2 == 0:
                return False
            g, dn, mn = step_anchor(ds[i], cur_m)
            if g != gs[i] or dn != ds[i + 1]:
                return False
            pref_a += a_list[i]
            pref_d += ds[i]
            cur_m = mn
        if cur_m != min_ms[w_hops] + (3**pref_d) * 2 * t:
            return False
    return True


def check_live_l1452_toll() -> bool:
    """Verify L1452 exact composed identity (with o_l > 0 stretches) and sharp toll bound."""
    saw_nonzero_odd_stretch = False
    for seed in (27, 703, 989345275647):
        x = seed
        while x % 2 == 0:
            x //= 2
        # Build 3 multi-step hops where each stretch includes >= 1 intermediate odd step (o_l > 0)
        # Recall y_t = x_t + 1 satisfies y_{t+1} = (3/2) y_t - 1/2 (odd) and (y_t + 1)/2 (even).
        # More cleanly, starting from anchor x_a = 2^{d_a} m_a - 1:
        # after d_a odd steps we hit even x_e = 3^{d_a} m_a - 1 (y_e = 3^{d_a} m_a).
        # Over an arbitrary stretch of G_l steps containing o_l odd steps, exact affine propagation gives:
        #   2^{G_l} (x_{next} + 1) = 3^{d_l + o_l} m_l + A_l  (with A_l = 2^{G_l} (x_{next}+1) - 3^{d_l+o_l} m_l).
        # At the next anchor x_{next} + 1 = 2^{d_{next}} m_{next}, so 2^{G_l + d_{next}} m_{next} = 3^{d_l + o_l} m_l + A_l.
        hops: list[tuple[int, int, int, int, int]] = []  # (d_l, m_l, G_l, o_l, A_l)
        for _ in range(3):
            if x <= 1:
                break
            d_l = v2(x + 1)
            m_l = (x + 1) >> d_l
            for _ in range(d_l):
                x = (3 * x + 1) // 2
            # Run a stretch of G_l steps ending at an odd anchor with at least 1 odd step inside the stretch
            g_l = 0
            o_l = 0
            # Step 1: leave the even exit
            while x % 2 == 0:
                x //= 2
                g_l += 1
            # Step 2: include one intermediate anchor's odd run + its even exit so o_l > 0
            if x > 1:
                while x % 2 == 1:
                    x = (3 * x + 1) // 2
                    g_l += 1
                    o_l += 1
                while x % 2 == 0:
                    x //= 2
                    g_l += 1
            if o_l > 0:
                saw_nonzero_odd_stretch = True
            a_l = (1 << g_l) * (x + 1) - (3 ** (d_l + o_l)) * m_l
            if a_l <= 0:
                return False
            # Sharp L1452 stretch-toll inequality: A_l <= 2^{G_l} * (3/2)^{o_l} <=> A_l * 2^{o_l} <= 3^{o_l} * 2^{G_l}
            if a_l * (1 << o_l) > (3**o_l) * (1 << g_l):
                return False
            hops.append((d_l, m_l, g_l, o_l, a_l))
        if len(hops) < 2:
            continue
        d_end = v2(x + 1)
        m_b = (x + 1) >> d_end
        m_a = hops[0][1]
        # Composed exact identity: 2^N m_b = 3^D m_a + sum_{l=0}^{m-1} 3^{alpha_l} 2^{beta_l} A_l
        n_steps = [
            hops[idx][2] + (hops[idx + 1][0] if idx + 1 < len(hops) else d_end)
            for idx in range(len(hops))
        ]
        d_steps = [hops[idx][0] + hops[idx][3] for idx in range(len(hops))]
        n_tot = sum(n_steps)
        d_tot = sum(d_steps)
        e_exact = 0
        for idx, (_d_l, _m_l, _g_l, _o_l, a_l) in enumerate(hops):
            alpha_l = sum(d_steps[idx + 1 :])
            beta_l = sum(n_steps[:idx])
            e_exact += (3**alpha_l) * (1 << beta_l) * a_l
        lhs = (1 << n_tot) * m_b
        rhs = (3**d_tot) * m_a + e_exact
        if lhs != rhs or e_exact <= 0:
            return False
    return saw_nonzero_odd_stretch


def main(argv: list[str] | None = None) -> int:
    """Run the L13725 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13725: wild-prime W-hop returns and two-sided H1 rigidity.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13725 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (a): affine-line realizers for W = 1, 2, 3
    aff_ok = (
        check_affine_line(3, 5, 1)
        and check_affine_line(4, 15, 2)
        and check_affine_line(2, 11, 3)
    )
    chk.check('Clause (a): exact affine-line realizers for W = 1, 2, 3', aff_ok)

    # 2. Clause (b): 2 - alpha threshold and W = 1 equal-bank return enumeration
    two_minus_alpha = 2 - ALPHA
    sols_w1: list[tuple[int, int, int, int]] = []
    d_max = 25 if quick else 40
    for d0 in range(1, d_max + 1):
        # m (2^(g0 + d1) - 3^d0) = 2^g0 - 1 => 2^(g0 + d1) > 3^d0 and
        # 2^(g0 + d1) - 3^d0 <= 2^g0 - 1 => d1 = 1 is forced when 2^g0 >= 3^d0
        # Exhaustively test all (g0, d1) with 2^(g0 + d1) > 3^d0 and 2^(g0 + d1) - 3^d0 <= 2^g0 - 1
        lo_a = (3**d0).bit_length()
        for a0 in range(lo_a, lo_a + 3):
            diff = (1 << a0) - (3**d0)
            for d1 in range(1, a0):
                g0 = a0 - d1
                num = (1 << g0) - 1
                if num % diff == 0:
                    m = num // diff
                    if m >= 1 and m % 2 == 1:
                        g_chk, d1_chk, m1_chk = step_anchor(d0, m)
                        if g_chk == g0 and d1_chk == d1 and m1_chk == m:
                            sols_w1.append((d0, g0, d1, m))
    # Bridge-vector 3^{e_3} cancellation check on (3, 4, 1, 3) where m = 3
    z0 = 3 * (1 << 5)
    z1 = 1
    z2 = -(1 << 4)
    g_i = math.gcd(z0, math.gcd(z1, z2))
    bridge_ok = (z0 + z1 + z2 == 3 * (3**3)) and (g_i == 1)
    chk.check(
        'Clause (b): 2 - alpha = 0.4150374992..., exact W=1 returns {(1,1,1,1),(2,3,1,1),(3,4,1,3)}',
        bool(iv.mpf('0.4150374992') < two_minus_alpha < iv.mpf('0.4150374993'))
        and sols_w1 == [(1, 1, 1, 1), (2, 3, 1, 1), (3, 4, 1, 3)]
        and bridge_ok,
    )

    # 3. Clause (c): C_rig(2/5) = 49.8235426128..., B_0 < A_0, and live L1452 toll check
    a0 = iv.mpf(2) / 5
    f0 = 1 - ALPHA * (1 - a0)
    q0 = (ALPHA + 1) * a0 - 1
    c_rig = 1 / q0 + 1 / f0
    b0 = ALPHA / q0
    chk.check(
        'Clause (c): C_rig(2/5) = 49.8235426128..., B_0 = 46.6371189427... < A_0, live L1452 tolls',
        bool(iv.mpf('0.0490224995') < f0 < iv.mpf('0.0490224996'))
        and bool(iv.mpf('0.0339850002') < q0 < iv.mpf('0.0339850003'))
        and bool(iv.mpf('49.8235426128') < c_rig < iv.mpf('49.8235426129'))
        and bool(iv.mpf('46.6371189427') < b0 < iv.mpf('46.6371189428'))
        and bool((ALPHA - 1) * f0 < q0)
        and check_live_l1452_toll(),
    )

    elapsed = time.time() - t0
    print(f'L13725 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
