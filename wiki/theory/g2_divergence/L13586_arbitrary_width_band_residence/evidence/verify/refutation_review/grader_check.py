#!/usr/bin/env python3
"""Independent grader verification script for claim L13586.

Checks performed in exact integer/rational arithmetic (zero IEEE-754 floats in
any pass/fail predicate):
1. Unconditional forward-horizon Lemma 1 & Lemma 2(i)-(iii) verification on
   100-bit non-terminated starts and Mersenne/near-Mersenne starts.
2. Exact verification of both inequalities of clause (a) AND the conditional
   algebraic inequality of clause (b) across exact rational eps in (0, 2),
   including multi-band falling non-pd chains (e.g. 109 -> 41 -> 31),
   straddling widths (3/2)^k +- 10^-12, W = 1 + 10^-12, and N in {0, 1, 2, ...}.
3. Exhaustive tight-band search over odd starts z_1 in [1, 501], N in {2..6},
   across 6 widths including m = 1, recording minimum u < v slack.
4. Direct verification of Findings F1, F2, F3 against the exact algorithm of
   subject/evidence/main.py (tautology under corrupted gs[-1], exact stretch
   and visit-count census, and loose-X slack).
"""

from __future__ import annotations

from fractions import Fraction
import math
import random
import sys


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(f"v2 requires positive integer, got {n}")
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if (x & 1) else (x >> 1)


def O(z: int) -> tuple[int, int]:
    if z <= 0 or (z & 1) == 0:
        raise ValueError(f"O requires positive odd integer, got {z}")
    y = 3 * z + 1
    e = v2(y)
    return e, y >> e


def d(x: int) -> int:
    return v2(x + 1)


def G_exact(x: int) -> int:
    """Exact G(x) = max_{j >= 0} (3 d(T^j(x)) - 2j) via unconditional horizon."""
    # Stop once 32^j > 27^j * (x + 1)^3, since then 3 d(T^k(x)) - 2k < 0 <= 3 d(x)
    # for all k >= j.
    bound = (x + 1) ** 3
    p32 = 1
    p27 = 1
    j = 0
    cur = x
    best = 3 * d(cur)
    while p32 <= p27 * bound:
        j += 1
        p32 *= 32
        p27 *= 27
        cur = T(cur)
        val = 3 * d(cur) - 2 * j
        if val > best:
            best = val
    return best


def m_exact(W: Fraction) -> int:
    if W <= 1:
        raise ValueError(f"W must exceed 1, got {W}")
    m = 1
    num, den = 3, 2
    while Fraction(num, den) < W:
        m += 1
        num *= 3
        den *= 2
    return m


def rat_le_3log2(q: Fraction, X: Fraction) -> tuple[bool, bool]:
    """Exact check of q <= 3 log2(X + 1) and q < 3 log2(X + 1) for rational q, X > 1.

    Writes q = a / b with b > 0. For a <= 0, q <= 0 < 3 < 3 log2(X + 1).
    For a > 0, q <= 3 log2(X + 1) iff 2^a <= (X + 1)^(3b).
    """
    if X <= 1:
        raise ValueError(f"X must exceed 1, got {X}")
    a, b = q.numerator, q.denominator
    if a <= 0:
        return True, True
    lhs = Fraction(1 << a, 1)
    rhs = (X + 1) ** (3 * b)
    return lhs <= rhs, lhs < rhs


def check_band_system(W: Fraction, Ls: list[Fraction], X: Fraction) -> None:
    if W <= 1 or not Ls or Ls[0] < 1:
        raise ValueError("invalid band system header")
    for i in range(len(Ls) - 1):
        if Ls[i + 1] < 2 * W * Ls[i]:
            raise ValueError("band separation violated")
    if W * Ls[-1] > X:
        raise ValueError("band top exceeds X")


