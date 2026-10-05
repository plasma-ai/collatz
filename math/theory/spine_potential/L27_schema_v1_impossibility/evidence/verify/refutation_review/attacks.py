#!/usr/bin/env python3
"""Independent reviewer attacks on L27 (schema v1 impossibility).

Structurally different primitives from evidence/main.py:
  * trailing ones via t(n) = v2(n + 1) (not a shift loop);
  * Syracuse iteration written inline (no tools import);
  * (D3) affine form checked by direct integer arithmetic on many
    members rather than by the (B1)/(B2) recursion;
  * (ii) attacked with RANDOM partitions (random refinement trees)
    rather than the greedy 'split failing classes' search, plus a
    partition search that deliberately tries to avoid all-ones
    classes;
  * gauges biased both ways at the all-ones residue;
  * L26's threshold N_c re-derived from Phi = n * gamma, to confirm
    L27's 'alpha = 1 member' reading of (C4).

Exit 0 iff every attack fails to refute (i.e. every check passes).
Exact integer / Fraction arithmetic throughout. Deterministic seed.
"""

import random
import sys
from fractions import Fraction
from math import gcd

random.seed(20260918)

failures = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        failures.append(name)
    return ok


def v2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def t_ones(n):
    """Trailing ones of odd n via v2(n + 1)."""
    assert n & 1
    return v2(n + 1)


def syr(n):
    """One Syracuse step on odd n; returns (odd image, valuation)."""
    y = 3 * n + 1
    v = v2(y)
    return y >> v, v


def syr_pow(n, L):
    vals = []
    for _ in range(L):
        n, v = syr(n)
        vals.append(v)
    return n, vals


# ----------------------------------------------------------------------
# Attack A: (D1)/(D2) with boundary cases m = 2 and m = 1
# ----------------------------------------------------------------------
BOUND = 2**18
ok = True
for n in range(1, BOUND, 2):
    m = t_ones(n)
    s, v = syr(n)
    if m >= 2:
        # (D2): v = 1 and t drops by exactly one
        if v != 1 or t_ones(s) != m - 1:
            ok = False
            print('   (D2) counterexample', n, m, v, t_ones(s))
            break
    else:
        # m = 1: (D1) says v >= 2; and the drop conclusion must FAIL
        # (t cannot drop below 1), so the hypothesis m >= 2 is needed
        if v < 2 or t_ones(s) < 1:
            ok = False
            print('   (D1) counterexample', n, m, v)
            break
check(f'A. (D1)+(D2) exhaustive odd n < 2^18 via t = v2(n+1); m = 1 excluded correctly', ok)

# explicit m = 2 witnesses: n = 3 mod 8 (t = 2 exactly)
ok = all(t_ones(n) == 2 and syr(n)[1] == 1 and t_ones(syr(n)[0]) == 1 for n in range(3, 2**16, 8))
check('A. (D2) at m = 2: every n = 3 mod 8 has v = 1 and t(Syr n) = 1', ok)

# ----------------------------------------------------------------------
# Attack B: (D3) affine form by DIRECT integer arithmetic (not recursion)
#   for t(n) >= L + 1:  2^L * Syr^L(n) - 3^L * n == 3^L - 2^L
#   and all L valuations equal 1, and t(Syr^L n) = t(n) - L
# ----------------------------------------------------------------------
ok = True
for L in range(1, 13):
    for m in range(L + 1, L + 8):
        for u in range(0, 40):
            n = 2**m - 1 + 2 ** (m + 1) * u
            end, vals = syr_pow(n, L)
            if vals != [1] * L:
                ok = False
            if 2**L * end - 3**L * n != 3**L - 2**L:
                ok = False
            if t_ones(end) != m - L:
                ok = False
            if not end * 2**L > 3**L * n:  # ratio > (3/2)^L
                ok = False
check('B. (D3) rho_L = 3^L - 2^L by direct integer arithmetic, L <= 12, t drop = L', ok)

# (D3) maximal determined window of -1 mod 2^d is EXACTLY d - 1 blocks:
# members of -1 mod 2^d disagree at block d (some v = 2, some v >= 3)
ok = True
for d in range(2, 14):
    vs = set()
    for k in range(0, 64):
        n = 2**d - 1 + 2**d * k
        end, vals = syr_pow(n, d)
        if vals[: d - 1] != [1] * (d - 1):
            ok = False
        vs.add(vals[d - 1])
    if len(vs) < 2:  # block d must NOT be class-determined
        ok = False
check('B. class -1 mod 2^d: first d-1 valuations forced to 1, block d not determined, d <= 13', ok)

