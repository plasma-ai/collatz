#!/usr/bin/env python3
"""Grade check g3 -- exhaustive forward census of in-block runs, every odd start, j = 2..25.

Route
-----
Plain forward Syracuse iteration from every odd x in B_j = [2^j, 2^{j+1}),
j = 2..J (default 25, about 33.5 million starts). For each start the leg
follows the in-block run and checks every step, then aggregates per block.
This extends the reviewer's forward cross-check (j <= 18) and is written
from the statement, not from the reviewer's or the author's code.

What this checks
----------------
1. (a) on integers, every odd x in B_j: the next odd point lies in B_j
   exactly when (v = 1 and x <= b_j) or (v = 2 and x > b_j), with
   b_j = floor((2^{j+2}-2)/3); a v = 1 image that leaves B_j lies in
   B_{j+1}; a v = 2 image that leaves lies in B_{j-1}; every v >= 3 image
   lies below 2^j.
2. (b) every forward in-block word has letters in {1,2}, no 11, no 222,
   and its v-sum E satisfies E_min(L) <= E <= m + ceil(2m/3).
3. (c) pinning: all starts in B_j sharing a word prefix w agree mod
   2^{E(w)+1} (hence mod 2^{E(w)}); the leg counts the classes with two
   or more starts and modulus 2^{E_min} >= 4, where the claimed pin bites.
4. (c) N_j(L) := #{odd x in B_j : forward in-block dwell >= L} obeys
   N_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}) for every L >= 2. N_j(L)
   bounds R_j(L) for every distinct-values orbit at once (distinct runs
   have distinct entries, and a run's dwell is its entry's forward dwell).
5. (d) M_j(L_0) := sum of forward dwells d(x) over odd x in B_j with
   L_0 <= d(x) < L*(j) obeys 2^{-j} M_j(L_0) <= delta(L_0) for
   L_0 = 1..40, as M^2 9^{L_0-1} <= 2^{2j+5+L_0-1} (L_0+1)^2; it bounds
   the block mass of every distinct-values orbit at once.
6. (e) no start has dwell >= L*(j) in range, so H_j = 0 <= W(L*(j)-1).
7. Scope paragraph: max dwell 8, 8, 9, 10, 11 at j = 12..16 against
   L*(j) = 10, 11, 11, 12, 13, and max dwell < L*(j) for every j <= 16.
8. The N_j(L) lists equal the reviewer's asset rows (the asset path is an
   argument) for every j the two cover.

Which input would make it fail
------------------------------
A start whose in-block step disagrees with the forced letter; a word with
a letter >= 3, 11 or 222; two starts with a shared prefix that differ mod
2^{E+1}; a count above the (c) cap; a block mass above delta(L_0); a
hover start; census values other than those the scope paragraph states;
or an asset row that differs from the forward counts.

Rerun
-----
    python3 g3_forward_census.py --asset <review>/assets/dwell_census.tsv [--top 25]

Standard library only; exact integers; deterministic. Exit 0 iff every
check passes. Runtime about 30 s at --top 25 (about 3 s at --top 22).
"""

import argparse
import sys

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--asset", required=True)
parser.add_argument("--top", type=int, default=25)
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
    """W(m) from the three suffix states: ends in 1, in a lone 2, in 22."""
    end1, end2, end22 = 0, 0, 0
    out = [1]
    for m in range(1, limit + 1):
        if m == 1:
            end1, end2, end22 = 1, 1, 0
        else:
            end1, end2, end22 = end2 + end22, end1, end2
        out.append(end1 + end2 + end22)
    return out


