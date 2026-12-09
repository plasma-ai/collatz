#!/usr/bin/env python3
"""Exact integer, Fraction, fmpz_mat, and 256-bit arb verification for L13738.

Verifies:
  1. Clause (a1): det(A) = (-1)^(m+1) 2^(m^2 - 1) for m = 3..14, exact closed-form
     x = A^(-1) e_(2m) and S_(2m+1) > 3 * 2^(m^2 - m) for m = 3..40 (h = 7..81).
  2. Clause (a2): even companion det(A) = (-1)^(m+1) 2^(m^2), exact Fraction
     x = A^(-1) e_(2m-1), and S_(2m) > 3 * 2^(m^2 - 2m - 1) for m = 4..12.
  3. Clause (b1): 256-bit arb verification of alpha - 1 < 192/287 and C_rig(2/5).
  4. Clause (b2): exact 20-anchor (920-step, floor log_2 x_0 = 1001, 1002-bit)
     positive-integer Collatz prefix replay verifying all 21 Phi-anchors on the
     anchor horizon K = 880 (present-domination read against the full future
     through the first visit to 1 at step 6398), AW(i)-(ii), DL-0..DL-5,
     strict UC-0, UC-2 (min slack +3,648), UC-4, interior +7 reads = 1 on all
     21 runs, cash +7 reads = 2 on the 20 runs with prescribed following gaps,
     and L13725(c) ratios.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx, fmpz_mat

from tools import Checker, evidence_parser

ctx.prec = 256


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (abs(n) & -abs(n)).bit_length() - 1


def build_y_profile(bits: str) -> list[int]:
    """Return Y_k = #{k <= t < len(bits) : bits[t] == '0'} for 0 <= k <= len(bits)."""
    n = len(bits)
    y = [0] * (n + 1)
    for k in range(n - 1, -1, -1):
        y[k] = y[k + 1] + (1 if bits[k] == '0' else 0)
    return y


def odd_closed_form_x(m: int) -> list[int]:
    """Return exact integer solution x = A^(-1) e_(2m) for odd w_m (h = 2m + 1)."""
    cap_m = (1 << (m + 1)) + 2
    geom = (cap_m ** (m - 2) - 1) // (cap_m - 1)
    if geom * (cap_m - 1) != cap_m ** (m - 2) - 1:
        raise RuntimeError('non-exact geometric division')
    x = [0] * (2 * m + 1)
    for j in range(m - 2):
        x[j] = 2 * (cap_m**j)
    x[m - 1] = ((1 << m) + 1) ** (m - 2) - 4 * geom
    x[m - 2] = -x[m - 1] - 2 * geom
    x[m] = 2
    for j in range(m):
        x[m + 1 + j] = (1 << (m + 1)) * x[j]
    return x


def even_closed_form_x(m: int) -> list[Fraction]:
    """Return exact Fraction solution x = A^(-1) e_(2m-1) for even companion (h = 2m)."""
    cap_m = (1 << (m + 1)) + 2
    geom = (cap_m ** (m - 3) - 1) // (cap_m - 1)
    if geom * (cap_m - 1) != cap_m ** (m - 3) - 1:
        raise RuntimeError('non-exact geometric division')
    x: list[Fraction] = [Fraction(0)] * (2 * m)
    for j in range(m - 3):
        x[j] = Fraction(2 * (cap_m**j))
    half_pow = Fraction(((1 << m) + 1) ** (m - 3), 2)
    x[m - 3] = Fraction(2 * geom) - half_pow
    x[m - 2] = half_pow - Fraction(4 * geom)
    x[m - 1] = Fraction(0)
    x[m] = Fraction(2)
    for j in range(m - 1):
        x[m + 1 + j] = Fraction(1 << (m + 1)) * x[j]
    return x


