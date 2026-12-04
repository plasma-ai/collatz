"""Exact source-height cuts for density coefficients and a packing countermodel.

The bound is proved in attack.md. Floats only display its size; strict tests
use rational exponents and integer powers. No mathematical corpus is changed.
"""
from fractions import Fraction
import json
import math
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
SLO = Fraction(15849, 10000)
SHI = Fraction(317, 200)
U = Fraction(3076, 3075)
require(2 ** 15849 < 3 ** 10000, 'failed check at source line 16')
require(2 ** 317 > 3 ** 200, 'failed check at source line 17')

def forward_edges(start, m=3, sign=1, replacement=None):
    seen = {}
    out = []
    n = start
    while n not in seen:
        require(len(out) < 100000, 'failed check at source line 25')
        seen[n] = len(out)
        if replacement and n in replacement:
            nxt, q = replacement[n]
        else:
            t = m * n + sign
            a = (t & -t).bit_length() - 1
            q = 2 ** a
            nxt = t // q
        require(q * nxt == m * n + sign, 'failed check at source line 34')
        out.append([n, q, nxt])
        n = nxt
    return (out, seen[n])

def log_upper(B, y, k):
    s = math.log2(3)
    return s * (math.log(y) + k * math.log(float(U))) + (1 - s) * math.log(B) - math.log(2 * (s - 1))

def certify_upper(B, y, k, bound, slo=SLO, shi=SHI):
    c = 2 * (slo - 1) * bound
    require(c > 0, 'failed check at source line 51')
    for p in (slo, shi):
        e, d = (p.numerator, p.denominator)
        lhs = y ** e * U.numerator ** (k * e) * c.denominator ** d
        rhs = B ** (e - d) * U.denominator ** (k * e) * c.numerator ** d
        if lhs >= rhs:
            return False
    return True
heights = (255, 1023, 4095, 16383)
targets = (19, 25, 1025, 1027, 3077)
last_hit = {B: {y: -1 for y in targets} for B in heights}
argmax = {B: {y: None for y in targets} for B in heights}
all_edges = {}
cache = {1: [1]}
for n in range(3, max(heights) + 1, 2):
    prefix = []
    seen = set()
    v = n
    while v not in cache:
        require(v not in seen, 'failed check at source line 75')
        seen.add(v)
        t = 3 * v + 1
        a = (t & -t).bit_length() - 1
        w = t >> a
        all_edges[v] = [2 ** a, w]
        prefix.append(v)
        v = w
    path = prefix + cache[v]
    cache[n] = path
    for y in targets:
        if y not in path:
            continue
        k = path.index(y)
        for B in heights:
            if n <= B and k > last_hit[B][y]:
                last_hit[B][y] = k
                argmax[B][y] = n
rows = []
for B in heights:
    for y in targets:
        k = last_hit[B][y] + 1
        value = math.exp(log_upper(B, y, k))
        certified = None
        trial = Fraction(math.ceil(value * 100) + 1, 100)
        if certify_upper(B, y, k, trial):
            certified = str(trial)
        row = dict(B=B, y=y, last_depth=last_hit[B][y], source=argmax[B][y], first_empty_depth=k, diagnostic_bound=value, certified_bound=certified, below_one=bool(certified and trial < 1))
        rows.append(row)
        print(row, flush=True)
require(2 ** 19 < 3 ** 12 and 2 ** 8 > 3 ** 5, 'failed check at source line 113')
deep = []
for y, k, bound in ((19, 2000, Fraction(9, 10)), (25, 1000, Fraction(83, 100))):
    B = 16383
    require(k > last_hit[B][y], 'failed check at source line 118')
    require(certify_upper(B, y, k, bound, Fraction(19, 12), Fraction(8, 5)), 'failed check at source line 119')
    deep.append(dict(y=y, k=k, B=B, ratio_upper_bound=str(bound)))
print('Exact deep light bounds:', deep, flush=True)
countermodel = []
y = 1025
for k in (1, 10, 100, 1000, 10000, 20000):
    n = y + 2 * k
    target = 2 * 3 ** k * n
    A = max(k, (target // y).bit_length())
    while 2 ** A * y < target:
        A += 1
    require(2 ** A * y >= target and 2 ** (A - 1) * y < target, 'failed check at source line 134')
    C = 2 ** A * y - 3 ** k * n
    require(C > 0, 'failed check at source line 136')
    alpha = Fraction(3 ** k, 2 ** A)
    require(Fraction(y, 4) < alpha * n <= Fraction(y, 2), 'failed check at source line 138')
    ratio_lb_above_one = y * 3076 ** k > 4 * n * 3075 ** k
    countermodel.append(dict(k=k, n=n, A=A, C_bits=C.bit_length(), heavier_than_rho_star=ratio_lb_above_one))
require(countermodel[-1]['heavier_than_rho_star'], 'failed check at source line 142')
controls = []
for name, n, m, sign, replacement in (('terminal', 1, 3, 1, None), ('plus5_13', 13, 5, 1, None), ('plus5_17', 17, 5, 1, None), ('minus3_5', 5, 3, -1, None), ('minus3_17', 17, 3, -1, None), ('threshold10', 31, 3, 1, {103: (31, 10)})):
    edges, start_index = forward_edges(n, m, sign, replacement)
    require(start_index == 0, 'failed check at source line 155')
    prod = math.prod((q for _, q, _ in edges))
    slope = Fraction(m ** len(edges), prod)
    controls.append(dict(name=name, edges=edges, production=m, sign=sign, slope=str(slope), primitive_length=len(edges)))
require(controls[1]['primitive_length'] == controls[2]['primitive_length'] == 3, 'failed check at source line 160')
require(controls[-1]['primitive_length'] == 9, 'failed check at source line 161')
out = dict(source_cut_rows=rows, deep_light_bounds=deep, packing_countermodel=countermodel, finite_exception_edges={str(n): row for n, row in sorted(all_edges.items())}, literal_controls=controls)
(BASE / 'height.json').write_text(json.dumps(out, indent=2))
print('packing countermodel:', countermodel)
print('exact literal control cycles:', [(c['name'], c['primitive_length'], c['slope']) for c in controls])
