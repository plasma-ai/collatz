"""Finite arithmetic for bounded rank defect and padded short supply."""

from fractions import Fraction
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat, nmod_mat

from tools import Checker, evidence_parser


CORE_PATH = Path(__file__).resolve().parents[2] / 'L3000_aligned_hankel_lattice/evidence/util/core.py'
SPEC = spec_from_file_location('padded_three_phase_core', CORE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('cannot load the retained pencil constructor')
CORE = module_from_spec(SPEC)
SPEC.loader.exec_module(CORE)


def valuation(value):
    if not value:
        return None
    return CORE.v2(value.numerator)-CORE.v2(value.denominator)


def boundary(m, a):
    return int(a % 3 == 0)+int(m % 3 == (a+1) % 3)


@lru_cache(None)
def homogeneous(m, a, multiplier):
    q = fmpq(multiplier, 2)
    h = fmpq_mat([[q**CORE.phi(i+j+a) for j in range(m)] for i in range(m)]).det()
    return h*q**(-sum(CORE.phi(2*i+a) for i in range(m)))


def check_homogeneous(checker, quick):
    for multiplier in (3, 5):
        q = fmpq(multiplier, 2)
        for m in range(8, 13 if quick else 17):
            for a in range(3):
                value = homogeneous(m, a, multiplier)
                label = f'm={m},a={a},A={multiplier}'
                checker.check(f'homogeneous boundary valuation {label}',
                              value != 0 and valuation(value) == boundary(m, a))
                checker.check(f'normalized shift periodicity {label}',
                              homogeneous(m, a+3, multiplier) == value)
                if m < 10:
                    continue
                d = sum((2*i+a+1) % 3 == 0 for i in range(m-1))
                left = value*homogeneous(m-2, a+2, multiplier)
                first = homogeneous(m-1, a, multiplier)*homogeneous(m-1, a+2, multiplier)
                second = q**(-d)*homogeneous(m-1, a+1, multiplier)**2
                checker.check(f'exact condensation identity {label}', left == first-second)
                checker.check(f'strict condensation valuation {label}',
                              valuation(first) <= 2 < 3 <= valuation(second))


@lru_cache(None)
def levels(r):
    result = []
    level = 1
    while len(result) < r:
        result.extend([level]*(1 if level % 3 == 0 else 3))
        level += 1
    return tuple(result[:r])


@lru_cache(None)
def packet_bound(r, a):
    return Fraction(2*r*(r+a))+sum(
        2*(level-1)+CORE.phi(level)-(Fraction(2, 3) if level % 3 else 0)
        +Fraction((2*(r-1-i)+a)*level, 3)
        for i, level in enumerate(levels(r)))


def gamma(n, a, k):
    return packet_bound(n, a)-packet_bound(n-k, a)+sum(
        CORE.phi(2*i+a) for i in range(n-k, n))


def check_profile(checker):
    for n in (126, 140, 210):
        for k in sorted({8, min(n//3, n-113), n-113}):
            for a in (0, 8, n//2, n-1):
                r = n-k
                mixed = gamma(n, a+1, k+1)-gamma(n, a+1, k)-gamma(n, a, k+1)+gamma(n, a, k)
                expected = 2+Fraction(levels(r)[-1], 3)+(2*r-1+a+2)//3
                checker.check(f'exact mixed difference n={n},a={a},k={k}', mixed == expected)
                checker.check(f'strict corrected Monge margin n={n},a={a},k={k}',
                              mixed >= Fraction(232, 3) > Fraction(64, 3))
    t = fmpq_poly([0, 1])
    r = 1-t
    tail = fmpq(17, 294)*(1-r**3)+t*fmpq(1, 14)*(1-r**2)
    homogeneous_integral = (4*(1-r**3)/3+2*t*(1-r**2)+t*t*(1-r))/6
    g = tail+homogeneous_integral
    checker.check('independent leading-profile expansion',
                  g == fmpq_poly([0, fmpq(247, 294), fmpq(-3, 98), fmpq(37, 882)]))
    integral = sum(g[j]/(j+1) for j in range(len(g)))
    checker.check('exact integrated volume saving', integral == fmpq(1483, 3528))
    uniform = fmpq(17, 294)*(1-r**3)+fmpq(1, 14)*(1-r**2)+(4*(1-r**3)/3+2*(1-r**2)+(1-r))/6
    checker.check('uniform leading jet profile',
                  uniform == fmpq_poly([0, fmpq(89, 49), fmpq(-61, 49), fmpq(247, 882)]))
    gap = (1-t)*uniform(1)+t*uniform-integral
    bernstein = [sum(gap[j]*fmpq(comb(k, j), comb(4, j)) for j in range(k+1)) for k in range(5)]
    checker.check('positive many-vector obstruction',
                  bernstein == [fmpq(x, 3528) for x in (1521, 770, 1087, 1374, 1521)])
    checker.check('degree-projection deficit',
                  sum(uniform[j]/(j+1) for j in range(len(uniform)))-integral == fmpq(1, 7))
    derivative = uniform.derivative()
    checker.check('monotonic degree-projection requirement',
                  [sum(derivative[j]*fmpq(comb(k, j), comb(2, j)) for j in range(k+1))
                   for k in range(3)] == [fmpq(89, 49), fmpq(4, 7), fmpq(1, 6)])


def check_padded(n, multiplier, sign, checker):
    inputs, valuations = [], []
    for a in range(n+1):
        cs, denominator, content = CORE.coefficients(n, a, multiplier, sign)
        if n >= 8:
            excess = CORE.v2(content)-CORE.v2(denominator)+sum(CORE.phi(2*i+a) for i in range(n))
            checker.check(f'raw coefficient content near leading term n={n},a={a}', 0 <= excess <= 2)
        inputs.append(cs+[0]*(n+1-len(cs)))
        valuations.append(CORE.raw_value(n, a)+CORE.v2(denominator)-CORE.v2(content))
    precision = max(valuations)
    rows = [[c << (precision-v) for c in row] for row, v in zip(inputs, valuations)]
    rows.extend([[(1 << precision) if j == k else 0 for j in range(n+1)] for k in range(n+1)])
    generators = fmpz_mat(rows)
    hermite, transformation = generators.hnf(transform=True)
    label = f'n={n},A={multiplier},eta={sign}'
    checker.check(f'exact Hermite transformation {label}',
                  transformation*generators == hermite and abs(transformation.det()) == 1)
    basis_rows = [[int(hermite[i, j]) for j in range(n+1)] for i in range(2*(n+1))
                  if any(hermite[i, j] for j in range(n+1))]
    basis = fmpz_mat(basis_rows)
    checker.check(f'padded full rank {label}', len(basis_rows) == n+1 and basis.rank() == n+1)
    determinant = abs(int(basis.det()))
    checker.check(f'padded index is a power of two {label}',
                  determinant != 0 and determinant == 1 << CORE.v2(determinant))
    reduced, transformation = basis.lll(transform=True)
    checker.check(f'exact lattice reduction {label}',
                  transformation*basis == reduced and abs(transformation.det()) == 1)
    candidates = sorted([[int(reduced[i, j]) for j in range(n+1)] for i in range(n+1)],
                        key=lambda row: sum(abs(c) for c in row))[:2]
    checker.check(f'two independent rows {label}', fmpz_mat(candidates).rank() == 2)
    heights = [sum(abs(c) for c in row).bit_length() for row in candidates]
    checker.check(f'finite short supply {label}', max(heights) < precision)
    modulus = 1 << (precision+4*n*n+256)
    rho = CORE.seed(precision+4*n*n+256, multiplier, sign)
    for index, row in enumerate(candidates):
        for k in range(n+1):
            value = CORE.evaluate([comb(j, k)*row[j] for j in range(k, n+1)], rho, modulus)
            measured = modulus.bit_length()-1 if not value else CORE.v2(value)
            checker.check(f'padded jet bound {label},row={index},k={k}',
                          measured >= max(0, precision-gamma(n, n, k)))
    residues = nmod_mat([[int(reduced[i, j]) % 3 for j in range(n+1)] for i in range(n+1)], 3)
    solution = nmod_mat([[1]+[0]*n], 3)*residues.inv()
    coefficients = [(-1 if int(solution[0, i]) == 2 else int(solution[0, i])) for i in range(n+1)]
    representative = [sum(c*int(reduced[i, j]) for i, c in enumerate(coefficients)) for j in range(n+1)]
    checker.check(f'constant residue representative {label}',
                  [c % 3 for c in representative] == [1]+[0]*n)
    height = sum(abs(c) for c in representative).bit_length()
    checker.check(f'finite constant-coset height {label}', height <= (270 if n == 7 else 1652))
    checker.check(f'same-bank constant-coset divisibility {label}',
                  CORE.evaluate(representative, rho, modulus) % (1 << precision) == 0)
    print(f'Padded {label}: V={precision}, index exponent={CORE.v2(determinant)}, heights={heights}',
          flush=True)
    print(f'Constant residue representative {label}: norm-log bound={height}', flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_homogeneous(checker, args.quick)
    check_profile(checker)
    print('Homogeneous bases, condensation and profile checks complete.', flush=True)
    for multiplier, sign in ((3, 1), (3, -1), (5, 1), (5, -1)):
        check_padded(7, multiplier, sign, checker)
    if not args.quick:
        check_padded(14, 3, 1, checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
