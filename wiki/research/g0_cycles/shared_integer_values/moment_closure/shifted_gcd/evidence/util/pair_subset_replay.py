"""Replay complete cycle-pair covers without importing their producer."""
from fractions import Fraction as F
from pathlib import Path
from util.support import require
import json
HERE = Path(__file__).resolve().parents[1] / 'assets'

def v2(n):
    require(n, 'exact obligation: n')
    return (abs(n) & -abs(n)).bit_length() - 1

def replay(A, C, w):
    for e in w:
        require(e % 3 == 1 and A % 2 ** e == 0 and ((3 * C + 5) % 2 ** e == 0), 'exact obligation: e % 3 == 1 and A % 2 ** e == 0 and ((3 * C + 5) % 2 ** e == 0)')
        A, C = (3 * A // 2 ** e, (3 * C + 5) // 2 ** e)
        require(A % 2 == 0 and C % 2 == 1, 'exact obligation: A % 2 == 0 and C % 2 == 1')
    return (A, C)

def terminal(s):
    l, a = s
    return l > 0 and (21 * a == 5 * (8 ** l - 1) or (a == 0 and pow(3, 3 * l, 8) != 1))

def ceil(x):
    return -(-x.numerator // x.denominator)
rows = json.loads((HERE / 'pair_level_five_subset.json').read_text())
nodes = {tuple(r['state']) for r in rows}
graph = {s: set() for s in nodes}
edges = []
leaves_count = 0
terminal_count = 0
for rec in rows:
    l, a = rec['state']
    s = (l, a)
    r = rec['certificate']
    require((r['delta'], r['d'], r['l'], r['a']) == (3, 5, l, a), "exact obligation: (r['delta'], r['d'], r['l'], r['a']) == (3, 5, l, a)")
    require(not r['capped'] and (not any((r[k] for k in ('survivors', 'unresolved', 'returns', 'mergers')))), "exact obligation: not r['capped'] and (not any((r[k] for k in ('survivors', 'unresolved', 'returns', 'mergers'))))")
    leaves = r['leaves']
    leaves_count += len(leaves)
    require(sum((F(1, 2 ** x['bits']) for x in leaves)) == 1, "exact obligation: sum((F(1, 2 ** x['bits']) for x in leaves)) == 1")
    for j, x in enumerate(leaves):
        rr = x['residue']
        bb = x['bits']
        require(0 <= rr < 2 ** bb, 'exact obligation: 0 <= rr < 2 ** bb')
        for y in leaves[:j]:
            require((rr - y['residue']) % 2 ** min(bb, y['bits']) != 0, "exact obligation: (rr - y['residue']) % 2 ** min(bb, y['bits']) != 0")
        starts = [(14 * 2 ** bb, 14 * rr - 5), (14 * 8 ** l * 2 ** bb, 14 * (8 ** l * rr - a) - 5)]
        if x['kind'] == 'reject':
            A, C = replay(*starts[x['path']], x['word'])
            e = v2(3 * C + 5)
            require(e == x['valuation'] and e < v2(A) and (e % 3 != 1), "exact obligation: e == x['valuation'] and e < v2(A) and (e % 3 != 1)")
            continue
        require(x['kind'] == 'transition', "exact obligation: x['kind'] == 'transition'")
        trs = [e for e in r['transitions'] if (e['residue'], e['bits']) == (rr, bb)]
        require(len(trs) == 1, 'exact obligation: len(trs) == 1')
        tr = trs[0]
        t = tuple(tr['target'])
        ll, aa = t
        require(tr['step'] > 0 and all((len(w) == tr['step'] for w in tr['word'])), "exact obligation: tr['step'] > 0 and all((len(w) == tr['step'] for w in tr['word']))")
        (A, C), (AA, CC) = sorted((replay(*st, w) for st, w in zip(starts, tr['word'])))
        require(AA == 8 ** ll * A and CC + 5 == 8 ** ll * (C + 5) - 14 * aa, 'exact obligation: AA == 8 ** ll * A and CC + 5 == 8 ** ll * (C + 5) - 14 * aa')
        f = F(A, 14 * 2 ** bb)
        c = F(C + 5, 14) - f * rr
        require((f, c) == (F(tr['slope']), F(tr['const'])), "exact obligation: (f, c) == (F(tr['slope']), F(tr['const']))")
        if terminal(t):
            terminal_count += 1
        else:
            require(t in nodes, 'exact obligation: t in nodes')
            graph[s].add(t)
            edges.append((s, t, f, c, rr, bb))

def reach(s, t):
    seen = set()
    todo = [s]
    while todo:
        u = todo.pop()
        if u == t:
            return True
        if u not in seen:
            seen.add(u)
            todo.extend(graph.get(u, set()) - seen)
    return False
cyclic = []
for s, t, A, C, rr, bb in edges:
    if not reach(t, s):
        continue
    l, a = s
    ll, aa = t
    if s == t and a == 0 and (A == F(3, 2)) and (C == 0):
        require({z for z in nodes if reach(s, z) and reach(z, s)} == {s}, 'exact obligation: {z for z in nodes if reach(s, z) and reach(z, s)} == {s}')
        cyclic.append(dict(source=s, target=t, rank='v2(U)'))
        continue
    us = max(1, (a + 8 ** l) // 8 ** l)
    ut = max(1, (aa + 8 ** ll) // 8 ** ll)
    require(8 ** l * us - a >= us and 8 ** ll * ut - aa >= ut, 'exact obligation: 8 ** l * us - a >= us and 8 ** ll * ut - aa >= ut')
    u = max(us, ceil((F(ut) - C) / A))
    u += (rr - u) % 2 ** bb
    require(0 < 8 ** ll * A < 8 ** l, 'exact obligation: 0 < 8 ** ll * A < 8 ** l')
    require(8 ** ll * (A * u + C) - aa < 8 ** l * u - a, 'exact obligation: 8 ** ll * (A * u + C) - aa < 8 ** l * u - a')
    cyclic.append(dict(source=s, target=t, rank='maximum of the two U values'))
summary = dict(states=len(nodes), leaves=leaves_count, terminal_leaves=terminal_count, recurrent_edges=len(cyclic), cyclic=cyclic, excluded_level5=sorted((a for l, a in nodes if l == 5 and 7802 <= a <= 11702)))
print(json.dumps(summary, indent=2))
require((len(nodes), leaves_count, terminal_count, len(cyclic)) == (59, 2118, 9, 12), 'exact obligation: (len(nodes), leaves_count, terminal_count, len(cyclic)) == (59, 2118, 9, 12)')
require(summary['excluded_level5'] == [7946, 7951, 8028, 8128, 8202, 8207, 8380, 8424, 8634, 8688, 8762, 8791, 8842, 8847, 8855, 8999, 9167, 9594, 9639, 9679, 9856, 9916, 10108, 10250, 10255, 10408, 10583, 10762, 10767, 11130, 11322, 11356], "exact obligation: summary['excluded_level5'] == [7946, 7951, 8028, 8128, 8202, 8207, 8380, 8424, 8634, 8688, 8762, 8791, 8842, 8847, 8855, 8999, 9167, 9594, 9639, 9679, 9856, 9916, 10108, 10250, 10255, 10408, 10583, 10762, 10767, 11130, 11322, 11356]")
