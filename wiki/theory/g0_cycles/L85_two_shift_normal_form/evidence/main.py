#!/usr/bin/env python3
"""Evidence for L85 (two-shift normal form).

What this checks
----------------
For each battery prime p, the joint group H = <2, 3> <= F_p^* is
built explicitly (cyclic of order M = lcm(ord 2, ord 3); generator
canonicalized as a power of the smallest primitive root -- every
claim checked is membership-level and hence h-independent), and
alpha, beta, d = gcd(alpha, M) = [H : <2>], T = ord_p(2) = M/d are
computed from scratch.

1. Normal form (i): c(g) = t h^{beta k} Sigma_j h^{alpha G_j -
   beta j} against the direct staircase value, over the battery
   p in {5, 7, 11, 13, 17, 73, 101, 233} (73 is the proper-subgroup
   stratum H < F_p^*), k in {2, 3, 4}, t in {1, 2, -1}, gap sweeps
   crossing T; and coordinatewise mod-T VALUE rigidity: c(g) is
   unchanged under +T and +2T shifts of any coordinate.
2. Finite-box reduction (ii): S_k(p) = {s in [1,T]^{k-1} :
   c(s) = 0} is enumerated, and the exact tiling formulas for
   N_0^pinned and N_0^unpinned are compared with brute-force
   enumeration at n in {2, 3, T+2, 2T+3} (past 2T exercises
   wraparound), k = 2 and, where T <= 40, k = 3.
3. k = 2 criterion (iii): solvability of 2^g = -3 (mod p) by direct
   search over g <= M equals (M even AND d | beta + M/2); solution
   set is an AP of period exactly T; the odd-M scan (p < 4000 full,
   p < 1200 --quick) certifies the all-window avoiders 23, 47, 71,
   167, 191 (no solution at ANY g < p); the large sporadic odd-M
   witness p = 2,177,087,039 is certified directly (deterministic
   Miller-Rabin primality, orders via the factored p - 1: ord(2) =
   ord(3) = (p-1)/2 odd, so M is odd and the corollary applies);
   233-type confirmations
   p = 17 with (M, d, T) = (16, 2, 8) and p = 233 with (232, 8, 29).
4. (d,T)-parity dichotomy: solvable iff (d = 1 and T even) or
   (d = 2 and T odd), checked against direct search for EVERY prime
   5 <= p < 1000 (--quick: < 300); both admitting cells realized
   (p = 5 and p = 7); admission impossible for d > 2 on the sweep.
5. Coset itinerary (iv): the class of the t-free summand
   3^{k-j} 2^{G_j} in H/<2> is beta(k-j) mod d, gap-independent,
   verified by explicit membership tests (x h^{-r})^T = 1 over gap
   sweeps and all slots.
6. d | K on ray primes: for every reference rung-prime pair
   (p | 2^n - 3^k, k <= 8, n tight and +1-shifted), 3^k in <2>
   forces d | k.

Exact integer arithmetic only. Deterministic. Built on the shared
``tools`` harness (Checker transcript, standard --quick flag).

Runtime: well under a second in both modes (~0.2 s --quick,
~0.3 s full).
"""

from __future__ import annotations

import sys
from itertools import combinations, pairwise, product
from math import gcd, isqrt
from typing import Any

from tools import Checker, evidence_parser

BATTERY = (5, 7, 11, 13, 17, 73, 101, 233)
AVOIDER_WITNESSES = (23, 47, 71, 167, 191)
LARGE_ODD_M_WITNESS = 2_177_087_039
BOX_K3_CAP = 40


def order(x: Any, p: Any) -> Any:
    """Multiplicative order of x mod p."""
    y, t = x % p, 1
    while y != 1:
        y = (y * x) % p
        t += 1
    return t


def primes_below(bound: Any) -> Any:
    """Compute primes below."""
    sieve = bytearray([1]) * bound
    sieve[:2] = b'\x00\x00'
    for i in range(2, isqrt(bound) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(bound) if sieve[i]]


def lcm(a: Any, b: Any) -> Any:
    """Compute lcm."""
    return a * b // gcd(a, b)


