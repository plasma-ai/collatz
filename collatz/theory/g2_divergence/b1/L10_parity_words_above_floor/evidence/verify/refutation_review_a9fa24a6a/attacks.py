#!/usr/bin/env python3
"""Independent attacks on L10 (parity words above the floor).

Fresh implementation: no import from the repository's `tools` package.
Exact integer / Fraction arithmetic in every load-bearing comparison;
the one transcendental comparison (finite-k window) is done in exact
sufficient form AND at 60-digit precision to hunt near-violations.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations

getcontext().prec = 60


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def c_prefix(n, l):
    out = []
    for _ in range(l):
        out.append(n & 1)
        n = C(n)
    return tuple(out)


def t_prefix(n, t):
    out = []
    for _ in range(t):
        out.append(n & 1)
        n = T(n)
    return tuple(out)


def has11(w):
    return any(w[i] == 1 and w[i + 1] == 1 for i in range(len(w) - 1))


def no11_words(l):
    words = [()]
    for _ in range(l):
        words = [w + (x,) for w in words for x in (0, 1)
                 if not (w and w[-1] == 1 and x == 1)]
    return words


def t_of(w):
    l, a = len(w), sum(w)
    return l - a + (1 if w and w[-1] == 1 else 0)


def subst(u):
    out = []
    for x in u:
        out.append(x)
        if x == 1:
            out.append(0)
    return tuple(out)


results = []


def report(name, ok, detail=''):
    results.append((name, ok))
    print(f'  [{"ok" if ok else "FAIL"}] {name}' + (f' -- {detail}' if detail else ''))


# ---------------------------------------------------------------- A1
# Terras bijection, independent: for t <= 16 the first t T-parities of
# n = 1..2^t are pairwise distinct (hence a bijection onto {0,1}^t).
ok = True
for t in range(1, 17):
    words = {t_prefix(n, t) for n in range(1, (1 << t) + 1)}
    if len(words) != 1 << t:
        ok = False
        break
report('A1 Terras bijection: residues mod 2^t <-> first t T-parities, all t <= 16', ok)

# ---------------------------------------------------------------- A2
# (a') EXHAUSTIVE realization: for every l <= LMAX and every n in
# [1, 8 * 2^LMAX], group n by its length-l C-prefix. Every prefix seen
# must be no-11; every no-11 word must be seen; and for each no-11 w
# the realizers n <= 8 * 2^t(w) must be EXACTLY one residue class mod
# 2^t (all congruent, and exactly 8 of them in that range).
LMAX = 14
NMAX = 8 << LMAX
prefixes = [c_prefix(n, LMAX) for n in range(1, NMAX + 1)]
ok = True
detail = ''
for l in range(1, LMAX + 1):
    groups = {}
    for n, p in enumerate(prefixes, start=1):
        groups.setdefault(p[:l], []).append(n)
    if any(has11(w) for w in groups):
        ok, detail = False, f'l={l}: a realized prefix contains 11'
        break
    expected = set(no11_words(l))
    if set(groups) != expected:
        ok, detail = False, f'l={l}: realized prefixes != no-11 words'
        break
    for w in expected:
        t = t_of(w)
        mod = 1 << t
        S = [n for n in groups[w] if n <= 8 * mod]
        if not S or len({n % mod for n in S}) != 1 or len(S) != 8:
            ok, detail = False, f'l={l} w={w} t={t} S={S[:10]}'
            break
    if not ok:
        break
report(f'A2 (a\') exhaustive: every no-11 word of length <= {LMAX} is realized by '
       f'exactly one class mod 2^t among n <= 8*2^t (and by nothing else)', ok, detail)

# The t formula is SHARP: for a trailing-1 word the class is NOT a
# class mod 2^(t-1), and for a trailing-0 word not mod 2^(t+1)-split.
ok = True
for l in range(1, 11):
    groups = {}
    for n in range(1, (8 << l) + 1):
        groups.setdefault(c_prefix(n, l), []).append(n)
    for w, S in groups.items():
        t = t_of(w)
        # residues mod 2^(t-1) must be a single class too (weaker), but
        # the class mod 2^t must be a full class: check both members r
        # and r + 2^(t-1) are NOT both realizers when t >= 1, i.e. the
        # realizer set is not a union of two classes mod 2^t.
        if len({n % (1 << t) for n in S}) != 1:
            ok = False
        if c_prefix(S[0] + (1 << (t - 1)), l) == w:      # t >= 1 always
            ok = False
report('A2b (a\') t is sharp: the realizer set is one class mod 2^t and the '
       'shift by 2^(t-1) leaves it (all l <= 10)', ok)

# ---------------------------------------------------------------- A3
# (a) substitution bridge on long prefixes for n <= 100000.
ok = True
for n in range(1, 100001):
    u = t_prefix(n, 60)
    img = subst(u)
    if c_prefix(n, len(img)) != img:
        ok = False
        break
report('A3 (a) C-word == s(T-word) on 60-T-step prefixes for all n <= 100000', ok)

# (a) no-11 on the whole C-orbit down to 1 for n <= 100000 (independent).
ok = True
for n in range(1, 100001):
    v, prev = n, 0
    while v != 1:
        cur = v & 1
        if cur == 1 and prev == 1:
            ok = False
        prev = cur
        v = C(v)
    if not ok:
        break
report('A3b (a) no factor 11 on whole C-orbits, n <= 100000', ok)

# ---------------------------------------------------------------- A4
# Properness mechanism: the all-ones T-word of width t is realized by
# exactly the class -1 mod 2^t (t <= 16); so (10)^inf has no positive
# realizer. Also: 2^t - 1 has T-word 1^t followed by 0.
ok = True
for t in range(1, 17):
    realizers = {n % (1 << t) for n in range(1, (1 << t) + 1)
                 if t_prefix(n, t) == (1,) * t}
    if realizers != {(1 << t) - 1}:
        ok = False
    if t_prefix((1 << t) - 1, t + 1) != (1,) * t + (0,):
        ok = False
report('A4 (a) all-ones T-word of width t <-> class -1 mod 2^t; 2^t-1 breaks at step t', ok)

# ---------------------------------------------------------------- A5
# (b) Cap 2 adversarial packings, exact: for integer W and a, every
# a-subset of ODD integers in (W, W + 2a + 8] must satisfy
#   prod(1 + 1/(3 m_i)) <= prod(1 + 1/(3(W+i)))            (display)
#   [prod(1 + 1/(3(W+i)))]^3 <= 1 + a/W                    (outer)
ok = True
worst = Fraction(0)
for W in range(1, 25):
    for a in range(1, 6):
        pool = [m for m in range(W + 1, W + 2 * a + 9) if m % 2 == 1]
        cap = Fraction(1)
        for i in range(1, a + 1):
            cap *= 1 + Fraction(1, 3 * (W + i))
        if cap ** 3 > 1 + Fraction(a, W):
            ok = False
        for S in combinations(pool, a):
            prod = Fraction(1)
            for m in S:
                prod *= 1 + Fraction(1, 3 * m)
            if prod > cap:
                ok = False
            worst = max(worst, prod / cap)
report('A5 (b) Cap 2 display and outer bound on all tight odd packings, W<25, a<6 (exact Q)',
       ok, f'max ratio true/cap = {float(worst):.6f}')

# Real-W falsifier family: W = j + 1/2 with the single odd value
# ceil(W) (when odd) violates the display for every j checked; the
# specific witness 17 > 33/2 with 1/51 > 2/105.
ok = Fraction(1, 51) > Fraction(2, 105) and 105 > 102
viol = 0
for j in range(1, 60):
    W = Fraction(2 * j + 1, 2)
    m = j + 1                       # smallest integer > W
    if m % 2 == 1 and (1 + Fraction(1, 3 * m)) > (1 + Fraction(1, 3 * (W + 1))):
        viol += 1
report('A5b (b) real-W falsifier: 17 > 33/2 violates the display (105 > 102); '
       'the half-integer family violates it too', ok and viol > 0, f'{viol} violations')

# Cap 1 exact on many orbits with the tight integer floor.
ok = True
for n0 in range(3, 5000, 2):
    vals, v = [], n0
    while v != 1:
        vals.append(v)
        v = C(v)
    odds = [x for x in vals if x % 2 == 1]
    W = min(odds) - 1
    if W < 1:
        continue
    prod = Fraction(1)
    for m in odds:
        prod *= 1 + Fraction(1, 3 * m)
    if prod > (1 + Fraction(1, 3 * W)) ** len(odds):
        ok = False
report('A5c (b) Cap 1 exact product form on whole orbits, odd n0 < 5000, tight integer W', ok)

# ---------------------------------------------------------------- A6
# (b) drift identity exact in Q at every step, n0 <= 3000.
ok = True
for n0 in range(1, 3001):
    v, a, e, prod = n0, 0, 0, Fraction(1)
    while v != 1:
        if v % 2:
            prod *= 1 + Fraction(1, 3 * v)
            a += 1
        else:
            e += 1
        v = C(v)
        if Fraction(n0) * Fraction(3) ** a / Fraction(2) ** e * prod != v:
            ok = False
            break
    if not ok:
        break
report('A6 (b) drift identity exact in Q at every step of every orbit, n0 <= 3000', ok)

# ---------------------------------------------------------------- A7
# (c) finite-k window on real orbit segments with the TIGHT floor
# V' = min_{j<=k} n_j - 1 (so the hypothesis holds exactly), all n0 <=
# 2000, all k >= 1 along the orbit; also with V' in {1, 16, 256, 4096}
# whenever the hypothesis holds. Exact sufficient check
#   6^a (1 + a/(3V')) n0 > 2^k V'        (uses e^x >= 1+x)
# then a 60-digit evaluation of the margin
#   a (log6 + 1/(3V')) - k log2 - log(V'/n0)
# recording the minimum margin seen.
ok = True
min_margin = None
checked = 0
LN2, LN6 = Decimal(2).ln(), Decimal(6).ln()
for n0 in range(2, 2001):
    vals, v = [n0], n0
    while v != 1:
        v = C(v)
        vals.append(v)
    a = 0
    running_min = vals[0]
    for k in range(1, len(vals)):
        if vals[k - 1] % 2 == 1:
            a += 1
        running_min = min(running_min, vals[k])
        floors = {running_min - 1} | {V for V in (1, 16, 256, 4096) if V < running_min}
        for V in floors:
            if V < 1:
                continue
            checked += 1
            suff = Fraction(6) ** a * (1 + Fraction(a, 3 * V)) * n0 > Fraction(2) ** k * V
            margin = (Decimal(a) * (LN6 + Decimal(1) / (3 * Decimal(V)))
                      - Decimal(k) * LN2 - (Decimal(V) / Decimal(n0)).ln())
            if margin <= 0:
                ok = False
            if not suff and margin <= 0:
                ok = False
            min_margin = margin if min_margin is None else min(min_margin, margin)
report(f'A7 (c) finite-k window on {checked} (orbit segment, floor) pairs, n0 <= 2000, '
       f'tight and fixed floors', ok, f'min margin = {min_margin}')

# (c) upper bound a(k) <= ceil(k/2) is exactly what no-11 gives.
ok = all(sum(w) <= (len(w) + 1) // 2 for l in range(1, 15) for w in no11_words(l))
report('A7b (c) a(k) <= ceil(k/2) on every no-11 word, l <= 14', ok)

# ---------------------------------------------------------------- A8
# (d) cyclic no-11 bound a <= floor(p/2) by enumeration, p <= 18; and
# the LINEAR bound alone allows a = (p+1)/2 for odd p (so the cyclic
# clause is load-bearing, as the proof says).
ok = True
for p in range(1, 19):
    best_cyc = best_lin = 0
    for bits in range(1 << p):
        w = [(bits >> i) & 1 for i in range(p)]
        lin = not any(w[i] and w[i + 1] for i in range(p - 1))
        cyc = lin and not (p >= 2 and w[-1] and w[0])
        if lin:
            best_lin = max(best_lin, sum(w))
        if cyc:
            best_cyc = max(best_cyc, sum(w))
    if best_cyc != p // 2 and p >= 2:
        ok = False
    if best_lin != (p + 1) // 2:
        ok = False
report('A8 (d) cyclic no-11 max ones = floor(p/2) (p >= 2); linear max = ceil(p/2), p <= 18', ok)

# (d) identity around a cycle for the trivial cycle and for the twin
# 3n-1 cycles (reversal), exact; plus the pinning algebra
# log2/log6 - a/p = (e log2 - a log3)/(p log6)  is an identity: check
# p*log2*... in exact form: (p log2 - a log6) == (e log2 - a log3).
def cyc_of(seed, m, b):
    cyc, v = [seed], (seed // 2 if seed % 2 == 0 else m * seed + b)
    while v != seed:
        cyc.append(v)
        v = v // 2 if v % 2 == 0 else m * v + b
    return cyc

ok = True
for (m, b), seeds in (((3, 1), (1,)), ((3, -1), (1, 5, 17))):
    for s in seeds:
        cyc = cyc_of(s, m, b)
        a = sum(1 for v in cyc if v % 2)
        e = len(cyc) - a
        prod = Fraction(1)
        for v in cyc:
            if v % 2:
                prod *= 1 + Fraction(b, 3 * v)
        if Fraction(2) ** e != Fraction(3) ** a * prod:
            ok = False
        if b == 1 and not (2 ** e > 3 ** a and 6 ** a < 2 ** len(cyc)):
            ok = False
        if b == -1 and not (2 ** e < 3 ** a and 6 ** a > 2 ** len(cyc)):
            ok = False
report('A8b (d) periodic identity exact on (1,4,2) and on 3n-1 cycles through 1,5,17; sign reversal', ok)

# (d) numeric pinning constant: 1/(6 W log6) < 2^-70 at W = 2^68, i.e.
# 6 log 6 > 4  <=>  6^6 > e^4; certify with e < 3: 6^6 = 46656 > 81 = 3^4 >= e^4.
ok = 6 ** 6 > 3 ** 4 and (Decimal(6) * LN6 > 4)
report('A8c (d) 6 log6 > 4 (so 1/(6W log6) < 1/(4W) = 2^-70 at W = 2^68); 6^6 > 3^4 >= e^4', ok)

# (d) the pinning chain on a synthetic large-value cycle word is not
# testable (no nontrivial cycle exists in range); check instead the
# algebraic identity log2/log6 - a/p = (e log2 - a log3)/(p log6) as a
# rational identity in the symbols (p log2 - a log6 = e log2 - a log3
# with e = p - a): coefficient check.
ok = True
for a in range(0, 10):
    for e in range(0, 10):
        p = a + e
        # coefficients of (log2, log3) on both sides: LHS p log2 - a(log2+log3)
        lhs = (p - a, -a)
        rhs = (e, -a)
        if lhs != rhs:
            ok = False
report('A8d (d) middle equality log2/log6 - a/p = (e log2 - a log3)/(p log6) as coefficient identity', ok)

# ---------------------------------------------------------------- A9
# (c) margin sign certificates: 8 > 6 and 8 < 10; and e < 3 by series.
from math import factorial
e_up = sum(Fraction(1, factorial(k)) for k in range(8)) + Fraction(2, factorial(8))
report('A9 margin certificates 2^3 > 6, 2^3 < 10; e < 3 by series with tail', 8 > 6 and 8 < 10 and e_up < 3)

print()
fails = [n for n, ok in results if not ok]
print('ALL ATTACKS FAILED TO REFUTE' if not fails else f'REFUTATIONS: {fails}')
print(f'{len(results) - len(fails)} of {len(results)} attacks produced no counterexample')
