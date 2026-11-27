"""Stabilization augmentation used to glue literal prefix and native complexes."""
from io_paths import ASSETS, OUT, require
import json
from pathlib import Path
from arithmetic import stab, solveL
from binary_prefix import cubes, differential
rows = []
for name, Q, m, Hcap, K in [('terminal', (4,), 3, 1, 1), ('19/5', (8, 2, 2), 3, 49, 5), ('5/7', (8, 2), 3, 11, 7), ('plus5_13', (32, 2, 2), 5, 83, 1), ('plus5_17', (8, 2, 8), 5, 43, 1)]:
    r = len(Q)
    allcells = []
    ends = []
    for k in range(K + 2):
        source = tuple((q - 1 + k for q in Q))
        f, u = stab(source, Q, m)
        ends.append((f, u))
        if k <= K:
            require(max(u) <= Hcap, 'max(u) <= Hcap')
            cs, ff, uu = cubes(source, Q, m)
            require((ff, uu) == (f, u), '(ff, uu) == (f, u)')
            allcells.append(cs)
        else:
            require(max(u) > Hcap, 'max(u) > Hcap')
    count = 0
    for k, cs in enumerate(allcells):
        f, u = ends[k]
        g, v = stab(tuple((c + 1 for c in f)), Q, m)
        require((g, tuple((a + b for a, b in zip(u, v)))) == ends[k + 1], '(g, tuple((a + b for a, b in zip(u, v)))) == ends[k + 1]')
        if k < K:
            require(cs.issubset(allcells[k + 1]), 'cs.issubset(allcells[k + 1])')
        for cell in cs:
            if len(cell[1]) == 1:
                require(sum(differential(cell).values()) == 0, 'sum(differential(cell).values()) == 0')
            count += 1
    row = dict(name=name, H=Hcap, last_input=K, prefix_cells=count, prefix_dimensions=[len(x) for x in allcells], unit_augmentation_checks=K + 1)
    rows.append(row)
    print(json.dumps(row))
Q = (10, 2, 2, 2, 2, 4, 4, 2, 4)
x = tuple((int(z) for z in solveL(Q, 3, (1,) * len(Q))))
require(max(x) == 161, 'max(x) == 161')
for k in range(3):
    f, u = stab(tuple((q - 1 + k for q in Q)), Q, 3)
    require(f == tuple((q - 1 for q in Q)) and u == tuple((k * z for z in x)), 'f == tuple((q - 1 for q in Q)) and u == tuple((k * z for z in x))')
print('threshold10 stabilization augmentation and cutoff H=161: inputs 0,1 retained, input 2 exits')
(OUT / 'prefix_glue.json').write_text(json.dumps(rows, indent=2))
