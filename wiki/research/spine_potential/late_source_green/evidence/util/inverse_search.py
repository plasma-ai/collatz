"""Counterexample search, using whole odd inverse jumps instead of binary DFS.

All decisions are exact. Pruning is heuristic and supplies no upper bound.
Each emitted source is independently replayed through the forward renewals.
"""

import json
import math
import sys
from fractions import Fraction
from functools import lru_cache

from arithmetic import renewal, ratio_fourth, v3

sys.set_int_max_str_digits(100000)


WIDTH = 24
MAX_BITS = 4096


def take(rows, width, key):
    return sorted(rows, key=key)[:width]


@lru_cache(maxsize=1024)
def incoming(y):
    if y <= 2 or y % 3 == 0 or y.bit_length() > MAX_BITS:
        return ()
    o, p = 0, 1
    while 3 * p <= y:
        o += 1
        p *= 3
    if (y + 1 - 2 * p) * 2**o >= p:
        return ()
    # u, inverse length, odd exponents, score; all u are actual integers.
    beam = [(y, 0, ())]
    for q in range(1, o + 1):
        nxt = {}
        for u, k, word in beam:
            for e in range(1, 9):
                top = (u << e) - 1
                if top % 3:
                    continue
                z = top // 3
                if z < 3 or (q < o and z % 3 == 0):
                    continue
                nxt[z] = (z, k + e, word + (e,))
        if not nxt:
            return ()
        rows = list(nxt.values())
        # Preserve both short sources and a spike-aware alternative.
        short = take(rows, WIDTH // 2, lambda r: (r[1], r[0]))
        spiky = take(rows, WIDTH // 2,
                     lambda r: (3 * r[1] - 2 * v3(r[0] + 1), r[0]))
        beam = list({r[0]: r for r in short + spiky}.values())
    found = {}
    for z, k, word in beam:
        if z.bit_length() - 1 != k:
            continue
        if not (renewal(z) == (y, o, k)):
            raise AssertionError('Failed obligation: renewal(z) == (y, o, k)')
        if not (sum(word) == k and len(word) == o):
            raise AssertionError('Failed obligation: sum(word) == k and len(word) == o')
        for j in range(5):
            m = z << j
            found[m] = (m, o, k + j, ratio_fourth(m, y, o, k + j))
    return tuple(sorted(found.values(), key=lambda r: r[3], reverse=True)[:8])


def run(target):
    beam = [(target, 0, 0, Fraction(1))]
    for n in range(1, 21):
        nxt = {}
        for x, o, t, _ in beam:
            for z, oi, ti, _ in incoming(x):
                rr = ratio_fourth(z, target, o + oi, t + ti)
                nxt[z] = (z, o + oi, t + ti, rr)
        if not nxt:
            print(json.dumps(dict(test="odd_inverse_beam", target=str(target),
                                  depth=n, retained=0)), flush=True)
            return
        beam = sorted(nxt.values(), key=lambda r: r[3], reverse=True)[:8]
        z, o, t, rr = beam[0]
        x, oo, tt = z, 0, 0
        for _ in range(n):
            x, oi, ti = renewal(x)
            oo += oi
            tt += ti
        if not ((x, oo, tt) == (target, o, t)):
            raise AssertionError('Failed obligation: (x, oo, tt) == (target, o, t)')
        print(json.dumps(dict(test="odd_inverse_beam", target=str(target),
                              depth=n, source=str(z), source_bits=z.bit_length(),
                              o=o, t=t, above_half=16 * rr > 1, above_one=rr > 1,
                              log_ratio=(math.log(rr.numerator)-math.log(rr.denominator))/4,
                              ratio4_num=str(rr.numerator), ratio4_den=str(rr.denominator))),
              flush=True)


if __name__ == "__main__":
    for target in (13, 20, 40, 2308, 7547108969323217) + tuple(
            (3**j - 1)//2 for j in (16, 32, 64, 128, 256)):
        run(target)
