"""Native ordinary finite fixtures for the strict-limsup source request.

The elementary product is compared exactly. No external theorem is a premise.
"""
from fractions import Fraction as F
import json


def realize(word):
    r, a, c = 0, 1, 0
    for t, bit in enumerate(word):
        cur = (a*r+c)//2**t
        r += ((bit-cur) % 2)*2**t
        if bit:
            a, c = 3*a, 3*c+2**t
    return r or 2**len(word)


rows = []
for blocks, p, q, c0, delta, nrun in (
        (("110", "101"), 9, 8, 5, 2, 8),
        (("1110110", "1101110"), 243, 128, 251, 36, 3),
        (("11110111000", "11110110100"), 2187, 2048, 2363, 128, 12)):
    # Warm-up block is needed for integral 243/128 coordinates. It is paid
    # as part of this SAME original, in all cases for uniform bookkeeping.
    es = [0, 0]+[1]*nrun+[0]
    bits = [int(c) for e in es+[0] for c in blocks[e]]+[1]
    source = realize(bits)
    x, xs = source, [source]
    for bit in bits:
        if x % 2 != bit:
            raise AssertionError("native parity fixture")
        x = (3*x+1)//2 if bit else x//2
        xs.append(x)
    h = p-q
    ys = [F(h*xs[i*len(blocks[0])]+c0, delta) for i in range(len(es)+1)]
    for i in range(1, len(es)):
        if ys[i].denominator != 1 or ys[i+1].denominator != 1:
            raise AssertionError("ordinary macro normalization")
        if q*ys[i+1] != p*ys[i]+h*es[i]:
            raise AssertionError("ordinary macro recurrence")
    r = F(q, p)
    product = F(1)
    for j in range(10):
        product *= 1-r**(2**j)
    omitted = r**1024/(1-r**1024)
    t_lo, t_hi = product*(1-omitted), product
    e_lo = (1-(1-r)*t_hi)/(2*r)
    e_hi = (1-(1-r)*t_lo)/(2*r)
    lower = 1-r**nrun
    if not lower > e_hi:
        raise AssertionError("exact forced tail above product threshold")
    rows.append({"p": p, "q": q, "run_of_ones": nrun,
                 "source": source, "source_bits": source.bit_length(),
                 "total_paid_parity_length": len(bits),
                 "native_y_after_warmup": str(ys[1]),
                 "forced_lower_tail": str(lower),
                 "product_threshold_interval_float": [float(e_lo), float(e_hi)],
                 "strictly_above_threshold": True})
print(json.dumps(rows, indent=2))
