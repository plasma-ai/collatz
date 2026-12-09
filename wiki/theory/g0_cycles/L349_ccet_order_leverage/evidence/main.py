"""Machine evidence for L349 (CCET order-leverage theorems).

Verifies, in exact arithmetic (integers and rationals) throughout:

1. S2 (antipode law): over every odd E in range and every odd divisor
   5 <= m <= 10^5 of 2^E - 9: (a) n = ord_m(2) even implies -3 not in
   <2> and the boxed zero fiber is empty; (b/c) n odd implies
   dlog_2(-3) == E(n+1)/2 (mod n) whenever -3 in <2>, and the direct
   boxed count N_0(2,E,m) equals the closed-form single-class box
   count; the nonzero-count regime (m = 7) exercises the closed form
   with N_0 > 0.
2. S2': whenever ord_m(2) >= E-1, N_0(2,E,m) = 0.
3. S2'': the full modulus d = 2^E - 9 has empty zero fiber (direct
   box check, no factoring), and 2^{E-1} - 1 < d grounds
   ord_d(2) >= E.
4. XOR classification: for every prime p >= 5 in range with
   9 in <2>: (-3 not in <2>) == (3 in <2>) XOR (ord_p(2) even),
   using the unique-subgroup membership test x in <2> <=> x^n = 1;
   all four (parity, kill) branches realized; full mode reproduces
   the census below 500,000 (30,611 primes, zero failures); p = 31
   shows the hypothesis 9 in <2> load-bearing.
5. J1(ii): exact-integer Ramanujan-sum verification of the
   exact-support second moment sum_{supp(c)=S} |A_S(c)|^2 = n_S G_S
   at every nonempty S for a battery of squarefree moduli (the inner
   character sum over exact-support c is a product of Ramanujan sums
   p[p | z] - 1, so the whole computation is integer-exact); G_S >= 0
   throughout.
6. Theorem J: |V_rho(r,m) - n^{r-1}/m| <= (1/m) sum_S (n/n_S)^{r-1}
   n_S G_S^{(r-1)/2} for every rho, as exact rationals, at r = 3 over
   a battery of squarefree m (k = 1, 2, 3) and at r = 5 on smaller
   moduli.
7. Sharpness: at r = 3 and m = 35, 77, 385 the maximal deviation
   EQUALS the Theorem J bound with exact rational equality.
8. r = 2 failure: at m = 127 the deviation exceeds the formal r = 2
   bound (integer comparison after squaring) — the r >= 3 hypothesis
   is load-bearing.

Runtime: ~0.2 s with --quick, ~0.5 s full (E <= 41, the 500,000 XOR
census, r = 5 at more moduli).
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from itertools import product
from typing import Any

from tools import Checker, evidence_parser


def ord_mod(a: Any, m: Any) -> Any:
    """Multiplicative order of a mod m (a coprime to m)."""
    x = a % m
    n = 1
    while x != 1:
        x = (x * a) % m
        n += 1
    return n


def sieve(limit: Any) -> Any:
    """Compute sieve."""
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b'\x00\x00'
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(flags[i * i :: i]))
    return [i for i in range(limit + 1) if flags[i]]


def prime_factors(n: Any, primes: Any) -> Any:
    """Compute prime factors."""
    out = []
    for p in primes:
        if p * p > n:
            break
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        out.append(n)
    return out


def n0_direct(E: Any, m: Any) -> Any:
    """Boxed zero-fiber count #{a in [1, E-1]: 2^a == -3 (mod m)}."""
    return sum(1 for a in range(1, E) if pow(2, a, m) == (-3) % m)


def dlog2(target: Any, m: Any, n: Any) -> Any:
    """Discrete log of target to base 2 mod m, or None."""
    x = 1
    for j in range(n):
        if x == target % m:
            return j
        x = (x * 2) % m
    return None


