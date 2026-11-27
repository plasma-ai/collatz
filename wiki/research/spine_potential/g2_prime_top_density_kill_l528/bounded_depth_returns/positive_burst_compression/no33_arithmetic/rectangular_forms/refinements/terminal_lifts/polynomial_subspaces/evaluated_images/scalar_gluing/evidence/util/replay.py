"""Replay complete scalar identities, degree certificates and odd images.

Every conclusion is recomputed from the original word, integer vector and
pivots. No lattice reduction or coefficient-kernel saturation is assumed.
"""

import json
import math

import flint

from .common import ASSETS, exponents, log2int, require, scalar
from .degree import degree_drop
from .gluing import coefficient_bound, reconstruct


def read(name):
    return json.loads((ASSETS / name).read_text())


def verify(data, expected_degree, expected_gcd, source_bound=None):
    n, M, c = data['n'], data['M'], data['c']
    cols, s = data['columns'], data.get('denominator', 9)
    original = data.get('original_order', n)
    require(M == 18 * original, 'Original anchor')
    require(cols == list(range(c, 2 * original + 1)), 'Original support')
    require(2 <= c <= original, 'Allowed terminal start')
    require(data['bits'][M + 1 - c] >= data['bits'][M - c], 'Strict terminal condition')
    u, U = exponents(data)
    cert = degree_drop(U)
    require(cert['exact'], 'Series order determined before precision exhaustion')
    if 'degree_certificate' in data:
        require(
            json.loads(json.dumps(cert)) == data['degree_certificate'],
            'Degree certificate replay',
        )
    minus = n - flint.fmpz_mat([[(-1) ** e for e in row] for row in U]).rank()
    records = data['pivots']
    require(len(records) == len(data['bezout']) > 0, 'Complete Bezout list')
    raw_scalars = []
    for record in records:
        pivot = record['pivot']
        require(
            len(pivot) == n and len(set(pivot)) == n and set(pivot) <= set(cols),
            'Pivot domain',
        )
        raw = scalar(u, n, cols, pivot, s)
        raw_scalars.append(raw['scalar'])
        require(record['v'] == raw['v'], 'Common monomial factor')
        corrected = 'degree_drop' in record
        upper = min(raw['W'], cert['W'] - cert['drop']) if corrected else raw['W']
        a = minus if corrected else 0
        drop = raw['W'] - upper
        require(record.get('minus_factor', 0) == a, 'Common divisor at minus one')
        require(record.get('degree_drop', 0) == drop, 'Certified degree drop')
        require(record['L'] == upper - raw['v'] - a >= 0, 'Full quotient degree')
        divisor = s**drop * (s + 8) ** a
        require(raw['scalar'] == divisor * record['scalar'], 'Full normalized scalar')
    require(
        max(p['L'] for p in records) == data['degree'] == expected_degree,
        'Declared degree',
    )
    scalars = [p['scalar'] for p in records]
    g = math.gcd(*scalars)
    require(g == data['gcd'] == expected_gcd and g % 2 == 1, 'Complete odd scalar gcd')
    require(
        sum(b * d for b, d in zip(data['bezout'], scalars)) == g,
        'Integer Bezout identity',
    )
    if s == 9 and data['word'] == 'tm':
        require(
            math.gcd(*raw_scalars) == {6: 1, 12: 9, 24: 3**10, 36: 3**12 * 17**2}[n],
            'Raw scalar gcd',
        )
    r = data['r']
    image = data['image']
    require(
        len(r) == len(cols) and image == [g * x for x in r], 'Actual complete image'
    )
    require(image[n] % 2 == 1, 'Specified target character')
    for row in U:
        lo, hi = min(row), max(row)
        require(
            sum(x * 8 ** (e - lo) * s ** (hi - e) for x, e in zip(r, row)) == 0,
            'Original gap row',
        )
    if s == 9 and original == n and data['word'] != 'zero':
        H = max(map(abs, image))
        height_bound = {
            ('tm', 6): 140,
            ('tm', 12): 495,
            ('tm', 24): 2091,
            ('tm', 36): 4507,
            ('p10', 9): 296,
            ('local0011_6', 6): 129,
        }[(data['word'], n)]
        require(H < 2**height_bound, 'Stated strict integer height bound')
        require(H <= 9 ** (n * n + 1) * 2 ** (16 * n * n), 'Actual image price')
        es = [u(n + 1 - k) for k in cols]
        floor = 3 * u(1 - c)
        numerator = sum(x * 8**e * 9 ** (max(es) - e) for x, e in zip(image, es))
        require(
            numerator % 2**floor == 0 and (numerator // 2**floor) % 2 == 1,
            'Exact first-tail floor',
        )
        require(
            all(x * 8**e % 2**floor == 0 for x, e in zip(image, es)),
            'Every summand respects the floor',
        )
        if source_bound is not None:
            E = M * M + 4 * n * n + 6 * M - 2 * n
            V = 3 * M * (M - 1) // 2 + 3 * M * (n + 1) + 7 * (M + n + 1)
            require(
                5 * (2**source_bound + 1) * H * 3**E < 2**V,
                'Finite original-source inequality',
            )
        if data['word'] == 'p10':
            derivative = [0, 6, 0, 4, 5, 7, 0, 9, 10, 9, 10, 10, 0]
            require(
                sum(x * y for x, y in zip(image, derivative)) % 11 == 0,
                'Permanent derivative restriction',
            )
    print(
        json.dumps(
            dict(
                word=data['word'],
                n=n,
                denominator=s,
                degree=expected_degree,
                gcd=g if g.bit_length() < 64 else None,
                gcd_bits=log2int(g),
                image_height_bits=log2int(max(map(abs, image))),
                coefficient_bound_bits=log2int(coefficient_bound(data)),
            )
        )
    )


def native_images():
    for n, c, degree, bound in [
        (6, 5, 75, 541),
        (12, 7, 568, 2312),
        (24, 14, 3673, 9318),
        (36, 19, 11667, 21301),
    ]:
        data = read(f'degree_repaired_tm_{n}.json')
        require(
            data['n'] == n and data['c'] == c and data['word'] == 'tm',
            'Native input domain',
        )
        verify(data, degree, 1, bound)
    data = read('scalars_p10_9_basic_9.json')
    require(
        data['n'] == 9 and data['c'] == 6 and data['word'] == 'p10',
        'Period-ten input domain',
    )
    verify(data, 238, 11, 1267)
    for n, degree in [(6, 75), (12, 569)]:
        data = read(f'scalars_tm_{n}_basic_25.json')
        require(data['denominator'] == 25, 'Native five denominator')
        verify(data, degree, data['gcd'])


def polynomial_replays():
    for name in [
        'degree_repaired_tm_6.json',
        'degree_repaired_tm_12.json',
        'scalars_p10_9_basic_9.json',
        'scalars_tm_6_basic_25.json',
    ]:
        reconstruct(read(name))
    stages = read('stages_0011.json')
    require(len(stages) == 6, 'All stages')
    for n, degree, data in zip(range(1, 7), [60, 60, 62, 66, 73, 85], stages):
        require(
            data['n'] == n and data['original_order'] == 6 and data['c'] == 4,
            'Fixed allowed stage',
        )
        verify(data, degree, 1)
        result = reconstruct(data)
        require(
            result['coefficient_height'] == data['coefficient_height'],
            'Reconstructed coefficient height',
        )


def constant_division():
    for n, degree in [(12, 243), (24, 1458), (36, 3915)]:
        data = read(f'scalars_zero_{n}_basic_9.json')
        N = math.prod((9**j - 8**j) ** (n - j) for j in range(1, n))
        D = n * (n * n - 1) // 6
        require(data['word'] == 'zero' and data['n'] == n, 'Zero-word domain')
        verify(data, degree + D, N)
        divided = []
        for p in data['pivots']:
            require(
                p['scalar'] % N == 0 and p['L'] >= D,
                'Certified common-factor scalar division',
            )
            divided.append(p['scalar'] // N)
        require(math.gcd(*divided) == 1, 'Divided scalar gcd')
        require(
            sum(b * x for b, x in zip(data['bezout'], divided)) == 1,
            'Divided Bezout identity',
        )
        H = max(map(abs, data['r']))
        require(
            H < 2 ** {12: 288, 24: 1085, 36: 2397}[n],
            'Stated divided-image height bound',
        )
        allowance = 9 ** (n * n + 1) * 2 ** (16 * n * n)
        require(H <= allowance, 'Divided image is paid')
        if n == 36:
            require(N * H > allowance, 'Raw image fails at the same window')
    n = 48
    N = math.prod((9**j - 8**j) ** (n - j) for j in range(1, n))
    require(
        N > 9 ** (n * n + 1) * 2 ** (16 * n * n),
        'Universal raw scalar already exceeds the allowance',
    )
