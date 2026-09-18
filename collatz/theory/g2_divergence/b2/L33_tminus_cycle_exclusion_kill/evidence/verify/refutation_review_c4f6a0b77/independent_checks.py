#!/usr/bin/env python3
"""Reviewer's independent checks for L33 (fresh-context, refutation charge).

Route differs from the author's evidence: word counts are taken by DIRECT
integer iteration of T_b over full periods [1, 2^(k+j)] and over arbitrary
(non-power-of-2) ranges, never via the residue level maps tau_m; (Nd) tables
are generated at random for j = 2..5 (with and without (Nd)); the injectivity
of each odd branch of tau_m is checked by brute force for m in [j, j+4];
stopping times sigma are computed on every element of the three T_minus
cycles; (WD) is tested exactly.

Exit 0 iff all checks pass. Exact integer arithmetic only.
"""

import random
import sys

random.seed(20260918)

FAILS = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILS.append(name)
    return ok


def step(n, j, b):
    if n % 2 == 0:
        return n // 2
    return (3 * n + b[n % 2 ** j]) // 2


def wd_holds(j, b):
    # (WD): T_b(n) >= 1 for all n >= 1; the odd branch is minimized at n = r.
    return all(3 * r + b[r] >= 2 for r in b)


def nd_holds(j, b):
    imgs = [((3 * r + b[r % 2 ** j]) // 2) % 2 ** j for r in range(1, 2 ** (j + 1), 2)]
    return len(set(imgs)) == 2 ** j


def word(n, k, j, b):
    bits = []
    for _ in range(k):
        bits.append(n % 2)
        n = step(n, j, b)
    return tuple(bits)


def random_table(j, lo=-15, hi=15):
    return {r: random.choice([v for v in range(lo, hi + 1) if v % 2 != 0])
            for r in range(1, 2 ** j, 2)}


# ---------------------------------------------------------------- Step 2
# odd branch of tau_m injective for every (Nd) table, brute force.
def odd_branch_injective(j, b, m):
    imgs = set()
    for r in range(1, 2 ** (m + 1), 2):
        imgs.add(((3 * r + b[r % 2 ** j]) // 2) % 2 ** m)
    return len(imgs) == 2 ** m


def nd_table(j):
    # Construct an (Nd) table: (Nd) <=> r -> (3r + b(r))/2 mod 2^(j-1) is a
    # bijection on the odd residues mod 2^j (the pair r, r + 2^j shares b and
    # its images differ by 2^(j-1) mod 2^j). Pick a random bijection, solve
    # for b(r) mod 2^j (odd automatically), then shift by a random multiple
    # of 2^j keeping (WD).
    odds = list(range(1, 2 ** j, 2))
    targets = list(range(2 ** (j - 1)))
    random.shuffle(targets)
    b = {}
    for r, t in zip(odds, targets):
        c = t + random.choice([0, 2 ** (j - 1)])  # image mod 2^j, = t mod 2^(j-1)
        v = (2 * c - 3 * r) % 2 ** (j + 1)  # solve 3r + v = 2c mod 2^(j+1)
        assert v % 2 == 1
        v += random.randint(-2, 2) * 2 ** (j + 1)
        while 3 * r + v < 2:  # restore (WD)
            v += 2 ** (j + 1)
        b[r] = v
    return b


nd_tables = []
non_nd_tables = []
for j in (2, 3, 4, 5):
    while len([t for t in nd_tables if t[0] == j]) < 6:
        b = nd_table(j)
        if wd_holds(j, b) and nd_holds(j, b):
            nd_tables.append((j, b))
    tries = 0
    while len([t for t in non_nd_tables if t[0] == j]) < 3 and tries < 20000:
        tries += 1
        b = random_table(j)
        if wd_holds(j, b) and not nd_holds(j, b):
            non_nd_tables.append((j, b))
check('constructed (WD)+(Nd) tables at j = 2..5 (6 each, verified by nd_holds)',
      all(len([t for t in nd_tables if t[0] == j]) == 6 for j in (2, 3, 4, 5)))
check('found random (WD) tables failing (Nd) at j = 2..5',
      all(len([t for t in non_nd_tables if t[0] == j]) == 3 for j in (2, 3, 4, 5)))

# also the two j = 1 systems and the evidence's mixed tables
fixed = [(1, {1: 1}), (1, {1: -1}), (2, {1: 1, 3: 5}), (3, {1: 1, 3: 1, 5: 7, 7: 3})]
all_nd = fixed + nd_tables

ok = True
for j, b in all_nd:
    for m in range(j, j + 5):
        if not odd_branch_injective(j, b, m):
            ok = False
            print('   injectivity broke', j, b, m)
check('Step 2: odd branch of tau_m injective, m in [j, j+4], all (Nd) tables', ok)

# and the converse sanity: without (Nd) the odd branch at m = j is NOT injective
ok = all(not odd_branch_injective(j, b, j) for j, b in non_nd_tables)
check('control: without (Nd) the odd branch of tau_j fails injectivity', ok)

# ------------------------------------------------- Step 3 by direct orbits
# Every word of depth k is realized by exactly 2^j integers in [1, 2^(k+j)].
ok = True
for j, b in all_nd:
    for k in range(0, 8 - j + 2):
        M = 2 ** (k + j)
        counts = {}
        for n in range(1, M + 1):
            w = word(n, k, j, b)
            counts[w] = counts.get(w, 0) + 1
        if len(counts) != 2 ** k or any(c != 2 ** j for c in counts.values()):
            ok = False
            print('   uniform count broke', j, b, k)
check('Step 3 (direct integer route): every depth-k word has exactly 2^j '
      'realizers in one full period, all (Nd) tables', ok)

# without (Nd), the uniform count breaks at some k <= 4
ok = True
for j, b in non_nd_tables:
    broke = False
    for k in range(1, 5):
        M = 2 ** (k + j)
        counts = {}
        for n in range(1, M + 1):
            w = word(n, k, j, b)
            counts[w] = counts.get(w, 0) + 1
        if len(counts) != 2 ** k or any(c != 2 ** j for c in counts.values()):
            broke = True
            break
    ok = ok and broke
check('control: without (Nd) the uniform count breaks (k <= 4)', ok)

# ------------------------------------------------- tight Ax3 on odd ranges
# |count(w, N) - N / 2^k| < 2^j for N NOT a multiple of 2^(k+j), all k.
ok = True
worst = 0
for j, b in all_nd:
    k_top = 7 if j <= 2 else 5
    for k in range(1, k_top + 1):
        for N in (1, 2, 3, 5, 7, 11, 13, 100, 257, 1000, 2 ** (k + j) - 1,
                  2 ** (k + j) + 1, 3 * 2 ** (k + j) + 5, 4097):
            counts = {}
            for n in range(1, N + 1):
                w = word(n, k, j, b)
                counts[w] = counts.get(w, 0) + 1
            for w in counts:
                # exact rational: |2^k count - N| <= 2^k 2^j (proof: strict <)
                err = abs(2 ** k * counts[w] - N)
                worst = max(worst, err / 2 ** k / 2 ** j)
                if err >= 2 ** k * 2 ** j:
                    ok = False
            # words with zero count must also satisfy N/2^k < 2^j
            if len(counts) < 2 ** k and N >= 2 ** (k + j):
                ok = False
check('tight Ax3 on non-power-of-2 ranges: |count(w,N) - N/2^k| < 2^j, '
      'all (Nd) tables, all k, many N', ok, f'worst ratio {worst}')

# -------------------------------------------- Ax1, Ax2 constants exactly
ok = True
for j, b in all_nd:
    C1 = (1 + max(abs(v) for v in b.values()))  # twice C1, to stay in integers
    for n in range(1, 5000):
        t = step(n, j, b)
        if t < 1:
            ok = False
        if n % 2 == 0 and t * 2 != n:
            ok = False
        if n % 2 == 1 and abs(2 * t - 3 * n) > C1:
            ok = False
check('Ax1 (count(N) = N exactly), Ax2 with C1 = (1 + max|b|)/2, (WD), n < 5000', ok)
check('C1 >= 1 and C2 >= 1 for all tables',
      all((1 + max(abs(v) for v in b.values())) >= 2 and 2 ** j + 1 >= 1
          for j, b in all_nd))

# ------------------------------------------------------------ T_minus (b)
J, B = 1, {1: -1}


def orbit(n, steps):
    out = [n]
    for _ in range(steps):
        n = step(n, J, B)
        out.append(n)
    return out


check('T_minus(1) = 1', step(1, J, B) == 1)
check('5 -> 7 -> 10 -> 5', orbit(5, 3) == [5, 7, 10, 5])
eleven = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]
check('11-cycle through 17 exact and minimal period 11',
      orbit(17, 11) == eleven + [17] and 17 not in orbit(17, 10)[1:])
check('cycles pairwise disjoint',
      not ({1} & {5, 7, 10}) and not ({1} & set(eleven)) and not ({5, 7, 10} & set(eleven)))
check('(WD) for T_minus: (3n - 1)/2 >= 1 for odd n >= 1 (n = 1 gives 1)',
      all(step(n, J, B) >= 1 for n in range(1, 100000)))
ok = True
for m in range(0, 300):
    o = orbit(5 * 2 ** m, m + 3)
    if o[:m + 1] != [5 * 2 ** (m - i) for i in range(m + 1)] or o[m + 3] != 5 or 1 in o:
        ok = False
check('{5 * 2^m : m <= 299} halves to 5 then locks into {5,7,10}; never 1', ok)

# ------------------------------------- stopping time on the cycles (scope)
def sigma(x, cap=1000):
    n = x
    for k in range(1, cap + 1):
        n = step(n, J, B)
        if n < x:
            return k
    return None  # infinity within cap; on a cycle this is exact


sig = {x: sigma(x) for x in [1, 5, 7, 10] + eleven}
print('   sigma on cycle elements:', sig)
check('sigma(10) = 1 (the example in the scope paragraph)', sig[10] == 1)
check('cycle minima have sigma = infinity: sigma(1), sigma(5), sigma(17)',
      sig[1] is None and sig[5] is None and sig[17] is None)
check('every non-minimal cycle element has finite sigma',
      all(sig[x] is not None for x in [7, 10] + [e for e in eleven if e != 17]))
# the scope sentence "nontrivial cycles live inside the finite-stopping-time
# set" is therefore FALSE for the cycle minima 5 and 17
check('SCOPE SENTENCE TEST: all of {5,7,10} and the 11-cycle have finite sigma',
      all(sig[x] is not None for x in [5, 7, 10] + eleven))

# -------------------------------------------------------------- summary
if FAILS:
    print(f'FAILURES ({len(FAILS)}): ' + '; '.join(FAILS))
    sys.exit(1)
print('ALL CHECKS PASS')
sys.exit(0)
