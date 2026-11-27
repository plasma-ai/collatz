"""Finite-contact and fully paid block-dictionary first tests."""
import os
for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
import importlib.util
import json
import math
from pathlib import Path

import flint

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CFPATH = HERE.parents[1] / 'L11238_adjacent_convergent_tower_price/evidence/main.py'
spec = importlib.util.spec_from_file_location('adjacent_evidence', CFPATH)
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)
P, Q, R = 243, 128, 115


def need(test, message):
    if not test:
        raise ValueError(message)


def v2(x):
    need(x != 0, 'valuation of a nonzero integer')
    return (abs(x) & -abs(x)).bit_length() - 1



def ceil_root(n, degree):
    lo, hi = 0, 1
    while hi ** degree < n:
        hi *= 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid ** degree >= n:
            hi = mid
        else:
            lo = mid
    return hi


def homogeneous(coeff, numerator, denominator, degree):
    """denominator^degree * polynomial(numerator/denominator), exactly."""
    result = 0
    num_power = 1
    for i, value in enumerate(coeff):
        result += int(value) * num_power * denominator ** (degree - i)
        num_power *= numerator
    return result


def matrix_for_types(types, count, degree, excess):
    # The final all-ones row imposes b(1)=0. The omitted indicator then
    # has all its high coefficients zero because sum f_j=1/(1-z).
    return [[int(types[n - k] == j) for k in range(degree + 1)]
            for j in range(count - 1) for n in range(degree, degree + excess)] + [[1] * (degree + 1)]