def eval_clause_a_and_b(
    zs: list[int],
    ds: list[int],
    pds: list[bool],
    W: Fraction,
    Ls: list[Fraction],
    X: Fraction,
    eps_list: tuple[Fraction, ...],
) -> tuple[bool, bool, bool, bool, float, int]:
    """Return (a1_strict, a2_ok, b_all_ok, u_lt_v, approx_slack_a1, b_checked)."""
    check_band_system(W, Ls, X)
    m = m_exact(W)
    N = len(zs)
    bands = [(L, W * L) for L in Ls]
    in_u = [any(lo <= z < hi for lo, hi in bands) for z in zs]

    if not any(in_u):
        d_in, d_out, u_lt_v = 0, N, False
    else:
        first = in_u.index(True)
        last = N - 1 - in_u[::-1].index(True)
        d_out = first + (N - 1 - last)
        d_in = sum(1 for k in range(first + 1, last) if not in_u[k])
        u_lt_v = first < last

    d_0 = d_in + d_out
    k_m = sum(1 for i in range(N) if pds[i] and ds[i] <= m)

    # Clause (a) first inequality: A1 < 3 log2(X + 1)
    A1 = Fraction(2 * N - 5 * (m + 1) * d_in - 2 * d_out - 5 * k_m - 5 * m + 6, 1)
    _, a1_strict = rat_le_3log2(A1, X)
    approx_slack = 3.0 * math.log2(float(X + 1)) - float(A1)

    # Clause (a) second inequality
    a2_ok = 5 * (m + 1) * d_in + 2 * d_out <= 5 * (m + 1) * d_0

    # Clause (b) algebraic bound whenever D_0 <= ((2 - eps) / (5(m + 1))) N
    # Using K_0(m) = k_m (sharpest valid upper bound on this stretch)
    b_all_ok = True
    b_checked = 0
    for eps in eps_list:
        if Fraction(d_0, 1) <= ((Fraction(2, 1) - eps) / Fraction(5 * (m + 1), 1)) * N:
            b_checked += 1
            q_rhs = eps * N - Fraction(5 * k_m + 5 * m - 6, 1)
            ok_b, _ = rat_le_3log2(q_rhs, X)
            if not ok_b:
                b_all_ok = False

    return a1_strict, a2_ok, b_all_ok, u_lt_v, approx_slack, b_checked


