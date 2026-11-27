"""Exact evidence for polynomial specialization, its obstructions and paid spans.

Default: six retained joint integral families at n=4,6,8; every stored order-four
specialization lattice and its rational degree profile; a rank-drop example at
17; primitive point-defect examples and balanced digits through degree 256;
Gaussian edge families for n=2,...,16 and corner corrections at n=4,6,8,10.
All prices include the original prefix.
This checks finite claims, not the uniform degree or point-saturation supplier.
There is no discovery search or floating-point acceptance decision.
"""

from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import gzip
import json
import sys

from flint import ctx, fmpz_mat, fmpz_poly, nmod_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from algebra import (ONE, Y, ZERO, coefficient_matrix, digit_coefficients,
                     edge_family, homogeneous_evaluate, integer_matrix,
                     ramp_family, require, residuals, row_lattice,
                     saturated_kernel, specialization_lattice)
from corner import run as corner_family
from polynomial_basis import kernel as polynomial_kernel

ctx.threads = 1


def height(matrix):
    return max(abs(int(x)) for x in matrix.entries())


def profile(word, n, top, prime=None):
    dimensions = [0]
    degrees = []
    for cutoff in range(top+1):
        matrix = coefficient_matrix(word, n, cutoff)
        rank = (matrix.rank() if prime is None
                else nmod_mat(matrix.tolist(), prime).rank())
        dimension = matrix.ncols()-rank
        count = dimension-dimensions[-1]
        require(len(degrees) <= count <= n+1, 'Filtered degree multiplicities')
        degrees.extend([cutoff]*(count-len(degrees)))
        dimensions.append(dimension)
    return degrees


def joint_witness(checker, path):
    data = json.loads(path.read_text())
    n, word = data['n'], data['word']
    if data['family'] == 'tm':
        expected = [j.bit_count() % 2 for j in range(6*n+1, 9*n)]
        require(word == expected, 'One absolute Thue--Morse word')
    rows = []
    coefficient_heights, degrees = [], []
    for item in data['witnesses']:
        polynomials = [fmpz_poly(coeffs) for coeffs in item['polynomial_coefficients']]
        require(len(polynomials) == 2*n+1, 'Whole polynomial vector')
        require(not any(residuals(polynomials, word, n)), 'Exact polynomial equations')
        degree = max(f.degree() for f in polynomials)
        coefficient_height = max(abs(int(c)) for f in polynomials for c in f)
        require(degree == item['degree'], 'Stored degree')
        require(coefficient_height == item['H'], 'Stored coefficient height')
        vector = homogeneous_evaluate(polynomials)
        require(vector == list(map(int, item['r'])), 'Full homogeneous specialization')
        rows.append(vector)
        coefficient_heights.append(coefficient_height)
        degrees.append(degree)
    matrix = fmpz_mat(rows)
    require(matrix.nrows() == n+1 and matrix.rank() == n+1, 'Full evaluated span')
    require(not any((integer_matrix(word, n)*matrix.transpose()).entries()),
            'Original rational kernel after integral row clearing')
    require(max(degrees) == data['max_degree'] <= data['coefficient_cutoff'] <= 2*n*n,
            'Individual degrees and containing coefficient body')
    require(max(coefficient_heights) == data['max_coefficient'], 'Whole family height')
    E, V, margin = 68*n*n+46*n, 120*n*n+75*n+7, data['certified_margin']
    checker.check(f'joint n={n} {data["family"]}: full span, margin >{margin}',
                  5*height(matrix)*3**E*2**margin < 2**V)


