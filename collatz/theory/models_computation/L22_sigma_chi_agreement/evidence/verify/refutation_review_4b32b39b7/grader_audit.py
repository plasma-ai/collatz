#!/usr/bin/env python3
"""Grader's third-route spot check of the L22 class audit.

Route: DFS over residues carrying x = T^j(r) directly along the tree
(lift rule T^j(r + 2^j) = T^j(r) + 3^a, an even shift for the parity
readout), so no rho recurrence and no closed-form rho and no inverse
map is used.  At every first dip the class is confirmed by iterating T
on n_min from scratch; the margin is recovered as 2^j (n_min - T^j(n_min)),
which equals n_min d - rho by the affine identity.  Exact integers.
"""
import sys, time

JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
P3 = [3 ** k for k in range(JMAX + 3)]

def T(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1

t0 = time.time()
counts, minima, mindrop, viol, tight, bad = {}, {}, {}, [], [], []
depth_nodes = [0] * (JMAX + 1)
stack = [(0, 0, 0, 0)]  # (j, r, a, x = T^j(r))
while stack:
    j, r, a, x = stack.pop()
    depth_nodes[j] += 1
    if j == JMAX:
        continue
    two_j = 1 << j
    L = j + 1
    p = x & 1
    r0, x0 = (r, x) if p == 0 else (r + two_j, x + P3[a])      # even next step
    r1, x1 = (r + two_j, x + P3[a]) if p == 0 else (r, x)      # odd next step
    # odd extension always survives
    stack.append((L, r1, a + 1, (3 * x1 + 1) >> 1))
    if P3[a] > (two_j << 1):
        stack.append((L, r0, a, x0 >> 1))
        continue
    if P3[a] == (two_j << 1):
        bad.append(('equality', L, r0))
    # first dip at level L, residue r0 mod 2^L, odd count a
    modL = two_j << 1
    n_min = r0 if r0 > 1 else r0 + modL
    lit = r0 if r0 >= 1 else modL
    # direct orbit confirmation from scratch at n_min
    y, odd = n_min, 0
    ok = True
    for i in range(L):
        odd += y & 1
        y = T(y)
        if i + 1 < L and y <= n_min:
            ok = False
    if odd != a or y >= n_min:
        ok = False
    if not ok:
        bad.append(('orbit', L, r0, n_min))
    margin = modL * (n_min - y)
    counts[L] = counts.get(L, 0) + 1
    if L not in minima or margin < minima[L]:
        minima[L] = margin
        mindrop[L] = n_min - y
    if margin <= 0:
        viol.append((L, r0))
    z = lit
    for i in range(L):
        z = T(z)
    if z >= lit:
        tight.append((L, r0, lit))
tot = sum(counts.values())
print(f'JMAX={JMAX} elapsed {time.time()-t0:.1f}s; survivors by depth 0..{JMAX-1} sum = {sum(depth_nodes[:JMAX])}; total nodes {sum(depth_nodes)}')
print('levels:', sorted(counts))
print('total classes:', tot)
for L in sorted(counts):
    print(f'  L{L:2d} count {counts[L]:7d} min margin {minima[L]} (= 2^{L} * drop {mindrop[L]})')
print('violations:', viol)
print('tight (literal least member does not drop):', tight)
print('anomalies:', bad[:5], len(bad))
ok = (not viol and not bad and tight == [(2, 1, 1)]
      and sorted(counts) == [1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26, 27, 29][:len(counts)])
if JMAX >= 30:
    ok = ok and tot == 1166059 and (minima[1], minima[2], minima[18], minima[29]) == (2, 4, 43253760, 24159191040)
print('GRADER AUDIT', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
