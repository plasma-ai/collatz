#!/usr/bin/env python3
"""Reviewer's independent checks for L26 (fresh-context review, 2026-09-18).

Routes deliberately differ from evidence/main.py:
  A. (B2) rho by Horner recursion rho_{k+1} = 3 rho_k + 2^{s_k} (not the
     closed sum), against direct Syr iteration, large random n, L <= 40.
  B. "class-determined" (constant on the class) <=> (B1) predicate
     v2(3r+1) < d, checked on sampled members for d <= 9; multi-block
     version for L <= 6 against a greedy-length computed by member
     scanning (not by residue reduction).
  C. Emptiness of (C1)+(C2): the 2-adic point -1/3 lies in some class of
     every finite dyadic partition; that class's first valuation is not
     constant. (i) numeric check of the bad residue for d <= 24;
     (ii) exhaustive enumeration of all dyadic partitions of the odd
     integers with d_max <= 6.
  D. Threshold N_c by the formula vs. brute-force scan of class members
     for the first member satisfying the (C4) obligation by direct
     iteration (random gauges, classes, margins).
  E. Discretization Psi and descent transfer on random rational data;
     wedge exhibited when Psi(n) = 0.
  F. Remark 4 probe: slack s_greedy - (d-1) over all classes d <= 10 for
     3n+1, 3n-1, 5n+1.
Exact arithmetic only. Exit 0 iff every check passes.
"""

import random
import sys
from fractions import Fraction

random.seed(20260918)


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def syr(n, a=3, b=1):
    m = a * n + b
    v = v2(m)
    return m >> v, v


def orbit_vals(n, L, a=3, b=1):
    vs = []
    for _ in range(L):
        n, v = syr(n, a, b)
        vs.append(v)
    return vs, n


# ---------------------------------------------------------------- A
def check_A():
    for _ in range(400):
        n = random.getrandbits(random.randint(8, 200)) | 1
        L = random.randint(1, 40)
        vs, m = orbit_vals(n, L)
        rho, s = 0, 0
        for v in vs:  # Horner: rho_{k+1} = 3 rho_k + 2^{s_k}, s_{k+1} = s_k + v
            rho = 3 * rho + 2 ** s
            s += v
        num = 3 ** L * n + rho
        if num % 2 ** s != 0 or num // 2 ** s != m:
            print(f"A FAIL n={n} L={L}")
            return False
    # also at n = 1 (the fixed point), where vs = [2]*L
    for L in range(1, 12):
        vs, m = orbit_vals(1, L)
        rho, s = 0, 0
        for v in vs:
            rho = 3 * rho + 2 ** s
            s += v
        if (3 ** L + rho) // 2 ** s != 1 or rho != 4 ** L - 3 ** L:
            print(f"A FAIL at n=1 L={L}")
            return False
    print("A (B2) via Horner recursion: 400 random (n, L<=40) + n=1: ok")
    return True


# ---------------------------------------------------------------- B
def first_vals_constant(r, d, L, members=24):
    """Are the first L valuations constant over `members` class members?"""
    ref = None
    for k in range(members):
        n = r + 2 ** d * k
        vs, _ = orbit_vals(n, L)
        if ref is None:
            ref = vs
        elif vs != ref:
            return False
    return True


def greedy_len_by_residue(r, d, a=3, b=1):
    """(B1) iteration exactly as the proof states it."""
    L = 0
    while True:
        v = v2(a * r + b)
        if v >= d:
            return L
        r = ((a * r + b) >> v) % 2 ** (d - v)
        d -= v
        L += 1


def check_B():
    for d in range(1, 10):
        for r in range(1, 2 ** d, 2):
            const1 = first_vals_constant(r, d, 1)
            pred = v2(3 * r + 1) < d
            if const1 != pred:
                print(f"B FAIL one-block r={r} d={d}: const={const1} pred={pred}")
                return False
            g = greedy_len_by_residue(r, d)
            for L in range(1, 7):
                c = first_vals_constant(r, d, L)
                if c != (g >= L):
                    print(f"B FAIL L={L} r={r} d={d}: const={c} greedy={g}")
                    return False
    print("B class-determined (constant on class) <=> (B1) determination, "
          "d<=9, L<=6, 24 members each: ok")
    return True


# ---------------------------------------------------------------- C
def bad_residue(d):
    """r in [1, 2^d) odd with 3r+1 = 0 mod 2^d."""
    inv3 = pow(3, -1, 2 ** d)
    return (-inv3) % 2 ** d


def dyadic_partitions(r, d, dmax):
    """All partitions of class (r,d) into classes of depth <= dmax."""
    yield [(r, d)]
    if d < dmax:
        for left in dyadic_partitions(r, d + 1, dmax):
            for right in dyadic_partitions(r + 2 ** d, d + 1, dmax):
                yield left + right


def check_C():
    for d in range(1, 25):
        r = bad_residue(d)
        if r % 2 != 1 or (3 * r + 1) % 2 ** d != 0:
            print(f"C FAIL bad residue d={d}")
            return False
        if greedy_len_by_residue(r, d) != 0:
            print(f"C FAIL bad residue determined d={d}")
            return False
        if first_vals_constant(r, d, 1, members=4):
            print(f"C FAIL bad residue constant d={d}")
            return False
    count = 0
    for dmax in range(1, 7):
        for part in dyadic_partitions(1, 1, dmax):
            count += 1
            # sanity: it is a partition of the odd residues mod 2^dmax
            covered = set()
            for (r, d) in part:
                for lift in range(r, 2 ** dmax, 2 ** d):
                    assert lift not in covered
                    covered.add(lift)
            assert len(covered) == 2 ** (dmax - 1)
            if all(greedy_len_by_residue(r, d) >= 1 for (r, d) in part):
                print(f"C FAIL: partition with all first blocks determined: {part}")
                return False
    print(f"C emptiness of (C1)+(C2): bad residue d<=24 ok; all {count} dyadic "
          f"partitions with d_max<=6 have an undetermined class: ok")
    return True


