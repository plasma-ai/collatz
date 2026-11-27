"""Copy/reset affine ternary matrix template; exact finite semantic test.

Each of three value coordinates selects one previous coordinate, multiplies
it by 0..3, and adds 0..3. Selection need not be a permutation: coordinates
can be copied, killed and replenished. Seeds and output weights are 0..3.
A length counter with coefficient 0..3 is also allowed. Halt rank is zero.
"""
import json
import sys
import time
import z3
kind = int(sys.argv[1])
d, limit = (3, 4096)
initial_edges = [n for n in range(2, 17) if n % 3]
if len(sys.argv) > 2:
    with open(sys.argv[2]) as stream:
        previous_run = json.load(stream)
    chosen = next((row for row in previous_run['copy_reset_instances'] if row['kind'] == kind))
    initial_edges = chosen['edges']

def required_width(test_edges):
    max_n = max((max(n, (3 * n + 1) // 2 if n % 2 else n // 2) for n in test_edges))
    length, bound = (1, 3)
    while max_n >= 3:
        max_n //= 3
        length += 1
        bound = 3 * bound + 3
    return (9 * bound + 3 * length + 3).bit_length()
width = required_width(initial_edges)
solver = z3.SolverFor('QF_BV')
solver.set(timeout=10000, rlimit=300000000, random_seed=0)

def small(name, maximum=3):
    v = z3.BitVec(name, 2)
    solver.add(z3.ULE(v, maximum))
    return v
selectors = [[small(f'j{e}_{i}', 2) for i in range(d)] for e in range(3)]
scales = [[small(f'a{e}_{i}') for i in range(d)] for e in range(3)]
shifts = [[small(f'b{e}_{i}') for i in range(d)] for e in range(3)]
seeds = {j: [small(f's{j}_{i}') for i in range(d)] for j in (1, 2)}
output = [small(f'o{i}') for i in range(d)]
lc, constant = (small('length'), small('constant'))
solver.add(constant == 3)
for i in range(d - 1):
    solver.add(z3.ULE(seeds[1][i], seeds[1][i + 1]))
    solver.add(z3.Implies(seeds[1][i] == seeds[1][i + 1], z3.ULE(seeds[2][i], seeds[2][i + 1])))
values = {j: ([z3.ZeroExt(width - 2, x) for x in v], 1) for j, v in seeds.items()}

def select(row, s):
    return z3.If(s == 0, row[0], z3.If(s == 1, row[1], row[2]))

def multiply(x, a):
    return z3.If(a == 0, z3.BitVecVal(0, width), z3.If(a == 1, x, z3.If(a == 2, 2 * x, 3 * x)))

def vector(n):
    if n not in values:
        m, e = divmod(n, 3)
        previous, length = vector(m)
        values[n] = ([multiply(select(previous, selectors[e][i]), scales[e][i]) + z3.ZeroExt(width - 2, shifts[e][i]) for i in range(d)], length + 1)
    return values[n]

def F(n):
    if n == 1:
        return z3.BitVecVal(0, width)
    v, length = vector(n)
    return sum((multiply(v[i], output[i]) for i in range(d)), z3.BitVecVal(0, width)) + z3.ZeroExt(width - 2, lc) * length + z3.ZeroExt(width - 2, constant)

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
edges = set()

def add(n):
    edges.add(n)
    x, y = (F(n), F(T(n)))
    solver.add(z3.UGT(x, y) if n % 2 == kind else z3.UGE(x, y))
for n in initial_edges:
    add(n)
records = []
start = time.monotonic()
for iteration in range(16):
    status = solver.check()
    rec = {'iteration': iteration, 'status': str(status), 'edges': sorted(edges)}
    records.append(rec)
    if status != z3.sat:
        if status == z3.unknown:
            rec['reason'] = solver.reason_unknown()
        break
    model = solver.model()

    def number(v):
        return model.eval(v, model_completion=True).as_long()
    J, A, B = ([[number(x) for x in row] for row in array] for array in (selectors, scales, shifts))
    S = {j: [number(x) for x in v] for j, v in seeds.items()}
    out, cl, ct = ([number(x) for x in output], number(lc), number(constant))
    vv = {j: (v, 1) for j, v in S.items()}

    def value(n):
        if n not in vv:
            m, e = divmod(n, 3)
            value(m)
            p, length = vv[m]
            vv[n] = ([A[e][i] * p[J[e][i]] + B[e][i] for i in range(d)], length + 1)
        v, length = vv[n]
        return 0 if n == 1 else sum((a * b for a, b in zip(out, v))) + cl * length + ct
    for n in edges:
        if not value(n) - value(T(n)) >= int(n % 2 == kind):
            raise ValueError('Failed exact obligation: value(n) - value(T(n)) >= int(n % 2 == kind)')
    bad = []
    for n in range(2, limit + 1):
        if n % 3 and value(n) - value(T(n)) < int(n % 2 == kind):
            bad.append(n)
            if len(bad) == 8:
                break
    rec.update({'selectors': J, 'scales': A, 'shifts': B, 'seeds': S, 'output': out, 'length_weight': cl, 'constant': ct, 'new_failures': bad})
    if not bad:
        rec['scope'] = 'finite survivor, all-input cone still required'
        break
    needed = required_width(edges | set(bad))
    if needed > width:
        rec['stopped'] = 'rebuild with the enlarged exact width'
        rec['required_width'] = needed
        break
    for n in bad:
        add(n)
    if time.monotonic() - start > 60:
        rec['stopped'] = 'explicit time cap'
        break
print(json.dumps({'dimension': d, 'bound': 3, 'width': width, 'kind': kind, 'limit': limit, 'records': records, 'seconds': time.monotonic() - start}, indent=2))
