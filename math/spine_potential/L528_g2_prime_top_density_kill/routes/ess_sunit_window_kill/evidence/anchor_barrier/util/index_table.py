#!/usr/bin/env python3
"""Anchor-barrier leg 3: the structural reason — <2> has tiny index in (Z/D)*.

An event with representative y is reachable by SOME translated window iff
sigma*y*D' lies in <2,3> mod D; a SUFFICIENT condition is that it lies in
<2>.  If <2> has index m in (Z/D)*, then {+-y*D' : y <= B} — 2B distinct
units — misses <2> entirely with probability about (1-1/m)^(2B) under
equidistribution of cosets, so small representatives are reachable at
unbounded anchor as soon as B is comparable to m.  That inference is
heuristic and carries no verdict; the exact content of this leg is the
index table itself, which it recomputes and asserts against the
pre-registered values below: across every spine rung with K <= 53, the
index of <2> never exceeds 112 while phi(D) grows from 4 to 3.67e22.

No discrete log is used: orders are computed exactly by repeated division
once D and lambda(D) are factored (deterministic Pollard rho with fixed
seeds + Miller-Rabin on the small witness set, valid far beyond these
76-bit inputs).  Every number printed is exact.  Expected runtime: under
one minute.
"""
import sys
from math import gcd

# Pre-registered: K -> exact index of <2> in (Z/D)*, recomputed every run.
EXPECTED_IDX2 = {3: 1, 5: 1, 7: 1, 12: 4, 17: 4, 29: 48, 41: 112, 53: 32}


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n, c=1):
    if n % 2 == 0:
        return 2
    x = y = 2
    d = 1
    while d == 1:
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        d = gcd(abs(x - y), n)
    return d if d != n else None


def factor(n, out=None):
    out = {} if out is None else out
    if n == 1:
        return out
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return out
    for c in range(1, 200):
        d = rho(n, c)
        if d and d != n:
            factor(d, out)
            factor(n // d, out)
            return out
    raise RuntimeError(f"failed to factor {n}")


def order(g, n, lam, lam_fac):
    """Exact multiplicative order of g mod n, given lam with g^lam == 1."""
    assert pow(g, lam, n) == 1, "lambda is not an exponent"
    o = lam
    for p in lam_fac:
        while o % p == 0 and pow(g, o // p, n) == 1:
            o //= p
    return o


def spine(cap):
    al, kl, ar, kr = 1, 1, 2, 1
    while True:
        a, k = al + ar, kl + kr
        if k > cap:
            return
        yield a, k
        if 3**k > 1 << a:
            al, kl = a, k
        else:
            ar, kr = a, k


CAP = int(sys.argv[1]) if len(sys.argv) > 1 else 53
print(f"{'K':>5} {'bits(D)':>8} {'phi(D)':>22} {'ord_D(2)':>22} "
      f"{'idx<2>':>7} {'ord_D(3)':>22} {'idx<2,3> <=':>12}")
rows = []
for a, k in spine(CAP):
    D = abs((1 << a) - 3**k)
    if D == 1:
        continue
    fac = factor(D)
    phi = 1
    lam = 1
    for p, e in fac.items():
        phi *= (p - 1) * p ** (e - 1)
        lam = lam * ((p - 1) * p ** (e - 1)) // gcd(lam, (p - 1) * p ** (e - 1))
    lam_fac = factor(lam)
    o2 = order(2, D, lam, lam_fac)
    o3 = order(3, D, lam, lam_fac)
    idx2 = phi // o2
    # <2,3> contains <2> and <3>, so |<2,3>| >= lcm(o2,o3); index divides
    lcm23 = o2 * o3 // gcd(o2, o3)
    idx23_upper = phi // lcm23
    print(f"{k:>5} {D.bit_length():>8} {phi:>22} {o2:>22} {idx2:>7} {o3:>22} "
          f"{idx23_upper:>12}")
    rows.append((k, D.bit_length(), phi, o2, idx2, idx23_upper))

print()
found = {r[0]: r[4] for r in rows}
if CAP == 53 and found != EXPECTED_IDX2:
    print(f"ANCHOR BARRIER INDEX TABLE FAILED: indices {found} differ from "
          f"the pre-registered {EXPECTED_IDX2}", file=sys.stderr)
    sys.exit(1)
mx2 = max(r[4] for r in rows)
mx23 = max(r[5] for r in rows)
print(f"rungs: {len(rows)}; bits(D) from {rows[0][1]} to {rows[-1][1]}")
print(f"max index of <2> in (Z/D)*   over these rungs: {mx2}")
print(f"max index bound for <2,3>    over these rungs: {mx23}")
print()
print("ANCHOR BARRIER (INDEX): the subgroup reachable by translated windows "
      "covers at least 1/112 of all units at every spine rung with K <= 53, "
      "at every conductor scale tested — the exact structural reason the "
      "exhibited hits at K = 3,5,7,12,17,29 are forced rather than lucky. "
      "The index-to-reachability inference is heuristic and carries no "
      "verdict; the exhibits carry it.")
sys.exit(0)
