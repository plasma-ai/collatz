"""Finite semantic synthesis for the repaired ternary route; no universal claim.

Two value coordinates plus an affine one, coefficients and leading seeds 0..2,
output the first value coordinate. Each candidate is checked with Python integers
on all ternary units up to 4096. Failed edges are added exactly. SMT timeouts mean
unknown. The bit width is derived for all numbers reached by those tested edges.
"""
import json
import sys
import time
import z3
d, bound, limit = (2, 2, 4096)
kind = int(sys.argv[1])
timeout = 10000
vmax = bound
max_n = (3 * limit + 1) // 2
digits = 0
x = max_n
while x >= 3:
    digits += 1
    x //= 3
for _ in range(digits):
    vmax = d * bound * vmax + bound
width = (vmax + 1).bit_length() + 1
solver = z3.SolverFor('QF_BV')
solver.set(timeout=timeout, random_seed=0)
zero, one = (z3.BitVecVal(0, width), z3.BitVecVal(1, width))

def var(name):
    x = z3.BitVec(name, width)
    solver.add(z3.ULE(x, bound))
    return x
mat = [[[var(f'a_{e}_{i}_{j}') for j in range(d + 1)] for i in range(d)] + [[zero] * d + [one]] for e in range(3)]
seed = {j: [var(f's_{j}_{i}') for i in range(d)] + [one] for j in (1, 2)}
values = dict(seed)

def vec(n):
    if n not in values:
        m, e = divmod(n, 3)
        prev = vec(m)
        values[n] = [sum((mat[e][i][j] * prev[j] for j in range(d + 1)), zero) for i in range(d)] + [one]
    return values[n]

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
edges = set()

def add(n):
    if not (n > 1 and n % 3):
        raise ValueError('Failed exact obligation: n > 1 and n % 3')
    edges.add(n)
    x, y = (vec(n)[0], vec(T(n))[0])
    solver.add(z3.UGT(x, y) if n % 2 == kind else z3.UGE(x, y))
for n in range(2, 17):
    if n % 3:
        add(n)
rounds = []
start = time.monotonic()
for iteration in range(8):
    status = solver.check()
    rec = {'iteration': iteration, 'status': str(status), 'edges': sorted(edges)}
    rounds.append(rec)
    if status != z3.sat:
        if status == z3.unknown:
            rec['reason'] = solver.reason_unknown()
        break
    model = solver.model()
    M = [[[model.eval(x, model_completion=True).as_long() for x in row] for row in me] for me in mat]
    S = {j: [model.eval(x, model_completion=True).as_long() for x in v] for j, v in seed.items()}
    V = dict(S)

    def integer_vec(n):
        if n not in V:
            m, e = divmod(n, 3)
            p = integer_vec(m)
            V[n] = [sum((M[e][i][j] * p[j] for j in range(d + 1))) for i in range(d + 1)]
        return V[n]
    for n in sorted(edges):
        if not integer_vec(n)[0] - integer_vec(T(n))[0] >= (n % 2 == kind):
            raise ValueError('Failed exact obligation: integer_vec(n)[0] - integer_vec(T(n))[0] >= (n % 2 == kind)')
    failed = []
    for n in range(2, limit + 1):
        if n % 3 and integer_vec(n)[0] - integer_vec(T(n))[0] < (n % 2 == kind):
            failed.append(n)
            if len(failed) == 4:
                break
    rec.update({'matrices': M, 'seeds': S, 'new_failures': failed})
    if not failed:
        rec['scope'] = 'finite survivor only; guarded transducer certificate still required'
        break
    for n in failed:
        add(n)
    if time.monotonic() - start > 40:
        break
print(json.dumps({'kind': kind, 'dimension': d, 'bound': bound, 'limit': limit, 'width': width, 'value_bound': vmax, 'rounds': rounds, 'seconds': time.monotonic() - start}, indent=2))
