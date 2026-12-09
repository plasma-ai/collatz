"""Evidence for L13609: Base-3 dual submultiplicative moments and b=12 separation."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product

import flint
import numpy as np

from tools import Checker, evidence_parser

flint.ctx.prec = 256
LN2 = flint.arb(2).log()
PI = flint.arb.pi()
TWO_PI = 2 * PI


def ceil_frac(val: Fraction) -> int:
    """Return exact integer ceiling of a Fraction."""
    return -((-val.numerator) // val.denominator)


def frac_arb(val: Fraction) -> flint.arb:
    """Convert an exact Fraction to a certified flint.arb ball."""
    return flint.arb(val.numerator) / val.denominator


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


def b_k_direct_int(g_arr: list[int], k_ord: int) -> int:
    """Compute B_k[G] exactly in integers by cyclic autocorrelation."""
    n = len(g_arr)
    total = 0
    for d in range(n):
        c_d = sum(g_arr[i] * g_arr[(i + d) % n] for i in range(n))
        total += c_d**k_ord
    return total


def b_k_direct_frac(g_arr: list[Fraction], k_ord: int) -> Fraction:
    """Compute B_k[G] exactly in Fractions by cyclic autocorrelation."""
    n = len(g_arr)
    total = Fraction(0)
    for d in range(n):
        c_d = sum((g_arr[i] * g_arr[(i + d) % n] for i in range(n)), Fraction(0))
        total += c_d**k_ord
    return total


def b_k_arb(g_arr: list[flint.arb], k_ord: int) -> flint.arb:
    """Compute B_k[G] via certified flint.arb_poly cyclic autocorrelation."""
    n = len(g_arr)
    prod = flint.arb_poly(g_arr) * flint.arb_poly(g_arr[::-1])
    total = prod[n - 1] ** k_ord
    for d in range(1, n):
        c_d = prod[n - 1 - d] + prod[2 * n - 1 - d]
        total += c_d**k_ord
    return total


def ifft_scaled_acb(vals: list[flint.arb]) -> list[flint.acb]:
    """Compute certified sum_{x=0}^{N-1} vals[x] * exp(+2*pi*i*u*x/N) via Bluestein acb_poly."""
    n = len(vals)
    pi_over_n = PI / n
    two_n = 2 * n
    chirp = [flint.acb(0, pi_over_n * ((k * k) % two_n)).exp() for k in range(n)]
    inv_chirp = [c.conjugate() for c in chirp]
    pa = flint.acb_poly([vals[k] * chirp[k] for k in range(n)])
    pb = flint.acb_poly([inv_chirp[abs(k - (n - 1))] for k in range(2 * n - 1)])
    pc = pa * pb
    return [pc[k + n - 1] * chirp[k] for k in range(n)]


def exact_g_geometric_arb(a_len: int, y_val: flint.arb) -> list[flint.arb]:
    """Compute G_(a,y) on Z/3^a Z via the exact 3-adic recurrence in flint.arb."""
    y2 = y_val * y_val
    inv_1m_y2 = 1 / (1 - y2)
    g_arr = [flint.arb(0), y2 * inv_1m_y2, y_val * inv_1m_y2]
    for j in range(2, a_len + 1):
        mod = 3**j
        prev_mod = 3 ** (j - 1)
        period = 2 * prev_mod
        inv2 = (mod + 1) // 2
        pow_inv2 = [0] * period
        dlog = [-1] * mod
        cur = 1
        for exp in range(period):
            pow_inv2[exp] = cur
            dlog[cur] = exp
            cur = (cur * inv2) % mod
        a_vec = [flint.arb(0)] * period
        for r_idx in range(prev_mod):
            a_vec[dlog[(3 * r_idx + 1) % mod]] = g_arr[r_idx]
        y_per = y_val**period
        inv_1m_yper = 1 / (1 - y_per)
        k_vec = [flint.arb(0)] * period
        k_vec[0] = y_per * inv_1m_yper
        y_pow = y_val
        for exp in range(1, period):
            k_vec[exp] = y_pow * inv_1m_yper
            y_pow *= y_val
        prod = flint.arb_poly(a_vec) * flint.arb_poly(k_vec)
        g_new = [flint.arb(0)] * mod
        for exp in range(period):
            g_new[pow_inv2[exp]] = prod[exp] + prod[exp + period]
        g_arr = g_new
    return g_arr


def check_submult_and_pair_moments(chk: Checker, quick: bool) -> None:
    """Check Clauses (a) and (b): general-weight submultiplicativity, B_(k,1), pair-moment bounds."""
    rng = np.random.default_rng(314159)
    tol_eq = flint.arb(1) / 10**50
    pairs = (
        [(1, 1, 5), (2, 1, 4), (1, 2, 4)]
        if quick
        else [(1, 1, 5), (2, 1, 4), (1, 2, 4), (2, 2, 3)]
    )
    submult_ok = True
    for t_len, b_len, g_max in pairs:
        w1 = {
            g: int(rng.integers(1, 26))
            for g in product(range(1, g_max + 1), repeat=t_len)
        }
        w2 = {
            h: int(rng.integers(1, 26))
            for h in product(range(1, g_max + 1), repeat=b_len)
        }
        g_t = [0] * (3**t_len)
        for g, wg in w1.items():
            g_t[x_b_residue(g, 3**t_len)] += wg
        g_b = [0] * (3**b_len)
        for h, wh in w2.items():
            g_b[x_b_residue(h, 3**b_len)] += wh
        g_tb = [0] * (3 ** (t_len + b_len))
        for g, wg in w1.items():
            for h, wh in w2.items():
                g_tb[x_b_residue(g + h, 3 ** (t_len + b_len))] += wg * wh
        for k_ord in (1, 2, 3, 4):
            lhs = b_k_direct_int(g_tb, k_ord)
            rhs = b_k_direct_int(g_t, k_ord) * b_k_direct_int(g_b, k_ord)
            if k_ord == 1:
                if lhs != rhs:
                    submult_ok = False
            elif lhs > rhs:
                submult_ok = False
    chk.check(
        'Clause (a) general non-exponential weight Base-3 submultiplicativity',
        submult_ok,
    )

    b1_ok = True
    for y_fr in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(7, 10)):
        g1 = [
            Fraction(0),
            (y_fr * y_fr) / (1 - y_fr * y_fr),
            y_fr / (1 - y_fr * y_fr),
        ]
        for k_ord in (1, 2, 3, 4, 6):
            direct = b_k_direct_frac(g1, k_ord)
            closed = ((y_fr * y_fr) / ((1 - y_fr * y_fr) ** 2)) ** k_ord * (
                ((1 + y_fr * y_fr) ** k_ord) + 2 * (y_fr**k_ord)
            )
            if direct != closed:
                b1_ok = False
    chk.check('Clause (a) closed-form B_(k,1)(y)', b1_ok)

    u_list = (4, 6) if quick else (4, 6, 8)
    max_u = max(u_list)
    y_fr_list = (Fraction(3, 10), Fraction(1, 2))
    g_cache: dict[tuple[int, Fraction], list[flint.arb]] = {}
    bk_cache: dict[tuple[int, Fraction, int], flint.arb] = {}
    for y_fr in y_fr_list:
        y_arb = frac_arb(y_fr)
        for a_len in range(1, max_u + 1):
            g_arr = exact_g_geometric_arb(a_len, y_arb)
            g_cache[(a_len, y_fr)] = g_arr
            for k_ord in (1, 2, 3):
                bk_cache[(a_len, y_fr, k_ord)] = b_k_arb(g_arr, k_ord)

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
            for y_fr in y_fr_list:
                y_arb = frac_arb(y_fr)
                log2_y = y_arb.log() / LN2
                b1_map = {
                    k_ord: ((y_arb * y_arb) / ((1 - y_arb * y_arb) ** 2)) ** k_ord
                    * (((1 + y_arb * y_arb) ** k_ord) + 2 * (y_arb**k_ord))
                    for k_ord in (1, 2, 3)
                }
                b3_map = {k_ord: bk_cache[(3, y_fr, k_ord)] for k_ord in (1, 2, 3)}
                for k_ord in (1, 2, 3):
                    norm_c_k = sum(v**k_ord for v in counts.values())
                    if a_cnt >= 1:
                        rhs_g = (y_arb ** (-2 * k_ord * u_len)) * bk_cache[
                            (a_cnt, y_fr, k_ord)
                        ]
                        if not bool(flint.arb(norm_c_k) < rhs_g):
                            pair_ok = False
                    c_k3 = (b1_map[k_ord] / (b3_map[k_ord] ** (flint.arb(1) / 3))) ** (
                        flint.arb(2) / (2 * k_ord)
                    )
                    f_k3 = (b3_map[k_ord].log() / LN2) / (2 * k_ord * 3)
                    p_den = flint.arb(a_cnt) / u_len
                    rhs = c_k3 * (flint.arb(2) ** (u_len * (p_den * f_k3 - log2_y)))
                    c_k3_ok = (
                        c_k3.overlaps(flint.arb(1)) and bool(abs(c_k3 - 1) < tol_eq)
                        if k_ord == 1
                        else bool(c_k3 > 1)
                    )
                    if not (
                        c_k3_ok
                        and bool(f_k3 > log2_y)
                        and bool(
                            flint.arb(norm_c_k) ** (flint.arb(1) / (2 * k_ord)) < rhs
                        )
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
    tol_eq = flint.arb(1) / 10**40
    tol_lift = flint.arb(1) / 10**25
    shell_ok = True
    omega = flint.acb(0, TWO_PI / 3).exp()
    omega_inv = omega.conjugate()
    for y_fr in (Fraction(1, 3), Fraction(2, 5)):
        y_arb = frac_arb(y_fr)
        prev_phi: list[flint.acb] | None = None
        u_list: list[flint.arb] = []
        for a_len in range(1, a_max + 1):
            mod = 3**a_len
            ga = exact_g_geometric_arb(a_len, y_arb)
            scale_a = ((1 - y_arb) / y_arb) ** a_len
            p_a = [v * scale_a for v in ga]
            sum_pa = sum(p_a, flint.arb(0))
            if not (sum_pa.overlaps(flint.arb(1)) and bool(abs(sum_pa - 1) < tol_eq)):
                shell_ok = False
            phi = ifft_scaled_acb(p_a)
            t_from_b = mod * (scale_a**4) * b_k_arb(ga, 2)
            phi_abs4 = [(z.real * z.real + z.imag * z.imag) ** 2 for z in phi]
            t_from_phi = sum(phi_abs4, flint.arb(0))
            if not (
                t_from_b.overlaps(t_from_phi)
                and bool(abs(t_from_b - t_from_phi) < tol_eq * t_from_b)
            ):
                shell_ok = False
            if prev_phi is not None:
                for idx_p, prev_val in enumerate(prev_phi):
                    cur_val = phi[3 * idx_p]
                    if not (
                        cur_val.overlaps(prev_val)
                        and bool(abs(cur_val - prev_val) < tol_eq)
                    ):
                        shell_ok = False
                        break
            u_a = sum(
                (phi_abs4[idx] for idx in range(mod) if idx % 3 != 0), flint.arb(0)
            )
            u_list.append(u_a)
            tele_sum = 1 + sum(u_list, flint.arb(0))
            if not (
                t_from_phi.overlaps(tele_sum)
                and bool(abs(t_from_phi - tele_sum) < tol_eq * tele_sum)
            ):
                shell_ok = False
            if prev_phi is not None and a_len <= lift_max:
                prev_mod = 3 ** (a_len - 1)
                inv2 = (mod + 1) // 2
                m_trunc = 80
                tail_rad = y_arb**m_trunc
                tail_box = flint.acb(flint.arb(0, tail_rad), flint.arb(0, tail_rad))
                pows_inv2 = [pow(inv2, g, mod) for g in range(1, m_trunc + 1)]
                weights = [
                    (1 - y_arb) * (y_arb ** (g - 1)) for g in range(1, m_trunc + 1)
                ]
                roots_mod = [flint.acb(0, TWO_PI * r / mod).exp() for r in range(mod)]
                u_lift = flint.arb(0)
                for eta in range(1, prev_mod):
                    if eta % 3 == 0:
                        continue
                    a_c = flint.acb(0)
                    b_c = flint.acb(0)
                    for g in range(1, m_trunc + 1):
                        u_shift = (eta * pows_inv2[g - 1]) % mod
                        term = (
                            weights[g - 1]
                            * roots_mod[u_shift]
                            * prev_phi[u_shift % prev_mod]
                        )
                        if g % 2 == 0:
                            a_c += term
                        else:
                            b_c += term
                    a_c += tail_box
                    b_c += tail_box
                    preds = (
                        a_c + b_c,
                        omega * a_c + omega_inv * b_c,
                        omega_inv * a_c + omega * b_c,
                    )
                    for c_idx, pred in enumerate(preds):
                        got = phi[eta + c_idx * prev_mod]
                        if not (
                            got.overlaps(pred) and bool(abs(got - pred) < tol_lift)
                        ):
                            shell_ok = False
                    a2 = a_c.real * a_c.real + a_c.imag * a_c.imag
                    b2 = b_c.real * b_c.real + b_c.imag * b_c.imag
                    u_lift += 3 * (a2 * a2 + 4 * a2 * b2 + b2 * b2)
                if not (
                    u_a.overlaps(u_lift)
                    and bool(abs(u_a - u_lift) < tol_lift * flint.arb(1).max(u_a))
                ):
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
