"""Evidence for L13609: Base-3 dual submultiplicative moments and b=12 separation."""

from __future__ import annotations

import math
from fractions import Fraction
from itertools import combinations, product

import flint
import numpy as np

from tools import Checker, evidence_parser

flint.ctx.prec = 256


def ceil_frac(val: Fraction) -> int:
    """Return exact integer ceiling of a Fraction."""
    return -((-val.numerator) // val.denominator)


def x_b_residue(gaps: tuple[int, ...], mod: int) -> int:
    """Compute X_b(g_1, ..., g_b) = sum 3^(j-1) 2^(-(g_1 + ... + g_j)) mod 3^b."""
    inv2 = (mod + 1) // 2
    s_sum = 0
    acc = 0
    pow3 = 1
    for gj in gaps:
        s_sum += gj
        acc = (acc + pow3 * pow(inv2, s_sum, mod)) % mod
        pow3 *= 3
    return acc


def b_k_direct(g_arr: np.ndarray, k_ord: int) -> float:
    """Compute B_k[G] directly by cyclic autocorrelation."""
    n = len(g_arr)
    corr = np.zeros(n, dtype=np.float64)
    for d in range(n):
        corr[d] = float(np.sum(g_arr * np.roll(g_arr, -d)))
    return float(np.sum(corr**k_ord))


def b_k_fft(g_arr: np.ndarray, k_ord: int) -> float:
    """Compute B_k[G] via real FFT autocorrelation."""
    fg = np.fft.rfft(g_arr)
    corr = np.maximum(np.fft.irfft(np.abs(fg) ** 2, n=len(g_arr)), 0.0)
    return float(np.sum(corr**k_ord))


def exact_g_geometric(a_len: int, y_val: float) -> np.ndarray:
    """Compute G_(a,y) on Z/3^a Z via the exact 3-adic recurrence."""
    g_arr = np.zeros(3, dtype=np.float64)
    g_arr[1] = (y_val * y_val) / (1.0 - y_val * y_val)
    g_arr[2] = y_val / (1.0 - y_val * y_val)
    for j in range(2, a_len + 1):
        mod = 3**j
        period = 2 * (3 ** (j - 1))
        inv2 = (mod + 1) // 2
        pow_inv2 = np.empty(period, dtype=np.int64)
        cur = 1
        for exp in range(period):
            pow_inv2[exp] = cur
            cur = (cur * inv2) % mod
        dlog = np.full(mod, -1, dtype=np.int64)
        dlog[pow_inv2] = np.arange(period, dtype=np.int64)
        a_vec = np.zeros(period, dtype=np.float64)
        r_vals = (3 * np.arange(3 ** (j - 1), dtype=np.int64) + 1) % mod
        a_vec[dlog[r_vals]] = g_arr
        y_per = (
            math.exp(period * math.log(y_val))
            if period * math.log(y_val) > -700
            else 0.0
        )
        k_vec = np.zeros(period, dtype=np.float64)
        k_vec[0] = y_per / (1.0 - y_per)
        exps = np.arange(1, period, dtype=np.float64)
        log_vals = exps * math.log(y_val)
        mask = log_vals > -700
        k_vec[1:][mask] = np.exp(log_vals[mask]) / (1.0 - y_per)
        conv = np.fft.irfft(np.fft.rfft(a_vec) * np.fft.rfft(k_vec), n=period)
        g_new = np.zeros(mod, dtype=np.float64)
        g_new[pow_inv2] = np.maximum(conv, 0.0)
        g_arr = g_new
    return g_arr


def check_submult_and_pair_moments(chk: Checker, quick: bool) -> None:
    """Check Clauses (a) and (b): general-weight submultiplicativity, B_(k,1), pair-moment bounds."""
    rng = np.random.default_rng(314159)
    pairs = (
        [(1, 1, 5), (2, 1, 4), (1, 2, 4)]
        if quick
        else [(1, 1, 5), (2, 1, 4), (1, 2, 4), (2, 2, 3)]
    )
    submult_ok = True
    for t_len, b_len, g_max in pairs:
        w1 = {
            g: float(rng.uniform(0.1, 2.5))
            for g in product(range(1, g_max + 1), repeat=t_len)
        }
        w2 = {
            h: float(rng.uniform(0.1, 2.5))
            for h in product(range(1, g_max + 1), repeat=b_len)
        }
        g_t = np.zeros(3**t_len, dtype=np.float64)
        for g, wg in w1.items():
            g_t[x_b_residue(g, 3**t_len)] += wg
        g_b = np.zeros(3**b_len, dtype=np.float64)
        for h, wh in w2.items():
            g_b[x_b_residue(h, 3**b_len)] += wh
        g_tb = np.zeros(3 ** (t_len + b_len), dtype=np.float64)
        for g, wg in w1.items():
            for h, wh in w2.items():
                g_tb[x_b_residue(g + h, 3 ** (t_len + b_len))] += wg * wh
        for k_ord in (1, 2, 3, 4):
            lhs = b_k_direct(g_tb, k_ord)
            rhs = b_k_direct(g_t, k_ord) * b_k_direct(g_b, k_ord)
            if k_ord == 1:
                if abs(lhs - rhs) > 1e-11 * rhs:
                    submult_ok = False
            elif lhs > rhs * (1.0 + 1e-12):
                submult_ok = False
    chk.check(
        'Clause (a) general non-exponential weight Base-3 submultiplicativity',
        submult_ok,
    )

    b1_ok = True
    for y_val in (0.2, 1.0 / 3.0, 0.5, 0.7):
        g1 = np.array(
            [
                0.0,
                (y_val * y_val) / (1.0 - y_val * y_val),
                y_val / (1.0 - y_val * y_val),
            ]
        )
        for k_ord in (1, 2, 3, 4, 6):
            direct = b_k_direct(g1, k_ord)
            closed = ((y_val * y_val) / ((1.0 - y_val * y_val) ** 2)) ** k_ord * (
                ((1.0 + y_val * y_val) ** k_ord) + 2.0 * (y_val**k_ord)
            )
            if abs(direct - closed) > 1e-13 * max(1.0, closed):
                b1_ok = False
    chk.check('Clause (a) closed-form B_(k,1)(y)', b1_ok)

    u_list = (4, 6) if quick else (4, 6, 8)
    pair_ok = True
    for u_len in u_list:
        for a_cnt in range(u_len + 1):
            word_ones = list(combinations(range(u_len), a_cnt))
            cs = [
                sum(
                    (1 << i_r) * (3 ** (a_cnt - 1 - idx))
                    for idx, i_r in enumerate(ones)
                )
                for ones in word_ones
            ]
            if a_cnt >= 1:
                mod = 3**a_cnt
                inv2u = pow((mod + 1) // 2, u_len, mod)
                for ones, cval in zip(word_ones, cs, strict=True):
                    rev = list(reversed(ones))
                    gaps = tuple(
                        [u_len - rev[0]]
                        + [rev[j - 1] - rev[j] for j in range(1, a_cnt)]
                    )
                    if (
                        sum(gaps) != u_len - ones[0]
                        or any(g < 1 for g in gaps)
                        or (cval * inv2u) % mod != x_b_residue(gaps, mod)
                    ):
                        pair_ok = False
            counts: dict[int, int] = {}
            for c1 in cs:
                for c2 in cs:
                    diff = c1 - c2
                    counts[diff] = counts.get(diff, 0) + 1
            for y_val in (0.3, 0.5):
                b1_map = {
                    k_ord: ((y_val * y_val) / ((1.0 - y_val * y_val) ** 2)) ** k_ord
                    * (((1.0 + y_val * y_val) ** k_ord) + 2.0 * (y_val**k_ord))
                    for k_ord in (1, 2, 3)
                }
                g3 = exact_g_geometric(3, y_val)
                b3_map = {k_ord: b_k_fft(g3, k_ord) for k_ord in (1, 2, 3)}
                ga = exact_g_geometric(a_cnt, y_val) if a_cnt >= 1 else None
                for k_ord in (1, 2, 3):
                    norm_c_k = sum(v**k_ord for v in counts.values())
                    if ga is not None and norm_c_k > (
                        y_val ** (-2 * k_ord * u_len)
                    ) * b_k_fft(ga, k_ord) * (1.0 + 1e-10):
                        pair_ok = False
                    c_k3 = (b1_map[k_ord] / (b3_map[k_ord] ** (1.0 / 3.0))) ** (
                        (3 - 1) / (2.0 * k_ord)
                    )
                    f_k3 = math.log2(b3_map[k_ord]) / (2.0 * k_ord * 3)
                    p_den = a_cnt / u_len
                    rhs = c_k3 * (2.0 ** (u_len * (p_den * f_k3 - math.log2(y_val))))
                    if (
                        c_k3 < 1.0 - 1e-12
                        or f_k3 < math.log2(y_val) - 1e-12
                        or (norm_c_k ** (1.0 / (2.0 * k_ord))) > rhs * (1.0 + 1e-10)
                    ):
                        pair_ok = False
    chk.check(
        f'Clause (b) exhaustive gap-encoding and pair-moment bounds (u in {u_list})',
        pair_ok,
    )


def check_shells_and_3lift(chk: Checker, quick: bool) -> None:
    """Check Clause (d): 3-adic shell telescoping and exact 3-lift transfer identity."""
    a_max = 5 if quick else 7
    lift_max = 5 if quick else 6
    shell_ok = True
    for y_val in (1.0 / 3.0, 0.4):
        prev_phi: np.ndarray | None = None
        u_list: list[float] = []
        for a_len in range(1, a_max + 1):
            mod = 3**a_len
            ga = exact_g_geometric(a_len, y_val)
            p_a = ga * (((1.0 - y_val) / y_val) ** a_len)
            if abs(float(np.sum(p_a)) - 1.0) >= 1e-12:
                shell_ok = False
            phi = np.fft.ifft(p_a) * mod
            t_from_b = (
                (3**a_len) * (((1.0 - y_val) / y_val) ** (4 * a_len)) * b_k_fft(ga, 2)
            )
            t_from_phi = float(np.sum(np.abs(phi) ** 4))
            if abs(t_from_b - t_from_phi) > 1e-10 * t_from_b:
                shell_ok = False
            if (
                prev_phi is not None
                and float(np.max(np.abs(phi[::3] - prev_phi))) >= 1e-11
            ):
                shell_ok = False
            mask_coprime = (np.arange(mod) % 3) != 0
            u_a = float(np.sum(np.abs(phi[mask_coprime]) ** 4))
            u_list.append(u_a)
            if abs(t_from_phi - (1.0 + sum(u_list))) >= 1e-10:
                shell_ok = False
            if prev_phi is not None and a_len <= lift_max:
                prev_mod = 3 ** (a_len - 1)
                inv2 = (mod + 1) // 2
                m_trunc = 80
                pows_inv2 = [pow(inv2, g, mod) for g in range(1, m_trunc + 1)]
                weights = [
                    (1.0 - y_val) * (y_val ** (g - 1)) for g in range(1, m_trunc + 1)
                ]
                omega = np.exp(2j * math.pi / 3.0)
                u_lift = 0.0
                for eta in range(1, prev_mod):
                    if eta % 3 == 0:
                        continue
                    a_c = 0j
                    b_c = 0j
                    for g in range(1, m_trunc + 1):
                        u_shift = (eta * pows_inv2[g - 1]) % mod
                        term = (
                            weights[g - 1]
                            * np.exp(2j * math.pi * u_shift / mod)
                            * prev_phi[u_shift % prev_mod]
                        )
                        if g % 2 == 0:
                            a_c += term
                        else:
                            b_c += term
                    for c_idx in (0, 1, 2):
                        pred = (omega**c_idx) * a_c + (omega ** (-c_idx)) * b_c
                        if abs(phi[eta + c_idx * prev_mod] - pred) >= 1e-10:
                            shell_ok = False
                    a2 = abs(a_c) ** 2
                    b2 = abs(b_c) ** 2
                    u_lift += 3.0 * (a2 * a2 + 4.0 * a2 * b2 + b2 * b2)
                if abs(u_a - u_lift) >= 1e-10 * max(1.0, u_a):
                    shell_ok = False
            prev_phi = phi
    chk.check(
        f'Clause (d) 3-adic shell telescoping (a<={a_max}) and 3-lift identity (a<={lift_max})',
        shell_ok,
    )


def check_phase_transition_and_zero_float_b12(chk: Checker) -> None:
    """Certify Clause (c.1) critical tilts y_k^* and Clause (c.2) zero-float b=12 separation."""
    ln2 = flint.arb(2).log()
    alpha = flint.arb(3).log() / ln2
    theta = flint.arb(1) / alpha
    y2 = (flint.arb(3).sqrt() - 1) / (flint.arb(3).sqrt() + 1)
    r3 = flint.arb(3) ** (flint.arb(2) / flint.arb(3))
    y3 = (r3 - 1) / (r3 + 1)
    r4 = flint.arb(3) ** (flint.arb(3) / flint.arb(4))
    y4 = (r4 - 1) / (r4 + 1)
    chk.check(
        'Clause (c.1) y_2^* < y_3^* < 1 - theta < y_4^* and displayed prefixes',
        bool(
            y2 > flint.arb('0.26794919')
            and y2 < flint.arb('0.26794920')
            and y3 > flint.arb('0.35066702')
            and y3 < flint.arb('0.35066703')
            and y4 > flint.arb('0.39015224')
            and y4 < flint.arb('0.39015225')
            and y2 < y3
            and y3 < 1 - theta
            and 1 - theta < y4
        ),
    )

    # Zero-float exact integer upper recursion at b = 12, y = 8/25, p = 18/25.
    y_frac = Fraction(8, 25)
    b_len = 12
    scale_s = 10**9
    scale_w = 10**8
    m_cut = 24
    c_g = [0] + [
        ceil_frac(scale_w * (1 - y_frac) * (y_frac ** (g - 1)))
        for g in range(1, m_cut + 1)
    ]
    sum_c_g = sum(c_g)
    y_m = y_frac**m_cut

    u_arr = np.zeros(3, dtype=np.int64)
    u_arr[1] = ceil_frac(scale_s * y_frac / (1 + y_frac))
    u_arr[2] = ceil_frac(scale_s / (1 + y_frac))
    overflow_ok = True
    bijection_ok = True
    for j in range(2, b_len + 1):
        mod = 3**j
        prev_n = 3 ** (j - 1)
        max_prev = int(np.max(u_arr))
        if max_prev * sum_c_g >= (1 << 62):
            overflow_ok = False
        tail_add = ceil_frac(y_m * max_prev)
        acc = np.zeros(mod, dtype=np.int64)
        r_prev = np.arange(prev_n, dtype=np.int64)
        base_vals = (3 * r_prev + 1) % mod
        inv2 = (mod + 1) // 2
        mult = inv2
        for g in range(1, m_cut + 1):
            targets = (base_vals * mult) % mod
            if j <= 5 and len(np.unique(targets)) != prev_n:
                bijection_ok = False
            acc[targets] += c_g[g] * u_arr
            mult = (mult * inv2) % mod
        u_new = (acc + (scale_w - 1)) // scale_w
        nonzero = (np.arange(mod, dtype=np.int64) % 3) != 0
        u_new[nonzero] += tail_add
        u_arr = u_new

    sum_u = int(np.sum(u_arr))
    max_u = int(np.max(u_arr))
    prime_p = (1 << 61) - 1
    chk.check(
        'Clause (c.2) recursion guards: no int64 overflow, bijections, max_U * sum_U < 2^61 - 1',
        overflow_ok
        and bijection_ok
        and sum_u >= scale_s
        and int(u_arr[0]) == 0
        and max_u * sum_u < prime_p,
    )

    # Exact cyclic autocorrelation via flint.nmod_poly mod P = 2^61 - 1.
    n_len = 3**b_len
    f_poly = flint.nmod_poly(u_arr.tolist(), prime_p)
    f_rev = flint.nmod_poly(u_arr[::-1].tolist(), prime_p)
    prod = f_poly * f_rev
    corr = [0] * n_len
    corr[0] = int(prod[n_len - 1])
    for d in range(1, n_len):
        corr[d] = int(prod[n_len - 1 - d]) + int(prod[2 * n_len - 1 - d])

    rng = np.random.default_rng(12345)
    check_shifts = [0, 1, 2, 3, 3**11, n_len - 1] + [
        int(x) for x in rng.integers(1, n_len, size=10)
    ]
    corr_ok = (
        sum(corr) == sum_u * sum_u
        and all(corr[d] == corr[n_len - d] for d in range(1, n_len))
        and all(corr[d] == int(np.dot(u_arr, np.roll(u_arr, -d))) for d in check_shifts)
    )
    chk.check(
        'Clause (c.2) exact nmod_poly cyclic autocorrelation sum, symmetry, and 16 dot products',
        corr_ok,
    )

    b2_scaled = sum(c * c for c in corr)
    y_arb = flint.arb(8) / flint.arb(25)
    p_arb = flint.arb(18) / flint.arb(25)
    b2_ub = (
        flint.arb(b2_scaled)
        / (flint.arb(scale_s) ** 4)
        * ((y_arb / (1 - y_arb)) ** (4 * b_len))
    )
    f2_ub = b2_ub.log() / (ln2 * (4 * b_len))
    s2_b3_ub = p_arb * f2_ub - y_arb.log() / ln2
    h2_p = (-p_arb * p_arb.log() - (1 - p_arb) * (1 - p_arb).log()) / ln2
    b2_flat_lb = h2_p - flint.arb(1) / flint.arb(4)
    gain = b2_flat_lb - s2_b3_ub
    chk.check(
        'Clause (c.2) zero-float certified separation: S2^(3) <= 0.604394791105 < 0.605450810560 <= H_2(18/25)-1/4',
        bool(
            s2_b3_ub < flint.arb('0.604394791105')
            and b2_flat_lb > flint.arb('0.605450810560')
            and gain > flint.arb('0.001056019455')
        ),
    )


def main() -> int:
    """Run all L13609 verification checks."""
    args = evidence_parser('L13609 Base-3 dual submultiplicative moments').parse_args()
    chk = Checker()
    check_submult_and_pair_moments(chk, args.quick)
    check_shells_and_3lift(chk, args.quick)
    check_phase_transition_and_zero_float_b12(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
