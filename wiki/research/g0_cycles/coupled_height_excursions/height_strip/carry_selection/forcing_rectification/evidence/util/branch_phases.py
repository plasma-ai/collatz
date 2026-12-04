"""Valuation-preserving whole-phase branch-root repair, from source data only.

States are (phase, positive odd core). Dyadic scaling is quotiented exactly.
Every candidate is solved cyclically; edges round its physical odd cores,
not a coordinate at an unrelated power-of-two scale.
"""
from collections import deque
from fractions import Fraction as F

from util.branch_shooting import OWNER, profile, probe, envelope, require, shooting


def odd_part(n):
    require(n > 0 and isinstance(n, int), 'positive ordinary probe')
    return n // (n & -n)


def odd_neighbors(x):
    k = (x.numerator - x.denominator) // (2*x.denominator)
    lo = 2*k+1
    return sorted({lo, lo if x == lo else lo+2})


def phase_graph(p, d, limit=20000, include_orbit=False):
    t = p['t']; alpha = p['alpha'][:t]; caps = envelope(p, d)
    initial = set()
    for j in range(t):
        w = p['word'][j:]+p['word'][:j]
        pp = profile(w, d)
        for z in [d*pp['P'][0], d*pp['Q'][0]]:
            require(z.denominator == 1, 'both actual source modes ordinary')
            initial.add((j, odd_part(int(z))))
        for mode in ['bisection', 'secant']:
            trial = shooting(pp, d, mode)
            initial.update((j, odd_part(z[2])) for z in trial['trajectory'])
    queue = deque(sorted(initial)); seen = {}; edges = {}; accepted = {}
    parents = {s: None for s in initial}
    while queue and len(seen) < limit:
        phase, z = queue.popleft(); state = (phase, z)
        if state in seen:
            continue
        aa = alpha[phase:]+alpha[:phase]
        cc = caps[phase:]+caps[:phase]
        r = probe(aa, d, z, cc); seen[state] = r
        dest = set()
        if include_orbit:
            next_core = odd_part(3*z+d)
            j = (phase+1) % t
            if next_core <= caps[j] or (j, next_core) in initial:
                dest.add((j, next_core))
        if r['legal']:
            # The exact source seam is still checked, in this actual phase.
            pp = profile(p['word'][phase:]+p['word'][:phase], d)
            R = list(map(F, r['R']))
            E = [R[i % t]-d*pp['P'][i] for i in range(t+1)]
            require(E[-1]-E[0] == d*pp['U'][0], 'unchanged actual source seam')
            charge = sum(pp['c'][i]*d*((1 << r['q'][i])-(1 << pp['ell'][i]))
                         for i in range(t))-(1 << pp['a'])*d*pp['U'][0]
            require(p['D']*E[0] == charge, 'full source charge')
            if r['ordinary']:
                require(charge != 0, 'nonzero source charge at accepted target')
                v = r['v'][-phase:]+r['v'][:-phase] if phase else r['v']
                accepted.setdefault(tuple(v), state)
            for k in range(t):
                j = (phase+k) % t
                y = R[k]/(1 << r['q'][k])
                for n in odd_neighbors(y):
                    if n >= 1 and (n << r['q'][k]) <= caps[j]:
                        dest.add((j, n))
        edges[state] = sorted(dest)
        for v in sorted(dest):
            if v not in parents:
                parents[v] = state
                queue.append(v)
    paths = []
    for v, state in accepted.items():
        chain = []; cursor = state
        while cursor is not None:
            chain.append(cursor); cursor = parents[cursor]
        paths.append(dict(v=v, chain=chain[::-1], target=seen[state]))
    return dict(complete=not queue, nodes=len(seen), initial=sorted(initial),
                accepted=paths, legal=sum(s['legal'] for s in seen.values()),
                edges=[dict(state=s, dest=v) for s,v in edges.items()])