class JointGroup:
    """H = <2, 3> <= F_p^* with canonical generator and shift data.

    F_p^* is cyclic, so H is cyclic of order M = lcm(ord(2), ord(3));
    the canonical generator is h = g^((p-1)/M) for the smallest
    primitive root g (every claim checked is membership-level and
    hence h-independent).
    """

    def __init__(self, p: Any) -> None:
        """Initialize the instance."""
        self.p = p
        ord2 = order(2, p)
        self.M = lcm(ord2, order(3, p))
        g = next(x for x in range(2, p) if order(x, p) == p - 1)
        self.h = pow(g, (p - 1) // self.M, p)
        log = {}
        y = 1
        for e in range(self.M):
            log[y] = e
            y = (y * self.h) % p
        self.log = log
        self.alpha = log[2 % p]
        self.beta = log[3 % p]
        self.d = gcd(self.alpha, self.M)
        self.T = self.M // self.d
        if not (ord2 == self.T):
            raise AssertionError('check failed: self.T == ord2')


def staircase_value(gaps: Any, k: Any, t: Any, p: Any) -> Any:
    """c(g) = sum_j t 3^{k-j} 2^{G_j} directly (G_1 = 0)."""
    total, position = 0, 0
    for j in range(1, k + 1):
        if j > 1:
            position += gaps[j - 2]
        total += t * pow(3, k - j, p) * pow(2, position, p)
    return total % p


def normal_form_value(group: Any, gaps: Any, k: Any, t: Any, p: Any) -> Any:
    """c(g) via the two-shift normal form (i)."""
    h, alpha, beta, M = group.h, group.alpha, group.beta, group.M
    total, position = 0, 0
    for j in range(1, k + 1):
        if j > 1:
            position += gaps[j - 2]
        total += pow(h, (alpha * position - beta * j) % M, p)
    return (t * pow(h, (beta * k) % M, p) * total) % p


def gap_sweep(T: Any, k: Any) -> Any:
    """Deterministic gap vectors crossing the period T."""
    values = sorted({1, 2, 3, max(1, T - 1), T, T + 1, T + 2})
    return list(product(values, repeat=k - 1))


def spike_counts_enum(n: Any, k: Any, p: Any, t: Any = 1) -> Any:
    """(N_0^pinned, N_0^unpinned) by brute-force enumeration."""
    pinned = sum(
        1
        for rest in combinations(range(1, n), k - 1)
        if (
            t * pow(3, k - 1, p)
            + sum(
                t * pow(3, k - 1 - i, p) * pow(2, q, p)
                for i, q in enumerate(rest, start=1)
            )
        )
        % p
        == 0
    )
    unpinned = 0
    for qs in combinations(range(n), k):
        if (
            sum(t * pow(3, k - i, p) * pow(2, q, p) for i, q in enumerate(qs, start=1))
            % p
            == 0
        ):
            unpinned += 1
    return pinned, unpinned


def box_set(group: Any, k: Any, p: Any) -> Any:
    """S_k(p) = {s in [1, T]^{k-1} : c(s) = 0 (mod p)}."""
    T = group.T
    return [
        s
        for s in product(range(1, T + 1), repeat=k - 1)
        if staircase_value(s, k, 1, p) == 0
    ]


def tiling_counts(group: Any, k: Any, p: Any, n: Any) -> Any:
    """(N_0^pinned, N_0^unpinned) by the finite-box tiling formulas."""
    T = group.T
    pinned = unpinned = 0
    for s in box_set(group, k, p):
        stack = [(0, 0)]  # (coordinate index, |g| so far)
        while stack:
            i, span = stack.pop()
            if i == k - 1:
                pinned += 1
                unpinned += n - span
                continue
            g = s[i]
            while span + g <= n - 1 - (k - 2 - i):
                stack.append((i + 1, span + g))
                g += T
    return pinned, unpinned


def solvable_direct(p: Any, M: Any) -> Any:
    """Solutions of 2^g = -3 (mod p) with 1 <= g <= M."""
    target, x, out = (-3) % p, 1, []
    for g in range(1, M + 1):
        x = (2 * x) % p
        if x == target:
            out.append(g)
    return out


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L85: the joint-group two-shift normal form, mod-T '
        'rigidity, finite-box spike formulas, the one-congruence '
        'k = 2 criterion, the (d,T)-parity dichotomy, and the coset '
        'itinerary.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    groups = {p: JointGroup(p) for p in BATTERY}

    checker.check(
        'battery strata as claimed: proper subgroup at '
        'p = 73, (M,d,T) = (16,2,8) at p = 17 and '
        '(232,8,29) at p = 233',
        groups[73].M < 72
        and (groups[17].M, groups[17].d, groups[17].T) == (16, 2, 8)
        and (groups[233].M, groups[233].d, groups[233].T) == (232, 8, 29),
    )

    # 1. normal form + rigidity
    normal_ok, rigid_ok, cases = True, True, 0
    for p, group in groups.items():
        for k in (2, 3, 4):
            sweep = gap_sweep(group.T, k)
            if p > 100:
                sweep = sweep[::7]  # thin the largest batteries
            for t in (1, 2, -1):
                for gaps in sweep:
                    direct = staircase_value(gaps, k, t, p)
                    if direct != normal_form_value(group, gaps, k, t, p):
                        normal_ok = False
                    for i in range(k - 1):
                        for shift in (group.T, 2 * group.T):
                            moved = list(gaps)
                            moved[i] += shift
                            if staircase_value(moved, k, t, p) != direct:
                                rigid_ok = False
                    cases += 1
    checker.check(
        'normal form (i): c(g) == t h^{beta k} '
        f'Sigma h^(alpha G_j - beta j) on {cases} cases',
        normal_ok,
    )
    checker.check(
        'mod-T rigidity: c(g) VALUE-invariant under +T, +2T coordinate shifts', rigid_ok
    )

    # 2. finite-box tiling formulas vs enumeration
    box_ok, box_cases = True, 0
    for p, group in groups.items():
        T = group.T
        for k in (2, 3):
            if k == 3 and T > BOX_K3_CAP:
                continue  # disclosed cap: k = 3 box skipped for T > 40
            for n in (2, 3, T + 2, 2 * T + 3):
                if n < k:
                    continue
                if tiling_counts(group, k, p, n) != spike_counts_enum(n, k, p):
                    box_ok = False
                box_cases += 1
    checker.check(
        'finite-box reduction (ii): tiling formulas == '
        f'enumeration, pinned and unpinned, {box_cases} '
        '(p, k, n) cases incl. n past 2T',
        box_ok,
    )

    # 3. k = 2 criterion + AP period + named witnesses
    criterion_ok, ap_ok = True, True
    for p, group in groups.items():
        M, d, beta, T = group.M, group.d, group.beta, group.T
        solutions = solvable_direct(p, M)
        criterion = (M % 2 == 0) and (beta + M // 2) % d == 0
        if bool(solutions) != criterion:
            criterion_ok = False
        long_run = solvable_direct(p, 4 * M)
        if solutions and {b - a for a, b in pairwise(long_run)} != {T}:
            ap_ok = False
    checker.check(
        'criterion (iii): 2^g = -3 solvable iff M even '
        'and d | beta + M/2, whole battery',
        criterion_ok,
    )
    checker.check('solution set is an AP of period exactly T', ap_ok)

    scan_bound = 1200 if quick else 4000
    odd_m_primes, odd_m_avoiders = [], []
    for p in primes_below(scan_bound):
        if p < 5:
            continue
        M = lcm(order(2, p), order(3, p))
        if M % 2 == 1:
            odd_m_primes.append(p)
            if not solvable_direct(p, p):
                odd_m_avoiders.append(p)
    checker.check(
        f'odd-M scan (p < {scan_bound}): every odd-M prime '
        'avoids at ALL g < p; witnesses 23, 47, 71, 167, '
        '191 present',
        odd_m_avoiders == odd_m_primes
        and set(AVOIDER_WITNESSES) <= set(odd_m_avoiders),
    )

    # large sporadic odd-M witness: primality by deterministic
    # Miller-Rabin (valid far beyond 2^32 with these bases), orders
    # via the factored p - 1 (naive order iteration is infeasible
    # at this size)
    p_big = LARGE_ODD_M_WITNESS
    n1 = p_big - 1
    factors, m = set(), n1
    f = 2
    while f * f <= m:
        while m % f == 0:
            factors.add(f)
            m //= f
        f += 1
    if m > 1:
        factors.add(m)

    def mr_prime(x: Any) -> Any:
        d, r = x - 1, 0
        while d % 2 == 0:
            d //= 2
            r += 1
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            y = pow(a, d, x)
            if y in (1, x - 1):
                continue
            for _ in range(r - 1):
                y = y * y % x
                if y == x - 1:
                    break
            else:
                return False
        return True

    def big_order(a: Any) -> Any:
        o = n1
        for q in factors:
            while o % q == 0 and pow(a, o // q, p_big) == 1:
                o //= q
        return o

    m_big = lcm(big_order(2), big_order(3))
    checker.check(
        f'large sporadic odd-M witness p = {p_big:,}: '
        'prime, ord(2) = ord(3) = (p-1)/2 odd, hence M odd '
        'and p avoids at every window length by the M-odd '
        'corollary',
        mr_prime(p_big) and big_order(2) == big_order(3) == n1 // 2 and m_big % 2 == 1,
    )

    # 4. (d,T)-parity dichotomy
    dichotomy_bound = 300 if quick else 1000
    dichotomy_ok, cells = True, set()
    for p in primes_below(dichotomy_bound):
        if p < 5:
            continue
        group = JointGroup(p)
        admits = (group.d == 1 and group.T % 2 == 0) or (
            group.d == 2 and group.T % 2 == 1
        )
        if bool(solvable_direct(p, group.M)) != admits:
            dichotomy_ok = False
        if admits:
            cells.add((group.d, group.T % 2))
        if group.d > 2 and solvable_direct(p, group.M):
            dichotomy_ok = False
    checker.check(
        '(d,T)-parity dichotomy == direct search for every '
        f'prime 5 <= p < {dichotomy_bound}; admission '
        'impossible for d > 2',
        dichotomy_ok,
    )
    checker.check(
        'both admitting cells realized on the sweep (d = 1 & T even; d = 2 & T odd)',
        cells == {(1, 0), (2, 1)},
    )

    # 5. coset itinerary (iv)
    coset_ok = True
    for p, group in groups.items():
        h, beta, d, T, M = group.h, group.beta, group.d, group.T, group.M
        h_inverse = pow(h, M - 1, p)
        for k in (2, 3, 4):
            for gaps in gap_sweep(T, k)[::5]:
                position = 0
                for j in range(1, k + 1):
                    if j > 1:
                        position += gaps[j - 2]
                    x = (pow(3, k - j, p) * pow(2, position, p)) % p
                    r = (beta * (k - j)) % d
                    if pow((x * pow(h_inverse, r, p)) % p, T, p) != 1:
                        coset_ok = False
    checker.check(
        'coset itinerary (iv): t-free summand class in '
        'H/<2> is beta(k-j) mod d, gap-independent',
        coset_ok,
    )

    # 6. d | K on ray primes (reference rung-prime pairs, k <= 8)
    def small_primes(x: Any) -> Any:
        out, f = set(), 2
        while f * f <= x:
            while x % f == 0:
                out.add(f)
                x //= f
            f += 1
        if x > 1:
            out.add(x)
        return out

    ray_ok, ray_pairs = True, 0
    for k in range(2, 9):
        n_tight = (3**k).bit_length()
        for n in (n_tight, n_tight + 1):
            for p in sorted(small_primes(2**n - 3**k) - {2, 3}):
                if k % JointGroup(p).d != 0:
                    ray_ok = False
                ray_pairs += 1
    checker.check(
        'd | K on ray primes: every reference rung-prime '
        f'pair (k <= 8, {ray_pairs} pairs) has d | k',
        ray_ok,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
