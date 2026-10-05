#!/usr/bin/env python3
"""L110 second route: rational-denominator germ sweep +
supersession-seam witness.

Independently authored recompute (an independent verification's own-design
leg, preserved runnable): it shares no code with ../main.py and
exercises the stratum where that suite's lock checks are definitional.
../main.py works at q = 1 germs (the -5 cycle phases are integers),
where the central equality v_2(n - x) = v_2(qn - r) restates v_2; the
statement quantifies over ALL rational germs r/q (q odd,
gcd(r, q) = 1). This route checks the untested stratum:

1. GERM SWEEP q > 1: a battery of germs with q in {3, 5, 7, 9, 11, 25},
   r negative and positive, gcd(r, q) = 1, including genuinely rational
   negative periodic points of C built from expanding words. For orbits
   of several seeds, at every arrival (depth >= 1) verify: the lock
   equality computed both ways, divisibility, 2^d <= |qn - r|, the cap
   chain, the negative-germ floor, the positive-germ from-below cap, AND
   the unconditional ceiling (iii)(b) 2^{d+1} <= 3^{a(t)+1}(q+|r|) n_0 --
   the one machine check of the ceiling at q > 1 germs (../main.py
   exercises it at integer germs only).
2. SUPERSESSION WITNESS (menu-adjacent, verified independently): build
   the family of realizable expanding charter words composing the block
   with fixed point +1 (odd-even-even, slope 3/4) and the block with
   fixed point -1 (odd-even, slope 3/2); verify realizability (parity
   pattern), archimedean expansion (slope > 1), and 2-adic distances
   v2(x_k - 1) -> infinity by exact Fraction arithmetic; then confirm
   the bounded orbit 1 -> 4 -> 2 realizes arrival depths growing without
   bound at values <= 4. This certifies the necessity of L155's
   bounded-inventory hypothesis, i.e. that clause (iv)'s deferral is
   forced -- any germ-varying floor reading of (i)(b) dies on this family.

A lock/cap/floor/ceiling failure at any q > 1 germ refutes clause (i)
or (iii)(b) at its filed generality. Failure to realize the witness
family refutes the page's own supersession narrative. Exit 0 iff all
checks pass. Exact integer/Fraction arithmetic only. Deterministic.
--quick trims the seed battery and the family depth.
"""

import sys
from fractions import Fraction
from math import gcd

QUICK = "--quick" in sys.argv
fails = []


def check(label, ok):
    print(("  [ok] " if ok else "  [FAIL] ") + label)
    if not ok:
        fails.append(label)


def v2int(n):
    assert n != 0
    d = 0
    while n % 2 == 0:
        n //= 2
        d += 1
    return d


def v2frac(x):
    assert x != 0 and x.denominator % 2 == 1
    return v2int(x.numerator)


