"""Variable-prefix repair, including exact-zero SCCs and literal extraction."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from itertools import product
from pathlib import Path
import json
prefixes = [block((1, 2)), block((2, 1))]
tails = [block((1, 1, 2, 1, 1, 3, 3)), block((4, 1, 2, 1, 1, 1, 2))]
tails.sort(key=lambda w: w.b)
tp = prefixes[0].T
qp = prefixes[0].Q
u = pow(qp, -1, tp)
if u > tp // 2:
    u -= tp
v = (1 - u * qp) // tp
states = list(product(range(2), repeat=2))
blocks = [cat(prefixes[i], tails[j]) for i, j in states]
T, Q, D = (blocks[0].T, blocks[0].Q, blocks[0].D)
require(D > 0, 'contraction')
A = {}
for i, (pi, si) in enumerate(states):
    for j, (pj, sj) in enumerate(states):
        a = tails[si].b + v * tails[si].Q * prefixes[pi].b + u * tails[si].T * prefixes[pj].b
        A[i, j] = a
span = max(A.values()) - min(A.values())
require(span < 2 * (T + Q), 'all-edge common interval')
lo = F(max(A.values()) - (T + Q), D)
hi = F(min(A.values()) + (T + Q), D)
byvalue = {}
for (i, j), a in A.items():
    byvalue.setdefault(F(a, D), []).append((i, j))
zero_cycles = []
for c, edges in byvalue.items():
    adj = {i: [j for x, j in edges if x == i] for i in range(len(states))}

    def go(start, path):
        for j in adj[path[-1]]:
            if j == start:
                zero_cycles.append(dict(c=str(c), cycle=path[:], edges=edges))
            elif j not in path and j > start:
                go(start, path + [j])
    for start in range(len(states)):
        go(start, [start])
require(zero_cycles, 'zero fibre not empty')
require(any((len(r['cycle']) > 1 for r in zero_cycles)), 'mixed zero collision retained')
nu = (u + v) % 2
for r in zero_cycles:
    c = F(r['c'])
    require(c.denominator != 1 or (c.numerator - nu) % 2 != 0, 'ordinary zero cycle')

def source(labels):
    full = block(sum((blocks[j].word for j in labels), ()))
    nums = [full.b]
    for e in full.word:
        raw = 3 * nums[-1] + full.D
        require(raw % 2 ** e == 0, 'original recurrence')
        nums.append(raw // 2 ** e)
    require(nums[0] == nums[-1], 'source closure')
    return (full, nums[:-1])

def vector(labels, nums, s):
    L = len(nums)
    k = blocks[0].k
    m = len(labels)
    a = s * k
    b = (s + 1) % m * k
    d = {}
    for i, c in ((b + prefixes[0].k, u), (a + prefixes[0].k, -u), (b, v), (a, -v)):
        d[i % L] = d.get(i % L, 0) + c
    return {i: c for i, c in d.items() if c}
checked = zero_words = band_words = 0
witnesses = []
maxmass = 0
zero_cs = set()
for m in range(1, 7):
    for labels in product(range(4), repeat=m):
        full, nums = source(labels)
        cs = [u * nums[s * blocks[0].k + prefixes[0].k] + v * nums[s * blocks[0].k] for s in range(m)]
        values = [cs[(s + 1) % m] - cs[s] for s in range(m)]
        if any(values):
            eligible = [s for s, N in enumerate(values) if 0 < abs(N) < 2 * full.D]
            require(eligible, 'energy literal small edge')
            vec = vector(labels, nums, eligible[0])
            N = sum((c * nums[i] for i, c in vec.items()))
            require(N == values[eligible[0]], 'variable-prefix literal identity')
            band_words += 1
        else:
            c = F(cs[0], full.D)
            zero_cs.add(c)
            require(c in byvalue, 'zero fixed point in complete graph')
            require(c.denominator != 1 or (c.numerator - nu) % 2, 'zero nonintegrality proved by graph')
            r = 2 * ((c - nu + 1) // 2) + nu
            vec = {prefixes[0].k: u, 0: v}
            j = full.word.index(1)
            jn = (j + 1) % full.k
            vec[j] = vec.get(j, 0) + 3 * r
            vec[jn] = vec.get(jn, 0) - 2 * r
            vec = {i: c0 for i, c0 in vec.items() if c0}
            N = sum((c0 * nums[i] for i, c0 in vec.items()))
            require(F(N, full.D) == c - r, 'zero fibre literal correction')
            zero_words += 1
            if m <= 2:
                witnesses.append(dict(labels=labels, c=str(c), r=int(r), vector=vec, N=str(N), D=str(full.D)))
        require(sum(vec.values()) % 2 == 0, 'literal even coefficient sum')
        require(0 < abs(N) < 2 * full.D, 'original strict numerator band')
        maxmass = max(maxmass, sum((abs(c0) for c0 in vec.values())))
        checked += 1
report = dict(prefixes=[P.word for P in prefixes], tails=[V.word for V in tails], states=states, bezout=(u, v), full_type=(blocks[0].k, blocks[0].a), interval=(str(lo), str(hi)), span=span, threshold=2 * (T + Q), zero_cycles=zero_cycles, checked=checked, band_words=band_words, zero_words=zero_words, zero_values=list(map(str, sorted(zero_cs))), max_literal_mass=maxmass, witnesses=witnesses)
output_stem.with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
lines = [f'variable-prefix alphabet: type {(blocks[0].k, blocks[0].a)}; Bezout {(u, v)}; interval {(lo, hi)}', f'exact zero graph simple cycles: {zero_cycles}', f'literal sources {checked}: nonzero-edge cases {band_words}, all-zero cases {zero_words}; max mass {maxmass}', f'zero values {sorted(zero_cs)}', f'zero witnesses {witnesses}']
print('\n'.join(lines), flush=True)
output_stem.with_suffix('.out.txt').write_text('\n'.join(lines) + '\n')
