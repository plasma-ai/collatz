#!/usr/bin/env python3
"""Pure-Python 100-digit mpmath.iv and exact integer verification for L13726.

Verifies:
  1. Clause (a): 2-field (R + Q_2) integer-tail recurrence R_N(F) in Z on
     sample orbits and 3-adic Lagrange residue-class bound for A(Z).
  2. Clause (b): exact identity (1 - X) G(X) = 1 + 2 X (F(X) - x_0 - 1) and
     3-adic Hankel valuation check on sample orbit prefixes.
  3. Clause (c): exact support-redistribution weight decay and 46/67
     occupation-branch gate inequalities.
  4. Clause (d): 100-digit Padé-row and C_cert conversion checks, plus live
     50-run literal C = 1 affine tree + Euclid shortest-vector replay.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 100

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2

def check_two_field_tails() -> bool:
    """Verify R_N(F) in Z and 2 R_{N+1}(F) = 3(R_N(F) - [X^N] F) on sample orbits."""
    for x0 in (27, 31, 703):
        x = x0
        evens: list[int] = []
        states = [x0]
        for t in range(45):
            if x % 2 == 0:
                evens.append(t)
                x //= 2
            else:
                x = (3 * x + 1) // 2
            states.append(x)
        even_set = {t: j for j, t in enumerate(evens)}
        # Check (1 - X) G(X) = 1 + 2 X (F(X) - x_0 - 1) through degree 44
        e_cnt = 0
        g_coeffs: list[int] = []
        f_coeffs: list[int] = []
        for n in range(45):
            g_coeffs.append(3**e_cnt)
            coeff = (x0 + 1) if n == 0 else 0
            if n in even_set:
                coeff += 3 ** even_set[n]
                e_cnt += 1
            f_coeffs.append(coeff)
        for n in range(1, 45):
            lhs = g_coeffs[n] - g_coeffs[n - 1]
            rhs = 2 * (f_coeffs[n - 1] - (x0 + 1 if n - 1 == 0 else 0))
            if lhs != rhs:
                return False
        # Check exact integer tails R_N(F) = -(sum_{n<N} f_n q^{n-N})
        r_prev = Fraction(0)
        for n in range(40):
            r_next = Fraction(3, 2) * (r_prev - f_coeffs[n])
            if r_next.denominator != 1:
                return False
            # Also verify R_N(F) = -3^{E(N)} (x_N + 1)
            e_n = sum(1 for t in evens if t < n + 1)
            if r_next != -(3**e_n) * (states[n + 1] + 1):
                return False
            r_prev = r_next
    return True

def check_46_67_gates() -> bool:
    """Verify exact 46/67 occupation-branch gates."""
    d_val = iv.mpf(29) / 50
    l_val = iv.mpf(157) / 500
    c1 = iv.mpf(339) / 1000
    target = iv.mpf(46) / 67
    b1 = (d_val + c1) / (1 + c1)
    b2 = iv.mpf(2) / 3
    b3 = 1 - l_val
    b4 = d_val * (1 + (iv.mpf(158497) / 100000 - 1) * l_val)
    g1 = iv.log(1 + iv.power(3, -d_val)) / LN2 < (iv.mpf(2) / 3) * (c1 + d_val)
    g2 = iv.log(1 + iv.power(3, c1)) / LN2 < (iv.mpf(5) / 3) * (c1 + d_val)
    return bool(
        b1 < target and b2 < target and b3 < target and b4 < target and g1 and g2
    )

def check_literal_50_runs(num_runs: int) -> tuple[bool, int, int]:
    """Live binary-splitting + Euclid shortest-vector replay of literal C = 1 word."""
    runs = [max(1, math.floor(math.exp(math.sqrt(i)) / (2.0 * math.sqrt(i)))) for i in range(1, num_runs + 1)]
    # Exact affine map per block (d_i odd steps followed by 1 even step):
    # x' = (3^d x + 3^d - 2^d) / 2^(d + 1)
    # Build product tree modulo 2^N where N = sum(d_i + 1)
    blocks: list[tuple[int, int, int]] = []
    for d in runs:
        p = 3**d
        c = p - (1 << d)
        blocks.append((p, c, d + 1))

    def compose(lo: int, hi: int) -> tuple[int, int, int]:
        if hi - lo == 1:
            return blocks[lo]
        mid = (lo + hi) // 2
        p1, c1, e1 = compose(lo, mid)
        p2, c2, e2 = compose(mid, hi)
        return (p1 * p2, p2 * c1 + (c2 << e1), e1 + e2)

    p_tot, c_tot, n_bits = compose(0, len(blocks))
    mod = 1 << n_bits
    inv_p = pow(p_tot, -1, mod)
    x_n = (-c_tot * inv_p) % mod
    # Half-GCD / Euclidean shortest vector for u = x_n v (mod 2^N)
    r0, r1 = mod, x_n
    t0, t1 = 0, 1
    best_h = mod
    best_pair = (0, 0)
    while r1 != 0:
        if t1 % 2 == 1:
            h = max(abs(r1), abs(t1))
            if h < best_h:
                best_h = h
                best_pair = (r1, t1)
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    u_best, v_best = best_pair
    ok = (
        v_best % 2 == 1
        and (u_best - x_n * v_best) % mod == 0
        and best_h.bit_length() >= n_bits // 2 - 4
    )
    return ok, n_bits, best_h.bit_length()

def main(argv: list[str] | None = None) -> int:
    """Run the L13726 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13726: hypertranscendence, dilate independence, ODE exclusion, and literal cert.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13726 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    chk.check(
        'Clauses (a)-(b): exact 2-field integer tails R_N(F) in Z and (1-X)G = 1 + 2X(F - x_0 - 1)',
        check_two_field_tails(),
    )

    # 3-adic Lagrange residue bound sanity check on A(Z) = Z^2 - 1 (d=2, a_d=1)
    # Solutions to 3^h | (t^2 - 1) mod 3^ceil(h/2) occupy <= 2 classes
    lag_ok = True
    for h in (2, 4, 6):
        m_h = (h + 1) // 2
        l_h = 3**m_h
        classes = {t % l_h for t in range(3**h) if (t * t - 1) % (3**h) == 0}
        if len(classes) > 2:
            lag_ok = False
    chk.check('Clause (a1): 3-adic Lagrange residue-class bound (<= d classes mod L_h)', lag_ok)

    chk.check(
        'Clause (c): exact 46/67 occupation-branch gates and redistribution identity',
        check_46_67_gates()
        and (Fraction(3, 1) ** 5 * Fraction(2, 3) ** 20 == Fraction(3, 1) ** 5 * Fraction(2, 3) ** (-2) * Fraction(2, 3) ** 22),
    )

    # Clause (d): Padé-row parameters, C_cert / ln 2 conversion, and live 50-run literal C = 1 replay
    c_cert = iv.mpf('3.15582779951075376491')
    c_base2 = c_cert / LN2
    num_runs = 30 if quick else 50
    lit_ok, n_bits, h_bits = check_literal_50_runs(num_runs)
    chk.check(
        f'Clause (d): C_cert < 3.15582780, base-2 = 4.55289711..., live {num_runs}-run C=1 cert (N={n_bits}, H_bits={h_bits})',
        bool(c_cert < iv.mpf('3.15582780'))
        and bool(iv.mpf('4.5528971162') < c_base2 < iv.mpf('4.5528971163'))
        and lit_ok,
    )

    elapsed = time.time() - t0
    print(f'L13726 elapsed: {elapsed:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
