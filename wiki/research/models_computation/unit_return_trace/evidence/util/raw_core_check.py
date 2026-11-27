"""Independent rational-coordinate check of the exhaustive raw-map graphs."""
from io_paths import ASSETS, OUT, require
import json
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from arithmetic import solveL
from binary_prefix import H
p = OUT / 'raw_core.jsonl'
results = []
for line in p.read_text().splitlines():
    row = json.loads(line)
    Q, m = (tuple(row['Q']), row['m'])
    D = prod(Q) - m ** len(Q)
    b = tuple((q - 1 for q in Q))
    periodic = {tuple(s) for s in row['periodic']}
    require(b in periodic and (m - 1,) * len(Q) in periodic, 'b in periodic and (m - 1,) * len(Q) in periodic')
    require(all((H(s, Q, m) in periodic for s in periodic)), 'all((H(s, Q, m) in periodic for s in periodic))')
    coords = {}
    for s in periodic:
        q = solveL(Q, m, tuple((c - bi for c, bi in zip(s, b))))
        require(all((-1 <= v <= 0 for v in q)), 'all((-1 <= v <= 0 for v in q))')
        coords[s] = q
    coprime = all((gcd(q, m) == 1 for q in Q))
    traces = [sum((int(n) * c for n, c in row['cycles'].items() if k % int(n) == 0)) for k in range(1, 13)]
    if coprime:
        require(len(periodic) == abs(D) + 1, 'len(periodic) == abs(D) + 1')
        require(traces == [1 + gcd(2 ** k - 1, abs(D)) for k in range(1, 13)], 'traces == [1 + gcd(2 ** k - 1, abs(D)) for k in range(1, 13)]')
        classes = {}
        for s, q in coords.items():
            key = int(q[0] * abs(D)) % abs(D)
            classes.setdefault(key, []).append(s)
            if key:
                require(all((-1 < v < 0 for v in q)), 'all((-1 < v < 0 for v in q))')
        require(set(classes) == set(range(abs(D))), 'set(classes) == set(range(abs(D)))')
        require(len(classes[0]) == 2, 'len(classes[0]) == 2')
        require(all((len(v) == 1 for k, v in classes.items() if k)), 'all((len(v) == 1 for k, v in classes.items() if k))')
    x = solveL(Q, m, (1,) * len(Q))
    s, seen, n = (Q, {}, 0)
    while s not in seen:
        seen[s] = n
        s = H(s, Q, m)
        n += 1
    expected = all((v.denominator == 1 and v > 0 for v in x))
    require((b in seen) == expected, '(b in seen) == expected')
    if expected:
        require(seen[b] == max((int(v) for v in x)).bit_length(), 'seen[b] == max((int(v) for v in x)).bit_length()')
    out = dict(name=row['name'], D=D, box_states=row['size'], core=len(periodic), cycles=row['cycles'], max_depth=max(map(int, row['depths'])), traces=traces, coprime=coprime, anchor_hits_b=b in seen, anchor_hit_time=seen.get(b))
    if not coprime:
        out['periodic'] = row['periodic']
    results.append(out)
    print(json.dumps(out))
(OUT / 'raw_core_check.json').write_text(json.dumps(results, indent=2))

require({row['name'] for row in results}=={'terminal','rational19','rational5','plus5_13','plus5_17','threshold10','minus3_5','minus3_17','noncoprime'}, 'all nine raw-map fixtures')
require(len(results)==9 and sum(row['box_states'] for row in results)==2767222, 'complete finite graph coverage')
