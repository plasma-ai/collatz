"""First test of a height-dependent integer correction on the odd-state graph.

Finite results are certificates only at the displayed heights. There is no
assertion that the construction terminates uniformly as height increases.
"""
from io_paths import ASSETS, OUT, require
import json
from collections import Counter, deque
from pathlib import Path

def successor(n, m, sign, nondyadic):
    if nondyadic and n == 103:
        return 31
    v = m * n + sign
    while v % 2 == 0:
        v //= 2
    return v
rows = []
for name, m, sign, nondyadic in [('plus3', 3, 1, False), ('plus5', 5, 1, False), ('minus3', 3, -1, False), ('threshold10', 3, 1, True)]:
    for H in (255, 1023, 4095, 16383):
        V = list(range(3, H + 1, 2))
        Vs = set(V)
        nxt = {v: successor(v, m, sign, nondyadic) for v in V}
        indeg = Counter((y for y in nxt.values() if y in Vs))
        queue = deque((v for v in V if not indeg[v]))
        order = []
        while queue:
            v = queue.popleft()
            order.append(v)
            y = nxt[v]
            if y in Vs:
                indeg[y] -= 1
                if indeg[y] == 0:
                    queue.append(y)
        cyclic = Vs - set(order)
        cycles = []
        while cyclic:
            v = min(cyclic)
            word = []
            w = v
            while True:
                word.append(w)
                cyclic.remove(w)
                w = nxt[w]
                if w == v:
                    break
            cycles.append(word)
        W = {}
        if not cycles:
            for v in reversed(order):
                W[v] = 1 + W.get(nxt[v], 0)
            require(all((W[v] > 0 and W[v] - W.get(nxt[v], 0) == 1 for v in V)), 'all((W[v] > 0 and W[v] - W.get(nxt[v], 0) == 1 for v in V))')
        else:
            require(all((sum((1 for v in c)) == len(c) > 0 for c in cycles)), 'all((sum((1 for v in c)) == len(c) > 0 for c in cycles))')
        out = dict(name=name, height=H, states=len(V), cycles=cycles, det_I_minus_F=int(not cycles), max_integer_correction=max(W.values()) if W else None, terminal_edges=sum((y == 1 for y in nxt.values())), upper_boundary_edges=sum((y > H for y in nxt.values())))
        if W:
            out['sample_correction'] = {str(v): W[v] for v in (3, 5, 19, 25, 17, 65)}
            require(W[25] - W[19] == 1, 'W[25] - W[19] == 1')
        rows.append(out)
        print(json.dumps(out), flush=True)
(OUT / 'dirichlet.json').write_text(json.dumps(rows, indent=2))

expected_cycles = {
    'plus3': [],
    'plus5': [[13,33,83],[17,43,27]],
    'minus3': [[5,7],[17,25,37,55,41,61,91]],
    'threshold10': [[31,47,71,107,161,121,91,137,103]],
}
require(len(rows)==16, 'all four maps at all four heights')
for row in rows:
    require(row['cycles']==expected_cycles[row['name']], 'exact retained cycle controls')
    if row['name']=='plus3':
        j=(255,1023,4095,16383).index(row['height'])
        require(row['max_integer_correction']==(17,33,61,68)[j], 'maximum finite correction')
        require(row['upper_boundary_edges']==(22,86,342,1366)[j], 'upper boundary kept explicit')
        require(row['terminal_edges']==(3,4,5,6)[j], 'terminal exits counted separately')
