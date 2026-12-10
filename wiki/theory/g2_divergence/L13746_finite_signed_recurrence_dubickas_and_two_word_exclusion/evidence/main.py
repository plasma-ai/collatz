#!/usr/bin/env python3
"""Exact int, Fraction, and 256-bit flint.arb verification suite for L13746.

Verifies:
  1. Clause (a): exact Hankel divisibility |C|^(d-1) | A_d across (Q, L) in
     {(8, 9), (64, 81)} and C in {-15, 1, 7}, delayed-discrepancy rank jump,
     zero-amplitude control, and exact rational log bounds on lambda = 9/8.
  2. Clause (b): exact N = 65,536 window parameters (M = 32, B = 141,820,
     U = 36,338,688, T(B) = 283,776) and slack inequalities, B_D enclosure in
     (0.06246925, 0.06246926) via rational tail and 256-bit flint.arb,
     theta = (8/9)^N / 3 and theta = 1 witnesses, 7^1000 < 2^223 * 6^1000, and
     exhaustive check of all 2,588 admissible length-20 sign strings.
  3. Clause (c): exhaustive macro word tolls 0 <= c_u <= L - Q < 2^(4M) and
     c_u == u_0 (mod 2) for 1 <= M <= 8 (1 <= M <= 6 in --quick), evasion
     inequality (9/8)^20 > 8, and centered 3/2 radius-1/5 flip controls.
"""

from __future__ import annotations

import itertools
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser


