#!/usr/bin/env python3
"""Exact integer, Fraction, DFT, and combinatorial verification suite for L13689.

Verifies:
  1. Clause (a): GP partition and k=2,3 product-set caps on Collatz orbit
     segments, E=0 multiplicity 1, weighted {2,3}-unit height transfer, and
     concrete seed-7 collision u_* = 27/16.
  2. Clause (b): L13607 beta_FH = 0.9046812318... and finite DFT floor,
     ambient-room inequality H_2(p) <= 1 <= c(p), AP energy (2N^3+N)/3,
     W_(u,a) = {C(w)} multiplication tables, avg-vs-peak witness, and
     mod-3^6 vs char-0 witness.
  3. Clause (c): width-8 odd-band |W * C| >= (1/2)|W||C| (max 3-power chain 2),
     width-8 Sturmian chart and L13610 sawtooth carry multiplicative saturation,
     and Statement 4/5 saturation exponents.
"""

from __future__ import annotations

import itertools
import math
import sys
import time
from collections import Counter
from fractions import Fraction

from flint import acb, arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
LN3 = arb(3).log()
ALPHA = LN3 / LN2
THETA = LN2 / LN3


def h2_arb(p_val: arb) -> arb:
    """Compute certified binary entropy H_2(p_val) for p_val in (0, 1)."""
    return (-p_val * p_val.log() - (1 - p_val) * (1 - p_val).log()) / LN2


def floor_arb(val: arb) -> int:
    """Return certified floor of ball val, raising if val straddles an integer."""
    res = val.floor().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return int(res)


def shortcut_t(x_val: int) -> int:
    """Apply one shortcut Collatz step T(x)."""
    return x_val // 2 if x_val % 2 == 0 else (3 * x_val + 1) // 2


def p_adic_norm(q_val: Fraction, prime: int) -> Fraction:
    """Compute exact p-adic absolute value |q|_p for nonzero Fraction q."""
    num, den = abs(q_val.numerator), q_val.denominator
    val = 0
    while num % prime == 0:
        num //= prime
        val += 1
    while den % prime == 0:
        den //= prime
        val -= 1
    return Fraction(1, prime**val) if val >= 0 else Fraction(prime ** (-val), 1)


