#!/usr/bin/env python3
"""RESOLVE 137.3 third-pass driver 2: lowest-endpoint read supply.

Independent implementation of CONVERGE's N2 closed form (two-block collapse)
and N3 cap, from near_critical_read_supply clause 1's counting formula:
reading residues at valuation h, head B (odd, 2^v B < D) number
c_h(B) = floor(J_h(B)/2), J_h(B) = floor((L+B-1)/D), L = 2^(A-h).

Cross-checks:
- closed form vs per-residue brute force (iterate every odd rho at every
  h >= v, apply the criterion directly) on a grid;
- the corpus's own clause-2 table at (84,53), (233,147), (317,200) —
  one MORE pin than CONVERGE validated (it checked (84,53) only);
- (19,12) zero (no-dip regime);
- near-critical enumeration K <= 3000, the cap, extremes, sums, slope;
- exact display-gate decimals for every figure quoted in the staged drafts.

Exact integer/Fraction arithmetic, stdlib only.  Verdict bound to exit.
"""
import sys
from fractions import Fraction

V = 6
FAILS = []


def ok(label, got, want):
    good = got == want
    print(f"[{'OK ' if good else 'BAD'}] {label}: got {got} want {want}")
    if not good:
        FAILS.append(label)


def count_odd(lo, hi):
    """#odd integers in [lo, hi] (0 if empty)."""
    if hi < lo:
        return 0
    return (hi + 1) // 2 - lo // 2


def closed_form(A, D, v=V, want_mults=False):
    """N_v(A,D) by the two-block collapse; optionally the per-h multiplicity sets."""
    Bmax = D // (1 << v)
    total = 0
    mults = {}
    for h in range(v, A):
        L = 1 << (A - h)
        if L <= D:
            break
        q, r = divmod(L - 1, D)
        cut = D - 1 - r
        n_lo = count_odd(1, min(cut, Bmax))
        n_hi = count_odd(max(cut + 1, 1), Bmax)
        c_lo, c_hi = q // 2, (q + 1) // 2
        total += n_lo * c_lo + n_hi * c_hi
        if want_mults:
            ms = set()
            if n_lo:
                ms.add(c_lo)
            if n_hi:
                ms.add(c_hi)
            if ms - {0}:
                mults[h] = ms
    return (total, mults) if want_mults else total


def brute(A, D, v=V):
    """Per-residue count: every h >= v, every odd rho < 2^(A-h), criterion direct."""
    n = 0
    for h in range(v, A):
        L = 1 << (A - h)
        for rho in range(1, L, 2):
            x = (D * rho) % L
            B = (-x) % D
            if B % 2 == 1 and (B << v) < D:
                n += 1
    return n


def dec_trunc(fr, sig):
    """(mantissa_digits, exponent, next_digit): fr = 0.d1d2... x 10^(e+1) style;
    returns first `sig` significant digits TRUNCATED plus the next digit."""
    n, d = fr.numerator, fr.denominator
    assert n > 0
    e = 0
    while n >= 10 * d:
        d *= 10
        e += 1
    while n < d:
        n *= 10
        e -= 1
    digs = (n * 10 ** (sig)) // d  # sig+1 digits
    s = str(digs)
    return s[:sig], e, int(s[sig])


def show(label, fr, sig=8):
    m, e, nxt = dec_trunc(fr, sig)
    print(f"    {label} = {m[0]}.{m[1:]}e{e:+03d} (next digit {nxt}) [exact trunc]")
    return m, e, nxt


# ------------------------------------------------- closed form vs brute force
print("== closed form vs per-residue brute force ==")
bad = []
tested = 0
for A in range(8, 19):
    dmax = 399 if A <= 16 else 149
    for D in range(3, dmax + 1, 2):
        tested += 1
        if closed_form(A, D) != brute(A, D):
            bad.append((A, D))
ok(f"closed form == brute force on {tested} (A,D) cells, A=8..18", bad, [])
nc = [(A, D) for A in range(8, 19) for D in range(3, (399 if A <= 16 else 149) + 1, 2)
      if 127 * D < (1 << A)]
nz = [(A, D) for (A, D) in nc if closed_form(A, D) > 0]
print(f"    grid contains {len(nc)} near-critical cells, {len(nz)} with N > 0")
ok("some grid cells are near-critical with nonzero supply (nonvacuous check)",
   len(nz) > 100, True)

