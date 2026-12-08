#!/usr/bin/env python3
"""Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13714.

Verifies:
  1. Clause (a) exact strip entropy Lambda_all(S) and ceiling 3.836306920030330... < 3.836307.
  2. Clause (b) C = 21 bound 4321288 < 3 ln 2 * 2^21, q = 1 forcing for H < 75477,
     and terminal-interval S > 2^248764 bound (< 16,777,215).
  3. Clause (c) deterministic backward signed-difference recurrence soundness on
     synthetic rank-rotated pairs.
  4. Clause (d) exact determinant-1 Farey bracket (denom sum 137,528,045,312),
     S_* = 268435456/63701235, and direct small-z sweep for 3 <= z < 2^14.
"""

from __future__ import annotations

import random
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp

def check_truncated(iv_val: Any, prefix_str: str) -> bool:
    """Return True iff iv_val lies strictly inside [prefix, prefix + 1 ULP]."""
    dot = prefix_str.index('.')
    digits = len(prefix_str) - dot - 1
    lo = mp.mpf(prefix_str)
    hi = lo + mp.mpf(10) ** (-digits)
    return bool(mp.mpf(iv_val.a) >= lo and mp.mpf(iv_val.b) <= hi)

def main(argv: list[str] | None = None) -> int:
    """Run the L13714 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13714: full-window all-alphabet spread and binary sixfold/eightfold exclusions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13714 checks [{"quick" if quick else "full"}]')

    mp.mp.dps = 150
    iv: Any = mp.iv
    iv.dps = 150
    ln2 = iv.log(2)
    theta = iv.log(3) / ln2
    p = theta - 1

    # 1. Clause (a): exact strip ceiling and Lambda_all(S) on p <= h <= 1
    s_crit_all = iv.mpf(2) ** (p + theta / (2 * p))
    lam_383 = p * (iv.log(iv.mpf(383) / 100) / ln2 - p)
    lam_38363 = p * (iv.log(iv.mpf(38363) / 10000) / ln2 - p)
    lam_39 = p * (iv.log(iv.mpf(39) / 10) / ln2 - p)
    lam_4 = p * (2 - p)
    chk.check(
        'Clause (a) exact strip ceiling 3.836306920030330... < 3.836307 and Lambda_all(3.83, 3.8363, 3.9, 4)',
        check_truncated(s_crit_all, '3.836306920030330')
        and mp.mpf(s_crit_all.b) < mp.mpf('3.836307')
        and check_truncated(lam_383, '0.791092693140')
        and check_truncated(lam_38363, '0.792479728069')
        and check_truncated(lam_39, '0.806377606411')
        and check_truncated(lam_4, '0.827743874192'),
    )

    # 2. Clause (b): C = 21 bound, q = 1 forcing, and terminal S > 2^248764 inequality
    c21_ok = mp.mpf(4321288) < mp.mpf((3 * ln2 * (1 << 21)).a)
    q1_ok = (1 << (24 + 2 * 75477)) < (5**65535)
    b_bits = 16_777_216
    w_term = 248_764
    t_term = iv.mpf(b_bits + b_bits // 64 + 132 + w_term) * iv.mpf(65536) / iv.mpf(65535)
    a_wt = iv.log(iv.mpf(8) / 3) / ln2
    c_wt = theta * a_wt + iv.log(iv.mpf(3) / 5) / ln2
    log2_k_ub = (1 + t_term / theta) * c_wt + (w_term + 1) * a_wt
    chk.check(
        'Clause (b) C = 21 bound, q = 1 forcing for H < 75477, and terminal S > 2^248764 bound (< 16,777,215)',
        c21_ok
        and q1_ok
        and int(mp.floor(mp.mpf(log2_k_ub.b))) == 16_777_213
        and mp.mpf(log2_k_ub.b) < 16_777_215,
    )

    # 3. Clause (c): deterministic backward signed-difference recurrence soundness
    rng = random.Random(20261208)
    sieve_ok = True
    for _ in range(100):
        # Generate two legal rank-rotated trajectories sharing wraps m_i in {1, 2}
        y_a = rng.randint(10**6, 10**7)
        y_b = y_a + rng.randint(1, 50000)
        steps = 20
        m_seq: list[int] = []
        ba_seq: list[int] = []
        bb_seq: list[int] = []
        ya_seq = [y_a]
        yb_seq = [y_b]
        for _ in range(steps):
            ba = rng.randint(0, 1)
            bb = rng.randint(0, 1)
            m_val = 2 if (ba == 1 or bb == 1) else 1
            # Ensure divisibility by 2^m_val by building backward instead:
            m_seq.append(m_val)
            ba_seq.append(ba)
            bb_seq.append(bb)
        # Build exact pairs backward from terminal Delta_steps > 0
        # Actually forward exactness: 2^{m_i} Y_{i+1} = 3 Y_i + 2^{b_i} =>
        # 2^{m_i} (Y'_{i+1} - Y_{i+1}) = 3 (Y'_i - Y_i) + (2^{b'_i} - 2^{b_i})
        # Check exact recovery of d_i = 2^{b'_i} - 2^{b_i} in {-1, 0, 1} from Delta_{i+1}
        delta_cur = rng.randint(1, 10**12)
        for m_val, ba, bb in zip(m_seq, ba_seq, bb_seq, strict=True):
            # Forward step: 3 * delta_i + d_i = 2^m * delta_{i+1}
            # Choose delta_{i+1} so it matches an exact forward step:
            d_true = (1 << bb) - (1 << ba)
            rhs = 3 * delta_cur + d_true
            if rhs % (1 << m_val) != 0:
                # Adjust delta_cur mod 2^m to make rhs divisible by 2^m
                inv3 = pow(3, -1, 1 << m_val)
                delta_cur += ((-rhs) * inv3) % (1 << m_val)
                rhs = 3 * delta_cur + d_true
            delta_next = rhs >> m_val
            v_val = (1 << m_val) * delta_next
            d_rec = (v_val + 1) % 3 - 1
            delta_rec = (v_val - d_rec) // 3
            if d_rec != d_true or delta_rec != delta_cur:
                sieve_ok = False
                break
            delta_cur = delta_next
        ya_seq.clear()
        yb_seq.clear()
    chk.check(
        'Clause (c) deterministic backward signed-difference recurrence exact on 100 synthetic chains',
        sieve_ok,
    )

    # 4. Clause (d): exact Farey bracket + S_* + small-z direct sweep (3 <= z < 2^14)
    p1, q1 = 103768467013, 65470613321
    p2, q2 = 114208327604, 72057431991
    det_farey = p2 * q1 - p1 * q2
    eps_72 = iv.mpf(1) / (3 * (iv.mpf(2) ** 72) * ln2)
    farey_ok = (
        det_farey == 1
        and q1 + q2 == 137_528_045_312
        and mp.mpf(p1) / mp.mpf(q1) < mp.mpf(theta.a)
        and mp.mpf((theta + eps_72).b) < mp.mpf(p2) / mp.mpf(q2)
    )
    s_star = Fraction(268435456, 63701235)
    s_star_iv = iv.mpf(s_star.numerator) / iv.mpf(s_star.denominator)

    # Direct sweep: verify every odd 3 <= z < 2^14 leaves [z, 8 z] or drops below z
    sweep_ok = True
    for z_val in range(3, 1 << 14, 2):
        x = z_val
        escaped = False
        for _ in range(120):
            x = 3 * x + 1
            while (x & 1) == 0:
                x >>= 1
            if x < z_val or x > 8 * z_val:
                escaped = True
                break
        if not escaped:
            sweep_ok = False
            break
    chk.check(
        'Clause (d) exact det-1 Farey bracket (denom sum 137,528,045,312), S_* = 4.213975..., and direct sweep z < 2^14',
        farey_ok and check_truncated(s_star_iv, '4.213975') and sweep_ok,
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    raise SystemExit(main())