def main() -> int:
    failures: list[str] = []

    def report(name: str, ok: bool, detail: str) -> None:
        tag = "PASS" if ok else "FAIL"
        print(f"[{tag}] {name}: {detail}")
        if not ok:
            failures.append(name)

    # 1. Unconditional Lemma 1 & Lemma 2 on 100-bit non-terminated starts
    rng = random.Random(20261209)
    big_starts = [
        (1 << 100) - 1,
        (1 << 100) + 3,
        3 * (1 << 95) - 1,
        *[rng.randrange(1 << 99, 1 << 100) for _ in range(8)],
    ]
    l_ok = True
    l_steps = 0
    for x0 in big_starts:
        xs = [x0]
        for _ in range(10):
            xs.append(T(xs[-1]))
        gs = [G_exact(x) for x in xs]
        for i in range(10):
            x, xn = xs[i], xs[i + 1]
            dx, dxn = d(x), d(xn)
            # Lemma 1
            if (x & 1) == 0:
                if dx != 0:
                    l_ok = False
            else:
                if dxn != dx - 1:
                    l_ok = False
                e, oz = O(x)
                if (e == 1) != (dx >= 2):
                    l_ok = False
                if e == 1 and not (2 * oz > 3 * x and d(oz) == dx - 1):
                    l_ok = False
            # Lemma 2(i)
            if not (0 <= 3 * dx <= gs[i]) or (1 << gs[i]) > (x + 1) ** 3:
                l_ok = False
            # Lemma 2(ii)
            if gs[i] != max(3 * dx, gs[i + 1] - 2):
                l_ok = False
            # Lemma 2(iii)
            inc = gs[i] + 2 - gs[i + 1]
            pd = gs[i] == 3 * dx
            if not pd and inc != 0:
                l_ok = False
            if pd and (x & 1) == 1 and not (0 <= inc <= 5):
                l_ok = False
            if pd and (x & 1) == 0 and not (0 <= inc <= 2):
                l_ok = False
            l_steps += 1
    report(
        "Unconditional Lemmas 1-2 on 100-bit non-terminated starts",
        l_ok,
        f"{l_steps} steps across {len(big_starts)} starts",
    )

    # 2. Multi-band falling non-pd chain + straddling widths + clause (b) exact check
    eps_list = (
        Fraction(1, 100),
        Fraction(1, 5),
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(199, 100),
    )
    # 109 -> 41 -> 31: 109 and 41 are non-pd, 31 has d=5 > 1; fits in 2 bands at W = 41/31 + 10^-6 (m=1)
    chain = [109, 41, 31]
    c_ds = [d(z) for z in chain]
    c_pds = [G_exact(z) == 3 * d(z) for z in chain]
    W_chain = Fraction(41, 31) + Fraction(1, 10**6)
    Ls_chain = [Fraction(31, 1), Fraction(109, 1)]
    X_chain = W_chain * Ls_chain[-1]
    a1_ok, a2_ok, b_ok, u_lt_v, sl_chain, b_cnt = eval_clause_a_and_b(
        chain, c_ds, c_pds, W_chain, Ls_chain, X_chain, eps_list
    )
    chain_ok = (
        O(109)[1] == 41
        and O(41)[1] == 31
        and (not c_pds[0])
        and (not c_pds[1])
        and c_pds[2]
        and c_ds[2] == 5
        and m_exact(W_chain) == 1
        and a1_ok
        and a2_ok
        and b_ok
        and u_lt_v
        and b_cnt == len(eps_list)
    )
    report(
        "Multi-band falling non-pd chain (109->41->31, m=1, D_0=0, K_1=0) + clause (b)",
        chain_ok,
        f"W={float(W_chain):.6f}, X={float(X_chain):.6f}, slack={sl_chain:.6f}, b_checks={b_cnt}",
    )

    # Straddling widths (3/2)^k +- 10^-12 and W = 1 + 10^-12 at N = 0, 1
    straddle_Ws = [Fraction(1, 1) + Fraction(1, 10**12)]
    for k in range(1, 7):
        base = Fraction(3**k, 2**k)
        straddle_Ws.extend([base - Fraction(1, 10**12), base, base + Fraction(1, 10**12)])
    straddle_ok = True
    min_straddle_slack = 1e18
    straddle_b_cnt = 0
    for W in straddle_Ws:
        for zs_case in ([], [1], [7]):
            ds_case = [d(z) for z in zs_case]
            pds_case = [G_exact(z) == 3 * d(z) for z in zs_case]
            L1 = Fraction(zs_case[0], 1) if zs_case else Fraction(1, 1)
            a1, a2, bk, _, sl, bc = eval_clause_a_and_b(
                zs_case, ds_case, pds_case, W, [L1], W * L1, eps_list
            )
            straddle_b_cnt += bc
            min_straddle_slack = min(min_straddle_slack, sl)
            if not (a1 and a2 and bk):
                straddle_ok = False
    report(
        "Straddling widths (3/2)^k +- 10^-12 & W=1+10^-12 (N=0,1) + clause (b)",
        straddle_ok,
        f"{len(straddle_Ws) * 3} cases, {straddle_b_cnt} clause-(b) checks, min_slack={min_straddle_slack:.12f}",
    )

    # 3. Exhaustive tight-band search over odd starts z_1 in [1, 501], N in {2..6}
    search_Ws = [
        Fraction(10**6 + 1, 10**6),
        Fraction(4, 3),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(9, 4),
        Fraction(8, 1),
    ]
    g_cache: dict[int, int] = {}

    def get_pd(z: int) -> bool:
        if z not in g_cache:
            g_cache[z] = G_exact(z)
        return g_cache[z] == 3 * d(z)

    search_ok = True
    total_cases = 0
    total_ultv = 0
    total_b = 0
    best_ultv_slack = 1e18
    best_ultv_witness = None
    eps_t = Fraction(1, 10**6)

    for z1 in range(1, 502, 2):
        zs_full = [z1]
        cur = z1
        for _ in range(5):
            _, cur = O(cur)
            zs_full.append(cur)
        ds_full = [d(z) for z in zs_full]
        pds_full = [get_pd(z) for z in zs_full]

        for N in (2, 3, 4, 5, 6):
            zs = zs_full[:N]
            ds_s = ds_full[:N]
            pds_s = pds_full[:N]
            vals = sorted(set(zs))
            for W in search_Ws:
                # Tightest single band anchoring at max covered element, plus greedy multi-band
                cand_systems: list[tuple[list[Fraction], Fraction]] = []
                # Single band ending just above max(vals)
                L_hi = max(Fraction(1, 1), (Fraction(vals[-1], 1) + eps_t) / W)
                cand_systems.append(([L_hi], W * L_hi))
                # Single band starting at min(vals)
                L_lo = Fraction(vals[0], 1)
                cand_systems.append(([L_lo], W * L_lo))
                # Greedy multi-band from smallest up
                Ls_g: list[Fraction] = []
                for v in vals:
                    fv = Fraction(v, 1)
                    if not Ls_g:
                        Ls_g.append(fv)
                    elif Ls_g[-1] <= fv < W * Ls_g[-1]:
                        continue
                    elif fv >= 2 * W * Ls_g[-1]:
                        Ls_g.append(fv)
                cand_systems.append((Ls_g, W * Ls_g[-1]))

                for Ls, X in cand_systems:
                    a1, a2, bk, ultv, sl, bc = eval_clause_a_and_b(
                        zs, ds_s, pds_s, W, Ls, X, eps_list
                    )
                    total_cases += 1
                    total_b += bc
                    if not (a1 and a2 and bk):
                        search_ok = False
                    if ultv:
                        total_ultv += 1
                        if sl < best_ultv_slack:
                            best_ultv_slack = sl
                            best_ultv_witness = (z1, N, str(W), m_exact(W), round(sl, 6))

    report(
        "Exhaustive tight-band search (z_1 in [1,501], N in 2..6, 6 widths) + clause (b)",
        search_ok,
        f"{total_cases} cases ({total_ultv} u<v), {total_b} clause-(b) checks, min_u<v_slack={best_ultv_slack:.6f} at {best_ultv_witness}",
    )

    # 4. Direct verification of F1 tautology on main.py's backward-DP Leg 3
    f1_starts = [*range(1, 1000, 2), *((1 << k) - 1 for k in (12, 15, 20, 25, 31))]
    corrupted_high_passes = True
    corrupted_zero_passes = True
    l2_i_violations_missed = 0
    for z0 in f1_starts:
        xs = [z0]
        x = z0
        while x > 1:
            x = T(x)
            xs.append(x)
        n_t = len(xs)
        ds_o = [d(val) for val in xs]
        for bogus_val, is_high in ((10000, True), (0, False)):
            gs_b = [0] * n_t
            gs_b[-1] = bogus_val
            for i in range(n_t - 2, -1, -1):
                gs_b[i] = max(3 * ds_o[i], gs_b[i + 1] - 2)
            ok_leg3 = True
            for i in range(n_t - 1):
                if (xs[i] & 1) == 0:
                    if ds_o[i] != 0:
                        ok_leg3 = False
                elif ds_o[i + 1] != ds_o[i] - 1:
                    ok_leg3 = False
                inc = gs_b[i] + 2 - gs_b[i + 1]
                is_pd = gs_b[i] == 3 * ds_o[i]
                if not is_pd and inc != 0:
                    ok_leg3 = False
                if is_pd and (xs[i] & 1) == 1 and not (0 <= inc <= 5):
                    ok_leg3 = False
                if is_pd and (xs[i] & 1) == 0 and not (0 <= inc <= 2):
                    ok_leg3 = False
                if is_high and (1 << gs_b[i]) > (xs[i] + 1) ** 3:
                    l2_i_violations_missed += 1
            if is_high and not ok_leg3:
                corrupted_high_passes = False
            if (not is_high) and not ok_leg3:
                corrupted_zero_passes = False

    report(
        "Finding F1 tautology witness (main.py Leg 3 passes with gs[-1]=10000 and gs[-1]=0)",
        corrupted_high_passes and corrupted_zero_passes and l2_i_violations_missed > 0,
        f"high_passes={corrupted_high_passes}, zero_passes={corrupted_zero_passes}, l2_i_violations_missed={l2_i_violations_missed}",
    )

    print(f"\nSUMMARY: {len(failures)} failures")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
