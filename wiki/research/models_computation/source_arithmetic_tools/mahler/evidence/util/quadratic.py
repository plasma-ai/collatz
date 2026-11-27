"""Direct rational and modular replay of full-source witnesses."""

import json
import math
from fractions import Fraction as F
from pathlib import Path

from .checks import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
Q = F(2**10, 3**8)
R = F(2, 3)
Z0 = F(2**38, 3**27)
Z1 = F(32, 27) * Z0
C0 = F(-51, 5)
C1 = F(56, 5) * F(32, 27) ** 5
CS = F(2**11, 3**7)


def comb(k):
    return k * (k - 1) // 2


def vp(n, p):
    n = abs(n)
    if not n:
        raise ArithmeticError('A finite valuation was requested for zero')
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def thue(length):
    return [k.bit_count() % 2 for k in range(length)]


def read(name):
    return json.loads((ASSETS / name).read_text())


def source(bits, precision):
    """The infinite original modulo 2^precision, with a proved tail cutoff."""
    require(precision > 0 and all(e in (0, 1) for e in bits), 'source domain')
    mod = 1 << precision
    total = cumulative = 0
    for k, eps in enumerate(bits):
        cumulative += eps
        exponent = 10 * comb(k) + 38 * k + cumulative
        if exponent >= precision:
            break
        term = -51 * pow(2, exponent, mod) * pow(5, -1, mod)
        term *= pow(3, -(8 * comb(k) + 27 * k + cumulative), mod)
        term += (
            7 * pow(2, exponent + 28 + 5 * k, mod) * pow(5, -1, mod)
            * pow(3, -(8 * comb(k) + 30 * k + cumulative + 15), mod)
        )
        total = (total + term) % mod
    else:
        raise ArithmeticError('Insufficient bits for the infinite-source tail bound')
    # All later deposits have strictly larger valuations for every binary
    # continuation; CS adds another 11, so this cutoff is conservative.
    return -(35 + 2**11 * pow(3, -7, mod) * total) * pow(27, -1, mod) % mod


def heads(bits, length):
    require(len(bits) >= length and all(e in (0, 1) for e in bits), 'head domain')
    cumulative = 0
    h, partial = [], [F(0)]
    for k, eps in enumerate(bits[:length]):
        cumulative += eps
        hk = R**cumulative * (C0 * Z0**k + C1 * Z1**k)
        h.append(hk)
        partial.append(partial[-1] + Q**comb(k) * hk)
    return h, partial


def kernel_image(row, lam):
    n, d, start = row['n'], row['d'], row['J']
    require(n >= 1 and d >= n + 1 and start >= 0, 'kernel parameter domain')
    require(len(lam) == d + 1 and any(lam), 'nonzero kernel vector domain')
    h, partial = heads(row['bits'], start + n + d + 1)
    for t in range(n):
        value = sum(lam[j] * Q ** (t * j) * h[start + t + j] for j in range(d + 1))
        require(value == 0, f'full cancellation row {t}')
    mu = [lam[j] * Q ** (-comb(j) - start * j) for j in range(d + 1)]
    u = sum(mu)
    v = sum(mu[j] * partial[start + j] for j in range(d + 1))
    return u, v, mu


def primitive_pair(u, v):
    a, b = 27 * u, 35 * u + CS * v
    den = math.lcm(a.denominator, b.denominator)
    aa, bb = int(a * den), int(b * den)
    g = math.gcd(aa, bb)
    require(g > 0, 'nonzero full coefficient pair before primitive division')
    return aa // g, bb // g, den, g


def direct_pair(a, b, bits, val, height):
    require(math.gcd(a, b) == 1, 'complete individual primitive content')
    residue = (a * source(bits, val + 1) + b) % (1 << (val + 1))
    require(residue == 1 << val, 'exact full original valuation')
    require(max(abs(a), abs(b)).bit_length() == height, 'exact original height')


def conductor(row):
    n, d, start = row['n'], row['d'], row['J']
    bits = row['bits']
    cumulative = []
    total = 0
    for eps in bits:
        total += eps
        cumulative.append(total)
    nu = (10 * (comb(start + n) + comb(n)) + 38 * (start + 2 * n)
          + cumulative[start + n] + n * bits[start + n])
    d2 = 10 * (comb(d) + start * d)
    k = start + d - n - 1
    d3 = 8 * comb(start) + 22 * k + cumulative[k] + 22
    return nu, d2, d3


