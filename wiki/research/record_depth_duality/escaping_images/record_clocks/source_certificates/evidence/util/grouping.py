"""Grouped affine anchors and sparse real-band prefixes with exact finite native realizers."""
from fractions import Fraction as F
from itertools import product
from util.zbridge import need, least_source, replay, band_interval, fixture

def grouping():
    p, q = (243, 128)
    rows = []
    for k in range(1, 9):
        low, high = (None, None)
        for bits in product((0, 1), repeat=k):
            b = 0
            for j, e in enumerate(bits):
                b = p * b + (251 + 36 * e) * q ** j
            anchor = F(b, p ** k - q ** k)
            need(F(251, 115) <= anchor <= F(287, 115), 'weighted fixed anchor')
            need(2 < anchor < 3 and anchor.denominator > 1, 'ordinary negative anchor absent')
            low = anchor if low is None else min(low, anchor)
            high = anchor if high is None else max(high, anchor)
        rows.append(dict(blocks=k, words=2 ** k, low=str(low), high=str(high)))
    return rows

def sparse(c, w0):
    data = fixture(c, w0)
    p, q, h = (data['p'], data['q'], data['h'])
    w1 = data['words'][1]
    gap = data['sparse_gap']
    result = []
    for selector in product((0, 1), repeat=5):
        bits = [1]
        for e in selector:
            bits += [0] * (gap + e - 1) + [1]
        iv = band_interval(p, q, bits)
        need(iv is not None, 'sparse real-band prefix')
        g = least_source(p, q, bits)
        while h * g - c <= 0:
            g += q ** len(bits)
        first = g
        x = h * g - c
        for e in bits:
            need((p * g + e) % q == 0, 'exact sparse source guard')
            g = (p * g + e) // q
            x = replay(x, (w0, w1)[e])
            need(x == h * g - c and x > 0, 'same source through sparse macros')
        result.append(dict(selector=''.join(map(str, selector)), blocks=len(bits), source_bits=first.bit_length()))
    return dict(p=p, q=q, gaps=[gap, gap + 1], rows=result)
