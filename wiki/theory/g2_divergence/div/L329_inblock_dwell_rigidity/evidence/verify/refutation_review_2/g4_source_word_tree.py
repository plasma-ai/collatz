#!/usr/bin/env python3
"""Grade check g4 -- exact dwell counts by a source-side 2-adic word tree, j = 2..300.

Route
-----
Structurally different from the author's forward iteration and from the
reviewer's leg 3, which carries a 3-adic class of the END point x_m. This
leg carries, for each in-block word w = v_1..v_m, the set of START points
x_0 as {integers in [A, B] with x_0 == r (mod 2^{E(w)+1})}:

- the affine form x_m = (a x_0 + c) / 2^E (a = 3^m) gives exact integer
  bounds A, B from 2^j <= x_i < 2^{j+1} for every i <= m;
- the residue r is lifted one letter at a time by solving for the unique
  t mod 2^v with x_0 = r + 2^{E+1} t making x_{m+1} an odd integer (exact
  valuation v). The leg asserts that exactly one lift exists, which is the
  consequence of Lemma T that clause (c) uses.

Letters v = 1..6 are tried, so the leg does not assume (a). The count of a
node is the number of odd starts in B_j whose forward in-block word begins
with w; summing over words of length L-1 gives N_j(L) exactly.

What this checks (j = 2..J, default J = 300)
--------------------------------------------
1. No start has an in-block letter v >= 3; no realized word has 11 or 222.
2. Every letter has exactly one residue lift (Lemma T, as used in (c)).
3. N_j(L) equals an internal forward brute-force count for j = 2..16, and
   the reviewer's asset rows (path given) for every j both cover.
4. (c) N_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}) for every L >= 2.
5. (d) N_j(L) <= 2^{j+5/2} q^{L-1} when E_min(L) <= j+1 (squared form), and
   2^{-j} M_j(L_0) <= delta(L_0) for L_0 = 1..40 (squared form).
6. (e) the hover count N_j(L*(j)) is at most W(L*(j)-1); the leg also
   reports how many blocks have any hover start at all.

Which input would make it fail
------------------------------
A realized letter >= 3, 11 or 222; a letter with zero or two residue
lifts; a disagreement with the forward count or with the reviewer's asset;
a count above the (c) cap or the (d) geometric form; a block mass above
delta(L_0); a hover count above W(L*(j)-1).

Rerun
-----
    python3 g4_source_word_tree.py --asset <review>/assets/dwell_census.tsv [--top 300]

Standard library only; exact integers; deterministic. Exit 0 iff every
check passes. Runtime about 8 s at --top 300 (under 1 s at --top 120).
"""

import argparse
import sys

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--asset", required=True)
parser.add_argument("--top", type=int, default=300)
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


def w_table(limit):
    end1, end2, end22 = 1, 1, 0
    out = [1, 2]
    for _ in range(2, limit + 1):
        end1, end2, end22 = end2 + end22, end1, end2
        out.append(end1 + end2 + end22)
    return out


W = w_table(1000)


def count_class(lo, hi, r, mod):
    """#{x integer : lo <= x <= hi, x == r (mod mod)}."""
    if lo > hi:
        return 0
    return (hi - r) // mod - (lo - 1 - r) // mod