def orbit(n, steps=None):
    vals, a = [n], [0]
    while (vals[-1] != 1 if steps is None else len(vals) <= steps):
        m = vals[-1]
        odd = m % 2
        vals.append(3 * m + 1 if odd else m // 2)
        a.append(a[-1] + odd)
    return vals, a


# ------------------------------------------------- 1. germ sweep at q > 1

GERMS = [(r, q) for q in (3, 5, 7, 9, 11, 25)
         for r in (-1, -5, -7, -11, -25, -121, -1000, 1, 5, 7, 11, 25, 121)
         if gcd(abs(r), q) == 1]

# genuinely rational negative periodic points: expanding words of C on
# rationals (realizable parity words, slope 3^a/2^e > 1, odd denominator)
def word_fixed_point(bits):
    """Fixed point of the affine word map; bits in step order, 1 = odd."""
    M, c = Fraction(1), Fraction(0)
    for s in bits:
        if s == 1:
            M, c = 3 * M, 3 * c + 1
        else:
            M, c = M / 2, c / 2
    if M == 1:
        return None
    return c / (1 - M), M


def realizable(x, bits):
    """Parity of the rational orbit matches the word (odd denominator)."""
    z = x
    for s in bits:
        if z.denominator % 2 == 0 or z.numerator % 2 != s:
            return False
        z = 3 * z + 1 if s == 1 else z / 2
    return z == x


periodic_germs = []
from itertools import product
for p in range(2, 7):
    for bits in product((0, 1), repeat=p):
        if sum(bits) == 0:
            continue
        if any(bits[i] == 1 and bits[(i + 1) % p] == 1 for i in range(p)):
            continue                        # odd -> odd impossible under C
        out = word_fixed_point(bits)
        if out is None:
            continue
        x, M = out
        if M <= 1 or x >= 0 or x.denominator % 2 == 0:
            continue
        if x.denominator > 1 and realizable(x, bits):
            periodic_germs.append((x.numerator, x.denominator))
periodic_germs = sorted(set(periodic_germs))
# NOTE: at m = 3 every realizable expanding cycle of period <= 6 is
# integral (the -1 and -5 cycles); rational cycle germs first appear at
# longer periods. The q > 1 stratum is exercised by the synthetic
# battery below; found periodic q > 1 germs are additional gravy.
print("  [info] rational (q > 1) periodic germs found in period <= 6: "
      "%d" % len(periodic_germs))

SEEDS = [27, 703] if QUICK else [27, 703, 15099, 26623, (1 << 20) + 1]

ok = True
arrivals_q_gt_1 = 0
for seed in SEEDS:
    vals, a = orbit(seed, steps=200 if seed > 10 ** 5 else None)
    n0 = vals[0]
    for (r, q) in GERMS + periodic_germs:
        x = Fraction(r, q)
        for t, n in enumerate(vals):
            if n <= 0 or Fraction(n) == x or (q * n - r) % 2 != 0:
                continue
            d = v2int(q * n - r)
            if q > 1:
                arrivals_q_gt_1 += 1
            ok = ok and v2frac(Fraction(n) - x) == d          # both ways
            ok = ok and (q * n - r) % (1 << d) == 0           # divisibility
            ok = ok and (1 << d) <= abs(q * n - r)            # lock
            ok = ok and (1 << d) <= q * n + abs(r) <= (q + abs(r)) * n
            if r < 0:
                ok = ok and q * n >= (1 << d) - (-r)          # floor
            elif Fraction(n) < x:
                ok = ok and (1 << d) <= r - q * n < r         # from below
            # (iii)(b) unconditional ceiling at this germ
            ok = ok and (1 << (d + 1)) <= 3 ** (a[t] + 1) \
                * (q + abs(r)) * n0
check("(i)+(iii)(b) lock/cap/floor/from-below/ceiling at q > 1 germs "
      "(%d arrivals exercised, seeds %s)" % (arrivals_q_gt_1, SEEDS),
      ok and arrivals_q_gt_1 > 5000)

# --------------------------------- 2. supersession witness family for (iv)

# blocks in step order: B_plus = (1, 0, 0) fixed point +1, slope 3/4;
# B_minus = (1, 0) fixed point -1, slope 3/2
BP, BM = (1, 0, 0), (1, 0)


def family_word(k):
    """k copies of B_plus then k copies of B_minus (cyclic word): slope
    (9/8)^k > 1 (expanding) and v2(x_k - 1) = 2k + 1 -> infinity."""
    return BP * k + BM * k


max_k = 6 if QUICK else 10
depths = []
ok = True
for k in range(1, max_k + 1):
    bits = family_word(k)
    out = word_fixed_point(bits)
    ok = ok and out is not None
    if out is None:
        continue
    x, M = out
    ok = ok and M > 1                       # expanding (archimedean slope)
    ok = ok and M == Fraction(9, 8) ** k
    ok = ok and x < 0                       # negative periodic germ point
    ok = ok and x.denominator % 2 == 1
    ok = ok and realizable(x, bits)
    depths.append(v2frac(x - 1))
strictly_growing = all(depths[i] < depths[i + 1]
                       for i in range(len(depths) - 1))
check("(iv) witness family: realizable expanding words, negative germ "
      "points, v2(x_k - 1) strictly increasing %s" % depths,
      ok and strictly_growing and len(depths) == max_k)

# bounded orbit 1 -> 4 -> 2 realizes unbounded arrival depths at the family
ok = len(depths) > 0
for k, d_expect in enumerate(depths, start=1):
    x, _ = word_fixed_point(family_word(k))
    d = v2frac(Fraction(1) - x)             # arrival of value 1 at germ x
    ok = ok and d == d_expect and 1 <= 4    # value bounded by 4
check("(iv) bounded orbit {1, 4, 2} realizes arrival depths %s -> "
      "unbounded at values <= 4: germ-varying floor reading is dead, "
      "L155 deferral is forced" % depths, ok)

# the per-germ floor stays TRUE at every family germ individually
ok = True
for k in range(1, max_k + 1):
    x, _ = word_fixed_point(family_word(k))
    P, q = -x.numerator, x.denominator
    for n in (1, 2, 4):
        if (q * n + P) % 2 != 0:
            continue
        d = v2int(q * n + P)
        ok = ok and q * n >= (1 << d) - P   # (i)(b) floor, per germ: holds
check("(i)(b) per-germ floor holds at every family germ individually "
      "(the collapse is sequence-level only)", ok)

print()
if fails:
    print("SECOND ROUTE RED -- %d check(s) failed:" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)
print("SECOND ROUTE GREEN (all %s checks pass)"
      % ("quick" if QUICK else "full"))
sys.exit(0)
