"""Phase-correct CF blocks and exact finite common-residue relations."""

from __future__ import annotations

from fractions import Fraction as F

from .anchored_cuts import word
from .native import require
from .relative_tuples import arena


def log_bounds(t, count=60):
    lo = 2 * sum((t ** (2 * j + 1) / F(2 * j + 1) for j in range(count)), F(0))
    tail = 2 * t ** (2 * count + 1) / (F(2 * count + 1) * (1 - t * t))
    return (lo, lo + tail)


def partial_quotients(count=10):
    a, b = log_bounds(F(1, 2))
    c, d = log_bounds(F(1, 3))
    lo, hi = (a / d - 1, b / c - 1)
    out = []
    for _ in range(count):
        lo, hi = (1 / hi, 1 / lo)
        q = lo.numerator // lo.denominator
        require(
            q == hi.numerator // hi.denominator, 'q == hi.numerator // hi.denominator'
        )
        out.append(q)
        lo, hi = (lo - q, hi - q)
    return out


def blocks(qs):
    old, cur = ((2,), (1,))
    out = []
    for i, a in enumerate(qs):
        nxt = cur * (a - (i == 0)) + old
        old, cur = (cur, nxt)
        out.append(cur)
    return out


def compose(first, second):
    return [{z for y in first[x] for z in second[y]} for x in range(len(first))]


def cyclic_components(relation):
    rev = [set() for _ in relation]
    for x, row in enumerate(relation):
        for y in row:
            rev[y].add(x)
    seen, order = (set(), [])
    for root in range(len(relation)):
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(relation[root]))]
        while stack:
            x, it = stack[-1]
            y = next(it, None)
            if y is None:
                stack.pop()
                order.append(x)
            elif y not in seen:
                seen.add(y)
                stack.append((y, iter(relation[y])))
    seen, out = (set(), [])
    for root in reversed(order):
        if root in seen:
            continue
        comp, stack = ([], [root])
        seen.add(root)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in rev[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        if len(comp) > 1 or root in relation[root]:
            out.append(comp)
    return out


def relation_probe(diameter, qs, ws):
    states, ed = arena(3, diameter)
    old, cur = (ed[2], ed[1])
    records = []
    for i, (a, w) in enumerate(zip(qs, ws)):
        if len(w) > 53:
            break
        relation = [{j} for j in range(len(states))]
        for _ in range(a - (i == 0)):
            relation = compose(relation, cur)
        relation = compose(relation, old)
        direct = [{j} for j in range(len(states))]
        for e in w:
            direct = compose(direct, ed[e])
        require(relation == direct, 'relation == direct')
        anchored = compose(ed[2], relation)
        loops = [j for j, row in enumerate(relation) if j in row]
        cycles = cyclic_components(relation)
        records.append(
            {
                'length': len(w),
                'nonempty_start_rows': sum(bool(t) for t in relation),
                'edges': sum(map(len, relation)),
                'anchored_nonempty_start_rows': sum(bool(t) for t in anchored),
                'fixed_relative_tuples': [states[j] for j in loops],
                'nontrivial_cyclic_components': [
                    [states[j] for j in comp] for comp in cycles if len(comp) > 1
                ],
            }
        )
        old, cur = (cur, relation)
    return {'diameter': diameter, 'blocks': records}


def run():
    qs = partial_quotients()
    ws = blocks(qs)
    c = word(len(ws[-1]) + 1)
    for w in ws:
        require(w == c[1 : len(w) + 1], 'w == c[1:len(w) + 1]')
    return {
        'partial_quotients': qs,
        'verified_shifted_prefix_lengths': list(map(len, ws)),
        'small_blocks': [''.join('AB'[e - 1] for e in w) for w in ws if len(w) <= 53],
        'relative_relations': [relation_probe(d, qs, ws) for d in (48, 96)],
        'scope': 'exact phase shift and finite tuples; no asymptotic estimate',
    }
