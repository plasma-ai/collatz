#!/usr/bin/env python3
"""Zero-assert flint.arb and exact int/Fraction verification suite for L13758.

Verifies:
  1. Certified flint.arb thresholds:
     - Deep published-input arrival cutoff 0.84/gamma_30 + b_*/a_0 = 2.979492999... < 2.98.
     - Shallow-load thresholds K_* + b_*/a_0 = 5.8974232... and K_* + 1/a_0 = 6.5283529....
     - Exact Haar multiplicative rate t_* = 0.52420506921751075412...,
       m(t_*) = 0.86374428122430567770..., beta = 0.63397152393935861369...,
       and 5x+1 positive drift 2*log_2(5) - 4 > 0.643856.
  2. Exact inverse-tree DP (Clause (b3) clocked 0.087 k):
     - First four exact mean squares 6/3, 32/9, 192/27, 1066/81.
     - Full mode: exact depth-14 enumeration (3^14 = 4,782,969 residues)
       confirming B_14 = max_v b_14(v) = 149 attained at v = 996452 and
       H_2(1/sigma) + 2*(0.087)*(log_2(149)/14) = 1.03967947... < 1.04.
     - Quick mode (--quick): exact DP through depth 10 plus direct exact
       verification of b_14(996452) = 149 via depth-14 backward DFS and
       certified exponent gate at B_14 = 149.
  3. Applegate-Lagarias (1995) Table 2.2 w^+(30) tilting (Clause (b3) strict 0.14 k):
     - Exact integer checks: sum(w^+) = 9788, 2^30 * A(3/2) = 2015098045331155 < 2^51.
     - Certified flint.arb checks: (9/4)^(a_0/sigma) < 2, xi = 0.27844665... < 0.285,
       and 1 + 0.14*xi = 1.0389825... < 1.04.
  4. Exact arithmetic checks for run alignment (l in 2..7), zero-cut witnesses
     (39 mod 96 isolated; 103 mod 288 with child p = (8r-5)/9 = 11 mod 16),
     internal bridge 13 -> 5 -> 1 and 85 -> 1, and the 13-vertex 5x+1 giant
     run chain 1849 -> ... -> 8024901 -> 78368177.
  5. Live exact strict-graph census at k = 14 (full mode; k = 12 in --quick)
     across all four maps, verifying exact sinks, U, P_sink, peak, exit,
     small_hit_peak, size_1, cut_13_size, and exact weight-1 atom count
     floor((Y + a)/(2a)) on odd multiples of a.
"""

from __future__ import annotations

import sys
from fractions import Fraction

import flint
import numpy as np

from tools.core.harness import Checker, evidence_parser

flint.ctx.dps = 60

# Applegate-Lagarias (1995) Table 2.2 majorizing vector w^+(30), odd weight i = 0..30
AL_W_PLUS_30: tuple[int, ...] = (
    1,
    10,
    53,
    174,
    408,
    708,
    1053,
    1310,
    1382,
    1279,
    1025,
    749,
    517,
    359,
    251,
    174,
    111,
    70,
    50,
    35,
    24,
    14,
    10,
    6,
    5,
    3,
    2,
    2,
    1,
    1,
    1,
)


def run_step(z: int, a: int, b: int) -> tuple[int, int]:
    """Apply compressed run map F(z): positive odd block then all consecutive evens."""
    if a == 3 and b == -1 and z == 1:
        return 1, 1
    d = 0
    x = z
    while True:
        x = (a * x + b) >> 1
        d += 1
        if (x & 1) == 0:
            break
    g = (x & -x).bit_length() - 1
    return x >> g, d + g


