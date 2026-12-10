#!/usr/bin/env python3
"""Zero-assert 256-bit flint.arb and exact int/Fraction verification for L13769.

Verifies:
  1. Clause (a1)-(a2) ballot counting:
     - 80-dps (>260-bit) flint.arb constants: alpha = H_2(log_3 2), p, r,
       1/(6 ln 3), C_1 = 1 + 2/sigma^2, C_mode, c_W^lo = 0.37895 (tail 0.46439),
       C_W^up = 5448.31, C_V^up = 18627.87, and 2^(1 - alpha) > 1.0352968.
     - Exact Fraction stopped-martingale identities E[Y_tau + 1] = x + 1 and
       E[f(Y_tau)] = f(x) - sigma^2 E[tau].
     - Exact integer DP for W_m (OEIS A076227) through m = 1500 (300 in --quick),
       exact V_m = W_m proof at m in {16, 24, 32, 48}, and doubling-jump
       non-convergence (W_(m+1) = 2 W_m).
  2. Clause (a3) AP dichotomy, prescribed dyadic shells, and mirror shells:
     - Direct census of (V_m, Q_m, R_m) through m = 20 (16 in --quick).
     - Constructive Raney + CRT AP live starts and prescribed dyadic shells on
       5 test APs, exact caps on 7 contracting APs, cumulative A_(q, N)(X), and
       relaxed ballot checks on mirrors d in {1, -1, 5}.
  3. Clause (b1)-(b2) quantitative all-moduli ternary transport & annular padding:
     - 216-triple digit basis D = {1, 2, 4, 8, 16, 32} on [12, 94].
     - Exhaustive modular pair & 3-adic lift transitions on {5, 7, 11, 13, 25, 35, 77}.
     - Replay over 19 moduli checking n == A mod B, j <= T_*, boxed intermediate
       heights <= 2^(T_*) x, and even final step (prev == 2 * x).
     - Mirror 5Z obstruction, cycles, odd- and even-modulus (a >= 1, w >= 1)
       annular padding, and 18 prescribed physical half-bands.
  4. Clause (b3) independent all-moduli quinary transport:
     - Replay across 12 moduli (including 3 | B and 5 | B) checking n == A mod B,
       exact claimed clock bound T_*^(5), boxed heights, and even final step.
"""

from __future__ import annotations

import math
import sys
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product

import flint

from tools.core.harness import Checker, evidence_parser

flint.ctx.dps = 80


# ---------------------------------------------------------------------------
# Core maps and arithmetic helpers
# ---------------------------------------------------------------------------


def step_d(x: int, d: int) -> int:
    """Apply ternary shortcut map T_d(x)."""
    return (3 * x + d) >> 1 if (x & 1) else x >> 1


def step_q5(x: int) -> int:
    """Apply quinary shortcut map T^(5)(x)."""
    return (5 * x + 1) >> 1 if (x & 1) else x >> 1


def is_live_t1(n: int) -> bool:
    """Return True iff T_1^i(n) >= n for all 0 <= i <= L(n)."""
    horizon = n.bit_length()
    x = n
    for _ in range(horizon):
        x = (3 * x + 1) >> 1 if (x & 1) else x >> 1
        if x < n:
            return False
    return True


def ord2(m: int) -> int:
    """Multiplicative order of 2 modulo odd m >= 1 (1 at m = 1)."""
    if m == 1:
        return 1
    t, z = 1, 2 % m
    while z != 1:
        t += 1
        z = (2 * z) % m
    return t


def split_p(n: int, p: int) -> tuple[int, int]:
    """Return (v_p(n), n / p^v_p(n))."""
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def ceil_pm(m: int) -> int:
    """Exact ceil(m * log_3 2): smallest integer k >= 0 with 3^k >= 2^m."""
    target = 1 << m
    k = int(m * 0.6309297535714574)
    while 3**k < target:
        k += 1
    while k > 0 and 3 ** (k - 1) >= target:
        k -= 1
    return k


def parity_word_to_residue(word: list[int]) -> int:
    """Invert Terras's bijection: unique r in [0, 2^len) with parity vector word."""
    r = 0
    for j, bit in enumerate(word):
        x = r
        for _ in range(j):
            x = step_d(x, 1)
        if (x & 1) != bit:
            r += 1 << j
    return r


def crt_pair(a1: int, m1: int, a2: int, m2: int) -> int:
    """Solve x == a1 (mod m1), x == a2 (mod m2) for coprime m1, m2."""
    inv = pow(m1, -1, m2)
    t = ((a2 - a1) * inv) % m2
    return a1 + m1 * t


# ---------------------------------------------------------------------------
# Clause (b1)-(b2): Constructive all-moduli ternary transport engine
# ---------------------------------------------------------------------------

DIGITS: tuple[int, ...] = tuple(1 << j for j in range(6))
BASE_DIGITS: dict[int, tuple[int, int, int]] = {
    a + 3 * b + 9 * c: (a, b, c) for a, b, c in product(DIGITS, repeat=3)
}


def digit_intervals(m: int) -> list[tuple[int, int]]:
    """Build [l_3, h_3], ..., [l_h, h_h] until width >= 2 m."""
    rows = [(12, 94)]
    while rows[-1][1] - rows[-1][0] < 2 * m:
        lo, hi = rows[-1]
        rows.append((3 * lo + 32, 3 * hi + 1))
    return rows


