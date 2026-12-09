#!/usr/bin/env python3
"""Evidence for L251 (Theorem S stabilization + prime-power terrain closure).

What this checks
----------------
1. Wieferich depths: w = nu_p(2^d - 1) = 1 at p in {3, 5, 7, 11,
   13}; w = 2 at p in {1093, 3511} (with d = 364 and 1755, exact
   minimality over the divisors of p - 1).
2. S(a) LTE with exact minimality: ord_{p^k}(2) = d p^{max(0, k-w)}
   at p in {3, 5, 7, 11, 13} to k = 8 and p in {1093, 3511} to
   k = 6 (--quick: k = 6 / k = 4).
3. S(b) kernel containment: 1 + p^k in <2> mod p^{k+1} for every
   k with w <= k <= 5, all seven primes; and the quotient order
   (p-1)p^{k-1}/ord_{p^k}(2) is the CONSTANT (p-1)p^{w-1}/d for
   w <= k <= 6.
4. S(c) one decision: membership of the compatible systems u = -1
   and u = 5 mod p^k in <2> is constant over w <= k <= 5, all
   seven primes.
5. S(d) the stall cut: 1 + p in <2> mod p^2 at every non-Wieferich
   test prime, NOT in <2> mod p^2 at 1093 and 3511; and
   u*_p(+1) = -(p-2)^{-1} is in <2> mod p but NOT mod p^2 at both
   Wieferich primes (the Theorem-W face).
6. Corollary T reduction: u*_{p^j}(s) == s * 2^{-1} mod p^2 for
   j in {2, 3}, both Wieferich p, both s (j-independence).
7. Corollary T verdicts: at p = 1093, -1 in <2> mod p^k for
   k <= 3 (2^{182} == -1 mod 1093 and mod 1093^2); at p = 3511,
   ord odd at every level k <= 4, so -1 never in <2> and
   2^e == -1 mod 3511^j is unsolvable — s = +1 attained, s = -1
   inventory-empty.
8. Fence-interior consistency: direct criterion evaluations
   u*_{p^j}(s) in <2> mod p^{jr} at (j, r) in {(2,1), (2,2),
   (2,3), (3,1), (3,2), (3,3)} (moduli up to 3511^9) match the
   level-2 decision, both Wieferich primes, both s (--quick drops
   (3,3)).
9. Terrain closure re-derivation: all 96 cells at q in {3, 5, 7,
   9, 25, 27} x r <= 8 x c (a = +1; s = c) — the direct criterion
   evaluation at modulus q^r equals the level-1 decision for the
   compatible system -s/(q-2), and equals brute-force final-step
   solvability at r = 1.

Membership u in <2> mod p^k uses the unique-subgroup test in the
cyclic group (Z/p^k)*: u in <2> iff u^{ord_{p^k}(2)} == 1. Exact
integer arithmetic only; deterministic. Exit 0 iff all pass.

Runtime: ~0.1 s (--quick and default full alike).
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

SMALL = (3, 5, 7, 11, 13)
WIEFERICH = (1093, 3511)


def factorize(n: Any) -> Any:
    """Compute factorize."""
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def ord2(modulus: Any, group_order: Any) -> Any:
    """Exact ord of 2 mod modulus by dividing group_order down."""
    order = group_order
    for prime in factorize(group_order):
        while order % prime == 0 and pow(2, order // prime, modulus) == 1:
            order //= prime
    if not (pow(2, order, modulus) == 1):
        raise AssertionError('check failed: pow(2, order, modulus) == 1')
    return order


def ord2_ppower(p: Any, k: Any) -> Any:
    """Compute ord2 ppower."""
    return ord2(p**k, (p - 1) * p ** (k - 1))


def in_two(u: Any, p: Any, k: Any) -> Any:
    """U in <2> mod p^k (cyclic unique-subgroup test)."""
    return pow(u, ord2_ppower(p, k), p**k) == 1


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'L251: Theorem S stabilization + prime-power terrain closure.'
    ).parse_args()
    checker = Checker()
    small_cap = 6 if arguments.quick else 8
    wief_cap = 4 if arguments.quick else 6

    # -- 1. Wieferich depths ------------------------------------------
    depth, base_order = {}, {}
    for p in SMALL + WIEFERICH:
        d = ord2(p, p - 1)
        base_order[p] = d
        w = 0
        value = pow(2, d) - 1
        while value % p == 0:
            w += 1
            value //= p
        depth[p] = w
    checker.check('w = 1 at p in {3,5,7,11,13}', all(depth[p] == 1 for p in SMALL))
    checker.check(
        'w = 2 at 1093 (d = 364) and 3511 (d = 1755)',
        depth[1093] == 2
        and depth[3511] == 2
        and base_order[1093] == 364
        and base_order[3511] == 1755,
    )

    # -- 2. LTE exact minimality --------------------------------------
    lte = True
    for p, cap in [(q, small_cap) for q in SMALL] + [(q, wief_cap) for q in WIEFERICH]:
        d, w = base_order[p], depth[p]
        for k in range(1, cap + 1):
            expected = d * p ** max(0, k - w)
            lte = lte and ord2_ppower(p, k) == expected
    checker.check(
        f'S(a) LTE minimality (small to k={small_cap}, Wieferich to k={wief_cap})', lte
    )

    # -- 3. kernel containment + constant quotient order --------------
    kernel_ok, index_ok = True, True
    for p in SMALL + WIEFERICH:
        d, w = base_order[p], depth[p]
        constant = (p - 1) * p ** (w - 1) // d
        for k in range(w, 6):
            kernel_ok = kernel_ok and in_two(1 + p**k, p, k + 1)
        for k in range(w, 7):
            group = (p - 1) * p ** (k - 1)
            index_ok = index_ok and group // ord2_ppower(p, k) == constant
    checker.check('S(b) kernel 1 + p^k in <2> mod p^{k+1}, w <= k <= 5', kernel_ok)
    checker.check('S(b) quotient order constant (p-1)p^{w-1}/d, w <= k <= 6', index_ok)

    # -- 4. one decision at level w -----------------------------------
    constant_membership = True
    for p in SMALL + WIEFERICH:
        w = depth[p]
        for u in (-1, 5):
            if u % p == 0:
                continue
            verdicts = {in_two(u % p**k, p, k) for k in range(w, 6)}
            constant_membership = constant_membership and len(verdicts) == 1
    checker.check(
        'S(c) membership of u in {-1, 5} constant over w <= k <= 5', constant_membership
    )

    # -- 5. the stall cut ---------------------------------------------
    checker.check(
        'S(d) 1 + p in <2> mod p^2 at non-Wieferich primes',
        all(in_two(1 + p, p, 2) for p in SMALL),
    )
    checker.check(
        'S(d) 1 + p NOT in <2> mod p^2 at 1093, 3511',
        all(not in_two(1 + p, p, 2) for p in WIEFERICH),
    )
    stall_face = True
    for p in WIEFERICH:
        u1 = (-pow(p - 2, -1, p)) % p
        u2 = (-pow(p - 2, -1, p**2)) % p**2
        stall_face = stall_face and in_two(u1, p, 1) and not in_two(u2, p, 2)
    checker.check(
        'u*_p(+1) in <2> mod p but NOT mod p^2 at both '
        'Wieferich primes (Theorem-W face)',
        stall_face,
    )

    # -- 6. Corollary T j-independent reduction ------------------------
    reduction = True
    for p in WIEFERICH:
        m = p**2
        for j in (2, 3):
            q = p**j
            for s in (1, -1):
                u_star = (-s * pow(q - 2, -1, m)) % m
                reduction = reduction and u_star == (s * pow(2, -1, m)) % m
    checker.check(
        'u*_{p^j}(s) == s * 2^{-1} mod p^2 for j in {2, 3}, both primes, both s',
        reduction,
    )

    # -- 7. the two Wieferich verdicts ---------------------------------
    checker.check(
        'p = 1093: 2^182 == -1 mod 1093 and mod 1093^2; -1 in <2> mod 1093^k, k <= 3',
        pow(2, 182, 1093) == 1092
        and pow(2, 182, 1093**2) == 1093**2 - 1
        and all(in_two(-1 % 1093**k, 1093, k) for k in range(1, 4)),
    )
    odd_orders = all(ord2_ppower(3511, k) % 2 == 1 for k in range(1, 5))
    checker.check(
        'p = 3511: ord odd at every level k <= 4; -1 never '
        'in <2> (s = -1 inventory-empty)',
        odd_orders and all(not in_two(-1 % 3511**k, 3511, k) for k in range(1, 5)),
    )

    # -- 8. fence-interior consistency (moduli up to 3511^9) ----------
    pairs = [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]
    if not arguments.quick:
        pairs.append((3, 3))
    consistent = True
    for p in WIEFERICH:
        for s in (1, -1):
            level2 = in_two((s * pow(2, -1, p**2)) % p**2, p, 2)
            for j, r in pairs:
                m = p ** (j * r)
                u_star = (-s * pow(p**j - 2, -1, m)) % m
                consistent = consistent and in_two(u_star, p, j * r) == level2
    checker.check(
        f'direct criterion at (j, r) in {pairs} matches the '
        'level-2 decision, both primes, both s',
        consistent,
    )

    # -- 9. terrain closure: 96 cells from the level-1 decision -------
    cells_ok, final_ok = True, 0
    for q, p, j in ((3, 3, 1), (9, 3, 2), (27, 3, 3), (5, 5, 1), (25, 5, 2), (7, 7, 1)):
        for s in (1, -1):
            level1 = in_two((-s * pow(q - 2, -1, p)) % p, p, 1)
            for r in range(1, 9):
                m = q**r
                u_star = (-s * pow(q - 2, -1, m)) % m
                direct = in_two(u_star, p, j * r)
                cells_ok = cells_ok and direct == level1
            solvable = any(pow(2, e, q) == s % q for e in range(1, q + 1))
            final_ok += solvable == level1
    checker.check(
        '96 cells at q in {3,5,7,9,25,27} x r <= 8 x s: direct '
        'criterion == level-1 decision',
        cells_ok,
    )
    checker.check(
        'r = 1 final-step brute force agrees at all 12 (q, s)', final_ok == 12
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