# ----------------------------------------------------------------------
# Attack C: part (i) exhaustive on odd n < 2^16 for tau <= 5, L <= 8
#   check: both endpoints = -1 mod 2^tau, ratio > 1, and the exact
#   Phi inequality for several rational alphas with hostile gauges
# ----------------------------------------------------------------------

def rand_gauge(tau, bias):
    """Gauge on odd residues mod 2^tau; bias in {'flat','bribe','anti','rand'}."""
    if tau == 0:
        return {0: Fraction(1)}
    res = [r for r in range(2**tau) if r % 2]
    ones = 2**tau - 1
    g = {}
    for r in res:
        if bias == 'flat':
            g[r] = Fraction(1)
        elif bias == 'bribe':
            g[r] = Fraction(10**9) if r == ones else Fraction(1)
        elif bias == 'anti':
            g[r] = Fraction(1, 10**9) if r == ones else Fraction(10**9)
        else:
            g[r] = Fraction(random.randint(1, 10**6), random.randint(1, 10**6))
    return g


def gval(g, tau, n):
    return g[n % 2**tau] if tau else Fraction(1)


def phi_gt(end, n, g_end, g_n, alpha):
    """Exact test end^alpha g_end > n^alpha g_n for rational alpha = p/r."""
    p, r = alpha.numerator, alpha.denominator
    lhs = end**p * g_end.numerator**r * g_n.denominator**r
    rhs = n**p * g_n.numerator**r * g_end.denominator**r
    return lhs > rhs


ALPHAS = [Fraction(1, 7), Fraction(1, 2), Fraction(1), Fraction(5, 3), Fraction(3), Fraction(101, 100)]
ok = True
count = 0
for tau in range(0, 6):
    gauges = [rand_gauge(tau, b) for b in ('flat', 'bribe', 'anti', 'rand', 'rand')]
    for L in range(1, 9):
        thr = L + max(tau, 1)
        for n in range(2**thr - 1, 2**16, 2):
            if t_ones(n) < thr:
                continue
            end, vals = syr_pow(n, L)
            count += 1
            if tau and (n % 2**tau != 2**tau - 1 or end % 2**tau != 2**tau - 1):
                ok = False
                print('   (i) residue failure', tau, L, n)
            if end <= n:
                ok = False
                print('   (i) ratio failure', tau, L, n)
            for g in gauges:
                gn, ge = gval(g, tau, n), gval(g, tau, end)
                if gn != ge:
                    ok = False
                    print('   (i) gauge mismatch', tau, L, n)
                for a in ALPHAS:
                    if not phi_gt(end, n, ge, gn, a):
                        ok = False
                        print('   (i) Phi failure', tau, L, n, a)
check(f'C. (i) exhaustive odd n < 2^16, tau <= 5, L <= 8, 6 alphas, 5 gauges ({count} (n,L,tau) triples)', ok)

# hypothesis sharpness (informational, not a claim clause): with
# t(n) = L + tau - 1 (tau >= 2) the endpoint leaves -1 mod 2^tau, so a
# gauge bribed at -1 mod 2^tau (large at the start, 1 at the end) CAN
# make Phi drop
found = False
tau, L = 3, 1
g = rand_gauge(tau, 'bribe')
for n in range(1, 2**12, 2):
    if t_ones(n) == L + tau - 1:
        end, _ = syr_pow(n, L)
        if not phi_gt(end, n, gval(g, tau, end), gval(g, tau, n), Fraction(1)):
            found = True
            break
check('C. (informational) below threshold t = L + tau - 1 a gauge can defeat (i): hypothesis is needed', found)

# 'inhabit every class -1 mod 2^d beyond every threshold'
ok = True
for tau in range(0, 5):
    for L in range(1, 6):
        for d in range(1, 25):
            thr = L + max(tau, 1)
            m = max(d, thr)
            N = 2**40
            u = N // 2 ** (m + 1) + 1
            n = 2**m - 1 + 2 ** (m + 1) * u
            if not (n > N and n % 2**d == 2**d - 1 and t_ones(n) >= thr):
                ok = False
            end, vals = syr_pow(n, L)
            if not (vals == [1] * L and end > n):
                ok = False
check('C. inhabit clause: witnesses in -1 mod 2^d beyond 2^40 for d <= 24, tau <= 4, L <= 5', ok)

# ----------------------------------------------------------------------
# Attack D: schema-v1 obligations on RANDOM partitions
# ----------------------------------------------------------------------

def determined(r, d):
    """Class-determined valuation sequence for the class r mod 2^d.

    Written from the definition: block i is determined iff its
    valuation is the same for every member. Verified below against
    member sampling."""
    vals = []
    while True:
        v = v2(3 * r + 1)
        if v >= d:
            return vals
        vals.append(v)
        r = ((3 * r + 1) >> v) % 2 ** (d - v)
        d -= v