def tree_counts(j, ok):
    """N list (index = dwell) by the source-side word tree."""
    lo, hi = 1 << j, (1 << (j + 1)) - 1
    n_by_dwell = {1: count_class(lo, hi, 1, 2)}
    # node: (m, a, c, E, r, A, B, last letter, trailing 2s)
    stack = [(0, 1, 0, 0, 1, lo, hi, 0, 0)]
    while stack:
        m, a, c, e, r, low, high, last, twos = stack.pop()
        for v in range(1, 7):
            a2, c2, e2 = 3 * a, 3 * c + (1 << e), e + v
            # 2^j <= (a2 x + c2) / 2^e2 < 2^{j+1}
            lower = -((c2 - (1 << (j + e2))) // a2)
            upper = ((1 << (j + 1 + e2)) - 1 - c2) // a2
            new_low, new_high = max(low, lower), min(high, upper)
            if new_low > new_high:
                continue
            step = 1 << (e + 1)
            lifts = []
            for t in range(1 << v):
                x = r + step * t
                num = a2 * x + c2
                if num % (1 << e2) == 0 and (num >> e2) & 1:
                    lifts.append(x)
            ok["lift"] &= len(lifts) == 1
            r2, mod2 = lifts[0], 1 << (e2 + 1)
            cnt = count_class(new_low, new_high, r2, mod2)
            if cnt == 0:
                continue
            ok["letters"] &= v in (1, 2) and not (v == 1 and last == 1)
            twos2 = twos + 1 if v == 2 else 0
            ok["letters"] &= twos2 <= 2
            n_by_dwell[m + 2] = n_by_dwell.get(m + 2, 0) + cnt
            stack.append((m + 1, a2, c2, e2, r2, new_low, new_high, v, twos2))
    top = max(n_by_dwell)
    return [n_by_dwell.get(d, 0) for d in range(1, top + 1)]


def forward_counts(j):
    lo, hi = 1 << j, 1 << (j + 1)
    hist = {}
    for x in range(lo + 1, hi, 2):
        d, y = 1, x
        while True:
            z = 3 * y + 1
            z >>= (z & -z).bit_length() - 1
            if not lo <= z < hi:
                break
            d, y = d + 1, z
        hist[d] = hist.get(d, 0) + 1
    top = max(hist)
    return [sum(hist.get(k, 0) for k in range(d, top + 1)) for d in range(1, top + 1)]


asset = {}
with open(args.asset) as handle:
    for line in handle.read().splitlines()[1:]:
        fields = line.split("\t")
        asset[int(fields[0])] = [int(n) for n in fields[4].split(",")]

ok = {"lift": True, "letters": True}
ok_fwd = ok_asset = ok_c = ok_d1 = ok_d2 = ok_e = True
hover_blocks = []
rows = {}
for j in range(2, args.top + 1):
    n_list = tree_counts(j, ok)
    n_at = lambda d: n_list[d - 1] if d <= len(n_list) else 0  # noqa: E731
    if j <= 16:
        ok_fwd &= forward_counts(j) == n_list
    if j in asset:
        ok_asset &= asset[j] == n_list
    ls = l_star(j)
    top = len(n_list)
    for level in range(2, top + 1):
        ok_c &= n_at(level) <= W[level - 1] * max(1, 2 ** (j + 1 - e_min(level)))
        if e_min(level) <= j + 1:
            ok_d1 &= n_at(level) ** 2 * 9 ** (level - 1) <= 2 ** (2 * j + 5 + level - 1)
    for l0 in range(1, 41):
        mass = sum(d * (n_at(d) - n_at(d + 1)) for d in range(l0, ls))
        ok_d2 &= mass**2 * 9 ** (l0 - 1) <= 2 ** (2 * j + 5 + l0 - 1) * (l0 + 1) ** 2
    ok_e &= n_at(ls) <= W[ls - 1]
    if n_at(ls):
        hover_blocks.append(j)
    rows[j] = (ls, top)

check(f"no realized letter >= 3, no 11, no 222, j = 2..{args.top}", ok["letters"])
check(f"exactly one 2-adic lift per letter (Lemma T as used in (c)), j = 2..{args.top}",
      ok["lift"])
check("tree counts == forward brute counts for every L, j = 2..16", ok_fwd)
check(f"tree counts == reviewer asset rows, j = 2..{min(args.top, max(asset))}", ok_asset)
check(f"(c) N_j(L) <= W(L-1) max(1, 2^(j+1-E_min(L))), j = 2..{args.top}", ok_c)
check(f"(d) N_j(L) <= 2^(j+5/2) q^(L-1) in the sub-modulus regime, j = 2..{args.top}", ok_d1)
check(f"(d) 2^-j M_j(L0) <= delta(L0), L0 = 1..40, j = 2..{args.top}", ok_d2)
check(f"(e) hover count <= W(L*(j)-1), j = 2..{args.top}", ok_e)
print(f"     blocks with any hover start (dwell >= L*(j)), j <= {args.top}: {hover_blocks or 'none'}")
for j in (50, 100, 150, 200, 250, 300):
    if j in rows:
        print(f"     j = {j}: L* = {rows[j][0]}, max dwell = {rows[j][1]}")

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
