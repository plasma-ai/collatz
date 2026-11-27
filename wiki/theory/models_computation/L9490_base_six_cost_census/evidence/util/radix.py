"""Complete finite carry product for additive base-b shortcut costs.

Canonical LSB words use a separate END symbol, never a charged high zero.
Every retained complete pair is one actual shortcut edge. Fixed-table
potentials prove every input, and rational Farkas vectors refute the table.
"""
from collections import Counter, defaultdict, deque
from pathlib import Path
import argparse
import json
import sys
from .support import module, require
solve = module('linear').solve

def digits(n, base):
    out = []
    while n:
        out.append(n % base)
        n //= base
    return out

def coefficients(dt, n, base):
    q, result = (0, Counter())
    for b in digits(n, base):
        result[base * q + b] += 1
        q = dt[q][b]
    result[base * len(dt) + q] += 1
    return result

def product(dt, base=6, multiplier=3, offset=1, units=False):
    require(base % 2 == 0, 'Failed obligation: base % 2 == 0')
    if units:
        require(base % 3 == 0 and (multiplier, offset) == (3, 1), 'Failed obligation: base % 3 == 0 and (multiplier, offset) == (3, 1)')
    start = (0, 0, 0, 0, False, False, False, False, 0)
    states, ids = ([start], {start: 0})
    edges, terminals = ([], [])
    end = base
    for i, state in enumerate(states):
        qs, qt, carry, branch, es, et, ls, lt, small = state
        src = [end] if es else list(range(base)) + ([end] if ls else [])
        tgt = [end] if et else list(range(base)) + ([end] if lt else [])
        for b in src:
            if not branch and units and (b % 3 == 0):
                continue
            for d in tgt:
                a = branch or (multiplier if b % 2 else 1)
                c = carry if branch else offset if b % 2 else 0
                ib, od = (0 if b == end else b, 0 if d == end else d)
                diff = a * ib + c - 2 * od
                if diff % base:
                    continue
                nc = diff // base
                terms = []
                nqs, nqt = (qs, qt)
                if b != end:
                    terms.append((base * qs + b, 1))
                    nqs = dt[qs][b]
                elif not es:
                    terms.append((base * len(dt) + qs, 1))
                if d != end:
                    terms.append((base * qt + d, -1))
                    nqt = dt[qt][d]
                elif not et:
                    terms.append((base * len(dt) + qt, -1))
                if not branch:
                    ns = min(b, 2)
                else:
                    ns = 2 if b != end and b else small
                if b == end and d == end:
                    if nc == 0 and ns == 2:
                        terminals.append((i, terms, int(a != 1)))
                    continue
                nxt = (nqs, nqt, nc, a, b == end, d == end, b != end and b != 0, d != end and d != 0, ns)
                if nxt not in ids:
                    ids[nxt] = len(states)
                    states.append(nxt)
                edges.append((i, ids[nxt], terms, b, d))
    back = defaultdict(set)
    for i, j, *_ in edges:
        back[j].add(i)
    good = {i for i, *_ in terminals}
    todo = deque(good)
    while todo:
        for p in back[todo.popleft()]:
            if p not in good:
                good.add(p)
                todo.append(p)
    edges = [e for e in edges if e[0] in good and e[1] in good]
    return (states, edges, terminals, good)

def problem(k, base, edges, terminals, good):
    K = (base + 1) * k
    pidx = {q: K + i for i, q in enumerate(sorted(good))}
    rows, rhs = ([{i: -1} for i in range(K)], [0] * K)

    def add(terms, b):
        row = Counter()
        for j, v in terms:
            row[j] += v
        rows.append({j: v for j, v in row.items() if v})
        rhs.append(b)
    add([(pidx[0], 1)], 0)
    add([(pidx[0], -1)], 0)
    for i, j, terms, *_ in edges:
        add([(pidx[j], 1), (pidx[i], -1)] + [(q, -v) for q, v in terms], 0)
    for i, terms, strict in terminals:
        add([(pidx[i], -1)] + [(q, -v) for q, v in terms], -strict)
    return (rows, rhs, K + len(good))

def calibrate(dt, base, multiplier, offset, units, edges, terminals):
    transitions = {(i, b, d): (j, terms) for i, j, terms, b, d in edges}
    endings = {i: (terms, strict) for i, terms, strict in terminals}
    count = 0
    for n in range(2, 4096):
        if units and n % 3 == 0:
            continue
        m = (multiplier * n + offset) // 2 if n & 1 else n // 2
        x, y = (digits(n, base), digits(m, base))
        width = max(len(x), len(y))
        x += [base] * (width - len(x))
        y += [base] * (width - len(y))
        q, actual = (0, Counter())
        for b, d in zip(x, y):
            q, terms = transitions[q, b, d]
            for j, v in terms:
                actual[j] += v
        terms, strict = endings[q]
        for j, v in terms:
            actual[j] += v
        direct = coefficients(dt, n, base)
        direct.subtract(coefficients(dt, m, base))
        require({j: v for j, v in actual.items() if v} == {j: v for j, v in direct.items() if v}, 'Failed obligation: {j: v for j, v in actual.items() if v} == {j: v for j, v in direct.items() if v}')
        require(strict == int(n % 2 == 1), 'Failed obligation: strict == int(n % 2 == 1)')
        count += 1
    return count

def structure(kind, base, depth):
    if kind == 'context':
        size = base ** depth
        return [[(q * base + b) % size for b in range(base)] for q in range(size)]
    if kind == 'low':
        return [[b + 1 for b in range(base)]] + [[q] * base for q in range(1, base + 1)]
    if kind == 'mod':
        modulus = depth
        states = [(0, 1)]
        ids = {states[0]: 0}
        dt = []
        for r, p in states:
            row = []
            for b in range(base):
                nxt = ((r + p * b) % modulus, base * p % modulus)
                if nxt not in ids:
                    ids[nxt] = len(states)
                    states.append(nxt)
                row.append(ids[nxt])
            dt.append(row)
        return dt
    raise ValueError(kind)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', type=int, default=6)
    parser.add_argument('--multiplier', type=int, default=3)
    parser.add_argument('--offset', type=int, default=1)
    parser.add_argument('--kind', choices=['context', 'low', 'mod'], default='context')
    parser.add_argument('--depth', type=int, default=0)
    parser.add_argument('--units', action='store_true')
    parser.add_argument('--timeout', type=int, default=30)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    dt = structure(args.kind, args.base, args.depth)
    states, edges, terminals, good = product(dt, args.base, args.multiplier, args.offset, args.units)
    checked = calibrate(dt, args.base, args.multiplier, args.offset, args.units, edges, terminals)
    rows, rhs, nvars = problem(len(dt), args.base, edges, terminals, good)
    out = dict(base=args.base, multiplier=args.multiplier, offset=args.offset, kind=args.kind, depth=args.depth, units=args.units, table=dt, states=len(states), productive=len(good), edges=len(edges), terminals=len(terminals), calibrated=checked)
    print(json.dumps({k: v for k, v in out.items() if k != 'table'}), flush=True)
    result = solve(rows, rhs, nvars, args.timeout)
    out['result'] = result
    Path(args.out).write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(dict(verdict=result['verdict'], support=len(result.get('farkas', {})), reason=result.get('reason'))), flush=True)
if __name__ == '__main__':
    main()
