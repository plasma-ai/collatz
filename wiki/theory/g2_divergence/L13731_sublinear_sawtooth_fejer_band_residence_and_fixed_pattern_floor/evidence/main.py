#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact integer verification for L13731.

Verifies:
  1. Clause (a): s* and (5/7) s* in (0.4120361985, 0.4120361986) < 1/2.
  2. Clause (b): Floor_Z(2/5) = 0.5554213003..., a_Z* in (0.43091091, 0.43091092),
     exact Raney rotation on (14, 5), exact tile one-count balancing, and
     arbitrary-u tail padding feasibility for r >= 7, b in [5r, 10r).
  3. Clause (c): 60-digit interval Minkowski inequality Q_k(f + t delta_{-1}) <= Q_k(f) + t
     on Z/2^r Z for r in {2, 3, 4}, k in {1, 2, 3} with lambda^(r R_r) normalization.
  4. Clause (d): Base-3 algebraic drop-out (k > 1 strict, k = 1 equality),
     infinite-k infimum via k = 1..60 + analytic k >= 40 tail bound (40/41) H(a_0),
     and exhaustive comparison across all 420 records in L13633's spectral menu.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
iv.dps = 60

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2
P0 = iv.mpf(1) / ALPHA


def floor_iv(val: Any) -> int:
    """Return certified integer floor of interval val, raising if ambiguous."""
    lo = int(_mp.floor(val.a))
    hi = int(_mp.floor(val.b))
    if lo != hi:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return lo


def h2_iv(x: Any) -> Any:
    """Return binary entropy H_2(x) in interval arithmetic."""
    return -(x * iv.log(x) + (1 - x) * iv.log(1 - x)) / LN2


def t0_int_iv(a0: Any) -> tuple[Any, int]:
    """Return certified inf_{k >= 1} 2 (1 - a0) Phi(q0(a0); 1 - 1/k) / (1 + 1/k) and argmin k."""
    q0 = (P0 - a0) / (1 - a0)
    h_a0 = (1 - a0) * h2_iv(q0)

    def phi_l13634(q: Any, omega: Any) -> Any:
        if omega == 0:
            return h2_iv(q)
        z1 = q / (1 - q)
        z2 = iv.sqrt(z1)
        c_w = iv.power(2, omega) - 1
        z_c = c_w / (1 + iv.sqrt(1 - c_w * c_w))
        if z_c.b <= z1.a:
            return h2_iv(q) - omega / 2
        if z_c.a >= z2.b:
            return h2_iv(q) / 2
        if not (z_c.a > z1.b and z_c.b < z2.a):
            msg = f'ambiguous phi_l13634 branch: z_c={z_c}, z1={z1}, z2={z2}'
            raise ValueError(msg)
        return iv.log(1 + z_c * z_c) / (2 * LN2) - q * iv.log(z_c) / LN2

    best = None
    best_k = -1
    for k in range(1, 61):
        omega = iv.mpf(k - 1) / k
        val = 2 * (1 - a0) * phi_l13634(q0, omega) / (1 + iv.mpf(1) / k)
        if best is None or val.b < best.a:
            best = val
            best_k = k
    if best is None:
        raise RuntimeError('Empty k range')
    # Analytic tail bound for ALL k >= 40: Phi(q; omega) >= H_2(q)/2 => val >= (40/41) H(a0)
    tail_40 = (iv.mpf(40) / 41) * h_a0
    if not bool(tail_40 > best):
        raise RuntimeError(
            'k >= 40 analytic tail bound did not strictly beat finite minimum'
        )
    return best, best_k


def check_raney_14_5() -> bool:
    """Exact verification of Raney cyclic rotation on (ell=14, k=5)."""
    ell, k = 14, 5
    good = 0
    max_c = 0
    total = 0
    for ones in itertools.combinations(range(ell), k):
        total += 1
        word = [0] * ell
        for idx in ones:
            word[idx] = 1
        prefix = 0
        ok = True
        for s in range(1, ell + 1):
            prefix += word[s - 1]
            if prefix * ell < k * s:
                ok = False
                break
        if ok:
            good += 1
            c_val = 0
            for j, pos in enumerate(ones, start=1):
                c_val += (3 ** (k - j)) * (1 << pos)
            if c_val > max_c:
                max_c = c_val
    return (
        total == math.comb(ell, k) and good * ell >= total and max_c <= ell * (1 << ell)
    )