def projective_height_q(vec: list[Fraction]) -> Fraction:
    """Compute exact multiplicative projective height H_Q(vec)."""
    lcm_den = 1
    for q_v in vec:
        lcm_den = math.lcm(lcm_den, q_v.denominator)
    ints = [int(q_v * lcm_den) for q_v in vec]
    g_val = math.gcd(*ints)
    return Fraction(max(abs(v_i) // g_val for v_i in ints), 1)


def sturmian_advances(n_len: int) -> list[int]:
    """Compute exact Sturmian advance list of length n_len for alpha = log_2 3."""
    return [(3 ** (j + 1)).bit_length() - (3**j).bit_length() for j in range(n_len)]


def legal_width8_charts(adv: list[int]) -> list[int]:
    """Enumerate all legal width-8 label charts for a given advance list."""
    n_len = len(adv)
    a_pref = [0]
    for a_i in adv:
        a_pref.append(a_pref[-1] + a_i)
    charts: list[int] = []

    def dfs(idx: int, b_prev: int, acc: int) -> None:
        if idx == n_len:
            charts.append(acc)
            return
        term = (3 ** (n_len - 1 - idx)) * (1 << (a_pref[idx] + 2 - b_prev))
        acc_next = acc + term
        a_i = adv[idx]
        for b_next in (0, 1, 2):
            if a_i + b_prev - b_next >= 1:
                dfs(idx + 1, b_next, acc_next)

    for b0 in (0, 1, 2):
        dfs(0, b0, 0)
    return charts


def sawtooth_carries(m_cells: int, ell: int) -> list[int]:
    """Construct exact L13610-style sawtooth carry integers."""
    f_len = (2 * ell) // 5
    free_len = ell - f_len
    k_free = max(1, round(float(((THETA - arb(2) / 5) * ell).mid())))
    cell_tails: list[list[int]] = []
    for idxs in itertools.combinations(range(free_len), k_free):
        tail = [0] * free_len
        for pos in idxs:
            tail[pos] = 1
        cell_tails.append([1] * f_len + tail)

    words: list[list[int]] = [[]]
    for _ in range(m_cells):
        new_words: list[list[int]] = []
        for word in words:
            for c_tail in cell_tails:
                new_words.append(word + c_tail)
                if len(new_words) >= 600:
                    break
            if len(new_words) >= 600:
                break
        words = new_words

    carries: list[int] = []
    for word in words:
        w_len = len(word)
        ones_right = 0
        c_val = 0
        for idx in range(w_len - 1, -1, -1):
            if word[idx] == 1:
                c_val += (1 << idx) * (3**ones_right)
                ones_right += 1
        carries.append(c_val)
    return sorted(set(carries))


def main(argv: list[str] | None = None) -> int:
    """Run the L13689 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13689: Erdos-Szemeredi orbit sumset bounds and nine sharp obstructions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13689 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a1): GP partition and k=2,3 product-set caps on Collatz orbit segments
    cases = [(27, 15), (31, 15), (41, 14), (703, 15), (871, 15), ((1 << 12) - 1, 14)]
    gp_ok = True
    for seed, n_len in cases:
        xs: list[int] = []
        x_cur = seed
        evens = 0
        for _ in range(n_len):
            xs.append(x_cur)
            if x_cur % 2 == 0:
                evens += 1
            x_cur = shortcut_t(x_cur)
        if len(set(xs)) < n_len:
            continue
        a_set = [xi + 1 for xi in xs]
        blocks: list[list[int]] = [[a_set[0]]]
        for idx in range(n_len - 1):
            if xs[idx] % 2 == 1:
                if 2 * a_set[idx + 1] != 3 * a_set[idx]:
                    gp_ok = False
                blocks[-1].append(a_set[idx + 1])
            else:
                if 2 * a_set[idx + 1] != a_set[idx] + 1:
                    gp_ok = False
                blocks.append([a_set[idx + 1]])
        evens_pref = sum(1 for xi in xs[:-1] if xi % 2 == 0)
        prods2 = {a * b for a in a_set for b in a_set}
        prods3 = {a * b * c for a in a_set for b in a_set for c in a_set}
        cap2 = math.comb(evens + 2, 2) * (2 * (n_len - 1) + 1)
        cap3 = math.comb(evens + 3, 3) * (3 * (n_len - 1) + 1)
        if not (
            len(blocks) == evens_pref + 1 <= evens + 1
            and len(prods2) <= cap2
            and len(prods3) <= cap3
        ):
            gp_ok = False
    chk.check(
        'Clause (a1) GP partition and k = 2, 3 product-set caps on 6 Collatz orbit segments',
        gp_ok,
    )

    seed0 = (1 << 10) - 1
    xs0: list[int] = []
    x_cur = seed0
    for _ in range(10):
        xs0.append(x_cur)
        x_cur = shortcut_t(x_cur)
    a0 = [xi + 1 for xi in xs0]
    prods2_0 = {a * b for a in a0 for b in a0}
    sums0: Counter[int] = Counter()
    for mask in range(1 << 10):
        sums0[sum(a0[j] for j in range(10) if (mask >> j) & 1)] += 1

    xs27: list[int] = []
    x_cur = 27
    for _ in range(12):
        xs27.append(x_cur)
        x_cur = shortcut_t(x_cur)
    a27 = [xi + 1 for xi in xs27]
    sums27: Counter[int] = Counter()
    for mask in range(1 << 12):
        sums27[sum(a27[j] for j in range(12) if (mask >> j) & 1)] += 1
    chk.check(
        'Clause (a1)/(a2) E = 0 pure GP gives |prods_2| = 2N-1, M_10 = 1, and L13565(a) holds at seed = 27',
        len(prods2_0) == 19
        and max(sums0.values()) == 1
        and Fraction(max(sums27.values())) >= (Fraction(4, 3) ** 12) / (3 * 28),
    )

    # 2. Clause (a2): Weighted {2, 3}-unit height transfer and seed-7 collision
    equations = [
        ([5, 7, -31], [Fraction(1), Fraction(3, 2), Fraction(1, 2)]),
        ([35, -5, -95], [Fraction(1), Fraction(9, 4), Fraction(1, 4)]),
        (
            [11, 13, -5, -77],
            [Fraction(1), Fraction(3, 2), Fraction(9, 4), Fraction(1, 4)],
        ),
    ]
    sunit_ok = True
    for a_list, u_list in equations:
        m_len = len(a_list)
        r_dim = m_len - 1
        if sum(a_list[s] * u_list[s] for s in range(m_len)) != 0:
            sunit_ok = False
        h_0 = max(abs(a_v) for a_v in a_list)
        x_vec = [a_list[s] * u_list[s] for s in range(r_dim)]
        h_x = projective_height_q(x_vec)
        h_u = projective_height_q(u_list)
        lam = Fraction(1, 1)
        for place in ('inf', 2, 3):
            if place == 'inf':
                norms_x = [abs(xi) for xi in x_vec]
                norm_last = abs(a_list[-1] * u_list[-1])
            else:
                norms_x = [p_adic_norm(xi, place) for xi in x_vec]
                norm_last = p_adic_norm(a_list[-1] * u_list[-1], place)
            max_nx = max(norms_x)
            prod_all = norm_last
            for val in norms_x:
                prod_all *= val
            lam *= prod_all / (max_nx ** (r_dim + 1))
        if not (
            lam <= (Fraction(h_0) ** m_len) / (h_x ** (r_dim + 1))
            and h_u <= m_len * (h_0**3) * h_x
        ):
            sunit_ok = False
    chk.check(
        'Clause (a2) weighted {2, 3}-unit Schmidt product and Case-1 height transfer',
        sunit_ok,
    )

    x_cur = 7
    ys7: list[int] = []
    evens_so_far: list[int] = []
    e_cnt = 0
    for _ in range(5):
        ys7.append(x_cur + 1)
        evens_so_far.append(e_cnt)
        if x_cur % 2 == 0:
            e_cnt += 1
        x_cur = shortcut_t(x_cur)
    u_star = Fraction(3 ** (4 - evens_so_far[4]), 1 << 4)
    chk.check(
        'Clause (a2) seed = 7 collision y_0 + y_2 - y_1 - y_4 = 0 with u_* = 27/16, |u_*|_2 = 16',
        ys7 == [8, 12, 18, 27, 14]
        and ys7[0] + ys7[2] - ys7[1] - ys7[4] == 0
        and u_star == Fraction(27, 16)
        and p_adic_norm(u_star, 2) == 16
        and projective_height_q([Fraction(1), u_star]) >= 16,
    )

    # 3. Clause (b): Five sharp obstructions on L13565(c) / L13607 / 0.0781
    h_theta = h2_arb(THETA)
    eta_star = 1 - h_theta
    beta_fh = h_theta / (2 - h_theta)
    eta_fh = 1 - beta_fh

    m_mod = 16
    n1_arr = [2, 0, 1, 0, 0, 3, 0, 1, 0, 0, 2, 0, 1, 0, 0, 0]
    n2_arr = [0, 1, 0, 2, 1, 0, 0, 0, 3, 0, 0, 1, 0, 0, 2, 1]
    w1_s, w2_s = sum(n1_arr), sum(n2_arr)
    two_pi_i = acb(0, 2 * arb.pi())
    hat1 = [
        sum(
            (n1_arr[b] * (-two_pi_i * xi * b / m_mod).exp() for b in range(m_mod)),
            acb(0),
        )
        for xi in range(m_mod)
    ]
    hat2 = [
        sum(
            (n2_arr[b] * (-two_pi_i * xi * b / m_mod).exp() for b in range(m_mod)),
            acb(0),
        )
        for xi in range(m_mod)
    ]
    norm1 = (sum((abs(v) ** 2 for v in hat1), arb(0)) / m_mod).sqrt()
    norm2 = (sum((abs(v) ** 2 for v in hat2), arb(0)) / m_mod).sqrt()
    bfh_ok = bool(norm1 * norm2 >= arb(w1_s * w2_s) / m_mod) and bool(
        norm1 * norm2 >= arb(w1_s * w2_s).sqrt()
    )
    eta_fh_ref = 2 * eta_star / (1 + eta_star)
    chk.check(
        'Clause (b1) L13607 beta_FH = 0.9046812318..., eta_FH < 1/10, and finite DFT floor on Z/16Z',
        bool(abs(beta_fh - arb(9046812318) / 10**10) < arb(1) / 10**8)
        and eta_fh.overlaps(eta_fh_ref)
        and bool(abs(eta_fh - eta_fh_ref) < arb(1) / 10**50)
        and bool(eta_fh < arb(1) / 10)
        and bfh_ok,
    )

    ambient_ok = True
    for i in range(1, 1000):
        p_i = arb(i) / 1000
        if i != 500 and not bool(h2_arb(p_i) < 1):
            ambient_ok = False
        if not bool(arb(1) <= arb(1).max(ALPHA * p_i)):
            ambient_ok = False
    ap_ok = True
    for n_ap in (10, 25, 40):
        a_ap = list(range(1, n_ap + 1))
        diff_c = Counter(a - b for a in a_ap for b in a_ap)
        if sum(v * v for v in diff_c.values()) != (2 * n_ap**3 + n_ap) // 3:
            ap_ok = False
        if 4 * len({a * b for a in a_ap for b in a_ap}) <= n_ap * n_ap:
            ap_ok = False
    chk.check(
        'Clause (b2) ambient-room inequality H_2(p) <= 1 <= c(p) and AP energy (2N^3+N)/3',
        ambient_ok and ap_ok,
    )

    w_u_list = (8, 9) if quick else (8, 9, 10)
    cw_ok = True
    for u_len in w_u_list:
        a_cnt = floor_arb(THETA * u_len)
        w_set = {
            sum((1 << pos) * (3 ** (a_cnt - 1 - idx)) for idx, pos in enumerate(ones))
            for ones in itertools.combinations(range(u_len), a_cnt)
        }
        prods_w = {x * y for x in w_set for y in w_set}
        max_sym = len(w_set) * (len(w_set) + 1) // 2
        density = Fraction(len(prods_w), max_sym)
        exp_val = arb(len(prods_w)).log() / arb(len(w_set)).log()
        if not (
            len(w_set) == math.comb(u_len, a_cnt)
            and density > Fraction(4, 5)
            and bool(exp_val > arb(179) / 100)
        ):
            cw_ok = False
    chk.check(
        'Clause (b2) W_(u,a) = {C(w)} has near-maximal multiplication table (density > 0.80, exp > 1.79)',
        cw_ok,
    )

    m_toy = 20
    b_toy = set(range(1, m_toy + 1)) | {3**j for j in range(1, m_toy + 1)}
    sum_toy: Counter[int] = Counter()
    for a_v in b_toy:
        for b_v in b_toy:
            sum_toy[a_v + b_v] += 1
    mod3 = 3**6
    s_mod = [1 + j * (3**3) for j in range(27)]
    sum_m = {(a + b) % mod3 for a in s_mod for b in s_mod}
    prod_m = {(a * b) % mod3 for a in s_mod for b in s_mod}
    prod_z = {a * b for a in s_mod for b in s_mod}
    chk.check(
        'Clause (b3)/(b5) avg-vs-peak witness (peak >= 20) and mod-3^6 vs char-0 witness (27 vs >250)',
        len(sum_toy) >= m_toy * m_toy
        and max(sum_toy.values()) >= m_toy
        and len(sum_m) == 27
        and len(prod_m) == 27
        and len(prod_z) > 250,
    )

    # 4. Clause (c): Four sharp obstructions on width-8 Statement 6 & L13590-L13634
    band_ok = True
    max_chain = 0
    l_list = [10, 100] if quick else [10, 100, 1000]
    for l_val in l_list:
        w_band = [w for w in range(l_val, 8 * l_val) if w % 2 == 1]
        c_set = [(1 << a, 3**b) for a in range(5) for b in range(5)]
        prods_b = {w * p2 * p3 for w in w_band for p2, p3 in c_set}
        if 2 * len(prods_b) < len(w_band) * len(c_set):
            band_ok = False
        for w in w_band:
            chain = 1
            t_cur = w
            while 3 * t_cur < 8 * l_val:
                t_cur *= 3
                chain += 1
            if chain > max_chain:
                max_chain = chain
    chk.check(
        'Clause (c2) width-8 odd band [L, 8L) has max 3-power chain = 2 and |W * C| >= (1/2)|W||C|',
        band_ok and max_chain == 2,
    )

    expected_sturmian = {
        5: (66, 2056, 2211),
        6: (117, 6528, 6903),
        7: (285, 39305, 40755),
    }
    chart_ok = True
    for n_st in (5, 6) if quick else (5, 6, 7):
        adv = sturmian_advances(n_st)
        c_vals = sorted(set(legal_width8_charts(adv)))
        prods_c = {
            c_vals[i] * c_vals[j]
            for i in range(len(c_vals))
            for j in range(i, len(c_vals))
        }
        max_pairs = len(c_vals) * (len(c_vals) + 1) // 2
        if (len(c_vals), len(prods_c), max_pairs) != expected_sturmian[n_st]:
            chart_ok = False
        if Fraction(len(prods_c), max_pairs) <= Fraction(9298, 10000):
            chart_ok = False
    chk.check(
        'Clause (c3) exact width-8 Sturmian chart ratios (2056/2211, 6528/6903, 39305/40755)',
        chart_ok,
    )

    saw_c = sawtooth_carries(m_cells=3, ell=5)
    saw_prods = {
        saw_c[i] * saw_c[j] for i in range(len(saw_c)) for j in range(i, len(saw_c))
    }
    saw_max = len(saw_c) * (len(saw_c) + 1) // 2
    chk.check(
        'Clause (c3) exact L13610 sawtooth carry ratio (M=3, ell=5: 378/378 = 1)',
        (len(saw_c), len(saw_prods), saw_max) == (27, 378, 378),
    )

    w_ap = [1001 + 2 * j for j in range(400)]
    ap_prods = {
        w_ap[i] * w_ap[j] for i in range(len(w_ap)) for j in range(i, len(w_ap))
    }
    ap_pairs = len(w_ap) * (len(w_ap) + 1) // 2
    stmt4_exp = arb(133) / (120 * ALPHA)
    stmt5_exp = arb(130) / (120 * ALPHA)
    chk.check(
        'Clause (c3) AP control in [L, 8L) and Statement 4/5 saturation exponents (> 0.699, > 0.683)',
        2 * len(ap_prods) > ap_pairs
        and bool(stmt4_exp > arb(699) / 1000)
        and bool(stmt5_exp > arb(683) / 1000),
    )

    print(f'Completed L13689 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
