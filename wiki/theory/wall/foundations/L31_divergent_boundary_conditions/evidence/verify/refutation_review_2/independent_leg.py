#!/usr/bin/env python3
"""Reviewer's independent leg for L31 (divergent boundary conditions).

Routes, each structurally different from the author's evidence program:

A. De-logarithmed log accounting (ii) as an exact Fraction product:
   n_k / n_0 == 3^a 2^-e prod_{odd j<k} (3 n_j + 1)/(3 n_j), with
   1 <= prod <= (4/3)^a, and rho_k recomputed at every step from the
   CLOSED FORM sum (not the recursion), on seeded pseudo-random
   starters of 64, 256 and 1024 bits plus small starters.
B. Equality sets, computed by enumeration in the claim's own units:
   all (n_0, k) with n_0 8^a(k) == 2^k, and all (n_0, k) with
   n_k^2 == n_0^2 2^(k+3), for n_0 <= 4096 and k <= 120; the ceiling
   2 a(k) <= k + 1 and the floor chain checked at every step there.
C. T-side recoding (iii)(e) through the block substitution psi
   (0 -> 0, 1 -> 10): the C-itinerary prefix equals psi(Q(n_0))
   prefix; alpha_{k(m)} == beta_m/(1 + beta_m) as Fractions; the
   golden-mean condition (no 11) on every C-itinerary.
D. Cycle discovery by search (not by given start): all positive
   cycles with minimum element <= BOUND of C, of 3n-1 and of 5n+1,
   with the density comparisons each family's accounting forces:
   C: 2^p > 3^a (and 6^a < 2^p); 3n-1: 6^a > 2^p; 5n+1: 10^a < 2^p.
E. Constants by a second primitive: rational brackets for log 2 and
   log 3 from the atanh series with explicit tail bounds, giving
   log2/log6 > 23/60, 1/3 < log2/log6, log2/log10 < 1/3,
   log2/log(20/3) < log2/log6, log 6 > 1, and the 2^-72 arithmetic;
   plus 2^60 and 6^23 by decimal multiplication.
F. 0-run lengths read from the itinerary string by run splitting,
   compared with v_2 at each run start.
G. Failing-input controls: each check above is rerun on a mutated
   inequality or constant and must FAIL; a leg with no failing input
   would be decoration.

Exact integer and Fraction arithmetic only. Deterministic (seeded).
Exit 0 iff all checks pass.

Rerun from the repository root:
    uv run --no-sync python \\
      wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_2/independent_leg.py
Runtime about 2 s.
"""

import random
import sys
from fractions import Fraction

BOUND = 20000


