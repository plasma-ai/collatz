"""First test of a noncommuting weighted-permutation rank with a length counter.

Three phase states. Trit transitions are permutations; state-dependent
multipliers are 1 or 2. Initial amplitudes are 1 or 2. Terminal weights,
the length coefficient and a constant are in 0..4. The halt has rank zero.
All arithmetic is exact at the tested integer scope.
"""
import json
import sys
import time
import z3
kind = int(sys.argv[1])
toy = int(sys.argv[2]) if len(sys.argv) > 2 else 0
states, limit, width = (3, 4096, 12)
solver = z3.SolverFor('QF_BV')
solver.set(timeout=10000, rlimit=150000000, random_seed=0)

def variable(name, lo, hi, bits=3):
    v = z3.BitVec(name, bits)
    solver.add(z3.UGE(v, lo), z3.ULE(v, hi))
    return v
trans = [[variable(f't{d}_{s}', 0, states - 1, 2) for s in range(states)] for d in range(3)]
for row in trans:
    solver.add(z3.Distinct(*row))
weights = [[variable(f'a{d}_{s}', 0, 1, 4) for s in range(states)] for d in range(3)]
seeds = {j: (variable(f's{j}', 0, states - 1, 2), variable(f'p{j}', 0, 1, 4), 1) for j in (1, 2)}
terminal = [variable(f'o{s}', 0, 4) for s in range(states)]
length_weight, constant = (variable('length', 0, 4), variable('constant', 0, 4))
vectors = dict(seeds)

def select(row, s):
    return z3.If(s == 0, row[0], z3.If(s == 1, row[1], row[2]))

def vector(n):
    if n not in vectors:
        m, d = divmod(n, 3)
        s, p, length = vector(m)
        vectors[n] = (select(trans[d], s), p + select(weights[d], s), length + 1)
    return vectors[n]

def F(n):
    if n == 1:
        return z3.BitVecVal(0, width)
    s, p, length = vector(n)
    return (z3.ZeroExt(width - 3, select(terminal, s)) << z3.ZeroExt(width - 4, p)) + z3.ZeroExt(width - 3, length_weight) * length + z3.ZeroExt(width - 3, constant)

def T(n):
    if toy:
        return max(1, n // 3)
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
edges = set()

def add(n):
    edges.add(n)
    x, y = (F(n), F(T(n)))
    solver.add(z3.UGT(x, y) if n % 2 == kind else z3.UGE(x, y))
for n in range(2, 33):
    if toy or n % 3:
        add(n)
records = []
start = time.monotonic()
for iteration in range(20):
    status = solver.check()
    rec = {'iteration': iteration, 'status': str(status), 'edges': sorted(edges)}
    records.append(rec)
    if status != z3.sat:
        if status == z3.unknown:
            rec['reason'] = solver.reason_unknown()
        break
    model = solver.model()

    def number(x):
        return model.eval(x, model_completion=True).as_long()
    tr = [[number(x) for x in row] for row in trans]
    wt = [[2 ** number(x) for x in row] for row in weights]
    se = {j: [number(v[0]), 2 ** number(v[1]), 1] for j, v in seeds.items()}
    out = [number(x) for x in terminal]
    lw, ct = (number(length_weight), number(constant))
    vv = dict(se)

    def value(n):
        if n not in vv:
            m, d = divmod(n, 3)
            value(m)
            s, p, length = vv[m]
            vv[n] = (tr[d][s], p * wt[d][s], length + 1)
        s, p, length = vv[n]
        return 0 if n == 1 else out[s] * p + lw * length + ct
    for n in edges:
        if not value(n) - value(T(n)) >= int(n % 2 == kind):
            raise ValueError('Failed exact obligation: value(n) - value(T(n)) >= int(n % 2 == kind)')
    bad = []
    for n in range(2, limit + 1):
        if (toy or n % 3) and value(n) - value(T(n)) < int(n % 2 == kind):
            bad.append(n)
            if len(bad) == 8:
                break
    rec.update({'transitions': tr, 'multipliers': wt, 'seeds': se, 'terminal': out, 'length_weight': lw, 'constant': ct, 'new_failures': bad})
    if not bad:
        rec['scope'] = 'finite survivor, not an all-input certificate'
        break
    for n in bad:
        add(n)
    if time.monotonic() - start > 30:
        rec['stopped'] = 'explicit time cap'
        break
print(json.dumps({'states': states, 'kind': kind, 'toy': toy, 'width': width, 'limit': limit, 'records': records, 'seconds': time.monotonic() - start}, indent=2))
