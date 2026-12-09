#!/usr/bin/env python3
"""Evidence for L154 (stress-test verdict).

What this checks
----------------
1. Covariance: 2^j x_j = 3^a_j x_0 + eps rho_j along sampled
   T_eps-orbits, both signs, with the SHARED word functions; the
   k = 2 closure numerator rho = 3 + 2^g from the recursion.
2. Cycle inventory + closure law + margin identity: sweeping all
   odd |x_0| <= bound, both signs of the map and of x_0, every
   cycle found satisfies x_0 (2^n - 3^k) = eps rho_n with
   rho_n > 0, the sign law sign(x_0) sign(2^n - 3^k) = eps, and
   the exact margin identity 2^n PROD(3y) = 3^k PROD(3y + eps);
   the inventory of min-abs odd members is pinned
   {1} / {1, 5, 17} / {-1, -5, -17} / {-1}.
3. Congruence leg (W2): the parity dichotomy (d = 1 and T even) or
   (d = 2 and T odd) coincides with direct solvability of
   2^g == -3 (mod p) on every prime 5 <= p < bound; the +3-only
   separators below 200 are exactly {23, 47, 71, 167, 191}; at
   p = 7 the criteria genuinely differ.
4. Integrality floor (W3.3): crossover pinned at K = 53/54 by
   two-sided rational enclosures of C = e^(-13.3 * 0.46057)
   (series with certified tail) and integer 10th-power bounds on
   K^(-13.3); for K >= 54 the trivial floor stays strictly below
   the printed floor -- direct integer certificates on a range,
   then the closed chain K^133 <= 3^(10(K-6)) via the ratio anchor
   56^133 < 3^10 55^133 and e^(13.3 * 0.46057) < 3^6; flat-crossing
   vacuity 3 * 2^ceil(K/m) <= 2K 3^K on the full grid.
5. Window-lattice leg (W4): from the pinned exact hunt data
   (assets/hunt_971.csv, assets/hunt_15601.csv): 42 MITM window
   optima with counts {971: {20: 15, 30: 9}, 15601: {20: 6,
   30: 12}}, closeness_den = 2^n - 3^k exactly (bit lengths
   1530 / 24712), exact-hit stratum empty, every ratio-to-floor
   closeness * 3^|T| inside [1e-3, 1e2], global band endpoints
   pinned to [2.0e-3, 1.16] at printed precision.
6. Calibration: 0.3868 < log2(523/400) < 0.3869 and 0.3868 <
   log2(653749/500000) < 0.3869 by 10000th-power integer
   comparisons; hence delta = 7/16 - log2(1307500/10^6) in
   (0.0506, 0.0507); grade separations 1307500^64 < 2^27 10^384
   and 1307500^16 < 2^7 10^96 with 7/16 = 28/64 > 27/64.

Exact integer/rational arithmetic in every assertion; floats never
enter a check. Deterministic. Exit 0 iff all checks pass.

Runtime: ~1 s (--quick), ~9 s (default = full).
"""

from __future__ import annotations

import csv
import sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


# ----------------------------------------------------- orbit machinery


def t_step(x: int, eps: int) -> int:
    """Apply one compressed Collatz step with sign eps."""
    return (3 * x + eps) // 2 if x % 2 else x // 2


def check_covariance(checker: Checker, starts: tuple[int, ...], steps: int) -> None:
    """Check leg 1: the covariance identity on sampled orbits."""
    for eps in (1, -1):
        ok = True
        for x0 in starts:
            x, a, rho = x0, 0, 0
            for j in range(steps):
                if x % 2:
                    rho = 3 * rho + 2**j
                    a += 1
                x = t_step(x, eps)
                if 2 ** (j + 1) * x != 3**a * x0 + eps * rho:
                    ok = False
        checker.check(
            f'covariance 2^j x_j = 3^a_j x_0 + eps rho_j '
            f'(eps = {eps:+d}, {len(starts)} starts, '
            f'{steps} steps, shared word functions)',
            ok,
        )
    k2 = True
    for g in range(1, 13):
        rho, a = 0, 0
        for j in range(g + 1):
            if j in (0, g):
                rho = 3 * rho + 2**j
                a += 1
        if rho != 3 + 2**g or a != 2:
            k2 = False
    checker.check(
        'k = 2 closure numerator: rho = 3 + 2^g from the '
        'recursion (odd steps at 0 and g), g <= 12 -- '
        'internal signs never flip, only the global unit',
        k2,
    )


