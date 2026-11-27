"""Exact finite evidence for boundary images and paid integral spans.

Replays all retained polynomial families in the original equations, the
degree-56 origin index eight and its two repairs, the order-four filtered
lifting obstruction, and the order-24 staircase floor and integer families.
Checks the full prefix price and the quinary control. Default runtime is
about one minute; no discovery search or floating-point decision is used.
The general proofs and the open cofinal supplier are outside this finite check.
"""

import itertools
import json
import sys
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly, nmod_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SHARED = HERE.parents[1] / 'polynomial_saturation/evidence/util'
sys.path.insert(0, str(SHARED))
sys.path.insert(0, str(HERE / 'util'))
from algebra import (coefficient_matrix, homogeneous_evaluate, integer_matrix,
                     phi_table, require, residuals, row_lattice)
from binary_span import binary_span, embedding
from coefficient_kernel import reduced_kernel
from common import determinant, staircase_degree_floor, val
from polynomial_basis import kernel

ctx.threads = 1
sys.set_int_max_str_digits(0)


def read(name):
    return json.loads((HERE / 'assets' / name).read_text())


def free_columns(word, n):
    phi = phi_table(word, n)
    b = max(h for h, exponent in phi.items() if exponent == 0)
    pivots = list(range(1-b, n-b+1))
    return pivots, [k for k in range(2*n+1) if k not in pivots]


def verify_family(item):
    n, word = item['n'], item['word']
    if item.get('family') == 'tm':
        require(word == [j.bit_count() % 2 for j in range(6*n+1, 9*n)],
                'One fixed absolute Thue--Morse word')
    rows = [[fmpz_poly(f) for f in row] for row in item['polynomials']]
    rank = item['rank']
    require(len(rows) == rank and all(len(row) == 2*n+1 for row in rows),
            'Complete retained rows')
    require(all(not any(residuals(row, word, n)) for row in rows),
            'Exact polynomial equations')
    degrees = [max(f.degree() for f in row) for row in rows]
    if 'cutoff' in item:
        require(max(degrees) <= item['cutoff'], 'Polynomial degree cutoff')
    if 'height' in item:
        height = max(abs(int(c)) for row in rows for f in row for c in f)
        require(height == item['height'], 'Actual coefficient height')
    values = [homogeneous_evaluate(row) for row in rows]
    B = fmpz_mat(values)
    require(B.rank() == rank, 'Rational evaluated rank')
    require(integer_matrix(word, n)*B.transpose() == fmpz_mat(n, rank),
            'Original local integer equations')
    place = item.get('place')
    if place == 'origin':
        require(nmod_mat([[int(f[0]) % 2 for f in row] for row in rows], 2).rank() == rank,
                'Independent constant vectors modulo two')
    if place == 'infinity':
        require(nmod_mat([[int(f[d]) % 3 for f in row]
                          for row, d in zip(rows, degrees, strict=True)], 3).rank() == rank,
                'Independent own-degree leading vectors modulo three')
    H = max(abs(x) for row in values for x in row)
    E, V = 68*n*n+46*n, 120*n*n+75*n+7
    require(5*H*3**E*2**item['margin'] < 2**V, 'Full original-prefix price')
    if 'free_minor' in item:
        pivots, free = free_columns(word, n)
        minor = determinant([[row[k] for k in free] for row in rows])
        require([int(c) for c in minor] == item['free_minor'], 'Exact free minor')
        low = next(int(c) for c in minor if c)
        require(val(low, 2) == item['low_v2'], 'Exact low index valuation at two')
        phi = phi_table(word, n)
        delta = determinant([[fmpz_poly([0]*phi[i-k]+[1]) for k in pivots]
                             for i in range(1, n+1)])
        require(delta[0] == 1, 'Correct origin block')
        if abs(int(delta.leading_coefficient())) == 1:
            require(val(minor.leading_coefficient(), 3) == item['leading_v3'],
                    'Exact leading index valuation at three')
    return rows


def boundary_families(checker):
    for name, count in [('boundary_families.json', 15),
                        ('selected_families.json', 25),
                        ('enlarged_circuit_families.json', 9)]:
        data = read(name)
        require(len(data) == count, 'Declared finite witness domain')
        for item in data:
            verify_family(item)
        checker.check(f'{name}: {count} exact polynomial families with complete prices', True)


