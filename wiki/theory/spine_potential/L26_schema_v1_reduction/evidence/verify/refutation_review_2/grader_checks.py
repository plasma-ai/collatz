#!/usr/bin/env python3
"""Grader's own checks for the second refutation review of L26.

Written by the grader from the frozen statement and proof; imports
nothing from the author's evidence or the reviewer's legs.

G1  Emptiness by (C1)+(C2) alone. For the maps 3n+1, 3n-1, 5n+1 and
    every maximal depth D = 1..16, the odd residue x = -b/a mod 2^D lies,
    for every depth d <= D, in the class (x mod 2^d, d), and two members
    of that class have different first block valuations. So any finite
    class list partitioning the odd integers has a class with no
    class-determined first block, against (C2) with L_c >= 1: no
    schema-v1 certificate exists, and the implication holds vacuously
    as well as by the proof.
G2  Threshold exactness at large thresholds and descent above N**. For
    3n+1, tau = 1..4, every class (r, d) with tau <= d <= 9 and every
    determined window length L that passes (C3), the gauge is tuned so
    that K_c is a small positive rational and the exact bound
    rho_c g_end / K_c is large. rho_c is built by the recursion
    rho <- 3 rho + 2^{s_{i-1}} (the (B2) induction step), the
    statement's closed sum is compared with it, and the obligation is
    evaluated on actual orbits at every class member in a band around
    the bound: it must hold exactly at members n >= N_c =
    max(1, ceil(bound)) and fail below. At the first members
    n >= N** the potential Psi must be >= 1 and drop strictly at
    Syr^L(n) unless 1 occurs in the window.
G3  Finding F1's figures by a second route: for the three maps and
    d = 1..10, the room (d - 1) - s of every nonempty (B1) window equals
    (remaining depth - 1) at the stop, with minimum 0 and maximum 8, and
    s never exceeds d - 1.

Exact integers and Fractions only. Deterministic. Exit 0 iff all pass.
Rerun from the repository root:

    python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/grader_checks.py
"""

import sys
from fractions import Fraction

MAPS = ((3, 1), (3, -1), (5, 1))


def nu2(m):
    """2-adic valuation of a nonzero integer."""
    v = 0
    while m % 2 == 0:
        m //= 2
        v += 1
    return v


def block(n, a, b):
    m = a * n + b
    v = nu2(m)
    return m // 2 ** v, v