W = w_table(200)
ok_a = ok_b = ok_pin = ok_c = ok_d = ok_e = True
pin_bite = 0
census = {}
counts = {}
for j in range(2, args.top + 1):
    lo, hi = 1 << j, 1 << (j + 1)
    b_j = ((1 << (j + 2)) - 2) // 3
    hist = {}
    pins = {}  # prefix code -> (residue mod 2^{E+1}, number of starts)
    for x0 in range(lo + 1, hi, 2):
        x, word_code, e_sum, m, last, run2 = x0, 1, 0, 0, 0, 0
        while True:
            z = 3 * x + 1
            v = (z & -z).bit_length() - 1
            y = z >> v
            inside = lo <= y < hi
            ok_a &= inside == ((v == 1 and x <= b_j) or (v == 2 and x > b_j))
            if not inside:
                if v == 1:
                    ok_a &= hi <= y < 2 * hi
                elif v == 2:
                    ok_a &= lo // 2 <= y < lo
                else:
                    ok_a &= y < lo
                break
            # letter checks of (b)
            ok_b &= v in (1, 2) and not (v == 1 and last == 1)
            run2 = run2 + 1 if v == 2 else 0
            ok_b &= run2 <= 2
            last = v
            m += 1
            e_sum += v
            word_code = 3 * word_code + v
            # pinning: every start with this prefix agrees mod 2^{E+1}
            residue = x0 & ((1 << (e_sum + 1)) - 1)
            seen = pins.get(word_code)
            if seen is None:
                pins[word_code] = (residue, 1, m)
            else:
                ok_pin &= seen[0] == residue
                pins[word_code] = (seen[0], seen[1] + 1, m)
            x = y
        dwell = m + 1
        ok_b &= e_min(dwell) <= e_sum <= m + -(-2 * m // 3)
        hist[dwell] = hist.get(dwell, 0) + 1
    pin_bite += sum(1 for residue, n, m in pins.values()
                    if n >= 2 and e_min(m + 1) >= 2)
    top = max(hist)
    n_ge = [0] * (top + 2)
    for d in range(top, 0, -1):
        n_ge[d] = n_ge[d + 1] + hist.get(d, 0)
    counts[j] = n_ge[1:top + 1]
    census[j] = top
    ls = l_star(j)
    for level in range(2, top + 1):
        ok_c &= n_ge[level] <= W[level - 1] * max(1, 2 ** (j + 1 - e_min(level)))
    for l0 in range(1, 41):
        mass = sum(d * hist.get(d, 0) for d in range(l0, ls))
        ok_d &= mass**2 * 9 ** (l0 - 1) <= 2 ** (2 * j + 5 + l0 - 1) * (l0 + 1) ** 2
    ok_e &= top < ls
    print(f"     j = {j:2d}: L* = {ls:2d}, max dwell {top:2d}, N_j(L) = {counts[j]}")

check(f"(a) forced letter and exit blocks, every odd x, j = 2..{args.top}", ok_a)
check(f"(b) letters in {{1,2}}, no 11, no 222, E bracket, j = 2..{args.top}", ok_b)
print(f"     prefix classes with >= 2 starts and E_min >= 2 (pin modulus >= 4): {pin_bite}")
check(f"(c) shared-prefix starts agree mod 2^(E+1), j = 2..{args.top}",
      ok_pin and pin_bite > 0)
check(f"(c) N_j(L) <= W(L-1) max(1, 2^(j+1-E_min(L))), j = 2..{args.top}", ok_c)
check(f"(d) 2^-j M_j(L0) <= delta(L0), L0 = 1..40, j = 2..{args.top}", ok_d)
check(f"(e) no start with dwell >= L*(j), j = 2..{args.top}", ok_e)
check("scope paragraph: max dwell(12..16) = 8, 8, 9, 10, 11",
      [census[j] for j in range(12, 17)] == [8, 8, 9, 10, 11])
check("scope paragraph: L*(12..16) = 10, 11, 11, 12, 13",
      [l_star(j) for j in range(12, 17)] == [10, 11, 11, 12, 13])

shared = 0
ok_asset = True
with open(args.asset) as handle:
    for line in handle.read().splitlines()[1:]:
        j, ls, top, hov, n_list = line.split("\t")
        j = int(j)
        if j in counts:
            shared += 1
            ok_asset &= [int(n) for n in n_list.split(",")] == counts[j]
            ok_asset &= int(top) == census[j] and int(ls) == l_star(j) and int(hov) == 0
check(f"reviewer asset rows equal the forward counts ({shared} shared blocks)",
      ok_asset and shared == args.top - 1)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
