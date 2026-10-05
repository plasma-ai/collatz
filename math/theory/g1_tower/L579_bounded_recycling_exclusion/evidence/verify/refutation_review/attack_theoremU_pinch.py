#!/usr/bin/env python3
"""Independent re-derivation of THEOREM U, the f-bracket and the depth pinch (ii).

Route differs from the author's: hops are generated from random large odd
seeds (64..400 bits) by direct T iteration for a bounded number of hops (no
orbit-to-1 requirement), plus an exhaustive small-(d, m) algebraic sweep that
never touches an orbit at all (the identity is a statement about the pair
(d, m), so it is checked directly on 2^d m - 1 for all d <= 12, odd m <= 999).
Every inequality is checked in exact integers.
"""
import random
import sys

random.seed(20260917)


def v2(n):
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def hop_from_anchor(x):
    """From an anchor x (odd), walk T until the next anchor; return
    (d, m, g, dp, mp, odd_steps, even_steps, x_next)."""
    assert x & 1
    d = v2(x + 1)
    m = (x + 1) >> d
    # walk the orbit explicitly and count odd/even steps
    y = x
    odd_steps = 0
    while y & 1:
        y = T(y)
        odd_steps += 1
    even_steps = 0
    while not (y & 1):
        y = T(y)
        even_steps += 1
    dp = v2(y + 1)
    mp = (y + 1) >> dp
    g = even_steps
    return d, m, g, dp, mp, odd_steps, even_steps, y


def check_hop(d, m, g, dp, mp, odd_steps, even_steps, xn):
    bad = []
    if odd_steps != d:
        bad.append("odd-run length != d")
    if g != v2(3 ** d * m - 1):
        bad.append("gap != v2(3^d m - 1)")
    if mp * 2 ** (dp + g) != 3 ** d * m + 2 ** g - 1:
        bad.append("THEOREM U fails")
    # f-bracket: f = 1 + (2^g-1)/(3^d m) in [1 + 1/(2x'+1), 1 + 1/x')
    y, c = 3 ** d * m, 2 ** g - 1
    if not (c * (2 * xn + 1) >= y):
        bad.append("f-bracket lower fails")
    if not (c * xn < y):
        bad.append("f-bracket upper fails")
    if (c * (2 * xn + 1) == y) != (g == 1):
        bad.append("f-bracket left equality iff tight fails")
    # depth pinch lower: 2^{d'+g} m' >= 3^d + 1
    lhs = 2 ** (dp + g) * mp
    if lhs < 3 ** d + 1:
        bad.append("pinch lower fails")
    # pinch upper, case 2^g <= 3^d: lhs < 3^d (m+1)
    if 2 ** g <= 3 ** d and not (lhs < 3 ** d * (m + 1)):
        bad.append("pinch upper (case 2^g<=3^d) fails")
    # pinch upper, case 2^g > 3^d: 2^{d'} m' < m + 1
    if 2 ** g > 3 ** d and not (2 ** dp * mp < m + 1):
        bad.append("pinch upper (case 2^g>3^d) fails")
    # the statement's combined upper: d' < L3 d + log2(m+1) - 1
    #   <=> 2^{d'+1} < 3^d (m+1)   (exact integer form)
    if not (2 ** (dp + 1) < 3 ** d * (m + 1)):
        bad.append("statement upper d' < L3 d + log2(m+1) - 1 fails")
    # the statement's lower: d' > L3 d - g - log2 m'  <=> 2^{d'+g} m' > 3^d
    if not (lhs > 3 ** d):
        bad.append("statement lower fails")
    return bad


n_hops = 0
n_case_big_gap = 0
failures = []
# Leg A: random large seeds, bounded number of hops each
for trial in range(3000):
    bits = random.randint(64, 400)
    x = random.getrandbits(bits) | 1 | (1 << (bits - 1))
    for _ in range(12):
        h = hop_from_anchor(x)
        bad = check_hop(*h)
        n_hops += 1
        if 2 ** h[2] > 3 ** h[0]:
            n_case_big_gap += 1
        if bad:
            failures.append((x, h[:5], bad))
        x = h[7]
# Leg B: algebraic sweep over (d, m) with no orbit at all
for d in range(1, 13):
    for m in range(1, 1000, 2):
        x = 2 ** d * m - 1
        h = hop_from_anchor(x)
        if h[0] != d or h[1] != m:
            failures.append((x, h[:5], ["anchor coordinates disagree"]))
        bad = check_hop(*h)
        n_hops += 1
        if 2 ** h[2] > 3 ** h[0]:
            n_case_big_gap += 1
        if bad:
            failures.append((x, h[:5], bad))
# Leg C: the 'd > C/(L3-1) forces d' > d' implication, exact form:
#   with C = G + log2 M, d > C/(L3-1)  <=> 3^d > 2^d * 2^G * M  (real form
#   (L3-1) d > G + log2 M).  Check on every generated hop with G = g, M = max(m, m')
#   that whenever 3^d > 2^(d+g) * max(m, m') we have d' > d.
impl_fail = 0
impl_tested = 0
random.seed(7)
for trial in range(3000):
    bits = random.randint(20, 200)
    x = random.getrandbits(bits) | 1 | (1 << (bits - 1))
    for _ in range(12):
        d, m, g, dp, mp, *_r, xn = hop_from_anchor(x)
        M = max(m, mp)
        if 3 ** d > 2 ** (d + g) * M:
            impl_tested += 1
            if not dp > d:
                impl_fail += 1
                failures.append((x, (d, m, g, dp, mp), ["d > C/(L3-1) but d' <= d"]))
        x = xn

print("hops checked:", n_hops, " of which case 2^g > 3^d:", n_case_big_gap)
print("pinch implication instances tested:", impl_tested, " failures:", impl_fail)
print("failures:", len(failures))
for f in failures[:10]:
    print(f)
sys.exit(1 if failures else 0)