def subset_data(ps: Any) -> Any:
    """All nonempty subsets S of the prime list with (m_S, n_S, G_S)."""
    out = {}
    for mask in range(1, 1 << len(ps)):
        S = tuple(p for i, p in enumerate(ps) if mask >> i & 1)
        m_S = math.prod(S)
        out[S] = (m_S, ord_mod(2, m_S))
    data = []
    for S, (m_S, n_S) in out.items():
        lat = Fraction(0)
        for tmask in range(1 << len(S)):
            T = tuple(p for i, p in enumerate(S) if tmask >> i & 1)
            m_T = math.prod(T) if T else 1
            n_T = ord_mod(2, m_T) if T else 1
            lat += (-1) ** (len(S) - len(T)) * Fraction(m_T, n_T)
        data.append((S, m_S, n_S, n_S * lat))  # G_S = n_S * lattice sum
    return data


def v_counts(r: Any, m: Any) -> Any:
    """E-free fiber counts V_rho(r, m) for all rho mod m."""
    n = ord_mod(2, m)
    pw = [pow(2, x, m) for x in range(n)]
    counts = [0] * m
    base = pow(3, r - 1, m)
    coeffs = [pow(3, r - 1 - i, m) for i in range(1, r)]
    for xs in product(range(n), repeat=r - 1):
        v = base
        for c, x in zip(coeffs, xs):
            v += c * pw[x]
        counts[v % m] += 1
    return n, counts