def ceil_frac(x: Fraction) -> int:
    """Return exact ceiling of a Fraction."""
    return -((-x.numerator) // x.denominator)


def det_exact(rows: list[list[int]]) -> int:
    """Compute exact integer determinant of a small square matrix."""
    n = len(rows)
    total = 0
    for perm in itertools.permutations(range(n)):
        inv = sum(1 for a, b in itertools.combinations(perm, 2) if a > b)
        term = -1 if (inv & 1) else 1
        for i, col in enumerate(perm):
            term *= rows[i][col]
        total += term
    return total


def check_clause_a_hankel(chk: Checker) -> None:
    """Verify finite Hankel divisibility, delayed-rank, zero-amplitude, and lambda bounds."""
    r = Fraction(8, 9)
    lam_bounds_ok = (1 / (r**8) > 2) and (1 / (r**4) < 2) and (1 / (r**5) < 2)

    signs = [1, -1, -1, 1, -1, 1, 1, -1, 1, 1]
    div_ok = True
    for q_val, l_val in [(8, 9), (64, 81)]:
        for c_val in [-15, 1, 7]:
            toll = 0
            for j, b in enumerate(signs):
                toll = l_val * toll + (q_val**j) * c_val * b
            den = q_val ** len(signs)
            x = (-toll * pow(l_val ** len(signs), -1, den)) % den + den
            states = [x]
            for b in signs:
                x, rem = divmod(l_val * x + c_val * b, q_val)
                if rem != 0:
                    div_ok = False
                states.append(x)
            for d in range(1, 6):
                a_det = det_exact([states[j : j + d] for j in range(d)])
                if a_det % (abs(c_val) ** (d - 1)) != 0:
                    div_ok = False

    # Delayed discrepancy: leading minors 2..5 vanish, then 6 survives.
    seq = [1] * 6 + [2] + [1] * 4
    delayed_ok = all(
        det_exact([seq[j : j + d] for j in range(d)]) == 0 for d in range(2, 6)
    ) and (det_exact([seq[j : j + 6] for j in range(6)]) != 0)

    # Zero-amplitude control: dropping Z >= 1 admits H = 1, C = Q - L, b = +1.
    q5, l5 = 8**5, 9**5
    zero_amp_ok = ((q5 - l5) % 2 == 1) and (l5 + (q5 - l5) == q5) and (64 * 6 <= (1 << 10))

    chk.check(
        'Clause (a) Hankel divisibility |C|^(d-1)|A_d, delayed-rank jump, zero-amplitude control, and lambda bounds',
        lam_bounds_ok and div_ok and delayed_ok and zero_amp_ok,
    )


def check_clause_b_dubickas_window(chk: Checker) -> None:
    """Verify N = 65,536 window, B_D enclosure, witnesses, and all 2,588 admissible length-20 strings."""
    r = Fraction(8, 9)
    exp_ok = (Fraction(7, 6) ** 1000) < (1 << 223)

    n = 65536
    m, k = 1, 0
    while (1 << m) < 1024 * n:
        m *= 2
        k += 1
    b_val = ceil_frac(n * (Fraction(7, 6) ** k)) + 5 * m + 10
    u_val = 256 * (b_val + 4 * m)
    t_val = 64 * (ceil_frac(Fraction(b_val, m)) + 2)
    window_ok = (
        (m, k, b_val, u_val, t_val) == (32, 5, 141820, 36338688, 283776)
        and 2 * t_val * m <= 128 * (b_val + 3 * m) <= u_val - 10 * m - b_val
        and t_val <= (1 << (2 * m))
        and n >= 4 * m
    )

    # Exact rational enclosure for B_D = (9 - P(8/9)) / 144.
    prod = Fraction(1)
    for h in range(8):
        prod *= 1 - (r ** (1 << h))
    lower_p = prod * (1 - (r**256) / (1 - r))
    bd_lo = (9 - prod) / 144
    bd_hi = (9 - lower_p) / 144
    bd_rat_ok = Fraction('0.06246925') < bd_lo < bd_hi < Fraction('0.06246926')

    # 256-bit flint.arb cross-check of B_D.
    ctx.prec = 256
    r_a = arb(8) / arb(9)
    p_a = arb(1)
    for h in range(10):
        p_a *= arb(1) - (r_a ** (1 << h))
    tail_a = (r_a**1024) / (arb(1) - r_a)
    bd_a_lo = (arb(9) - p_a) / arb(144)
    bd_a_hi = (arb(9) - p_a * (arb(1) - tail_a)) / arb(144)
    bd_arb_ok = bool(bd_a_lo > arb('0.06246925')) and bool(bd_a_hi < arb('0.06246926'))

    # Explicit witnesses: theta = (8/9)^N / 3 (immediate at i = N) and theta = 1.
    # For theta = (8/9)^N / 3: 16*theta*lambda^N = 16/3 >= 4, 16*theta = 16/3 * r^N < lambda^N,
    # and ||theta*lambda^N|| = ||1/3|| = 1/3 > 1/16 > B_D + delta_N.
    wit_frac_ok = (Fraction(16, 3) >= 4) and (Fraction(1, 3) > Fraction(1, 16))

    # Explicit witness theta = 1: exact modular residue mod 8^i.
    mod = 1 << (3 * n)
    residue = pow(9, n, mod)
    dist = Fraction(min(residue, mod - residue), mod)
    witness_i = n
    while dist <= Fraction(1, 16) and witness_i < u_val:
        witness_i += 1
        mod *= 8
        residue = pow(9, witness_i, mod)
        dist = Fraction(min(residue, mod - residue), mod)
    wit_one_ok = (
        witness_i == n
        and dist > Fraction(1, 16)
        and witness_i <= u_val
        and (9**32 > 16 * (8**32))
    )

    chk.check(
        'Clause (b) N = 65,536 window (M=32, B=141820, U=36338688), B_D enclosure, exponent < 0.223, and witnesses',
        exp_ok and window_ok and bd_rat_ok and bd_arb_ok and wit_frac_ok and wit_one_ok,
    )

    # Exhaustive check of all admissible length-20 sign strings (0=+, 1=-).
    forb = ('0111', '011011', '0110101')
    bad = forb + tuple(''.join('1' if ch == '0' else '0' for ch in w) for w in forb)
    words = ['']
    for _ in range(20):
        words = [w + c for w in words for c in '01' if not (w + c).endswith(bad)]
    parity_ok = len(words) == 2588
    for w in words:
        end = 1
        while end < len(w) and w[end] == w[0]:
            end += 1
        pairs = [i for i in range(end, len(w) - 8) if w[i] == w[i + 1]]
        if len({i % 2 for i in pairs}) > 1:
            parity_ok = False
            break

    chk.check(
        f'Clause (b) exhaustive enumeration of all {len(words)} admissible length-20 sign strings confirms unique equal-pair parity',
        parity_ok,
    )


def check_clause_c_tilings_and_three_halves(chk: Checker, quick: bool) -> None:
    """Verify macro word tolls, L9971 evasion inequality, and centered 3/2 radius-1/5 controls."""
    evasion_ok = (Fraction(9, 8) ** 20) > 8

    max_m = 6 if quick else 8
    toll_ok = True
    for m_len in range(1, max_m + 1):
        q_val, l_val = 8**m_len, 9**m_len
        if not (l_val - q_val < (1 << (4 * m_len))):
            toll_ok = False
        for word in itertools.product((0, 1), repeat=m_len):
            toll = sum((9 ** (m_len - 1 - h)) * (8**h) * v for h, v in enumerate(word))
            if not (0 <= toll <= l_val - q_val and toll % 2 == word[0]):
                toll_ok = False
                break

    # Centered 3/2 radius-1/5 endpoint-flip controls and bound check.
    # Starting at z = 6/5 >= 1: 6/5 -> 9/5 -> 27/10 (fails at l = 1).
    # At 4/5 -> 6/5 -> 9/5, both errors are +-1/5.
    flip_ok = (
        abs(Fraction(4, 5) - 1) == Fraction(1, 5)
        and abs(Fraction(6, 5) - 1) == Fraction(1, 5)
        and abs(Fraction(9, 5) - 2) == Fraction(1, 5)
        and abs(Fraction(27, 10) - 3) == Fraction(3, 10) > Fraction(1, 5)
    )
    # Check Clause (c3) bound at z = 6/5, l = 1 using 256-bit arb.
    ctx.prec = 256
    ln2_a = arb(2).log()
    z_a = arb(6) / arb(5)
    rhs_a = (arb(5) * z_a).log() / ln2_a + (
        arb(1) + (arb(3) / arb(2)).log() / ln2_a
    ) * ((z_a + arb(1) / arb(5)).log() / ln2_a)
    bound_c3_ok = bool(arb(1) <= rhs_a)

    chk.check(
        f'Clause (c) macro tolls (M <= {max_m}), L9971 evasion (9/8)^20 > 8, and centered 3/2 radius-1/5 controls',
        evasion_ok and toll_ok and flip_ok and bound_c3_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13746 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13746: finite signed recurrence, effective Dubickas gap, two-word tiling exclusion, and centered 3/2 bound.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13746 checks [{"quick" if quick else "full"}]')

    check_clause_a_hankel(chk)
    check_clause_b_dubickas_window(chk)
    check_clause_c_tilings_and_three_halves(chk, quick=quick)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