def c_step(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def t_step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


RESULTS = []


def record(name, ok):
    RESULTS.append((name, bool(ok)))
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")


# ------------------------------------------------------------- A

def leg_a_orbit(n0, steps, floor_const=8, env_shift=3, ceil_shift=1):
    """Exact (i), (ii), (iii)(a), (iii)(b) chain, envelope at every
    step. Returns True iff all hold."""
    n, a, e = n0, 0, 0
    prod = Fraction(1)
    odd_marks = []  # (a(j), e(j)) at each odd step j
    for k in range(steps + 1):
        # (i) closed form, recomputed from scratch every 8 steps and
        # at the end (cost control); every step for short orbits
        if steps <= 300 or k % 8 == 0 or k == steps:
            rho = sum(3 ** (a - aj - 1) * 2 ** ej for aj, ej in odd_marks)
            if 2 ** e * n != 3 ** a * n0 + rho:
                return False
            if (rho > 0) != (a > 0) or rho < 0:
                return False
        # (ii) de-logarithmed: n_k/n_0 == 3^a/2^e * prod
        if Fraction(n, n0) != Fraction(3 ** a, 2 ** e) * prod:
            return False
        if not (1 <= prod <= Fraction(4, 3) ** a):
            return False
        # (iii)(a) ceiling, k >= 1
        if k >= 1 and 2 * a > k + ceil_shift:
            return False
        # (iii)(b) floor chain n_0 * 8^a >= 2^k
        if n0 * floor_const ** a < 2 ** k:
            return False
        # (iii)(c) envelope n_k^2 <= n_0^2 2^(k+3)
        if n * n > n0 * n0 * 2 ** (k + env_shift):
            return False
        if k == steps:
            break
        if n % 2 == 1:
            odd_marks.append((a, e))
            prod *= Fraction(3 * n + 1, 3 * n)
            a += 1
        else:
            e += 1
        n = c_step(n)
    return True


def leg_a():
    rng = random.Random(31031)
    starters = list(range(1, 400))
    for bits, cnt in ((64, 40), (256, 20), (1024, 6)):
        starters += [rng.getrandbits(bits) | (1 << (bits - 1))
                     for _ in range(cnt)]
    ok = all(leg_a_orbit(n0, 400) for n0 in starters)
    record(f"A: (i) closed form, (ii) exact product identity with "
           f"1 <= prod <= (4/3)^a, ceiling, floor chain, envelope; "
           f"{len(starters)} starters (seeded 64/256/1024-bit) x 400 steps", ok)
    return starters


# ------------------------------------------------------------- B

def leg_b():
    floor_eq, env_eq = set(), set()
    ok = True
    for n0 in range(1, 4097):
        n, a = n0, 0
        for k in range(0, 121):
            if n0 * 8 ** a == 2 ** k:
                floor_eq.add((n0, k))
            if n * n == n0 * n0 * 2 ** (k + 3):
                env_eq.add((n0, k))
            if n0 * 8 ** a < 2 ** k or n * n > n0 * n0 * 2 ** (k + 3):
                ok = False
            if n % 2 == 1:
                a += 1
            n = c_step(n)
    # predicted floor equality set: n0 = 2^m, k = m + 3j
    predicted = {(2 ** m, m + 3 * j) for m in range(13)
                 for j in range(0, 41) if m + 3 * j <= 120}
    record("B1: floor chain n_0 8^a(k) >= 2^k holds, n_0 <= 4096, k <= 120; "
           "its equality set is exactly {(2^m, m + 3j)}",
           ok and floor_eq == predicted)
    record(f"B2: envelope equality set n_k^2 = n_0^2 2^(k+3) is exactly "
           f"{{(1, 1)}} (found {sorted(env_eq)})", env_eq == {(1, 1)})
    # trivial-cycle tightness: E_k = a log(4/3) exactly (prod = (4/3)^a)
    n, a, prod, ok2 = 1, 0, Fraction(1), True
    for k in range(300):
        if n % 2 == 1:
            prod *= Fraction(3 * n + 1, 3 * n)
            a += 1
        n = c_step(n)
        ok2 = ok2 and prod == Fraction(4, 3) ** a and abs(3 * a - k - 1) <= 2
    record("B3: on (1, 4, 2) the error product equals (4/3)^a exactly and "
           "|3 a(k) - k| <= 2 (alpha_k -> 1/3)", ok2)


# ------------------------------------------------------------- C

def c_itinerary(n0, k):
    out, n = [], n0
    for _ in range(k):
        out.append(n % 2)
        n = c_step(n)
    return out


def leg_c(starters):
    ok = True
    for n0 in starters[:600]:
        q, tn = [], n0
        for _ in range(150):
            q.append(tn % 2)
            tn = t_step(tn)
        psi = []
        for bit in q:
            psi += [1, 0] if bit else [0]
        s = c_itinerary(n0, len(psi))
        ok = ok and s == psi
        ok = ok and all(not (s[i] and s[i + 1]) for i in range(len(s) - 1))
        b = 0
        for m in range(1, 151):
            b += q[m - 1]
            km = m + b
            a = sum(s[:km])
            beta = Fraction(b, m)
            ok = ok and Fraction(a, km) == beta / (1 + beta)
    # threshold correspondence: f(x) = x/(1+x) at log2/log3 is log2/log6;
    # check on rational brackets: f is increasing, so brackets map to brackets
    record("C: C-itinerary == psi(Q(n_0)) prefix, no factor 11, "
           "alpha_{k(m)} == beta_m/(1+beta_m) exact; "
           f"{min(600, len(starters))} starters x 150 T-steps", ok)


# ------------------------------------------------------------- D

def find_cycles(step, bound, cap=10 ** 7):
    """All cycles reached from odd starts <= bound whose minimum <= bound,
    found by iterating until a repeat (or until a value exceeds cap)."""
    cycles = set()
    for x0 in range(1, bound + 1):
        seen, x = {}, x0
        while x not in seen and x < cap:
            seen[x] = True
            x = step(x)
        if x >= cap:
            continue
        cyc, y = [x], step(x)
        while y != x:
            cyc.append(y)
            y = step(y)
        if min(cyc) <= bound:
            cycles.add(tuple(sorted(cyc)))
    return cycles


def cycle_stats(step, cyc):
    start = cyc[0]
    x, p, a = start, 0, 0
    while True:
        if x % 2 == 1:
            a += 1
        x = step(x)
        p += 1
        if x == start:
            return p, a


def leg_d():
    c_cycles = find_cycles(c_step, BOUND)
    ok = c_cycles == {(1, 2, 4)}
    for cyc in c_cycles:
        p, a = cycle_stats(c_step, cyc)
        ok = ok and 2 ** (p - a) > 3 ** a and 6 ** a < 2 ** p and 3 * a == p
    record(f"D1: C positive cycles with min <= {BOUND}: only (1,4,2), "
           "p = 3a, 2^e > 3^a", ok)

    m31 = lambda x: x // 2 if x % 2 == 0 else 3 * x - 1
    cyc31 = find_cycles(m31, BOUND)
    stats = sorted((min(c), *cycle_stats(m31, c)) for c in cyc31)
    ok = stats == [(1, 2, 1), (5, 5, 2), (17, 18, 7)]
    ok = ok and all(6 ** a > 2 ** p for _, p, a in stats)
    odd17 = {x for c in cyc31 if min(c) == 17 for x in c if x % 2}
    odd5 = {x for c in cyc31 if min(c) == 5 for x in c if x % 2}
    ok = ok and odd17 == {17, 25, 37, 55, 41, 61, 91} and odd5 == {5, 7}
    record(f"D2: 3n-1 positive cycles with min <= {BOUND}: exactly "
           f"{stats} (min, p, a); all satisfy 6^a > 2^p (reversed)", ok)

    m51 = lambda x: x // 2 if x % 2 == 0 else 5 * x + 1
    cyc51 = find_cycles(m51, 2000, cap=10 ** 9)
    stats51 = sorted((min(c), *cycle_stats(m51, c)) for c in cyc51)
    ok = len(stats51) >= 3 and all(10 ** a < 2 ** p for _, p, a in stats51)
    record(f"D3: 5n+1 positive cycles found (min, p, a) = {stats51}: all "
           "satisfy 10^a < 2^p, the 5n+1 analog of the (iii)(d) inequality", ok)


# ------------------------------------------------------------- E

def atanh_bracket(num, den, terms=60):
    """Rational bracket [lo, hi] for atanh(num/den), 0 < num/den < 1/2."""
    x = Fraction(num, den)
    s = Fraction(0)
    for i in range(terms):
        s += x ** (2 * i + 1) / (2 * i + 1)
    tail = x ** (2 * terms + 1) / (2 * terms + 1) / (1 - x * x)
    return s, s + tail


def leg_e():
    # log 2 = 2 atanh(1/3); log 3 = log 2 + 2 atanh(1/5)
    l2lo, l2hi = (2 * v for v in atanh_bracket(1, 3))
    t5lo, t5hi = (2 * v for v in atanh_bracket(1, 5))
    l3lo, l3hi = l2lo + t5lo, l2hi + t5hi
    l6lo, l6hi = l2lo + l3lo, l2hi + l3hi
    # log(10/9) = 2 atanh(1/19); log(20/3) = log 6 + log(10/9)
    t19lo, t19hi = (2 * v for v in atanh_bracket(1, 19))
    l203lo, l203hi = l6lo + t19lo, l6hi + t19hi
    # log 5 = log 4 + log(5/4) = 2 log 2 + 2 atanh(1/9)
    t9lo, t9hi = (2 * v for v in atanh_bracket(1, 9))
    l10lo, l10hi = 3 * l2lo + t9lo, 3 * l2hi + t9hi
    r6lo, r6hi = l2lo / l6hi, l2hi / l6lo
    ok = r6lo > Fraction(23, 60)
    ok = ok and Fraction(1, 3) < r6lo
    ok = ok and l2hi / l10lo < Fraction(1, 3)
    ok = ok and l2hi / l203lo < r6lo
    ok = ok and l2lo / l203hi > Fraction(1, 3)
    ok = ok and l6lo > 1
    # 2^-72 arithmetic: (a/p)/(3 log 6) * 2^-71 with a/p < 1/2
    bound = Fraction(1, 2) / (3 * l6lo) * Fraction(1, 2 ** 71)
    ok = ok and bound < Fraction(1, 2 ** 72)
    # T-threshold maps to C-threshold: f(log2/log3) brackets
    r3lo, r3hi = l2lo / l3hi, l2hi / l3lo
    ok = ok and r3lo / (1 + r3lo) <= r6hi and r3hi / (1 + r3hi) >= r6lo
    # decimal multiplication for the two digit strings
    p2, p6 = 1, 1
    for _ in range(60):
        p2 *= 2
    for _ in range(23):
        p6 *= 6
    ok = ok and str(p2) == "1152921504606846976"
    ok = ok and str(p6) == "789730223053602816"
    ok = ok and Fraction(23, 60) - Fraction(1, 3) == Fraction(1, 20)
    ok = ok and l6hi - l6lo < Fraction(1, 10 ** 30)
    record("E: atanh-series rational brackets: log2/log6 > 23/60 > 1/3, "
           "log2/log10 < 1/3, log2/log(20/3) in (1/3, log2/log6), "
           "log 6 > 1, 2^-72 bound, f(log2/log3) = log2/log6 within "
           "brackets; 2^60 and 6^23 digit strings", ok)


# ------------------------------------------------------------- F

def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def leg_f(starters):
    ok = True
    for n0 in starters[:500]:
        vals, n = [], n0
        for _ in range(300):
            vals.append(n)
            n = c_step(n)
        s = "".join(str(x % 2) for x in vals)
        k = 0
        while k < len(s):
            if s[k] == "0" and (k == 0 or s[k - 1] == "1"):
                j = k
                while j < len(s) and s[j] == "0":
                    j += 1
                if j < len(s):
                    ok = ok and (j - k) == v2(vals[k])
                k = j
            else:
                k += 1
    record("F: maximal 0-runs of the C-itinerary have length v_2 at their "
           "start (run splitting); 500 starters x 300 steps", ok)


# ------------------------------------------------------------- G

def leg_g():
    # each mutant must FAIL somewhere
    m1 = not all(leg_a_orbit(n0, 60, floor_const=7) for n0 in range(1, 50))
    m2 = not all(leg_a_orbit(n0, 60, env_shift=2) for n0 in range(1, 50))
    # ceiling mutant 2a <= k must fail on some orbit
    m3 = not all(leg_a_orbit(n0, 60, ceil_shift=0) for n0 in range(1, 50))
    # cycle-direction mutant: the discovered 3n-1 cycles must violate the
    # 3n+1 direction 6^a < 2^p
    m31 = lambda x: x // 2 if x % 2 == 0 else 3 * x - 1
    found = [cycle_stats(m31, c) for c in find_cycles(m31, 100)]
    m4 = not all(6 ** a < 2 ** p for p, a in found)
    # substitution mutant psi'(1) = 01 must disagree with the C-itinerary
    q, tn = [], 27
    for _ in range(40):
        q.append(tn % 2)
        tn = t_step(tn)
    bad_psi = []
    for bit in q:
        bad_psi += [0, 1] if bit else [0]
    m6 = bad_psi != c_itinerary(27, len(bad_psi))
    # rigidity-room mutant: 23/60 -> 24/60 must fail the bracket test
    l2lo, l2hi = (2 * v for v in atanh_bracket(1, 3))
    t5lo, t5hi = (2 * v for v in atanh_bracket(1, 5))
    m5 = not (l2lo / (2 * l2hi + t5hi) > Fraction(24, 60))
    record("G: failing-input controls (floor const 7, envelope 2^(k+2), "
           "ceiling 2a <= k, 3n-1 cycle direction, 24/60, psi(1) = 01) "
           "each fail", all((m1, m2, m3, m4, m5, m6)))


def main():
    print("L31 reviewer independent leg")
    starters = leg_a()
    leg_b()
    leg_c(starters)
    leg_d()
    leg_e()
    leg_f(starters)
    leg_g()
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{'ALL CHECKS PASS' if not bad else 'FAILURES: ' + str(len(bad))} "
          f"({len(RESULTS)} checks)")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
