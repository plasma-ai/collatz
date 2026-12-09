#!/usr/bin/env python3
"""Structurally disjoint exact-arithmetic verification and adversarial stress test for L13586.

Disjointness from subject/evidence/main.py:
- Computes G(x) directly from its forward definition max_{j >= 0} (3 d(T^j(x)) - 2j)
  using the exact unconditional integer horizon 32^j > 27^j * (x + 1)^3, without
  assuming Collatz termination at 1 and without backward recurrence from G(1) = 3.
- Uses exact Fraction / arbitrary-precision integer arithmetic throughout (no IEEE-754
  floats in any inequality test: A <= 3 log2(X + 1) is checked as 2^A <= (X + 1)^3).
- Verifies Lemma 1 (T and O forms), Lemma 2(i)-(iii) with sharpness witnesses, and
  internal proof Steps 1, 3, 4, 5 alongside both inequalities of clause (a).
- Tests adversarial tight-X band systems, exact gap boundary L_{j+1} = 2 W L_j,
  m = 1 fractional widths (W <= 3/2), N in {0, 1, 2}, the periodic 1-cycle,
  huge non-terminated starts (up to 2^80 - 1), and negative boundary-sensitivity probes.
"""

from __future__ import annotations

from fractions import Fraction
import math
import sys


def v2(n: int) -> int:
    """Exact 2-adic valuation of positive integer n."""
    if n <= 0:
        raise ValueError(f"v2 requires positive integer, got {n}")
    return (n & -n).bit_length() - 1


def T_step(x: int) -> int:
    """Shortcut Collatz map on positive integers."""
    return (3 * x + 1) // 2 if (x & 1) else (x // 2)


def O_step(z: int) -> tuple[int, int]:
    """Odd-point Syracuse map: returns (e(z), O(z)) for odd z >= 1."""
    if z < 1 or (z & 1) != 1:
        raise ValueError(f"O_step requires odd positive integer, got {z}")
    val = 3 * z + 1
    e = v2(val)
    return e, val >> e


def d_val(x: int) -> int:
    """Depth d(x) = v2(x + 1)."""
    return v2(x + 1)


def exact_horizon(x: int) -> int:
    """Least integer j >= 0 with 32^j > 27^j * (x + 1)^3.

    For all k >= j, 3 d(T^k(x)) - 2k <= 3 log2(x + 1) - (5 - 3 log2 3) k < 0 <= 3 d(x).
    """
    rhs_base = (x + 1) ** 3
    p32 = 1
    p27 = 1
    j = 0
    while p32 <= p27 * rhs_base:
        j += 1
        p32 *= 32
        p27 *= 27
    return j


def G_forward_exact(x: int, extra_steps: int = 0) -> tuple[int, int]:
    """Compute G(x) = max_{j >= 0} (3 d(T^j(x)) - 2j) directly by forward scan.

    Returns (G(x), argmax_j). Does not assume termination or use Lemma 2(ii).
    """
    J = exact_horizon(x) + extra_steps
    cur = x
    best = 3 * d_val(cur)
    best_j = 0
    for j in range(1, J + 1):
        cur = T_step(cur)
        score = 3 * d_val(cur) - 2 * j
        if score > best:
            best = score
            best_j = j
    return best, best_j


def exact_m(W: Fraction) -> int:
    """Least integer m >= 1 with (3/2)^m >= W using exact rational arithmetic."""
    if W <= 1:
        raise ValueError(f"W must exceed 1, got {W}")
    m = 1
    p3, p2 = 3, 2
    while Fraction(p3, p2) < W:
        m += 1
        p3 *= 3
        p2 *= 2
    return m


def check_int_le_3log2(A: int, X: Fraction) -> tuple[bool, bool, float]:
    """Check exact inequalities A <= 3 log2(X + 1) and A < 3 log2(X + 1).

    Returns (non_strict_ok, strict_ok, approx_slack).
    """
    if X <= 1:
        raise ValueError(f"X must exceed 1, got {X}")
    xp1 = X + 1
    approx = 3.0 * math.log2(float(xp1)) - A
    if A <= 0:
        return True, True, approx
    lhs = Fraction(1 << A, 1)
    rhs = xp1 * xp1 * xp1
    return (lhs <= rhs), (lhs < rhs), approx


