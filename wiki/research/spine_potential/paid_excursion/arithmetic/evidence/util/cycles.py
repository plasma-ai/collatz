"""Exact first tests for the one-lap price implications and native controls."""
from fractions import Fraction as Q
from itertools import product
import json
import math

def one_lap(states, additive):
    p = len(states)
    at = states.index(min(states))
    xs = states[at:] + states[:at]
    M, X = (min(xs), max(xs))
    r = xs.index(X)
    lam = [Q(1)]
    for n in xs:
        lam.append(lam[-1] * (Q(3, 2) if n % 2 else Q(1, 2)))
    if not lam[-1] < 1:
        raise AssertionError('Failed exact check: lam[-1] < 1')
    gamma = [Q(n + additive) / l for n, l in zip(xs + [xs[0]], lam)]
    if not gamma == sorted(gamma):
        raise AssertionError('Failed exact check: gamma == sorted(gamma)')
    if not gamma[-1] == Q(M + additive) / lam[-1]:
        raise AssertionError('Failed exact check: gamma[-1] == Q(M + additive) / lam[-1]')
    j = min(range(r + 1), key=lambda i: lam[i])
    u = r - j
    rel = [lam[v] / lam[j] for v in range(j, r + 1)]
    if not all((l >= 1 for l in rel)):
        raise AssertionError('Failed exact check: all((l >= 1 for l in rel))')
    source = xs[j]
    end_gamma = lam[j] * gamma[r]
    if not source + additive <= Q(M + additive) / lam[-1]:
        raise AssertionError('Failed exact check: source + additive <= Q(M + additive) / lam[-1]')
    if not end_gamma <= Q(M + additive) / lam[-1]:
        raise AssertionError('Failed exact check: end_gamma <= Q(M + additive) / lam[-1]')
    if not rel[-1] >= lam[-1] * Q(X + additive, source + additive):
        raise AssertionError('Failed exact check: rel[-1] >= lam[-1] * Q(X + additive, source + additive)')
    if not Q(X + additive) == rel[-1] * end_gamma:
        raise AssertionError('Failed exact check: Q(X + additive) == rel[-1] * end_gamma')
    v = u - u % 4
    if not (rel[-1] <= Q(27, 8) * rel[v] and v + 1 <= p):
        raise AssertionError('Failed exact check: rel[-1] <= Q(27, 8) * rel[v] and v + 1 <= p')
    cuts = [0]
    while cuts[-1] < u:
        cuts.append(min(range(cuts[-1] + 1, u + 1), key=lambda i: rel[i]))
    if not rel[-1] <= Q(3, 2) ** (len(cuts) - 1):
        raise AssertionError('Failed exact check: rel[-1] <= Q(3, 2) ** (len(cuts) - 1)')
    return {'minimum': M, 'maximum': X, 'period': p, 'coefficient': str(lam[-1]), 'chosen_source': source, 'j': j, 'endpoint_index': r, 'live_time': u, 'aligned_time': v, 'primitive_records': len(cuts) - 1, 'Gamma_segment': str(end_gamma)}

def cycle_family():
    count = 0
    native = []
    for length in range(1, 11):
        for word in product((0, 1), repeat=length):
            P = 3 ** sum(word)
            den = 2 ** length
            if P >= den or not any(word):
                continue
            B = 0
            for j, b in enumerate(word):
                if b:
                    B = 3 * B + 2 ** j
            d = den - P
            n = B
            states = []
            for b in word:
                if not n % 2 == b:
                    raise AssertionError('Failed exact check: n % 2 == b')
                states.append(n)
                n = (3 * n + d) // 2 if b else n // 2
            if not (n == B and all((x > 0 for x in states))):
                raise AssertionError('Failed exact check: n == B and all((x > 0 for x in states))')
            result = one_lap(states, d)
            count += 1
            if d == 1:
                native.append(result)
    if not native:
        raise AssertionError('Failed exact check: native')
    return {'general_positive_3x_plus_d_laps': count, 'native_three_laps': native}

def unit_product_checks():
    checks = 0
    for M in range(7, 128):
        lower = Q(1)
        count = 0
        for X in range(M, M + 128):
            if math.gcd(X, 6) == 1:
                lower *= Q(3 * X, 3 * X + 1)
                count += 1
            if not count <= Q(X - M, 3) + 2:
                raise AssertionError('Failed exact check: count <= Q(X - M, 3) + 2')
            if not lower ** 9 >= Q(8, 9) ** 9 * Q(M + 1, X + 1):
                raise AssertionError('Failed exact check: lower ** 9 >= Q(8, 9) ** 9 * Q(M + 1, X + 1)')
            checks += 1
    if not 9 * 15 ** 13 < 4 * 16 ** 13:
        raise AssertionError('Failed exact check: 9 * 15 ** 13 < 4 * 16 ** 13')
    return {'unit_interval_products': checks, 'rank_exponent_upper': '13/2'}

def controls():
    x = 5
    lam = Q(1)
    for u in range(1, 385):
        bit = x % 2
        x = (3 * x - 1) // 2 if bit else x // 2
        lam *= Q(3, 2) if bit else Q(1, 2)
        if not lam > 1:
            raise AssertionError('Failed exact check: lam > 1')
        if not u % 3:
            if not (x == 5 and lam == Q(9, 8) ** (u // 3)):
                raise AssertionError('Failed exact check: x == 5 and lam == Q(9, 8) ** (u // 3)')
    five = [1, 3, 8, 4, 2]
    for n, z in zip(five, five[1:] + five[:1]):
        if not ((5 * n + 1) // 2 if n % 2 else n // 2) == z:
            raise AssertionError('Failed exact check: ((5 * n + 1) // 2 if n % 2 else n // 2) == z')
    if not (Q(25, 32) < 1 and Q(8, 5) < Q(5, 2)):
        raise AssertionError('Failed exact check: Q(25, 32) < 1 and Q(8, 5) < Q(5, 2)')
    return {'minus_original': 5, 'minus_lap': '110', 'minus_coefficient': '9/8', 'native_five_cycle': five, 'five_coefficient': '25/32', 'five_primitive_cap': '5/2'}
