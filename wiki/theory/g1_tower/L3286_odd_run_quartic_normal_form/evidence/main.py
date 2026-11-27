"""Exact odd-run Vandermonde lattices and their same-bank controls."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path

from flint import fmpq_mat, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser


ROOT = next(parent for parent in Path(__file__).resolve().parents
            if (parent / 'pyproject.toml').is_file())
SPEC = spec_from_file_location(
    'odd_run_product_core',
    ROOT / 'wiki/theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence/main.py')
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('cannot load the affine cocycle constructor')
CORE = module_from_spec(SPEC)
SPEC.loader.exec_module(CORE)


def integral(matrix):
    return all(entry.denominator == 1 for entry in matrix.entries())


def window(n, s, slope, constant, bank, multiplier, sign, checker, label,
           repeated=None):
    U, V = s+n, n*(s+n)
    D = comb(n+1, 3)+sum(CORE.v2(comb(n, k)) for k in range(n+1))
    value = slope*bank+constant
    if isinstance(value, Fraction):
        depth = None if value == 0 else CORE.v2(value.numerator)-CORE.v2(value.denominator)
    else:
        depth = None if value == 0 else CORE.v2(value)
    checker.check(f'odd-run disc hypothesis {label}',
                  slope % 2 == 1 and (depth is None or depth >= U+1))
    F = fmpz_poly([constant, slope])
    polynomials = [(1 << (n*(n-r)))*(multiplier**r*F-sign*(1 << (s+r)))**n
                   for r in range(n+1)]
    raw = fmpz_mat([[int(poly[k]) for k in range(n+1)] for poly in polynomials])
    determinant = int(raw.det())
    box_exponent = n*(n+1)*U//2
    checker.check(f'exact unpadded Vandermonde valuation {label}',
                  determinant != 0 and CORE.v2(determinant) == box_exponent+D)
    generators = fmpz_mat([[int(raw[i,j]) for j in range(n+1)] for i in range(n+1)]
                         + [[(1 << V) if i == j else 0 for j in range(n+1)]
                            for i in range(n+1)])
    hermite, transform = generators.hnf(transform=True)
    checker.check(f'exact Hermite transformation {label}',
                  transform*generators == hermite and abs(transform.det()) == 1)
    basis = fmpz_mat([[int(hermite[i,j]) for j in range(n+1)]
                     for i in range(hermite.nrows())
                     if any(hermite[i,j] for j in range(n+1))])
    det = abs(int(basis.det()))
    exponent = CORE.v2(det)
    checker.check(f'bounded dyadic defect {label}',
                  det == 1 << exponent and box_exponent <= exponent <= box_exponent+D)
    if isinstance(bank, Fraction):
        N = bank.numerator*pow(bank.denominator, -1, 1 << U) % (1 << U)
    else:
        N = bank % (1 << U)
    for i in range(n+1):
        row = [int(basis[i,j]) for j in range(n+1)]
        for k in range(n+1):
            jet = CORE.hasse(row, N, k)
            checker.check(f'box containment {label},row={i},jet={k}',
                          jet == 0 or CORE.v2(jet) >= V-k*U)
    x = fmpz_poly([-N, 1])
    box = fmpz_mat([[int(((1 << (V-k*U))*x**k)[j]) for j in range(n+1)]
                    for k in range(n+1)])
    checker.check(f'exact integer Taylor box determinant {label}',
                  abs(int(box.det())) == 1 << box_exponent)
    checker.check(f'reverse containment with bounded factor {label}',
                  integral((1 << D)*fmpq_mat(box)*fmpq_mat(basis).inv()))
    if n != 4:
        return None
    reduced, transform = basis.lll(transform=True)
    checker.check(f'exact quartic reduction {label}',
                  transform*basis == reduced and abs(transform.det()) == 1)
    rows = sorted([[int(reduced[i,j]) for j in range(5)] for i in range(5)],
                  key=lambda row: sum(map(abs, row)))[:2]
    checker.check(f'quartic independence {label}', fmpz_mat(rows).rank() == 2)
    for row in rows:
        checker.check(f'quartic norm bound {label}',
                      sum(map(abs, row))**2 <= 1 << (5*U+16))
        if repeated is not None:
            checker.check(f'repeated root retained {label}',
                          not (fmpz_poly(row) % repeated**2))
    common = fmpz_poly(rows[0]).gcd(fmpz_poly(rows[1]))
    checker.check(f'common divisor has degree at most three {label}', common.degree() <= 3)
    repeated_part = common.gcd(common.derivative())
    if repeated_part.degree() > 0:
        radical = repeated_part // repeated_part.gcd(repeated_part.derivative())
        checker.check(f'repeated factor is rational linear {label}', radical.degree() == 1)
    print(f'{label}: U={U}, defect={exponent-box_exponent}, '
          f'heights={[sum(map(abs,row)).bit_length() for row in rows]}, '
          f'common degree={common.degree()}', flush=True)
    return rows


def formal_windows(depth, count):
    slope, constant, time, j = 3**depth(0), -1, 0, 1
    result = []
    while len(result) < count:
        time += 1
        if depth(j) >= 5 and time >= 64:
            result.append((time, slope, constant+ (1 << time)))
        for _ in range(depth(j)):
            slope, constant = 3*slope, 3*constant+(1 << time)
            time += 1
        j += 1
    return result


def positive_quadratic(s, slope, constant, bank, multiplier, sign, checker, label):
    U, V = s+2, 2*(s+2)
    if isinstance(bank, Fraction):
        N = bank.numerator*pow(bank.denominator, -1, 1 << U) % (1 << U)
    else:
        N = bank % (1 << U)
    first, second = [-N, 1], [1 << U, 0]
    def squared(row):
        return sum(c*c for c in row)
    while True:
        if squared(second) < squared(first):
            first, second = second, first
        norm = squared(first)
        dot = sum(a*b for a,b in zip(first,second))
        quotient = (2*dot+norm)//(2*norm)
        if quotient == 0:
            break
        second = [b-quotient*a for a,b in zip(first,second)]
    determinant = first[0]*second[1]-first[1]*second[0]
    checker.check(f'Gauss basis exact determinant {label}', abs(determinant) == 1 << U)
    checker.check(f'Gauss reduction inequalities {label}',
                  squared(first) <= squared(second)
                  and 2*abs(sum(a*b for a,b in zip(first,second))) <= squared(first))
    checker.check(f'linear congruence basis {label}',
                  all((row[0]+row[1]*N) % (1 << U) == 0 for row in (first,second)))
    Q = 4*(fmpz_poly(first)**2+fmpz_poly(second)**2)
    norm = sum(abs(int(c)) for c in Q)
    checker.check(f'positive quadratic discriminant {label}',
                  Q[2] > 0 and int(Q[1]**2-4*Q[0]*Q[2]) == -(1 << (2*U+6)))
    checker.check(f'positive quadratic exact norm bound {label}',
                  norm*squared(first) <= 1 << (2*U+5))
    checker.check(f'positive quadratic value divisibility {label}', int(Q(N)) % (1 << V) == 0)
    F = fmpz_poly([constant,slope])
    raw = [(1 << (2*(2-r)))*(multiplier**r*F-sign*(1 << (s+r)))**2 for r in range(3)]
    generators = fmpz_mat([[int(p[j]) for j in range(3)] for p in raw]
                         + [[(1 << V) if i == j else 0 for j in range(3)] for i in range(3)])
    hermite, transform = generators.hnf(transform=True)
    checker.check(f'quadratic exact Hermite transformation {label}',
                  transform*generators == hermite and abs(transform.det()) == 1)
    basis = fmpz_mat([[int(hermite[i,j]) for j in range(3)] for i in range(6)
                     if any(hermite[i,j] for j in range(3))])
    checker.check(f'positive quadratic actual membership {label}',
                  integral(fmpq_mat([[int(Q[j]) for j in range(3)]])*fmpq_mat(basis).inv()))
    print(f'Positive quadratic {label}: U={U}, '
          f'shortest squared-length bits={squared(first).bit_length()}, '
          f'value margin lower bound={V-norm.bit_length()}', flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for n in range(1, 5 if args.quick else 8):
        for multiplier, sign, s, slope, bank in ((3, 1, 0, 1, 7),
                                                (3, -1, 5, 27, 1),
                                                (5, 1, 11, 125, 3),
                                                (5, -1, 19, 15, 11)):
            constant = -slope*bank+3*(1 << (s+n+1))
            window(n, s, slope, constant, bank, multiplier, sign, checker,
                   f'fixture n={n},a={multiplier},sign={sign},s={s}')
    for s in (32, 64, 128):
        # Actual 3x-1 fixed point from the original chart x_0=M.
        window(4, s, 3**s, -3**s, 1, 3, -1, checker,
               f'minus fixed point s={s}', repeated=fmpz_poly([-1, 1]))
        window(4, s, 3, 1, Fraction(-1, 3), 3, 1, checker,
               f'rational center s={s}', repeated=fmpz_poly([1, 3]))
        positive_quadratic(s, 3**s, -3**s, 1, 3, -1, checker,
                           f'minus fixed point s={s}')
        positive_quadratic(s, 3, 1, Fraction(-1, 3), 3, 1, checker,
                           f'rational center s={s}')
    # An actual positive multiplier-five prefix: 64 even steps, then at least
    # six odd steps from 21. Keep the original bank 21*2^64, not the local 21.
    s, bank = 64, 21*(1 << 64)
    state = bank
    for _ in range(s):
        checker.check('five-prefix even branch', state % 2 == 0)
        state //= 2
    for r in range(5):
        checker.check('five-prefix odd branch', state % 2 == 1)
        checker.check('five-prefix complete affine transport',
                      (5**r*(3*bank+(1 << s))-(1 << (s+r)))
                      == 3*(1 << (s+r))*state)
        state = (5*state+1)//2
    rows = window(4, s, 3, 1 << s, bank, 5, 1, checker,
                  'five finite positive prefix')
    positive_quadratic(s, 3, 1 << s, bank, 5, 1, checker,
                       'five finite positive prefix')
    for row in rows:
        value, derivative = CORE.hasse(row, bank, 0), CORE.hasse(row, bank, 1)
        checker.check('large bank evaluation bound',
                      abs(value) <= sum(map(abs,row))*bank**4
                      and abs(derivative) <= 4*sum(map(abs,row))*bank**3)
    # Keep the original seed-seven control in its existing aligned family.
    data = CORE.samples(14, 7, 3, 1, 27, -1, checker)
    CORE.lattice_test(12, 3, data, checker, bank=1, cyclic=True)
    seen, state, maximum = set(), 26, 0
    while state not in seen:
        seen.add(state)
        if state % 2:
            maximum = max(maximum, CORE.v2(state+1))
        state = (3*state+1)//2 if state % 2 else state//2
    checker.check('seed seven has no eligible late quartic run', maximum == 1)
    for label, depth in [('three-phase', lambda j: 1+(j+2)//3),
                         ('automatic', lambda j: 1+j+j.bit_count() % 2)]:
        data = formal_windows(depth, 6)
        precision = 4*(data[-1][0]+4)+256
        rho = CORE.formal_seed(depth, precision)
        union = []
        common = None
        for index, (s, slope, constant) in enumerate(data):
            rows = window(4, s, slope, constant, rho, 3, 1, checker,
                          f'formal {label} window={index}')
            positive_quadratic(s, slope, constant, rho, 3, 1, checker,
                               f'formal {label} window={index}')
            union.extend(rows)
            for row in rows:
                poly = fmpz_poly(row)
                common = poly if common is None else common.gcd(poly)
        checker.check(f'formal finite union has squarefree gcd {label}',
                      common.gcd(common.derivative()).degree() == 0)
        print(f'Formal {label}: union rank={fmpz_mat(union).rank()}, '
              f'common degree={common.degree()}; no integer realizer asserted.', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
