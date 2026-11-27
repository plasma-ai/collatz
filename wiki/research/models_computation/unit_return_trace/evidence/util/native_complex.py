"""Finite native-fiber path complex, exact lattice phases, and height truncation.

Each native state t determines the edge F(Phi(t)) -> Phi(m-1-t).
Its boundary is [upper] - T^w [lower]. Literal unit addition on vertices
is [c] -> T^u(c+1) [stab(c+1)]. The unique path between images is its
chain lift. All arithmetic and polynomial coefficients are exact.
"""
from io_paths import ASSETS, OUT, require
import itertools
import json
from collections import defaultdict, Counter
from math import prod, gcd
from pathlib import Path
from arithmetic import stab, solveL, applyL, thr
from fractions import Fraction

def plus(a, b):
    return tuple((x + y for x, y in zip(a, b)))

def minus(a, b):
    return tuple((x - y for x, y in zip(a, b)))

def construct(name, Q, m):
    r = len(Q)
    production = (m,) * r if isinstance(m, int) else tuple(m)
    native_threshold = tuple((production[i - 1] for i in range(r)))

    def applyL(Q, m, v):
        return tuple((Q[i] * v[i] - production[i - 1] * v[i - 1] for i in range(r)))

    def stab(c, Q, m):
        c = list(c)
        u = [0] * r
        while True:
            changed = False
            for i in range(r):
                n = c[i] // Q[i]
                if n:
                    changed = True
                    c[i] -= n * Q[i]
                    c[(i + 1) % r] += n * production[i]
                    u[i] += n
            if not changed:
                return (tuple(c), tuple(u))

    def solveL(Q, m, c):
        slope = Fraction(1)
        offset = Fraction(0)
        for i in range(r):
            slope = production[i - 1] * slope / Q[i]
            offset = (production[i - 1] * offset + c[i]) / Q[i]
        v = offset / (1 - slope)
        out = []
        for i in range(r):
            v = (production[i - 1] * v + c[i]) / Q[i]
            out.append(v)
        return tuple(out)
    zero = (0,) * r
    one = (1,) * r
    b = tuple((q - 1 for q in Q))
    D = prod(Q) - prod(production)
    require(D > 0 and gcd(prod(production), D) == 1, 'D > 0 and gcd(prod(production), D) == 1')
    weights = [1]
    for i in range(r - 1):
        weights.append(weights[-1] * Q[i] * pow(production[i], -1, D) % D if D > 1 else 0)

    def cls(c):
        return sum((a * v for a, v in zip(weights, c))) % D
    S = tuple(itertools.product(*(range(q) for q in Q)))
    native = tuple(itertools.product(*(range(n) for n in native_threshold)))
    phi = {t: stab(t, Q, m) for t in native}
    edges = {}
    incoming = {}
    for t in native:
        c, h = phi[t]
        tc = tuple((n - 1 - z for n, z in zip(native_threshold, t)))
        v, hc = phi[tc]
        u = minus(b, c)
        w = plus(one, plus(h, hc))
        require(minus(u, v) == applyL(Q, m, w), 'minus(u, v) == applyL(Q, m, w)')
        require(cls(u) == cls(v), 'cls(u) == cls(v)')
        require(u not in edges and v not in incoming, 'u not in edges and v not in incoming')
        edges[u] = (v, w, t)
        incoming[v] = u
    fibers = defaultdict(list)
    for c in S:
        fibers[cls(c)].append(c)
    require(len(fibers) == D, 'len(fibers) == D')
    position = {}
    chains = {}
    coords = {}
    for k, vs in fibers.items():
        tops = [c for c in vs if c not in incoming]
        require(len(tops) == 1, 'len(tops) == 1')
        chain = [tops[0]]
        while chain[-1] in edges:
            chain.append(edges[chain[-1]][0])
        require(set(chain) == set(vs), 'set(chain) == set(vs)')
        chains[k] = chain
        for i, c in enumerate(chain):
            position[c] = i
        coord = zero
        for c in reversed(chain):
            if c in edges:
                coord = plus(coord, edges[c][1])
            coords[c] = coord
    T0 = {c: stab(plus(c, one), Q, m) for c in S}
    T1 = {}
    commutes = 0
    diagonals0 = Counter()
    diagonals1 = Counter()
    for c, (v, u) in T0.items():
        require(cls(v) == (cls(c) + cls(one)) % D, 'cls(v) == (cls(c) + cls(one)) % D')
        require(plus(c, one) == plus(v, applyL(Q, m, u)), 'plus(c, one) == plus(v, applyL(Q, m, u))')
        if c == v:
            diagonals0[u] += 1
    for U, (V, w, t) in edges.items():
        a, ua = T0[U]
        z, uz = T0[V]
        require(cls(a) == cls(z), 'cls(a) == cls(z)')
        require(position[a] <= position[z], 'position[a] <= position[z]')
        coeff = ua
        cur = a
        path = []
        bd = Counter()
        while cur != z:
            nxt, step, _ = edges[cur]
            path.append((cur, coeff))
            bd[cur, coeff] += 1
            bd[nxt, plus(coeff, step)] -= 1
            if cur == U:
                diagonals1[coeff] += 1
            coeff = plus(coeff, step)
            cur = nxt
        require(coeff == plus(w, uz), 'coeff == plus(w, uz)')
        rhs = Counter({(a, ua): 1})
        rhs[z, plus(w, uz)] -= 1
        require({k: v for k, v in bd.items() if v} == {k: v for k, v in rhs.items() if v}, '{k: v for k, v in bd.items() if v} == {k: v for k, v in rhs.items() if v}')
        T1[U] = path
        commutes += 1
    x = solveL(Q, m, one)
    d = 1
    for xi in x:
        d = d * xi.denominator // gcd(d, xi.denominator)
    H0 = {}
    for k, chain in chains.items():
        bottom = chain[-1]
        c, u = T0[bottom]
        H0[k] = (cls(c), plus(u, coords[c]))
    diagH = Counter()
    for k, (kp, ex) in H0.items():
        if k == kp:
            diagH[ex] += 1
    lhs = diagonals0.copy()
    lhs.subtract(diagonals1)
    require({k: v for k, v in lhs.items() if v} == dict(diagH), '{k: v for k, v in lhs.items() if v} == dict(diagH)')
    require(diagH == (Counter({tuple((int(v) for v in x)): D}) if d == 1 else Counter()), 'diagH == (Counter({tuple((int(v) for v in x)): D}) if d == 1 else Counter())')
    for k in H0:
        cur, ex = (k, zero)
        for _ in range(d):
            cur, inc = H0[cur]
            ex = plus(ex, inc)
        require(cur == k and ex == tuple((int(d * v) for v in x)), 'cur == k and ex == tuple((int(d * v) for v in x))')
    cap = 1
    cap_com = 0
    for U, (V, w, _) in edges.items():
        for v in itertools.product(range(cap + 1), repeat=r) if r <= 3 else sorted({zero, one, *(tuple((int(i == j) for i in range(r))) for j in range(r)), *(tuple((int(i != j) for i in range(r))) for j in range(r))}):
            out = Counter()
            for e, shift in T1[U]:
                ev = plus(v, shift)
                if max(ev) <= cap:
                    F, ew, _ = edges[e]
                    out[e, ev] += 1
                    end = plus(ev, ew)
                    if max(end) <= cap:
                        out[F, end] -= 1
            rhs = Counter()
            for c, h, sign in ((U, v, 1), (V, plus(v, w), -1)):
                if max(h) <= cap:
                    tc, tu = T0[c]
                    end = plus(h, tu)
                    if max(end) <= cap:
                        rhs[tc, end] += sign
            require({k: z for k, z in out.items() if z} == {k: z for k, z in rhs.items() if z}, '{k: z for k, z in out.items() if z} == {k: z for k, z in rhs.items() if z}')
            cap_com += 1
    ordinary_trace = (cap + 1) ** r * (
        sum(n for exponent, n in diagonals0.items() if not any(exponent))
        - sum(n for exponent, n in diagonals1.items() if not any(exponent))
    )
    require(ordinary_trace == 0, 'finite whole-height ordinary supertrace')
    height = max((int(d * v) for v in x))
    periodshift = tuple((int(d * v) for v in x))
    side = height + 1
    face_exit = {}
    for mask in range(1, 1 << r):
        face_exit[str(mask)] = D * prod((min(periodshift[i], side) if mask >> i & 1 else max(side - periodshift[i], 0) for i in range(r)))
    lost = D * (side ** r - prod((max(side - v, 0) for v in periodshift)))
    require(sum(face_exit.values()) == lost, 'sum(face_exit.values()) == lost')
    row = dict(name=name, Q=Q, m=m, D=D, x=list(map(str, x)), d=d, ranks=[len(S), len(edges), D], polynomial_commutations=commutes, finite_height_commutations=cap_com, C0_trace={str(k): v for k, v in diagonals0.items()}, C1_trace={str(k): v for k, v in diagonals1.items()}, H0_trace={str(k): v for k, v in diagH.items()}, ordinary_height_trace=ordinary_trace, cap_at_period_height=height, period_face_exit_total=lost, period_face_exits=face_exit)
    print(json.dumps({k: v for k, v in row.items() if k != 'period_face_exits'}), flush=True)
    return row
if __name__ == '__main__':
    fixtures = [('terminal', (4,), 3), ('19/5', (8, 2, 2), 3), ('5/7', (8, 2), 3), ('plus5_13', (32, 2, 2), 5), ('plus5_17', (8, 2, 8), 5), ('threshold10', (10, 2, 2, 2, 2, 4, 4, 2, 4), 3)]
    rows = [construct(*f) for f in fixtures]
    for name, Q in [('minus3_5', (4, 2)), ('minus3_17', (16, 2, 2, 2, 4, 2, 2))]:
        r = len(Q)
        rows.append(construct(name, (3,) * r, tuple((Q[(-j - 1) % r] for j in range(r)))))
    require([sum(row['C0_trace'].values()) for row in rows] == [1, 0, 0, 3, 3, 797, 1, 139], "[sum(row['C0_trace'].values()) for row in rows] == [1, 0, 0, 3, 3, 797, 1, 139]")
    (OUT / 'native_complex.json').write_text(json.dumps(rows, indent=2))
