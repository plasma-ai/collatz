"""Complete finite graph for declared mixed-clock boxes."""
from itertools import product
from collections import deque
from math import gcd
from .words import info

def build(A, E, M, L, emin=0, core=1):
    states = [(a, e, h) for a in range(A + 1) for e in range(emin, E + 1) for h in range(-M * core * 3 ** max(e, 0), M * core * 3 ** max(e, 0) + 1)]
    index = {s: i for i, s in enumerate(states)}
    out = {c: [set() for _ in states] for c in 'AB'}
    Hs = [(''.join(w), info(''.join(w))) for l in range(L + 1) for w in product('01', repeat=l)]
    for a in range(A + 1):
        for e in range(emin, E + 1):
            low, high = (-M * core * 3 ** max(e, 0), M * core * 3 ** max(e, 0))
            de = 3 ** max(-e, 0)
            for H, (l, j, ch) in Hs:
                ap, ep = (a + l - 3, e + j - 2)
                if not (0 <= ap <= A and emin <= ep <= E):
                    continue
                dp = 3 ** max(-ep, 0)
                np = core * 3 ** max(ep, 0)
                for letter, c in [('A', 5), ('B', 7)]:
                    aa = 3 ** j * dp
                    cc = 2 ** a * de * dp * ch - de * np * c
                    den = 8 * de
                    g = gcd(aa, den)
                    if cc % g:
                        continue
                    mod = den // g
                    residue = -cc // g * pow(aa // g, -1, mod) % mod
                    for h in range(low + (residue - low) % mod, high + 1, mod):
                        hp = (aa * h + cc) // den
                        if abs(hp) <= M * np:
                            out[letter][index[a, e, h]].add(index[ap, ep, hp])
    allout = [out['A'][i] | out['B'][i] for i in range(len(states))]
    incoming = [[] for _ in states]
    degree = [len(s) for s in allout]
    for i, ss in enumerate(allout):
        for j in ss:
            incoming[j].append(i)
    todo = deque((i for i, d in enumerate(degree) if d == 0))
    dead = set(todo)
    while todo:
        i = todo.popleft()
        for j in incoming[i]:
            degree[j] -= 1
            if degree[j] == 0:
                dead.add(j)
                todo.append(j)
    live = set(range(len(states))) - dead
    out = {c: {i: tuple(out[c][i] - dead) for i in live} for c in 'AB'}
    initial = frozenset((i for i in live if states[i][1] >= 0 and core * 3 ** states[i][1] < 2 ** states[i][0]))
    return (states, index, out, initial)

def step(out, S, c):
    return frozenset((j for i in S for j in out[c].get(i, ())))
