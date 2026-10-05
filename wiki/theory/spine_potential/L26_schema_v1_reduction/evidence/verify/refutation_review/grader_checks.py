#!/usr/bin/env python3
"""Grader's spot checks for the L26 review (subject 2026-09-18).

G1. Reviewer's Finding 1 re-derived: for every d in 1..30 the residue
    r* = -3^{-1} mod 2^d is odd, has v2(3 r* + 1) >= d, and its two
    members r*, r* + 2^d have different first valuations; and for every
    class (r, d) with d <= 12, "first valuation constant on the class"
    <=> v2(3r+1) < d (tested on 16 members), so the class containing
    r* can never satisfy (C2).
G2. End-to-end descent step (L24 case (b)) on random single classes
    that pass (C2)-(C4): for class members n >= N** whose window does
    not pass 1, Psi(Syr^L n) < Psi(n) with Psi defined exactly as in
    the proof, the start/end gauge residues are class-constant, and
    members in [N_c, N**) with Psi = 0 satisfy n <= gmax/gmin.
G3. Threshold exactness by direct iteration: members below N_c violate
    the obligation, members at/above satisfy it.
Exact arithmetic. Exit 0 iff all pass.
"""

import random
import sys
from fractions import Fraction

random.seed(1926)


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def syr(n):
    m = 3 * n + 1
    v = v2(m)
    return m >> v, v


def window(n, L):
    vs = []
    for _ in range(L):
        n, v = syr(n)
        vs.append(v)
    return vs, n


def check_G1():
    for d in range(1, 31):
        mod = 2 ** d
        inv3 = pow(3, -1, mod)
        rstar = (-inv3) % mod
        if rstar % 2 == 0:
            print(f"G1 FAIL: r* even at d={d}")
            return False
        if v2(3 * rstar + 1) < d:
            print(f"G1 FAIL: v2(3r*+1) < d at d={d}")
            return False
        if window(rstar, 1)[0] == window(rstar + mod, 1)[0]:
            print(f"G1 FAIL: first valuations agree at d={d}")
            return False
    for d in range(1, 13):
        for r in range(1, 2 ** d, 2):
            vals = {window(r + 2 ** d * k, 1)[0][0] for k in range(16)}
            const = len(vals) == 1
            if const != (v2(3 * r + 1) < d):
                print(f"G1 FAIL: constancy mismatch r={r} d={d}")
                return False
    print("G1 emptiness of (C1)+(C2): bad residue d<=30, constancy<=>B1 d<=12: ok")
    return True


def greedy_len(r, d):
    L = 0
    while True:
        v = v2(3 * r + 1)
        if v >= d:
            return L
        r = ((3 * r + 1) >> v) % 2 ** (d - v)
        d -= v
        L += 1


def psi(phi, gmax, q):
    t = 0
    while phi > gmax * q ** (-t):
        t += 1
    return t


def rand_frac(lo, hi):
    return Fraction(random.randint(lo, hi), random.randint(1, 13))