def replay_forms():
    odd, positive = read('odd_cosets.json'), read('positive_forms.json')
    require(len(odd) == 33 and len(positive) == 16, 'retained finite form coverage')
    expected = {(kind, n, 2*n, j)
                for kind in ['thue', 'zero', 'one', 'tm1', 'random1', 'random2']
                for n, j in [(1, 0), (2, 3), (3, 0), (3, 7), (4, 7)]}
    expected |= {('thue', 6, 10, 14), ('thue', 9, 15, 22), ('thue', 12, 20, 29)}
    require({(x['kind'], x['n'], x['d'], x['J']) for x in odd} == expected,
            'complete odd-coset parameter grid')
    summary = []
    for label, rows in [('odd', odd), ('positive', positive)]:
        for row in rows:
            witness = row['witness']
            lam = list(map(int, witness['lam']))
            u, v, _ = kernel_image(row, lam)
            a, b, den, g = primitive_pair(u, v)
            require((a, b) == (int(witness['a']), int(witness['b'])),
                    'full original conversion from retained kernel vector')
            val, height = witness['valuation'], witness['height_bits']
            direct_pair(a, b, row['bits'], val, height)
            require(val - height == witness['margin_floor'], 'integer margin floor')
            if label == 'odd':
                nu, d2, d3 = conductor(row)
                require(lam[row['n']] % 2 == 1, 'distinguished odd coordinate')
                require(val == nu + 11 + vp(den, 2) - vp(g, 2),
                        'conductor matches independent original evaluation')
                require((2**d2 * 3**d3) % den == 0, 'full denominator upper bound')
            else:
                require(a * b > 0, 'positive-source nonzero sign guard')
            summary.append(dict(kind=label, tape=row['kind'], n=row['n'], d=row['d'],
                                J=row['J'], valuation=val, height=height,
                                margin_floor=val-height))
    return summary


def replay_images():
    rows = read('image_forms.json')
    require([r['n'] for r in rows] == [2, 4, 6, 8, 10, 12], 'image table coverage')
    count = 0
    for row in rows:
        row['bits'] = thue(row['J'] + 4 * row['d'] + 40)
        nu, d2, d3 = conductor(row)
        basis = [list(map(int, b)) for b in row['norm_basis']]
        require(len(basis) == 2 and all(len(b) == 2 for b in basis), 'image basis shape')
        require(math.gcd(*(x for b in basis for x in b)) == 1, 'full image basis content')
        det = abs(basis[0][0]*basis[1][1] - basis[0][1]*basis[1][0])
        e2, e3 = vp(det, 2), vp(det, 3)
        require(e2 == row['index_v2'] == d2 + 11 + nu, 'image determinant binary exponent')
        require(e3 == row['index_v3'] == d3 + 3, 'image determinant ternary exponent')
        require(det // (2**e2 * 3**e3) == int(row['index_rest']), 'all remaining index primes')
        require(any(a % 2 for a, _ in basis), 'binary first-coordinate projection')
        require(all(a % (3**(d3+3)) == 0 for a, _ in basis), 'ternary first-coordinate divisor')
        require(any(b % 3 for _, b in basis), 'ternary second-coordinate unit')
        xi = source(row['bits'], e2)
        for a, b in basis:
            require((a*xi+b) % (1 << e2) == 0, 'basis full-source congruence')
        for witness in row['candidates']:
            direct_pair(int(witness['a']), int(witness['b']), row['bits'],
                        witness['valuation'], witness['height'])
            count += 1
    require(count == 24, 'direct image-form coverage')
    return {'forms': count, 'orders': [r['n'] for r in rows]}


def replay_zero_shifts():
    rows = read('zero_directions.json')
    require([(r['n'], r['d'], r['J']) for r in rows] == [(4, 6, 7), (8, 16, 14)],
            'both zero-direction counterexamples retained')
    result = []
    for row in rows:
        n, d, start = row['n'], row['d'], row['J']
        row['bits'] = thue(start + n + d + 4)
        lam = list(map(int, row['lam']))
        u, v, mu = kernel_image(row, lam)
        require(u == v == 0, 'universal zero original pair')
        _, partial = heads(row['bits'], len(row['bits']))
        for shift in range(n + 1):
            require(sum(mu[j]*partial[start+shift+j] for j in range(d+1)) == 0,
                    'all initially cancelled shifted heads')
        shifted = sum(mu[j]*partial[start+n+1+j] for j in range(d+1))
        require(shifted != 0, 'first shifted-head escape')
        a, b, _, _ = primitive_pair(u, shifted)
        require(a == 0 and b == -1, 'escape becomes primitive constant minus one')
        result.append(dict(n=n, d=d, J=start, shift=n+1, a=a, b=b))
    return result