def validate_band_system(W: Fraction, Ls: list[Fraction], X: Fraction) -> None:
    """Raise ValueError if any band-system axiom fails (active even under python -O)."""
    if W <= 1 or not Ls or Ls[0] < 1:
        raise ValueError("invalid W, empty Ls, or L_1 < 1")
    for i in range(len(Ls) - 1):
        if Ls[i + 1] < 2 * W * Ls[i]:
            raise ValueError(f"band separation violated at index {i}")
    if W * Ls[-1] > X:
        raise ValueError("top band exceeds X")


def eval_clause_a_exact(
    zs: list[int],
    ds: list[int],
    pds: list[bool],
    W: Fraction,
    Ls: list[Fraction],
    X: Fraction,
) -> dict:
    """Evaluate clause (a) and internal Steps 1, 3, 4 in exact rational arithmetic."""
    validate_band_system(W, Ls, X)
    m = exact_m(W)
    N = len(zs)
    bands = [(L, W * L) for L in Ls]

    def in_band_index(z: int) -> int | None:
        fz = Fraction(z, 1)
        for idx, (lo, hi) in enumerate(bands):
            if lo <= fz < hi:
                return idx
        return None

    band_ids = [in_band_index(z) for z in zs]
    in_u = [b is not None for b in band_ids]

    # Step 1: rising steps stay in one band
    step1_ok = True
    for i in range(N - 1):
        if in_u[i] and in_u[i + 1] and zs[i + 1] > zs[i]:
            if band_ids[i + 1] != band_ids[i]:
                step1_ok = False

    u_lt_v = False
    step3_ok = True
    step4_ok = True
    step4_margin = None

    if not any(in_u):
        d_in = 0
        d_out = N
    else:
        first = in_u.index(True)
        last = N - 1 - in_u[::-1].index(True)
        d_out = first + (N - 1 - last)
        d_in = sum(1 for k in range(first + 1, last) if not in_u[k])
        if first < last:
            u_lt_v = True
            # Step 3: 5 n_pd >= 2 n_1 + 3 - 3 log2(X + 1)
            n_1 = last - first
            if n_1 != N - d_out - 1:
                raise ValueError("n_1 mismatch")
            n_pd = sum(1 for k in range(first, last) if pds[k])
            A3 = 2 * n_1 + 3 - 5 * n_pd
            _, step3_strict, _ = check_int_le_3log2(A3, X)
            step3_ok = step3_strict
            # Step 4: deep odd count in [u, v) <= (m + 1) D_in + (m - 1)
            deep_count = sum(1 for k in range(first, last) if ds[k] >= m + 1)
            step4_bound = (m + 1) * d_in + (m - 1)
            step4_ok = deep_count <= step4_bound
            step4_margin = step4_bound - deep_count

    d_0 = d_in + d_out
    k_m = sum(1 for i in range(N) if pds[i] and ds[i] <= m)

    # Clause (a), first inequality: 2N <= 5(m+1) D_in + 2 D_out + 3 log2(X+1) + 5 K_m + 5m - 6
    A1 = 2 * N - 5 * (m + 1) * d_in - 2 * d_out - 5 * k_m - 5 * m + 6
    ineq1_ok, ineq1_strict, slack1 = check_int_le_3log2(A1, X)

    # Clause (a), second inequality: 5(m+1) D_in + 2 D_out <= 5(m+1) D_0
    ineq2_ok = 5 * (m + 1) * d_in + 2 * d_out <= 5 * (m + 1) * d_0

    return {
        "m": m,
        "N": N,
        "u_lt_v": u_lt_v,
        "d_in": d_in,
        "d_out": d_out,
        "k_m": k_m,
        "A1": A1,
        "step1_ok": step1_ok,
        "step3_ok": step3_ok,
        "step4_ok": step4_ok,
        "step4_margin": step4_margin,
        "ineq1_ok": ineq1_ok,
        "ineq1_strict": ineq1_strict,
        "ineq2_ok": ineq2_ok,
        "slack1": slack1,
    }


def make_greedy_band_system(
    targets: list[int], W: Fraction, eps: Fraction = Fraction(1, 10**6)
) -> tuple[list[Fraction], Fraction]:
    """Construct a tight valid band system covering selected odd values in targets."""
    vals = sorted(set(targets))
    Ls: list[Fraction] = []
    for v in vals:
        fv = Fraction(v, 1)
        if not Ls:
            Ls.append(fv)
        else:
            lo, hi = Ls[-1], W * Ls[-1]
            if lo <= fv < hi:
                continue
            if fv >= 2 * W * Ls[-1]:
                Ls.append(fv)
    if not Ls:
        Ls = [Fraction(1, 1)]
    # Tighten top band so W * L_J is just above the largest covered target if valid
    last_L = Ls[-1]
    covered_top = [v for v in vals if last_L <= v < W * last_L]
    if covered_top:
        max_cov = Fraction(max(covered_top), 1)
        min_cov = Fraction(min(covered_top), 1)
        lower_lim = max(Fraction(1, 1), (max_cov + eps) / W)
        if len(Ls) >= 2:
            lower_lim = max(lower_lim, 2 * W * Ls[-2])
        if lower_lim <= min_cov:
            Ls[-1] = lower_lim
    X = W * Ls[-1]
    validate_band_system(W, Ls, X)
    return Ls, X


