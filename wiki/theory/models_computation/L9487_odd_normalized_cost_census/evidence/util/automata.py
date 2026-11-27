"""Exact finite automata for the two explicitly defined resolved controls."""

import json
from collections import deque
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digits(n):
    require(isinstance(n, int) and n > 0, 'Expected a positive ordinary integer')
    return [int(b) for b in bin(n)[2:][::-1]]


def run(dt, n):
    q = 0
    for bit in digits(n):
        q = dt[q][bit]
    return q


def oddpart(n):
    require(n > 0, 'Odd part needs a positive input')
    return n // (n & -n)


def minimize(dt, finals):
    """Refine reachable states, retaining a deterministic initial-state label."""
    reachable, todo = {0}, [0]
    while todo:
        for q in dt[todo.pop()]:
            if q not in reachable:
                reachable.add(q)
                todo.append(q)
    reachable = sorted(reachable)
    classes = {q: int(finals[q]) for q in reachable}
    while True:
        ids = {}
        new = {}
        for q in reachable:
            sig = (classes[q], classes[dt[q][0]], classes[dt[q][1]])
            new[q] = ids.setdefault(sig, len(ids))
        if len(ids) == len(set(classes.values())):
            classes = new
            break
        classes = new
    count = len(ids)
    table, acc = [None] * count, [False] * count
    for q in reachable:
        table[classes[q]] = [classes[r] for r in dt[q]]
        acc[classes[q]] = bool(finals[q])
    order = [classes[0]] + [q for q in range(count) if q != classes[0]]
    relabel = {q: i for i, q in enumerate(order)}
    return [[relabel[r] for r in table[q]] for q in order], [acc[q] for q in order]


def union(left, right):
    da, fa = left
    db, fb = right
    states, ids, table, finals = [(0, 0)], {(0, 0): 0}, [], []
    for p, q in states:
        finals.append(fa[p] or fb[q])
        row = []
        for bit in (0, 1):
            nxt = da[p][bit], db[q][bit]
            if nxt not in ids:
                ids[nxt] = len(states)
                states.append(nxt)
            row.append(ids[nxt])
        table.append(row)
    return minimize(table, finals)


def exact_closure(dt, acc):
    """Complete halted shortcut product; return a violating source, if any.

    A branch starts after consuming the low source bit. Kind zero denotes
    even division; positive kind is odd carry plus one. A source terminates
    only on a subsequent one, so one itself is excluded and every n > 1
    occurs. Flushing the carry completes the same target integer.
    """
    starts = [(dt[0][0], 0, 0), (dt[0][1], 0, 3)]
    paths = {starts[0]: [0], starts[1]: [1]}
    todo = deque(starts)
    while todo:
        p, q, kind = todo.popleft()
        path = paths[p, q, kind]
        for bit in (0, 1):
            pp = dt[p][bit]
            if kind == 0:
                qq, kk = dt[q][bit], 0
            else:
                value = 3 * bit + kind - 1
                qq, kk = dt[q][value & 1], (value >> 1) + 1
            if bit:
                end = qq
                carry = max(0, kk - 1)
                while carry:
                    end = dt[end][carry & 1]
                    carry >>= 1
                if acc[pp] and not acc[end]:
                    return sum(d << i for i, d in enumerate(path + [1])), len(paths)
            nxt = pp, qq, kk
            if nxt not in paths:
                paths[nxt] = path + [bit]
                todo.append(nxt)
    return None, len(paths)


def determinize(nfa, final):
    states, ids, table, acc = [frozenset([0])], {frozenset([0]): 0}, [], []
    for subset in states:
        acc.append(bool(set(subset) & final))
        row = []
        for bit in (0, 1):
            nxt = frozenset(t for q in subset for t in nfa[q][bit])
            if nxt not in ids:
                ids[nxt] = len(states)
                states.append(nxt)
            row.append(ids[nxt])
        table.append(row)
    return table, acc


def family_language():
    """0*1(01)*(epsilon|1|101|0001), built independently of the retained DFA."""
    nfa = [[{0}, {1}], [{2}, set()], [set(), {1}]]
    finals = {1}
    for suffix in ('1', '101', '0001'):
        q = 1
        for letter in suffix:
            nxt = len(nfa)
            nfa.append([set(), set()])
            nfa[q][int(letter)].add(nxt)
            q = nxt
        finals.add(q)
    return determinize(nfa, finals)


def hull_language(core):
    nfa, finals = [[{0}, set()]], set()
    for n in core:
        q = 0
        for bit in digits(n):
            if not nfa[q][bit]:
                nfa[q][bit].add(len(nfa))
                nfa.append([set(), set()])
            q = next(iter(nfa[q][bit]))
        finals.add(q)
    return determinize(nfa, finals)


def canonical_equal(left, right):
    """Equality on every nonempty binary word whose last digit is one."""
    da, fa = left
    db, fb = right
    todo, seen = deque([(0, 0)]), {(0, 0)}
    while todo:
        p, q = todo.popleft()
        for bit in (0, 1):
            nxt = da[p][bit], db[q][bit]
            if bit and fa[nxt[0]] != fb[nxt[1]]:
                return False
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return True


def controls():
    data = json.loads((ASSETS / 'control_automata.json').read_text())
    pairs = []
    for key in ('u', 'v'):
        dt, acc = data[key]['transitions'], data[key]['accepting']
        require(len(dt) == len(acc), 'DFA shape')
        require(all(len(row) == 2 and all(type(q) is int and 0 <= q < len(dt)
                                        for q in row) for row in dt), 'DFA transitions')
        require(all(type(f) is bool for f in acc), 'DFA final bits')
        require(dt[0][0] == 0, 'Doubling saturation')
        pairs.append((dt, acc))
    return pairs[0], pairs[1], data['v']['odd_core']


def union_control():
    u, v, _ = controls()
    dt, acc = union(u, v)
    bad, size = exact_closure(dt, acc)
    require(bad is None, f'Union closure fails at {bad}')
    return dt, acc, size