def check_analytic_thresholds(chk: Checker) -> None:
    """Certify all analytic constants and thresholds via 60-digit flint.arb."""
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    ln5 = flint.arb(5).log()
    sigma = ln3 / ln2
    a0 = sigma - flint.arb(1)
    b_star = flint.arb(1) / sigma
    lam = flint.arb(1) - sigma / flint.arb(2)
    k_star = flint.arb(1) / lam
    gamma_30 = flint.arb(9788).log() / (flint.arb(30) * ln2)

    chk.check(
        'gamma_30 = log_2(9788)/30 in (0.4418932795, 0.4418932796)',
        bool(flint.arb('0.4418932795') < gamma_30)
        and bool(gamma_30 < flint.arb('0.4418932796')),
        f'gamma_30={gamma_30}',
    )

    chk.check(
        'K_* in (4.818841679306, 4.818841679307)',
        bool(flint.arb('4.818841679306') < k_star)
        and bool(k_star < flint.arb('4.818841679307')),
    )

    deep_thresh = (flint.arb(84) / flint.arb(100)) / gamma_30 + b_star / a0
    chk.check(
        'deep arrival threshold 0.84/gamma_30 + b_*/a_0 in (2.979492999, 2.979493000) < 2.98',
        bool(flint.arb('2.979492999') < deep_thresh)
        and bool(deep_thresh < flint.arb('2.979493000'))
        and bool(deep_thresh < flint.arb('2.98')),
        f'deep={deep_thresh}',
    )

    shallow_all = k_star + b_star / a0
    shallow_hi = k_star + flint.arb(1) / a0
    chk.check(
        'shallow-load thresholds K_*+b_*/a_0 in (5.8974232, 5.8974233) and K_*+1/a_0 in (6.5283529, 6.5283530)',
        bool(flint.arb('5.8974232') < shallow_all)
        and bool(shallow_all < flint.arb('5.8974233'))
        and bool(flint.arb('6.5283529') < shallow_hi)
        and bool(shallow_hi < flint.arb('6.5283530')),
    )

    # Haar multiplicative rate: d/dt log m(t) = 0 <=> a_0/(1 - 2^(a_0*t - 1)) - 1/(1 - 2^(-t - 1)) = 0
    def haar_deriv_eq(t: flint.arb) -> flint.arb:
        lhs = a0 / (flint.arb(1) - flint.arb(2) ** (a0 * t - flint.arb(1)))
        rhs = flint.arb(1) / (flint.arb(1) - flint.arb(2) ** (-t - flint.arb(1)))
        return lhs - rhs

    def haar_m(t: flint.arb) -> flint.arb:
        p1 = (flint.arb(2) ** (a0 * t)) / (flint.arb(2) - flint.arb(2) ** (a0 * t))
        p2 = (flint.arb(2) ** (-t)) / (flint.arb(2) - flint.arb(2) ** (-t))
        return p1 * p2

    t_lo = flint.arb('0.52420506921751075412')
    t_hi = flint.arb('0.52420506921751075413')
    chk.check(
        'Haar minimizer t_* in (0.52420506921751075412, 0.52420506921751075413)',
        bool(haar_deriv_eq(t_lo) < flint.arb(0))
        and bool(haar_deriv_eq(t_hi) > flint.arb(0)),
    )
    # Tighten t_* via certified bisection so interval evaluation of m(t_*) has tiny radius
    lo, hi = t_lo, t_hi
    for _ in range(120):
        mid = (lo + hi) / flint.arb(2)
        if bool(haar_deriv_eq(mid) < flint.arb(0)):
            lo = mid
        else:
            hi = mid
    t_ball = lo.union(hi)
    m_star = haar_m(t_ball)
    beta_haar = -flint.arb(3) * m_star.log() / ln2
    chk.check(
        'Haar m(t_*) in (0.86374428122430567770, 0.86374428122430567771) and beta in (0.63397152393935861369, 0.63397152393935861370)',
        bool(flint.arb('0.86374428122430567770') < m_star)
        and bool(m_star < flint.arb('0.86374428122430567771'))
        and bool(flint.arb('0.63397152393935861369') < beta_haar)
        and bool(beta_haar < flint.arb('0.63397152393935861370')),
        f'm_star={m_star}, beta={beta_haar}',
    )

    drift5 = flint.arb(2) * (ln5 / ln2) - flint.arb(4)
    chk.check(
        '5x+1 Haar mean increment 2*log_2(5) - 4 in (0.64385618977, 0.64385618978) > 0',
        bool(flint.arb('0.64385618977') < drift5)
        and bool(drift5 < flint.arb('0.64385618978')),
    )

    # AL Table 2.2 w^+(30) exact integer & flint.arb tilting checks
    sum_w = sum(AL_W_PLUS_30)
    a_num = sum(w * (3**i) * (2 ** (30 - i)) for i, w in enumerate(AL_W_PLUS_30))
    chk.check(
        'AL Table 2.2 w^+(30): 31 entries, sum = 9788, 2^30 * A(3/2) = 2015098045331155 < 2^51',
        len(AL_W_PLUS_30) == 31
        and sum_w == 9788
        and a_num == 2015098045331155
        and a_num < (1 << 51),
    )

    a32 = flint.arb(a_num) / flint.arb(1 << 30)
    conv_base = (flint.arb(9) / flint.arb(4)) ** (a0 / sigma)
    xi = (
        a32.log() / (flint.arb(30) * ln2)
        + (flint.arb(5) / flint.arb(4)).log() / ln2
        - ((flint.arb(9) / flint.arb(4)).log() / ln2) / sigma
    )
    exp_strict = flint.arb(1) + (flint.arb(14) / flint.arb(100)) * xi
    chk.check(
        'strict 0.14k tilting: (9/4)^(a_0/sigma) < 2, xi in (0.27844665, 0.27844666) < 0.285, 1 + 0.14*xi < 1.04',
        bool(conv_base < flint.arb(2))
        and bool(flint.arb('0.27844665') < xi)
        and bool(xi < flint.arb('0.27844666'))
        and bool(exp_strict < flint.arb('1.04')),
        f'exp_strict={exp_strict}',
    )

    # Clocked 0.087k exponent gate at B_14 = 149
    p_inv = flint.arb(1) / sigma
    h2_p = (
        -(p_inv * p_inv.log() + (flint.arb(1) - p_inv) * (flint.arb(1) - p_inv).log())
        / ln2
    )
    gamma_14 = flint.arb(149).log() / (flint.arb(14) * ln2)
    exp_clocked = h2_p + flint.arb(2) * (flint.arb(87) / flint.arb(1000)) * gamma_14
    chk.check(
        'clocked 0.087k exponent H_2(1/sigma) + 2*(0.087)*(log_2(149)/14) in (1.03967947, 1.03967949) < 1.04',
        bool(flint.arb('1.03967947') < exp_clocked)
        and bool(exp_clocked < flint.arb('1.03967949'))
        and bool(exp_clocked < flint.arb('1.04')),
        f'exp_clocked={exp_clocked}',
    )


