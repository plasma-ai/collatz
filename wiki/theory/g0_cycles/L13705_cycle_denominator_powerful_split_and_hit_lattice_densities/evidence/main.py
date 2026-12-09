#!/usr/bin/env python3
"""Verification suite for L13705: Cycle denominator powerful split & hit-lattice densities.

Verifies:
  1. Clause (a): D = D_sf * D_pow factorization & rad(D) <= D * D_pow^(-1/2),
     strict 1 - exp(-Lambda_0) > (ln 2 / 361) K^(-133/10), 36*361 = 12996,
     and exact n = 473 cutoff for n^(133/10) < 2^(n/4).
  2. Clause (b): exact rational odd-l local factors, p == 1 (mod 24) 2-adic
     pass rates 19/28 and 5/14, coupled {2, 3}-adic factors 921/1456 (+27/5824)
     and 71/208 (+27/1456), and squarefree degree identity [M_{2m} : Q].
  3. Clause (b): Euler products with wheel-30 tail bracket (0.69750135...,
     0.576586..., 0.282951...), empirical densities, and deterministic mod-24
     parity laws across all primes 5 <= p <= 300000 (50000 in --quick).
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def prime_factors(n_val: int) -> dict[int, int]:
    """Return prime factorization of |n_val|."""
    rem = abs(n_val)
    facs: dict[int, int] = {}
    d_val = 2
    while d_val * d_val <= rem:
        while rem % d_val == 0:
            facs[d_val] = facs.get(d_val, 0) + 1
            rem //= d_val
        d_val += 1 if d_val == 2 else 2
    if rem > 1:
        facs[rem] = facs.get(rem, 0) + 1
    return facs


def rad_int(n_val: int) -> int:
    """Return radical of nonzero integer n_val."""
    res = 1
    for p_val in prime_factors(n_val):
        res *= p_val
    return res


def mult_order(a_val: int, p_val: int) -> int:
    """Return multiplicative order of a_val modulo prime p_val."""
    ord_a = p_val - 1
    tmp = p_val - 1
    d_val = 2
    while d_val * d_val <= tmp:
        if tmp % d_val == 0:
            while tmp % d_val == 0:
                tmp //= d_val
            while ord_a % d_val == 0 and pow(a_val, ord_a // d_val, p_val) == 1:
                ord_a //= d_val
        d_val += 1 if d_val == 2 else 2
    if tmp > 1 and ord_a % tmp == 0 and pow(a_val, ord_a // tmp, p_val) == 1:
        ord_a //= tmp
    return ord_a


def sieve_primes(limit: int) -> list[int]:
    """Return all primes <= limit."""
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = b'\x00' * ((limit - i * i) // i + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def main(argv: list[str] | None = None) -> int:
    """Run the L13705 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13705: Cycle denominator powerful split and exact rank-2 hit-lattice densities.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13705 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): D = D_sf * D_pow split, strict 361/12996 constants, & n = 473 cutoff
    split_ok = True
    for n_val, k_val in (
        (5, 3),
        (8, 5),
        (11, 7),
        (16, 10),
        (19, 12),
        (24, 15),
        (27, 17),
        (37, 23),
        (46, 29),
    ):
        d_val = abs((1 << n_val) - (3**k_val))
        facs = prime_factors(d_val)
        d_sf = 1
        d_pow = 1
        for p_val, exp in facs.items():
            if exp == 1:
                d_sf *= p_val
            else:
                d_pow *= p_val**exp
        r_d = rad_int(d_val)
        if not (
            d_sf * d_pow == d_val
            and math.gcd(d_sf, d_pow) == 1
            and r_d * r_d * d_pow <= d_val * d_val
            and rad_int(d_pow) ** 2 <= d_pow
        ):
            split_ok = False
    exp_361_ok = 36 * 361 == 12996 and all(
        bool(
            -(-((LN2 / 360) * (arb(k_v) ** (arb(-133) / 10)))).expm1()
            > (LN2 / 361) * (arb(k_v) ** (arb(-133) / 10))
        )
        for k_v in (1, 2, 10, 1000, 10**6)
    )
    cutoff_ok = (
        bool((arb(133) / 10) / (77 * LN2) < arb(1) / 4)
        and bool((arb(133) / 10) * log2_arb(arb(472)) > arb(472) / 4)
        and all(
            bool((arb(133) / 10) * log2_arb(arb(n_v)) < arb(n_v) / 4)
            for n_v in (473, 474, 500, 1000, 10000, 10**6)
        )
    )
    slope_cheb = LN2 / (arb(1000081) / 10**6)
    chk.check(
        'Clause (a): D = D_sf*D_pow, strict 361/12996 L328 bound, n = 473 cutoff, & Chebyshev slope',
        split_ok
        and exp_361_ok
        and cutoff_ok
        and bool(arb(69309) / 10**5 < slope_cheb)
        and bool(slope_cheb < arb(69310) / 10**5),
    )

    # 2. Clause (b): exact rational odd-l factors, coupled {2, 3}-adic entanglement, & degree identity
    local_ok = True
    for l_val in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        c_l = (
            Fraction(l_val - 2, l_val - 1)
            + Fraction(l_val, l_val * l_val - 1)
            + Fraction(1, (l_val + 1) * (l_val**3 - 1))
        )
        eq_l = (
            Fraction(l_val - 2, l_val - 1)
            + Fraction(l_val - 1, l_val * l_val - 1)
            + Fraction(2, (l_val + 1) * (l_val**3 - 1))
        )
        if not (
            c_l == 1 - Fraction(l_val, l_val**3 - 1)
            and eq_l == 1 - Fraction(2 * l_val, l_val**3 - 1)
        ):
            local_ok = False
    p1_le = Fraction(2, 3) + Fraction(1, 3) * Fraction(1, 28)
    p1_eq = Fraction(1, 3) + Fraction(2, 3) * Fraction(1, 28)
    c2_uk = (
        Fraction(1, 2) * Fraction(3, 4) + Fraction(1, 2) * (Fraction(2, 1) + p1_le) / 4
    )
    c3_cond_uk = Fraction(3, 4) + Fraction(1, 4) * Fraction(2, 26)
    c23_uk = Fraction(1, 2) * Fraction(3, 4) + Fraction(1, 2) * c3_cond_uk * Fraction(
        75, 112
    )
    naive_uk = c2_uk * (1 - Fraction(3, 26))
    c2_eq = (
        Fraction(1, 2) * Fraction(1, 2) + Fraction(1, 2) * (Fraction(1, 1) + p1_eq) / 4
    )
    c3_cond_eq = Fraction(1, 2) + Fraction(1, 2) * Fraction(2, 26)
    c23_eq = Fraction(1, 2) * Fraction(1, 2) + Fraction(1, 2) * c3_cond_eq * Fraction(
        19, 56
    )
    naive_eq = c2_eq * (1 - Fraction(6, 26))
    deg_ok = True
    for m_val in (1, 3, 5, 7, 15, 21, 35, 105):
        n_even = 2 * m_val
        phi_m = sum(1 for a in range(1, m_val + 1) if math.gcd(a, m_val) == 1)
        phi_2m = sum(1 for a in range(1, n_even + 1) if math.gcd(a, n_even) == 1)
        if not (
            phi_2m == phi_m and n_even * n_even * phi_2m == 4 * m_val * m_val * phi_m
        ):
            deg_ok = False
    chk.check(
        'Clause (b): exact odd-l factors, 19/28 & 5/14, coupled 921/1456 (+27/5824) & 71/208 (+27/1456)',
        local_ok
        and p1_le == Fraction(19, 28)
        and p1_eq == Fraction(5, 14)
        and 2 * p1_le - 1 == p1_eq
        and c2_uk == Fraction(159, 224)
        and c3_cond_uk == Fraction(10, 13)
        and c23_uk == Fraction(921, 1456)
        and c23_uk - naive_uk == Fraction(27, 5824)
        and c2_eq == Fraction(47, 112)
        and c3_cond_eq == Fraction(7, 13)
        and c23_eq == Fraction(71, 208)
        and c23_eq - naive_eq == Fraction(27, 1456)
        and deg_ok,
    )

    # 3. Clause (b): Euler products with wheel-30 tail bracket, empirical densities, & mod-24 laws
    euler_lim = 300000
    emp_lim = 50000 if quick else 300000
    all_primes = sieve_primes(euler_lim)
    primes_ge5 = [p for p in all_primes if p >= 5]

    prod_m23 = arb(1)
    for l_val in all_primes:
        den_m = l_val * l_val * (l_val - 1)
        prod_m23 *= arb(den_m - 1) / den_m
    prod_uk = arb(c23_uk.numerator) / c23_uk.denominator
    prod_eq = arb(c23_eq.numerator) / c23_eq.denominator
    for l_val in primes_ge5:
        den_l = l_val**3 - 1
        prod_uk *= arb(den_l - l_val) / den_l
        prod_eq *= arb(den_l - 2 * l_val) / den_l

    tail_eq_wheel30 = arb(8001) / (15000 * euler_lim)
    prod_eq_lo = prod_eq * (1 - tail_eq_wheel30)
    euler_ok = (
        bool(arb(697501) / 10**6 < prod_m23)
        and bool(prod_m23 < arb(697502) / 10**6)
        and bool(arb(576586) / 10**6 < prod_uk)
        and bool(prod_uk < arb(576587) / 10**6)
        and bool(arb(282951) / 10**6 < prod_eq)
        and bool(prod_eq < arb(282952) / 10**6)
        and bool(arb(282951) / 10**6 < prod_eq_lo)
        and bool(prod_eq_lo < arb(282952) / 10**6)
    )
    chk.check(
        f'Clause (b): Euler products (0.69750135..., 0.576586..., 0.282951...) & wheel-30 tail (P={euler_lim})',
        euler_ok,
    )

    emp_primes = [p for p in primes_ge5 if p <= emp_lim]
    c_m23 = 0
    c_uk = 0
    c_un = 0
    c_eq = 0
    mod24_ok = True
    for p_val in emp_primes:
        o2 = mult_order(2, p_val)
        o3 = mult_order(3, p_val)
        r24 = p_val % 24
        v2_2 = (o2 & -o2).bit_length() - 1
        v2_3 = (o3 & -o3).bit_length() - 1
        if math.lcm(o2, o3) == p_val - 1:
            c_m23 += 1
        if o2 % o3 == 0:
            c_uk += 1
        if o3 % o2 == 0:
            c_un += 1
        if o2 == o3:
            c_eq += 1
        if r24 in (7, 17) and not (v2_2 < v2_3 and o2 % o3 != 0):
            mod24_ok = False
        if r24 in (11, 13) and not (v2_3 < v2_2 and o3 % o2 != 0):
            mod24_ok = False
        if r24 in (5, 19) and not (v2_2 == v2_3 and v2_2 >= 1):
            mod24_ok = False
        if r24 == 23 and not (v2_2 == 0 and v2_3 == 0):
            mod24_ok = False

    n_primes = len(emp_primes)
    tol_fr = Fraction(1, 100) if quick else Fraction(4, 1000)
    tol_arb = arb(tol_fr.numerator) / tol_fr.denominator
    chk.check(
        f'Clause (b): empirical densities (tol={float(tol_fr)}) & deterministic mod-24 laws on {n_primes} primes',
        mod24_ok
        and bool(abs(arb(c_m23) / n_primes - prod_m23) < tol_arb)
        and bool(abs(arb(c_uk) / n_primes - prod_uk) < tol_arb)
        and bool(abs(arb(c_un) / n_primes - prod_uk) < tol_arb)
        and bool(abs(arb(c_eq) / n_primes - prod_eq) < tol_arb),
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