def common_pair(types, count, degree, excess, supplied):
    matrix = matrix_for_types(types, count, degree, excess)
    nu, constraints = degree + 1, (count - 1) * excess + 1
    need(constraints < nu, 'strictly rectangular paid system')
    box = ceil_root((3 * nu) ** constraints, nu - constraints)
    need((box + 1) ** nu > (nu * box + 1) ** constraints,
         'exact finite pigeonhole count')
    b = list(supplied)
    need(len(b) == nu and any(b), 'complete supplied integer denominator')
    need(all(sum(a * z for a, z in zip(row, b)) == 0 for row in matrix),
         'all common denominator equations')
    g = math.gcd(*b)
    b = [value // g for value in b]
    need(sum(map(abs, b)) <= nu * box, 'selected row meets the proved box ceiling')
    a = [[-sum(b[k] * int(types[n - k] == j) for k in range(n + 1))
          for n in range(degree)] for j in range(count)]
    shift = next(i for i, value in enumerate(b) if value)
    need(all(not any(row[:shift]) for row in a), 'common zero-order removal')
    b = b[shift:]
    a = [row[shift:] for row in a]
    d, contact = degree - shift, degree + excess - shift
    need(d >= 1 and b[0] and sum(b) == 0, 'nonzero constant and rational relation')
    for j in range(count):
        residual = [(a[j][n] if n < len(a[j]) else 0) +
                    sum(b[k] * int(types[n - k] == j) for k in range(min(n, d) + 1))
                    for n in range(contact)]
        need(not any(residual), 'all dictionary streams have paid contact')
    return dict(b=b, a=a, d=d, contact=contact, initial_d=degree,
                excess=excess, removed=shift, H=sum(map(abs, b)),
                H_ceiling=nu * box, rank=flint.fmpq_mat(matrix).rank(),
                constraints=constraints, variables=nu)



def native_check(eta, t0):
    t, endpoints = t0, {}
    for i, e in enumerate(eta):
        value = P * t - (17 + e) // 2
        need(value % Q == 0, 'every endpoint integral at the unchanged original')
        t = value // Q
        need(t > 0, 'positive ordinary native endpoint')
        endpoints[i + 1] = t
    return endpoints


def dictionary_case(case):
    count, block, degree, excess, prefix = [case[k] for k in ('count', 'block', 'degree', 'excess', 'prefix')]
    types = case['types']
    patterns = [[1 if bit == '1' else -1 for bit in word] for word in case['patterns']]
    need(len(patterns) == count and all(len(word) == block for word in patterns),
         'all patterns and all their coefficients supplied')
    need(all(set(word) <= {'0', '1'} for word in case['patterns'])
         and len(types) == degree + excess and all(0 <= j < count for j in types),
         'exact finite type domain')
    pair = common_pair(types, count, degree, excess, case['denominator'])
    d, contact, height = pair['d'], pair['contact'], pair['H']
    need((4 * height + 1) * Q ** block <= P ** block, 'uniform real root guard')
    eta = prefix + [e for j in types for e in patterns[j]]
    t0, modulus = cf.make_source(eta)
    m = len(prefix)
    bnum = homogeneous(pair['b'], Q ** block, P ** block, d)
    anum = [homogeneous(a, Q ** block, P ** block, d - 1) for a in pair['a']]
    pnum = [homogeneous(pattern, Q, P, block - 1) for pattern in patterns]
    prefix_num = homogeneous(prefix, Q, P, m - 1) if m else 0
    den_degree = m + block * d
    aa = 3105 * P ** m * bnum
    cc = (7263 * P ** m - 230 * P * prefix_num) * bnum + 230 * P * Q ** m * sum(a * b for a, b in zip(anum, pnum))
    # At the corresponding centered b-root the numerator is
    # (243/115)*prefix approximation. Keep the actual affine conversion.
    root_num = 269 * aa - 115 * cc
    root_den = 18 * aa
    need(root_den != 0 and 3 * abs(root_num) <= 4 * abs(root_den), 'real centered root lies in [-4/3,4/3]')
    full_content = math.gcd(aa, cc)
    sources = []
    for lift in (0, 1):
        t = t0 + lift * modulus
        x = 36 * t - 5
        endpoints = native_check(eta, t)
        length = m + block * contact
        value = aa * x + cc
        need(value != 0 and value % (2 * Q ** length) == 0, 'useful finite-contact physical conductor')
        ceiling = 9000 * height * (x + 1) * P ** den_degree
        need(abs(value) <= ceiling, 'all pattern, numerator, denominator and source costs paid')
        primitive = aa // full_content * x + cc // full_content
        precision = 1 + 7 * length - v2(full_content)
        need(primitive * full_content == value, 'entire affine content paid')
        need(precision < 0 or primitive % (1 << precision) == 0, 'primitive original precision')
        # Realize the proven lower bound without floating-point logarithms.
        need(2 * Q ** length <= ceiling, 'exact lower-bound inequality')
        sources.append(dict(lift=lift, original_bits=x.bit_length(), endpoint_bits=endpoints[length].bit_length(),
                            value_v2=v2(value), guaranteed_precision=precision))
    return dict(patterns=[''.join('1' if x == 1 else '0' for x in word) for word in patterns],
                types=types, prefix=prefix, block=block, count=count, pair=pair,
                full_content_v2=v2(full_content), denominator_degree=den_degree,
                source_parameters=sources, actual_gain=1 - math.log2(P / Q) * m +
                block * (7 * excess - math.log2(P / Q) * d) - math.log2(9000 * height))


def finite_contact_case():
    tails = json.loads((CFPATH.parent / 'assets/tails.json').read_text())
    row = cf.convergents(tails['delayed'])[0]
    need(row['d'] == 1 and row['next_d'] == 80 and row['contact'] == 80,
         'declared delayed contact')
    level, known, prefix = 6, 60, []
    # The actual native word is known only through 60 desubstituted letters.
    # Its later native digits may depart from the synthetic continuation.
    eta = prefix + cf.morph(tails['delayed'][:known], level)
    t0, modulus = cf.make_source(eta)
    aa, cc, actual_degree = cf.full_form(row, prefix, level)
    length = len(eta)
    report = []
    for lift in (0, 1):
        t = t0 + lift * modulus
        endpoints = native_check(eta, t)
        x = 36 * t - 5
        value = aa * x + cc
        need(value != 0 and value % (2 * Q ** length) == 0, 'contact capped by the actual block')
        need(abs(value) <= 8235 * sum(map(abs, row['b'])) * (x + 1) * P ** actual_degree,
             'finite-block complete source price')
        need(v2(value) < 1 + 7 * (len(prefix) + (1 << level) * row['contact']),
             'using the unacquired later contact would be false on this source')
        report.append(dict(lift=lift, source_bits=x.bit_length(), endpoint_bits=endpoints[length].bit_length(),
                           value_v2=v2(value), actual_conductor=1 + 7 * length,
                           false_uncapped_conductor=1 + 7 * (len(prefix) + (1 << level) * row['contact'])))
    return dict(prefix=prefix, level=level, supplied_letters=known, D=2,
                pair=row, source_parameters=report)


def rank_failure():
    types = list(range(9))
    matrix = matrix_for_types(types, 9, 8, 1)
    need(abs(int(flint.fmpz_mat(matrix).det())) == 1, 'nine-pattern common system has no kernel')
    patterns = [[-1] * 8] + [[1 if i == j else -1 for i in range(8)] for j in range(8)]
    eta = [e for j in types for e in patterns[j]]
    t0, modulus = cf.make_source(eta)
    native_check(eta, t0)
    # Affine independence means no seven-direction block compression exists.
    aug = flint.fmpq_mat([[1] + row for row in patterns])
    need(aug.rank() == 9, 'eight genuinely independent affine block directions')
    need(P ** 8 > Q ** 9, 'alpha*8 > 7, so generic eight-stream budget has no margin')
    return dict(types=types, patterns=patterns, denominator_degree=8, excess=1,
                determinant=int(flint.fmpz_mat(matrix).det()), affine_rank=9,
                source_t0=str(t0), modulus=str(modulus))


def positive_zero():
    gamma = [-21884509439, -10950369203, -1940841847, 12838803096,
             46344884148, 8292690286, 26805459550, 9230180655,
             -39356694626, -23297673840, 103093708, 36239570644, -14015085231]
    w = [-gamma[0]] + [gamma[j - 1] - gamma[j] for j in range(1, len(gamma))] + [gamma[-1]]
    b = list(reversed(w))
    d, c, t0 = 13, 5, 389961010600340513669297705657816
    types = [int(x) for x in '111100000010110001']
    a = [[-sum(b[k] * int(types[n - k] == j) for k in range(n + 1))
          for n in range(d)] for j in range(2)]
    for j in range(2):
        need(all((a[j][n] if n < d else 0) + sum(b[k] * int(types[n - k] == j)
                 for k in range(min(n, d) + 1)) == 0 for n in range(d + c)),
             'positive zero is also a common indicator approximant')
    eta = [1 - 2 * j for j in types]
    native_check(eta, t0)
    bnum = homogeneous(b, Q, P, d)
    anum = [homogeneous(row, Q, P, d - 1) for row in a]
    aa, cc = 3105 * bnum, 7263 * bnum + 230 * P * (anum[0] - anum[1])
    need(sum(b) == 0 and bnum == 115 and aa * (36 * t0 - 5) + cc == 0,
         'same nonzero common denominator has a positive ordinary source zero')
    height = sum(map(abs, b))
    need((4 * height + 1) * Q > P, 'positive zero fails the real guard')
    return dict(gamma=gamma, types=types, source_t0=str(t0), b=b, H=height,
                d=d, c=c, evaluated_denominator_numerator=bnum)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    finite = finite_contact_case()
    check.check('two finite native sources cap the auxiliary contact, and refute its unacquired extension',
                len(finite['source_parameters']) == 2)
    failure = rank_failure()
    check.check('nine affine-independent patterns give a determinant-one compression failure',
                failure['affine_rank'] == 9 and abs(failure['determinant']) == 1)
    zero = positive_zero()
    check.check('the complete positive ordinary zero remains a common approximant outside the real guard',
                zero['H'] == 352707026704 and zero['evaluated_denominator_numerator'] == 115)
    cases = json.loads((HERE / 'assets/dictionaries.json').read_text())
    need([(c['count'], c['block'], c['degree'], c['excess']) for c in cases] ==
         [(2, 64, 12, 7), (4, 64, 15, 4), (8, 256, 29, 4)], 'entire declared fixture domain')
    reports = [dictionary_case(case) for case in cases]
    check.check('six useful forms pay all endpoints, original affine content, finite contact and weighted size',
                sum(len(row['source_parameters']) for row in reports) == 6
                and [row['pair']['H'] for row in reports] == [6, 10, 12])
    check.check('the numerical constants have exact integer certificates',
                P ** 250 > 2 ** 231 * Q ** 250 and P ** 40 < 2 ** 37 * Q ** 40
                and P ** 8 > Q ** 9
                and 7263 * R ** 2 + 230 * P * R + 230 * P ** 2 < 9000 * R ** 2)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
