"""Executable verification for L13631: Base-3 spectral transfer operator.

Verifies:
  1. Clause (a): exact Fraction Base-3 shift-autocorrelation recurrence at
     a = 3, y = 1/3, Delta in {0, 1, 2, 5}.
  2. Clause (b.1): direct 256-bit flint.arb contraction at d = 1, a = 3,
     y = 1/3, k = 2.
  3. Clause (c): exact 2-limb 72-bit cube and 3-limb 84-bit fourth-power
     helpers (505 entries each) plus live zero-FFT factored exact integer
     certifications at d = 4 (--quick) and d = 5 (full mode).
"""

from __future__ import annotations

import math
from fractions import Fraction

import flint
import numpy as np

from tools import Checker, evidence_parser

flint.ctx.prec = 256
UNIT = 10**12


def arb_ceil_int(x: flint.arb) -> int:
    """Return a certified integer upper bound >= sup(x)."""
    n = math.floor(float(x.upper()))
    while not (flint.arb(n) >= x):
        n += 1
    return n


def p_b3_exact(a: int, y: Fraction) -> list[Fraction]:
    """Compute the exact Base-3 probability vector P_(a, y) on Z/3^a Z."""
    p_list = [Fraction(0), y / (1 + y), Fraction(1) / (1 + y)]
    for j in range(2, a + 1):
        mod = 3**j
        p_ord = 2 * (3 ** (j - 1))
        denom = Fraction(1) - (y**p_ord)
        wt = [(1 - y) * (y ** (p_ord - 1)) / denom] + [
            (1 - y) * (y ** (e - 1)) / denom for e in range(1, p_ord)
        ]
        p_new = [Fraction(0)] * mod
        inv2 = (mod + 1) // 2
        for e in range(p_ord):
            mult = pow(inv2, e, mod)
            we = wt[e]
            for rp in range(3 ** (j - 1)):
                r = ((3 * rp + 1) * mult) % mod
                p_new[r] += we * p_list[rp]
        p_list = p_new
    return p_list


def gamma_b3_exact(p_list: list[Fraction], delta: int) -> list[Fraction]:
    """Compute Gamma_(a, delta)^(3)(x; y) directly from P_(a, y)."""
    n = len(p_list)
    mult = pow(2, delta, n)
    return [
        sum((p_list[r] * p_list[(mult * r + x) % n] for r in range(n)), Fraction(0))
        for x in range(n)
    ]


