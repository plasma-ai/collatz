"""Exact control for Theorem C: positive-carry descent among same-total cycles.

For forcing c (odd, prime to 3), coprime totals (A,K), D=2^A-3^K>0, list every
primitive word whose rational cycle is an integer c-cycle (D | cS).  Each is a
min-depth word; quotient coordinates Theta_i = 2^nu_i x_j.  A positive carry
from w to w' is Theta - Theta' > 0 coordinatewise.  Report, per (c,A,K) with
>=2 cycles, whether every non-minimal-mass cycle has a positive descent.
"""
import itertools, json, math, sys
from support import OUTPUT
from math import gcd

def comps(A, K):
    for cuts in itertools.combinations(range(1, A), K - 1):
        pts = (0,) + cuts + (A,)
        yield tuple((pts[i + 1] - pts[i] for i in range(K)))

def primitive(w):
    K = len(w)
    return all((w != w[d:] + w[:d] for d in range(1, K) if K % d == 0))

def mindepth(w, A, K):
    B = [0]
    for a in w[:-1]:
        B.append(B[-1] + a)
    e = [K * B[j] - A * j for j in range(K)]
    j0 = min(range(K), key=lambda j: e[j])
    return w[j0:] + w[:j0]

def labels(w, c, D):
    K = len(w)
    A = sum(w)
    xs = []
    for r in range(K):
        u = w[r:] + w[:r]
        S, B = (0, 0)
        for j in range(K):
            S += 3 ** (K - 1 - j) * 2 ** B
            B += u[j]
        xs.append(c * S)
    return xs

def theta(w, c, D):
    K = len(w)
    A = sum(w)
    B = [0]
    for a in w[:-1]:
        B.append(B[-1] + a)
    xs = labels(w, c, D)
    th = [None] * K
    for j in range(K):
        e = K * B[j] - A * j
        if not e >= 0:
            raise AssertionError('e >= 0')
        i = -A * j % K
        nu = (e - i) // K
        if not K * nu + i == e:
            raise AssertionError('K * nu + i == e')
        th[i] = 2 ** nu * xs[j] // D
    return th
out = {'cases': [], 'summary': {}}
forcings = [c for c in range(1, 260, 2) if c % 3]
tot_multi = 0
tot_complete = 0
tot_pairs = 0
tot_pos = 0
for K in range(2, 10):
    for A in range(K + 1, 2 * K + 2):
        if gcd(A, K) != 1:
            continue
        D = 2 ** A - 3 ** K
        if D <= 0:
            continue
        words = set()
        for w in comps(A, K):
            if primitive(w):
                words.add(mindepth(w, A, K))
        words = sorted(words)
        Svals = {}
        for w in words:
            Svals[w] = labels(w, 1, D)[0]
        for c in forcings:
            cyc = [w for w in words if c * Svals[w] % D == 0]
            if not cyc:
                continue
            ths = {w: theta(w, c, D) for w in cyc}
            if c == 1:
                out['cases'].append({'c': 1, 'A': A, 'K': K, 'cycles': [list(w) for w in cyc]})
            if len(cyc) < 2:
                continue
            tot_multi += 1
            mass = {w: sum(ths[w]) for w in cyc}
            mmin = min(mass.values())
            pos_edges = 0
            complete = True
            for w in cyc:
                has = False
                for v in cyc:
                    if v == w:
                        continue
                    tot_pairs += 1
                    Q = [a - b for a, b in zip(ths[w], ths[v])]
                    if not all((q != 0 for q in Q)):
                        raise AssertionError('all((q != 0 for q in Q))')
                    if all((q > 0 for q in Q)):
                        pos_edges += 1
                        has = True
                        if not mass[v] <= mass[w] - K:
                            raise AssertionError('mass[v] <= mass[w] - K')
                if mass[w] > mmin and (not has):
                    complete = False
            tot_pos += pos_edges
            tot_complete += complete
            if len(out['cases']) < 400:
                out['cases'].append({'c': c, 'A': A, 'K': K, 'ncycles': len(cyc), 'positive_edges': pos_edges, 'descent_complete_off_minimum': complete})
out['summary'] = {'multi_cycle_totals': tot_multi, 'complete_descent_totals': tot_complete, 'ordered_pairs': tot_pairs, 'positive_carry_pairs': tot_pos}
c1 = [x for x in out['cases'] if x['c'] == 1]
out['summary']['c1_cycle_totals'] = [(x['A'], x['K'], x['cycles']) for x in c1]
json.dump(out, (OUTPUT / 'descent_graph.json').open('w'), indent=1)
print(json.dumps(out['summary']))