def digit_expansion(target: int, m: int, rows: list[tuple[int, int]]) -> list[int]:
    """Represent target mod m as sum_(i=1)^h 3^(i-1) d_i with d_i in DIGITS."""
    lo, _hi = rows[-1]
    n = lo + (target - lo) % m
    if n % 3 == 0:
        n += m
    digits: list[int] = []
    for prev_lo, prev_hi in reversed(rows[:-1]):
        digit = next(
            d_val
            for d_val in DIGITS
            if (n - d_val) % 3 == 0
            and (n - d_val) % 9 != 0
            and prev_lo <= (n - d_val) // 3 <= prev_hi
        )
        digits.append(digit)
        n = (n - digit) // 3
    return digits + list(BASE_DIGITS[n])


def transport_plan(
    modulus: int, residue: int, carry: int
) -> tuple[
    int, int, int, int, int, int, int, int, int, list[tuple[int, int]], int, int, int
]:
    """Precompute parameters and certified clock bound T_* for (B, A, d)."""
    a, odd = split_p(modulus, 2)
    b, m = split_p(odd, 3)
    if carry == 5 and m % 5 == 0:
        raise ValueError('modulus shares 5 with carry d=5')
    rep = 1 + (residue - 1) % modulus
    endpoint, w = rep, 0
    for _ in range(a):
        w += endpoint & 1
        endpoint = step_d(endpoint, carry)
    ell = ord2(m)
    period_l = math.lcm(ell, 2 * (3 ** max(0, b + w - 1)))
    s = 1 + split_p(period_l, 3)[0]
    rows = digit_intervals(m)
    h = 2 + len(rows)
    initial = max(1, (2 * endpoint + 2).bit_length())
    bound = (
        initial
        + 2 * (3 ** (s - 1))
        - 1
        + (s + h) * (3 * period_l + 3)
        + max(0, ell - 1)
        + a
    )
    return a, b, m, rep, endpoint, w, ell, period_l, s, rows, h, initial, bound


def transport_predecessor(
    modulus: int,
    residue: int,
    carry: int,
    target_x: int,
    params: tuple[
        int,
        int,
        int,
        int,
        int,
        int,
        int,
        int,
        int,
        list[tuple[int, int]],
        int,
        int,
        int,
    ]
    | None = None,
    extra_dummy: int = 0,
    extra_final: int = 0,
) -> tuple[int, int, int]:
    """Construct positive n == A mod B reaching fertile x in j <= T_* shortcuts."""
    (
        a,
        _b,
        m,
        rep,
        u,
        w,
        ell,
        period_l,
        s,
        rows,
        h,
        initial,
        bound,
    ) = params or transport_plan(modulus, residue, carry)
    mod3 = 3**s
    j = initial
    while (pow(2, j, mod3) * target_x + carry) % mod3 != 0:
        j += 1
    z = target_x << j
    start = z % m
    inv3_m = pow(3, -1, m) if m > 1 else 0
    for _ in range(s + extra_dummy):
        start = ((2 * start - carry) * inv3_m) % m if m > 1 else 0
    target_mod_m = ((start - pow(3, h, m) * u) * pow(carry, -1, m)) % m if m > 1 else 0
    ds = digit_expansion(target_mod_m, m, rows)
    exps = [v.bit_length() - 1 for v in ds]
    f = exps[-1] % ell
    gaps = [1] * (s + extra_dummy) + [
        (old - new) % ell for old, new in zip([0, *exps], exps)
    ]
    gaps = [4 + (g - 4) % period_l for g in gaps]
    wanted = (u * pow(2, -f, mod3)) % mod3
    targets: list[int] = []
    for g in reversed(gaps):
        targets.append(wanted)
        wanted = ((3 * wanted + carry) * pow(2, -g, mod3)) % mod3
    if z % mod3 != wanted:
        raise RuntimeError('3-adic lookahead initialization mismatch')
    mod3_next = 3 * mod3
    for g, r_next in zip(gaps, reversed(targets)):
        e = next(
            g + i * period_l
            for i in range(3)
            if (
                pow(2, g + i * period_l, mod3_next) * (z % mod3_next)
                - carry
                - 3 * r_next
            )
            % mod3_next
            == 0
        )
        z = ((z << e) - carry) // 3
        j += e
    f += extra_final * period_l
    z <<= f
    j += f
    offset, rem = divmod(z - u, 3**w)
    if rem != 0 or offset < 0:
        raise RuntimeError('frozen 2^a-prefix lift failed')
    return (
        rep + (offset << a),
        j + a,
        bound + extra_dummy * (3 * period_l + 3) + extra_final * period_l,
    )


# ---------------------------------------------------------------------------
# Clause (a): Full-horizon ballot counting checks
# ---------------------------------------------------------------------------


def compute_w_table(m_max: int) -> list[int]:
    """Exact integer DP for W_m (OEIS A076227) through m_max."""
    dp: dict[int, int] = {0: 1}
    w_list = [1]
    pow2 = 1
    pow3 = [1]
    for _ in range(m_max + 2):
        pow3.append(pow3[-1] * 3)
    for _ in range(1, m_max + 1):
        pow2 <<= 1
        ndp: dict[int, int] = {}
        for k, cnt in dp.items():
            if pow3[k] >= pow2:
                ndp[k] = ndp.get(k, 0) + cnt
            if pow3[k + 1] >= pow2:
                ndp[k + 1] = ndp.get(k + 1, 0) + cnt
        dp = ndp
        w_list.append(sum(dp.values()))
    return w_list


