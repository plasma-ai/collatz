"""Exact maximum average binary exponent over all toll-one cycles in a bank box.

Edges m -> n with 2^K n = q^D m + s, D in [h,Dmax], K = v2(q^D m+s) >= h,
banks natural units <= M. Every cycle (any period) inside the box is covered;
Howard policy iteration gives the maximum cycle mean of K, replayed exactly.
"""

from fractions import Fraction
from math import gcd


def v2(n):
    return (n & -n).bit_length() - 1


def build(q, s, h, Dmax, M):
    verts = [m for m in range(1, M + 1) if m % 2 and gcd(m, q) == 1]
    idx = {m: i for i, m in enumerate(verts)}
    adj = [[] for _ in verts]
    pw = [q**D for D in range(Dmax + 1)]
    for i, m in enumerate(verts):
        for D in range(h, Dmax + 1):
            y = pw[D] * m + s
            if y <= 0:
                continue
            K = v2(y)
            if K < h:
                continue
            n = y >> K
            if n <= M:
                adj[i].append((idx[n], K, D))
    return verts, adj


def prune(adj):
    V = len(adj)
    alive = [True] * V
    radj = [[] for _ in range(V)]
    outdeg = [len(a) for a in adj]
    for v in range(V):
        for u, K, D in adj[v]:
            radj[u].append(v)
    stack = [v for v in range(V) if outdeg[v] == 0]
    while stack:
        v = stack.pop()
        if not alive[v]:
            continue
        alive[v] = False
        for p in radj[v]:
            if alive[p]:
                outdeg[p] -= 1
                if outdeg[p] == 0:
                    stack.append(p)
    return alive


def howard(adj, alive):
    V = len(adj)
    nodes = [v for v in range(V) if alive[v]]
    A = {v: [e for e in adj[v] if alive[e[0]]] for v in nodes}
    pol = {v: max(A[v], key=lambda e: e[1]) for v in nodes}
    for it in range(1000):
        # evaluate policy
        eta, x = {}, {}
        state = {}
        for v0 in nodes:
            if v0 in eta:
                continue
            path = []
            v = v0
            while v not in eta and state.get(v) != v0:
                state[v] = v0
                path.append(v)
                v = pol[v][0]
            if v not in eta:  # new cycle found at v
                cyc = [v]
                u = pol[v][0]
                while u != v:
                    cyc.append(u)
                    u = pol[u][0]
                mu = Fraction(sum(pol[c][1] for c in cyc), len(cyc))
                eta[v] = mu
                x[v] = Fraction(0)
                # walk the cycle backwards to set x
                for c in reversed(cyc[1:]):
                    eta[c] = mu
                    x[c] = pol[c][1] - mu + x[pol[c][0]]
            for u in reversed(path):
                if u in eta:
                    continue
                t = pol[u][0]
                eta[u] = eta[t]
                x[u] = pol[u][1] - eta[t] + x[t]
        changed = False
        for v in nodes:
            best = pol[v]
            be = eta[best[0]]
            for e in A[v]:
                if eta[e[0]] > be:
                    best, be = e, eta[e[0]]
            if be > eta[v]:
                pol[v] = best
                changed = True
        if changed:
            continue
        for v in nodes:
            best = pol[v]
            bv = best[1] - eta[v] + x[best[0]]
            for e in A[v]:
                if eta[e[0]] == eta[v]:
                    val = e[1] - eta[v] + x[e[0]]
                    if val > bv:
                        best, bv = e, val
            if bv > x[v]:
                pol[v] = best
                changed = True
        if not changed:
            break
    else:
        raise RuntimeError("Policy iteration did not converge within 1000 iterations")
    return eta, pol, x
