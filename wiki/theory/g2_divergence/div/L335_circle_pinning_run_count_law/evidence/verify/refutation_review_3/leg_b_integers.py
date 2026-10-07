#!/usr/bin/env python3
"""Leg B of refutation review 3 of L335: exhaustive integer censuses.

Route. Dwell is computed per block from a next-odd-point table with a
memoized backward pass (dwell(x) = 1 + dwell(next) when next stays in
B_j), with its own 2-adic valuation code, not the shared Syracuse
helper the author's evidence uses; the orbit legs decompose Syracuse
sequences into maximal runs by bit length, independently of the
per-point dwell table. All verdict arithmetic is exact (integers or
Fractions).

Checks (exit 0 iff all pass), full blocks j = 2..JMAX (default 24):
  B1 interface (a)(iv): every odd x in B_j whose next odd point stays
     in B_j has v in {1, 2} and v equal to the region letter
     (1 iff 3x + 1 < 2^{j+2}, i.e. x < gamma_j); for even j, gamma_j
     is an odd integer with next odd point 1 and dwell 1;
  B2 no odd point of B_j lies on a Syracuse cycle inside B_j (so every
     dwell is finite on the scanned blocks);
  B3 law (c): #{x : dwell >= L} <= 2^{j - E_min(L)} + L for every L
     from 2 to max dwell + 1 (as count 2^E <= 2^j + L 2^E);
  B4 (d): H_j <= L*(j); also the suffix corollary max dwell
     <= 2 L*(j) - 1 (see the report, finding F1), and the census datum
     H_j = 0 is reported;
  B5 (e): for every 2 <= L_0 < L*(j), 2^{-j} sum_{L_0 <= dwell < L*}
     dwell <= delta'(L_0) + Q_j(L_0) 2^{-j}, delta' taken from its
     definition with a truncated tail (a lower bound of delta');
  B6 definition reading: count of odd x with dwell >= 2 whose FIRST
     T-step (3x+1)/2 already lies outside B_j (reported; witness
     x = 25, j = 4 asserted);
  B7 orbit legs: every odd seed below 2^15 and four large seeds: each
     maximal run's dwell equals dwell_j(entry) (j <= JMAX), and per
     orbit R_j(L) <= 2^{j - E_min(L)} + L at every block and L.
Failing inputs: B3 fails on any block with more long-dwell points
than the law allows; B1 on any continuing step whose valuation
disagrees with its region; B5 on any block whose mid-dwell mass
exceeds the bound.

Rerun: python3 leg_b_integers.py [JMAX]   (~25 s at JMAX = 24)
"""

import sys
from fractions import Fraction

JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 24


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star(j):
    length = 2
    while e_min(length) < j + 1:
        length += 1
    return length


def nxt(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def delta_lower(l_0):
    tail = sum(Fraction(1, 2 ** e_min(length)) for length in range(l_0 + 1, l_0 + 400))
    return Fraction(l_0, 2 ** e_min(l_0)) + tail


ok = {name: True for name in ("B1", "B2", "B3", "B4", "B5", "B6", "B7")}
dwell_tables = {}
literal_mismatch = 0
tight = (Fraction(0), None)
rows = []
for j in range(2, JMAX + 1):
    lo, hi = 2**j, 2 ** (j + 1)
    size = 2 ** (j - 1)
    succ = [0] * size  # index (x - lo - 1) // 2
    for i in range(size):
        x = lo + 1 + 2 * i
        y, v = nxt(x)
        if lo <= y < hi:
            region = 1 if 3 * x + 1 < 2 ** (j + 2) else 2
            ok["B1"] &= v == region
            succ[i] = (y - lo - 1) // 2
        else:
            succ[i] = -1
        if succ[i] >= 0 and (3 * x + 1) // 2 >= hi:
            literal_mismatch += 1
    # dwell by memoized pass with cycle detection
    dwell = [0] * size
    for i in range(size):
        if dwell[i]:
            continue
        path, seen, k = [], set(), i
        while k >= 0 and not dwell[k]:
            if k in seen:
                ok["B2"] = False
                break
            seen.add(k)
            path.append(k)
            k = succ[k]
        base = dwell[k] if k >= 0 else 0
        for k in reversed(path):
            base += 1
            dwell[k] = base
    dwell_tables[j] = dwell
    if j % 2 == 0:
        g = (2 ** (j + 2) - 1) // 3
        ok["B1"] &= 3 * g + 1 == 2 ** (j + 2) and g % 2 == 1
        ok["B1"] &= nxt(g) == (1, j + 2) and dwell[(g - lo - 1) // 2] == 1
    top = max(dwell)
    hist = [0] * (top + 2)
    for d in dwell:
        hist[d] += 1
    at_least = [0] * (top + 3)
    for length in range(top + 1, 0, -1):
        at_least[length] = at_least[length + 1] + hist[length]
    for length in range(2, top + 2):
        e = e_min(length)
        ok["B3"] &= at_least[length] * 2**e <= 2**j + length * 2**e
        bound = Fraction(2**j, 2**e) + length
        ratio = Fraction(at_least[length]) / bound
        if ratio > tight[0]:
            tight = (ratio, (j, length, at_least[length], bound))
    star = l_star(j)
    h_j = at_least[star] if star <= top + 1 else 0
    ok["B4"] &= h_j <= star and top <= 2 * star - 1
    for l_0 in range(2, star):
        mass_num = sum(d * hist[d] for d in range(l_0, min(star, top + 1)))
        q_term = l_0**2 + sum(range(l_0 + 1, star))
        ok["B5"] &= Fraction(mass_num, 2**j) <= delta_lower(l_0) + Fraction(q_term, 2**j)
    rows.append((j, star, top, h_j))

# B6: the literal T-orbit reading witness
x = 25
ok["B6"] &= dwell_tables[4][(x - 16 - 1) // 2] == 3 and (3 * x + 1) // 2 >= 32

# B7: orbit legs
seeds = list(range(3, 2**15, 2)) + [27, 26623, 82411, 2**20 - 1, 837799, 63728127]
for seed in seeds:
    x, runs = seed, []
    while x != 1:
        j = x.bit_length() - 1
        entry, d = x, 0
        while x != 1 and x.bit_length() - 1 == j:
            d += 1
            x, _ = nxt(x)
        if j >= 2:
            runs.append((j, entry, d))
    per_block = {}
    for j, entry, d in runs:
        if j <= JMAX:
            ok["B7"] &= dwell_tables[j][(entry - 2**j - 1) // 2] == d
        per_block.setdefault(j, []).append(d)
    for j, ds in per_block.items():
        for length in range(2, max(ds) + 1):
            e = e_min(length)
            count = sum(1 for d in ds if d >= length)
            ok["B7"] &= count * 2**e <= 2**j + length * 2**e

print(f"blocks j = 2..{JMAX}: (j, L*(j), max dwell, H_j)")
for row in rows:
    print("  ", row)
print("B6 info: odd x with dwell >= 2 whose first T-step leaves B_j:", literal_mismatch)
r, where = tight
print(f"info: largest count/bound ratio for (c): {float(r):.4f} at (j, L, count, bound) = "
      f"({where[0]}, {where[1]}, {where[2]}, {where[3]})")
for name, value in ok.items():
    print(name, value)
all_ok = all(ok.values())
print("LEG B:", "PASS" if all_ok else "FAIL")
sys.exit(0 if all_ok else 1)
