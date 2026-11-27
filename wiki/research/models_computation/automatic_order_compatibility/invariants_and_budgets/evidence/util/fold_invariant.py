"""Construct a saturated regular orbit hull, then merge states with exact guards.

The hull consists of all powers of two times the finitely many odd values
in one resolved orbit. State merging is retained only if whole-input
forward invariance and exclusion of the original are preserved.
"""
import json
import sys
import time
from pathlib import Path
from invariant import digits, exact_check, run
from levels import minimize

def small(dt, acc, initial=0):
    k, nd, nf, nq = minimize(len(dt), dt, {q for q, a in enumerate(acc) if a}, initial)
    order = [nq] + [q for q in range(k) if q != nq]
    ids = {q: i for i, q in enumerate(order)}
    return ([[ids[t] for t in nd[q]] for q in order], [q in nf for q in order])

def seed(source):
    n = (3 * source + 1) // 2 if source % 2 else source // 2
    odds, seen = (set(), set())
    while n not in seen:
        seen.add(n)
        if n % 2:
            odds.add(n)
        if n == 1:
            break
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    if not n == 1:
        raise ValueError('Exact evidence obligation failed')
    if not source not in {m * 2 ** j for m in odds for j in range(source.bit_length() + 1)}:
        raise ValueError('Exact evidence obligation failed')
    dt, acc = ([[0, None]], [False])
    for m in sorted(odds):
        q = 0
        for bit in digits(m):
            if dt[q][bit] is None:
                dt[q][bit] = len(dt)
                dt.append([None, None])
                acc.append(False)
            q = dt[q][bit]
        acc[q] = True
    sink = len(dt)
    dt.append([sink, sink])
    acc.append(False)
    dt = [[sink if t is None else t for t in row] for row in dt]
    return (small(dt, acc), sorted(odds))

def merge(dt, acc, a, b):
    parent = list(range(len(dt)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    pending = [(a, b)]
    while pending:
        x, y = map(find, pending.pop())
        if x == y:
            continue
        parent[y] = x
        for d in range(2):
            pending.append((dt[x][d], dt[y][d]))
    roots = sorted({find(x) for x in range(len(dt))})
    ids = {q: i for i, q in enumerate(roots)}
    nd = [[ids[find(dt[q][d])] for d in range(2)] for q in roots]
    nf = [any((acc[x] and find(x) == q for x in range(len(dt)))) for q in roots]
    return small(nd, nf, ids[find(0)])
if __name__ == '__main__':
    source = int(sys.argv[1])
    seconds = float(sys.argv[2])
    output = Path(sys.argv[3])
    (dt, acc), odds = seed(source)
    if not exact_check(dt, acc, 3, 1)[0] is None:
        raise ValueError('Exact evidence obligation failed')
    initial = len(dt)
    seed_table, seed_accepting = (dt, acc)
    deadline = time.monotonic() + seconds
    accepted, attempts, complete = ([], 0, True)
    while True:
        changed = False
        for a in range(len(dt)):
            for b in range(a + 1, len(dt)):
                if time.monotonic() > deadline:
                    complete = False
                    break
                attempts += 1
                nd, nf = merge(dt, acc, a, b)
                if nf[run(nd, source)]:
                    continue
                if exact_check(nd, nf, 3, 1)[0] is not None:
                    continue
                if not len(nd) < len(dt):
                    raise ValueError('Exact evidence obligation failed')
                dt, acc = (nd, nf)
                accepted.append(dict(pair=[a, b], states=len(dt)))
                changed = True
                break
            if changed or not complete:
                break
        if not changed:
            break
    target = (3 * source + 1) // 2 if source % 2 else source // 2
    if not (acc[run(dt, target)] and (not acc[run(dt, source)])):
        raise ValueError('Exact evidence obligation failed')
    if not exact_check(dt, acc, 3, 1)[0] is None:
        raise ValueError('Exact evidence obligation failed')
    result = dict(source=source, target=target, a=3, b=1, initial_states=initial, states=len(dt), odd_orbit_values=odds, seed_transitions=seed_table, seed_accepting=seed_accepting, transitions=dt, accepting=acc, merges=accepted, attempts=attempts, local_merge_search_completed=complete)
    output.write_text(json.dumps(result, indent=2))
    print(json.dumps({key: val for key, val in result.items() if key not in ('odd_orbit_values', 'seed_transitions', 'seed_accepting', 'transitions', 'accepting', 'merges')}), flush=True)
