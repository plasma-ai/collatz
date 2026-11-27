"""Exact formal identities and full specialization of a zero source pair."""

import math
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import Q, comb, heads, kernel_image, read, thue


def run():
    """Replay retained polynomials directly, without a kernel search."""
    data = read('formal_parameter.json')
    row = data['joint_zero']
    n, d, start = row['n'], row['d'], row['J']
    require((n, d, start) == (3, 5, 7), 'formal witness parameter domain')
    require(row['bits'] == thue(start+n+d+1), 'complete formal witness tape')
    coefficients = [list(map(int, p)) for p in row['polynomials']]
    require(len(coefficients) == d+1, 'all polynomial coordinates retained')
    require(math.gcd(*(a for p in coefficients for a in p)) == 1,
            'whole polynomial coefficient content')
    degree = max(len(p)-1 for p in coefficients if any(p))
    require(degree == row['degree'] == 24, 'actual formal degree')
    require(max(abs(a).bit_length() for p in coefficients for a in p)
            == row['coefficient_bits'] == 513, 'actual coefficient height')
    poly = flint.fmpq_poly
    z = poly([0, 1])
    vectors = [poly(p) for p in coefficients]
    common = poly([])
    for p in vectors:
        common = common.gcd(p)
    require(common.degree() == 0, 'no common nonconstant polynomial factor')
    h, _ = heads(row['bits'], start+n+d+1)
    for t in range(n):
        total = poly([])
        for j, p in enumerate(vectors):
            value = h[start+t+j]
            total += flint.fmpq(value.numerator, value.denominator)*z**(t*j)*p
        require(not total, f'complete formal cancellation row {t}')
    powers = [comb(j)+start*j for j in range(d+1)]
    u, v = poly([]), poly([])
    for j, p in enumerate(vectors):
        shifted = z**(powers[-1]-powers[j])*p
        head = poly([])
        for i in range(start+j):
            head += flint.fmpq(h[i].numerator, h[i].denominator)*z**comb(i)
        u += shifted
        v += shifted*head
    require(not u and not v, 'both full source coordinates vanish formally')
    values = [sum((F(a)*Q**i for i, a in enumerate(p)), F(0))
              for p in coefficients]
    require(any(values), 'nonzero specialization of polynomial vector')
    cleared = [Q.denominator**degree*x for x in values]
    require(all(x.denominator == 1 for x in cleared), 'complete p^D clearing')
    integers = [int(x) for x in cleared]
    content = math.gcd(*integers)
    require(content > 0, 'entire nonzero coordinate content')
    primitive = [x//content for x in integers]
    require(math.gcd(*primitive) == 1, 'primitive specialized vector')
    u, v, _ = kernel_image(row, primitive)
    require(u == v == 0, 'full original pair is exactly zero')
    require(primitive[n] % 2 == 0, 'zero vector value escapes the odd coset')
    require(3**17 < 2**27, 'strict rational upper bound for log2(3)')
    require(F(5251,45)-F(16414,225)*F(27,17) == F(3157,3825),
            'strict affordable leading-height margin')

    digit_rows = data['rational_base']
    require([r['degree'] for r in digit_rows] == [1,4,16,64,256],
            'rational-base first-test coverage')
    a, p = Q.numerator, Q.denominator
    for record in digit_rows:
        degree = record['degree']
        coefficients = record['coefficients']
        require(len(coefficients) == degree+1 and coefficients[-1] != 0,
                f'bounded-coefficient degree {degree}')
        require(all(isinstance(c, int) for c in coefficients)
                and max(map(abs, coefficients)) < p,
                f'complete bounded coefficient height {degree}')
        numerator = sum(c*a**j*p**(degree-j) for j, c in enumerate(coefficients))
        require(numerator == 1, f'exact nonzero small value at degree {degree}')
    return {'joint_zero_degree': row['degree'], 'full_source_pair': [0, 0],
            'rational_base_degrees': [r['degree'] for r in digit_rows]}