def find_cycles(
    bound: int, eps: int, step_cap: int = 256
) -> dict[int, tuple[int, int, list[int], list[int]]]:
    """Find all T_eps-cycles with min-abs odd member <= bound.

    Returns dict min_member -> (n, k, word_positions, members).
    """
    val_cap = 64 * bound
    found = {}
    for x0 in range(-bound + 1, bound + 1, 2):
        x, trail = x0, []
        for _ in range(step_cap):
            trail.append(x)
            x = t_step(x, eps)
            if abs(x) > val_cap:
                break
            if x == x0:
                odd_members = [v for v in trail if v % 2]
                rep = min(odd_members, key=abs)
                if rep == x0 or abs(rep) > bound:
                    found[x0] = (
                        len(trail),
                        len(odd_members),
                        [i for i, v in enumerate(trail) if v % 2],
                        trail,
                    )
                break
    return found


def check_cycles(checker: Checker, bound: int) -> None:
    """Check leg 2: inventory + closure law + margin identity."""
    expect = {(1, 1): {1}, (-1, 1): {1, 5, 17}, (1, -1): {-1, -5, -17}, (-1, -1): {-1}}
    for eps in (1, -1):
        cycles = find_cycles(bound, eps)
        law = margin = True
        for x0, (n, k, positions, members) in cycles.items():
            rho = 0
            for j in range(n):
                if j in positions:
                    rho = 3 * rho + 2**j
            if x0 * (2**n - 3**k) != eps * rho or rho <= 0:
                law = False
            if (1 if x0 > 0 else -1) * (1 if 2**n > 3**k else -1) != eps:
                law = False
            odd = [v for v in members if v % 2]
            lhs = 2**n
            rhs = 3**k
            for y in odd:
                lhs *= 3 * y
                rhs *= 3 * y + eps
            if lhs != rhs:
                margin = False
        pos = {m for m in cycles if m > 0}
        neg = {m for m in cycles if m < 0}
        checker.check(
            f'closure identity + sign law on every cycle, '
            f'eps = {eps:+d}, |x_0| <= {bound}',
            law,
        )
        checker.check(
            f'margin identity 2^n PROD(3y) = '
            f'3^k PROD(3y + eps) on every cycle, '
            f'eps = {eps:+d}',
            margin,
        )
        checker.check(
            f'inventory pinned (eps = {eps:+d}): positive '
            f'{sorted(pos)}, negative {sorted(neg)}',
            pos == expect[(eps, 1)] and neg == expect[(eps, -1)],
        )


# ----------------------------------------------------- congruence leg


def primes_below(n: int) -> list[int]:
    """Return all primes strictly less than n using an exact integer sieve."""
    sieve = bytearray([1]) * n
    sieve[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n) if sieve[i]]


def check_congruence(checker: Checker, pbound: int) -> None:
    """Check leg 3: dichotomy == direct solvability; separators."""
    ok = True
    tested = 0
    for p in primes_below(pbound):
        if p in (2, 3):
            continue
        tested += 1
        T = 1
        v = 2 % p
        while v != 1:
            v = v * 2 % p
            T += 1
        h = {1}
        frontier = {1}
        while frontier:
            nxt = set()
            for u in frontier:
                for m in (2, 3):
                    w = u * m % p
                    if w not in h:
                        h.add(w)
                        nxt.add(w)
            frontier = nxt
        d = len(h) // T
        dichotomy = (d == 1 and T % 2 == 0) or (d == 2 and T % 2 == 1)
        direct = any(pow(2, g, p) == (-3) % p for g in range(T))
        if dichotomy != direct:
            ok = False
    checker.check(
        f'(d, T)-parity dichotomy == direct solvability of '
        f'2^g == -3 (mod p) on all {tested} primes '
        f'5 <= p < {pbound}',
        ok,
    )
    plus_only = []
    for p in primes_below(200):
        if p in (2, 3):
            continue
        two_pows = set()
        v = 1
        while True:
            two_pows.add(v)
            v = v * 2 % p
            if v == 1:
                break
        if 3 % p in two_pows and (-3) % p not in two_pows:
            plus_only.append(p)
    checker.check(
        '+3-only separators below 200 are exactly {23, 47, 71, 167, 191}',
        plus_only == [23, 47, 71, 167, 191],
    )
    two_pows7 = {1, 2, 4}
    checker.check(
        'p = 7 separates the other way: -3 in <2>, +3 not in <2>',
        (-3) % 7 in two_pows7 and 3 % 7 not in two_pows7,
    )


# ------------------------------------------- integrality floor (W3.3)

