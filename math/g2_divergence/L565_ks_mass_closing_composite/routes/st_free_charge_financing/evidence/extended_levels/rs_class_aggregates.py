#!/usr/bin/env python3
"""Per-level LOW/HIGH split aggregates under the staged three-way split:
on the beyond-threshold class (slope_A proxy; == operational non-dipping by
the vacuity result): LOW = 100c<=66j+100, HIGH = 100c>66j+100.
Captures |LOW|, |HIGH|, sum c over each, and the normalized shape reads
|LOW|*j^4/2^j and (sum_HIGH c)*j^3/2^j as exact fractions."""
import json, sys, time
from fractions import Fraction
levels = [int(x) for x in sys.argv[1:]] or [10, 12, 14, 16, 18, 20, 22, 24]
out = []
for j in levels:
    lo = 1 << j
    t0 = time.monotonic()
    nlow = nhigh = clow = chigh = 0
    for x in range(lo + 1, lo << 1, 2):
        t = 3 * x + 1
        y = t >> ((t & -t).bit_length() - 1)
        if y >= lo:
            continue
        g = 1
        prev = y.bit_length() - 1
        chain = 1
        alive = True
        while True:
            if y == 1:
                alive = False; break
            if y >= lo:
                break
            t = 3 * y + 1
            y = t >> ((t & -t).bit_length() - 1)
            g += 1
            lev = y.bit_length() - 1
            if lev != prev:
                chain += 1; prev = lev
        if not alive:
            continue
        if 10000 * g > 6637 * j:          # beyond-threshold, slope_A
            if 100 * chain > 66 * j + 100:
                nhigh += 1; chigh += chain
            else:
                nlow += 1; clow += chain
    lowshape = Fraction(nlow * j**4, 1 << j)
    highshape = Fraction(chigh * j**3, 1 << j)
    rec = {'j': j, 'n_low': nlow, 'n_high': nhigh, 'c_low_sum': clow,
           'c_high_sum': chigh,
           'low_count_shape_j4': f'{float(lowshape):.3f}',
           'high_weighted_shape_j3': f'{float(highshape):.3f}',
           'seconds': round(time.monotonic() - t0, 1)}
    print(json.dumps(rec), flush=True)
    out.append(rec)
json.dump(out, open('census/class_aggregates.json', 'w'), indent=2)