def check_ballot_counting(chk: Checker, quick: bool) -> None:
    """Certify Clause (a) ballot constants, martingale, W_m DP, AP shells, mirrors."""
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    p = ln2 / ln3
    q_prob = flint.arb(1) - p
    alpha = -(p * p.log() + q_prob * q_prob.log()) / ln2
    eta_star = flint.arb(1) - alpha
    sigma2 = p * q_prob
    r_tilt = q_prob / p
    jump_lb = flint.arb(2) ** eta_star

    chk.check(
        'alpha = H_2(log_3 2) in (0.9499555271883306348, 0.9499555271883306349)',
        bool(flint.arb('0.9499555271883306348') < alpha)
        and bool(alpha < flint.arb('0.9499555271883306349')),
    )
    chk.check(
        'p, 1-p, r=(1-p)/p, 2^eta* in tight 256-bit arb intervals',
        bool(flint.arb('0.63092975357') < p < flint.arb('0.63092975358'))
        and bool(flint.arb('0.3690702464') < q_prob < flint.arb('0.3690702465'))
        and bool(flint.arb('0.5849625007') < r_tilt < flint.arb('0.5849625008'))
        and bool(flint.arb('1.0352968376') < jump_lb < flint.arb('1.0352968377')),
    )

    max_shift = flint.arb(1) / (flint.arb(6) * ln3)
    c_one_sided = flint.arb(1) + flint.arb(2) / sigma2
    chk.check(
        'carry shift 1/(6 ln 3) < 0.152 < 1 and stopping constant C_1 in (9.5889475841, 9.5889475842)',
        bool(max_shift < flint.arb('0.152'))
        and bool(flint.arb('9.5889475841') < c_one_sided < flint.arb('9.5889475842')),
    )

    # Exact Fraction finite-stopping martingale identities
    p_rat = Fraction(12, 19)
    q_rat = 1 - p_rat
    sig2_rat = p_rat * q_rat
    mart_ok = True
    for l_val, x_val in ((12, Fraction(0)), (12, Fraction(1)), (16, Fraction(3, 2))):
        a_rat = Fraction(math.isqrt(l_val))
        dist: dict[Fraction, Fraction] = {x_val: Fraction(1)}
        stopped: dict[Fraction, Fraction] = {}
        e_tau = Fraction(0)
        for _ in range(l_val):
            e_tau += sum(dist.values())
            ndist: dict[Fraction, Fraction] = {}
            for y_pos, prob in dist.items():
                for inc, iprob in ((1 - p_rat, p_rat), (-p_rat, q_rat)):
                    ny = y_pos + inc
                    np_val = prob * iprob
                    if ny < 0 or ny >= a_rat:
                        stopped[ny] = stopped.get(ny, Fraction(0)) + np_val
                    else:
                        ndist[ny] = ndist.get(ny, Fraction(0)) + np_val
            dist = ndist
        for y_pos, prob in dist.items():
            stopped[y_pos] = stopped.get(y_pos, Fraction(0)) + prob
        e_y_plus_1 = sum((y_pos + 1) * prob for y_pos, prob in stopped.items())
        e_f_tau = sum(
            (y_pos + 1) * (a_rat + 1 - y_pos) * prob for y_pos, prob in stopped.items()
        )
        f_x = (x_val + 1) * (a_rat + 1 - x_val)
        p_surv = sum(prob for y_pos, prob in stopped.items() if y_pos >= 0)
        rhs = (x_val + 1) / (a_rat + 1) + f_x / (l_val * sig2_rat)
        if not (
            e_y_plus_1 == x_val + 1
            and e_f_tau == f_x - sig2_rat * e_tau
            and min(stopped.keys()) >= -1
            and max(stopped.keys()) <= a_rat + 1
            and p_surv <= rhs
        ):
            mart_ok = False
    chk.check(
        'exact Fraction stopped-martingale identities (E[Y_tau+1]=x+1, E[f(Y_tau)]=f(x)-sigma^2 E[tau])',
        mart_ok,
    )

    # Explicit Robbins + Gibbs binomial mode constant and 3-block upper / Raney lower constants
    max_mode_scaled = flint.arb(0)
    for n in range(1, 301):
        k_star = int((n + 1) * float(p.mid()))
        best_n = flint.arb(0)
        for k in range(max(0, k_star - 1), min(n, k_star + 2)):
            val = flint.arb(math.comb(n, k)) * (p**k) * (q_prob ** (n - k))
            if val > best_n:
                best_n = val
        scaled = best_n * flint.arb(n).sqrt()
        if scaled > max_mode_scaled:
            max_mode_scaled = scaled
    pi_arb = flint.arb.pi()
    tail_mode_scaled = (flint.arb(1) / (flint.arb(12) * 301)).exp() / (
        flint.arb(2) * pi_arb * (p - flint.arb(1) / 301) * (q_prob - flint.arb(1) / 301)
    ).sqrt()
    c_mode = max(max_mode_scaled, tail_mode_scaled)

    geom_sum_w = (flint.arb(2) - r_tilt) / ((flint.arb(1) - r_tilt) ** 2)
    geom_sum_v = geom_sum_w / r_tilt
    block_factor = flint.arb(5) * flint.arb(3).sqrt()
    c_w_up = c_one_sided * c_one_sided * c_mode * block_factor * geom_sum_w
    c_v_up = (
        flint.arb(2) * c_one_sided * c_one_sided * c_mode * block_factor * geom_sum_v
    )

    min_rot_scaled = flint.arb(1000)
    for m in range(1, 501):
        k = ceil_pm(m)
        val = (
            (flint.arb(math.comb(m, k)) / flint.arb(m))
            * (flint.arb(m) ** flint.arb('1.5'))
            / (flint.arb(2) ** (alpha * m))
        )
        if val < min_rot_scaled:
            min_rot_scaled = val
    m0 = flint.arb(501)
    kl_cap = flint.arb(1) / (flint.arb(2) * m0 * p * (q_prob - flint.arb(1) / m0))
    stirl_err = flint.arb(1) / (flint.arb(12) * (p * m0)) + flint.arb(1) / (
        flint.arb(12) * (q_prob * m0 - 1)
    )
    c_w_tail_lo = (
        r_tilt
        * (-(stirl_err + kl_cap)).exp()
        / (flint.arb(2) * pi_arb * flint.arb('0.25')).sqrt()
    )
    c_w_lo = min(min_rot_scaled, c_w_tail_lo)

    chk.check(
        'certified universal ballot constants: c_W^lo > 0.37895 (tail > 0.46439), C_W^up < 5448.31, C_V^up < 18627.87',
        bool(flint.arb('0.832904616') < c_mode < flint.arb('0.832904617'))
        and bool(c_w_lo > flint.arb('0.37895'))
        and bool(c_w_tail_lo > flint.arb('0.46439'))
        and bool(c_w_up < flint.arb('5448.31'))
        and bool(c_v_up < flint.arb('18627.87')),
    )

    # Exact integer W_m DP and V_m = W_m proof at m in {16, 24, 32, 48}
    m_max = 300 if quick else 1500
    w_table = compute_w_table(m_max)
    table1_w = {
        6: 8,
        8: 19,
        10: 64,
        12: 226,
        14: 734,
        16: 2114,
        18: 7495,
        20: 27328,
        22: 93222,
        24: 286581,
        26: 1037374,
        32: 41347483,
        48: 995657382851,
    }
    chk.check(
        'exact W_m DP matches all 13 benchmark values through m = 48 (995,657,382,851)',
        all(w_table[m] == exp for m, exp in table1_w.items()),
    )

    vw_ok = True
    for m_cert in (16, 24, 32, 48):
        if (
            ceil_pm(m_cert + 1) != ceil_pm(m_cert)
            or w_table[m_cert + 1] != 2 * w_table[m_cert]
        ):
            vw_ok = False
        for i in range(1, m_cert + 1):
            k_fail = ceil_pm(i) - 1
            if k_fail >= 0:
                gap = (1 << i) - (3**k_fail)
                b_max = (1 << (i - k_fail)) * ((3**k_fail) - (1 << k_fail))
                if b_max >= gap * (1 << m_cert):
                    vw_ok = False
    chk.check(
        'exact proof V_m = W_m at m in {16, 24, 32, 48} (W_(m+1) = 2 W_m and zero carry escape)',
        vw_ok,
    )

    # Verify two-sided universal bounds and exact doubling jumps W_(m+1) = 2 W_m
    bounds_ok = True
    double_jumps = 0
    for m in range(3, m_max + 1):
        scale = (flint.arb(2) ** (alpha * m)) / (flint.arb(m) ** flint.arb('1.5'))
        w_arb = flint.arb(w_table[m])
        rot_lb = flint.arb(math.comb(m, ceil_pm(m))) / flint.arb(m)
        if not (
            w_arb >= rot_lb
            and w_arb >= flint.arb('0.37895') * scale
            and w_arb <= flint.arb('5448.31') * scale
        ):
            bounds_ok = False
        if m < m_max and ceil_pm(m + 1) == ceil_pm(m):
            if w_table[m + 1] == 2 * w_table[m]:
                double_jumps += 1
            else:
                bounds_ok = False
    chk.check(
        f'W_m satisfies universal bounds and exact W_(m+1)=2 W_m doubling jumps on 3..{m_max}',
        bounds_ok and double_jumps >= (100 if quick else 550),
    )

    # Direct live-integer census of (V_m, Q_m, R_m)
    expected_shells = {
        6: (8, 1, 0),
        8: (19, 1, 2),
        10: (64, 3, 2),
        12: (182, 9, 7),
        14: (652, 40, 38),
        16: (2114, 131, 125),
    }
    if not quick:
        expected_shells[18] = (7495, 466, 379)
        expected_shells[20] = (23296, 1419, 1372)
    census_ok = True
    for m, (exp_v, exp_q, exp_r) in expected_shells.items():
        lo, hi = 1 << m, 1 << (m + 1)
        vm = qm = 0
        for n in range(lo, hi):
            if is_live_t1(n):
                vm += 1
                if n % 48 == 7:
                    qm += 1
        t_min = max(0, (lo - 154 + 143) // 144)
        t_max = (hi - 1 - 154) // 144
        rm = sum(
            1
            for t in range(t_min, t_max + 1)
            if lo <= 154 + 144 * t < hi and is_live_t1(615 + 576 * t)
        )
        scale_m = (flint.arb(2) ** (alpha * m)) / (flint.arb(m) ** flint.arb('1.5'))
        lb_vm = math.comb(m - 2, ceil_pm(m - 2)) // (m - 2)
        if not (
            vm == exp_v
            and qm == exp_q
            and rm == exp_r
            and vm >= lb_vm
            and flint.arb(vm) <= flint.arb('18627.87') * scale_m
        ):
            census_ok = False
    chk.check(
        f'exact live-shell census (V_m, Q_m, R_m) and C_V^up bound through m = {16 if quick else 20}',
        census_ok,
    )

    # Constructive Raney + CRT AP lower bound and prescribed dyadic shells
    def build_good_words(m_len: int) -> list[list[int]]:
        k = ceil_pm(m_len)
        good_set: set[tuple[int, ...]] = set()

        def s_less(ka: int, a_idx: int, kb: int, b_idx: int) -> bool:
            lhs_3 = (3 ** max(0, ka - kb)) * (1 << max(0, b_idx - a_idx))
            rhs_3 = (3 ** max(0, kb - ka)) * (1 << max(0, a_idx - b_idx))
            return lhs_3 < rhs_3

        for ones in combinations(range(m_len), k):
            w_bits = [0] * m_len
            for idx in ones:
                w_bits[idx] = 1
            best_j = best_k = cur_k = 0
            for j in range(1, m_len):
                cur_k += w_bits[j - 1]
                if s_less(cur_k, j, best_k, best_j):
                    best_j = j
                    best_k = cur_k
            rot = tuple(w_bits[best_j:] + w_bits[:best_j])
            good_set.add(rot)
        return [list(t) for t in sorted(good_set)]

    good_9 = build_good_words(9)
    good_8 = build_good_words(8)
    ap_ok = True
    for q_mod, n_res in ((48, 7), (5, 3), (6, 1), (12, 11), (576, 39)):
        h_pow = (q_mod & -q_mod).bit_length() - 1
        v_odd = q_mod >> h_pow
        x = n_res
        forced: list[int] = []
        d_i = 0
        for i in range(1, h_pow + 1):
            bit = x & 1
            forced.append(bit)
            d_i += bit
            if 3**d_i < (1 << i):
                ap_ok = False
            x = step_d(x, 1)
        # Main [v*2^H, 2*v*2^H) construction
        c_buf = (2 * v_odd - 1).bit_length()
        r_buf = 0
        while 3**r_buf < (1 << (r_buf + c_buf)):
            r_buf += 1
        h_tot = h_pow + 9 + r_buf
        period = v_odd * (1 << h_tot)
        built: set[int] = set()
        for gw in good_9:
            r2 = parity_word_to_residue(forced + gw + [1] * r_buf)
            n_val = crt_pair(r2, 1 << h_tot, n_res % v_odd, v_odd) + period
            if not (
                period <= n_val < 2 * period
                and n_val % q_mod == n_res % q_mod
                and is_live_t1(n_val)
            ):
                ap_ok = False
            built.add(n_val)
        if len(built) != len(good_9) or len(built) < math.comb(9, ceil_pm(9)) // 9:
            ap_ok = False
        # Prescribed dyadic shell [2^s, 2^(s+1))
        d_sh = (v_odd - 1).bit_length()
        b_sh = d_sh + 1
        d_len = h_pow + 8 + 2 * b_sh
        s_sh = d_len + d_sh
        shell_lo, shell_hi = 1 << s_sh, 1 << (s_sh + 1)
        period_sh = v_odd * (1 << d_len)
        if period_sh > shell_lo:
            ap_ok = False
        sh_built: set[int] = set()
        for gw in good_8:
            r2 = parity_word_to_residue(forced + gw + [1] * (2 * b_sh))
            n_mod = crt_pair(r2, 1 << d_len, n_res % v_odd, v_odd)
            k_step = (shell_lo - n_mod + period_sh - 1) // period_sh
            n_val = n_mod + k_step * period_sh
            if not (
                shell_lo <= n_val < shell_hi
                and n_val % q_mod == n_res % q_mod
                and is_live_t1(n_val)
            ):
                ap_ok = False
            sh_built.add(n_val)
        if len(sh_built) != len(good_8):
            ap_ok = False
    chk.check(
        'constructive Raney + CRT AP live starts and prescribed dyadic shells across 5 cofinal APs',
        ap_ok,
    )

    # Contracting AP exact caps
    contract_ok = True
    scan_span = 20000 if quick else 100000
    for q_mod, n_res in (
        (2, 0),
        (4, 1),
        (8, 5),
        (16, 13),
        (32, 11),
        (32, 19),
        (128, 59),
    ):
        h_pow = (q_mod & -q_mod).bit_length() - 1
        d_i = b_i = 0
        x = n_res
        cap = None
        for i in range(1, h_pow + 1):
            if x & 1:
                b_i = 3 * b_i + (1 << (i - 1))
                d_i += 1
            x = step_d(x, 1)
            if 3**d_i < (1 << i):
                cap = max((1 << (i - 1)) - 1, b_i // ((1 << i) - 3**d_i))
                break
        if cap is None:
            contract_ok = False
            continue
        first_above = cap + 1
        n_start = first_above + ((n_res - first_above) % q_mod)
        for n in range(n_start, cap + scan_span + 1, q_mod):
            if is_live_t1(n):
                contract_ok = False
                break
    chk.check(
        f'contracting AP dichotomy caps verified (0 live starts above cap over span {scan_span}) on 7 APs',
        contract_ok,
    )

    # Cumulative AP counts A_(q, N)(X) at X = 2^18 (2^16 in --quick)
    x_cum = 1 << (16 if quick else 18)
    cum_counts = {(1, 0): 0, (48, 7): 0, (5, 3): 0, (6, 1): 0}
    for n in range(1, x_cum + 1):
        if is_live_t1(n):
            cum_counts[(1, 0)] += 1
            if n % 48 == 7:
                cum_counts[(48, 7)] += 1
            if n % 5 == 3:
                cum_counts[(5, 3)] += 1
            if n % 6 == 1:
                cum_counts[(6, 1)] += 1
    chk.check(
        f'cumulative cofinal AP counts A_(q, N)(2^{16 if quick else 18}) positive and strictly ordered',
        all(v > 0 for v in cum_counts.values())
        and cum_counts[(48, 7)] < cum_counts[(5, 3)] < cum_counts[(1, 0)]
        and cum_counts[(6, 1)] < cum_counts[(1, 0)],
    )

    # Mirror relaxed-ballot shell check on d in {1, -1, 5}
    mirror_ballot_ok = True
    max_k = 11 if quick else 13
    for d_carry in (1, -1, 5):
        for k in range(3, max_k + 1):
            x_lo = 1 << k
            lowers: Counter[int] = Counter()
            for n in range(x_lo, 2 * x_lo):
                z = n
                ones = 0
                live = True
                for i in range(1, k + 2):
                    ones += z & 1
                    z = step_d(z, d_carry)
                    if z < n:
                        live = False
                        break
                    if i <= k and 3 ** (ones + 1) < (1 << i):
                        mirror_ballot_ok = False
                if live:
                    lowers[n % 7] += 1
            if k >= 8 and len(lowers) != 7:
                mirror_ballot_ok = False
    chk.check(
        f'full-horizon mirror relaxed-ballot barrier 3^(k_i+1) >= 2^i and mod-7 shell coverage (k <= {max_k})',
        mirror_ballot_ok,
    )


# ---------------------------------------------------------------------------
# Clause (b): Quantitative all-moduli ternary & quinary transport checks
# ---------------------------------------------------------------------------


def bfs_small_target(modulus: int, carry: int) -> int:
    """Independent BFS upper bound on small targets {1, 2, 7}."""
    worst = 0
    for root in (1, 2, 7):
        found: set[int] = set()
        layer = {root}
        for j in range(32):
            found.update(n % modulus for n in layer)
            if len(found) == modulus:
                worst = max(worst, j)
                break
            nxt = {n * 2 for n in layer}
            nxt.update(
                (2 * n - carry) // 3
                for n in layer
                if (2 * n - carry) % 3 == 0 and 2 * n > carry
            )
            layer = nxt
        else:
            return -1
    return worst


def check_ternary_transport(chk: Checker, quick: bool) -> None:
    """Verify digit basis, exhaustive lifts, 19-modulus replay, even final step, annular pads."""
    basis_ok = all(n in BASE_DIGITS for n in range(12, 95) if n % 3 != 0) and all(
        any((n - a) % 3 == 0 and (n - a) % 9 != 0 for a in DIGITS)
        for n in (1, 2, 4, 5, 7, 8)
    )
    chk.check(
        'base-3 digit basis D = {1,2,4,8,16,32} covers all 55 ternary units in [12, 94] and mod-9 lift',
        basis_ok,
    )

    # Exhaustive modular pairs & physical 3-adic lifts
    exh_moduli = (5, 7, 11, 13) if quick else (5, 7, 11, 13, 25, 35, 77)
    exh_ok = True
    for modulus in exh_moduli:
        for d_carry in (1, -1, 5):
            if math.gcd(modulus, d_carry) != 1:
                continue
            _, _, m, _, _, _, ell, period_l, s, rows, h, _, _ = transport_plan(
                modulus, 1, d_carry
            )
            powers = [digit_expansion(t, m, rows) for t in range(m)]
            inv3_m = pow(3, -1, m)
            invd_m = pow(d_carry, -1, m)
            p3h = pow(3, h, m)
            for v in range(m):
                for u in range(m):
                    ds = powers[((v - p3h * u) * invd_m) % m]
                    ex = [x.bit_length() - 1 for x in ds]
                    z = v
                    for old, new in zip([0, *ex], ex):
                        z = (((z << ((old - new) % ell)) - d_carry) * inv3_m) % m
                    if (z << (ex[-1] % ell)) % m != u:
                        exh_ok = False
            mod3 = 3**s
            mod3_next = 3 * mod3
            for z in range(mod3_next):
                if z % 3 == 0:
                    continue
                for g in range(4, period_l + 4):
                    w_val = (pow(2, g, mod3_next) * z - d_carry) % mod3_next
                    if w_val % 3 != 0:
                        continue
                    have = {
                        (
                            (pow(2, g + i * period_l, mod3_next) * z - d_carry)
                            % mod3_next
                        )
                        // 3
                        for i in range(3)
                    }
                    want = {r for r in range(mod3) if (3 * r - w_val) % mod3 == 0}
                    if have != want or len(want) != 3:
                        exh_ok = False
    chk.check(
        f'exhaustive modular pairs and 3-adic physical lift transitions across {exh_moduli}',
        exh_ok,
    )

    # Full replay across 19 moduli checking: n==A mod B, j<=T_*, boxed heights, AND even final step (prev == 2*x)
    replay_moduli = (
        (1, 2, 3, 5, 7, 10, 11, 13, 18, 25, 36)
        if quick
        else (1, 2, 3, 5, 7, 8, 9, 10, 11, 13, 18, 25, 27, 35, 36, 77, 90, 108, 308)
    )
    expected_table = {
        5: (68, 53, 8),
        7: (117, 96, 11),
        11: (147, 124, 12),
        13: (216, 191, 10),
        25: (278, 248, 16),
        35: (218, 193, 14),
        77: (600, 553, 18),
    }
    replay_ok = True
    even_final_ok = True
    table_ok = True
    total_paths = 0
    for modulus in replay_moduli:
        max_clock = max_bound = bfs_max = 0
        for d_carry in (1, -1, 5):
            if math.gcd(modulus, d_carry) != 1:
                continue
            if modulus in expected_table:
                b_val = bfs_small_target(modulus, d_carry)
                if b_val < 0:
                    replay_ok = False
                bfs_max = max(bfs_max, b_val)
            for res_a in range(modulus):
                par = transport_plan(modulus, res_a, d_carry)
                for x in (1, 2, 4, 5, 7, 11, 25, 101):
                    n, t_steps, lim = transport_predecessor(
                        modulus, res_a, d_carry, x, par
                    )
                    cap = x << lim
                    if not (
                        0 < n <= cap and 1 <= t_steps <= lim and n % modulus == res_a
                    ):
                        replay_ok = False
                    y = n
                    prev = -1
                    for _ in range(t_steps):
                        prev = y
                        y = step_d(y, d_carry)
                        if not (0 < y <= cap):
                            replay_ok = False
                    if y != x:
                        replay_ok = False
                    if prev != 2 * x:
                        even_final_ok = False
                    total_paths += 1
                    max_clock = max(max_clock, t_steps)
                    max_bound = max(max_bound, lim)
        if (
            modulus in expected_table
            and (max_bound, max_clock, bfs_max) != expected_table[modulus]
        ):
            table_ok = False
    chk.check(
        f'ternary physical transport replay across {len(replay_moduli)} moduli ({total_paths} paths): bounds, boxed heights, exact table',
        replay_ok and table_ok,
    )
    chk.check(
        f'even final forward step (prev == 2 * x) verified on all {total_paths} ternary transport paths',
        even_final_ok,
    )

    # Mirror obstruction (5 | T_5(n) <=> 5 | n) and cycles
    mirror_ok = all((step_d(n, 5) % 5 == 0) == (n % 5 == 0) for n in range(1, 1000))
    for root, d_carry, cyc in ((5, -1, (5, 7, 10)), (5, 5, (5, 10))):
        if tuple(step_d(z, d_carry) for z in cyc) != (*cyc[1:], root):
            mirror_ok = False
    chk.check(
        '3x+5 mod-5 invariance obstruction (1..999) and mirror cycles (5,7,10) / (5,10)',
        mirror_ok,
    )

    # Annular padding: odd modulus B=7 AND even/mixed moduli (a >= 1, w >= 1) + 18 half-bands
    ann_ok = True
    for d_carry in (1, -1, 5):
        par = transport_plan(7, 5, d_carry)
        period_l = par[7]
        p_mult = period_l * 6
        _a0, j0, _ = transport_predecessor(7, 5, d_carry, 101, par)
        for extra in (0, p_mult, 2 * p_mult):
            a_val, j_val, _ = transport_predecessor(7, 5, d_carry, 101, par, extra)
            if (j_val - j0) % period_l != 0:
                ann_ok = False
            for t in (0, 1, 2):
                u_val, v_steps, _ = transport_predecessor(
                    7, 5, d_carry, 101, par, extra, t
                )
                if (
                    u_val != a_val * (1 << (period_l * t))
                    or v_steps != j_val + period_l * t
                ):
                    ann_ok = False
                cur = u_val
                for _ in range(v_steps):
                    cur = step_d(cur, d_carry)
                if cur != 101:
                    ann_ok = False

    # Verify even/mixed moduli (a >= 1, w >= 1) annular padding
    even_ann_moduli = (6, 10, 12, 14) if quick else (6, 10, 12, 14, 18, 20, 24, 28, 30)
    even_ann_paths = 0
    for modulus in even_ann_moduli:
        for d_carry in (1, -1, 5):
            if math.gcd(modulus, d_carry) != 1:
                continue
            for res_a in sorted({0, 1, 2, 3, modulus - 1}):
                par = transport_plan(modulus, res_a, d_carry)
                (
                    a_pow,
                    _b_pow,
                    m_odd,
                    rep,
                    u_end,
                    w_odd,
                    _ell,
                    period_l,
                    _s,
                    _rows,
                    _h,
                    _init,
                    _bd,
                ) = par
                if a_pow < 1:
                    ann_ok = False
                # Compute order of 2/3 mod m_odd
                if m_odd == 1:
                    ord_23 = 1
                else:
                    ratio = (2 * pow(3, -1, m_odd)) % m_odd
                    ord_23, cur_r = 1, ratio
                    while cur_r != 1:
                        cur_r = (cur_r * ratio) % m_odd
                        ord_23 += 1
                p_mult = period_l * ord_23
                for x in (5, 101):
                    _n0, j0, _ = transport_predecessor(modulus, res_a, d_carry, x, par)
                    for extra in (0, p_mult):
                        a_base, j_base, _ = transport_predecessor(
                            modulus, res_a, d_carry, x, par, extra
                        )
                        if (j_base - j0) % period_l != 0:
                            ann_ok = False
                        # Verify exact affine doubling relation for even modulus with w >= 0:
                        # n_new - rep == 2^a (2^(vL) z_old - u) / 3^w
                        z_old = u_end + ((a_base - rep) >> a_pow) * (3**w_odd)
                        for v_pad in (1, 2):
                            n_pad, j_pad, _ = transport_predecessor(
                                modulus, res_a, d_carry, x, par, extra, v_pad
                            )
                            expected_n = rep + (
                                (((z_old << (v_pad * period_l)) - u_end) // (3**w_odd))
                                << a_pow
                            )
                            if (
                                n_pad != expected_n
                                or n_pad % modulus != res_a
                                or j_pad != j_base + v_pad * period_l
                            ):
                                ann_ok = False
                            cur = n_pad
                            prev = -1
                            for _ in range(j_pad):
                                prev = cur
                                cur = step_d(cur, d_carry)
                            if cur != x or prev != 2 * x:
                                ann_ok = False
                            even_ann_paths += 1

    # 18 prescribed physical half-bands at B=6, A=1 across d in {1, -1, 5}
    for d_carry in (1, -1, 5):
        par = transport_plan(6, 1, d_carry)
        period_l = par[7]
        x_big = (1 << 257) + 3
        for b_shift in range(6):
            x_lim = x_big << (5000 + b_shift)
            found = False
            for t in range(30):
                z_val, _j, _ = transport_predecessor(
                    6, 1, d_carry, x_big, par, period_l * t
                )
                v_pad = max(0, ((x_lim // z_val).bit_length() - 1) // period_l)
                y_val, steps, _ = transport_predecessor(
                    6, 1, d_carry, x_big, par, period_l * t, v_pad
                )
                if x_lim // 2 < y_val <= x_lim and y_val % 6 == 1:
                    cur = y_val
                    for _ in range(steps):
                        cur = step_d(cur, d_carry)
                    if cur == x_big:
                        found = True
                        break
            if not found:
                ann_ok = False

    chk.check(
        f'annular padding (odd B=7, {even_ann_paths} even-mod a>=1 paths across {len(even_ann_moduli)} moduli, 18 half-bands)',
        ann_ok,
    )


def check_quinary_transport(chk: Checker, quick: bool) -> None:
    """Verify Clause (b3) independent all-moduli 5x+1 transport, exact T_*^(5), even final step."""
    moduli = (
        (1, 5, 7, 9, 15, 25, 30)
        if quick
        else (1, 5, 7, 9, 11, 13, 15, 25, 30, 35, 77, 100)
    )
    ok = True
    clock_ok = True
    even_ok = True
    paths = 0
    for modulus in moduli:
        a, odd = split_p(modulus, 2)
        b, m = split_p(odd, 5)
        for res_a in range(modulus):
            rep = 1 + (res_a - 1) % modulus
            u, w = rep, 0
            for _ in range(a):
                w += u & 1
                u = step_q5(u)
            period_l = math.lcm(ord2(m), 4 * (5 ** max(0, b + w - 1)))
            s = 1 + split_p(period_l, 5)[0]
            mod5 = 5**s
            init_i = max(1, (2 * u + 2).bit_length())
            t_bound = (
                init_i
                + 4 * (5 ** (s - 1))
                - 1
                + (s + m - 1) * (5 * period_l + 3)
                + (m - 1)
                + a
            )
            inv5_m = pow(5, -1, m) if m > 1 else 0
            for x in (1, 2, 3, 7, 11):
                j = init_i
                while (3 * x * pow(2, j, mod5) + 1) % mod5 != 0:
                    j += 1
                z = x << j
                v = z % m
                for _ in range(s):
                    v = ((2 * v - 1) * inv5_m) % m if m > 1 else 0
                bfs_paths: dict[int, tuple[int, ...]] = {v: ()}
                work = deque([v])
                u_mod_m = u % m
                while u_mod_m not in bfs_paths:
                    y_st = work.popleft()
                    for bit, q_st in enumerate(
                        ((2 * y_st) % m, ((2 * y_st - 1) * inv5_m) % m)
                    ):
                        if q_st not in bfs_paths:
                            bfs_paths[q_st] = bfs_paths[y_st] + (bit,)
                            work.append(q_st)
                gaps = [1] * s
                f = 0
                for bit in bfs_paths[u_mod_m]:
                    f += 1
                    if bit:
                        gaps.append(f)
                        f = 0
                wanted = (u * pow(2, -f, mod5)) % mod5
                gaps = [4 + (g - 4) % period_l for g in gaps]
                targets: list[int] = []
                for g in reversed(gaps):
                    targets.append(wanted)
                    wanted = ((5 * wanted + 1) * pow(2, -g, mod5)) % mod5
                mod5_next = 5 * mod5
                for g, y_t in zip(gaps, reversed(targets)):
                    e = next(
                        g + i * period_l
                        for i in range(5)
                        if (
                            pow(2, g + i * period_l, mod5_next) * (z % mod5_next)
                            - 1
                            - 5 * y_t
                        )
                        % mod5_next
                        == 0
                    )
                    z = ((z << e) - 1) // 5
                    j += e
                z <<= f
                j += f + a
                n = rep + (((z - u) // (5**w)) << a)
                if j > t_bound:
                    clock_ok = False
                cap = x << t_bound
                if not (n % modulus == res_a and 0 < n <= cap):
                    ok = False
                cur = n
                prev = -1
                for _ in range(j):
                    prev = cur
                    cur = step_q5(cur)
                    if not (0 < cur <= cap):
                        ok = False
                if cur != x:
                    ok = False
                if prev != 2 * x:
                    even_ok = False
                paths += 1
    chk.check(
        f'quinary 5x+1 all-moduli transport across {len(moduli)} moduli ({paths} paths, incl. 3|B & 5|B)',
        ok,
    )
    chk.check(
        f'quinary claimed clock bound T_*^(5) and even final step (prev == 2 * x) on all {paths} paths',
        clock_ok and even_ok,
    )


def main() -> int:
    """Run all L13769 evidence checks."""
    parser = evidence_parser(
        'Verify L13769 full-horizon ballot counting and quantitative all-moduli physical transport.'
    )
    args = parser.parse_args()

    chk = Checker()
    check_ballot_counting(chk, quick=args.quick)
    check_ternary_transport(chk, quick=args.quick)
    check_quinary_transport(chk, quick=args.quick)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
