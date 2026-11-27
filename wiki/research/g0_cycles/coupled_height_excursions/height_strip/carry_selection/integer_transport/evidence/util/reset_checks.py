"""Exact ordinary reset counterexamples and rational closing controls."""

from fractions import Fraction as F
from math import prod


P, Q, S, R = 3**12, 2**17, 3**10, 2**16
ETA, KAPPA, K = P - Q, R - S, 111031013
WORDS = {
    'A': ((2, 1, 2, 1, 2, 3, 1, 3, 1, 1, 2, 1),
          (1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1)),
    'B': ((2, 1, 2, 1, 3, 1, 1, 3, 4, 1),
          (1, 1, 1, 1, 2, 2, 1, 2, 1, 1)),
}


def valuation(value, prime):
    value = F(value)
    if value == 0:
        raise ValueError('nonzero valuation input required')
    n, d, power = abs(value.numerator), value.denominator, 0
    while n % prime == 0:
        n //= prime
        power += 1
    while d % prime == 0:
        d //= prime
        power -= 1
    return power


def core(value):
    return F(value) / F(2)**valuation(value, 2) / F(3)**valuation(value, 3)


def centers(y):
    return F(KAPPA * y - 70025, 288), F(ETA * y + 607537, 288)


def run(y, letter, need, ordinary):
    y = F(y)
    multiplier, denominator, constant = (P, Q, 607537) if letter == 'A' else (S, R, 70025)
    z = (multiplier * y + constant) / denominator
    if ordinary:
        need(z.denominator == 1, 'ordinary macro endpoint')
    ends = []
    for x, word in zip((8 * y + 1, y), WORDS[letter], strict=True):
        for exponent in word:
            need(x > 0 and valuation(x, 2) == 0, 'positive odd physical phase')
            if ordinary:
                need(x.denominator == 1, 'ordinary physical phase')
            need(valuation(3 * x + 1, 2) == exponent, 'exact physical exponent')
            x = (3 * x + 1) / 2**exponent
        ends.append(x)
    need(ends == [z, 8 * z + 1], 'literal macro exchange')
    W, Z = centers(y)
    Wnext, Znext = centers(z)
    need(KAPPA * Z - ETA * W == K, 'two-center affine relation')
    if letter == 'A':
        need(Znext == P * Z / Q and Wnext == (P * W + K) / Q, 'A centered equations')
    else:
        need(Wnext == S * W / R and Znext == (S * Z + K) / R, 'B centered equations')
    return z


def check_resets(need):
    paths = {
        'BA': [1339708014623, 1207098671807, 4894269754367],
        'AB': [2187093607103, 8867730817055, 7989969436895],
    }
    all_cores = {}
    for word, path in paths.items():
        for i, letter in enumerate(word):
            need(run(path[i], letter, need, True) == path[i + 1], 'ordinary reset witness')
        for y in path:
            W, Z = centers(y)
            need(W > 0 and Z > 0 and W.denominator == Z.denominator == 1, 'ordinary positive centers')
        all_cores[word] = [tuple(map(core, centers(y))) for y in path]
    need(all_cores['BA'] == [(460449107, 1862422076761123),
                             (460449107, 6401338685),
                             (110240027418433, 6401338685)], 'exact BA core values')
    ranks = [prod(pair) for pair in all_cores['BA']]
    need(ranks[1] < ranks[0] and ranks[2] > ranks[1], 'product rank falls then rises')
    ratio_ba = all_cores['BA'][1][1] / all_cores['BA'][0][0]
    ratio_ab = all_cores['AB'][1][0] / all_cores['AB'][0][1]
    need(ratio_ba == F(6401338685, 460449107), 'BA active-core ratio')
    need(ratio_ab == F(1523891285, 2577406331), 'AB active-core ratio')
    need(ratio_ba * ratio_ab > 1, 'no fixed positive active-core weights')

    for k, ell in ((1, 14), (1, 16), (3, 42)):
        lam, mu = F(P, Q), F(S, R)
        a0, b0 = F(607537, ETA), F(70025, KAPPA)
        y = (a0 + b0) * (1 - mu**ell) / (1 - lam**k * mu**ell) - a0
        need(y > 0 and y.denominator > 1, 'positive nonordinary closing source')
        need((16 * y + 1).denominator > 1, 'rational closure lacks ordinary S')
        values = [y]
        for letter in 'A' * k + 'B' * ell:
            values.append(run(values[-1], letter, need, False))
        need(values[-1] == y, 'exact rational macro closure')
        ranks = [prod(map(core, centers(value))) for value in values]
        ratios = [v / u for u, v in zip(ranks[:-1], ranks[1:], strict=True)]
        need(prod(ratios) == 1 and min(ratios) < 1 < max(ratios), 'mixed rational rank changes telescope')
