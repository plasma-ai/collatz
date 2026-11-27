"""Exact coding/lifting evidence for L2909; no sampled uniform inference."""
from fractions import Fraction as F
from math import prod
import json

LEFT, CUT, RIGHT, IMAGE_CUT = F(4, 3), F(128, 81), F(16, 9), F(3, 2)
MAPS = {'P': (9, 8, 5, (1, 2)), 'Q': (27, 32, 19, (1, 1, 3))}


def require(p, label):
    if not p:
        raise AssertionError(label)


def step(z):
    require(LEFT < z < RIGHT and z != CUT, 'interior forward point')
    label = 'P' if z < CUT else 'Q'
    p, q, _, _ = MAPS[label]
    return label, z*p/q


def back(z):
    require(LEFT < z < RIGHT and z != IMAGE_CUT, 'interior inverse point')
    label = 'P' if z > IMAGE_CUT else 'Q'
    p, q, _, _ = MAPS[label]
    return label, z*q/p


def future(z, count):
    labels = []
    for _ in range(count):
        label, z = step(z)
        labels.append(label)
    return labels


def past(z, count):
    labels = []
    for _ in range(count):
        label, z = back(z)
        labels.append(label)
    return list(reversed(labels))


def code2(z, r):
    modulus = 1 << r
    labels = future(z, (r+2)//3+1)
    x = 0
    for label in reversed(labels):
        p, q, c, _ = MAPS[label]
        x = (q*x-c)*pow(p, -1, modulus) % modulus
    return x


def code3(z, s):
    modulus = 3**s
    labels = past(z, (s+1)//2+1)
    x = 0
    for label in labels:
        p, q, c, _ = MAPS[label]
        x = (p*x+c)*pow(q, -1, modulus) % modulus
    return x


def crt(pairs):
    modulus = prod(m for _, m in pairs)
    x = sum(a*(modulus//m)*pow(modulus//m, -1, m) for a, m in pairs) % modulus
    return x, modulus


def labels_around(z, r, s):
    return (past(z, (s+1)//2+1), future(z, (r+7)//3+1))


records = []
for r, s, m0 in ((7, 2, 5), (9, 4, 7), (11, 5, 1)):
    for z in (F(25, 18), F(25, 16), F(13, 8), F(7, 4)):
        label, tz = step(z)
        p, q, c, word = MAPS[label]
        a = q.bit_length()-1
        for t in range(m0):
            # The deeper binary code fixes the target modulo 2^r as well.
            source, mod = crt([(code2(z, r+a), 1 << (r+a)),
                               (code3(z, s), 3**s), (t, m0)])
            H = max(40, (mod*10000).bit_length())
            b = 1 << H
            target = z*b
            h = source + ((target.numerator//target.denominator-source)//mod)*mod
            w = F(p*h+c, q)
            require(w.denominator == 1, 'ordinary endpoint')
            w = int(w)
            require(h % 4 == w % 4 == 3, 'hole parity')
            require(3*h+1 >= 4*b and 3*w+1 >= 4*b, 'hole threshold')
            require(b <= h < 2*b and b <= w < 2*b, 'hole interval')
            require(h % 3 and w % 3, 'prime to three')
            x = h
            trace = [h]
            for e in word:
                n = 3*x+1
                require(n & -n == 1 << e, 'literal valuation')
                x = n >> e
                trace.append(x)
            require(x == w, 'return endpoint')
            require(all(2*b <= x < 4*b for x in trace[1:-1]), 'new odd intermediates')
            require(w % (1 << r) == code2(tz, r), 'binary covariance')
            require(w % (3**s) == code3(tz, s), 'ternary covariance')
            require(w % m0 == (p*t+c)*pow(q, -1, m0) % m0, 'unit covariance')
            require(labels_around(F(h, b), r, s) == labels_around(z, r, s), 'source same coding cell')
            require(labels_around(F(w, b), r, s) == labels_around(tz, r, s), 'target same coding cell')
            records.append({'r': r, 's': s, 'm0': m0, 'z': str(z), 't': t,
                            'H': H, 'label': label, 'h': h, 'w': w,
                            'source2': h % (1 << r), 'source3': h % (3**s),
                            'target2': w % (1 << r), 'target3': w % (3**s)})

controls = []
for multiplier, offset, start in ((3, 1, 1), (3, -1, 5), (3, -1, 17),
                                  (5, 1, 13), (5, 1, 17)):
    x, values = start, []
    while x not in values:
        require(len(values) < 30, 'control terminates')
        values.append(x)
        n = multiplier*x+offset
        require(n > 0, 'positive control image')
        x = n//(n & -n)
    require(x == start, 'control closes at its start')
    H = max(values).bit_length()-1
    normalized = [x << (H+1-x.bit_length()) for x in values]
    b = 1 << H
    for i, u in enumerate(normalized):
        n = multiplier*u+offset*(u & -u)
        d = n.bit_length()-1-H
        require(d >= 0 and n % (1 << d) == 0, 'control normalized division')
        require(n >> d == normalized[(i+1) % len(values)], 'control conjugacy')
        require(b <= u < 2*b, 'control normalized interval')
    controls.append({'multiplier': multiplier, 'offset': offset,
                     'values': values, 'normalized': normalized})

require(len(records) == 52, 'complete declared CRT test set')
require({record['label'] for record in records} == {'P', 'Q'}, 'both return branches')
print(json.dumps({'literal_return_count': len(records), 'controls': controls,
                  'sample_returns': [records[0], records[-1]]}, indent=2))