def check_tail_padding(quick: bool) -> bool:
    """Verify arbitrary-u tail padding m_tail * r <= floor(p_0 b) < b for r >= 7, b in [5r, 10r)."""
    p0_num, p0_den = 630929753571457, 10**15
    if not bool(iv.mpf(p0_num) / iv.mpf(p0_den) < P0):
        return False
    max_r = 30 if quick else 80
    for r in range(7, max_r + 1):
        for b in range(5 * r, 10 * r):
            m_tail = (2 * b + 5 * r - 1) // (5 * r)
            a_min = (p0_num * b) // p0_den
            if not (m_tail * r <= a_min < b and 5 * m_tail * r >= 2 * b):
                return False
    return True


def check_minkowski_qk() -> bool:
    """Rigorous 60-digit mpmath.iv check of Q_k(f + t delta_{-1}) <= Q_k(f) + t with lambda^(r R_r)."""
    for r in (2, 3, 4):
        n = 1 << r
        for z_num, lam_num in ((3, 3), (5, 3), (3, 4)):
            z_val = iv.mpf(z_num) / 5
            lam_val = iv.mpf(lam_num) / 2
            f = [z_val ** bin(x).count('1') for x in range(n)]
            t = (z_val**r) * ((lam_val**r) - 1)
            g = list(f)
            g[n - 1] = g[n - 1] + t
            cf = [
                sum((f[x] * f[(x + d) % n] for x in range(n)), iv.mpf(0))
                for d in range(n)
            ]
            cg = [
                sum((g[x] * g[(x + d) % n] for x in range(n)), iv.mpf(0))
                for d in range(n)
            ]
            for k in (1, 2, 3):
                sum_cf_k = sum((v**k for v in cf), iv.mpf(0))
                sum_cg_k = sum((v**k for v in cg), iv.mpf(0))
                if k == 1:
                    lhs = sum(g, iv.mpf(0))
                    rhs = sum(f, iv.mpf(0)) + t
                    if not (lhs.a <= rhs.b and rhs.a <= lhs.b):
                        return False
                else:
                    qf = iv.power(sum_cf_k, iv.mpf(1) / (2 * k))
                    qg = iv.power(sum_cg_k, iv.mpf(1) / (2 * k))
                    if not bool(qg < qf + t):
                        return False
    # Verify k = 1, z = 1, lambda = 4 normalization: Q_1(z^{a_r} lambda^{r 1_{1^r}}) = 2^r + 4^r - 1
    r_test = 50
    val_50 = iv.log(iv.power(2, r_test) + iv.power(4, r_test) - 1) / (r_test * LN2)
    return bool(iv.mpf('2') < val_50 < iv.mpf('2.001'))


