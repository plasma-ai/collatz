"""Exact original-root interval covers for native unary prefixes.
Each cylinder stores original root, current ancestor and one integer parameter.
Execution limits raise errors and cannot certify an empty cover."""

from collections import Counter
from .common import require

def cd(a, b):
    return -(-a // b)

def native_predecessors(v, Y):
    out = []
    if 2 * v < Y:
        out.append(2 * v)
    if v % 3 == 2:
        out.append((2 * v - 1) // 3)
    return out

def restrict(state, residue, low, high):
    r, M, e, V, lo, hi = state
    lo = max(lo, low)
    hi = min(hi, high)
    if lo > hi:
        return None
    if V % 3 == 0:
        return (r, M, e, V, lo, hi) if e % 3 == residue else None
    s = (residue - e) * pow(V, -1, 3) % 3
    lo, hi = (cd(lo - s, 3), (hi - s) // 3)
    return (r + M * s, 3 * M, e + V * s, 3 * V, lo, hi) if lo <= hi else None

def run(q, audit=False):
    Y = 1 << q
    lo = cd(cd(2 * Y - 1, 3) - 1, 2)
    hi = (Y - 2) // 2
    states = [(1, 2, 1, 2, lo, hi)]
    rows = []
    final_live = None
    for length in range(8 * q + 1):
        count = sum((hi - lo + 1 for _, _, _, _, lo, hi in states))
        rows.append(dict(length=length, cylinders=len(states), roots=count))
        if not states:
            break
        final_live = (length, states)
        nxt = []
        for st in states:
            r, M, e, V, lo, hi = st
            cut = (Y - 1 - 2 * e) // (2 * V)
            for residue in (0, 1):
                z = restrict(st, residue, lo, cut)
                if z:
                    rr, MM, ee, VV, ll, hh = z
                    nxt.append((rr, MM, 2 * ee, 2 * VV, ll, hh))
            z = restrict(st, 2, cd(Y - 2 * e, 2 * V), hi)
            if z:
                rr, MM, ee, VV, ll, hh = z
                require((2 * ee - 1) % 3 == 0 and VV % 3 == 0, 'certificate obligation')
                nxt.append((rr, MM, (2 * ee - 1) // 3, 2 * VV // 3, ll, hh))
        states = nxt
        require(len(states) <= 100000, 'certificate obligation')
    require(not states, ('not excluded within the tested range', q))
    length, live = final_live
    r, M, e, V, lo, hi = live[0]
    root = r + M * lo
    x = root
    path = [x]
    for _ in range(length):
        preds = native_predecessors(x, Y)
        require(len(preds) == 1, 'certificate obligation')
        x = preds[0]
        path.append(x)
    require(len(native_predecessors(x, Y)) != 1, 'certificate obligation')
    require(root % 2 and (3 * root + 1) // 2 >= Y, 'certificate obligation')
    if audit:
        hist = Counter()
        for root0 in range(cd(2 * Y - 1, 3), Y):
            if root0 % 2 == 0:
                continue
            d, v = (0, root0)
            while True:
                ps = native_predecessors(v, Y)
                if len(ps) != 1:
                    break
                v = ps[0]
                d += 1
            hist[d] += 1
        for row in rows:
            require(row['roots'] == sum((v for d, v in hist.items() if d >= row['length'])), 'certificate obligation')
    out = dict(q=q, Y=Y, empty_at=rows[-1]['length'], max_cylinders=max((row['cylinders'] for row in rows)), rows=rows, last_nonempty_cylinders=live, witness=dict(root=root, exit=(3 * root + 1) // 2, ancestor_path=path, terminal_predecessors=native_predecessors(x, Y)), brute_force_audit=audit)
    return out