def cube_2limb_int64(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Compute exact (hi, lo) with x^3 == hi * 2^24 + lo for 0 <= x < 2^24."""
    mask = (1 << 24) - 1
    x2 = x * x
    q = x2 >> 24
    r = x2 & mask
    rx = r * x
    hi = q * x + (rx >> 24)
    lo = rx & mask
    return hi, lo


def fourth_power_3limb_int64(
    x: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Compute exact (hi, mid, lo) with x^4 == hi*2^42 + mid*2^21 + lo for 0 <= x < 2^21."""
    mask21 = (1 << 21) - 1
    x2 = x * x
    q = x2 >> 21
    r = x2 & mask21
    rr = r * r
    lo = rr & mask21
    mid_raw = 2 * q * r + (rr >> 21)
    mid = mid_raw & mask21
    hi = q * q + (mid_raw >> 21)
    return hi, mid, lo


def check_clause_a_and_b(chk: Checker) -> None:
    """Verify exact Base-3 recurrence at a = 3 and contraction at d = 1, a = 3."""
    y_test = Fraction(1, 3)
    p3 = p_b3_exact(3, y_test)
    p2 = p_b3_exact(2, y_test)
    p_ord3 = 2 * (3**2)
    denom3 = Fraction(1) - (y_test**p_ord3)
    wt3 = [(1 - y_test) * (y_test ** (p_ord3 - 1)) / denom3] + [
        (1 - y_test) * (y_test ** (e - 1)) / denom3 for e in range(1, p_ord3)
    ]
    g_prev = {d_i: gamma_b3_exact(p2, d_i) for d_i in range(p_ord3)}
    mismatches = 0
    for delta in (0, 1, 2, 5):
        g_dir = gamma_b3_exact(p3, delta)
        for x in range(27):
            acc = Fraction(0)
            for g in range(p_ord3):
                for gp in range(p_ord3):
                    d_new = (gp - g + delta) % p_ord3
                    num = (pow(2, d_new, 27) - 1 + pow(2, gp, 27) * x) % 27
                    if num % 3 != 0:
                        continue
                    acc += wt3[g] * wt3[gp] * g_prev[d_new][(num // 3) % 9]
            if g_dir[x] != acc:
                mismatches += 1
    chk.check(
        'Clause (a) exact Base-3 recurrence at a=3, y=1/3, Delta in {0,1,2,5}',
        mismatches == 0,
    )

    # Direct contraction check of clause (b.1) at d = 1, a = 3, y = 1/3, k = 2
    d_c, k_c = 1, 2
    p_prime = 2 * (3**d_c)  # 6
    mod_w = 3**d_c  # 3
    mod_lift = 3 ** (d_c + 1)  # 9
    zero = flint.arb(0)
    one = flint.arb(1)

    def w_bar_exact(p_vec: list[Fraction], a_lvl: int) -> list[list[flint.arb]]:
        per_a = 2 * (3 ** (a_lvl - 1))
        mod_a = 3**a_lvl
        res = [[zero for _ in range(mod_w)] for _ in range(p_prime)]
        for delta in range(per_a):
            g_vals = gamma_b3_exact(p_vec, delta)
            r_mod = delta % p_prime
            for w in range(mod_w):
                s = sum((g_vals[x] ** k_c for x in range(w, mod_a, mod_w)), Fraction(0))
                val = (flint.arb(s.numerator) / flint.arb(s.denominator)) ** (
                    one / flint.arb(k_c)
                )
                res[r_mod][w] = res[r_mod][w].max(val)
        return res

    w_prev = w_bar_exact(p2, 2)
    w_curr = w_bar_exact(p3, 3)
    y_a = flint.arb(y_test.numerator) / flint.arb(y_test.denominator)
    denom_d = one - (y_a**p_prime)
    wt_d = [(one - y_a) * (y_a ** (p_prime - 1)) / denom_d] + [
        (one - y_a) * (y_a ** (e - 1)) / denom_d for e in range(1, p_prime)
    ]
    ok_contract = True
    for r_mod in range(p_prime):
        for w in range(mod_w):
            m_vals: list[flint.arb] = []
            for c_val in range(3):
                acc_a = zero
                for g in range(p_prime):
                    for gp in range(p_prime):
                        d_new = (gp - g + r_mod) % p_prime
                        num = (
                            pow(2, d_new, mod_lift)
                            - 1
                            + pow(2, gp, mod_lift) * (w + c_val * mod_w)
                        ) % mod_lift
                        if num % 3 == 0:
                            acc_a += (
                                wt_d[g] * wt_d[gp] * w_prev[d_new][(num // 3) % mod_w]
                            )
                m_vals.append(acc_a)
            tw_val = (m_vals[0] ** k_c + m_vals[1] ** k_c + m_vals[2] ** k_c) ** (
                one / flint.arb(k_c)
            )
            if not (w_curr[r_mod][w] <= tw_val + flint.arb('1e-50')):
                ok_contract = False
    chk.check(
        'Clause (b.1) exact Base-3 contraction at d=1, a=3, y=1/3, k=2', ok_contract
    )


def check_multilimb(chk: Checker) -> None:
    """Verify exact 2-limb 72-bit cube and 3-limb 84-bit fourth-power helpers."""
    rng = np.random.default_rng(13631)
    xs3 = np.concatenate(
        [
            np.array([0, 1, 2, (1 << 24) - 1, 10**7], dtype=np.int64),
            rng.integers(0, 1 << 24, size=500, dtype=np.int64),
        ]
    )
    h3, l3 = cube_2limb_int64(xs3)
    ok3 = all(
        hi * (1 << 24) + lo == x**3
        for x, hi, lo in zip(xs3.tolist(), h3.tolist(), l3.tolist(), strict=True)
    )
    chk.check('Clause (c) exact 2-limb 72-bit cube (505 entries)', ok3)

    xs4 = np.concatenate(
        [
            np.array([0, 1, 2, (1 << 21) - 1, 2 * 10**6], dtype=np.int64),
            rng.integers(0, 1 << 21, size=500, dtype=np.int64),
        ]
    )
    h4, m4, l4 = fourth_power_3limb_int64(xs4)
    ok4 = all(
        hi * (1 << 42) + mi * (1 << 21) + lo == x**4
        for x, hi, mi, lo in zip(
            xs4.tolist(), h4.tolist(), m4.tolist(), l4.tolist(), strict=True
        )
    )
    chk.check('Clause (c) exact 3-limb 84-bit fourth power (505 entries)', ok4)


def certify_base3_spectral(
    d_max: int, y_frac: Fraction, k: int
) -> tuple[flint.arb, float, int, bool]:
    """Run multigrid heuristic + zero-FFT factored exact integer certification."""
    y = float(y_frac)
    w_mat = np.ones((1, 1), dtype=np.float64)
    for d in range(3, d_max + 1):
        mod_w = 3**d
        mod_lift = 3 ** (d + 1)
        p_ord = 2 * (3**d)
        w_mat = (
            np.ones((p_ord, mod_w), dtype=np.float64)
            if d == 3
            else np.tile(w_mat, (3, 3))
        )
        yp = math.exp(p_ord * math.log(y)) if p_ord * math.log(y) > -700 else 0.0
        wt = np.zeros(p_ord, dtype=np.float64)
        wt[0] = (
            (1.0 - y)
            * (
                math.exp((p_ord - 1) * math.log(y))
                if (p_ord - 1) * math.log(y) > -700
                else 0.0
            )
            / (1.0 - yp)
        )
        for e in range(1, p_ord):
            lv = (e - 1) * math.log(y)
            if lv > -700:
                wt[e] = (1.0 - y) * math.exp(lv) / (1.0 - yp)
        pow2 = np.array([pow(2, e, mod_lift) for e in range(p_ord)], dtype=np.int64)
        f_wt = np.fft.rfft(wt)
        qs = np.arange(p_ord // 2 + 1, dtype=np.float64)
        agp = [gp for gp in range(p_ord) if wt[gp] > 1e-13]
        da = np.arange(p_ord, dtype=np.int64)[:, None]
        wa = np.arange(mod_w, dtype=np.int64)[None, :]
        p2d = pow2[:, None]
        tables: list[list[tuple[np.ndarray, np.ndarray]]] = [[] for _ in range(3)]
        phases: list[np.ndarray] = []
        for gp in agp:
            phases.append(wt[gp] * np.exp(2j * math.pi * qs * gp / p_ord))
            p2gp = int(pow2[gp])
            for c_val in range(3):
                num = (p2d - 1 + p2gp * (wa + c_val * mod_w)) % mod_lift
                tables[c_val].append(((num % 3) == 0, (num // 3) % mod_w))
        iters = 55 if d <= 4 else 40
        for _ in range(iters):
            ms: list[np.ndarray] = []
            for c_val in range(3):
                f_acc = np.zeros((p_ord // 2 + 1, mod_w), dtype=np.complex128)
                for gi, (mask, w_new) in enumerate(tables[c_val]):
                    f_acc += phases[gi][:, None] * np.fft.rfft(
                        np.where(mask, w_mat[da, w_new], 0.0), axis=0
                    )
                ms.append(
                    np.maximum(
                        np.fft.irfft(f_wt[:, None] * f_acc, n=p_ord, axis=0), 0.0
                    )
                )
            mx = np.maximum(np.maximum(ms[0], ms[1]), ms[2])
            s_pow = np.zeros_like(mx)
            for m_arr in ms:
                s_pow += np.where(mx > 0, (m_arr / mx) ** k, 0.0)
            tw = mx * (s_pow ** (1.0 / k))
            w_mat = tw / np.max(tw)

    # Zero-FFT exact factored integer certification pass
    mod_w = 3**d_max
    mod_lift = 3 ** (d_max + 1)
    p_ord = 2 * (3**d_max)
    v_scale = 2 * 10**6
    v_int = np.maximum(1, np.rint(v_scale * (w_mat / np.max(w_mat))).astype(np.int64))
    max_v = int(np.max(v_int))

    k_cut = 16 if y <= 0.395 else 18
    w_1 = 14 * 10**5
    w_p = w_1 * w_1
    y_arb = flint.arb(y_frac.numerator) / flint.arb(y_frac.denominator)
    denom_arb = 1 - (y_arb**p_ord)
    w_bar = [0] + [
        arb_ceil_int(w_1 * ((1 - y_arb) * (y_arb ** (e - 1))) / denom_arb)
        for e in range(1, k_cut + 1)
    ]
    sum_wbar = sum(w_bar)
    s_head_arb = (1 - (y_arb**k_cut)) / denom_arb
    tail_mass_arb = 1 - s_head_arb * s_head_arb
    tail_int = arb_ceil_int(w_p * tail_mass_arb * max_v)
    guard_ok = (
        int(np.min(v_int)) >= 1
        and max_v <= v_scale
        and k_cut < p_ord
        and bool(denom_arb > 0)
        and bool(tail_mass_arb > 0)
        and sum_wbar * sum_wbar * max_v + tail_int + w_p < (1 << 62)
    )

    pow2 = np.array([pow(2, e, mod_lift) for e in range(p_ord)], dtype=np.int64)
    da = np.arange(p_ord, dtype=np.int64)[:, None]
    wa = np.arange(mod_w, dtype=np.int64)[None, :]
    p2d = pow2[:, None]

    us: list[np.ndarray] = []
    for c_val in range(3):
        s_c = np.zeros((p_ord, mod_w), dtype=np.int64)
        for gp in range(1, k_cut + 1):
            p2gp = int(pow2[gp])
            num = (p2d - 1 + p2gp * (wa + c_val * mod_w)) % mod_lift
            mask = (num % 3) == 0
            w_new = (num // 3) % mod_w
            b_arr = np.where(mask, v_int[da, w_new], 0)
            s_c += w_bar[gp] * np.roll(b_arr, -gp, axis=0)
        acc = np.zeros((p_ord, mod_w), dtype=np.int64)
        for g in range(1, k_cut + 1):
            acc += w_bar[g] * np.roll(s_c, g, axis=0)
        u_c = (acc + tail_int + (w_p - 1)) // w_p
        us.append(u_c)

    max_u = max(int(np.max(u_arr)) for u_arr in us)
    q_r = 10**8
    if k == 2:
        guard_ok = guard_ok and (3 * max_u * max_u < (1 << 62))
        lhs = us[0] * us[0] + us[1] * us[1] + us[2] * us[2]
        est = float(
            np.max((np.sqrt(lhs.astype(np.float64)) + 1.0) / v_int.astype(np.float64))
        )
        p_r = math.ceil(q_r * est) + 200
        while True:
            guard_ok = guard_ok and (p_r * max_v < (1 << 62))
            c_lo = (p_r * v_int) // q_r
            guard_ok = guard_ok and (int(np.max(c_lo)) ** 2 < (1 << 62))
            if bool(np.all(lhs <= c_lo * c_lo)):
                break
            p_r += max(500, p_r // 10000)
    elif k == 3:
        guard_ok = guard_ok and (max_u < (1 << 24))
        h0, l0 = cube_2limb_int64(us[0])
        h1, l1 = cube_2limb_int64(us[1])
        h2, l2 = cube_2limb_int64(us[2])
        mask24 = (1 << 24) - 1
        lsum = l0 + l1 + l2
        hsum = h0 + h1 + h2 + (lsum >> 24)
        lsum = lsum & mask24
        lhs_f = hsum.astype(np.float64) * float(1 << 24) + lsum.astype(np.float64)
        est = float(np.max(((lhs_f ** (1.0 / 3.0)) + 1.0) / v_int.astype(np.float64)))
        p_r = math.ceil(q_r * est) + 200
        while True:
            guard_ok = guard_ok and (p_r * max_v < (1 << 62))
            c_lo = (p_r * v_int) // q_r
            guard_ok = guard_ok and (int(np.max(c_lo)) < (1 << 24))
            hc, lc = cube_2limb_int64(c_lo)
            if bool(np.all((hsum < hc) | ((hsum == hc) & (lsum <= lc)))):
                break
            p_r += max(500, p_r // 10000)
    else:
        guard_ok = guard_ok and (max_u < (1 << 21))
        h0, m0, l0 = fourth_power_3limb_int64(us[0])
        h1, m1, l1 = fourth_power_3limb_int64(us[1])
        h2, m2, l2 = fourth_power_3limb_int64(us[2])
        mask21 = (1 << 21) - 1
        lsum = l0 + l1 + l2
        msum = m0 + m1 + m2 + (lsum >> 21)
        lsum = lsum & mask21
        hsum = h0 + h1 + h2 + (msum >> 21)
        msum = msum & mask21
        lhs_f = (
            hsum.astype(np.float64) * float(1 << 42)
            + msum.astype(np.float64) * float(1 << 21)
            + lsum.astype(np.float64)
        )
        est = float(np.max(((lhs_f**0.25) + 1.0) / v_int.astype(np.float64)))
        p_r = math.ceil(q_r * est) + 200
        while True:
            guard_ok = guard_ok and (p_r * max_v < (1 << 62))
            c_lo = (p_r * v_int) // q_r
            guard_ok = guard_ok and (int(np.max(c_lo)) < (1 << 21))
            hc, mc, lc = fourth_power_3limb_int64(c_lo)
            if bool(
                np.all(
                    (hsum < hc)
                    | ((hsum == hc) & ((msum < mc) | ((msum == mc) & (lsum <= lc))))
                )
            ):
                break
            p_r += max(500, p_r // 10000)

    ln2 = flint.arb(2).log()
    lam_root = flint.arb(p_r) / flint.arb(q_r)
    f3_arb = (y_arb / (1 - y_arb)).log() / ln2 + lam_root.log() / (2 * ln2)
    exc = float((flint.arb(3) ** (k - 1)) * (lam_root**k))
    return f3_arb, exc, p_r, guard_ok


def check_clause_c_live(chk: Checker, quick: bool) -> None:
    """Verify live zero-FFT factored Base-3 certifications at d = 4 and d = 5."""
    y_q = Fraction(21, 50)
    for k in (2, 3, 4):
        f3_arb, exc, p_r, guard_ok = certify_base3_spectral(4, y_q, k)
        chk.check(
            f'Clause (c) d=4 zero-FFT cert (k={k}, y={y_q}): 3^(k-1)*Lambda^k={exc:.5f}, p_R={p_r}',
            guard_ok and 1.0 < exc < 1.15 and bool(f3_arb < 0),
        )
    if not quick:
        for k, exc_cap in ((2, 1.01), (3, 1.02)):
            f3_arb, exc, p_r, guard_ok = certify_base3_spectral(5, y_q, k)
            chk.check(
                f'Clause (c) d=5 zero-FFT cert (k={k}, y={y_q}): 3^(k-1)*Lambda^k={exc:.5f} < {exc_cap}, p_R={p_r}',
                guard_ok and 1.0 < exc < exc_cap and bool(f3_arb < 0),
            )


def main() -> int:
    """Run all L13631 verification checks."""
    parser = evidence_parser(
        'Verify L13631: Base-3 Collatz-Wielandt spectral transfer operator.'
    )
    args = parser.parse_args()
    chk = Checker()
    check_clause_a_and_b(chk)
    check_multilimb(chk)
    check_clause_c_live(chk, quick=args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
