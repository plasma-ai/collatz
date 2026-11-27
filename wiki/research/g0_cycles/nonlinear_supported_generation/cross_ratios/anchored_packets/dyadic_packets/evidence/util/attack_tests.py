"""Exact exploratory first tests; no ordinary countercycle is presumed."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict
import json
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)

def words(l, A):
    for cuts in combinations(range(1, A), l - 1):
        ends = (0,) + cuts + (A,)
        yield tuple((ends[i + 1] - ends[i] for i in range(l)))

def carry(w, q=3):
    c = a = 0
    for b in w:
        c = q * c + 2 ** a
        a += b
    return c

def rotations(w):
    return [w[i:] + w[:i] for i in range(len(w))]

def states(w, q=3):
    d = 2 ** sum(w) - q ** len(w)
    return [F(carry(v, q), d) for v in rotations(w)]

def tile_table(j, maxlen=5, maxsum=16):
    Q = 2 ** j
    offsets = range(1 - Q, Q, 2)
    table = defaultdict(list)
    total = 0
    for l in range(1, maxlen + 1):
        for A in range(l, maxsum + 1):
            cs = {carry(w): w for w in words(l, A)}
            for c, w in cs.items():
                for s, t in product(offsets, repeat=2):
                    rhs = c + 2 ** A * t - 3 ** l * s
                    if rhs % Q == 0 and rhs // Q in cs:
                        v = cs[rhs // Q]
                        table[w].append((s, t, v))
                        total += 1
    return (table, total)

def cyclic_edges(w, j, table):
    """Retain both exact 2-adic boundary guards and strict maximum descent."""
    xs = states(w)
    M = max(xs)
    Q = 2 ** j
    n = len(w)
    if min(xs) <= 0:
        return []
    offsets = []
    for x in xs:
        residue = x.numerator * pow(x.denominator, -1, 2 * Q) % (2 * Q)
        opts = [c for c in range(1 - Q, Q, 2) if (residue + c) % (2 * Q) == Q]
        if not len(opts) == 1:
            raise ValueError('diagnostic obligation failed')
        offsets.append(opts[0])
    edges = []
    for i in range(n):
        for k in range(1, 6):
            u = tuple((w[(i + r) % n] for r in range(k)))
            end = (i + k) % n
            for s, t, v in table.get(u, []):
                if s != offsets[i] or t != offsets[end]:
                    continue
                z = (xs[i] + s) / Q
                zs = [z]
                for b in v:
                    z = (3 * z + 1) / 2 ** b
                    zs.append(z)
                if not z == (xs[end] + t) / Q:
                    raise ValueError('diagnostic obligation failed')
                if min(zs) > 1 and max(zs) < M:
                    edges.append((i, end, k, s, t, v))
    return edges

def cycles_in_edges(n, edges):
    adj = defaultdict(list)
    for e in edges:
        adj[e[0]].append(e)
    found = []
    for root in range(n):

        def walk(v, seen, path):
            for e in adj[v]:
                end = e[1]
                if end == root:
                    winding = sum((a[2] for a in path + [e])) // n
                    found.append((winding, path + [e]))
                elif end > root and end not in seen:
                    walk(end, seen | {end}, path + [e])
        walk(root, {root}, [])
    return found

def n1():
    out = []
    for j in range(1, 4):
        table, total = tile_table(j)
        row = {'j': j, 'tiles': total, 'source_words': len(table), 'panels': []}
        for l, A in [(3, 5), (5, 8), (7, 12), (7, 13), (8, 13)]:
            tested = hit = multi_only = 0
            examples = []
            for w in words(l, A):
                if w != min(rotations(w)):
                    continue
                tested += 1
                cycles = cycles_in_edges(l, cyclic_edges(w, j, table))
                if cycles:
                    hit += 1
                    ws = [c[0] for c in cycles]
                    if min(ws) > 1:
                        multi_only += 1
                    if len(examples) < 2:
                        examples.append({'w': w, 'windings': sorted(set(ws)), 'cycle': cycles[0]})
            row['panels'].append({'l': l, 'A': A, 'necklaces': tested, 'covered': hit, 'multi_only': multi_only, 'examples': examples})
        out.append(row)
        print('N1', json.dumps(row), flush=True)
    return out

def n2():
    out = []
    for q, l, A in [(5, 3, 7), (3, 5, 8), (3, 7, 12), (3, 8, 13), (3, 10, 16)]:
        cv = {carry(w, q): w for w in words(l, A)}
        tested = hit = desc = 0
        hits = []
        for w in words(l, A):
            if w != min(rotations(w)):
                continue
            tested += 1
            cs = [carry(v, q) for v in rotations(w)]
            old = set(cs)
            got = []
            for i, k in combinations(range(l), 2):
                for sign, j in product((-1, 1), range(1, 4)):
                    num = cs[i] + sign * cs[k]
                    if num <= 0 or num % 2 ** j:
                        continue
                    c = num // 2 ** j
                    if c in cv and c not in old:
                        target = cv[c]
                        small = max((carry(v, q) for v in rotations(target))) < max(cs)
                        got.append((i, k, sign, j, target, small))
            if got:
                hit += 1
                desc += any((g[-1] for g in got))
                if len(hits) < 4:
                    hits.append({'w': w, 'D': 2 ** A - q ** l, 'C': carry(w, q), 'matches': got[:3]})
        row = {'q': q, 'l': l, 'A': A, 'necklaces': tested, 'hit': hit, 'desc': desc, 'examples': hits}
        print('N2', json.dumps(row), flush=True)
        out.append(row)
    return out

def c_extrema(l, A):
    return (3 ** l - 2 ** l, (1 + 2 ** (A - l + 1)) * 3 ** (l - 1) - 2 ** A)

def n3():
    out = []
    for j in (1, 2, 3):
        Q = 2 ** j
        best = F(0)
        cert = None
        count = 0
        for A in range(1, 40):
            for B in range(1, 41 - A):
                for l in range(1, A + 1):
                    cm, cM = c_extrema(l, A)
                    for h in range(1, B + 1):
                        E = 2 ** A * 3 ** h - 2 ** B * 3 ** l
                        if E == 0:
                            continue
                        count += 1
                        vm, vM = c_extrema(h, B)
                        fmax = max(abs(2 ** B * cm - Q * 2 ** A * vM), abs(2 ** B * cM - Q * 2 ** A * vm)) + (Q - 1) * (2 ** (A + B) + 2 ** A * 3 ** h)
                        bound = F(fmax, abs(E))
                        if bound > best:
                            best = bound
                            cert = {'l': l, 'A': A, 'h': h, 'B': B, 'E': E}
        row = {'j': j, 'clock_pairs': count, 'max_abs_F_over_E': str(best), 'less_than_integer': best.numerator // best.denominator + 1, 'certificate': cert}
        print('N3', json.dumps(row), flush=True)
        out.append(row)
    return out
if __name__ == '__main__':
    import sys
    modes = sys.argv[1:] or ['n1', 'n2', 'n3']
    for mode in modes:
        result = globals()[mode]()
        (OUT / (mode + '_attack.json')).write_text(json.dumps(result, indent=2) + '\n')
