"""Exact replay of the proper affine fixture and its all-ones obstruction."""
from fractions import Fraction
from pathlib import Path
import sys
import json
HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
m = json.loads((HERE.parent / 'assets' / 'affine_fixture.json').read_text())
d = m['dimension']
A = [[[Fraction(x) for x in row] for row in mat] for mat in m['matrices']]
c = [[Fraction(x) for x in v] for v in m['translations']]
s = [Fraction(x) for x in m['initial']]

def require(p, label):
    if not p:
        raise AssertionError(label)

def step(v, b):
    return [sum((a * x for a, x in zip(row, v))) + c[b][i] for i, row in enumerate(A[b])]
cache = {1: s}

def state(n):
    if n not in cache:
        cache[n] = step(state(n // 2), n % 2)
    return cache[n]

def value(n):
    return Fraction(n.bit_length() - 1) + sum((t * t for t in state(n)))
require(len(m['edges']) == 43, 'finite window coverage')
for n, t in m['edges']:
    length = {(27, 445): 23, (41, 167): 25}.get((n, t), 1)
    endpoint = n
    for _ in range(length):
        endpoint = endpoint//2 if endpoint%2==0 else (3*endpoint+1)//2
    require(endpoint == t, 'literal segment')
    require(value(n) >= value(t), ('retained finite comparison', n, t))
require(value(20) < value(10), 'exact even failure')
P = [[Fraction(i == j) for j in range(d)] for i in range(d)]
for k in range(1, 301):
    P = [[sum((a * b for a, b in zip(row, col))) for col in zip(*A[1])] for row in P]
    row_sums = [sum((abs(x) for x in row)) for row in P]
    if max(row_sums) < 1:
        break
else:
    raise AssertionError('no contraction power found in the finite search')
contraction_power = k
require(k == 29, 'stated contraction power')
u = s
v = state(5)
tail_failure = None
for k in range(1, 201):
    u = step(u, 1)
    slack = -1 + sum((x * x for x in u)) - sum((x * x for x in v))
    if slack < 0:
        tail_failure = dict(k=k, source=str(2 ** (k + 1) - 1), target=str(3 * 2 ** k - 1), slack=str(slack))
        break
    v = step(v, 1)
require(tail_failure is not None, 'all-ones tail failure')
require(tail_failure['k']==69, 'stated first tail failure')
cycles = [(3, -1, [5, 7, 10, 5]), (5, 1, [1, 3, 8, 4, 2, 1]), (5, 1, [13, 33, 83, 208, 104, 52, 26, 13])]
for a, b, cyc in cycles:
    for n, t in zip(cyc, cyc[1:]):
        require((n // 2 if n % 2 == 0 else (a * n + b) // 2) == t, 'native bounded control')
out = dict(finite_comparisons=len(m['edges']), first_failure=m['first_failure'], contraction_power=contraction_power, exact_row_sums=[str(x) for x in row_sums], tail_failure=tail_failure, scope='Exact finite fit, literal failure, and a matrix-power norm certificate for the odd affine contraction; no successful weak interpretation.')
(OUT / 'affine_fixture_check.json').write_text(json.dumps(out, indent=1))
print(json.dumps(dict(finite_comparisons=len(m['edges']), first_failure=[20, 10], contraction_power=contraction_power, all_ones_failure={k: v for k, v in tail_failure.items() if k != 'slack'})))
