"""Exact finite witnesses for the useful-filter obstructions and signed repairs."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt

import flint

from checks import require
from centered import P, Q, R, LAM, dot, native_chain, primitive, realizer, v2
import ge


def subset_terms(coins):
    return [(sum(subset), (-1)**len(subset))
            for count in range(len(coins) + 1) for subset in combinations(coins, count)]


def sparse_native(word, filt, height, alpha):
    degree = max(filt)
    jmax = len(word) - degree
    require(jmax >= 1 and sum(filt.values()) % 2 == 0, 'nonempty sparse centered window')
    y0 = realizer(word)
    keep = set(filt) | {i + jmax for i in filt}
    ends, y = {0: y0}, y0
    for i, bit in enumerate(word):
        nxt, actual = ge.step(y)
        require(actual == bit and nxt is not None, 'every sparse-fixture native endpoint')
        y = nxt
        if i + 1 in keep:
            ends[i + 1] = y
    augmentation_half = sum(filt.values()) // 2
    initial = sum(a * ends[i] for i, a in filt.items()) + augmentation_half
    terminal = sum(a * ends[i + jmax] for i, a in filt.items()) + augmentation_half
    require(initial > 0 and Q**jmax * terminal == P**jmax * initial,
            'positive useful sparse row with complete endpoint identity')
    require(initial % Q**jmax == 0, 'full sparse-row conductor')
    beta = F(initial) - alpha * y0
    physical = (36 * y0 - 251) // R
    aa, bb, den, content = primitive(alpha * F(R, 36), beta + alpha * F(251, 36))
    value = aa * physical + bb
    precision = 7 * jmax + v2(den) - v2(content)
    require(abs(value) * content == initial * den and v2(value) >= precision,
            'complete primitive sparse source price')
    price = ((y0 + 1) * height - F(sum(map(abs, filt.values())), 2)) * F(den, content)
    require(abs(value) <= price and price >= F(2)**precision,
            'actual sparse repair is consistent with its paid magnitude')
    return dict(source_bits=y0.bit_length(), primitive_precision=precision,
                native_length=len(word), fitted_windows=jmax)


def augmentation():
    a = 919
    require(all(a % divisor for divisor in range(2, isqrt(a) + 1)) and a % 4 == 3,
            'prime quadratic-character period')
    h = [1] + [1 if pow(j, (a - 1) // 2, a) == 1 else -1 for j in range(1, a)]
    require(sum(h) == 1 and all(h[j] + h[a - j] == 0 for j in range(1, a)),
            'complete quadratic-character sign and augmentation')
    correlations = [sum(h[j] * h[(i + j) % a] for j in range(a)) for i in range(a)]
    require(correlations == [a] + [-1] * (a - 1), 'entire cyclic autocorrelation')
    k = (a + 1) // 2
    for prime in (5, 23):
        polynomial = flint.nmod_poly(h, prime)
        reversed_polynomial = flint.nmod_poly([h[0]] + list(reversed(h[1:])), prime)
        period = flint.nmod_poly([-1] + [0] * (a - 1) + [1], prime)
        divisor = reversed_polynomial.gcd(period)
        modulus, remainder = divmod(period, divisor)
        require(not remainder and modulus.degree() == k, 'degree of exact modular dual recurrence')
        reduced = polynomial % modulus
        z = [-int(reduced[j]) % prime for j in range(k)]
        require(all(sum(z[j] * h[(i + j) % a] for j in range(k)) % prime == 1
                    for i in range(a)), 'every modular dual column equals one')
    positive = [a + 1 - k - sum(h[(i + j) % a] for j in range(k)) for i in range(a)]
    require(all(x >= 0 for x in positive) and sum(positive) == 422280,
            'nonzero augmentation survives in the rational kernel')
    require(all(sum(positive[i] * h[(i + j) % a] for i in range(a)) == 0 for j in range(k)),
            'explicit positive kernel vector')
    word = [(h[i % a] + 1) // 2 for i in range(3 * k + 1)]
    result = sparse_native(word, {0: -1, a: 1}, 1 + LAM**a, LAM**a - 1)
    return dict(period=a, K=k, augmentation=422280, repair=result)


def all_orders(d, native):
    base = 4 * d + 1
    big = base**d
    coins = [big + base**i for i in range(d)]
    degree = sum(coins)
    k = degree - d + 2
    ell, length = 2 * k, 3 * k + 1
    require(length < base * big, 'entire binary domain of the base expansion proof')
    word = [0] * length
    word[0] = 1
    for coin in coins:
        for i in range(coin, length):
            word[i] += word[i - coin]
    require(set(word) == {0, 1}, 'every semigroup digit in the complete finite window is binary')
    terms = subset_terms(coins)
    z0 = [sum(sign * comb(i - shift + d - 1, d - 1)
              for shift, sign in terms if i >= shift) for i in range(k - 1)]
    z = [-z0[0]] + [z0[i - 1] - z0[i] for i in range(1, len(z0))] + [z0[-1]]
    require(len(z) == k and sum(z) == 0, 'complete finite-difference dual length')
    for i in (0, 1, ell // 2, ell, ell + 1):
        require(sum(z[j] * (2 * word[i + j] - 1) for j in range(k)) ==
                2 * comb(i + degree - 1, d - 2), 'sampled exact polynomial dual value')
    for order in range(d - 1):
        for i in (0, ell + 1 - order):
            difference = sum((-1)**(order - j) * comb(order, j) *
                             2 * comb(i + j + degree - 1, d - 2) for j in range(order + 1))
            require(difference == 2 * comb(i + degree - 1, d - 2 - order) > 0,
                    'positive dual of each specified difference order')
    filt = {shift: (-1)**d * sign for shift, sign in terms}
    require(len(filt) == 2**d and sum(filt.values()) == 0, 'all sparse signed product terms')
    jmax = length - degree
    require(all(sum(coef * word[i + j] for j, coef in filt.items()) == 0 for i in range(jmax)),
            'every sparse repair residual over the whole binary window')
    # The quotient at slope 3/2 is positive by a geometric domination test;
    # the original integral filter is never enlarged by its rational certificate.
    require(F(3, 2)**min(coins) > 2**d - 1, 'exact domination for the rational-slope repair')
    result = dict(d=d, K=k, length=length, J=jmax, native_replayed=native)
    if native:
        alpha = F(1)
        height = F(1)
        for coin in coins:
            alpha *= LAM**coin - 1
            height *= LAM**coin + 1
        result['repair'] = sparse_native(word, filt, height, alpha)
    return result


def joint_positive():
    counts = []
    for m in (8, 12, 16, 24):
        a, b = m, m + 1
        k, ell = 2 * m, 4 * m
        n0 = a * b // 2 - k
        representations = [0] * (a * b)
        representations[0] = 1
        for coin in (a, b):
            for i in range(coin, len(representations)):
                representations[i] += representations[i - coin]
        word = representations[n0:n0 + ell + k + 1]
        require(len(word) == ell + k + 1 and set(word) == {0, 1}, 'whole two-generator binary window')
        z = [sum(1 for j in range(a) if 0 <= i - j < b) for i in range(k)]
        h = [2 * bit - 1 for bit in word]
        require(all(dot(z, h[i:i + k]) == 2 * i for i in range(ell + 2)),
                'every separating joint-column window')
        filt = {0: 1, a: -1, b: -1, a + b: 1}
        require(all(sum(coef * word[i + j] for j, coef in filt.items()) == 0
                    for i in range(len(word) - a - b)), 'entire signed two-generator repair')
        counts.append(sparse_native(word, filt, (1 + LAM**a) * (1 + LAM**b),
                                    (LAM**a - 1) * (LAM**b - 1)))
    # The literal below is the precise retained 73-letter counterexample.
    literal = '0000001111110000001111111000001111111100001111111110001111111111010111111'
    word = [int(bit) for bit in literal]
    z = list(range(1, 13)) + list(range(12, 0, -1))
    h = [2 * bit - 1 for bit in word]
    w = [dot(z, h[i:i + 24]) for i in range(50)]
    require(len(word) == 73 and all(w[i + 1] > abs(w[i]) for i in range(49)),
            'perturbed word still strictly separates the entire positive joint cone')
    minor = flint.fmpz_mat([[word[i + j] for j in range(26)] for i in [*range(25), 40]])
    require(int(minor.det()) == 1, 'exact minor forbids a recurrence of degree at most 25')
    native_chain(realizer(word), word)
    return dict(two_generator_repairs=counts, perturbed_minor_determinant=1)


def difference_families():
    return [all_orders(d, d <= 3) for d in (2, 3, 4)]
