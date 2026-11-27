"""Replay cylinder leaves independently from physical numerator rows."""
from fractions import Fraction as F
from pathlib import Path
from util.support import require
import json, sys
HERE = Path(__file__).resolve().parents[1] / 'assets'

def val2(n):
    require(n, 'exact obligation: n')
    return (abs(n) & -abs(n)).bit_length() - 1

def replay(A, C, word, d):
    for e in word:
        require(e % 3 == 1, 'exact obligation: e % 3 == 1')
        require(A % 2 ** e == 0 and (3 * C + d) % 2 ** e == 0, 'exact obligation: A % 2 ** e == 0 and (3 * C + d) % 2 ** e == 0')
        A, C = (3 * A // 2 ** e, (3 * C + d) // 2 ** e)
        require(A % 2 == 0 and C % 2 == 1, 'exact obligation: A % 2 == 0 and C % 2 == 1')
    return (A, C)

def verify():
    level4 = True
    file = 'pair_levels_three_four.json'
    rows = json.loads((HERE / file).read_text())
    nodes = {tuple(r['state']) for r in rows}
    graph = {s: set() for s in nodes}
    edges = []
    counts = {}
    for rec in rows:
        l, a = rec['state']
        s = (l, a)
        r = rec['certificate']
        d = 5
        M = 7
        B = 8
        require(r['leaf_mass'] == '1' and (not r['capped']), "exact obligation: r['leaf_mass'] == '1' and (not r['capped'])")
        require(not any((r[k] for k in ('returns', 'survivors', 'unresolved', 'mergers'))), "exact obligation: not any((r[k] for k in ('returns', 'survivors', 'unresolved', 'mergers')))")
        leaves = r['leaves']
        require(sum((F(1, 2 ** x['bits']) for x in leaves)) == 1, "exact obligation: sum((F(1, 2 ** x['bits']) for x in leaves)) == 1")
        for j, x in enumerate(leaves):
            require(0 <= x['residue'] < 2 ** x['bits'], "exact obligation: 0 <= x['residue'] < 2 ** x['bits']")
            for y in leaves[:j]:
                require((x['residue'] - y['residue']) % 2 ** min(x['bits'], y['bits']) != 0, "exact obligation: (x['residue'] - y['residue']) % 2 ** min(x['bits'], y['bits']) != 0")
            rr = x['residue']
            bb = x['bits']
            starts = [(2 * M * 2 ** bb, 2 * M * rr - d), (2 * M * B ** l * 2 ** bb, 2 * M * (B ** l * rr - a) - d)]
            if x['kind'] == 'reject':
                A, C = replay(*starts[x['path']], x['word'], d)
                v = val2(3 * C + d)
                require(v == x['valuation'] and v < val2(A) and (v % 3 != 1), "exact obligation: v == x['valuation'] and v < val2(A) and (v % 3 != 1)")
            else:
                require(x['kind'] == 'transition', "exact obligation: x['kind'] == 'transition'")
                tr = [t for t in r['transitions'] if t['residue'] == rr and t['bits'] == bb]
                require(len(tr) == 1, 'exact obligation: len(tr) == 1')
                tr = tr[0]
                tar = tuple(tr['target'])
                require(tar in nodes, 'exact obligation: tar in nodes')
                require(tr['step'] > 0 and all((len(w) == tr['step'] for w in tr['word'])), "exact obligation: tr['step'] > 0 and all((len(w) == tr['step'] for w in tr['word']))")
                im = [replay(*st, w, d) for st, w in zip(starts, tr['word'])]
                im.sort()
                (A, C), (AA, CC) = im
                ll, aa = tar
                require(AA == B ** ll * A and CC + d == B ** ll * (C + d) - 2 * M * aa, 'exact obligation: AA == B ** ll * A and CC + d == B ** ll * (C + d) - 2 * M * aa')
                f = F(A, 2 * M * 2 ** bb)
                c = F(C + d, 2 * M) - f * rr
                require((f, c) == (F(tr['slope']), F(tr['const'])), "exact obligation: (f, c) == (F(tr['slope']), F(tr['const']))")
                graph[s].add(tar)
                edges.append((s, tar, f, c))
        counts[str(s)] = dict(nodes=r['nodes'], leaves=len(leaves), transitions=len(r['transitions']), max_bits=max((x['bits'] for x in leaves)))

    def reachable(s, t):
        seen = set()
        todo = [s]
        while todo:
            x = todo.pop()
            if x == t:
                return True
            if x not in seen:
                seen.add(x)
                todo.extend(graph[x] - seen)
        return False
    cyclic = []
    for s, t, A, C in edges:
        if reachable(t, s):
            if level4 and s == (1, 0):
                require(t == s and A == F(3, 2) and (C == 0) and (graph[s] == {s}), 'exact obligation: t == s and A == F(3, 2) and (C == 0) and (graph[s] == {s})')
            else:
                wt = 2 if level4 and t == (4, 1575) else 1
                ws = 2 if level4 and s == (4, 1575) else 1
                require(0 < A * wt < ws and (A + C) * wt < ws, 'exact obligation: 0 < A * wt < ws and (A + C) * wt < ws')
            cyclic.append((s, t, str(A), str(C)))
    require(cyclic, 'exact obligation: cyclic')
    require(len(nodes) == 24 and sum((len(r['certificate']['leaves']) for r in rows)) == 597 and (len(edges) == 30), "exact obligation: len(nodes) == 24 and sum((len(r['certificate']['leaves']) for r in rows)) == 597 and (len(edges) == 30)")
    rejected = []
    open_offsets = []
    for a in range(122, 183):
        require(F(5, 21) * (512 - 1) < a < F(5, 14) * (512 - 1), 'exact obligation: F(5, 21) * (512 - 1) < a < F(5, 14) * (512 - 1)')
        A, C = (14 * 512, -14 * a - 5)
        w = []
        while True:
            v = val2(3 * C + 5)
            if v >= val2(A):
                open_offsets.append(a)
                break
            if v % 3 != 1:
                rejected.append(a)
                break
            A, C = (3 * A // 2 ** v, (3 * C + 5) // 2 ** v)
            w.append(v)
    require(open_offsets == [124, 128, 138, 143, 151, 160, 168], 'exact obligation: open_offsets == [124, 128, 138, 143, 151, 160, 168]')
    require({(3, a) for a in open_offsets} <= nodes, 'exact obligation: {(3, a) for a in open_offsets} <= nodes')
    level4_rejected = None
    if level4:
        open4 = []
        for a in range(976, 1463):
            A, C = (14 * 4096, -14 * a - 5)
            while val2(3 * C + 5) < val2(A):
                v = val2(3 * C + 5)
                if v % 3 != 1:
                    break
                A, C = (3 * A // 2 ** v, (3 * C + 5) // 2 ** v)
            else:
                open4.append(a)
        require(open4 == [1050, 1116, 1239, 1256, 1276, 1367, 1372, 1402, 1440, 1447], 'exact obligation: open4 == [1050, 1116, 1239, 1256, 1276, 1367, 1372, 1402, 1440, 1447]')
        require({(4, a) for a in open4} <= nodes, 'exact obligation: {(4, a) for a in open4} <= nodes')
        level4_rejected = 487 - len(open4)
    print(json.dumps(dict(states=len(nodes), edges=len(edges), cyclic_edges=cyclic, counts=counts, level3_total=61, shadow_rejects=len(rejected), level4_shadow_rejects=level4_rejected), indent=2))
