"""Counterexample test for a cyclic carry potential at a single defect."""
from checks import require
from defect_transport import P, J, Q, data
from itertools import combinations
from fractions import Fraction as F
import json
BOUND = 100000
D = P + J + P + Q
k, a, n, delta = data(D)
nh = F(9 * n - 11 * delta, 8)
require(nh.denominator == 1, 'nh.denominator == 1')
nh = int(nh)
period = 2 ** a
inverse = pow(3 ** k, -1, period)
residues = {}
for cuts in combinations(range(1, a), k - 1):
    cuts = (0,) + cuts + (a,)
    target = tuple((cuts[j + 1] - cuts[j] for j in range(k)))
    nt = data(target)[2]
    z = (nh - nt) // 2 * inverse % period
    require(z not in residues, 'z not in residues')
    residues[z] = (target, nt)
qdigits = {-19 * d % 32: d for d in (0, 2, 6, 5, 9, 15)}

def normal(z):
    out = []
    if z % 8 in (0, 1):
        v = (9 * z - z % 8) // 8
        out.append((v, 'P', (2, 1) if z % 8 == 0 else (1, 2)))
    if z % 32 in qdigits:
        digit = qdigits[z % 32]
        nt = 19 + 2 * digit
        dictionary = {19: (1, 1, 3), 23: (1, 2, 2), 31: (1, 3, 1), 29: (2, 1, 2), 37: (2, 2, 1), 49: (3, 1, 1)}
        out.append(((27 * z + digit) // 32, 'Q', dictionary[nt]))
    return [(v, letter, t) for v, letter, t in out if -BOUND <= v <= BOUND]
hits = []
tested = 0
for z in range(-BOUND, BOUND + 1):
    entry = residues.get(z % period)
    if entry is None:
        continue
    target, nt = entry
    v = (2 * 3 ** k * z + nt - nh) // 2 ** (a + 1)
    require(2 ** (a + 1) * v == 2 * 3 ** k * z + nt - nh, '2 ** (a + 1) * v == 2 * 3 ** k * z + nt - nh')
    if not -BOUND <= v <= BOUND:
        continue
    tested += 1
    visited = {v: []}
    queue = [v]
    for t in queue:
        if t == z:
            path = visited[t]
            source = D + sum((P if label == 'P' else Q for _, label, _ in path), ())
            output = target + sum((word for _, _, word in path), ())
            kk, aa, ns, dd = data(source)
            ntotal = data(output)[2]
            require(8 * ntotal == 9 * ns + (-11 + 16 * z) * dd, '8 * ntotal == 9 * ns + (-11 + 16 * z) * dd')
            loss = sum((e >= 2 for e in source)) - sum((e >= 2 for e in output))
            hits.append({'entry': z, 'exit': v, 'following': ''.join((row[1] for row in path)), 'loss': loss, 'target': output, 'source': source, 'carry_path': [v] + [row[0] for row in path]})
            break
        for row in normal(t):
            if row[0] not in visited:
                visited[row[0]] = visited[t] + [row]
                queue.append(row[0])
print(json.dumps({'bound': BOUND, 'D_residues': len(residues), 'D_edges_tested': tested, 'closed_walks': hits}, indent=2))