def end_residue(r, d, vals):
    depth = d
    for v in vals:
        r = ((3 * r + 1) >> v) % 2 ** (depth - v)
        depth -= v
    return r, depth


def rho_direct(r, d, L):
    """rho_L from one concrete member by direct integer arithmetic."""
    n = r
    end, vals = syr_pow(n, L)
    s = sum(vals)
    return 2**s * end - 3**L * n, s


# validate 'determined' against member sampling
ok = True
for d in range(1, 11):
    for r in range(1, 2**d, 2):
        vals = determined(r, d)
        Lmax = len(vals)
        seqs = set()
        for k in range(0, 48):
            n = r + 2**d * k
            _, vs = syr_pow(n, Lmax + 1)
            if vs[:Lmax] != vals:
                ok = False
            seqs.add(vs[Lmax])
        if len(seqs) < 2:
            ok = False  # block Lmax+1 must vary across members
check('D. determined-window definition agrees with member sampling, all classes d <= 10', ok)


def random_partition(max_depth):
    """Random refinement tree over odd residues: list of (r, d)."""
    classes = []
    stack = [(1, 1)]
    while stack:
        r, d = stack.pop()
        if d < max_depth and random.random() < 0.7:
            stack.append((r, d + 1))
            stack.append((r + 2**d, d + 1))
        else:
            classes.append((r, d))
    return classes


def is_partition(classes, probe=2**14):
    cover = [0] * probe
    for r, d in classes:
        for n in range(r, probe, 2**d):
            cover[n] += 1
    return all(cover[n] == 1 for n in range(1, probe, 2)) and all(cover[n] == 0 for n in range(0, probe, 2))


def class_obligations(r, d, tau, gauge, q):
    """All admissible (L, K, g_start, g_end) under (C2)-(C4) for the class."""
    out = []
    if d < tau:
        return out
    vals = determined(r, d)
    for L in range(1, len(vals) + 1):
        s = sum(vals[:L])
        if s > d - 1 or d - s < tau:
            continue
        er, _ = end_residue(r, d, vals[:L])
        gs = gauge[r % 2**tau] if tau else Fraction(1)
        ge = gauge[er % 2**tau] if tau else Fraction(1)
        K = q * gs * 2**s - 3**L * ge
        out.append((L, K, gs, ge))
    return out


TRIALS = 400
ok = True
certified = 0
for trial in range(TRIALS):
    classes = random_partition(random.randint(2, 11))
    if not is_partition(classes):
        ok = False
        print('   partition generator bug')
        break
    dstar = max(d for _, d in classes)
    dmin = min(d for _, d in classes)
    tau = random.randint(0, dmin)  # (C3) needs d_c >= tau for all c
    gauge = rand_gauge(tau, random.choice(['flat', 'bribe', 'anti', 'rand']))
    q = Fraction(random.randint(1, 999), 1000)
    if trial % 4 == 0:
        q = Fraction(999999, 1000000)
    # the class containing n0 = 2^{d*+1} - 1
    n0 = 2 ** (dstar + 1) - 1
    holders = [(r, d) for r, d in classes if n0 % 2**d == r]
    if len(holders) != 1:
        ok = False
        print('   n0 not in exactly one class')
        break
    r, d = holders[0]
    if r != 2**d - 1:
        ok = False
        print('   holder residue is not -1 mod 2^d', r, d)
    obl = class_obligations(r, d, tau, gauge, q)
    for L, K, gs, ge in obl:
        if K >= 0 or gs != ge:
            ok = False
            print('   K >= 0 or gauge mismatch on the holder', r, d, L, K)
        if K != gs * (q * 2**L - 3**L):
            ok = False
    # the whole partition: can every class be certified (some L with K > 0)?
    all_good = all(any(K > 0 for _, K, _, _ in class_obligations(rr, dd, tau, gauge, q)) for rr, dd in classes)
    if all_good:
        certified += 1
        ok = False
        print('   a random partition was certified!', classes, tau, q)
check(f'D. {TRIALS} random partitions (depth <= 11): holder of 2^(d*+1)-1 is -1 mod 2^d, all K < 0, none certified', ok)

# avoidance search: greedily split the class containing 2^{d*+1}-1 (the
# 'attacker' tries to push the all-ones residue deeper and deeper) and
# split any other failing class; check the holder always fails
ok = True
for tau in (0, 1, 2, 3):
    for bias in ('flat', 'bribe', 'anti', 'rand'):
        gauge = rand_gauge(tau, bias)
        q = Fraction(999, 1000)
        classes = [(1, 1)]
        for rnd in range(14):
            dstar = max(d for _, d in classes)
            n0 = 2 ** (dstar + 1) - 1
            holder = [(r, d) for r, d in classes if n0 % 2**d == r][0]
            r, d = holder
            obl = class_obligations(r, d, tau, gauge, q)
            if any(K > 0 for _, K, _, _ in obl):
                ok = False
                print('   holder certified', tau, bias, holder)
            # split the holder only (avoidance strategy)
            classes.remove(holder)
            classes += [(r, d + 1), (r + 2**d, d + 1)]
        if not is_partition(classes, 2**15):
            ok = False