def check_odd_staircase(quick: bool) -> bool:
    """Verify odd staircase determinant (m = 3..14) and A x = e_(2m) (m = 3..40)."""
    det_max = 10 if quick else 14
    formula_max = 20 if quick else 40
    for m in range(3, formula_max + 1):
        h = 2 * m + 1
        bits = '1' * (m - 3) + '0' + '1' * m + '0' * (m + 1) + '1' * (m + 1)
        if len(bits) != 4 * m:
            return False
        y = build_y_profile(bits)
        if m <= det_max:
            mat = fmpz_mat(h, h, [1 << y[i + j] for i in range(h) for j in range(h)])
            det_val = int(mat.det())
            want_det = ((-1) ** (m + 1)) * (1 << (m * m - 1))
            if det_val != want_det:
                return False
        x = odd_closed_form_x(m)
        for i in range(h):
            row_sum = 0
            for j in range(h):
                row_sum += x[j] << y[i + j]
            if row_sum != (1 if i == h - 1 else 0):
                return False
        s_h = sum(abs(v) for v in x)
        if not (s_h > 3 * (1 << (m * m - m))):
            return False
        if m == formula_max:
            # Verify tight asymptotic convergence: 0 < log_2(S_h) - (m^2 - m + log_2 3) < 0.01.
            ln2 = arb(2).log()
            diff = arb(s_h).log() / ln2 - (arb(m * m - m) + arb(3).log() / ln2)
            if not (arb(0) < diff < arb(1) / arb(100)):
                return False
    return True


def check_even_companion(quick: bool) -> bool:
    """Verify even companion determinant and exact Fraction A x = e_(2m-1)."""
    m_max = 9 if quick else 12
    for m in range(4, m_max + 1):
        h = 2 * m
        bits = '1' * (m - 4) + '0' + '1' * m + '0' * (m + 1) + '1' * m
        if len(bits) != 4 * m - 2:
            return False
        y = build_y_profile(bits)
        mat = fmpz_mat(h, h, [1 << y[i + j] for i in range(h) for j in range(h)])
        det_val = int(mat.det())
        want_det = ((-1) ** (m + 1)) * (1 << (m * m))
        if det_val != want_det:
            return False
        x = even_closed_form_x(m)
        for i in range(h):
            row_sum = sum((x[j] * (1 << y[i + j]) for j in range(h)), Fraction(0))
            if row_sum != (Fraction(1) if i == h - 1 else Fraction(0)):
                return False
        s_h = sum((abs(v) for v in x), Fraction(0))
        if not (s_h > Fraction(3 * (1 << (m * m - 2 * m - 1)))):
            return False
    return True


def check_decoupling_constants() -> bool:
    """Certify alpha - 1 < 192/287 and C_rig(2/5) in 256-bit arb."""
    ln2 = arb(2).log()
    alpha = arb(3).log() / ln2
    uc2_limit = arb(192) / arb(287)
    slack = uc2_limit - (alpha - arb(1))
    a0 = arb(2) / arb(5)
    f0 = arb(1) - alpha * (arb(1) - a0)
    q0 = (alpha + arb(1)) * a0 - arb(1)
    c_rig = arb(1) / q0 + arb(1) / f0
    return bool(
        slack > arb(84) / arb(1000)
        and arb('49.8235426128') < c_rig < arb('49.8235426129')
    )