def origin_index(checker):
    data = read('origin_index_8.json')
    s = data['summary']
    n, D, word = s['n'], s['D'], s['word']
    require(n == 8 and D == 56, 'Specified index fixture')
    require(word == [j.bit_count() % 2 for j in range(49, 72)], 'Absolute Thue--Morse fixture')
    A = coefficient_matrix(word, n, D)
    rr, cc = data['selected_equations'], data['selected_columns']
    require(len(rr) == len(cc) == len(set(rr)) == len(set(cc)) == 828,
            'Selected original equations and square pivot minor')
    require(all(0 <= i < A.nrows() for i in rr)
            and all(0 <= j < A.ncols() for j in cc), 'Original coefficient indices')
    rest = [j for j in range(A.ncols()) if j not in set(cc)]
    P = nmod_mat([[int(A[i,j]) % 8 for j in cc] for i in rr], 8)
    Q = nmod_mat([[int(A[i,j]) % 8 for j in rest] for i in rr], 8)
    inverse = P.inv()
    identity = nmod_mat([[int(i == j) for j in range(len(cc))]
                        for i in range(len(cc))], 8)
    require(P*inverse == inverse*P == identity, 'Exact inverse modulo eight')
    X = -(inverse*Q)
    _, free = free_columns(word, n)
    ppos, fpos = {v:i for i,v in enumerate(cc)}, {v:i for i,v in enumerate(rest)}
    image = [[int(X[ppos[k*(D+1)],t]) if k*(D+1) in ppos
              else int(fpos[k*(D+1)] == t) for k in free] for t in range(len(rest))]
    image += [[8*int(i == j) for j in range(n+1)] for i in range(n+1)]
    relaxed = row_lattice(fmpz_mat(image))
    require(abs(int(relaxed.det())) == 8, 'Relaxed image has index eight')
    rows = verify_family(dict(n=n, word=word, family='tm', cutoff=D,
                             rank=9, height=647443973, place='infinity',
                             margin=597, polynomials=data['polynomials']))
    constants = fmpz_mat([[int(row[k][0]) for k in free] for row in rows])
    require(abs(int(constants.det())) == 8, 'Actual integral lifts attain index eight')
    require(nmod_mat(constants.tolist(), 2).rank() == 8, 'Actual origin rank is eight')
    repair = next(item for item in read('boundary_families.json')
                  if item['n'] == 8 and item['cutoff'] == 57)
    repaired = verify_family(repair)
    new_constants = fmpz_mat([[int(row[k][0]) for k in free] for row in repaired])
    require(abs(int(new_constants.det())) == 51, 'Degree-57 origin witness determinant')
    combined = row_lattice(fmpz_mat(constants.tolist()+new_constants.tolist()))
    require(abs(int(combined.det())) == 1, 'Degree-57 actual origin image is all Z^9')
    checker.check('origin index 8 at D=56; B3 margin >597; index 1 and B2 margin >618 at D=57',
                  repair['margin'] == 618 and repair['height'] == 35)


def filtered_lifts(checker):
    data = read('filtered_lifts_4.json')
    word, n = data['word'], data['n']
    require(n == 4 and word == list(map(int, '00110011001')), 'Filtered obstruction fixture')
    degrees_q, _, _ = kernel(word, n, rational=True)
    degrees_2, _, _ = kernel(word, n, prime=2)
    require(degrees_q == [7,8,9,9,14] and degrees_2 == [5,9,9,9,14],
            'Exact rational and modular minimal-degree profiles')
    C = coefficient_matrix(word, n, 32)
    require(C.ncols()-sum(33-d for d in degrees_q) == 179
            and nmod_mat(C.tolist(), 2).rank() == 178, 'Rank-stability counterexample')
    lattices = {}
    for D in range(12,17):
        C = coefficient_matrix(word, n, D)
        Z, _ = reduced_kernel(C, backend='lll')
        require(binary_span(Z) == len(Z), 'Saturated integral lattice injects modulo two')
        expected = sum(max(0,D-d+1) for d in degrees_q)
        k2 = C.ncols()-nmod_mat(C.tolist(), 2).rank()
        require(len(Z) == expected and k2-len(Z) == 1, 'One-dimensional lifting quotient')
        lattices[D] = Z
    for witness in data['witnesses']:
        D = witness['D']
        previous, Z = lattices[D-1], lattices[D]
        u = witness['extra_previous']
        Cprev = coefficient_matrix(word, n, D-1)
        require(nmod_mat(Cprev.tolist(), 2)*nmod_mat([u], 2).transpose()
                == nmod_mat(Cprev.nrows(), 1, [0]*Cprev.nrows(), 2), 'Modular kernel representative')
        require(binary_span(previous, u) is None, 'Nonzero obstruction class')
        x, y = embedding(u, D-1, D), embedding(u, D-1, D, 1)
        require(binary_span(Z, x) is None and binary_span(Z, y) is None,
                'Both filtered maps are injective on the one-dimensional quotient')
        lift = witness['XY_lift']
        require(all((a-b-c) % 2 == 0 for a,b,c in zip(lift,x,y, strict=True)),
                'Actual lift of (1+Y) times the obstruction')
        C = coefficient_matrix(word, n, D)
        require(C*fmpz_mat([lift]).transpose() == fmpz_mat(C.nrows(), 1),
                'Integral lifting equation')
        constants = [[r[k*(D+1)] % 2 for k in range(2*n+1)] for r in Z]
        leading = [[r[k*(D+1)+D] % 2 for k in range(2*n+1)] for r in Z]
        rank = len(Z)-len(previous)
        require(nmod_mat(constants, 2).rank() == nmod_mat(leading, 2).rank() == rank,
                'Both exact filtered boundary formulas in the fixture')
        require(max(map(abs,lift)) == {13:75,14:75,15:71,16:71}[D], 'Retained lift height')
    checker.check('nonzero lifting quotients need not obstruct either boundary map', True)


