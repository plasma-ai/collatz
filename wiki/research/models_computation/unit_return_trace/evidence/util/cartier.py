"""Integral residue-adjoint of Adams doubling, including exact phase terms."""
from io_paths import ASSETS, OUT, require
import itertools
import json
from math import prod, gcd
from pathlib import Path
from arithmetic import stab, rev_stab

def cartier(c, Q, m):
    r = len(Q)
    h = tuple((c[i] // 2 + (m - 1) // 2 * (1 - c[i] % 2) + Q[i] // 2 * (c[(i + 1) % r] % 2) for i in range(r)))
    nf = stab if prod(Q) > m ** r else rev_stab
    return nf(h, Q, m)[0]

def run(name, Q, m):
    r = len(Q)
    D = prod(Q) - m ** r
    one = (1,) * r
    b = tuple((q - 1 for q in Q))
    signed = D < 0
    D = abs(D)
    nf = rev_stab if signed else stab
    S = list(itertools.product(*(range(m if signed else q) for q in Q)))
    C = {c: cartier(c, Q, m) for c in S}
    F = {c: nf(tuple((2 * v for v in c)), Q, m)[0] for c in S}
    rel = 0
    for c in S:
        require(C[F[c]] == nf(tuple((v + (m - 1) // 2 for v in c)), Q, m)[0], 'C[F[c]] == nf(tuple((v + (m - 1) // 2 for v in c)), Q, m)[0]')
        for i in range(r):
            h = list(c)
            h[i] += 2
            j = list(C[c])
            j[i] += 1
            require(C[nf(h, Q, m)[0]] == nf(j, Q, m)[0], 'C[nf(h, Q, m)[0]] == nf(j, Q, m)[0]')
        rel += 1
    tr = {}
    current = {c: c for c in S}
    for k in range(1, 9):
        current = {c: C[current[c]] for c in S}
        tr[k] = sum((current[c] == c for c in S))
        require(tr[k] == gcd(2 ** k - 1, D) + 1, 'tr[k] == gcd(2 ** k - 1, D) + 1')
    adj = 0
    if len(S) <= 128 and (not signed):

        def lam(c):
            return int(stab(c, Q, m)[0] == b)
        for c in S:
            for h in S:
                require(lam(tuple((a + z for a, z in zip(C[c], h)))) == lam(tuple((a + 2 * z for a, z in zip(c, h)))), 'lam(tuple((a + z for a, z in zip(C[c], h)))) == lam(tuple((a + 2 * z for a, z in zip(c, h))))')
                adj += 1
    row = dict(name=name, Q=Q, m=m, relations=rel, adjunction_pairs=adj, traces=tr, fixed=[c for c in S if C[c] == c], C1=C[(0,) * r], Cz1=C[one], stab2=nf((2,) * r, Q, m)[0], unit_fixed=sum((nf(tuple((v + 1 for v in c)), Q, m)[0] == c for c in S)))
    print(json.dumps(row), flush=True)
    return row
if __name__ == '__main__':
    rows = [run(*f) for f in [('terminal', (4,), 3), ('19/5', (8, 2, 2), 3), ('5/7', (8, 2), 3), ('plus5_13', (32, 2, 2), 5), ('plus5_17', (8, 2, 8), 5), ('threshold10', (10, 2, 2, 2, 2, 4, 4, 2, 4), 3), ('minus3_5', (4, 2), 3), ('minus3_17', (16, 2, 2, 2, 4, 2, 2), 3)]]
    control = json.loads((ASSETS / 'halving_counterexample.json').read_text())[-1]
    Q = tuple(control['Q'])
    r = len(Q)
    c = (0,) * r
    trajectory = [c]
    for i in range(30):
        c = cartier(c, Q, 3)
        trajectory.append(c)
        if c in trajectory[:-1]:
            break
    print('halving_control_C_orbit', json.dumps(trajectory))
    print('halving_control_stab2_C', json.dumps(cartier(tuple(control['s']), Q, 3)))
    (OUT / 'cartier.json').write_text(json.dumps(rows, indent=2))
