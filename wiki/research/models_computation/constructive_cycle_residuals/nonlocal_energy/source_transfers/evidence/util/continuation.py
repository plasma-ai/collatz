"""Variable-type repair: follow every native continuation of every bad seed."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from pathlib import Path
import json
types = ((3, 5), (4, 7), (5, 8), (6, 10), (7, 12), (8, 13), (9, 15), (10, 16), (12, 20), (17, 27))
old = json.loads(output_stem.with_name('bad_seeds.json').read_text())[-1]
starts = [r['n'] for r in old['bad']]
after = {r['n']: r['end'] for r in old['bad']}
ceiling = F(old['pmax'])
require(all((block((a - k + 1,) + (1,) * (k - 1)).fixed <= ceiling for k, a in types)), 'global invariant hull')
nodes = {}
todo = list(after.values())
fixed = []
while todo:
    n = todo.pop()
    if n in nodes:
        continue
    edges = []
    for k, a in types:
        w, xs = orbit(n, k)
        if sum(w) != a:
            continue
        y = xs[-1]
        require(0 < y <= ceiling, 'graph height bound')
        edges.append(dict(k=k, a=a, to=y, word=w))
        if y == n:
            fixed.append((n, k, a, w))
        if y not in nodes:
            todo.append(y)
    nodes[n] = edges
colour = {}
depth = {}
cycles = []

def visit(n, stack):
    if colour.get(n) == 1:
        cycles.append(stack[stack.index(n):] + [n])
        return 0
    if colour.get(n) == 2:
        return depth[n]
    colour[n] = 1
    d = max((1 + visit(e['to'], stack + [n]) for e in nodes[n]), default=0)
    colour[n] = 2
    depth[n] = d
    return d
for n in nodes:
    visit(n, [])
require(not cycles and (not fixed), 'ordinary return cycle')
longest = max((1 + depth[y] for y in after.values()))
rows = []
for n, y in after.items():
    path = [n, y]
    z = y
    while nodes[z]:
        e = max(nodes[z], key=lambda e: depth[e['to']])
        z = e['to']
        path.append(z)
    rows.append(dict(start=n, initial_to=y, max_blocks=1 + depth[y], longest_path=path))
report = dict(types=types, ceiling=str(ceiling), initial_starts=starts, nodes=nodes, cycles=cycles, fixed=fixed, max_blocks=longest, paths=rows)
output_stem.with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
out = [f'bad-source continuation graph: {len(nodes)} vertices, {sum(map(len, nodes.values()))} edges; cycles {len(cycles)}; maximum total allowed block run from an initial rise {longest}', 'longest paths ' + str([r for r in rows if r['max_blocks'] == longest])]
print('\n'.join(out), flush=True)
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
