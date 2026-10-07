#!/usr/bin/env python3
"""Independent legs of the second refutation review of L26.

Written by the reviewer from the frozen statement and proof; it imports
nothing from the author's evidence except in leg C, which exercises the
author's checker to exhibit one input it accepts.

Leg A  Semantic window determination. For the maps 3n+1, 3n-1, 5n+1 and
       every odd class r mod 2^d, d = 1..10, the longest prefix of block
       valuations shared by the members r + 2^d s (s = 0..63), read from
       the actual orbits, equals the window that iterating (B1) yields.
       Records the extremes of s - (d - 1) over every determined prefix
       of length >= 1 and of (d - 1) - s over every nonempty full window
       (Remark 4 of the proof).
Leg B  Descent on integers, by definition. For 3n+1, tau = 0..3, several
       gauges and margins, and every class (r, d), d <= 7, with every
       window length L >= 1 that passes (C3) and (C4) as the statement
       writes them: at sampled members n >= max(N_c, floor(gmax/gmin)+1)
       the potential Psi (least t >= 0 with Phi(n) <= gmax q^-t, Phi(n) =
       n gamma(n mod 2^tau)) is >= 1 and strictly drops at Syr^L(n)
       unless 1 occurs in the window; the (C4) obligation fails at every
       member below the exact bound rho g_end / K; and Syr^L(n) mod 2^tau
       is the same at every sampled member.
Leg C  The author's checker accepts a class with window length -1.

Exact integers and Fractions only. Deterministic. Exit 0 iff legs A and
B pass and leg C reproduces its witness. Rerun from the repository root:

    python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/legs.py
"""

import importlib.util
import pathlib
import sys
from fractions import Fraction

MAPS = ((3, 1), (3, -1), (5, 1))


def step(n, a, b):
    """One block step on odd n: (next odd, valuation)."""
    m = a * n + b
    v = (m & -m).bit_length() - 1
    return m >> v, v


def valuations(n, k, a, b):
    out = []
    for _ in range(k):
        n, v = step(n, a, b)
        out.append(v)
    return out


def b1_window(r, d, a, b):
    """Valuations determined by iterating (B1) from (r, d)."""
    out = []
    while True:
        m = a * r + b
        v = (m & -m).bit_length() - 1
        if v >= d:
            return out
        out.append(v)
        r, d = (m >> v) % 2 ** (d - v), d - v


def leg_a():
    worst_excess, min_room, max_room = None, None, None
    for a, b in MAPS:
        for d in range(1, 11):
            for r in range(1, 2 ** d, 2):
                w = b1_window(r, d, a, b)
                seqs = [valuations(r + 2 ** d * s, len(w) + 1, a, b)
                        for s in range(64)]
                common = 0
                while common <= len(w) and all(
                        q[common] == seqs[0][common] for q in seqs):
                    common += 1
                if common != len(w) or seqs[0][:common] != w:
                    print(f"A FAIL map=({a},{b}) r={r} d={d}")
                    return False
                tot = 0
                for v in w:
                    tot += v
                    exc = tot - (d - 1)
                    worst_excess = exc if worst_excess is None else max(
                        worst_excess, exc)
                if w:
                    room = (d - 1) - sum(w)
                    min_room = room if min_room is None else min(
                        min_room, room)
                    max_room = room if max_room is None else max(
                        max_room, room)
    print(f"A semantic = (B1) windows, 3 maps, d = 1..10; max of "
          f"s - (d-1) over determined prefixes = {worst_excess}; min "
          f"room (d-1) - s over full windows = {min_room}, max = "
          f"{max_room}")
    return worst_excess == 0 and min_room == 0


def psi(phi, gmax, q):
    """Least t >= 0 with phi <= gmax * q^-t; raises past the cap."""
    t, lhs = 0, phi
    while lhs > gmax:
        lhs *= q
        t += 1
        if t > 10 ** 5:
            raise RuntimeError("psi cap exhausted")
    return t


