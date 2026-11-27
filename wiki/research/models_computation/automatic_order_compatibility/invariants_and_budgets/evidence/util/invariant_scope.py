"""Exact containment of a synthesized invariant in bounded odd-step levels."""
import json
import sys
from collections import deque
from pathlib import Path
from levels import build_level_dfa, minimize

def counterexample(table, final, level):
    _, ld, lf, lq = level
    todo = deque([(0, lq)])
    paths = {(0, lq): []}
    while todo:
        a, b = todo.popleft()
        for bit in (0, 1):
            aa, bb = (table[a][bit], ld[b][bit])
            word = paths[a, b] + [bit]
            if bit and final[aa] and (bb not in lf):
                return sum((d << i for i, d in enumerate(word)))
            if (aa, bb) not in paths:
                paths[aa, bb] = word
                todo.append((aa, bb))
    return None
if __name__ == '__main__':
    path = Path(sys.argv[1])
    model = json.loads(path.read_text())
    level = minimize(3, [(0, 1), (2, 2), (2, 2)], {1}, 0)
    rows = []
    for r in range(8):
        if r:
            level = build_level_dfa(level, model['a'], model['b'])
        bad = counterexample(model['transitions'], model['accepting'], level)
        rows.append(dict(r=r, level_states=level[0], counterexample=bad))
        if bad is None:
            break
    output = dict(source=path.name, bounds=rows)
    print(json.dumps(output), flush=True)
    Path(sys.argv[2]).write_text(json.dumps(output, indent=2))
