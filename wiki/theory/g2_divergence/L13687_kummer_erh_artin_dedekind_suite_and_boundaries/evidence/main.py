#!/usr/bin/env python3
"""Exact integer, Fraction, prime-order, and character-orthogonality checks for L13687.

Verifies:
  1. Artin constant A, index-2 density (3/4)A = (1/2)A (7 mod 8) + (1/4)A (1 mod 8),
     and exact Hasse 2-adic valuation partition (7/24, 7/24, 1/3, 1/24, 1/48).
  2. Family III single conjugacy class C, exact Fraction inclusion-exclusion
     identity, empirical prime densities, and witness p = 1871.
  3. L73(vi) unimodular parity fence on log_2 3 convergents, pinned rung
     (19, 12) (7153 = 23 * 311), and prime divisors of 2^149 - 3^94.
  4. Universal U(y) >= 1 character-sum orthogonality barrier and exact
     Parseval verification over all 8 Dirichlet characters mod D = 15.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def sieve_primes(limit: int) -> list[int]:
    """Return all primes up to limit via bytearray sieve."""
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for i_val in range(2, math.isqrt(limit) + 1):
        if sieve[i_val]:
            sieve[i_val * i_val : limit + 1 : i_val] = b'\x00' * len(
                sieve[i_val * i_val : limit + 1 : i_val]
            )
    return [i_val for i_val in range(2, limit + 1) if sieve[i_val]]


def mult_order(a_val: int, p_val: int) -> int:
    """Compute multiplicative order of a_val modulo prime p_val."""
    n_val = p_val - 1
    facs: list[int] = []
    d_val = 2
    temp = n_val
    while d_val * d_val <= temp:
        if temp % d_val == 0:
            facs.append(d_val)
            while temp % d_val == 0:
                temp //= d_val
        d_val += 1
    if temp > 1:
        facs.append(temp)
    ord_val = n_val
    for q_val in facs:
        while ord_val % q_val == 0 and pow(a_val, ord_val // q_val, p_val) == 1:
            ord_val //= q_val
    return ord_val


def main(argv: list[str] | None = None) -> int:
    """Run the L13687 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13687: Kummer-ERH Artin-Dedekind suite, Hasse partition, and four sharp boundaries.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    sieve_limit = 50_000 if quick else 300_000
    tol = Fraction(2, 100) if quick else Fraction(1, 100)
    tol_arb = arb(tol.numerator) / tol.denominator
    print(f'L13687 checks [{"quick" if quick else "full"}] (primes <= {sieve_limit})')

    primes_all = sieve_primes(sieve_limit)
    odd_primes = [p_val for p_val in primes_all if p_val >= 3]
    n_p = len(odd_primes)

    # 1. Artin constant, index-2 split, and Hasse 2-adic valuation partition
    artin_a = arb(1)
    for q_val in primes_all[: min(5000, len(primes_all))]:
        artin_a *= 1 - arb(1) / (q_val * (q_val - 1))
    chk.check(
        'Clause (b1) Artin constant A in (0.3739, 0.3740)',
        bool(abs(artin_a - arb(3739558136) / 10**10) < arb(1) / 10**4),
    )

    c_a2 = 0
    c_i2 = 0
    c_i2_7 = 0
    c_i2_1 = 0
    c_even = 0
    i2_parity_ok = True
    v2_ord_counts: dict[int, int] = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}
    c_5mod8_k1 = 0

    for p_val in odd_primes:
        ord_p = mult_order(2, p_val)
        idx = (p_val - 1) // ord_p
        v2o = 0
        tmp_o = ord_p
        while tmp_o % 2 == 0:
            tmp_o //= 2
            v2o += 1
        if v2o in v2_ord_counts:
            v2_ord_counts[v2o] += 1
        if p_val % 8 == 5 and v2o == 1:
            c_5mod8_k1 += 1
        if ord_p % 2 == 0:
            c_even += 1
        if idx == 1:
            c_a2 += 1
        elif idx == 2:
            c_i2 += 1
            if p_val % 8 == 7:
                c_i2_7 += 1
                if ord_p % 2 != 1:
                    i2_parity_ok = False
            elif p_val % 8 == 1:
                c_i2_1 += 1
                if ord_p % 2 != 0:
                    i2_parity_ok = False
            else:
                i2_parity_ok = False

    chk.check(
        'Clause (b1)/(b4) I_2 residue/order parity exact (7 mod 8 odd, 1 mod 8 even) and 0 primes 5 mod 8 at k=1',
        i2_parity_ok and c_5mod8_k1 == 0,
    )

    hasse_expected = {
        0: Fraction(7, 24),
        1: Fraction(7, 24),
        2: Fraction(1, 3),
        3: Fraction(1, 24),
        4: Fraction(1, 48),
    }
    hasse_ok = all(
        abs(Fraction(v2_ord_counts[k_v], n_p) - exp_d) < tol
        for k_v, exp_d in hasse_expected.items()
    )
    chk.check(
        'Clause (b4) empirical Hasse partition matches (7/24, 7/24, 1/3, 1/24, 1/48)',
        hasse_ok and abs(Fraction(c_even, n_p) - Fraction(17, 24)) < tol,
    )

    thin_share = (artin_a / 2) / (arb(7) / 24)
    chk.check(
        'Clause (b1) empirical A_2, I_2 = (3/4)A = A/2 + A/4, and thin-wall share ~ 64.1%',
        bool(abs(arb(c_a2) / n_p - artin_a) < tol_arb)
        and bool(abs(arb(c_i2) / n_p - (arb(3) / 4) * artin_a) < tol_arb)
        and bool(abs(arb(c_i2_7) / n_p - artin_a / 2) < tol_arb)
        and bool(abs(arb(c_i2_1) / n_p - artin_a / 4) < tol_arb)
        and bool(arb(64) / 100 < thin_share)
        and bool(thin_share < arb(642) / 1000),
    )

    # 2. Family III single conjugacy class (via explicit semidirect-product conjugation),
    # inclusion-exclusion, and empirical densities
    conj_ok = True
    for ell, exp_e in ((3, 1), (3, 2), (5, 1)):
        mod_le = ell**exp_e
        units_le = [u_v for u_v in range(1, mod_le) if math.gcd(u_v, ell) == 1]

        def g_mul(
            g1: tuple[int, int, int],
            g2: tuple[int, int, int],
            m_mod: int = mod_le,
        ) -> tuple[int, int, int]:
            x1, y1, u1 = g1
            x2, y2, u2 = g2
            return ((x1 + u1 * x2) % m_mod, (y1 + u1 * y2) % m_mod, (u1 * u2) % m_mod)

        def g_inv(
            g1: tuple[int, int, int],
            m_mod: int = mod_le,
        ) -> tuple[int, int, int]:
            x1, y1, u1 = g1
            u_inv = pow(u1, -1, m_mod)
            return ((-u_inv * x1) % m_mod, (-u_inv * y1) % m_mod, u_inv)

        c_set = {(a_v, 0, 1) for a_v in range(mod_le) if a_v % ell != 0}
        orbit_of_1: set[tuple[int, int, int]] = set()
        for x_g in range(mod_le):
            for y_g in range(mod_le):
                for u_g in units_le:
                    elem = (x_g, y_g, u_g)
                    inv_e = g_inv(elem)
                    if g_mul(elem, inv_e) != (0, 0, 1):
                        conj_ok = False
                    orbit_of_1.add(g_mul(g_mul(elem, (1, 0, 1)), inv_e))
        diff_d = Fraction(1, (ell ** (2 * exp_e - 1)) * (ell - 1)) - Fraction(
            1, (ell ** (2 * exp_e)) * (ell - 1)
        )
        if not (
            orbit_of_1 == c_set
            and len(c_set) == (ell ** (exp_e - 1)) * (ell - 1)
            and diff_d == Fraction(1, ell ** (2 * exp_e))
        ):
            conj_ok = False
    chk.check(
        'Clause (b3) single conjugacy class C (explicit semidirect conjugation) & inclusion-exclusion',
        conj_ok,
    )

    fam3_ok = True
    fam3_tol = Fraction(35, 100) if quick else Fraction(20, 100)
    for ell, exp_e in ((3, 1), (3, 2), (5, 1), (7, 1), (11, 1)):
        mod_le = ell**exp_e
        cnt_3 = 0
        cnt_3_not2 = 0
        for p_val in odd_primes:
            if p_val <= 3 or p_val == ell:
                continue
            if (p_val - 1) % mod_le == 0 and pow(3, (p_val - 1) // mod_le, p_val) == 1:
                cnt_3 += 1
                if pow(2, (p_val - 1) // ell, p_val) != 1:
                    cnt_3_not2 += 1
        pred_3 = Fraction(1, (ell ** (2 * exp_e - 1)) * (ell - 1))
        pred_3_not2 = Fraction(1, ell ** (2 * exp_e))
        if not (
            abs(Fraction(cnt_3, n_p) - pred_3)
            < max(Fraction(6, 1000), fam3_tol * pred_3)
            and abs(Fraction(cnt_3_not2, n_p) - pred_3_not2)
            < max(Fraction(6, 1000), fam3_tol * pred_3_not2)
        ):
            fam3_ok = False
    chk.check(
        'Clause (b3) empirical Family III densities P^(3) and P^(3, not 2) match predictions',
        fam3_ok,
    )

    p_wit = 1871
    chk.check(
        'Clause (b3) witness p = 1871 | (3^35 - 2^55) in P^(3, not 2)_(11, 1)',
        p_wit % 11 == 1
        and pow(3, 170, p_wit) == 1
        and pow(2, 170, p_wit) != 1
        and (pow(3, 35, p_wit) - pow(2, 55, p_wit)) % p_wit == 0,
    )

    # 3. Clause (c1): L73(vi) unimodular parity fence
    cf_pq = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
    p_prev, p_curr = 1, cf_pq[0]
    q_prev, q_curr = 0, 1
    convs = [(p_curr, q_curr)]
    for a_q in cf_pq[1:]:
        p_next = a_q * p_curr + p_prev
        q_next = a_q * q_curr + q_prev
        convs.append((p_next, q_next))
        p_prev, p_curr = p_curr, p_next
        q_prev, q_curr = q_curr, q_next

    unimod_ok = True
    for idx in range(len(convs) - 1):
        p0, q0 = convs[idx]
        p1, q1 = convs[idx + 1]
        parities = {
            (p0 % 2, q0 % 2),
            (p1 % 2, q1 % 2),
            ((p0 + p1) % 2, (q0 + q1) % 2),
        }
        if abs(p0 * q1 - p1 * q0) != 1 or parities != {(1, 0), (0, 1), (1, 1)}:
            unimod_ok = False
    chk.check(
        'Clause (c1) every unimodular log_2 3 convergent triple hits (E odd, k even)',
        unimod_ok,
    )

    d_19_12 = abs((1 << 19) - (3**12))
    rung19_ok = d_19_12 == 7153 == 23 * 311 and all(
        p_v % 8 == 7 and mult_order(2, p_v) == (p_v - 1) // 2 for p_v in (23, 311)
    )
    chk.check(
        'Clause (c1) pinned rung (19, 12): 7153 = 23 * 311, both barred from A_2 and in I_2',
        rung19_ok,
    )

    d_149_94 = abs((1 << 149) - (3**94))
    rem = d_149_94
    found_small: list[int] = []
    leg_ok = True
    for p_val in sieve_primes(50_000):
        if p_val >= 5 and rem % p_val == 0:
            found_small.append(p_val)
            while rem % p_val == 0:
                rem //= p_val
            if pow(2, (p_val - 1) // 2, p_val) != 1:
                leg_ok = False
    chk.check(
        'Clause (c1) rung (149, 94) prime factors satisfy (2|p) = +1 (barred from A_2)',
        len(found_small) >= 1 and leg_ok,
    )

    # 4. Clause (c3): Universal short-window character-sum orthogonality barrier
    ortho_ok = 22 * 310 == 6820
    for phi_d in (12, 60, 6820, 10**6):
        for x_c in (1, 2, 5, phi_d // 4, phi_d // 2, phi_d - 1):
            if x_c < 1 or x_c >= phi_d:
                continue
            b_sq = Fraction(x_c * (phi_d - x_c), phi_d - 1)
            if b_sq < 1:
                ortho_ok = False
            for w_len in (1, 17, math.isqrt(phi_d) - 1, phi_d // 2):
                if w_len < 1 or w_len >= phi_d:
                    continue
                main_term = Fraction(w_len * x_c, phi_d)
                err_sq = b_sq * (Fraction(phi_d - w_len, phi_d) ** 2)
                if main_term < 1 and (1 - main_term) ** 2 > err_sq:
                    ortho_ok = False
                if (
                    w_len * w_len * (phi_d - 1) <= (phi_d - w_len) ** 2
                    and 2 * x_c <= phi_d
                    and err_sq < main_term * main_term
                ):
                    ortho_ok = False
    chk.check(
        'Clause (c3) universal B >= 1, U(y) >= 1, and short-window error dominance',
        ortho_ok,
    )

    units_15 = [u_v for u_v in range(1, 15) if math.gcd(u_v, 15) == 1]
    dlog3 = {1: 0, 2: 1}
    dlog5 = {1: 0, 2: 1, 4: 2, 3: 3}
    i_pow = ((1, 0), (0, 1), (-1, 0), (0, -1))
    chars: list[tuple[bool, dict[int, tuple[int, int]]]] = []
    for a_i in range(2):
        for b_i in range(4):
            chi: dict[int, tuple[int, int]] = {}
            for u_v in units_15:
                sgn = -1 if (a_i * dlog3[u_v % 3]) % 2 == 1 else 1
                re_v, im_v = i_pow[(b_i * dlog5[u_v % 5]) % 4]
                chi[u_v] = (sgn * re_v, sgn * im_v)
            chars.append((a_i == 0 and b_i == 0, chi))

    parseval_ok = len(units_15) == 8
    for y_val in range(1, 8):
        cy = sum(1 for n_i in range(1, y_val + 1) if math.gcd(n_i, 15) == 1)
        sq_sum = 0
        max_sq = 0
        for is_princ, chi in chars:
            re_s = sum(
                chi[n_i][0] for n_i in range(1, y_val + 1) if math.gcd(n_i, 15) == 1
            )
            im_s = sum(
                chi[n_i][1] for n_i in range(1, y_val + 1) if math.gcd(n_i, 15) == 1
            )
            if not is_princ:
                norm_sq = re_s * re_s + im_s * im_s
                sq_sum += norm_sq
                max_sq = max(max_sq, norm_sq)
        if sq_sum != cy * (8 - cy) or 7 * max_sq < cy * (8 - cy):
            parseval_ok = False
    chk.check(
        'Clause (c3) exact Parseval identity over all 8 Dirichlet characters mod D = 15',
        parseval_ok,
    )

    print(f'Completed L13687 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
