#!/usr/bin/env python3
"""Leg 3 -- exact global dwell counts by a backward 3-adic word route.

Route
-----
The author's evidence iterates integers forward. This leg never does
that for its main counts. For a block j it walks the tree of in-block
Syracuse words w = v_1..v_m (letters v = 1..8 allowed; the leg does
not assume (a)). A node stores the set of possible m-th odd points
x_m as {integers y in a real interval [lo, hi) with y == c (mod
2 3^m)}. Appending a letter v maps the interval through
y -> (3y+1)/2^v, clips it to B_j, and solves 2^v y' == 3c+1
(mod 2 3^{m+1}) for the new class (an odd y' gives valuation exactly
v). The x_m -> x_0 correspondence is a bijection, so the integer count
of a node is the number of odd x_0 in B_j whose forward in-block word
starts with w. Summing over words of length L-1 gives
    N_j(L) := #{odd x in B_j : forward in-block dwell of x >= L},
for every L, exactly. For any orbit with pairwise distinct values,
R_j(L) <= N_j(L), since distinct runs have distinct entries and a
run's dwell is its entry's forward dwell. The same holds for the run
mass in (d) and the hover count in (e).

What this leg checks (j = 2..J, default J = 80)
------------------------------------------------
1. Every realized word uses letters {1,2} only, has no 11 and no 222.
2. Cross-check: N_j(L) equals a forward brute-force count for every L,
   j = 2..18.
3. (c) N_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}) for every L >= 2.
4. (d) per-L geometric form in the sub-modulus regime E_min(L) <= j+1:
   N_j(L) <= 2^{j+5/2} (sqrt2/3)^{L-1}, as the squared integer
   inequality N^2 9^{L-1} <= 2^{2j+5+L-1}.
5. (d) block mass: for every L_0 = 1..40,
   M_j(L_0) := sum over odd x in B_j with L_0 <= dwell(x) < L*(j)
   of dwell(x) satisfies 2^{-j} M_j(L_0) <= delta(L_0), as the squared
   integer inequality M^2 9^{L_0-1} <= 2^{2j+5+L_0-1} (L_0+1)^2.
6. (e) hover count: N_j(L*(j)) <= W(L*(j)-1), and
   W(L*(j)-1)^25 < 6^25 2^{7(j+1)}.
7. Census: the per-block maximum dwell for j = 12..16 is 8, 8, 9, 10,
   11 (the scope paragraph's fence datum), reproduced by this route.
8. The computed table (j, L*(j), max dwell, hover count, N_j(L) list)
   equals assets/dwell_census.tsv on the rows both cover (the asset
   holds j = 2..80), which this leg writes with --write-asset. The
   table is recomputed on every run; the asset only pins the expected
   values. An exploratory run with --top 200 (about 20 s) passes
   checks 1-7 and finds no hover start in any block j <= 200.

The leg prints, for information only, the largest ratio N_j(L)/cap
and the largest ratio 2^{-j} M_j(L_0)/delta(L_0) per j (floats; no
verdict rides on them).

Which input would make it fail
------------------------------
A word with a 11, 222 or letter >= 3 inside a block; any (j, L) with
more starts of dwell >= L than the cap; a block mass above delta; a
hover count above W(L*(j)-1); a census value different from the
scope paragraph; a disagreement between the backward and forward
counts; a DFS deeper than 10 j + 50 (raises: an in-block cycle or a
bug, never silently capped).

Rerun
-----
    python3 leg3_word_route_counts.py            # J = 80, about 1 s
    python3 leg3_word_route_counts.py --top 40   # faster
    python3 leg3_word_route_counts.py --write-asset

Standard library only; exact integers and Fractions; deterministic.
Exit 0 iff every check passes.
"""

import argparse
import os
import sys
from fractions import Fraction
from math import ceil, floor

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "dwell_census.tsv")

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--top", type=int, default=80, help="largest block j")
parser.add_argument("--write-asset", action="store_true")
args = parser.parse_args()

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def e_min(dwell):
    m = dwell - 1
    return m + m // 2


def l_star(j):
    dwell = 1
    while e_min(dwell) < j + 1:
        dwell += 1
    return dwell


def w_count(limit):
    """W(m) by direct suffix-free counting over last-two-letter states."""
    out = [1, 2]
    counts = {(1, 2): 1, (2, 1): 1, (2, 2): 1}
    out.append(3)
    for _ in range(3, limit + 1):
        nxt = {}
        for (a, b), c in counts.items():
            for z in (1, 2):
                if (b == 1 and z == 1) or (a == 2 and b == 2 and z == 2):
                    continue
                nxt[(b, z)] = nxt.get((b, z), 0) + c
        counts = nxt
        out.append(sum(counts.values()))
    return out


W = w_count(400)


def count_in_class(lo, hi, c, mod):
    """#{integers y : lo <= y < hi, y == c (mod mod)} for rational lo, hi."""
    first = ceil(lo)
    last = ceil(hi) - 1
    if last < first:
        return 0
    return floor(Fraction(last - c, mod)) - floor(Fraction(first - 1 - c, mod))