# ------------------------------------------------- corpus clause-2 table pins
print("== corpus near_critical_read_supply clause-2 table (three rungs) ==")
D84 = 3**53 - 2**84
n84, m84 = closed_form(84, D84, want_mults=True)
per_h = {}
for h in sorted(m84):
    Lh = 1 << (84 - h)
    q, r = divmod(Lh - 1, D84)
    cut = D84 - 1 - r
    Bmax = D84 // (1 << V)
    per_h[h] = (count_odd(1, min(cut, Bmax)) * (q // 2)
                + count_odd(max(cut + 1, 1), Bmax) * ((q + 1) // 2))
ok("(84,53) h=6 reading residues", per_h.get(6, 0), 947637980764525816356)
ok("(84,53) h=7 reading residues", per_h.get(7, 0), 315879326921508605452)
ok("(84,53) h>=8 zero", all(h in (6, 7) for h in per_h), True)
ok("(84,53) multiplicity sets", (m84.get(6), m84.get(7)), ({3}, {1}))
ok("(84,53) N_6 total", n84, 947637980764525816356 + 315879326921508605452)

D233 = 2**233 - 3**147
# corpus page says "(a 227-bit integer)" -- the exact bit length is 226;
# flagged as a page defect for REVIEW (the count value itself is confirmed)
ok("(233,147) D bit length (corpus parenthetical says 227 -- defect)",
   D233.bit_length(), 226)
n233, m233 = closed_form(233, D233, want_mults=True)
ok("(233,147) h=6 reading residues (corpus)", n233,
   782933359827393401844917277564447409110759290358188704743027425756)
ok("(233,147) only h=6 contributes, multiplicity {1}",
   (sorted(m233), m233.get(6)), ([6], {1}))

D317 = 2**317 - 3**200
n317, m317 = closed_form(317, D317, want_mults=True)
ok("(317,200) h=6 reading residues (corpus)", n317,
   10815551673742116879659306526674902313317286259274220850040931552226365791233482488168451743)
ok("(317,200) only h=6 contributes, multiplicity {1}",
   (sorted(m317), m317.get(6)), ([6], {1}))

ok("(19,12) no-dip regime: closed form gives 0", closed_form(19, 3**12 - 2**19), 0)

# ------------------------------------------------- near-critical rungs K<=3000
print("== near-critical rungs K <= 3000, cap, extremes, slope ==")
import math
rungs = []
for K in range(1, 3001):
    t = K * math.log2(3)
    for A in (int(t) - 1, int(t), int(t) + 1):
        if A < 1:
            continue
        D = abs((1 << A) - 3**K)
        if D >= 3 and 127 * D < (1 << A):
            rungs.append((A, K, D))
rungs.sort()
ok("count of near-critical rungs (K <= 3000)", len(rungs), 67)
ok("largest A", rungs[-1][0], 4701)

dens = {}
for A, K, D in rungs:
    dens[(A, K)] = Fraction(closed_form(A, D), 1 << A)

cap_leading = Fraction(1, 1 << 13)
viol_stated, viol_strict = [], []
for A, K, D in rungs:
    M = Fraction(1 << A, D)
    bitM = ((1 << A) // D).bit_length()
    rhs = cap_leading + Fraction(1, 1 << 7) / D + Fraction(bitM) / (Fraction(1 << 14) * M)
    if dens[(A, K)] >= rhs:
        viol_stated.append((A, K))
    if dens[(A, K)] > cap_leading:
        viol_strict.append((A, K))
ok("cap (stated bound) holds at every near-critical rung", viol_stated, [])
ok("strict density <= 2^-13 at every near-critical rung", viol_strict, [])

# the stated cap must hold at EVERY rung, not only near-critical: grid check
viol_grid = []
for A in range(V + 1, 19):
    dmax = 399 if A <= 16 else 149
    for D in range(3, dmax + 1, 2):
        M = Fraction(1 << A, D)
        bitM = max(((1 << A) // D).bit_length(), 1)
        rhs = cap_leading + Fraction(1, 1 << 7) / D + Fraction(bitM) / (Fraction(1 << 14) * M)
        if Fraction(closed_form(A, D), 1 << A) >= rhs:
            viol_grid.append((A, D))
ok("cap (stated bound) holds at every grid cell (incl. non-near-critical)",
   viol_grid, [])

dmax_rung = max(rungs, key=lambda r: dens[(r[0], r[1])])
dmin_rung = min(rungs, key=lambda r: dens[(r[0], r[1])])
ok("max-density rung", dmax_rung[:2], (1054, 665))
ok("min-density rung", dmin_rung[:2], (4048, 2554))

total = sum(dens.values())
slope = total / 4701
mean = total / 67
Mmax = Fraction(1 << 1054, dmax_rung[2])
M84 = Fraction(1 << 84, D84)

print("== display-gate exact decimals (staged-draft figures) ==")
show("density(1054,665)", dens[(1054, 665)])
show("density(1054,665) * 2^13", dens[(1054, 665)] * 8192)
show("density(4048,2554)", dens[(4048, 2554)])
show("density(4048,2554) * 2^13", dens[(4048, 2554)] * 8192)
show("density(84,53)", dens[(84, 53)])
show("density(84,53) * 2^13", dens[(84, 53)] * 8192)
show("margin(1054,665)", Mmax)
show("margin(4048,2554)", Fraction(1 << 4048, dmin_rung[2]))
show("margin(84,53)", M84)
show("margin ratio (1054,665)/(84,53)", Mmax / M84)
show("sum of densities (A<=4701)", total)
for cut, want in ((84, None), (821, None), (1623, None), (2360, None), (4701, None)):
    show(f"cumulative sum A<={cut}",
         sum(v for (a, k), v in dens.items() if a <= cut))
show("mean density (sum/67)", mean)
show("mean * 2^13", mean * 8192)
show("slope = sum/4701", slope)
show("1/slope", 1 / slope)
show("rung density in A (67/4701)", Fraction(67, 4701))
heur = 2 / (127 * math.log(3))
print(f"    heuristic rung density 2/(127 ln 3) = {heur:.10f} (float)")
print(f"    heuristic slope = heuristic density x exact mean = "
      f"{heur * float(mean):.6e} (float)")
print(f"    measured slope (exact trunc above); ratio heuristic/measured = "
      f"{heur * float(mean) / float(slope):.6f}")
digits = int((1 / slope) * Fraction(30103, 100000))  # log10(2) > 0.30103 truncation
print(f"    decimal digits of 2^(1/slope): ~ {digits} (using log10(2)~0.30103, trunc)")

# multiples structure note
cop = [(A, K) for A, K, D in rungs if math.gcd(A, K) == 1]
print(f"    coprime rungs among the 67: {len(cop)}; "
      f"non-coprime are integer multiples of coprime cells")

print()
if FAILS:
    print(f"VERDICT: FAIL ({len(FAILS)} failed checks)")
    sys.exit(1)
print("VERDICT: PASS -- r2_supply, zero failed checks")