def index_witnesses(checker):
    data = json.loads((HERE/'assets/specialization_indices.json').read_text())
    cached = {}
    for item in data:
        word = list(map(int, item['word']))
        if item['word'] not in cached:
            degrees = profile(word, 4, max(item['minimal_degrees']))
            require(degrees == item['minimal_degrees'], 'Exact characteristic-zero degrees')
            full = saturated_kernel(integer_matrix(word, 4))
            require(full.rank() == 5, 'Full original integral kernel')
            cached[item['word']] = int((full*full.transpose()).det())
        S = specialization_lattice(word, 4, item['degree'])
        upper = fmpz_mat(item['basis'])
        require(not any((integer_matrix(word, 4)*S.transpose()).entries()),
                'Specialization sublattice lies in the full original kernel')
        require(row_lattice(upper) == S, 'Retained basis spans complete specialization image')
        require(S.rank() == 5, 'Full specialization rank')
        covolume_squared = int((S*S.transpose()).det())
        full_squared = cached[item['word']]
        require(covolume_squared % full_squared == 0, 'Exact lattice-index square')
        index = isqrt(covolume_squared//full_squared)
        require(index*index*full_squared == covolume_squared, 'Integral index')
        require(index == item['index'], 'Stored nonunit index')
        ideals = [gcd(*(int(S[i, j]) for i in range(S.nrows())))
                  for j in range(S.ncols())]
        require(ideals == item['coordinate_ideals'], 'Complete coordinate ideals')
        # Any five independent vectors must leave the kernel of the coordinate
        # attaining this nonzero ideal; the stored basis supplies the upper bound.
        checker.check(f'index/top minimum {item["word"]} D={item["degree"]}',
                      max(ideals) == height(upper) == item['top_minimum'])
    word = list(map(int, '00010001000'))
    require(nmod_mat(integer_matrix(word, 4).tolist(), 17).rank() == 4,
            'Normal rank four in characteristic seventeen')
    require(profile(word, 4, 16) == [8, 8, 9, 10, 16], 'Rational rank-drop profile')
    require(profile(word, 4, 16, 17) == [7, 8, 9, 10, 16], 'Characteristic-17 profile')
    for cutoff, expected in [(16, (119, 118)), (19, (131, 130))]:
        matrix = coefficient_matrix(word, 4, cutoff)
        ranks = (matrix.rank(), nmod_mat(matrix.tolist(), 17).rank())
        S = specialization_lattice(word, 4, cutoff)
        checker.check(f'rank stability is unnecessary, D={cutoff}',
                      ranks == expected and nmod_mat(S.tolist(), 17).rank() == 5)


def determinant3(rows, columns):
    a, b, c = [[row[j] for j in columns] for row in rows]
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def raw_value(poly):
    return sum((Fraction(int(c)*8**j, 9**j) for j, c in enumerate(poly)), Fraction(0))


def defect_family(checker, degree=None):
    v0, v1, v2 = ramp_family(2)
    multiplier = ONE if degree is None else fmpz_poly(digit_coefficients(degree))
    factor = 9*Y-8
    middle = [multiplier*a+factor*b for a, b in zip(v0, v1, strict=True)]
    family = [v0, middle, v2]
    for row in family:
        require(not any(residuals(row, [0]*5, 2)), 'Actual ramp kernel equations')
        require(reduce(lambda a, b: a.gcd(b), row, ZERO) == ONE,
                'Every whole polynomial row is primitive')
    minors = [determinant3(family, columns) for columns in combinations(range(5), 3)]
    require(determinant3(family, (2, 3, 4)) == factor, 'Explicit nonzero maximal minor')
    require(all(not (minor % factor) for minor in minors), 'Common point defect exactly one')
    values = fmpz_mat([homogeneous_evaluate(row) for row in family])
    require(values.rank() == 2, 'Specialized rank drops despite primitive rows')
    repaired = []
    for a, b in zip(middle, v0, strict=True):
        quotient, remainder = divmod(a-multiplier*b, factor)
        require(not remainder, 'Integral polynomial repair')
        repaired.append(quotient)
    require(repaired == v1, 'Polynomial repair recovers Gaussian row')
    require(fmpz_mat([homogeneous_evaluate(row) for row in [v0, repaired, v2]]).rank() == 3,
            'Repaired evaluated independence')
    h = max(abs(int(c)) for row in family for f in row for c in f)
    if degree is None:
        checker.check('primitive degree-four rank-drop family', h == 9)
    else:
        require(raw_value(multiplier) == Fraction(1, 9**degree), 'Small raw evaluation')
        require(all(raw_value(a) == 9**degree*raw_value(b)
                    for a, b in zip(v0, middle, strict=True)), 'Primitive constant relation')
        # v0(q),v2(q) are independent, so this is the entire relation line.
        checker.check(f'defect-one family and cheap polynomial repair, degree={degree}', h <= 81)


def balanced_digits(checker):
    for degree in [*range(1, 65), 100, 128, 256]:
        coefficients = digit_coefficients(degree)
        require(coefficients[-1] != 0, 'Exact polynomial degree')
        require(max(abs(c) for c in coefficients) <= 32, 'Uniform coefficient height')
        require(sum(c*8**j*9**(degree-j) for j, c in enumerate(coefficients)) == 1,
                'Exact smallest nonzero rational numerator')
    checker.check('balanced rational-base examples through degree 256', True)


def edges(checker):
    for n in range(2, 17):
        family = edge_family(n)
        word = [1]+[0]*(3*n-2)
        degree = n*(3*n-1)//2-1
        for row in family:
            require(not any(residuals(row, word, n)), 'Symbolic Gaussian edge identity')
            require(max(f.degree() for f in row) <= degree, 'Quadratic edge degree')
        matrix = fmpz_mat([homogeneous_evaluate(row, degree) for row in family])
        require(matrix.rank() == n+1, 'Full edge specialization span')
        require(height(matrix) <= 2*9**(degree+n), 'Complete edge height bound')
        E, V = 68*n*n+46*n, 120*n*n+75*n+7
        checker.check(f'edge n={n}: paid margin >7n^2',
                      10*9**(degree+n)*3**E*2**(7*n*n) < 2**V)
        checker.check(f'quinary full prefix already exceeds precision n={n}', 5**E > 2**V)


def corners(checker):
    for n in (4, 6, 8, 10):
        for width in range(1, n//2+1):
            result = corner_family(n, width)
            checker.check(f'whole corner correction n={n} width={width}',
                          result['paid_integer_test'])


def macro_controls(checker):
    def affine(word, multiplier):
        a, b = 1, 0
        for j, bit in enumerate(word):
            if bit == '1':
                a, b = multiplier*a, multiplier*b+2**j
        return a, b, 2**len(word)

    words = ('1101110', '1110110')
    require([affine(w, 3) for w in words] == [(243, 287, 128), (243, 251, 128)],
            'Literal ternary GE_bin macro maps')
    require([affine(w, 5) for w in words] == [(3125, 1187, 128), (3125, 1087, 128)],
            'Literal quinary macro maps')
    require([3*affine(w, 5)[1]+128-3125 for w in words] == [564, 264],
            'Quinary coordinate deposits with no omitted prefix')
    for word, first in zip(words, (91, 39), strict=True):
        x = first
        for bit in word:
            require(x % 2 == int(bit), 'Positive ordinary literal branch')
            x = (3*x+1)//2 if x % 2 else x//2
        a, b, denominator = affine(word, 3)
        require(denominator*x == a*first+b, 'Complete seven-step endpoint')
    checker.check('GE_bin literal coefficients and quinary support price',
                  243 > 128 and 243**2 < 128**3 < 3125**2)


def canonical_witness(checker):
    with gzip.open(HERE/'assets/canonical_13_tm.json.gz', 'rt') as stream:
        data = json.load(stream)
    n, word = data['n'], data['word']
    require(n == 13 and word == [j.bit_count() % 2 for j in range(6*n+1, 9*n)],
            'Same absolute Thue--Morse word at order thirteen')
    family = [[fmpz_poly(cs) for cs in row] for row in data['polynomial_coefficients']]
    pivots = data['pivots']
    require(len(family) == len(pivots) == n+1, 'Complete canonical row family')
    for i, (row, (pivot, degree)) in enumerate(zip(family, pivots, strict=True)):
        require(len(row) == 2*n+1, 'Whole canonical row')
        require(not any(residuals(row, word, n)), 'Exact reconstructed polynomial equations')
        require(gcd(*(int(c) for f in row for c in f)) == 1, 'Primitive integer coefficient row')
        require(max(f.degree() for f in row) == degree, 'Canonical row degree')
        require(row[pivot].degree() == degree and row[pivot][degree] > 0,
                'Positive pivot normalization before dividing the leading coefficient')
        require(all(row[j].degree() < degree for j in range(pivot+1, 2*n+1)),
                'Rightmost leading position')
        require(all(family[j][pivot].degree() < degree for j in range(n+1) if j != i),
                'Off-pivot Popov inequalities')
    degrees, _, _ = polynomial_kernel(word, n)
    require(sorted(d for _, d in pivots) == degrees, 'Exact modular degree comparison')
    # Row-reduced rational candidates give the lower filtered dimensions.
    # Reduction modulo this prime gives the matching upper dimensions for
    # every cutoff. Therefore the rational candidates form the full module.
    raw = fmpz_mat([homogeneous_evaluate(row) for row in family])
    reduced = fmpz_mat([[int(x) for x in row] for row in data['reduced_basis']])
    require(raw.rank() == reduced.rank() == n+1, 'Full canonical evaluated rank')
    require(not any((integer_matrix(word, n)*raw.transpose()).entries()),
            'Canonical family in original kernel')
    require(row_lattice(raw) == row_lattice(reduced), 'Exact reduced image lattice')
    require(raw.lll() == reduced, 'Retained specified reduction output')
    full = saturated_kernel(integer_matrix(word, n))
    index = int(data['index_hex'], 16)
    require(int((raw*raw.transpose()).det()) == index*index*int((full*full.transpose()).det()),
            'Complete canonical image index')
    H = height(reduced)
    require(H == int(data['height']) and not data['paid'], 'Exact retained output height')
    E, V = 68*n*n+46*n, 120*n*n+75*n+7
    checker.check('canonical n=13 output fails by >70 bits; no last-minimum lower bound',
                  5*H*3**E > 2**(V+70) and index > 2**23232)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        for path in sorted((HERE/'assets').glob('joint_*.json')):
            joint_witness(checker, path)
        index_witnesses(checker)
        balanced_digits(checker)
        defect_family(checker)
        for degree in (16, 64, 128):
            defect_family(checker, degree)
        edges(checker)
        corners(checker)
        macro_controls(checker)
        canonical_witness(checker)
    except Exception as error:
        checker.check('exact evidence completed', False, repr(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