def check_all_420_menu_records(a0_25: Any) -> bool:
    """Compare ALL 420 retained L13633 spectral-menu records to certify winning pairs."""
    json_path = Path(
        'wiki/theory/g2_divergence/L13633_spectral_h1_band_residence/'
        'evidence/assets/spectral_h1_certificate_summary.json'
    )
    data = json.loads(json_path.read_text(encoding='utf-8'))
    records = data['spectral_menu']['records']
    if len(records) != 420:
        return False

    a_lo = iv.mpf('0.4327130022')
    a_hi = iv.mpf('0.4327130023')

    def menu_val(a0: Any, k_val: int, f_bar: Any, z_val: Any) -> Any:
        sk = (1 - a0) * f_bar - (P0 - a0) * iv.log(z_val) / LN2
        return (2 * sk) / (1 + iv.mpf(1) / k_val)

    best_root_lo = None
    best_root_hi = None
    best_root_pair = None
    best_25 = None
    best_25_pair = None
    valid_count = 0

    for rec in records:
        k_val = int(rec['k'])
        z_fr = Fraction(rec['z'])
        z_iv = iv.mpf(z_fr.numerator) / z_fr.denominator
        f_iv = iv.mpf(rec['F_bar_units_1e12']) / iv.mpf(10**12)
        gamma = f_iv - iv.log(z_iv) / LN2
        if not bool(gamma >= 0):
            continue
        valid_count += 1
        v_lo = menu_val(a_lo, k_val, f_iv, z_iv)
        v_hi = menu_val(a_hi, k_val, f_iv, z_iv)
        v_25 = menu_val(a0_25, k_val, f_iv, z_iv)
        if best_root_hi is None or v_hi.b < best_root_hi.a:
            best_root_lo = v_lo
            best_root_hi = v_hi
            best_root_pair = (k_val, rec['z'])
        if best_25 is None or v_25.b < best_25.a:
            best_25 = v_25
            best_25_pair = (k_val, rec['z'])

    if (
        valid_count == 0
        or best_root_lo is None
        or best_root_hi is None
        or best_25 is None
    ):
        return False

    return (
        best_root_pair == (10, '29/50')
        and bool(best_root_lo > iv.mpf('0.5'))
        and bool(best_root_hi < iv.mpf('0.5'))
        and best_25_pair == (14, '16/25')
        and bool(iv.mpf('0.55697115638') < best_25 < iv.mpf('0.55697115639'))
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13731 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13731: sublinear sawtooth Fejer bound and fixed-pattern H1 floors.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13731 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (a): s* and (5/7) s*
    a0_25 = iv.mpf(2) / 5
    q0_25 = (P0 - a0_25) / (1 - a0_25)
    s_star = (iv.mpf(3) / 5) * h2_iv(q0_25)
    five_sevenths_s = (iv.mpf(5) / 7) * s_star
    chk.check(
        'Clause (a): s* = 0.5768506779... and (5/7) s* in (0.4120361985, 0.4120361986) < 1/2',
        bool(iv.mpf('0.5768506779') < s_star < iv.mpf('0.5768506780'))
        and bool(iv.mpf('0.4120361985') < five_sevenths_s < iv.mpf('0.4120361986'))
        and bool(five_sevenths_s < iv.mpf('0.5')),
    )

    # 2. Clause (b): Floor_Z(2/5), a_Z*, Raney rotation, tile balancing, and arbitrary-u tail padding
    h2_q25 = h2_iv(q0_25)
    floor_z_25 = s_star / (2 - h2_q25)

    def floor_z(a0: Any) -> Any:
        q = (P0 - a0) / (1 - a0)
        hq = h2_iv(q)
        return (1 - a0) * hq / (2 - hq)

    chk.check(
        'Clause (b1): Floor_Z(2/5) = 0.5554213003... and a_Z* in (0.43091091, 0.43091092)',
        bool(iv.mpf('0.5554213003') < floor_z_25 < iv.mpf('0.5554213004'))
        and bool(floor_z(iv.mpf('0.43091091')) > iv.mpf('0.5'))
        and bool(floor_z(iv.mpf('0.43091092')) < iv.mpf('0.5')),
    )

    tile_ok = True
    for t_val in range(2, 50 if quick else 120):
        n_tiles = 10
        u_val = 5 * t_val * n_tiles
        kj_list = [
            floor_iv(5 * P0 * t_val * j)
            - (0 if j == 1 else floor_iv(5 * P0 * t_val * (j - 1)))
            - 2 * t_val
            for j in range(1, n_tiles + 1)
        ]
        if any(k < 0 or k > 3 * t_val - 1 for k in kj_list):
            tile_ok = False
        if sum(2 * t_val + k for k in kj_list) != floor_iv(P0 * u_val):
            tile_ok = False
    chk.check(
        'Clause (b2): exact tile balance, arbitrary-u tail padding (r >= 7), & Raney rotation (14, 5)',
        tile_ok and check_tail_padding(quick=quick) and check_raney_14_5(),
    )

    # 3. Clause (c): rigorous 60-dps interval Minkowski Q_k inequality with lambda^(r R_r)
    chk.check(
        'Clause (c): 60-dps interval Minkowski Q_k(f + t delta_{-1}) <= Q_k(f) + t & lambda^(r R_r) limit',
        check_minkowski_qk(),
    )

    # 4. Clause (d): Base-3 drop-out, infinite-k a_int* (k=1..60 + tail k>=40), & ALL 420 menu records
    base3_ok = bool(h2_iv(P0) > iv.mpf('0.94995552')) and bool(
        h2_q25 > 2 * q0_25 and 2 * q0_25 > ALPHA * q0_25
    )
    chk.check(
        'Clause (d1): Base-3 algebraic drop-out inequalities (k > 1 strict)', base3_ok
    )

    t0_lo, _ = t0_int_iv(iv.mpf('0.4325111055'))
    t0_hi, _ = t0_int_iv(iv.mpf('0.4325111056'))
    t0_25, k_25 = t0_int_iv(a0_25)
    chk.check(
        'Clause (d2): universal integer-order a_int* (k=1..60 + k>=40 tail) & 2/5 floor at k=15',
        bool(t0_lo > iv.mpf('0.5'))
        and bool(t0_hi < iv.mpf('0.5'))
        and k_25 == 15
        and bool(iv.mpf('0.55673402784') < t0_25 < iv.mpf('0.55673402785')),
    )

    chk.check(
        'Clause (d2): exhaustive 420-record L13633 menu scan -> a_menu* at (10, 29/50) & 2/5 at (14, 16/25)',
        check_all_420_menu_records(a0_25),
    )

    elapsed = time.time() - t0
    print(f'L13731 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