# ---------------------------------------------------------------- D
def obligation(n, L, tau, gamma, q):
    _, m = orbit_vals(n, L)
    g = (lambda x: gamma[x % 2 ** tau]) if tau else (lambda x: Fraction(1))
    return Fraction(m) * g(m) <= q * n * g(n)


def rand_frac(lo, hi):
    den = random.randint(1, 50)
    return Fraction(random.randint(lo * den, hi * den), den)


def check_D():
    tested = 0
    both_sides = 0
    for _ in range(3000):
        d = random.randint(2, 9)
        r = random.randrange(1, 2 ** d, 2)
        g = greedy_len_by_residue(r, d)
        if g == 0:
            continue
        L = random.randint(1, g)
        vs, _ = orbit_vals(r, L)
        s = sum(vs)
        tau = random.randint(0, min(3, d - s))
        gamma = {x: rand_frac(1, 20) for x in range(1, 2 ** tau, 2)} if tau else {}
        q = Fraction(random.randint(1, 99), 100)
        # formula (statement / proof)
        rho, sp = 0, 0
        for v in vs:
            rho = 3 * rho + 2 ** sp
            sp += v
        gs = gamma[r % 2 ** tau] if tau else Fraction(1)
        _, end = orbit_vals(r, L)
        ge = gamma[end % 2 ** tau] if tau else Fraction(1)
        K = q * gs * 2 ** s - 3 ** L * ge
        if K <= 0:
            continue
        tested += 1
        bound = Fraction(rho) * ge / K
        Nc = max(1, -(-bound.numerator // bound.denominator))
        # brute-force scan: first class member satisfying the obligation
        n = r
        first_ok = None
        while True:
            if obligation(n, L, tau, gamma, q):
                first_ok = n
                break
            n += 2 ** d
            if n > Nc + 2 ** d:
                break
        # smallest member >= Nc
        smallest_ge = r + max(0, -(-(Nc - r) // 2 ** d)) * 2 ** d
        if first_ok != smallest_ge:
            print(f"D FAIL r={r} d={d} L={L} tau={tau} q={q} Nc={Nc} "
                  f"first_ok={first_ok} smallest_ge={smallest_ge}")
            return False
        if smallest_ge > r:
            both_sides += 1
        # a few members above
        for k in range(1, 4):
            if not obligation(smallest_ge + k * 2 ** d, L, tau, gamma, q):
                print(f"D FAIL above threshold r={r} d={d}")
                return False
    print(f"D threshold formula vs brute-force scan: {tested} random passing "
          f"combos, {both_sides} with members below N_c: ok")
    return tested > 200 and both_sides > 20


# ---------------------------------------------------------------- E
def psi(phi, gmax, q):
    t = 0
    while not phi <= gmax * q ** (-t):
        t += 1
    return t


def check_E():
    wedge = 0
    for _ in range(2000):
        q = Fraction(random.randint(1, 99), 100)
        gmax = rand_frac(1, 30)
        phin = rand_frac(1, 3000)
        phim = q * phin - rand_frac(0, 5) / 7  # Phi(m) <= q Phi(n)
        if phim <= 0:
            continue
        tn, tm = psi(phin, gmax, q), psi(phim, gmax, q)
        if tn >= 1 and not tm < tn:
            print(f"E FAIL transfer phin={phin} phim={phim} q={q} gmax={gmax}")
            return False
        if tn == 0 and tm == 0:
            wedge += 1
    # positivity: n > gmax/gmin gives Phi(n) >= n gmin > gmax, Psi >= 1
    for _ in range(500):
        gmin = rand_frac(1, 10) / 3
        gmax = gmin * rand_frac(1, 1000)
        n = gmax // gmin + 1
        if not (n * gmin > gmax and psi(n * gmin, gmax, Fraction(1, 2)) >= 1):
            print("E FAIL positivity")
            return False
    print(f"E descent transfer ok on random data; wedge Psi(n)=Psi(m)=0 seen "
          f"{wedge} times (needs Psi(n)>=1): ok")
    return wedge > 0


# ---------------------------------------------------------------- F
def check_F():
    for (a, b) in ((3, 1), (3, -1), (5, 1)):
        max_excess, attained, not_attained, example = -10 ** 9, 0, 0, None
        for d in range(1, 11):
            for r in range(1, 2 ** d, 2):
                L = greedy_len_by_residue(r, d, a, b)
                vs, _ = orbit_vals(r, L, a, b)
                s = sum(vs)
                max_excess = max(max_excess, s - (d - 1))
                if s == d - 1:
                    attained += 1
                else:
                    not_attained += 1
                    if example is None:
                        example = (r, d, vs, s)
        print(f"F map {a}n{b:+d}: max(s_greedy-(d-1)) = {max_excess}; classes "
              f"attaining s=d-1: {attained}; not attaining: {not_attained}; "
              f"first non-attaining (r,d,vs,s) = {example}")
        if max_excess != 0:
            return False
    return True


def main():
    ok = True
    for f in (check_A, check_B, check_C, check_D, check_E, check_F):
        ok = f() and ok
    print("independent checks:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