def leg_b():
    a, b = 3, 1
    gauges = [(0, {})]
    gauges.append((1, {1: Fraction(1)}))
    gauges.append((2, {1: Fraction(1), 3: Fraction(3, 2)}))
    gauges.append((2, {1: Fraction(5), 3: Fraction(1, 4)}))
    gauges.append((3, {1: Fraction(1), 3: Fraction(2), 5: Fraction(7, 5),
                       7: Fraction(3)}))
    gauges.append((3, {1: Fraction(2, 9), 3: Fraction(11), 5: Fraction(1),
                       7: Fraction(40)}))
    margins = (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10),
               Fraction(99, 100))
    passed = descents = below = 0
    for tau, gamma in gauges:
        g = (lambda x: gamma[x % 2 ** tau]) if tau else (lambda x: 1)
        vals = list(gamma.values()) or [Fraction(1)]
        gmax, gmin = max(vals), min(vals)
        guard = gmax // gmin + 1
        for q in margins:
            for d in range(1, 8):
                for r in range(1, 2 ** d, 2):
                    w = b1_window(r, d, a, b)
                    for L in range(1, len(w) + 1):
                        vs = w[:L]
                        s = sum(vs)
                        if d < tau or d - s < tau:
                            continue
                        part = [0]
                        for v in vs:
                            part.append(part[-1] + v)
                        rho = sum(3 ** (L - i) * 2 ** part[i - 1]
                                  for i in range(1, L + 1))
                        members = [r + 2 ** d * k for k in range(40)]
                        ends = set()
                        for n in members:
                            m = n
                            for _ in range(L):
                                m, _ = step(m, a, b)
                            ends.add(m % 2 ** tau if tau else 0)
                        if len(ends) != 1:
                            print(f"B FAIL legibility r={r} d={d} L={L}")
                            return False
                        e = ends.pop()
                        g_start = g(r) if tau else Fraction(1)
                        g_end = gamma[e] if tau else Fraction(1)
                        K = q * g_start * 2 ** s - 3 ** L * g_end
                        if K <= 0:
                            continue
                        bound = rho * g_end / K
                        N_c = max(1, -(-bound.numerator // bound.denominator))
                        passed += 1
                        start = max(N_c, guard)
                        k0 = max(0, -(-(start - r) // 2 ** d))
                        for k in range(k0, k0 + 12):
                            n = r + 2 ** d * k
                            if n < 3:
                                continue
                            orbit, m = [], n
                            for _ in range(L):
                                m, _ = step(m, a, b)
                                orbit.append(m)
                            p_n = psi(n * g(n) if tau else Fraction(n),
                                      gmax, q)
                            if p_n < 1:
                                print(f"B FAIL positivity n={n}")
                                return False
                            if 1 in orbit:
                                continue
                            p_m = psi(m * g(m) if tau else Fraction(m),
                                      gmax, q)
                            if not p_m < p_n:
                                print(f"B FAIL descent n={n} r={r} d={d} "
                                      f"L={L} tau={tau} q={q}")
                                return False
                            descents += 1
                        n = r
                        while n < bound:
                            m = n
                            for _ in range(L):
                                m, _ = step(m, a, b)
                            if Fraction(m) * g_end <= q * n * g_start:
                                print(f"B FAIL exactness n={n}")
                                return False
                            below += 1
                            n += 2 ** d
    print(f"B descent by definition: {passed} passing (class, L, gauge, q) "
          f"combos, {descents} strict Psi drops, {below} sub-bound "
          f"members failing the obligation")
    return passed > 0 and descents > 0 and below > 0


def leg_c():
    here = pathlib.Path(__file__).resolve()
    path = here.parents[2] / "main.py"
    spec = importlib.util.spec_from_file_location("l26_main", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ok, why, thr = mod.check_class({"r": 1, "d": 5, "L": -1}, 0, {},
                                   Fraction(9, 10))
    print(f"C author's check_class on (1 mod 32, L = -1, tau = 0, "
          f"q = 9/10): accepted={ok}, threshold={thr} ({why})")
    return ok and thr == 2


if __name__ == "__main__":
    results = [leg_a(), leg_b(), leg_c()]
    print("legs:", "PASS" if all(results) else "FAIL")
    sys.exit(0 if all(results) else 1)