def check_G2_G3():
    tested = descents = base_zero = below_checked = 0
    for _ in range(6000):
        d = random.randint(1, 10)
        r = random.randrange(1, 2 ** d, 2)
        g = greedy_len(r, d)
        if g == 0:
            continue
        L = random.randint(1, g)
        vs, _ = window(r, L)
        s = sum(vs)
        if not s <= d - 1:
            print(f"G2 FAIL: determined window with s > d-1 r={r} d={d}")
            return False
        tau = random.randint(0, min(3, d - s))
        gamma = ({x: rand_frac(1, 40) for x in range(1, 2 ** tau, 2)}
                 if tau else {1: Fraction(1)})
        gm = (lambda x: gamma[x % 2 ** tau]) if tau else (lambda x: Fraction(1))
        q = Fraction(random.randint(1, 99), 100)
        # end residue from the class representative
        _, end_r = window(r, L)
        g_start, g_end = gm(r), gm(end_r)
        # rho by the closed sum of (B2)
        sp = [0]
        for v in vs:
            sp.append(sp[-1] + v)
        rho = sum(3 ** (L - i) * 2 ** sp[i - 1] for i in range(1, L + 1))
        K = q * g_start * 2 ** s - 3 ** L * g_end
        if K <= 0:
            continue
        tested += 1
        bound = Fraction(rho) * g_end / K
        Nc = max(1, -(-bound.numerator // bound.denominator))
        gmax, gmin = max(gamma.values()), min(gamma.values())
        Nss = max(Nc, gmax // gmin + 1)
        # G3: members below N_c violate; first 6 at/above satisfy
        n = r
        while n < Nc:
            if n >= 3:
                _, m = window(n, L)
                if Fraction(m) * gm(m) <= q * n * g_start:
                    print(f"G3 FAIL: holds below N_c r={r} d={d} n={n}")
                    return False
                below_checked += 1
            n += 2 ** d
        for k in range(6):
            nn = n + k * 2 ** d
            _, m = window(nn, L)
            if not Fraction(m) * gm(m) <= q * nn * g_start:
                print(f"G3 FAIL: violated at/above N_c r={r} d={d} n={nn}")
                return False
        # G2: members >= N** descend strictly in Psi unless window hits 1
        first = r + max(0, -(-(Nss - r) // 2 ** d)) * 2 ** d
        for k in range(30):
            nn = first + k * 2 ** d
            if nn % 2 ** tau != r % 2 ** tau if tau else False:
                print("G2 FAIL: start residue not constant")
                return False
            m = nn
            hit_one = False
            for _ in range(L):
                m, _ = syr(m)
                if m == 1:
                    hit_one = True
            if hit_one:
                continue
            if tau and m % 2 ** tau != end_r % 2 ** tau:
                print(f"G2 FAIL: end residue not constant r={r} d={d} n={nn}")
                return False
            phin, phim = nn * gm(nn), m * gm(m)
            if not phim <= q * phin:
                print(f"G2 FAIL: Phi not contracted r={r} d={d} n={nn}")
                return False
            tn, tm = psi(phin, gmax, q), psi(phim, gmax, q)
            if not (tn >= 1 and tm < tn):
                print(f"G2 FAIL: no strict Psi descent r={r} d={d} n={nn} "
                      f"Psi(n)={tn} Psi(n')={tm}")
                return False
            descents += 1
        # members in [N_c, N**) with Psi = 0 must be <= gmax/gmin
        n = r + max(0, -(-(Nc - r) // 2 ** d)) * 2 ** d
        while n < Nss:
            if n >= 3 and psi(n * gm(n), gmax, q) == 0:
                if not n <= gmax / gmin:
                    print(f"G2 FAIL: Psi=0 member above gmax/gmin n={n}")
                    return False
                base_zero += 1
            n += 2 ** d
    print(f"G2/G3: {tested} passing random classes; {descents} strict Psi "
          f"descents above N**; {below_checked} sub-threshold violations; "
          f"{base_zero} Psi=0 members confined below gmax/gmin: ok")
    return tested > 500 and descents > 5000 and below_checked > 0


def check_G3_inflated():
    """Inflated thresholds: pick tau >= 1 classes whose start and end gauge
    residues differ, tune gamma[end] so K = 3^L * eps is tiny, and scan
    EVERY class member below N_c (capped at 2*10^5) for a violation."""
    tested = below = 0
    for _ in range(4000):
        d = random.randint(2, 9)
        r = random.randrange(1, 2 ** d, 2)
        g = greedy_len(r, d)
        if g == 0:
            continue
        L = random.randint(1, g)
        vs, end_r = window(r, L)
        s = sum(vs)
        if d - s < 1:
            continue
        tau = random.randint(1, min(3, d - s))
        if r % 2 ** tau == end_r % 2 ** tau:
            continue
        gamma = {x: rand_frac(1, 40) for x in range(1, 2 ** tau, 2)}
        q = Fraction(random.randint(50, 99), 100)
        g_start = gamma[r % 2 ** tau]
        eps = Fraction(1, random.randint(1000, 100000))
        gamma[end_r % 2 ** tau] = q * g_start * 2 ** s / 3 ** L - eps
        if gamma[end_r % 2 ** tau] <= 0:
            continue
        g_end = gamma[end_r % 2 ** tau]
        K = q * g_start * 2 ** s - 3 ** L * g_end
        assert K == 3 ** L * eps > 0
        sp = [0]
        for v in vs:
            sp.append(sp[-1] + v)
        rho = sum(3 ** (L - i) * 2 ** sp[i - 1] for i in range(1, L + 1))
        bound = Fraction(rho) * g_end / K
        Nc = max(1, -(-bound.numerator // bound.denominator))
        if Nc > 200000:
            continue
        tested += 1
        gm = lambda x: gamma[x % 2 ** tau]
        n = r
        while n < Nc:
            if n >= 3:
                _, m = window(n, L)
                if Fraction(m) * gm(m) <= q * n * g_start:
                    print(f"G3i FAIL: holds below N_c r={r} d={d} n={n}")
                    return False
                below += 1
            n += 2 ** d
        for k in range(4):
            nn = n + k * 2 ** d
            _, m = window(nn, L)
            if not Fraction(m) * gm(m) <= q * nn * g_start:
                print(f"G3i FAIL: violated at/above N_c r={r} d={d} n={nn}")
                return False
    print(f"G3 inflated thresholds: {tested} classes, {below} sub-threshold "
          f"members all violate, first members at/above all satisfy: ok")
    return tested > 100 and below > 5000


def main():
    ok = check_G1()
    ok = check_G2_G3() and ok
    ok = check_G3_inflated() and ok
    print("grader checks:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
