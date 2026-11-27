"""Anchored raw Cartier trajectories and signed execution controls."""
from io_paths import ASSETS, OUT, require
import json
from pathlib import Path
from arithmetic import solveL, applyL, rev_stab
from binary_prefix import H
rows = []
for name, Q, m in [('terminal', (4,), 3), ('19/5', (8, 2, 2), 3), ('5/7', (8, 2), 3), ('plus5_13', (32, 2, 2), 5), ('plus5_17', (8, 2, 8), 5), ('threshold10', (10, 2, 2, 2, 2, 4, 4, 2, 4), 3)]:
    s = Q
    states = []
    while s not in states:
        states.append(s)
        require(all((0 <= v <= q + m - 2 for v, q in zip(s, Q))), 'all((0 <= v <= q + m - 2 for v, q in zip(s, Q)))')
        s = H(s, Q, m)
    at = states.index(s)
    row = dict(name=name, preperiod=at, period=len(states) - at, states=states, returns=tuple((q - 1 for q in Q)) in states)
    rows.append(row)
    print(json.dumps(row))
Q = (8, 2, 2)
b = (7, 1, 1)
v = (0, 1, 1)
s = tuple((bi + z for bi, z in zip(b, applyL(Q, 3, v))))
require(s == (4, 3, 0) and H(s, Q, 3) == b, 's == (4, 3, 0) and H(s, Q, 3) == b')
require(s not in rows[1]['states'], "s not in rows[1]['states']")
print('unanchored_boundary_witness', json.dumps(dict(Q=Q, source=s, quota=v, end=b)))
for name, Q in [('minus3_5', (4, 2)), ('minus3_17', (16, 2, 2, 2, 4, 2, 2))]:
    r = len(Q)
    y = tuple((int(-v) for v in solveL(Q, 3, (1,) * r)))
    b = (2,) * r
    s = (3,) * r
    levels = []
    for n in range(max(y).bit_length() + 1):
        f, u = rev_stab(s, Q, 3)
        require(f == b and u == tuple((v // 2 ** n for v in y)), 'f == b and u == tuple((v // 2 ** n for v in y))')
        current = list(s)
        v = [0] * r
        projected = list(H(s, Q, 3))
        w = [0] * r
        events = 0
        while tuple(v) != u:
            i = next((i for i in range(r) if current[(i + 1) % r] >= 3))
            if (v[i] + 1 - s[(i + 1) % r] % 2) % 2:
                j = (i + 1) % r
                require(projected[j] >= 3, 'projected[j] >= 3')
                projected[j] -= 3
                projected[i] += Q[i]
                w[i] += 1
            current[(i + 1) % r] -= 3
            current[i] += Q[i]
            v[i] += 1
            events += 1
            require(tuple(projected) == H(tuple(current), Q, 3), 'tuple(projected) == H(tuple(current), Q, 3)')
            require(tuple(w) == tuple(((v[i] + 1 - s[(i + 1) % r] % 2) // 2 for i in range(r))), 'tuple(w) == tuple(((v[i] + 1 - s[(i + 1) % r] % 2) // 2 for i in range(r)))')
        levels.append(dict(n=n, source=s, odometer=u, events=events))
        s = H(s, Q, 3)
    row = dict(name=name, reverse_levels=levels)
    rows.append(row)
    print(json.dumps(row))
(OUT / 'binary_boundary.json').write_text(json.dumps(rows, indent=2))
