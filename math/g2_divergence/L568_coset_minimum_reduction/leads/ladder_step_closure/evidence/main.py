#!/usr/bin/env python3
"""Runnable check for the staged drafts (CONVERGE 5.6).

Self-contained, stdlib only, exact integer arithmetic.  Prints every claim it
checks and exits nonzero on any failure.  Covers: the rung-transfer lemma's four
clauses on the recorded spine; the scalar-substitution brick; the fan closed form
and its criterion; the projection lemma (PROJ); the turn-quotient
refutation; beta-level closure; and the closed-form transport shift.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd

SPINE = ((3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41), (84, 53), (149, 94))
failures: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    print(f"{'ok  ' if ok else 'FAIL'} {label}" + (f"   [{detail}]" if detail else ""))
    if not ok:
        failures.append(label)


def E(w):
    return 2 ** w[0] - 3 ** w[1]


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def canon(x, m):
    r = x % m
    assert r != 0
    return r


def subgroup2(m):
    H, x = set(), 1
    while x not in H:
        H.add(x)
        x = 2 * x % m
    return H


def qorder(m):
    H = subgroup2(m)
    q, y = 1, 3 % m
    while y not in H:
        y = y * 3 % m
        q += 1
    return q


# ---------------------------------------------------------------- lemma clauses
cells = {1: 0, -1: 0}
clause_ok = True
for k in range(1, len(SPINE)):
    prev, cur = SPINE[k - 1], SPINE[k]
    Ap, Kp = prev
    ep, e = E(prev), E(cur)
    Dp, D = abs(ep), abs(e)
    eprime = 2 ** (cur[0] - Ap) - 3 ** (cur[1] - Kp)
    assert e == 2 ** (cur[0] - Ap) * ep + 3 ** Kp * eprime      # step identity
    if Dp <= 1:
        continue
    assert gcd(Dp, 6) == 1 and gcd(D, Dp) == 1 == gcd(abs(eprime), Dp) and gcd(D, 6) == 1
    eps = 1 if e > 0 else -1
    inv = pow(Dp, -1, D)
    beta = 0
    while 3 ** beta < D:
        p3 = 3 ** beta
        tmax = 0
        while p3 * 2 ** (tmax + 1) < D:
            tmax += 1
        window = range(min(32, tmax) + 1)
        for sigma in (1, -1):
            sv, yv = [], []
            g = (-sigma * eps * pow(3, beta - Kp, Dp) * pow(eprime, -1, Dp)) % Dp
            for t in window:
                u = p3 * 2 ** t
                y = canon(sigma * p3 * inv * pow(2, t, D), D)
                s = (y * Dp - sigma * u) // D
                if (y * Dp - sigma * u) % D:
                    clause_ok = False
                if not 1 <= s <= Dp - 1:                                 # canonical range
                    clause_ok = False
                if s != canon(g * pow(2, t, Dp), Dp):                    # transport
                    clause_ok = False
                if Fraction(y, D) != Fraction(s, Dp) + sigma * Fraction(u, D * Dp):
                    clause_ok = False                                    # exact drift
                sv.append(s)
                yv.append(y)
            B, lo, hi = min(sv), min(window), max(window)
            bound = (-(-(D * B + p3 * 2 ** lo) // Dp) if sigma == 1
                     else max(1, -(-(D * B - p3 * 2 ** hi) // Dp)))
            if min(yv) < bound:                                          # effective bounds
                clause_ok = False
            cells[sigma] += 1
        beta += 1
check("rung-transfer lemma: range + transport + exact drift + effective bounds",
      clause_ok)
check("cell census is 228 + 228", cells == {1: 228, -1: 228}, str(cells))

# --------------------------------------------------------- scalar-substitution brick
check("brick: 33363*7153 + 2^4 == 47*5077565", 33363 * 7153 + 2 ** 4 == 47 * 5077565)
check("brick: substituting B=549 asserts 389708 > 33363",
      max(1, -(-(5077565 * 549 - 2 ** 12) // 7153)) == 389708 > 33363)

# --------------------------------------------------------------- fan closed form
modes = []
fan_ok = True
for k in range(2, len(SPINE)):
    r, v = SPINE[k - 2], SPINE[k - 1]
    u = (SPINE[k][0] - v[0], SPINE[k][1] - v[1])
    D = abs(E(v))
    if D <= 1 or gcd(E(r), D) != 1:
        continue
    dvr, dvu = det(v, r), det(v, u)
    if dvr == dvu:
        n = (u[0] - r[0]) // v[0]
        pred, mode = pow(2, n * v[0], D), "straight"
    else:
        pred, mode = -pow(2, u[0], D) * pow(3, -r[1], D) % D, "turn"
    if E(u) * pow(E(r), -1, D) % D != pred:
        fan_ok = False
    modes.append(mode)
check("fan closed form (F1)/(F2) on the recorded spine", fan_ok)
check("recorded mode sequence reproduced", modes ==
      ["straight", "turn", "straight", "straight", "turn", "turn", "straight"], str(modes))

# ----------------------------------------------------- the projection lemma (PROJ)
loc_ok = True
for D in range(5, 1200, 2):
    if gcd(D, 6) != 1:
        continue
    qD = qorder(D)
    m = 1
    while m * m <= D:
        if D % m == 0:
            for d in (m, D // m):
                if d > 1 and gcd(d, 6) == 1 and qD % qorder(d):
                    loc_ok = False
        m += 1
check("(PROJ): q_m | q_D for every divisor (all odd D<1200, gcd(D,6)=1)", loc_ok)

# ----------------------------------------------- turn-quotient refutation (N2/N3)
r, v, u = (233, 147), (317, 200), (84, 53)
D = abs(E(v))
check("the triple is a genuine unimodular TURN with u+r=v",
      abs(det(v, r)) == 1 and abs(det(v, u)) == 1 and det(v, r) == -det(v, u)
      and (u[0] + r[0], u[1] + r[1]) == v and gcd(E(r), D) == 1)
x = E(u) * pow(E(r), -1, D) % D
check("(F2) closed form matches the direct twist at this turn",
      x == -pow(2, u[0], D) * pow(3, -r[1], D) % D)
for m, q_expected in ((2593, 8), (6791, 5)):
    H = subgroup2(m)
    check(f"{m} | D, q_{m} = {q_expected} > 2, and x mod {m} is outside +/-<2>",
          D % m == 0 and qorder(m) == q_expected
          and x % m not in H and (-x) % m not in H,
          f"x mod {m} = {x % m}, |<2>| = {len(H)}")
check("=> q_D is a multiple of lcm(8,5)=40 > 2, so signed closure FAILS here",
      (lambda a, b: a * b // gcd(a, b))(qorder(2593), qorder(6791)) == 40)

# ----------------------------------- (BETA-CL) and the closed-form shift (B1/B2)
def in_23(z, m):
    seen, frontier = {1}, [1]
    while frontier:
        nxt = []
        for y in frontier:
            for gg in (2, 3):
                w = y * gg % m
                if w not in seen:
                    seen.add(w)
                    nxt.append(w)
        frontier = nxt
    return z % m in seen

beta_ok = True
for AA in range(2, 13):
    for KK in range(1, 9):
        vv = (AA, KK)
        Dv = abs(E(vv))
        if Dv <= 1 or gcd(Dv, 6) != 1 or Dv > 2000:
            continue
        for RR in range(1, 13):
            for SS in range(1, 9):
                rr = (RR, SS)
                if abs(det(vv, rr)) != 1 or gcd(E(rr), Dv) != 1:
                    continue
                for n in list(range(-3, 5)):
                    for uu in ((RR + n * AA, SS + n * KK), (n * AA - RR, n * KK - SS)):
                        if min(uu) > 0 and abs(det(vv, uu)) == 1:
                            xx = E(uu) * pow(E(rr), -1, Dv) % Dv
                            if not (in_23(xx, Dv) or in_23((-xx) % Dv, Dv)):
                                beta_ok = False
check("(BETA-CL): x lies in +/-<2,3> at every fan step (straight and turn)", beta_ok)

shift_ok = True
nchecked = 0
for k in range(2, len(SPINE)):
    rpp, rp, cur = SPINE[k - 2], SPINE[k - 1], SPINE[k]
    Dpp, Dp = abs(E(rpp)), abs(E(rp))
    if Dp <= 1 or Dpp <= 1 or gcd(E(rpp), Dp) != 1:
        continue
    Ap, Kp = rp
    uu = (cur[0] - rp[0], cur[1] - rp[1])
    if abs(det(rp, rpp)) != 1 or abs(det(rp, uu)) != 1:
        continue
    turn = det(rp, rpp) != det(rp, uu)
    epr = 2 ** (cur[0] - Ap) - 3 ** (cur[1] - Kp)
    if gcd(abs(epr), Dp) != 1:
        continue
    eps = 1 if E(cur) > 0 else -1
    eta = 1 if E(rpp) > 0 else -1
    if turn:
        s_sign, bshift, phase = 1, rpp[1], -(Ap + uu[0])
    else:
        n = (uu[0] - rpp[0]) // rp[0]
        s_sign, bshift, phase = -1, 0, -(1 + n) * Ap
    for sigma in (1, -1):
        for beta in range(3):
            g = (-sigma * eps * pow(3, beta - Kp, Dp) * pow(epr, -1, Dp)) % Dp
            pred = (s_sign * sigma * eps * eta * pow(3, beta + bshift, Dp)
                    * pow(2, phase, Dp) * pow(Dpp, -1, Dp)) % Dp
            if g != pred:
                shift_ok = False
            nchecked += 1
check("closed-form transport shift exact, both modes, no discrete log",
      shift_ok and nchecked > 0, f"{nchecked} cells")

# ------------------------------------- (PRUNE): the incidence sieve (RESOLVE)
def qdata(m):
    """(q_m, b0): b0 is the unique class with (3H)^{b0} = -H, or None."""
    H = subgroup2(m)
    q, y = 1, 3 % m
    while y not in H:
        y = y * 3 % m
        q += 1
    b0, z = None, 1
    for b in range(q):
        if (m - z) % m in H:
            b0 = b
            break
        z = z * 3 % m
    return q, b0


def lane(divisors, sign):
    """Surviving b-class (cls, mod) for sign product s, or None if empty."""
    mod, cls = 1, 0
    for q, b0 in divisors:
        want = 0 if sign == 1 else b0
        if want is None:
            return None
        g = gcd(mod, q)
        if (want - cls) % g:
            return None
        x, step, l = cls, mod, mod * q // g
        while x % q != want % q:
            x += step
        mod, cls = l, x % l
    return cls, mod


prune_sound = True
for D in range(35, 1500, 2):
    if gcd(D, 6) != 1:
        continue
    HD = subgroup2(D)
    m = 5
    while m * m <= D:
        if D % m == 0 and gcd(m, 6) == 1:
            Hm = subgroup2(m)
            for s in (1, -1):
                for b in range(13):
                    if (s * pow(3, b, D)) % D in HD and (s * pow(3, b, m)) % m not in Hm:
                        prune_sound = False
        m += 2
check("(PRUNE) soundness: s*3^b in <2>_D projects into <2>_m, every divisor",
      prune_sound)

q23, b023 = qdata(23)
check("(PRUNE) mechanism A: m=23 | D(19,12), q=1, -H not in <3H>: swap lane EMPTY",
      abs(E((19, 12))) % 23 == 0 and q23 == 1 and b023 is None)

D149 = abs(E((149, 94)))
vals149 = [qdata(m) for m in (7, 49, 343, 30809)]
check("(PRUNE) mechanism B at (149,94)->: 7/49/343 force b odd, 30809 forces b even",
      all(D149 % m == 0 for m in (7, 49, 343, 30809))
      and [q for q, _ in vals149] == [2, 2, 2, 2]
      and [b for _, b in vals149] == [1, 1, 1, 0]
      and lane(vals149, -1) is None and lane(vals149, 1) == (0, 2))

D317 = abs(E((317, 200)))
vals317 = [qdata(m) for m in (2593, 6791)]
check("(PRUNE) at (317,200)->: +lane pinned b == 0 mod 40, swap lane EMPTY",
      D317 % 2593 == 0 and D317 % 6791 == 0
      and [q for q, _ in vals317] == [8, 5]
      and lane(vals317, 1) == (0, 40) and lane(vals317, -1) is None)

gt5 = qdata(5)
D84 = abs(E((84, 53)))
gt84 = [qdata(m) for m in (11, 467, 5137)]
check("(PRUNE) ground truth: both recorded swap re-entries sit in permitted lanes",
      abs(E((5, 3))) == 5 and gt5 == (1, 0)
      and all(D84 % m == 0 for m in (11, 467, 5137))
      and all(v == (1, 0) for v in gt84)
      and lane([gt5], -1) is not None and lane(gt84, -1) is not None)

print()
if failures:
    print(f"FAILED: {len(failures)} check(s): {failures}")
    sys.exit(1)
print("all checks passed")
