"""Weighted complete carry product for the canonical odd-input cost obligation.

All guard and output digits come from the same ordinary source word.
Terminal costs attach to the final-one edge, not its merged destination.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction

from .automata import digits, run, require


def unit_guard(ud, uf):
    """Reject from the cost test the union of V and multiples of 3.

    This guard language is NOT claimed forward invariant. Its complement
    is the unit part of the invariant complement, and every odd image of
    a unit under 3n+1 is again a unit. A separate leading unit/nonunit
    coordinate pays odd entries from multiples of three.
    """
    states=[(0,0,1)]; ids={states[0]:0}; dt=[]; ac=[]
    for u,r,w in states:
        ac.append(bool(uf[u] or r==0))
        row=[]
        for b in (0,1):
            nxt=(ud[u][b],(r+w*b)%3,3-w)
            if nxt not in ids:
                ids[nxt]=len(states);states.append(nxt)
            row.append(ids[nxt])
        dt.append(row)
    return dt,ac


def product(dt, ud, uf, expanding_only=False):
    # source h state, target h state, carry, output started,
    # source invariant state, target invariant state, expanding odd branch
    start = (dt[0][1], 0, 2, 0, ud[0][1], 0, -1)
    states = [start]
    ids = {start: 0}
    pred = {0: None}
    edges = []
    terminals = []
    k = len(dt)
    for state in states:
        i = ids[state]
        qs, qt, c, started, us, ut, ex = state
        for b in (0, 1):
            v = 3*b+c
            ob, nc = v & 1, v >> 1
            nqs, nus = dt[qs][b], ud[us][b]
            nut = ud[ut][ob]
            nstarted = int(started or ob)
            nqt = dt[qt][ob] if nstarted else qt
            terms = [(2*qs+b, 1)]
            if nstarted:
                terms.append((2*qt+ob, -1))
            nex = b if ex == -1 else ex
            nxt = (nqs, nqt, nc, nstarted, nus, nut, nex)
            if nxt not in ids:
                ids[nxt] = len(states)
                pred[ids[nxt]] = i, b
                states.append(nxt)
            j = ids[nxt]
            edges.append((i, j, terms, b))
            if b == 1:
                fq, fu, fs, carry = nqt, nut, nstarted, nc
                tail = []
                while carry:
                    d = carry & 1
                    carry >>= 1
                    fu = ud[fu][d]
                    if fs or d:
                        tail.append((2*fq+d, -1))
                        fq = dt[fq][d]
                        fs = 1
                require(fs, "Positive target has no first one")
                tail += [(2*k+nqs, 1), (2*k+fq, -1)]
                if not uf[nus] and not uf[fu] and (not expanding_only or nex):
                    # Termination is an edge from the old prefix, not an
                    # unconstrained flush from j: j can also be reached by
                    # a prefix ending in zero, which is not canonical.
                    terminals.append((i, terms + tail, nex))
    back = defaultdict(set)
    for i, j, _, _ in edges:
        back[j].add(i)
    good = {j for j, _, _ in terminals}
    todo = deque(good)
    while todo:
        q = todo.popleft()
        for p in back[q]:
            if p not in good:
                good.add(p)
                todo.append(p)
    edges = [e for e in edges if e[0] in good and e[1] in good]
    return states, edges, terminals, good, pred


def qval(model, expr):
    v = model.eval(expr, model_completion=True)
    return Fraction(v.numerator_as_long(), v.denominator_as_long())


def readout(dt, weights, n):
    q = 0
    ans = Fraction(0)
    for b in digits(n):
        ans += weights[2*q+b]
        q = dt[q][b]
    return ans + weights[2*len(dt)+q]


def calibrate(dt, ud, uf, edges, terminals, expanding_only=False):
    transitions = {(i,b):(j,terms) for i,j,terms,b in edges}
    endings = {i:(terms,strict) for i,terms,strict in terminals}
    def coefficients(n):
        q = 0
        counts = Counter()
        for b in digits(n):
            counts[2*q+b] += 1
            q = dt[q][b]
        counts[2*len(dt)+q] += 1
        return counts
    samples = list(range(3,8192,2))
    n = 51978239
    for _ in range(8):
        samples.append(n)
        n = (3*n+1)//2
    checked = 0
    for n in samples:
        target = (3*n+1)//2
        odd = target // (target & -target)
        if uf[run(ud,n)] or uf[run(ud,target)]:
            continue
        if expanding_only and n%4 != 3:
            continue
        coeff = Counter({1:1})
        q = 0
        for b in digits(n)[1:-1]:
            q, terms = transitions[q,b]
            for v,c in terms:
                coeff[v] += c
        terms, strict = endings[q]
        for v,c in terms:
            coeff[v] += c
        direct = coefficients(n)
        direct.subtract(coefficients(odd))
        require({v:c for v,c in coeff.items() if c} == {v:c for v,c in direct.items() if c}, f"Coefficient mismatch at {n}")
        require(strict == int(n % 4 == 3), f"Branch mismatch at {n}")
        checked += 1
    return checked


def linear_problem(k, edges, terminals, good):
    pidx = {q:3*k+i for i,q in enumerate(sorted(good))}
    rows, rhs = [], []
    def add(terms, r):
        row = Counter()
        for v,c in terms:
            row[v] += c
        rows.append({v:c for v,c in row.items() if c})
        rhs.append(r)
    for i in range(3*k):
        add([(i,-1)],0)
    add([(pidx[0],1),(1,-1)],0)
    add([(pidx[0],-1),(1,1)],0)
    for i,j,terms,b in edges:
        add([(pidx[j],1),(pidx[i],-1)]+[(v,-c) for v,c in terms],0)
    for j,terms,strict in terminals:
        add([(pidx[j],-1)]+[(v,-c) for v,c in terms],-strict)
    return rows, rhs, 3*k+len(good)