def window(r, d, a, b):
    """(B1) iteration: (valuations, end residue, end depth)."""
    vs = []
    while True:
        m = a * r + b
        v = nu2(m)
        if v >= d:
            return vs, r, d
        vs.append(v)
        r, d = (m // 2 ** v) % 2 ** (d - v), d - v


def g1():
    for a, b in MAPS:
        for D in range(1, 17):
            x = (-b * pow(a, -1, 2 ** D)) % 2 ** D
            if x % 2 == 0:
                print(f"G1 FAIL even residue a={a} b={b} D={D}")
                return False
            for d in range(1, D + 1):
                r = x % 2 ** d
                firsts = {block(r + 2 ** d * k, a, b)[1] for k in range(4)}
                if len(firsts) < 2:
                    print(f"G1 FAIL determined first block a={a} b={b} "
                          f"D={D} d={d}")
                    return False
    print("G1 emptiness: 3 maps, D = 1..16, every depth d <= D: the class "
          "of -b/a mod 2^d has no determined first block")
    return True


def psi(phi, gmax, q):
    """Least t >= 0 with phi <= gmax * q^-t, by integer comparison."""
    t = 0
    while phi * q ** t > gmax:
        t += 1
        if t > 100000:
            raise RuntimeError("psi cap exhausted")
    return t


def g2():
    a, b = 3, 1
    combos = members_checked = descents = 0
    largest_bound = Fraction(0)
    for tau in range(1, 5):
        for d in range(tau, 10):
            for r in range(1, 2 ** d, 2):
                vs_full, _, _ = window(r, d, a, b)
                for L in range(1, len(vs_full) + 1):
                    vs = vs_full[:L]
                    s = sum(vs)
                    if d - s < tau:
                        continue
                    rho, part = 0, 0
                    for v in vs:
                        rho = 3 * rho + 2 ** part
                        part += v
                    parts = [0]
                    for v in vs:
                        parts.append(parts[-1] + v)
                    closed = sum(3 ** (L - i) * 2 ** parts[i - 1]
                                 for i in range(1, L + 1))
                    if closed != rho:
                        print(f"G2 FAIL rho r={r} d={d} L={L}")
                        return False
                    u = r % 2 ** tau
                    m = r
                    for _ in range(L):
                        m, _ = block(m, a, b)
                    e = m % 2 ** tau
                    if u == e:
                        continue
                    for q in (Fraction(1, 2), Fraction(9, 10)):
                        delta = q * 2 ** s / 1000
                        gamma = {w: Fraction(1)
                                 for w in range(1, 2 ** tau, 2)}
                        gamma[e] = (q * 2 ** s - delta) / 3 ** L
                        K = q * gamma[u] * 2 ** s - 3 ** L * gamma[e]
                        if K != delta:
                            print("G2 FAIL K")
                            return False
                        bound = rho * gamma[e] / K
                        N_c = max(1, -(-bound.numerator // bound.denominator))
                        largest_bound = max(largest_bound, bound)
                        combos += 1
                        k_mid = max(0, (N_c - r) // 2 ** d)
                        for k in range(max(0, k_mid - 25), k_mid + 25):
                            n = r + 2 ** d * k
                            m = n
                            for _ in range(L):
                                m, _ = block(m, a, b)
                            if m % 2 ** tau != e:
                                print(f"G2 FAIL legibility n={n}")
                                return False
                            holds = (Fraction(m) * gamma[e]
                                     <= q * n * gamma[u])
                            if holds != (n >= N_c) or holds != (n >= bound):
                                print(f"G2 FAIL exactness n={n} N_c={N_c}")
                                return False
                            members_checked += 1
                        vals = list(gamma.values())
                        gmax, gmin = max(vals), min(vals)
                        n_star = max(N_c, gmax // gmin + 1)
                        k0 = max(0, -(-(n_star - r) // 2 ** d))
                        for k in range(k0, k0 + 8):
                            n = r + 2 ** d * k
                            if n < 3:
                                continue
                            orbit, m = [], n
                            for _ in range(L):
                                m, _ = block(m, a, b)
                                orbit.append(m)
                            p_n = psi(n * gamma[n % 2 ** tau], gmax, q)
                            if p_n < 1:
                                print(f"G2 FAIL positivity n={n}")
                                return False
                            if 1 in orbit:
                                continue
                            if not psi(m * gamma[m % 2 ** tau], gmax, q) < p_n:
                                print(f"G2 FAIL descent n={n}")
                                return False
                            descents += 1
    print(f"G2 exactness and descent: {combos} tuned combos, "
          f"{members_checked} members around the bound (largest bound "
          f"{float(largest_bound):.0f}), {descents} strict Psi drops")
    return combos > 0 and descents > 0


def g3():
    rooms, worst = [], None
    for a, b in MAPS:
        for d in range(1, 11):
            for r in range(1, 2 ** d, 2):
                vs, _, d_end = window(r, d, a, b)
                s = sum(vs)
                if d_end != d - s:
                    print("G3 FAIL depth bookkeeping")
                    return False
                if vs:
                    rooms.append((d - 1) - s)
                    worst = s - (d - 1) if worst is None else max(
                        worst, s - (d - 1))
    print(f"G3 room over nonempty windows: min {min(rooms)}, max "
          f"{max(rooms)}; max excess s - (d-1) = {worst}")
    return min(rooms) == 0 and max(rooms) == 8 and worst == 0


if __name__ == "__main__":
    results = [g1(), g2(), g3()]
    print("grader checks:", "PASS" if all(results) else "FAIL")
    sys.exit(0 if all(results) else 1)