X_EXP = Fraction(6125581, 10**6)  # 13.3 * 0.46057 exactly


def exp_bounds(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Return rational lo <= e^x <= hi for rational x > 0.

    Uses the power series with a geometric tail bound (needs x < terms + 2).
    """
    s = Fraction(0)
    t = Fraction(1)
    for i in range(1, terms + 1):
        s += t
        t = t * x / i
    lo = s
    hi = s + t / (1 - x / (terms + 1))
    return lo, hi


def tenth_root_bounds(n: int) -> tuple[Fraction, Fraction]:
    """Return rational bounds (r, r + 1) on n^(1/10) with r^10 <= n < (r + 1)^10."""
    lo, hi = 1, 1 << (n.bit_length() // 10 + 1)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**10 <= n:
            lo = mid
        else:
            hi = mid
    if not (lo**10 <= n < (lo + 1) ** 10):
        raise RuntimeError(f'tenth-root bracket failed for n={n}')
    return Fraction(lo), Fraction(lo + 1)


def check_floor(checker: Checker, kdirect: int) -> None:
    """Check leg 4: crossover, dominance for K >= 54, vacuity grid."""
    e_lo, e_hi = exp_bounds(X_EXP, 40)
    c_lo, c_hi = 1 / e_hi, 1 / e_lo
    checker.check(
        'e^(13.3 * 0.46057) < 3^6 (certified series enclosure; feeds the closed chain)',
        e_hi < 729,
    )
    # K = 53: trivial floor ABOVE the printed floor.
    u53 = Fraction(1, 3**53)
    lhs53_lo = u53 - u53 * u53 / 2
    p53_lo, _ = tenth_root_bounds(53**133)
    checker.check(
        'crossover, K = 53 side: ln(1 + 3^-53) > '
        'C K^-13.3 (two-sided rational enclosures)',
        lhs53_lo > c_hi / p53_lo,
    )
    # K = 54: trivial floor strictly BELOW.
    u54 = Fraction(1, 3**54)
    _, p54_hi = tenth_root_bounds(54**133)
    checker.check(
        'crossover, K = 54 side: ln(1 + 3^-54) < C K^-13.3 (ln(1 + u) < u; enclosures)',
        u54 < c_lo / p54_hi,
    )
    # Direct certificates K in [54, kdirect]: 3^-K <= C K^-13.3 via
    # 10 K^133 <= C^10 3^10K, using C^10 > e^-10x > 1/e_hi^10.
    direct = all(
        k**133 * e_hi.numerator**10 < 3 ** (10 * k) * e_hi.denominator**10
        for k in range(55, kdirect + 1)
    )
    checker.check(
        f'dominance direct: K^133 < C^10 3^10K certified for 55 <= K <= {kdirect}',
        direct,
    )
    checker.check(
        'dominance closed chain: ratio anchor 56^133 < '
        '3^10 55^133 and base 55^133 <= 3^490 -- with '
        'e^(13.3 * 0.46057) < 3^6 this settles every '
        'K >= 55',
        56**133 < 3**10 * 55**133 and 55**133 <= 3**490,
    )
    grid_k = 100
    vac = all(
        3 * 2 ** (-(-k // m)) <= 2 * k * 3**k
        for k in range(1, grid_k + 1)
        for m in range(1, k + 1)
    )
    checker.check(
        f'flat-crossing vacuity 3 * 2^ceil(K/m) <= '
        f'2K 3^K on the full grid K <= {grid_k}, '
        f'm <= K',
        vac,
    )


# ------------------------------------------------- window lattice leg

HUNT = {
    971: {'n': 1539, 'bits': 1530, 'mitm': {20: 15, 30: 9}, 'lll': {16: 4}},
    15601: {'n': 24727, 'bits': 24712, 'mitm': {20: 6, 30: 12}, 'lll': {}},
}


def check_hunt(checker: Checker) -> None:
    """Check leg 5: floor-tracking on the pinned exact window data."""
    sys.set_int_max_str_digits(40000)  # the exact columns carry
    ratios = []  # 24712-bit integers
    for k, exp in HUNT.items():
        with open(ASSETS / f'hunt_{k}.csv') as f:
            rows = list(csv.DictReader(f))
        mitm = [r for r in rows if r['leg'] == 'mitm']
        lll = [r for r in rows if r['leg'] == 'lll']
        counts = {}
        for r in mitm:
            counts[int(r['tsize'])] = counts.get(int(r['tsize']), 0) + 1
        lcounts = {}
        for r in lll:
            lcounts[int(r['tsize'])] = lcounts.get(int(r['tsize']), 0) + 1
        checker.check(
            f'hunt_{k}: MITM window counts {counts}, lll '
            f'diagnostic rows {lcounts} (floats, excluded '
            f'from certified scope)',
            counts == exp['mitm']
            and lcounts == exp['lll']
            and len(mitm) + len(lll) == len(rows),
        )
        D = 2 ** exp['n'] - 3**k
        den = hits = band = True
        for r in mitm:
            num = int(r['closeness_num'])
            if int(r['closeness_den']) != D:
                den = False
            if num == 0 or r['is_integer_cycle'] not in ('False', ''):
                hits = False
            ratio = Fraction(abs(num), D) * 3 ** int(r['tsize'])
            ratios.append(ratio)
            if not Fraction(1, 1000) <= ratio <= 100:
                band = False
        checker.check(
            f'hunt_{k}: closeness_den = 2^n - 3^k exactly '
            f'on every MITM row (D bits {D.bit_length()})',
            den and D.bit_length() == exp['bits'],
        )
        checker.check(
            f'hunt_{k}: exact-hit stratum EMPTY '
            f'(closeness_num != 0, no integer-cycle flag)',
            hits,
        )
        checker.check(
            f'hunt_{k}: every ratio-to-floor closeness * 3^|T| inside [1e-3, 1e2]', band
        )
    lo, hi = min(ratios), max(ratios)
    checker.check(
        'global band endpoints pinned: min in '
        '(0.0019, 0.0021), max in (1.15, 1.17) -- the '
        'stated [2.0e-3, 1.16] at printed precision; '
        '42 windows total',
        Fraction(19, 10000) < lo < Fraction(21, 10000)
        and Fraction(115, 100) < hi < Fraction(117, 100)
        and len(ratios) == 42,
    )


# ------------------------------------------------------ calibration


def log2_bracket(a: int, b: int, p: int, q: int) -> bool:
    """Certify p/q < log2(a/b) < (p+1)/q by integer comparison."""
    aq, bq = a**q, b**q
    return aq > 2**p * bq and aq < 2 ** (p + 1) * bq


def check_calibration(checker: Checker) -> None:
    """Check leg 6: the certified in-format delta and grade separations."""
    checker.check(
        'constant reductions: 1307500/10^6 = 523/400 and '
        '1307498/10^6 = 653749/500000 in lowest terms',
        gcd(1307500, 10**6) == 2500
        and Fraction(1307500, 10**6) == Fraction(523, 400)
        and Fraction(1307498, 10**6) == Fraction(653749, 500000),
    )
    checker.check(
        'ceiling bracket: 0.3868 < log2(523/400) < 0.3869 (10000th-power certificates)',
        log2_bracket(523, 400, 3868, 10000),
    )
    checker.check(
        'floor bracket: 0.3868 < log2(653749/500000) < '
        '0.3869 -- floor and ceiling agree to four digits',
        log2_bracket(653749, 500000, 3868, 10000),
    )
    checker.check(
        'THE DELTA: 7/16 - log2(1307500/10^6) in '
        '(0.0506, 0.0507), via 7/16 = 4375/10^4 (same '
        'bracket vs the floor constant)',
        Fraction(7, 16) == Fraction(4375, 10**4)
        and 4375 - 3869 == 506
        and 4375 - 3868 == 507,
    )
    checker.check(
        'grade separations: 1307500^64 < 2^27 10^384 and '
        '1307500^16 < 2^7 10^96, with 7/16 = 28/64 > 27/64',
        1307500**64 < 2**27 * 10**384
        and 1307500**16 < 2**7 * 10**96
        and Fraction(7, 16) > Fraction(27, 64),
    )


# --------------------------------------------------------------- main


def main() -> int:
    """Run all L154 verification checks."""
    arguments = evidence_parser(
        'Verify L154 (stress-test verdict): covariance and closure '
        'law, cycle inventory with the margin identity, the '
        'congruence-leg conservativity facts, the integrality-floor '
        'crossover, floor-tracking on the pinned window data, and '
        'the calibration brackets.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    starts = (*range(-99, 100, 2), 1023, -1023, 87381, -87381)
    check_covariance(checker, starts, steps=40)
    check_cycles(checker, bound=20000 if quick else 200000)
    check_congruence(checker, pbound=2000 if quick else 5000)
    check_floor(checker, kdirect=300 if quick else 3000)
    check_hunt(checker)
    check_calibration(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
