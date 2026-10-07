#!/usr/bin/env python3
"""Grader's checks for the L610 refutation review (2026-10-07).

Two parts, each by a route the reviewer's leg did not use.

* Part N, numeric cross-check.  The tight numeric sentences of the frozen
  statement are recomputed in 60-digit `decimal` arithmetic: the (C.2)
  constant-branch threshold, 100 A_2, the kappa = 1 eps endpoints and tail,
  the (5.3) coefficient, the section 3(b) point and slope steps at
  gamma = 9.4e13, the failure at 9.35e13, and the envelope crossover by
  bisection at nine conductors.  This is not a certificate: the certified
  versions are the reviewer's `independent_leg.py` and the author's
  programs.  Every decision here has a margin above 1e-3 relative to its
  terms, far above the working precision.
* Part H, hop leg.  Forward orbit walks of the shortcut map T from every
  start 1..60000 (at most 3000 steps), cut into L379 plus-lane hops.  On
  every hop, in exact integers and Fractions: (0.1), the landing value,
  the bit identity and binary word of (0.3), the run bound, h | 2^g - 1,
  0 < log f with f - 1 < 2^g/(3^d m) and f < 2 (0.2), (1.2) in a stricter
  integer form, (C.3) on the power-of-3 face, and on the face m = m' the
  stricter L328 consequence (f - 1)/2 > 1/(360 d^{13.3}), checked as a
  10th-power integer comparison.  The reviewer generated hops over a
  (d, m) box; this leg reads them off orbits.

Mutation controls, which must come out false: the point step at
gamma = 9.35e13; the carry-sign mutation of (0.1) (3^d m - (2^g - 1)) on
every hop.

Run from the repository root:
    python3 wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/grader_checks.py
Standard library only; about one minute.  Exit 0 iff every check holds and
every mutation control is false.
"""

from __future__ import annotations

import sys
from decimal import Decimal as D, getcontext
from fractions import Fraction
from math import gcd

getcontext().prec = 60
RESULTS: list[tuple[str, bool]] = []


def check(name: str, value: bool, mutation: bool = False) -> None:
    ok = (not value) if mutation else value
    RESULTS.append((name, ok))
    tag = " [mutation: must be False]" if mutation else ""
    print(("PASS " if ok else "FAIL ") + name + tag + " -> " + str(value))


# ------------------------------------------------------------- part N
def ln(x) -> D:
    return D(x).ln()


L2, L3 = ln(2), ln(3)
CA = D(24) * D(7) / D(5) * D(30) ** 6 * D(3) ** 4 * D(3).sqrt()
K = CA * L3 * L2
A2 = D(48) * L3 / L2 ** 4
DELTA = ln(L2) + D(2) / D(5)
E = D(1).exp()


def P(t) -> D:
    return max(ln(D(t) / L2 + 1 / L3) + DELTA, D(10))


def lam(M) -> D:
    return ln(max(D(M), D(2)))


def R(M, t) -> D:
    l, t = lam(M), D(t)
    G = max(A2 * l * P(t) ** 2, 2 + ln(t + l / L3) / L2)
    return G * L2 + max(K * l * (1 + ln(2 * t + 2 + l / L2)),
                        ln(360 / L2) + D(133) / 10 * ln(t))


