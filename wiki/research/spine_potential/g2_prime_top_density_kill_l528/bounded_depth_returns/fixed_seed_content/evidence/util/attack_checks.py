"""Exact author checks for the retained finite witnesses; no asymptotic claim is certified here."""
from .checks import require
from fractions import Fraction
from math import gcd, log2
import json

def v_p(n, p):
    require(n, 'attack_checks.py:9: n')
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def parity_data(bits):
    o = e = 0
    for t, bit in enumerate(bits):
        if bit:
            o += 1
            e *= 3
        else:
            e += 2 ** t
    return (len(bits), o, e)

def depth_bits(word):
    return tuple((b for d in word for b in (1,) * d + (0,)))

def actual(z0, length, q=3, sign=1):
    z = z0
    zs = [z]
    bits = []
    for _ in range(length):
        b = int(z % 2 == 0)
        bits.append(b)
        z = q * z // 2 if b else (z + sign) // 2
        zs.append(z)
    return (tuple(bits), zs)

def primitive(prefix, period):
    t, r, ev = parity_data(prefix)
    length, o, ew = parity_data(period)
    delta = 3 ** o - 2 ** length
    aa = delta * 3 ** r
    bb = delta * ev + 2 ** t * ew
    gg = gcd(aa, bb)
    return (aa // gg, bb // gg, gg)

def cut_counterexample():
    word = tuple(map(int, '23223233'))
    period = depth_bits(word)
    length, o, ew = parity_data(period)
    a, b, g = primitive((), period)
    end = 2 * length
    z0 = (2 ** end - b) * pow(a, -1, 2 ** (end + 1)) % 2 ** (end + 1)
    bits, zs = actual(z0, end + 1)
    require(bits[:end] == period * 2, 'attack_checks.py:63: bits[:end] == period * 2')
    require(bits[end] != period[0], 'attack_checks.py:64: bits[end] != period[0]')
    aa, bb, gg = primitive(period, period)
    require((aa, bb) == (a, b), 'attack_checks.py:66: (aa, bb) == (a, b)')
    require(gg == g * 3 ** o, 'attack_checks.py:67: gg == g * 3 ** o')
    require(aa * z0 + bb != 0, 'attack_checks.py:68: aa * z0 + bb != 0')
    require(v_p(aa * z0 + bb, 2) == end, 'attack_checks.py:69: v_p(aa * z0 + bb, 2) == end')
    require(v_p(zs[end] - zs[length], 2) == 0, 'attack_checks.py:70: v_p(zs[end] - zs[length], 2) == 0')
    h = abs(a) + abs(b)
    require(2 ** end > h * 2 ** 15, 'attack_checks.py:72: 2 ** end > h * 2 ** 15')
    return dict(z0=z0, word='23223233', prefix_time=length, end=end, local_g=g, primitive=[a, b], height=h, endpoint_difference=zs[end] - zs[length], forward_bonus=0, exact_surplus=end - log2(h), cut_time=0, cut_movement=length)

def nonp5_residual():
    rows = []
    for r in range(1, 8):
        k = 2 * 3 ** (r - 1)
        prefix = (1,) * r
        period = (1,) + (0,) * k
        a, b, gg = primitive(prefix, period)
        require(prefix[-1] != period[-1], 'attack_checks.py:87: prefix[-1] != period[-1]')
        require(gg == 3 ** r, 'attack_checks.py:88: gg == 3 ** r')
        require(gcd(3 - 2 ** (k + 1), 2 ** (k + 1) - 2) == 1, 'attack_checks.py:89: gcd(3 - 2 ** (k + 1), 2 ** (k + 1) - 2) == 1')
        rows.append(dict(prefix_odd_run=r, period_even_run=k, residual_v3=r))
    return rows
