"""Price-driven selectors with actual first failure and complete output gcd.

This is a bounded first test on one original.  Smith data describe exact
cosets; the lattice reduction only supplies upper bounds for their prices.
"""
from shared import OUTPUT, need
import json
import sys
from math import gcd
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs, form, record
from full_paid_lattice import reduce_coset

def construct(z, T, support, N, exact=True, content_divisor=1, zero_count=4):
    pref = pairs(z, T + support + 64)
    local = pref[T:]
    dimension = support + 1
    matrix = [[local[t + j][0] * z + local[t + j][1] for t in range(dimension)] + [0, 0] for j in range(zero_count)]
    value_row = [local[t + zero_count][0] * z + local[t + zero_count][1] for t in range(dimension)]
    modulus = 2 ** (N + (1 if exact else 0)) * content_divisor
    matrix += [value_row + [-modulus, 0], [1] * dimension + [0, -2]]
    rhs = Matrix([0] * zero_count + [2 ** N * content_divisor if exact else 0, 1])
    A = Matrix(matrix)
    dd, uu, vv = smith_normal_decomp(DomainMatrix.from_Matrix(A).convert_to(ZZ))
    D, U, V = [m.to_Matrix() for m in (dd, uu, vv)]
    need(D == U * A * V, 'D == U * A * V')
    need(abs(U.det()) == abs(V.det()) == 1, 'abs(U.det()) == abs(V.det()) == 1')
    need(all((D[i, j] == 0 for i in range(D.rows) for j in range(D.cols) if i != j)), 'all((D[i, j] == 0 for i in range(D.rows) for j in range(D.cols) if i != j))')
    rank = sum((D[i, i] != 0 for i in range(min(D.shape))))
    need(rank == zero_count + 2, 'rank == zero_count + 2')
    transformed = U * rhs
    coords = [transformed[j] / D[j, j] for j in range(rank)] + [0] * (A.cols - rank)
    need(all((v.q == 1 for v in coords[:rank])), 'all((v.q == 1 for v in coords[:rank]))')
    sol = V * Matrix(coords)
    need(A * sol == rhs, 'A * sol == rhs')
    c = [int(x) for x in sol[:dimension]]
    basis = [[int(V[i, j]) for i in range(dimension)] for j in range(rank, V.cols)]
    reduced, _ = reduce_coset(c, basis)
    fs = [form(reduced, local, j) for j in range(40)]
    need(sum(reduced) % 2 and all((A % 2 and A * z + B == 0 for A, B in fs[:zero_count])), 'sum(reduced) % 2 and all((A % 2 and A * z + B == 0 for A, B in fs[:zero_count]))')
    rawvalue = fs[zero_count][0] * z + fs[zero_count][1]
    if exact:
        need(rawvalue % (2 ** (N + 1) * content_divisor) == 2 ** N * content_divisor, 'rawvalue % (2 ** (N + 1) * content_divisor) == 2 ** N * content_divisor')
    else:
        need(rawvalue % (2 ** N * content_divisor) == 0, 'rawvalue % (2 ** N * content_divisor) == 0')
    rowgcd = gcd(*reduced)
    need(rowgcd % 2, 'rowgcd % 2')
    paid_coset_row = reduced[:]
    paid_coset_price = sum(map(abs, reduced))
    reduced = [v // rowgcd for v in reduced]
    fs = [form(reduced, local, j) for j in range(40)]
    records = [record(z, *f) for f in fs]
    first = next((j for j, r in enumerate(records) if r['value']), None)
    need(first is not None and first >= zero_count, 'first is not None and first >= zero_count')
    if exact:
        need(first == zero_count and records[zero_count]['precision'] == N, "first == zero_count and records[zero_count]['precision'] == N")
    price = sum(map(abs, reduced))
    out = dict(z=z, T=T, support=support, N=N, exact=exact, zero_count=zero_count, content_divisor=content_divisor, row=reduced, row_gcd=rowgcd, paid_coset_row=paid_coset_row, paid_coset_price=paid_coset_price, prescribed_content_survives=records[zero_count]['raw_gcd'] % content_divisor == 0, price=price, forms=fs[:first + 1], first_failure=first, selected_record=records[zero_count], first_record=records[first], smith_diagonal=[int(D[i, i]) for i in range(rank)])
    print('joint selector N', N, 'exact', exact, 'g0', content_divisor, 'price', price, 'first failure', first, 'Q', records[first]['Q'], 'content', records[first]['raw_gcd'], flush=True)
    return out

def main():
    z = 695043993217074413482397858526745180
    T = 126
    support = 11
    local = pairs(z, T + support + 5)[T:]
    natural = gcd(*(local[t + 4][0] for t in range(support + 1)))
    need(natural == 3 ** 93, 'natural == 3 ** 93')
    out = []
    for N in (140, 300):
        out.append(construct(z, T, support, N, False))
        out.append(construct(z, T, support, N, True))
        out.append(construct(z, T, support, N, True, natural))
    (HERE / 'joint_selector.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('PASS six actual selectors and first failures; no claim of optimal prices or cofinal gain')
if __name__ == '__main__':
    main()