check('D. avoidance search (split only the all-ones holder, 14 rounds): holder never certified', ok)

# ----------------------------------------------------------------------
# Attack E: gauge biased at -1 mod 2^tau (both directions), exact identity
#   K = gamma(-1) (q 2^L - 3^L) on -1 mod 2^d for every admissible L
# ----------------------------------------------------------------------
ok = True
for tau in range(0, 7):
    for d in range(max(tau, 1) + 1, max(tau, 1) + 8):
        r = 2**d - 1
        for bias in ('bribe', 'anti', 'rand'):
            gauge = rand_gauge(tau, bias)
            for q in (Fraction(1, 2), Fraction(999, 1000), Fraction(10**9 - 1, 10**9)):
                obl = class_obligations(r, d, tau, gauge, q)
                if len(obl) != d - 1 - tau if tau else len(obl) != d - 1:
                    # admissible L: 1..d-1 with d-L >= tau  ->  L <= d - tau
                    pass
                expected_count = min(d - 1, d - tau) if tau else d - 1
                if len(obl) != expected_count:
                    ok = False
                    print('   admissible count mismatch', tau, d, len(obl), expected_count)
                gm1 = gauge[(2**tau - 1) % 2**tau] if tau else Fraction(1)
                for L, K, gs, ge in obl:
                    if not (gs == ge == gm1 and K == gm1 * (q * 2**L - 3**L) and K < 0):
                        ok = False
check('E. biased gauges (10^9 and 10^-9 at -1 mod 2^tau): K = gamma(-1)(q 2^L - 3^L) < 0, tau <= 6', ok)

# ----------------------------------------------------------------------
# Attack F: L26 (C4) threshold N_c corresponds to Phi = n * gamma (alpha = 1)
#   On a GOOD class, n >= N_c  <=>  Phi(Syr^L n) <= q Phi(n) exactly.
# ----------------------------------------------------------------------
ok = True
import math
for trial in range(300):
    d = random.randint(2, 9)
    r = random.randrange(1, 2**d, 2)
    tau = random.randint(0, d)
    gauge = rand_gauge(tau, random.choice(['flat', 'rand']))
    q = Fraction(random.randint(500, 999), 1000)
    for L, K, gs, ge in class_obligations(r, d, tau, gauge, q):
        if K <= 0:
            continue
        rho, s = rho_direct(r, d, L)
        # rho must be class-constant: check on another member
        rho2, s2 = rho_direct(r + 2**d * 5, d, L)
        if (rho, s) != (rho2, s2):
            ok = False
        Nc = max(1, math.ceil(rho * ge / K))
        for k in range(0, 60):
            n = r + 2**d * k
            end, vals = syr_pow(n, L)
            phi_n = n * gs
            phi_end = end * ge
            dec = phi_end <= q * phi_n
            if dec != (n >= Nc):
                ok = False
                print('   N_c mismatch', r, d, L, n, Nc)
check('F. L26 (C4) threshold N_c is exactly the Phi = n*gamma decrease threshold (alpha = 1 reading)', ok)

# ----------------------------------------------------------------------
# Attack G: (C2) at depth 1 and depth 0 (degenerate classes)
# ----------------------------------------------------------------------
check('G. depth-1 class (1,1): zero determined blocks, so no L >= 1 satisfies (C2)', determined(1, 1) == [])
check('G. every block valuation is >= 1, so L >= 1 forces s >= 1 > d - 1 = 0 at depth 1',
      all(syr(n)[1] >= 1 for n in range(1, 2**12, 2)))

# ----------------------------------------------------------------------
# Attack H: L28 straddle arithmetic (cited only in a scope remark; tier 0)
# ----------------------------------------------------------------------
end, vals = syr_pow(105, 5)
check('H. L28 straddle example: 105 -> valuations (2,1,1,1,3) -> 101 < 105', vals == [2, 1, 1, 1, 3] and end == 101)
end4, vals4 = syr_pow(105, 4)
check('H. L28 first-return window: 105 -> (2,1,1,1) -> 269 > 210', vals4 == [2, 1, 1, 1] and end4 == 269 and end4 > 2 * 105)

print()
if failures:
    print(f'REFUTATION CANDIDATES ({len(failures)}): ' + ', '.join(failures))
    sys.exit(1)
print('ALL ATTACKS FAILED TO REFUTE (every check passed)')
sys.exit(0)
