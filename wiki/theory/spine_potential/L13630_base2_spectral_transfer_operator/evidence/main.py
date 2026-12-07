"""Executable verification for L13630: Base-2 spectral transfer operator.

Verifies:
  1. Clause (a): brute-force exact Fraction Base-2 shift-autocorrelation
     recurrence at b = 5 for z in {3/5, 7/5} and Delta in {-2, ..., 3}.
  2. Clause (b.1): direct 256-bit flint.arb contraction check at
     d = 2, b = 4, z = 3/5, k = 3.
  3. Clause (c): live zero-float exact arbitrary-precision Python integer
     spectral certifications at d = 6 (--quick) and d = 8 (full mode).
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


def a_table(b: int) -> list[int]:
    """Compute the exact odd-step count a_b(x) for x in 0..2^b - 1."""
    out: list[int] = []
    for x in range(1 << b):
        v = x
        c = 0
        for _ in range(b):
            if v & 1:
                c += 1
                v = (3 * v + 1) >> 1
            else:
                v >>= 1
        out.append(c)
    return out


def gamma_exact(b: int, delta: int, z: Fraction) -> list[Fraction]:
    """Compute Gamma_(b, delta)(d; z) by brute force in exact Fractions."""
    n = 1 << b
    at = a_table(b)
    wt = [z**ai for ai in at]
    mult = pow(3, delta, n) if delta >= 0 else pow(pow(3, -delta, n), -1, n)
    return [
        sum((wt[y] * wt[(mult * y + d) % n] for y in range(n)), Fraction(0))
        for d in range(n)
    ]


def check_clause_a(chk: Checker) -> None:
    """Verify exact Fraction Base-2 recurrence at b = 5 for z in {3/5, 7/5}."""
    b_test = 5
    n_test = 1 << b_test
    n_prev = 1 << (b_test - 1)
    for z_test in (Fraction(3, 5), Fraction(7, 5)):
        mismatches = 0
        for delta in (-2, -1, 0, 1, 2, 3):
            gb = gamma_exact(b_test, delta, z_test)
            gm1 = gamma_exact(b_test - 1, delta - 1, z_test)
            g0 = gamma_exact(b_test - 1, delta, z_test)
            gp1 = gamma_exact(b_test - 1, delta + 1, z_test)
            p3d = (
                pow(3, delta, n_test)
                if delta >= 0
                else pow(pow(3, -delta, n_test), -1, n_test)
            )
            p3dm1 = (
                pow(3, delta - 1, n_test)
                if delta - 1 >= 0
                else pow(pow(3, 1 - delta, n_test), -1, n_test)
            )
            se = ((p3d - 1) // 2) % n_prev
            so = ((1 - p3dm1) // 2) % n_prev
            for d_idx in range(n_test):
                q_idx = d_idx >> 1
                if (d_idx & 1) == 0:
                    rhs = (
                        g0[q_idx % n_prev]
                        + (z_test * z_test) * g0[(3 * q_idx - se) % n_prev]
                    )
                else:
                    rhs = (
                        z_test * gp1[(3 * q_idx + 2) % n_prev]
                        + z_test * gm1[(q_idx + so) % n_prev]
                    )
                if gb[d_idx] != rhs:
                    mismatches += 1
        chk.check(
            f'Clause (a) exact recurrence at b=5, z={z_test}, Delta=-2..3',
            mismatches == 0,
        )


def check_clause_b_contraction(chk: Checker) -> None:
    """Verify W_bar_4^(2) <= T_(2, 3/5, 3)^(2)(W_bar_3^(2)) in 256-bit arb."""
    d_c, b_c, z_c, k_c = 2, 4, Fraction(3, 5), 3
    p_c = 1 << (d_c - 1)
    mod_w = 1 << d_c
    mod_lift = 1 << (d_c + 1)
    zero = flint.arb(0)
    one = flint.arb(1)

    def w_bar_exact(b: int) -> list[list[flint.arb]]:
        per_b = 1 << max(0, b - 2)
        res = [[zero for _ in range(mod_w)] for _ in range(p_c)]
        for delta in range(per_b):
            g_vals = gamma_exact(b, delta, z_c)
            d_mod = delta % p_c
            for w in range(mod_w):
                s = sum(
                    (g_vals[x] ** k_c for x in range(w, 1 << b, mod_w)), Fraction(0)
                )
                val = (flint.arb(s.numerator) / flint.arb(s.denominator)) ** (
                    one / flint.arb(k_c)
                )
                res[d_mod][w] = res[d_mod][w].max(val)
        return res

    w_prev = w_bar_exact(b_c - 1)
    w_curr = w_bar_exact(b_c)
    z_a = flint.arb(z_c.numerator) / flint.arb(z_c.denominator)
    inv3 = pow(3, -1, mod_lift)
    ok_all = True
    for d_mod in range(p_c):
        p3 = pow(3, d_mod, mod_lift)
        se = ((p3 - 1) // 2) % mod_w
        so = ((1 - (p3 * inv3) % mod_lift) // 2) % mod_w
        for w in range(mod_w):
            m_vals: list[flint.arb] = []
            for c_bit in (0, 1):
                q_c = ((w >> 1) + c_bit * (mod_w >> 1)) % mod_w
                if (w & 1) == 0:
                    mv = (
                        w_prev[d_mod][q_c]
                        + (z_a * z_a) * w_prev[d_mod][(3 * q_c - se) % mod_w]
                    )
                else:
                    mv = z_a * (
                        w_prev[(d_mod + 1) % p_c][(3 * q_c + 2) % mod_w]
                        + w_prev[(d_mod - 1) % p_c][(q_c + so) % mod_w]
                    )
                m_vals.append(mv)
            tw_val = (m_vals[0] ** k_c + m_vals[1] ** k_c) ** (one / flint.arb(k_c))
            if not (w_curr[d_mod][w] <= tw_val + flint.arb('1e-50')):
                ok_all = False
    chk.check('Clause (b.1) exact contraction at d=2, b=4, z=3/5, k=3', ok_all)


def certify_base2_spectral(
    d_max: int, z_frac: Fraction, k: int
) -> tuple[flint.arb, int, int, bool]:
    """Run multigrid heuristic + zero-float exact Python integer certification."""
    z = float(z_frac)
    z2 = z * z
    w_mat = np.ones((1, 1), dtype=np.float64)
    da = np.zeros((1, 1), dtype=np.int64)
    dp1 = da
    dm1 = da
    qe: list[np.ndarray] = []
    ie2: list[np.ndarray] = []
    io1: list[np.ndarray] = []
    io2: list[np.ndarray] = []

    for d in range(4, d_max + 1):
        mod_w = 1 << d
        mod_lift = 1 << (d + 1)
        p_ord = 1 << (d - 1)
        w_mat = (
            np.ones((p_ord, mod_w), dtype=np.float64)
            if d == 4
            else np.tile(w_mat, (2, 2))
        )
        p3 = [pow(3, e, mod_lift) for e in range(p_ord)]
        inv3 = pow(3, -1, mod_lift)
        se = np.array(
            [((p3[e] - 1) // 2) % mod_w for e in range(p_ord)], dtype=np.int64
        )[:, None]
        so = np.array(
            [((1 - ((p3[e] * inv3) % mod_lift)) // 2) % mod_w for e in range(p_ord)],
            dtype=np.int64,
        )[:, None]
        da = np.arange(p_ord, dtype=np.int64)[:, None]
        dp1 = (da + 1) % p_ord
        dm1 = (da - 1) % p_ord
        we = np.arange(0, mod_w, 2, dtype=np.int64)
        wo = np.arange(1, mod_w, 2, dtype=np.int64)
        half = mod_w >> 1
        qe = [(we >> 1) + c * half for c in (0, 1)]
        qo = [(wo >> 1) + c * half for c in (0, 1)]
        ie2 = [(3 * qe[c][None, :] - se) % mod_w for c in (0, 1)]
        io1 = [(3 * qo[c][None, :] + 2) % mod_w for c in (0, 1)]
        io2 = [(qo[c][None, :] + so) % mod_w for c in (0, 1)]
        iters = 70 if d <= 6 else 50
        for _ in range(iters):
            m0 = np.empty_like(w_mat)
            m1 = np.empty_like(w_mat)
            m0[:, 0::2] = w_mat[:, qe[0]] + z2 * w_mat[da, ie2[0]]
            m0[:, 1::2] = z * (w_mat[dp1, io1[0]] + w_mat[dm1, io2[0]])
            m1[:, 0::2] = w_mat[:, qe[1]] + z2 * w_mat[da, ie2[1]]
            m1[:, 1::2] = z * (w_mat[dp1, io1[1]] + w_mat[dm1, io2[1]])
            mx = np.maximum(m0, m1)
            mn = np.minimum(m0, m1)
            tw = mx * ((1.0 + np.where(mx > 0, mn / mx, 0.0) ** k) ** (1.0 / k))
            w_mat = tw / np.max(tw)

    v_scale = 10**6
    v_int = np.maximum(1, np.rint(v_scale * (w_mat / np.max(w_mat))).astype(np.int64))
    max_v = int(np.max(v_int))
    u = z_frac.numerator
    v = z_frac.denominator
    u2 = u * u
    v2 = v * v
    uv = u * v
    guard_ok = int(np.min(v_int)) >= 1 and max_v * max(v2 + u2, 2 * uv) < (1 << 62)

    a0 = np.empty_like(v_int)
    a1 = np.empty_like(v_int)
    a0[:, 0::2] = v2 * v_int[:, qe[0]] + u2 * v_int[da, ie2[0]]
    a0[:, 1::2] = uv * (v_int[dp1, io1[0]] + v_int[dm1, io2[0]])
    a1[:, 0::2] = v2 * v_int[:, qe[1]] + u2 * v_int[da, ie2[1]]
    a1[:, 1::2] = uv * (v_int[dp1, io1[1]] + v_int[dm1, io2[1]])

    q_r = 10**6
    mx_f = np.maximum(a0, a1).astype(np.float64)
    mn_f = np.minimum(a0, a1).astype(np.float64)
    est = float(
        np.max(
            (mx_f * ((1.0 + (mn_f / mx_f) ** k) ** (1.0 / k)))
            / v_int.astype(np.float64)
        )
    )
    p_r = math.ceil(q_r * est) + 5

    a0_list = a0.ravel().tolist()
    a1_list = a1.ravel().tolist()
    v_list = v_int.ravel().tolist()
    q_r_k = q_r**k
    while True:
        if all(
            q_r_k * (ai**k + bi**k) <= (p_r * vi) ** k
            for ai, bi, vi in zip(a0_list, a1_list, v_list, strict=True)
        ):
            break
        p_r += max(5, p_r // 100000)

    ln2 = flint.arb(2).log()
    lam_root = flint.arb(p_r) / (flint.arb(v2) * flint.arb(q_r))
    f_arb = lam_root.log() / (2 * ln2)
    return f_arb, p_r, q_r, guard_ok


def check_clause_c(chk: Checker, quick: bool) -> None:
    """Verify live zero-float exact integer certifications via clause (c)."""
    ln2 = flint.arb(2).log()
    # Quick cases at d = 6
    for k, zf in ((2, Fraction(13, 10)), (3, Fraction(3, 5))):
        f_arb, p_r, q_r, guard_ok = certify_base2_spectral(6, zf, k)
        z_a = flint.arb(zf.numerator) / flint.arb(zf.denominator)
        # Exact b = 1 rate: A_(k,1)(z) = (1 + z^2)^k + (2z)^k
        a_k1 = (1 + z_a * z_a) ** k + (2 * z_a) ** k
        f_k1 = a_k1.log() / (2 * k * ln2)
        # Universal lower bound max(log_2(1 + z) - (1 - 1/k)/2, (1/2) log_2(1 + z^2))
        f_lb = ((1 + z_a).log() / ln2 - flint.arb(k - 1) / flint.arb(2 * k)).max(
            (1 + z_a * z_a).log() / (2 * ln2)
        )
        chk.check(
            f'Clause (c) d=6 cert (k={k}, z={zf}): guard={guard_ok}, p_R={p_r}, q_R={q_r}',
            guard_ok and bool(f_lb < f_arb < f_k1),
        )

    if not quick:
        # Full-mode d = 8 benchmarks beating direct b = 20 rates
        benchmarks = (
            (2, Fraction(13, 10), flint.arb('0.951645817')),
            (32, Fraction(13, 10), flint.arb('0.718047434')),
        )
        for k, zf, b20_rate in benchmarks:
            f_arb, p_r, _q_r, guard_ok = certify_base2_spectral(8, zf, k)
            f_up = flint.arb(arb_ceil_int(f_arb * UNIT)) / flint.arb(UNIT)
            chk.check(
                f'Clause (c) d=8 cert (k={k}, z={zf}) beats b=20 ({float(f_up.mid()):.9f} < {float(b20_rate.mid()):.9f}, p_R={p_r})',
                guard_ok and bool(f_up < b20_rate),
            )


def main() -> int:
    """Run all L13630 verification checks."""
    parser = evidence_parser(
        'Verify L13630: Base-2 Collatz-Wielandt spectral transfer operator.'
    )
    args = parser.parse_args()
    chk = Checker()
    check_clause_a(chk)
    check_clause_b_contraction(chk)
    check_clause_c(chk, quick=args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