def exact_b_depth(v: int, depth: int) -> int:
    """Exact recursive count b_depth(v) for a single target v mod 3^depth."""
    if depth == 0:
        return 1
    ans = exact_b_depth(2 * v, depth - 1)
    if v % 3 == 2:
        ans += exact_b_depth((2 * v - 1) // 3, depth - 1)
    return ans


def check_inverse_widths(chk: Checker, quick: bool) -> None:
    """Verify exact inverse-tree mean squares (j=1..4) and B_14 = 149 at v = 996452."""
    max_j = 10 if quick else 14
    cur = np.array([1], dtype=np.int64)
    expected_msq = {
        1: Fraction(6, 3),
        2: Fraction(32, 9),
        3: Fraction(192, 27),
        4: Fraction(1066, 81),
    }
    msq_ok = True
    b14_val = 0
    b14_arg = -1
    for j in range(1, max_j + 1):
        prev_len = len(cur)
        mod = prev_len * 3
        v = np.arange(mod, dtype=np.int64)
        nxt = cur[(2 * v) % prev_len].copy()
        idx2 = np.arange(2, mod, 3, dtype=np.int64)
        nxt[idx2] += cur[((2 * idx2 - 1) // 3) % prev_len]
        cur = nxt
        if int(cur.sum()) != (1 << (2 * j)):
            msq_ok = False
        if j in expected_msq:
            sq_sum = int(np.sum(cur * cur))
            if Fraction(sq_sum, mod) != expected_msq[j]:
                msq_ok = False
        if j == 14:
            b14_val = int(cur.max())
            b14_arg = int(cur.argmax())

    chk.check(
        'exact inverse-tree sums 4^j and mean squares 6/3, 32/9, 192/27, 1066/81',
        msq_ok,
    )
    if quick:
        w = exact_b_depth(996452, 14)
        chk.check(
            'direct exact b_14(996452) == 149 (quick spot-check)', w == 149, f'got {w}'
        )
    else:
        chk.check(
            'full depth-14 DP (3^14 = 4,782,969 residues): max b_14 = 149 at v = 996452',
            b14_val == 149 and b14_arg == 996452,
            f'max={b14_val} at {b14_arg}',
        )


def check_witnesses_and_cuts(chk: Checker) -> None:
    """Verify run alignment, zero-cut witnesses, 13 -> 5 bridge, and 5x+1 13-vertex chain."""
    # Run alignment l in {2..7}: 2^l y == 7 mod 9 gives w = (2^l y - 1)/3 == 2 mod 3, odd, T(w) even
    align_ok = True
    for y in range(1, 200, 2):
        if y % 3 == 0:
            continue
        found = [l_val for l_val in range(2, 8) if ((1 << l_val) * y) % 9 == 7]
        if len(found) != 1:
            align_ok = False
            continue
        l_val = found[0]
        w = ((1 << l_val) * y - 1) // 3
        if (w & 1) == 0 or w % 3 != 2 or ((3 * w + 1) // 2) % 2 != 0:
            align_ok = False
    chk.check(
        'run alignment l in {2..7}: unique w = (2^l y - 1)/3 == 2 mod 3, odd, T(w) even',
        align_ok,
    )

    # Zero-cut witnesses: 39 mod 96 isolated; 103 mod 288 with p = (8r-5)/9 == 11 mod 16
    cut_ok = True
    for q in range(20):
        z = 96 * q + 39
        fz, steps_z = run_step(z, 3, 1)
        if z % 3 != 0 or fz != (27 * z + 19) // 16 or steps_z != 4:
            cut_ok = False
        r = 288 * q + 103
        fr, steps_r = run_step(r, 3, 1)
        p_child = (8 * r - 5) // 9
        fp, steps_p = run_step(p_child, 3, 1)
        if (
            fr != (27 * r + 19) // 16
            or steps_r != 4
            or (8 * r - 5) % 9 != 0
            or p_child % 16 != 11
            or fp != r
            or steps_p != 3
        ):
            cut_ok = False
    chk.check(
        'zero-cut witnesses: 39 mod 96 isolated & 103 mod 288 child p=(8r-5)/9 -> r',
        cut_ok,
    )

    # Internal Cheeger bridge 13 -> 5 -> 1 and 85 -> 1
    f13, _ = run_step(13, 3, 1)
    f5, _ = run_step(5, 3, 1)
    f85, _ = run_step(85, 3, 1)
    chk.check(
        'internal Cheeger bridge paths 13 -> 5 -> 1 and 85 -> 1',
        f13 == 5 and f5 == 1 and f85 == 1,
    )

    # 5x+1 13-vertex genuine run chain
    chain = (
        1849,
        5779,
        903,
        1129,
        3529,
        11029,
        673177,
        2103679,
        2629599,
        3286999,
        4108749,
        8024901,
        78368177,
    )
    chain_ok = all(
        run_step(chain[i], 5, 1)[0] == chain[i + 1] for i in range(len(chain) - 1)
    )
    chk.check(
        '5x+1 13-vertex genuine run chain 1849 -> ... -> 8024901 -> 78368177', chain_ok
    )


def run_strict_graph_census(chk: Checker, k: int) -> None:
    """Live exact strict-graph census at scale X = 2^k for all 4 maps."""
    x_lim = 1 << k
    n = x_lim >> 1
    y_cut = 1 << (k // 2)  # exact integer sqrt(2^k) for even k
    small_n = (y_cut + 1) // 2

    # Expected exact strict-graph census values at k=12 and k=14
    expected = {
        12: {
            (3, 1): (203, 408, 3392, 40, 767, 0, 1640, 722),
            (3, -1): (201, 473, 9805, 79, 3281, 0, None, None),
            (3, 5): (201, 479, 18573, 132, 1595, 0, None, None),
            (5, 1): (726, 1978, 28502, 72, 1849, 54, None, None),
        },
        14: {
            (3, 1): (806, 1761, 33993, 106, 14215, 0, 6431, 2850),
            (3, -1): (807, 1666, 31174, 142, 1025, 0, None, None),
            (3, 5): (802, 1567, 11429, 49, 12539, 0, None, None),
            (5, 1): (2909, 8018, 194034, 210, 8749, 185, None, None),
        },
    }[k]

    all_ok = True
    atom_ok = True
    decomp_ok = True

    for a, b in ((3, 1), (3, -1), (3, 5), (5, 1)):
        edge = [-1] * n
        for i in range(n):
            y, _st = run_step(2 * i + 1, a, b)
            if y < x_lim:
                edge[i] = y >> 1

        # Resolve functional graph: -2 = NEW, -3 = BUSY, -1 = CYCLE
        def resolve(cut: int, graph_edge: list[int] = edge) -> list[int]:
            label = [-2] * n
            for i in range(n):
                if i < cut:
                    label[i] = i
                elif graph_edge[i] == -1:
                    label[i] = -1 if cut > 0 else i
            for i in range(n):
                if label[i] != -2:
                    continue
                path: list[int] = []
                z = i
                while label[z] == -2:
                    label[z] = -3
                    path.append(z)
                    z = graph_edge[z]
                end = -1 if label[z] == -3 else label[z]
                for v in path:
                    label[v] = end
            return label

        end_lbl = resolve(0)
        first_lbl = resolve(small_n)

        load = [0] * n
        for i in range(n):
            if end_lbl[i] >= 0:
                load[end_lbl[i]] += 1
        sinks = sum(1 for c_val in load if c_val > 0)
        u_tot = sum(load)
        p_sink = sum(c_val * c_val for c_val in load)
        peak = max(load)
        winner = 2 * load.index(peak) + 1

        # First-entry weights q_X(t) and W_X(e)
        q_w = [0] * small_n
        for i in range(n):
            if first_lbl[i] >= 0:
                q_w[first_lbl[i]] += 1

        # Check exact weight-1 atoms at odd multiples of a
        wt1_cnt = 0
        for i in range(small_n):
            t_val = 2 * i + 1
            if t_val % a == 0:
                if q_w[i] != 1:
                    atom_ok = False
                wt1_cnt += 1
        if wt1_cnt != (y_cut + a) // (2 * a):
            atom_ok = False

        w_load = [0] * n
        for i in range(small_n):
            if end_lbl[i] >= 0:
                w_load[end_lbl[i]] += q_w[i]
        small_hit_peak = max(w_load)

        # Verify last-small-vertex decomposition (4)
        # v in I is last small iff end_lbl[v] >= 0 and no later in-box vertex lies in I
        last_small_nodes: list[int] = []
        for i in range(small_n):
            if end_lbl[i] < 0:
                continue
            cur = edge[i]
            hits_small_again = False
            while cur != -1:
                if cur < small_n:
                    hits_small_again = True
                    break
                cur = edge[cur]
            if not hits_small_again:
                last_small_nodes.append(i)
        # Count A_X(v) for each last small node
        a_cnt = [0] * n
        for i in range(n):
            if end_lbl[i] < 0:
                continue
            cur = i
            last_s = -1
            while cur != -1:
                if cur < small_n:
                    last_s = cur
                cur = edge[cur]
            if last_s >= 0:
                a_cnt[last_s] += 1
        w_from_last = [0] * n
        for v in last_small_nodes:
            w_from_last[end_lbl[v]] += a_cnt[v]
        if w_from_last != w_load:
            decomp_ok = False

        exp_sinks, exp_u, exp_p, exp_pk, exp_ex, exp_wpk, exp_s1, exp_c13 = expected[
            (a, b)
        ]
        if (sinks, u_tot, p_sink, peak, winner, small_hit_peak) != (
            exp_sinks,
            exp_u,
            exp_p,
            exp_pk,
            exp_ex,
            exp_wpk,
        ):
            all_ok = False

        if a == 3 and b == 1:
            # Verify component of 1 and subtree of 13 behind 13 -> 5
            children: list[list[int]] = [[] for _ in range(n)]
            for i in range(n):
                if edge[i] >= 0 and not (i == 0 and edge[i] == 0):
                    children[edge[i]].append(i)

            def subtree_size(
                root_idx: int, graph_children: list[list[int]] = children
            ) -> int:
                stack = [root_idx]
                cnt = 0
                while stack:
                    u = stack.pop()
                    cnt += 1
                    stack.extend(graph_children[u])
                return cnt

            s1 = subtree_size(0)
            c13 = subtree_size(13 >> 1)
            if s1 != exp_s1 or c13 != exp_c13:
                all_ok = False

    chk.check(
        f'live strict k={k} 4-map census matches exact sinks, U, P_sink, peak, exit, max W, C_1, cut(13->5)',
        all_ok,
    )
    chk.check(
        f'exact weight-1 atoms q_X(t) = 1 at all floor((Y+a)/(2a)) odd multiples of a (k={k})',
        atom_ok,
    )
    chk.check(
        f'exact last-small-vertex decomposition (4) W_X(e) = sum A_X(v) across all 4 maps (k={k})',
        decomp_ok,
    )


def main() -> int:
    """Run all L13758 evidence checks."""
    parser = evidence_parser(
        'Verify L13758 sink-pair gates, shallow bounds, Haar rate, and Cheeger wall.'
    )
    args = parser.parse_args()

    chk = Checker()
    check_analytic_thresholds(chk)
    check_inverse_widths(chk, quick=args.quick)
    check_witnesses_and_cuts(chk)
    run_strict_graph_census(chk, k=12 if args.quick else 14)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
