"""Exact tests for nonperiodic aligned affine-product short supply."""

from fractions import Fraction
from itertools import permutations
from math import comb

from flint import fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser


def v2(value):
    value = abs(int(value))
    if not value:
        raise ArithmeticError('finite valuation requested at zero')
    return (value & -value).bit_length()-1


def samples(length, spacing, multiplier, sign, bank_slope, bank_constant, checker):
    bank = 1
    state, slope, constant, time = bank_slope*bank+bank_constant, bank_slope, bank_constant, 0
    eligible, result = 64, []
    while len(result) < length:
        if state % 2 and time >= eligible:
            checker.check('same-bank affine cocycle', slope*bank+constant == (1 << time)*state)
            checker.check('odd slope and exact sample valuation', slope % 2 == 1 and v2(slope*bank+constant) == time)
            result.append((slope, constant, time))
            eligible = time+spacing
        if state % 2:
            state = (multiplier*state+sign)//2
            slope, constant = multiplier*slope, multiplier*constant+sign*(1 << time)
        else:
            state //= 2
        time += 1
    return result


def products(n, m, data):
    polynomials, values = [], []
    for r in range(m):
        high = data[n-1+r]
        polynomial = fmpz_poly([high[1], high[0]])**(n-r)
        value = (n-r)*high[2]
        if r:
            low = data[r-1]
            polynomial *= fmpz_poly([low[1], low[0]])**r
            value += r*low[2]
        polynomials.append(polynomial)
        values.append(value)
    precision = max(values)
    rows = [[int(polynomial[j]) << (precision-value) for j in range(n+1)]
            for polynomial, value in zip(polynomials, values)]
    return precision, rows


def hasse(row, bank, order):
    return sum(comb(j, order)*row[j]*bank**(j-order) for j in range(order, len(row)))


def minor_test(n, m, data, checker, bank=1):
    precision, rows = products(n, m, data)
    clocks = [row[2] for row in data]
    bound = n.bit_length()-1
    checker.check('spaced clocks', all(b-a >= 2*bound+1 for a, b in zip(clocks, clocks[1:])))
    checker.check('clock ratio', all(3*b <= 5*a for a, b in zip(clocks, clocks[1:])))
    first = n-2*m+2
    columns = list(range(first, first+m))
    matrix = [[hasse(row, bank, k) for k in columns] for row in rows]
    predicted = [[precision-k*clocks[n-1+r]+v2(comb(n-r, k)) for k in columns] for r in range(m)]
    checker.check('exact Taylor matrix entries',
                  all(matrix[r][j] and v2(matrix[r][j]) == predicted[r][j] for r in range(m) for j in range(m)))
    diagonal = sum(predicted[r][r] for r in range(m))
    costs = [sum(predicted[r][permutation[r]] for r in range(m)) for permutation in permutations(range(m))]
    checker.check('unique least assignment', min(costs) == diagonal and costs.count(diagonal) == 1)
    determinant = int(fmpz_mat(matrix).det())
    checker.check('exact nonzero Taylor minor', determinant != 0 and v2(determinant) == diagonal)
    saving = sum((first+r)*clocks[n-1+r] for r in range(m))
    correction = sum(v2(comb(n-r, first+r)) for r in range(m))
    checker.check('exact minor index expression', diagonal == m*precision-saving+correction)
    return precision, rows, (n+1)*precision-saving+correction, clocks[-1]