def j_bound(r: Any, m: Any, ps: Any) -> Any:
    """Theorem J right side as an exact Fraction (r odd)."""
    if not ((r - 1) % 2 == 0):
        raise AssertionError('check failed: (r - 1) % 2 == 0')
    n = ord_mod(2, m)
    total = Fraction(0)
    for _S, _m_S, n_S, G_S in subset_data(ps):
        total += Fraction(n, n_S) ** (r - 1) * n_S * G_S ** ((r - 1) // 2)
    return total / m


def main() -> None:
    """Run the evidence verification suite."""
    parser = evidence_parser(__doc__.splitlines()[0])
    args = parser.parse_args()
    checker = Checker()
    quick = args.quick

    # -- 1-3. Theorem S2, S2', S2'' ----------------------------------
    e_max = 25 if quick else 41
    m_cap = 100000
    cases = 0
    ok_a = ok_bc = ok_s2p = ok_s2pp = True
    nonzero_seen = 0
    for E in range(5, e_max + 1, 2):
        d = (1 << E) - 9
        # small odd divisors of d (S2 per-m clauses)
        for m in range(5, min(d, m_cap) + 1, 2):
            if d % m:
                continue
            cases += 1
            n = ord_mod(2, m)
            t = dlog2(-3, m, n)
            n0 = n0_direct(E, m)
            if n % 2 == 0:
                ok_a = ok_a and t is None and n0 == 0
            else:
                antipode = E * (n + 1) // 2 % n
                if t is not None:
                    ok_bc = ok_bc and t == antipode
                    closed = sum(1 for a in range(1, E) if a % n == antipode)
                else:
                    closed = 0
                ok_bc = ok_bc and n0 == closed
                if n0 > 0:
                    nonzero_seen += 1
            if n >= E - 1:
                ok_s2p = ok_s2p and n0 == 0
        # full modulus (S2''), direct box check -- no factoring
        ok_s2pp = ok_s2pp and d > (1 << (E - 1)) - 1 and n0_direct(E, d) == 0
    checker.check(
        f'S2(a): n even kills E-free, all {cases} divisor cases to E = {e_max}', ok_a
    )
    checker.check(
        'S2(b/c): forced antipode dlog and closed-form box count match direct counts',
        ok_bc,
    )
    checker.check(
        'S2(b/c): nonzero-count regime exercised '
        f'({nonzero_seen} cases with N_0 > 0, incl. m = 7)',
        nonzero_seen > 0,
    )
    checker.check("S2': ord_m(2) >= E-1 implies empty boxed zero fiber", ok_s2p)
    checker.check(
        "S2'': full modulus d = 2^E - 9 killed, size input 2^{E-1} - 1 < d", ok_s2pp
    )

    # -- 4. XOR classification ---------------------------------------
    p_max = 50000 if quick else 500000
    primes = sieve(p_max)
    small = [p for p in primes if p * p <= p_max] + [2]
    census = 0
    ok_xor = True
    branches = set()
    for p in primes:
        if p < 5:
            continue
        # n = ord_p(2) via the factored group order
        n = p - 1
        for q in set(prime_factors(p - 1, small)):
            while n % q == 0 and pow(2, n // q, p) == 1:
                n //= q
        if pow(9, n, p) != 1:  # hypothesis: 9 in <2>
            continue
        census += 1
        kill = pow(-3, n, p) != 1  # -3 not in <2>
        three_in = pow(3, n, p) == 1
        even = n % 2 == 0
        ok_xor = ok_xor and kill == (three_in ^ even)
        branches.add((three_in, even))
    checker.check(
        f'XOR classification: every prime p < {p_max} with '
        f'9 in <2> ({census} primes), zero failures',
        ok_xor,
    )
    checker.check(
        'XOR: all four (3 in <2>, parity) branches realized', len(branches) == 4
    )
    if not quick:
        checker.check(
            'XOR: census below 500,000 reproduces 30,611 primes', census == 30611
        )
    # p = 31: hypothesis load-bearing
    p = 31
    n = ord_mod(2, p)
    checker.check(
        'XOR hypothesis load-bearing at p = 31: 9 not in <2>, '
        'criterion predicts no kill, yet -3 not in <2>',
        pow(9, n, p) != 1 and n % 2 == 1 and pow(3, n, p) != 1 and pow(-3, n, p) != 1,
    )

    # -- 5. J1(ii): exact-integer Ramanujan-sum second moment ---------
    ok_j1 = ok_gs = True
    for ps in ([5, 7], [5, 7, 11], [7, 11, 13]):
        for S, m_S, n_S, G_S in subset_data(ps):
            ok_gs = ok_gs and G_S >= 0
            pw = [pow(2, x, m_S) for x in range(n_S)]
            total = 0
            for x in range(n_S):
                for y in range(n_S):
                    z = pw[x] - pw[y]
                    term = 1
                    for p in S:
                        term *= (p - 1) if z % p == 0 else -1
                    total += term
            ok_j1 = ok_j1 and total == n_S * G_S
    checker.check(
        'J1(ii): exact-support second moment = n_S G_S, '
        'exact-integer Ramanujan sums, every S of 35, 385, 1001',
        ok_j1,
    )
    checker.check('J1: G_S >= 0 at every subset', ok_gs)

    # -- 6. Theorem J bound ------------------------------------------
    battery = [
        (3, 35, [5, 7]),
        (3, 77, [7, 11]),
        (3, 385, [5, 7, 11]),
        (3, 91, [7, 13]),
        (3, 115, [5, 23]),
        (3, 1001, [7, 11, 13]),
        (3, 127, [127]),
        (3, 23, [23]),
        (5, 35, [5, 7]),
    ]
    if not quick:
        battery += [(5, 91, [7, 13]), (5, 77, [7, 11])]
    ok_j = True
    devs = {}
    for r, m, ps in battery:
        n, counts = v_counts(r, m)
        bound = j_bound(r, m, ps)
        main_term = Fraction(n ** (r - 1), m)
        dev = max(abs(c - main_term) for c in counts)
        ok_j = ok_j and dev <= bound
        devs[(r, m)] = (dev, bound)
    checker.check(
        f'Theorem J: bound holds at every rho, {len(battery)} '
        '(r, m) cells, exact rationals',
        ok_j,
    )

    # -- 7. Sharpness at r = 3 ---------------------------------------
    for m in (35, 77, 385):
        dev, bound = devs[(3, m)]
        checker.check(
            f'sharpness: exact rational equality at r = 3, m = {m}', dev == bound
        )

    # -- 8. r = 2 failure --------------------------------------------
    p = 127
    n = ord_mod(2, p)
    pw = {pow(2, x, p) for x in range(n)}
    counts = [0] * p
    for v in pw:
        counts[(3 + v) % p] += 1
    dev = max(abs(c * p - n) for c in counts)  # p * |V - n/p|
    # r = 2 bound (k = 1): n sqrt(p - n) / p; compare squares
    checker.check(
        'r = 2 failure: at m = 127 the deviation exceeds the '
        'formal r = 2 bound (r >= 3 load-bearing)',
        dev * dev > n * n * (p - n) and n == 7,
    )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