def backward_counts(j, vmax=8):
    """Return (N list indexed by dwell, list of realized words)."""
    low, high = Fraction(2**j), Fraction(2 ** (j + 1))
    root = (0, 1, 2, low, high, ())
    n_by_dwell = {1: count_in_class(low, high, 1, 2)}
    words = []
    stack = [root]
    depth_cap = 10 * j + 50
    while stack:
        m, c, mod, lo, hi, word = stack.pop()
        for v in range(1, vmax + 1):
            new_lo = max(low, (3 * lo + 1) / 2**v)
            new_hi = min(high, (3 * hi + 1) / 2**v)
            if new_lo >= new_hi:
                continue
            p3 = 3 ** (m + 1)
            r3 = ((3 * c + 1) * pow(2**v, -1, p3)) % p3
            c_new = r3 if r3 % 2 else r3 + p3
            mod_new = 2 * p3
            cnt = count_in_class(new_lo, new_hi, c_new, mod_new)
            if cnt == 0:
                continue
            new_word = word + (v,)
            if len(new_word) > depth_cap:
                raise RuntimeError(f"depth cap exceeded at j = {j}")
            n_by_dwell[m + 2] = n_by_dwell.get(m + 2, 0) + cnt
            words.append(new_word)
            stack.append((m + 1, c_new, mod_new, new_lo, new_hi, new_word))
    top = max(n_by_dwell)
    return [0] + [n_by_dwell.get(d, 0) for d in range(1, top + 1)], words


def forward_counts(j):
    hist = {}
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        dwell, y = 1, x
        while True:
            z = 3 * y + 1
            z >>= (z & -z).bit_length() - 1
            if z.bit_length() - 1 != j:
                break
            dwell += 1
            y = z
        hist[dwell] = hist.get(dwell, 0) + 1
    top = max(hist)
    n_ge = [0] * (top + 2)
    for d in range(top, 0, -1):
        n_ge[d] = n_ge[d + 1] + hist.get(d, 0)
    return n_ge[: top + 1]


ok_words = ok_cross = ok_c = ok_d1 = ok_d2 = ok_e = True
rows = []
info = []
for j in range(2, args.top + 1):
    n_ge, words = backward_counts(j)
    for word in words:
        text = "".join(map(str, word))
        ok_words &= set(word) <= {1, 2} and "11" not in text and "222" not in text
    if j <= 18:
        ok_cross &= forward_counts(j) == n_ge
    max_dwell = len(n_ge) - 1
    ls = l_star(j)
    worst_c = 0.0
    for level in range(2, max_dwell + 1):
        cap = W[level - 1] * max(1, 2 ** (j + 1 - e_min(level)))
        ok_c &= n_ge[level] <= cap
        worst_c = max(worst_c, n_ge[level] / cap)
        if e_min(level) <= j + 1:
            ok_d1 &= n_ge[level] ** 2 * 9 ** (level - 1) <= 2 ** (2 * j + 5 + level - 1)

    def n_at(d):
        return n_ge[d] if d <= max_dwell else 0

    worst_d = 0.0
    for l0 in range(1, 41):
        mass = sum(d * (n_at(d) - n_at(d + 1)) for d in range(l0, ls))
        ok_d2 &= mass**2 * 9 ** (l0 - 1) <= 2 ** (2 * j + 5 + l0 - 1) * (l0 + 1) ** 2
        delta_sq = Fraction(32 * (l0 + 1) ** 2 * 2 ** (l0 - 1), 9 ** (l0 - 1))
        if mass:
            worst_d = max(worst_d, (float(Fraction(mass, 2**j) ** 2 / delta_sq)) ** 0.5)
    hovers = n_at(ls)
    ok_e &= hovers <= W[ls - 1]
    ok_e &= W[ls - 1] ** 25 < 6**25 * 2 ** (7 * (j + 1))
    rows.append((j, ls, max_dwell, hovers, n_ge[1:]))
    info.append((j, ls, max_dwell, hovers, worst_c, worst_d))

check(f"backward words use letters 1,2 only, no 11, no 222, j = 2..{args.top}",
      ok_words)
check("backward counts == forward brute counts for every L, j = 2..18", ok_cross)
check(f"(c) N_j(L) <= W(L-1) max(1, 2^(j+1-E_min(L))), j = 2..{args.top}", ok_c)
check(f"(d) N_j(L) <= 2^(j+5/2) q^(L-1) in the sub-modulus regime, j = 2..{args.top}",
      ok_d1)
check(f"(d) 2^-j M_j(L0) <= delta(L0), L0 = 1..40, j = 2..{args.top}", ok_d2)
check(f"(e) hover count <= W(L*-1) < 6 2^(7(j+1)/25), j = 2..{args.top}", ok_e)
census = {r[0]: r[2] for r in rows}
check("census fence: max dwell(12..16) = 8, 8, 9, 10, 11",
      [census[j] for j in range(12, 17)] == [8, 8, 9, 10, 11])

print("     j  L*  maxdwell  hovers  max N/cap   max mass/delta")
for j, ls, md, hv, wc, wd in info:
    if j <= 20 or j % 10 == 0 or hv:
        print(f"    {j:3d} {ls:3d} {md:6d} {hv:7d}   {wc:9.3g}   {wd:9.3g}")

lines = ["j\tL_star\tmax_dwell\thover_count\tN_j(L) for L = 1..max_dwell"]
for j, ls, md, hv, n_list in rows:
    lines.append(f"{j}\t{ls}\t{md}\t{hv}\t{','.join(map(str, n_list))}")
text = "\n".join(lines) + "\n"
if args.write_asset:
    with open(ASSET, "w") as handle:
        handle.write(text)
    print(f"     wrote {ASSET}")
else:
    try:
        with open(ASSET) as handle:
            stored = handle.read()
    except OSError:
        stored = None

    def rows_up_to(table, limit):
        return "".join(
            line for line in table.splitlines(keepends=True)
            if line.startswith("j\t") or int(line.split("\t")[0]) <= limit
        )

    if stored is not None:
        shared = min(args.top, int(stored.splitlines()[-1].split("\t")[0]))
        stored, text = rows_up_to(stored, shared), rows_up_to(text, shared)
    check("recomputed table equals assets/dwell_census.tsv (shared rows)",
          stored == text)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