def lattice_test(n, m, data, checker, bank=1, cyclic=True):
    precision, rows, index_bound, last_clock = minor_test(n, m, data, checker, bank)
    rows += [[(1 << precision) if j == k else 0 for j in range(n+1)] for k in range(n+1)]
    generators = fmpz_mat(rows)
    hermite, transform = generators.hnf(transform=True)
    checker.check('exact padded Hermite transformation',
                  transform*generators == hermite and abs(transform.det()) == 1)
    basis_rows = [[int(hermite[i, j]) for j in range(n+1)] for i in range(hermite.nrows())
                  if any(hermite[i, j] for j in range(n+1))]
    basis = fmpz_mat(basis_rows)
    checker.check('padded full rank', len(basis_rows) == n+1 and basis.rank() == n+1)
    determinant = abs(int(basis.det()))
    checker.check('padded dyadic index', determinant == 1 << v2(determinant))
    checker.check('minor bounds actual index', v2(determinant) <= index_bound)
    reduced, transform = basis.lll(transform=True)
    checker.check('exact reduced basis transformation',
                  transform*basis == reduced and abs(transform.det()) == 1)
    short = sorted([[int(reduced[i, j]) for j in range(n+1)] for i in range(n+1)],
                   key=lambda row: sum(abs(c) for c in row))[:2]
    checker.check('two independent returned rows', fmpz_mat(short).rank() == 2)
    heights = []
    for row in short:
        norm = sum(abs(c) for c in row)
        heights.append(norm.bit_length())
        checker.check('finite first-jet height margin', n*norm < 1 << (precision-last_clock))
        if cyclic:
            checker.check('cyclic value root retained', hasse(row, bank, 0) == 0)
            checker.check('cyclic first-derivative root retained', hasse(row, bank, 1) == 0)
            checker.check('explicit common double factor', not (fmpz_poly(row) % fmpz_poly([bank*bank, -2*bank, 1])))
        for k in range(n+1):
            value = hasse(row, bank, k)
            checker.check('all-order cyclic jet bound', not value or v2(value) >= max(0, precision-k*last_clock))
    common = fmpz_poly(short[0]).gcd(fmpz_poly(short[1]))
    return dict(V=precision, U=last_clock, index_exponent=v2(determinant), height_bounds=heights,
                common_gcd_degree=common.degree())


def formal_samples(depth, length, spacing):
    slope, constant, time, eligible, result = 3**depth(0), -1, 0, 64, []
    j = 1
    while len(result) < length:
        time += 1
        for _ in range(depth(j)):
            if time >= eligible:
                result.append((slope, constant, time))
                eligible = time+spacing
                if len(result) == length:
                    break
            slope, constant = 3*slope, 3*constant+(1 << time)
            time += 1
        j += 1
    return result


def formal_seed(depth, precision):
    modulus = 1 << precision
    total_odd, clock, offset, j = 0, 0, 0, 0
    while clock < precision:
        offset = (pow(3, depth(j), modulus)*offset+(1 << clock)) % modulus
        total_odd += depth(j)
        j += 1
        clock += 1+depth(j)
    return -offset*pow(pow(3, total_odd, modulus), -1, modulus) % modulus


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for n in range(1, 129):
        checker.check(f'binomial valuation bound n={n}',
                      max(v2(comb(n, k)) for k in range(n+1)) <= n.bit_length()-1)
    geometric = sum(Fraction(3, 5)**j for j in range(6))
    checker.check('exact geometric sum', geometric == Fraction(7448, 3125))
    checker.check('exact short-supply surplus', Fraction(54, 64)*geometric-2 == Fraction(137, 12500))
    checker.check('integer certificate for clock ratio', 3**3 < 2**5)
    checker.check('integer certificate for norm constant', 130**64 * 2**36 < 2**512)
    irregular = []
    for j in range(19):
        clock = 1024+20*j+j*j//7+j.bit_count()
        slope = 3**(j*j+3*j+1)
        irregular.append((slope, (2*j+1)*(1 << clock)-7*slope, clock))
    minor_test(16, 4, irregular, checker, bank=7)
    print('Irregular affine fixture: degree-16 Taylor minor checked.', flush=True)
    controls = [('seed-seven bank', 3, 1, 27, -1), ('minus fixed point', 3, -1, 1, 0),
                ('multiplier-five cycle', 5, 1, 1, 0)]
    for index, (label, multiplier, sign, slope, constant) in enumerate(controls):
        if not args.quick or index == 0:
            data = samples(69, 13, multiplier, sign, slope, constant, checker)
            minor_test(64, 6, data, checker)
            print(f'{label}: degree-64 Taylor minor checked', flush=True)
        data = samples(14, 7, multiplier, sign, slope, constant, checker)
        result = lattice_test(12, 3, data, checker)
        print(f'{label}: {result}', flush=True)
    for label, depth in [('three-phase tape', lambda j: 1+(j+2)//3),
                         ('binary-parity depth perturbation', lambda j: 1+j+j.bit_count() % 2)]:
        data = formal_samples(depth, 14, 7)
        precision, _ = products(12, 3, data)
        rho = formal_seed(depth, precision+256)
        checker.check('one compatible formal bank', all(v2(a*rho+b) == t for a, b, t in data))
        result = lattice_test(12, 3, data, checker, bank=rho, cyclic=False)
        print(f'{label}: {result}; no integer realizer asserted', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
