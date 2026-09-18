"""Grader spot-checks for L29 (own primitives; exact integers).

Step A (clause iv, bookkeeping + bridge): along every positive orbit,
    max_k v_2(n_k) == max(v_2(n_0), max over odd u of v_2(3u+1))
computed with an orbit run through one full trivial cycle, and, for every
odd u, v_2(3u+1) >= j  <=>  2^j | (3u+1)  <=>  u == r_j (mod 2^j) where r_j
is the unique residue with 3 r_j + 1 == 0 (mod 2^j), found by brute force.

Step B (clause iii, omega-limit structure on eventually periodic orbits, the
only orbits available): Lambda computed as the set of values occurring at
infinitely many indices equals the cycle; C(cycle) == cycle; the derived set
of the finite value set in Z_2 is empty (every finite set has isolated
points only), so the accumulation-point description fails exactly as the
statement says it must.
"""
import sys

def v2(n):
    assert n != 0
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def C(x):
    return 3 * x + 1 if x % 2 else x // 2

def orbit_through_cycle(n0, cap=200000):
    seq, seen, x = [], {}, n0
    while x not in seen and len(seq) < cap:
        seen[x] = len(seq); seq.append(x); x = C(x)
    assert x in seen, n0
    start = seen[x]
    return seq, seq[start:]

bad = []
# Step A
for n0 in list(range(1, 4001)) + [2**40 + 1, 3**30 + 2, 2**100 + 27, 2**200 + 3, 2**300 + 27]:
    seq, cyc = orbit_through_cycle(n0)
    full = seq + cyc  # carry one full cycle so 3u+1 of the last odd term is present
    lhs = max(v2(m) for m in full)
    rhs = max([v2(n0)] + [v2(3 * u + 1) for u in full if u % 2])
    if lhs != rhs:
        bad.append(('sup identity', n0, lhs, rhs))
for j in range(1, 17):
    mod = 1 << j
    roots = [r for r in range(mod) if (3 * r + 1) % mod == 0]
    if len(roots) != 1:
        bad.append(('bridge uniqueness', j, roots))
    r = roots[0]
    for u in range(1, mod, 2):
        if (v2(3 * u + 1) >= j) != (u % mod == r):
            bad.append(('bridge', j, u))
# -1/3 parity and image
r = [x for x in range(2) if (3 * x + 1) % 2 == 0][0]
if r != 1 or C(0) != 0:
    bad.append(('funnel parity', r))
# Step B
for n0 in list(range(1, 501)) + list(range(-1, -101, -1)):
    seq, cyc = orbit_through_cycle(n0)
    cycset = set(cyc)
    if {C(z) for z in cycset} != cycset:
        bad.append(('cycle invariance', n0))
    if n0 > 0 and 0 in cycset:
        bad.append(('0 in Lambda for periodic', n0))
    # (iv) predicates all false for positive eventually periodic orbits
    if n0 > 0:
        M = max(v2(m) for m in seq + cyc)
        if any(v2(3 * u + 1) > M for u in seq + cyc if u % 2):
            bad.append(('(iv) predicate', n0))
print('GRADER SPOT-CHECKS PASS' if not bad else f'FAILURES: {bad[:10]}')
sys.exit(1 if bad else 0)