def integer_families(checker):
    floor_word = read('staircase_floor_24.json')['word']
    for family, bits, margin in [('center',1712,5383), ('tm',1700,5395)]:
        data = read(f'integer_24_{family}.json')
        s = data['summary']
        n, word = s['n'], s['word']
        require(n == 24, 'Specified integer order')
        expected = ([0]*47+[1]+[0]*23 if family == 'center'
                    else [j.bit_count() % 2 for j in range(145,216)])
        require(word == expected, 'Exact local word')
        if family == 'tm':
            require(word == floor_word, 'Same word as the staircase obstruction')
        B, A = fmpz_mat(data['rows']), integer_matrix(word, n)
        require(B.nrows() == 25 and B.ncols() == 49 and B.rank() == 25, 'Full integer span')
        require(A.rank() == 24, 'Original matrix has full row rank')
        require(A*B.transpose() == fmpz_mat(24,25), 'Original integer kernel equations')
        H = max(abs(int(x)) for x in B.entries())
        require(H.bit_length() == bits, 'Exact largest coefficient bit length')
        require(int((B*B.transpose()).det()) == int(data['gram_squared']), 'Row-lattice Gram determinant')
        H_A = max(abs(int(x)) for x in A.entries())
        require(H <= H_A <= 9**(2*n*n-n), 'Finite first test of the arithmetic supplier')
        E, V = 40272, 70927
        require(5**E > 2**V, 'Full quinary prefix already exceeds the precision')
        checker.check(f'n=24 {family}: 25 original integer directions, margin >{margin}',
                      5*H*3**E*2**margin < 2**V)


def floor(checker):
    stored = read('staircase_floor_24.json')
    computed = staircase_degree_floor(24, 'tm')
    for key in ('word','total_degree_lower','max_degree_lower','per_coordinate','adjacent_gcd_degrees'):
        require(computed[key] == stored[key], f'Recomputed staircase invariant: {key}')
    checker.check('staircase degree sum >=63448; one row degree >=2538; degree price fails',
                  computed['total_degree_lower'] == 63448
                  and computed['max_degree_lower'] == 2538
                  and 5*9**2538*3**40272 > 2**70927)


def structural_controls(checker):
    count = 0
    for n in range(1,5):
        for word in itertools.product((0,1), repeat=3*n-1):
            phi = phi_table(word, n)
            pivots, _ = free_columns(word, n)
            block = fmpz_mat([[int(phi[i-k] == 0) for k in pivots] for i in range(1,n+1)])
            require(block.det() == 1, 'Shifted unimodular origin block')
            count += 1
    require(count == 2340, 'Complete small origin-block domain')
    phi = phi_table([0,0,1,0,0], 2)
    require([[int(phi[i-k] == 0) for k in (1,2)] for i in (1,2)] == [[1,1],[1,1]],
            'Fixed origin-block counterexample')
    phi = phi_table([1]*8, 3)
    top_rows = [[int(phi[i-k] == max(phi[i-j] for j in range(7))) for k in range(7)]
                for i in range(1,4)]
    require(fmpz_mat(top_rows).rank() == 2, 'Infinity rank-one counterexample')
    for K in (1,2,10,100):
        B = fmpz_mat([[2*K,1,0],[K,0,1]])
        require(int((B*B.transpose()).det()) == 1+5*K*K, 'Affine-lift counterexample volume')
        require(4*(1+5*K*K) <= 5*(1+4*K*K), 'Bounded orthogonal quotient volume')
    for K in (2,3,10,100):
        a = K**3*(K-1)
        A = fmpz_mat([[K**3,K**3,K**2,K,1], [K**3-1,K**3,K**3,K**2,K]])
        B = fmpz_mat([[0,0,1,-K,0],[0,0,0,1,-K],[a,-a-1,K,0,0]])
        require(A*B.transpose() == fmpz_mat(2,3) and B.rank() == 3, 'Exact Toeplitz kernel directions')
        sequence = [1,K,K*K,K**3,K**3,K**3-1]
        require(all(sequence[j]**2 >= sequence[j-1]*sequence[j+1] for j in range(1,5)),
                'Positive log-concave Toeplitz coefficients')
        require(max(abs(int(x)) for x in B.entries()) == a+1, 'Attained last-minimum upper bound')
    checker.check('origin and infinity corrections; quotient-lift and Toeplitz counterexamples', True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        structural_controls(checker)
        boundary_families(checker)
        origin_index(checker)
        filtered_lifts(checker)
        integer_families(checker)
        floor(checker)
    except Exception as error:
        checker.check('exact evidence completed', False, repr(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
