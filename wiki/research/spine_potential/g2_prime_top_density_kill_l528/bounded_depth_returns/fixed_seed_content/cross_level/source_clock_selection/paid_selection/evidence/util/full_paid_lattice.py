"""The full finite same-row lattice at four genuine zeros and a fixed target.

Smith decomposition certifies the minimal scalar in the specified support.
LLL/Babai supplies an exactly verified paid witness, not a minimum price.
"""
from shared import OUTPUT, need
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs, form, record

def nearest(q):
    return (2 * q.numerator + q.denominator) // (2 * q.denominator)

def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))

def reduce_coset(c, basis):
    B = [[int(v) for v in row] for row in Matrix(basis).lll(delta=F(3, 4)).tolist()]
    orth = []
    for row in B:
        w = list(map(F, row))
        for old in orth:
            mu = dot(w, old) / dot(old, old)
            w = [x - mu * y for x, y in zip(w, old)]
        need(dot(w, w), 'dot(w, w)')
        orth.append(w)
    out = c[:]
    for row, ortho in zip(reversed(B), reversed(orth)):
        k = nearest(-dot(out, ortho) / dot(ortho, ortho))
        out = [x + k * y for x, y in zip(out, row)]
    for _ in range(10):
        changed = False
        for row in B:
            candidates = {0}
            for a, b in zip(out, row):
                if b:
                    k = -a // b
                    candidates.update((k - 1, k, k + 1))
            k = min(candidates, key=lambda k: (sum((abs(a + k * b) for a, b in zip(out, row))), abs(k)))
            if k:
                new = [a + k * b for a, b in zip(out, row)]
                if sum(map(abs, new)) < sum(map(abs, out)):
                    out = new
                    changed = True
        if not changed:
            break
    return (out, B)

def construct(z, T, support, target):
    pref = pairs(z, T + support + 15)
    local = pref[T:]
    need(gcd(*target) == 1 and target[0] % 2 and target[0] * z + target[1], 'gcd(*target) == 1 and target[0] % 2 and target[0] * z + target[1]')
    rows = [[local[t + j][0] * z + local[t + j][1] for t in range(support + 1)] for j in range(4)]
    rows += [[local[t + 4][k] for t in range(support + 1)] for k in (0, 1)]
    M = Matrix(rows)
    rhs = Matrix([0, 0, 0, 0, *target])
    dm = DomainMatrix.from_Matrix(M).convert_to(ZZ)
    DD, UU, VV = smith_normal_decomp(dm)
    D, U, V = [m.to_Matrix() for m in (DD, UU, VV)]
    need(D == U * M * V, 'D == U * M * V')
    need(abs(U.det()) == abs(V.det()) == 1, 'abs(U.det()) == abs(V.det()) == 1')
    need(all((D[i, j] == 0 for i in range(D.rows) for j in range(D.cols) if i != j)), 'all((D[i, j] == 0 for i in range(D.rows) for j in range(D.cols) if i != j))')
    rank = sum((D[j, j] != 0 for j in range(min(D.shape))))
    need(rank == 6, 'rank == 6')
    image = U * rhs
    diagonal = [int(D[j, j]) for j in range(rank)]
    scalar_min = lcm(*(abs(diagonal[j]) // gcd(abs(diagonal[j]), int(image[j])) for j in range(rank)))
    need(scalar_min % 2, 'scalar_min % 2')
    coordinates = Matrix([scalar_min * image[j] / diagonal[j] if j < rank else 0 for j in range(M.cols)])
    need(all((x.q == 1 for x in coordinates)), 'all((x.q == 1 for x in coordinates))')
    c0 = [int(v) for v in V * coordinates]
    need(M * Matrix(c0) == scalar_min * rhs, 'M * Matrix(c0) == scalar_min * rhs')
    kernel = [[int(V[i, j]) for i in range(V.rows)] for j in range(rank, V.cols)]
    need(all((M * Matrix(row) == Matrix.zeros(6, 1) for row in kernel)), 'all((M * Matrix(row) == Matrix.zeros(6, 1) for row in kernel))')
    candidates = [('smith', c0)]
    for label, basis in [('fixed_minimal_scalar', kernel), ('all_odd_scalars', kernel + [[2 * x for x in c0]])]:
        c, reduced_basis = reduce_coset(c0, basis)
        candidates.append((label, c))
    out = []
    for label, c in candidates:
        fs = [form(c, local, j) for j in range(5)]
        need(all((A % 2 and A * z + B == 0 for A, B in fs[:4])), 'all((A % 2 and A * z + B == 0 for A, B in fs[:4]))')
        scalar = fs[4][0] // target[0]
        need(scalar % 2 and fs[4] == tuple((scalar * v for v in target)), 'scalar % 2 and fs[4] == tuple((scalar * v for v in target))')
        need(scalar % scalar_min == 0 and scalar // scalar_min % 2, 'scalar % scalar_min == 0 and scalar // scalar_min % 2')
        rho = gcd(*c)
        need(rho % 2 and scalar % rho == 0, 'rho % 2 and scalar % rho == 0')
        need(scalar // rho % scalar_min == 0, 'scalar // rho % scalar_min == 0')
        reduced = [v // rho for v in c]
        rec = record(z, *fs[4])
        need(rec['primitive'] == list(target), "rec['primitive'] == list(target)")
        out.append(dict(method=label, row=c, forms=fs, scalar=scalar, row_gcd=rho, reduced_row=reduced, reduced_scalar=scalar // rho, full_price=sum(map(abs, c)), reduced_price=sum(map(abs, reduced)), record=rec))
    best = min(out, key=lambda r: r['reduced_price'])
    print('full paid lattice z', z, 'T', T, 'support', support, 'scalar_min', scalar_min, 'best method', best['method'], 'paid price', best['reduced_price'], 'Q', best['record']['Q'], flush=True)
    return dict(z=z, T=T, support=support, target=target, rank=rank, matrix=rows, smith_diagonal=diagonal, smith_left=U.tolist(), smith_right=V.tolist(), image=list(image), scalar_min=scalar_min, witnesses=out)

def main():
    z = 695043993217074413482397858526745180
    out = []
    for T, N in ((119, 140), (126, 140), (126, 300)):
        near = 2 ** N // z
        p = min((p for p in range(max(1, near - 3), near + 5) if p % 2), key=lambda p: abs(p) + abs(2 ** N - z * p))
        out.append(construct(z, T, 11, (p, 2 ** N - z * p)))
    for z, T, target in ((61356, 8, (15309, 28484)), (69026, 5, (1701, 2710))):
        out.append(construct(z, T, 8, target))
    (HERE / 'full_paid_lattice.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('PASS full support scalar certificates and five exactly reconstructed original-source witnesses; LLL prices are upper bounds')
if __name__ == '__main__':
    main()