def lift_and_replay_20anchor_prefix() -> bool:
    """Construct the 20-anchor Collatz prefix (floor log_2 x_0 = 1001) via L13725(a) and replay 920 steps."""
    w_hops = 20
    d_list = [20 + r for r in range(w_hops + 1)]
    g_list = [d // 2 for d in d_list[:-1]]

    # Exact 2-adic lift modulo 2^(A + 1).
    a_tot = 0
    m0 = 1
    for i in range(w_hops):
        m = m0
        for j in range(i):
            num = (3 ** d_list[j]) * m + (1 << g_list[j]) - 1
            shift = g_list[j] + d_list[j + 1]
            if num % (1 << shift) != 0:
                return False
            m = num >> shift
            if (m & 1) != 1:
                return False
        a_i = g_list[i] + d_list[i + 1]
        mod_next = 1 << (a_i + 1)
        d_total = sum(d_list[: i + 1])
        lhs0 = (3 ** d_list[i]) * m + (1 << g_list[i]) - 1
        diff = ((1 << a_i) - lhs0) % mod_next
        if diff % 2 != 0:
            return False
        inv3 = pow(3**d_total, -1, 1 << a_i)
        k_lift = ((diff >> 1) * inv3) % (1 << a_i)
        m0 = m0 + (k_lift << (a_tot + 1))
        a_tot += a_i

    if a_tot != 900:
        return False
    m0_lifted = m0 + ((1 << 80) << (a_tot + 1))
    x0 = (m0_lifted << d_list[0]) - 1
    if x0.bit_length() != 1002 or not ((1 << 1001) <= x0 < (1 << 1002)):
        return False

    total_steps = sum(d_list[:w_hops]) + sum(g_list) + d_list[w_hops]
    if total_steps != 920:
        return False
    orbit = [x0]
    for _ in range(total_steps):
        cur = orbit[-1]
        orbit.append((3 * cur + 1) >> 1 if (cur & 1) else cur >> 1)

    c_pos = [0]
    for i in range(w_hops):
        c_pos.append(c_pos[-1] + d_list[i] + g_list[i])
    # Anchor horizon K = k_peak = 880 (start of the last odd run).
    k_win = c_pos[w_hops]
    if k_win != 880:
        return False

    # Full future through the first visit to 1 (step 6398).
    future = orbit[:]
    while future[-1] != 1:
        cur = future[-1]
        future.append((3 * cur + 1) >> 1 if (cur & 1) else cur >> 1)
    if len(future) - 1 != 6398:
        return False

    for i, pos in enumerate(c_pos):
        if (orbit[pos] & 1) != 1 or v2(orbit[pos] + 1) != d_list[i]:
            return False
        if i < w_hops:
            e_pos = pos + d_list[i]
            for s in range(g_list[i]):
                if (orbit[e_pos + s] & 1) != 0:
                    return False

    # Present-domination is read against the full future, not the window.
    n_fut = len(future)
    v_full = [v2(x + 1) if (x & 1) else 0 for x in future]
    b_full = [
        3 * v_full[k] - 2 * k if (future[k] & 1) else -(10**9) for k in range(n_fut)
    ]
    suf_b = [0] * n_fut
    cur_max = -(10**9)
    for k in range(n_fut - 1, -1, -1):
        if b_full[k] > cur_max:
            cur_max = b_full[k]
        suf_b[k] = cur_max
    v_arr = v_full[: k_win + 1]
    is_pd = [(orbit[k] & 1) == 1 and b_full[k] == suf_b[k] for k in range(k_win + 1)]

    phi_exact = {
        k: (orbit[k] ** 24) << (15 * v_arr[k]) for k in range(k_win + 1) if is_pd[k]
    }
    phi_y_exact = {
        k: ((orbit[k] + 1) ** 24) << (15 * v_arr[k])
        for k in range(k_win + 1)
        if is_pd[k]
    }

    anchors: list[int] = []
    min_phi: int | None = None
    for k in range(k_win, -1, -1):
        if is_pd[k] and (min_phi is None or phi_exact[k] <= min_phi):
            anchors.append(k)
            min_phi = phi_exact[k]
    anchors.reverse()

    expected_p = [
        c_pos[i] + (d_list[i] - ((3 * d_list[i + 1] - 2 * g_list[i] + 4) // 5))
        for i in range(w_hops)
    ] + [c_pos[w_hops]]
    if anchors != expected_p or len(anchors) != 21:
        return False

    uc2_min_slack = 10**18
    for i in range(w_hops - 1):
        p = anchors[i]
        p_next = anchors[i + 1]
        d_p = v_arr[p]
        m_p = (orbit[p] + 1) >> d_p
        best_val = -(10**18)
        k_star = -1
        for k in range(p + d_p, k_win + 1):
            if orbit[k] & 1:
                val = 3 * v_arr[k] - 2 * (k - p)
                if val > best_val:
                    best_val = val
                    k_star = k
        if k_star != c_pos[i + 1]:
            return False
        if not (3 * d_p - 5 < best_val <= 3 * d_p):
            return False
        if any(is_pd[k] for k in range(p + 1, p + d_p)):
            return False
        l_hop = k_star - p
        d_ks = v_arr[k_star]
        m_ks = (orbit[k_star] + 1) >> d_ks
        if l_hop < d_p + 1 or 3 * d_ks < 3 * d_p - 4 + 2 * l_hop:
            return False
        if (m_p**123) << 164 < (1 << (10 * l_hop)):
            return False
        if (m_ks**123) << (10 * l_hop) > (m_p**123) << 164:
            return False
        if (m_p**123) << 164 < (1 << (10 * d_p)):
            return False
        if not (
            p_next > k_star and phi_exact[p] < phi_exact[p_next] < phi_exact[k_star]
        ):
            return False
        if not (phi_y_exact[p_next] < (phi_y_exact[k_star] << 3)):
            return False
        o_cnt = 0
        e_cnt = 0
        sum_vp = 0
        for k in range(p, p_next):
            if orbit[k] & 1:
                o_cnt += 1
            else:
                e_cnt += 1
                sum_vp += v_arr[k + 1]
        slack = 615 * sum_vp - (861 * e_cnt + 39 * o_cnt - 123)
        if slack <= 0:
            return False
        uc2_min_slack = min(uc2_min_slack, slack)

    if uc2_min_slack != 3648:
        return False

    # +7 reads: interior reads = 1 on all 21 odd runs; cash read = 2 on the
    # 20 runs with a prescribed following gap g_i >= 2.
    for i in range(w_hops + 1):
        c_i = c_pos[i]
        d_i = d_list[i]
        for j in range(d_i - 1):
            if v2(orbit[c_i + j] + 7) != 1:
                return False
        if i < w_hops and v2(orbit[c_i + d_i - 1] + 7) != 2:
            return False
    # The last run has no prescribed gap: x_919 == 1 (mod 16), so v_2 = 3.
    if orbit[919] % 16 != 1 or v2(orbit[919] + 7) != 3:
        return False

    # L13725(c) window rigidity ratios.
    h_anc = [math.log2(orbit[pos] + 1) for pos in c_pos]
    k_anc = [g_list[i] + d_list[i + 1] for i in range(w_hops)]
    rig_1 = max(
        (d_list[i] + k_anc[i]) / min(h_anc[i], h_anc[i + 1]) for i in range(w_hops)
    )
    rig_all = (d_list[0] + sum(k_anc)) / min(h_anc)
    return bool(0.093 < rig_1 < 0.094 and 0.919 < rig_all < 0.920)


def main(argv: list[str] | None = None) -> int:
    """Run the L13738 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13738: closed-form Theta(h^2) refutation of (HS) and '
        'variable-depth wall/wallb x L13725(c) decoupling.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13738 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Clause (a1): odd staircase det(A) = (-1)^(m+1) 2^(m^2 - 1) and closed-form A x = e_(2m)',
        check_odd_staircase(quick),
    )
    chk.check(
        'Clause (a2): even companion det(A) = (-1)^(m+1) 2^(m^2) and closed-form A x = e_(2m-1)',
        check_even_companion(quick),
    )
    chk.check(
        'Clause (b1): 256-bit arb alpha - 1 < 192/287 (slack > 0.084) and C_rig(2/5) = 49.8235426...',
        check_decoupling_constants(),
    )
    chk.check(
        'Clause (b2): 20-anchor (920-step, floor log_2 = 1001) Collatz replay: 21 Phi-anchors at K = 880 (pd against full future to 1 at step 6398), UC-2 min slack +3648, +7 reads (20 cash runs), L13725(c)',
        lift_and_replay_20anchor_prefix(),
    )

    elapsed = time.time() - t0
    print(f'L13738 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
