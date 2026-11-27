"""Exact pair overlap audit and real-scale, nonaligned projection test."""

from collections import Counter
import json
import math
import subprocess
import sys
from common import ROOT, ASSETS, HERE, load, need, numerators, strip, EVIDENCE
from exact import cycles, next_odd

w = load(ASSETS / 'dip_11.json')
D, cs = numerators(w)
K = len(w)
inp = HERE / 'pair.in'
inp.write_text(
    str(K) + '\n' + ''.join((f'{c // D} {c % 2**64} {c % 3**39}\n' for c in cs))
)
subprocess.run(
    [
        'c++',
        '-O3',
        '-std=c++17',
        str(EVIDENCE / 'util/pair_scan.cpp'),
        '-o',
        str(HERE / 'pairs'),
    ],
    check=True,
)
run = subprocess.run(
    [str(HERE / 'pairs'), str(inp)], capture_output=True, text=True, check=True
)
pairs = []
for line in run.stdout.splitlines():
    i, j = map(int, line.split())
    N = cs[i] - cs[j]
    need(N, 'N')
    core, vals = strip(N)
    if core < D:
        pairs.append(dict(phases=[i, j], valuations=vals, core_over_D=core / D))
print('pairs', len(pairs), pairs[:6], flush=True)
projections = []
for p in range(10, 19):
    q = 3**p
    inv = pow(D, -1, q)
    ys = [c * inv % q for c in cs]
    ys = [y if y % 2 else y + q for y in ys]
    vertices = set(ys)
    aligned = sum((next_odd(y)[0] == ys[(i + 1) % K] for i, y in enumerate(ys)))
    edges = sum((next_odd(y)[0] in vertices for y in vertices))
    found = cycles(ys)
    targets = [c for c in found if c != [1] and len(c) < K]
    projections.append(
        dict(
            p=p,
            q=q,
            vertices=len(vertices),
            aligned_edges=aligned,
            literal_edges=edges,
            cycles=found,
            lower_rank=targets,
        )
    )
    print(json.dumps(projections[-1]), flush=True)
rows = []
for mult, force, xs in [
    (3, -1, [5, 7]),
    (3, -1, [17, 25, 37, 55, 41, 61, 91]),
    (5, 1, [13, 33, 83]),
    (5, 1, [17, 43, 27]),
]:
    p = 1
    while mult**p <= max(xs):
        p += 1
    q = mult**p
    ys = [x % q if x % q % 2 else x % q + q for x in xs]
    found = cycles(ys, mult, force)
    need(found == [xs], 'found == [xs]')
    rows.append(dict(multiplier=mult, forcing=force, p=p, cycles=found))
result = dict(
    pair_candidates=len(run.stdout.splitlines()),
    pairs=pairs,
    projections=projections,
    projection_controls=rows,
)
(HERE / 'repairs.json').write_text(json.dumps(result, indent=2))
