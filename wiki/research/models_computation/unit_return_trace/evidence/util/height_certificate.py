"""Pure-integer replay of the height-potential obstruction."""
from io_paths import ASSETS, OUT, require
import json
from fractions import Fraction
from math import lcm
from pathlib import Path
from arithmetic import solveL
P = ASSETS / 'height_weights.json'
certificate = json.loads(P.read_text())

def odd(n):
    while n % 2 == 0:
        n //= 2
    return n

def feature(n):
    n = odd(n)
    positions = [i for i in range(n.bit_length()) if n & 1 << i]
    f = []
    for word in range(1, 16):
        f.append(sum((n << 3 >> i & 15 == word for i in range(n.bit_length() + 3))))
    return f + [positions[-1], sum(positions), sum((i * i for i in positions)), sum((abs(i - j) for i in positions for j in positions)) // 2]
extras = {r['n']: Fraction(r['extra']) for r in certificate['extra_weights']}
require(len(extras)==12 and all(3<=n<=4095 and n%2 and w>0 for n,w in extras.items()), 'domain and positivity of extra weights')
scale = lcm(*(v.denominator for v in extras.values()))
sum_vector = [0] * 19
basis = {}
p = 1000003
rank_witness = []
for n in range(3, 4096, 2):
    w = scale + int(scale * extras.get(n, 0))
    require(w > 0, 'w > 0')
    row = [b - a for a, b in zip(feature(n), feature(3 * n + 1))]
    sum_vector = [s + w * v for s, v in zip(sum_vector, row)]
    rr = [v % p for v in row]
    for k, br in sorted(basis.items()):
        if rr[k]:
            factor = rr[k]
            rr = [(a - factor * b) % p for a, b in zip(rr, br)]
    pivot = next((i for i, v in enumerate(rr) if v), None)
    if pivot is not None:
        inverse = pow(rr[pivot], -1, p)
        basis[pivot] = [v * inverse % p for v in rr]
        rank_witness.append(n)
require(sum_vector == [0] * 19 and len(basis) == 12, 'sum_vector == [0] * 19 and len(basis) == 12')
controls = []
for name, Q, m, sign in [('terminal', (4,), 3, 1), ('rational19', (8, 2, 2), 3, 1), ('rational5', (8, 2), 3, 1), ('plus5_13', (32, 2, 2), 5, 1), ('plus5_17', (8, 2, 8), 5, 1), ('threshold10', (10, 2, 2, 2, 2, 4, 4, 2, 4), 3, 1), ('minus3_5', (4, 2), 3, -1), ('minus3_17', (16, 2, 2, 2, 4, 2, 2), 3, -1)]:
    x = solveL(Q, m, (sign,) * len(Q))
    d = lcm(*(v.denominator for v in x))
    v = [int(d * z) for z in x]
    total = [0] * 19
    for n in v:
        delta = [b - a for a, b in zip(feature(n), feature(m * n + sign * d))]
        total = [a + b for a, b in zip(total, delta)]
    if name != 'threshold10':
        require(total == [0] * 19, 'total == [0] * 19')
    else:
        require(total == [b - a for a, b in zip(feature(31), feature(155))], 'total == [b - a for a, b in zip(feature(31), feature(155))]')
        require(any(total), 'any(total)')
    controls.append(dict(name=name, original_input=d, balance=total))
out = dict(scale=scale, positive_rows=2047, rank=12, rank_prime=p, rank_witness=rank_witness, controls=controls)
(OUT / 'height_certificate.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
