"""Depth-22 initial mass eta_22 of Section 8.4 by a different generation route.

The author's kernel walks forward offsets b = 2^a off(prefix) and TESTS each
child against the residue r with a table of inverses of 2 (generate-and-test),
rounding each CDF term down at 2^-48.  Here the children are GENERATED from
the inverse Syracuse residue: x_0 = r, x_{q+1} = (2^e x_q - 1)/3 mod 3^(21-q),
and only gaps e of the parity forced by x_q mod 3 are produced (x_q = 0 mod 3
is a dead end).  This is exactly the condition off(prefix) = r (mod 3^q),
derived from r = off(prefix) + wt(prefix) x_q.  The real offset is tracked as
an exact integer numerator and each CDF term is bounded below and above at
2^-160, so the result is a rigorous enclosure of the page's lower bound

  eta_22 >= 3^22 sum_{u in U} 2^-A G((3/4 - beta_u)/omega_u).
"""

import sys

sys.setrecursionlimit(100)
DEPTH, MAX_TOTAL, R = 22, 60, 27758094806
P3 = [3 ** k for k in range(DEPTH + 1)]
SCALE_BITS = 160
assert R % 3 != 0

lower_sum = 0      # sum of floor(2^SCALE * 3^22 2^-A G)
upper_sum = 0      # sum of ceil(...)
raw = 0            # 2^60 * 3^22 * sum 2^-A   (prefix mass without the CDF factor)
leaves = 0
nodes = 0


def leaf(a, b):
    """Add 3^22 2^-a G(x), x = (3 2^a - 4 b)/(4 3^22), as floor/ceil at 2^-SCALE."""
    global lower_sum, upper_sum, raw, leaves
    num = 3 * (1 << a) - 4 * b          # > 0 by pruning
    den = 4 * P3[DEPTH]
    if num <= den:                      # G = 6x/25 on [0, 1]
        g_num, g_den = 6 * num, 25 * den
    else:                               # G = (150x - 36)/(150x + 325)
        g_num, g_den = 150 * num - 36 * den, 150 * num + 325 * den
    top = P3[DEPTH] * g_num << SCALE_BITS
    bottom = g_den << a
    q, rem = divmod(top, bottom)
    lower_sum += q
    upper_sum += q + (rem > 0)
    raw += P3[DEPTH] << (MAX_TOTAL - a)
    leaves += 1


def walk(q, a, b, x):
    """q letters chosen, total a, offset numerator b (offset = b/2^a), inverse residue x mod 3^(22-q)."""
    global nodes
    nodes += 1
    if q == DEPTH:
        leaf(a, b)
        return
    digit = x % 3
    if digit == 0:
        return
    # 2^e x = 1 (mod 3): e even if x = 1, e odd if x = 2 (mod 3).
    e = 2 if digit == 1 else 1
    budget = MAX_TOTAL - a - (DEPTH - q - 1)
    modulus = P3[DEPTH - q - 1]
    while e <= budget:
        nb = (b << e) + P3[q]
        na = a + e
        if 4 * nb >= 3 << na:          # offset >= 3/4 here and in every extension;
            # a larger gap e adds a smaller term, so keep scanning larger e
            e += 2
            continue
        nx = (((x << e) - 1) // 3) % modulus
        walk(q + 1, na, nb, nx)
        e += 2


walk(0, 0, 0, R % P3[DEPTH])
den = 1 << SCALE_BITS
print(f'leaves (positive contributions) {leaves}, tree nodes {nodes}')
print(f'eta_22 lower bound in [{lower_sum / den:.17f}, {upper_sum / den:.17f}]')
print('lower bound > 89/50 ?', 50 * lower_sum > 89 * den)
print(f'raw prefix mass 3^22 sum 2^-A = {raw}/2^60 = {raw / 2**60:.12f}')
print('author raw numerator 3073038432137824815 equal ?', raw == 3073038432137824815)
author = 580942593925936926324790140478170 / 2 ** 108
print(f'author (2^-48 floors) {author:.17f}; reviewer lower - author = {lower_sum / den - author:.3e}')