def crossover(M) -> D:
    lo, hi = D(1), D(10) ** 25
    assert lo * L3 < R(M, lo) and hi * L3 > R(M, hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid * L3 < R(M, mid):
            lo = mid
        else:
            hi = mid
    return lo


def psi0(M) -> tuple[int, D]:
    l = lam(M)
    c = 2 * l * (A2 * L2 + K) / L3
    return int(4 * c * (11 + ln(l) + ln(c)) ** 2), c


def part_n() -> None:
    print("K =", f"{K:.12e}", " A_2 =", f"{A2:.10f}", " delta =", f"{DELTA:.10f}")
    thr = (10 - DELTA).exp()
    print("exp(10 - delta) =", f"{thr:.6f}")
    check("N1 exp(10 - delta) > 21301", thr > 21301)
    check("N2 100 A_2 <= 22845", 100 * A2 <= 22845)
    check("N3 K / (A_2 log 2) > 1.6e10", K / (A2 * L2) > D("1.6e10"))
    eps = [A2 * L2 * P(d) ** 2 / (K * ln(6 * E * d)) for d in (D(1), D(10) ** 100)]
    print("eps(1) =", f"{eps[0]:.6e}", " eps(1e100) =", f"{eps[1]:.6e}")
    check("N4 max(eps(1), eps(1e100)) < 1.4e-8", max(eps) < D("1.4e-8"))
    tail = (3 * L2 + ln(D(10) ** 100)) / (K * ln(6 * E * D(10) ** 100))
    check("N5 tail at d = 1e100 < 1e-12", tail < D("1e-12"))
    check("N6 1.0000001 K <= 2.4e12 log 3", D("1.0000001") * K <= D("2.4e12") * L3)
    lmax, lmin = ln(D(10) ** 100), L2

    def point(g: D) -> tuple[D, D]:
        inc = A2 * L2 * P(g * lmax) ** 2 + K * (1 + ln(2 * g * lmax + 2 + lmax / L2))
        c = 2 * L2 + ln(g + 1 / L3) + ln(360 / L2) + D(133) / 10 * ln(g)
        return inc + (c + D(143) / 10 * ln(lmin)) / lmin, c

    g = D("9.4e13")
    bound, c = point(g)
    print("point bound =", f"{bound:.6e}", " gamma log 3 =", f"{g * L3:.6e}")
    check("N7 decreasing-piece constant c > 14.3 (1 - log log 2)",
          c > D(143) / 10 * (1 - ln(L2)))
    check("N8 point step at gamma = 9.4e13", bound < g * L3)
    U = 2 * A2 * L2 * P(g * lmax) / g + D(143) / 10 / (g * lmin) + K / g
    print("slope bound U =", f"{U:.6e}")
    check("N9 slope bound U < log 3", U < L3)
    g2 = D("9.35e13")
    check("N10 point step at gamma = 9.35e13", point(g2)[0] < g2 * L3, mutation=True)
    worst = D(0)
    for M in [1, 3, 31] + [10 ** k for k in (3, 6, 12, 30, 60, 100)]:
        x = crossover(M)
        p, cM = psi0(M)
        worst = max(worst, x / lam(M))
        label = str(M) if M < 10 ** 7 else "1e%d" % (len(str(M)) - 1)
        print(f"  M = {label:>6}  crossover {x:.6e}  ratio {x / lam(M):.6e}  Psi_0 {p:.4e}")
        check(f"N11 Psi_0 >= crossover and c_M >= e^11 at M = {label}",
              p >= x and cM >= D(11).exp())
    print("max crossover / lambda =", f"{worst:.6e}")
    check("N12 max crossover / lambda in (9.35e13, 9.4e13)",
          D("9.35e13") < worst < D("9.4e13"))
    check("N13 envelope permits t above 7.5e13 lambda at M = 3",
          crossover(3) > D("7.5e13") * lam(3))


# ------------------------------------------------------------- part H
def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def runs(n: int) -> int:
    b = bin(n)[2:]
    return 1 + sum(1 for i in range(1, len(b)) if b[i] != b[i - 1])


def part_h() -> None:
    hops = eq = bad = carry_mut_held = 0
    for x0 in range(1, 60001):
        x, steps, prev_even, anchors = x0, 0, True, []
        while steps < 3000 and x != 1:
            if x & 1 and prev_even:
                anchors.append(x)
            prev_even = not (x & 1)
            x = (3 * x + 1) // 2 if x & 1 else x // 2
            steps += 1
        for a, b in zip(anchors, anchors[1:]):
            d = v2(a + 1)
            m = (a + 1) >> d
            dp = v2(b + 1)
            mp = (b + 1) >> dp
            N = 3 ** d * m
            g = v2(N - 1)
            A = dp + g
            hops += 1
            ok = (mp << A) == N + (1 << g) - 1
            ok &= b == (N - 1) >> g
            ok &= N == ((mp - 1) << A) + (((1 << dp) - 1) << g) + 1
            word = (bin(mp - 1)[2:] if mp > 1 else "") + "1" * dp + "0" * (g - 1) + "1"
            ok &= bin(N)[2:] == word
            ok &= runs(N) <= (mp.bit_length() - 1) + 4
            ok &= ((1 << g) - 1) % gcd(m, mp) == 0
            f = Fraction(mp << A, N)
            ok &= 1 < f < 2 and f - 1 < Fraction(1 << g, N)
            ok &= max(d, A) < 2 * d + 2 + (max(m, mp).bit_length() - 1)
            r, t = 0, m
            while t % 3 == 0:
                t //= 3
                r += 1
            if t == 1:
                k = d + r
                ok &= g == (1 if k % 2 else 2 + v2(k))
            if m == mp:
                eq += 1
                ok &= (180 * (f - 1)) ** 10 * d ** 133 > 1
            bad += not ok
            carry_mut_held += (mp << A) == N - ((1 << g) - 1)
    print("hops", hops, " equal-face hops", eq)
    check("H1 every hop satisfies (0.1)-(0.3), run bound, gcd, (1.2), (C.3), L328 face",
          hops > 0 and eq > 0 and bad == 0)
    check("H2 carry-sign mutation of (0.1) holds on some hop", carry_mut_held > 0,
          mutation=True)


if __name__ == "__main__":
    part_n()
    part_h()
    n_ok = sum(ok for _, ok in RESULTS)
    print(f"{n_ok}/{len(RESULTS)} checks behave as stated")
    print("RESULT PASS" if n_ok == len(RESULTS) else "RESULT FAIL")
    sys.exit(0 if n_ok == len(RESULTS) else 1)