def run_all() -> int:
    failures: list[str] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        status = "PASS" if ok else "FAIL"
        suffix = f" ({detail})" if detail else ""
        print(f"[{status}] {name}{suffix}")
        if not ok:
            failures.append(f"{name}: {detail}")

    # 1. Independent Lemma 1 & Lemma 2(i)-(iii) verification via forward horizon
    lemma_starts = (
        list(range(1, 201))
        + [(1 << k) - 1 for k in (10, 15, 20, 31, 40, 60, 80)]
        + [3 * (1 << 70) - 1, (1 << 50) + 1]
    )
    l1_ok = True
    l2_i_ok = True
    l2_ii_ok = True
    l2_iii_ok = True
    horizon_stable = True
    saw_odd_inc5 = False
    saw_even_inc2 = False
    saw_nonpd_inc0 = False
    steps_checked = 0

    for x0 in lemma_starts:
        cur = x0
        window = 40 if x0 < (1 << 35) else 15
        xs = [cur]
        for _ in range(window):
            cur = T_step(cur)
            xs.append(cur)
        gs = []
        for idx, x in enumerate(xs):
            g, _ = G_forward_exact(x)
            gs.append(g)
            if idx < 3 and x < (1 << 45):
                g_ext, _ = G_forward_exact(x, extra_steps=40)
                if g_ext != g:
                    horizon_stable = False
            dx = d_val(x)
            if not (0 <= 3 * dx <= g) or (1 << g) > (x + 1) ** 3:
                l2_i_ok = False

        for i in range(window):
            x, x_next = xs[i], xs[i + 1]
            dx, dx_next = d_val(x), d_val(x_next)
            if (x & 1) == 0:
                if dx != 0:
                    l1_ok = False
            else:
                if dx_next != dx - 1:
                    l1_ok = False
                e, oz = O_step(x)
                if (e == 1) != (dx >= 2):
                    l1_ok = False
                if e == 1 and not (2 * oz > 3 * x and d_val(oz) == dx - 1 and oz == x_next):
                    l1_ok = False
            if gs[i] != max(3 * dx, gs[i + 1] - 2):
                l2_ii_ok = False
            inc = gs[i] + 2 - gs[i + 1]
            is_pd = gs[i] == 3 * dx
            if not is_pd:
                if inc != 0:
                    l2_iii_ok = False
                saw_nonpd_inc0 = True
            elif (x & 1) == 1:
                if not (0 <= inc <= 5):
                    l2_iii_ok = False
                if inc == 5:
                    saw_odd_inc5 = True
            else:
                if not (0 <= inc <= 2):
                    l2_iii_ok = False
                if inc == 2:
                    saw_even_inc2 = True
            steps_checked += 1

    check(
        "Lemma 1 (both T and O forms) via forward scan",
        l1_ok,
        f"{steps_checked} steps incl. starts up to 2^80-1",
    )
    check(
        "Lemma 2(i) exact 0 <= 3d(x) <= G(x) and 2^G(x) <= (x+1)^3 + horizon invariance",
        l2_i_ok and horizon_stable,
        f"{steps_checked} steps",
    )
    check(
        "Lemma 2(ii)-(iii) verified against forward-horizon G(x) + sharpness",
        l2_ii_ok and l2_iii_ok and saw_odd_inc5 and saw_even_inc2 and saw_nonpd_inc0,
        f"inc5={saw_odd_inc5}, inc2={saw_even_inc2}, nonpd0={saw_nonpd_inc0}",
    )

    # 2. Exact boundary cases: N=0, N=1, m=1 (W -> 1+), periodic 1-cycle
    boundary_ok = True
    min_boundary_slack = 1e18
    boundary_count = 0

    near_one_Ws = [
        Fraction(10**9 + 1, 10**9),
        Fraction(101, 100),
        Fraction(5, 4),
        Fraction(3, 2),
        Fraction(3, 2) + Fraction(1, 10**6),
        Fraction(9, 4),
        Fraction(9, 4) + Fraction(1, 10**6),
        Fraction(27, 8),
        Fraction(8, 1),
    ]

    for W in near_one_Ws:
        res = eval_clause_a_exact([], [], [], W, [Fraction(1, 1)], W)
        boundary_count += 1
        min_boundary_slack = min(min_boundary_slack, res["slack1"])
        if not (res["ineq1_strict"] and res["ineq2_ok"]):
            boundary_ok = False

    for W in near_one_Ws:
        for z in (1, 3, 5, 7, 15, 27, 31):
            g, _ = G_forward_exact(z)
            d = d_val(z)
            pd = g == 3 * d
            if z >= 3 and W < z:
                res = eval_clause_a_exact([z], [d], [pd], W, [Fraction(1, 1)], W)
                boundary_count += 1
                min_boundary_slack = min(min_boundary_slack, res["slack1"])
                if not (res["ineq1_strict"] and res["ineq2_ok"]):
                    boundary_ok = False
            res = eval_clause_a_exact([z], [d], [pd], W, [Fraction(z, 1)], W * z)
            boundary_count += 1
            min_boundary_slack = min(min_boundary_slack, res["slack1"])
            if not (res["ineq1_strict"] and res["ineq2_ok"]):
                boundary_ok = False

    g1, _ = G_forward_exact(1)
    if g1 != 3 or d_val(1) != 1:
        boundary_ok = False
    for N in (0, 1, 2, 5, 20, 50):
        for W in (Fraction(10**9 + 1, 10**9), Fraction(3, 2), Fraction(8, 1)):
            res_in = eval_clause_a_exact(
                [1] * N, [1] * N, [True] * N, W, [Fraction(1, 1)], W
            )
            res_out = eval_clause_a_exact(
                [1] * N, [1] * N, [True] * N, W, [Fraction(2, 1)], 2 * W
            )
            boundary_count += 2
            min_boundary_slack = min(min_boundary_slack, res_in["slack1"], res_out["slack1"])
            if not (
                res_in["ineq1_strict"]
                and res_in["ineq2_ok"]
                and res_in["step3_ok"]
                and res_in["step4_ok"]
                and res_out["ineq1_strict"]
                and res_out["ineq2_ok"]
            ):
                boundary_ok = False

    check(
        "Exact boundary cases (N=0,1, m=1 W->1+, 1-cycle) with strict rational inequality",
        boundary_ok,
        f"{boundary_count} cases, min_slack={min_boundary_slack:.9f}",
    )

    # 3. Adversarial tight-X & Steps 1, 3, 4 stress test across 11 widths
    preimage_starts = []
    for r in (5, 7, 9, 11, 13, 15):
        cur = (1 << r) - 1
        for _ in range(6):
            found = None
            for e in (2, 3, 4):
                num = (cur << e) - 1
                if num % 3 == 0:
                    cand = num // 3
                    if (cand & 1) == 1 and O_step(cand)[1] == cur:
                        found = cand
                        break
            if found is None:
                break
            cur = found
            preimage_starts.append(cur)

    adv_starts = (
        list(range(3, 401, 2))
        + preimage_starts
        + [(1 << k) - 1 for k in (6, 8, 12, 16, 24, 40, 60)]
    )

    adv_Ws = [
        Fraction(101, 100),
        Fraction(5, 4),
        Fraction(3, 2),
        Fraction(3, 2) + Fraction(1, 10**5),
        Fraction(141421356, 10**8),
        Fraction(2, 1),
        Fraction(9, 4),
        Fraction(27182818, 10**7),
        Fraction(31415926, 10**7),
        Fraction(8, 1),
        Fraction(100, 1),
    ]

    adv_ok = True
    step1_all_ok = True
    step3_all_ok = True
    step4_all_ok = True
    step4_zero_margin_hits = 0
    adv_cases = 0
    u_lt_v_cases = 0
    min_adv_slack = 1e18
    min_adv_witness = None
    min_ultv_slack = 1e18
    min_ultv_witness = None

    for z0 in adv_starts:
        max_odd_steps = 35 if z0 < (1 << 30) else 14
        zs = [z0]
        cur = z0
        for _ in range(max_odd_steps - 1):
            _, cur = O_step(cur)
            zs.append(cur)
        ds = [d_val(z) for z in zs]
        pds = [G_forward_exact(z)[0] == 3 * d for z, d in zip(zs, ds)]

        for W in adv_Ws:
            m = exact_m(W)
            slices = [(0, min(len(zs), m)), (0, min(len(zs), m + 1)), (0, len(zs))]
            if len(zs) >= 8:
                slices.append((2, min(len(zs), 2 + m + 4)))
            for a, b in slices:
                sub_z = zs[a:b]
                sub_d = ds[a:b]
                sub_pd = pds[a:b]
                if not sub_z:
                    continue
                Ls, X = make_greedy_band_system(sub_z, W)
                L_single = Fraction(min(sub_z), 1)
                for band_Ls, band_X in ((Ls, X), ([L_single], W * L_single)):
                    res = eval_clause_a_exact(sub_z, sub_d, sub_pd, W, band_Ls, band_X)
                    adv_cases += 1
                    if not res["step1_ok"]:
                        step1_all_ok = False
                    if not res["step3_ok"]:
                        step3_all_ok = False
                    if not res["step4_ok"]:
                        step4_all_ok = False
                    if res["step4_margin"] == 0:
                        step4_zero_margin_hits += 1
                    if not (res["ineq1_strict"] and res["ineq2_ok"]):
                        adv_ok = False
                    info = (z0, str(W), m, a, b, res["d_in"], res["d_out"], res["k_m"], round(res["slack1"], 6))
                    if res["slack1"] < min_adv_slack:
                        min_adv_slack = res["slack1"]
                        min_adv_witness = info
                    if res["u_lt_v"]:
                        u_lt_v_cases += 1
                        if res["slack1"] < min_ultv_slack:
                            min_ultv_slack = res["slack1"]
                            min_ultv_witness = info

    check(
        "Adversarial tight-X stretches & Steps 1,3,4 across 11 widths (incl. m=1, huge starts)",
        adv_ok and step1_all_ok and step3_all_ok and step4_all_ok,
        f"{adv_cases} exact cases ({u_lt_v_cases} with u<v), step4_equality_hits={step4_zero_margin_hits}, "
        f"min_slack_all={min_adv_slack:.6f} at {min_adv_witness}, "
        f"min_slack_u<v={min_ultv_slack:.6f} at {min_ultv_witness}",
    )

    # 4. Negative / falsification boundary probes (confirming our checks can fail)
    W_p = Fraction(5, 4)
    L1_p = Fraction(59, 10)
    L2_p = Fraction(145, 100) * W_p * L1_p
    z_p, oz_p = 7, O_step(7)[1]
    check(
        "Negative probe A: relaxing gap 2 W L_j to 1.45 W L_j breaks Step 1 (7 -> 11 jumps bands)",
        (L2_p < 2 * W_p * L1_p) and (oz_p == 11) and (L1_p <= z_p < W_p * L1_p) and (L2_p <= oz_p < W_p * L2_p) and (oz_p > z_p),
        f"band0=[{float(L1_p):.3f},{float(W_p*L1_p):.3f}), band1=[{float(L2_p):.3f},{float(W_p*L2_p):.3f})",
    )

    z_cur = 63
    run6 = [z_cur]
    for _ in range(5):
        _, z_cur = O_step(z_cur)
        run6.append(z_cur)
    check(
        "Negative probe B: replacing m=6 by m'=5 at W=8 breaks Step 4 (63..485 fits in [63,504))",
        d_val(run6[0]) == 6 and all(63 <= val < 8 * 63 for val in run6) and run6[-1] == 485,
        f"run={run6}, ratio={run6[-1]/run6[0]:.4f} < 8",
    )

    A_bad = 9 - 5 * 1
    bad_ok, _, bad_slack = check_int_le_3log2(A_bad, Fraction(10**9 + 1, 10**9))
    check(
        "Negative probe C: weakening 5m-6 to 5m-9 fails N=0 at W=X=1+10^-9",
        not bad_ok,
        f"A={A_bad}, slack={bad_slack:.6f} < 0",
    )

    res_d = eval_clause_a_exact([1] * 100, [1] * 100, [True] * 100, Fraction(2, 1), [Fraction(1, 1)], Fraction(2, 1))
    check(
        "Negative probe D: without H1, 1-cycle achieves D_0=0 for N=100 at X=2 (K_m=N unbounded)",
        res_d["d_in"] == 0 and res_d["d_out"] == 0 and res_d["k_m"] == 100 and res_d["ineq1_strict"],
        "clause (a) holds via K_m=100 while H1 fails",
    )

    print(f"\nSUMMARY: {len(failures)} failures")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(run_all())
