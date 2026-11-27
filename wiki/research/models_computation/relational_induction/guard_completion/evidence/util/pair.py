"""Guarded asynchronous calculus for P(Y): 3Y-17 co-orbits with 4Y-17.

Calls are only P(t) at 6<=t<Y; both actual starting states are positive.
Source/head clock offsets for formal merger and swapped P return are forced
to be 2 and 4 by their coefficients. A finite residual is not a refutation.
"""
from .check import require, WORDS

import json
import sys
from fractions import Fraction as F
from pathlib import Path

def native_word(n, d):
    ans = ''
    for _ in range(d):
        ans += 'O' if n % 2 else 'E'
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return (ans, n)

def run(depth=20, descent=False):
    powers = [3 ** k for k in range(depth + 6)]
    states = [(0, 0, 0, 0, 0, ((0, 0),))]
    clauses = []
    loops = []
    levels = []
    saved = {}
    mass = F(0)
    for d in range(1, depth + 1):
        nxt = []
        merges = returns = swaps = descents = 0
        for r, ks, cs, kh, ch, hist in states:
            for bit in (0, 1):
                rr = r + bit * 2 ** (d - 1)
                x = (powers[ks] * (3 * rr - 17) + cs) // 2 ** (d - 1)
                y = (4 * powers[kh] * rr - 17 * powers[kh] + ch) // 2 ** (d - 1)
                a = x % 2
                b = y % 2
                kk = ks + a
                ll = kh + b
                cc = 3 * cs + 2 ** (d - 1) if a else cs
                ee = 3 * ch + 2 ** (d - 1) if b else ch
                x = (3 * x + 1) // 2 if a else x // 2
                y = (3 * y + 1) // 2 if b else y // 2
                hh = (hist + ((kk, cc),))[-5:]
                u0 = max(0, (6 - rr + 2 ** d - 1) // 2 ** d)
                ymin = rr + 2 ** d * u0
                require(ymin >= 6, 'pair.py: ymin >= 6')
                kind = None
                call = None
                if descent and powers[ll] < 2 ** d and (4 * powers[ll] * u0 + y < 4 * ymin - 17):
                    kind = 'descent'
                    descents += 1
                if d >= 2:
                    k0, c0 = hh[-3]
                    x0 = (powers[k0] * (3 * rr - 17) + c0) // 2 ** (d - 2)
                    if kind is None and ll == k0 + 1 and (x0 == y):
                        kind = 'merge'
                        merges += 1
                if kind is None and kk == ll and (4 * x - 3 * y == -17) and ((x + 17) % 3 == 0):
                    aa = powers[kk]
                    bb = (x + 17) // 3
                    if aa < 2 ** d and 6 <= aa * u0 + bb < ymin:
                        kind = 'return'
                        call = (aa, bb)
                        returns += 1
                    elif aa > 2 ** d and len(loops) < 100:
                        loops.append(dict(d=d, r=rr, kind='same', a=aa, b=bb))
                if kind is None and d >= 4:
                    k0, c0 = hh[-5]
                    x0 = (powers[k0] * (3 * rr - 17) + c0) // 2 ** (d - 4)
                    if ll == k0 + 2 and 3 * x0 - 4 * y == 17 and ((x0 + 17) % 4 == 0):
                        aa = 4 * powers[k0 + 1]
                        bb = (x0 + 17) // 4
                        if aa < 2 ** d and 6 <= aa * u0 + bb < ymin:
                            kind = 'swap'
                            call = (aa, bb)
                            swaps += 1
                        elif aa > 2 ** d and len(loops) < 100:
                            loops.append(dict(d=d, r=rr, kind='swap', a=aa, b=bb))
                if kind:
                    if saved.get(kind, 0) < 60:
                        sd = d - 2 if kind == 'merge' else d - 4 if kind == 'swap' else d
                        p, xm = native_word(3 * ymin - 17, sd)
                        q, ym = native_word(4 * ymin - 17, d)
                        if kind == 'merge':
                            require(xm == ym, 'pair.py: xm == ym')
                        elif kind == 'descent':
                            require(0 < ym < 4 * ymin - 17, 'pair.py: 0 < ym < 4 * ymin - 17')
                        elif kind == 'return':
                            t = call[0] * u0 + call[1]
                            require((xm, ym) == (3 * t - 17, 4 * t - 17) and 6 <= t < ymin, 'pair.py: (xm, ym) == (3 * t - 17, 4 * t - 17) and 6 <= t < ymin')
                        else:
                            t = call[0] * u0 + call[1]
                            require((xm, ym) == (4 * t - 17, 3 * t - 17) and 6 <= t < ymin, 'pair.py: (xm, ym) == (4 * t - 17, 3 * t - 17) and 6 <= t < ymin')
                        clauses.append(dict(kind=kind, d=d, r=rr, P=p, Q=q, call=call))
                        saved[kind] = saved.get(kind, 0) + 1
                else:
                    nxt.append((rr, kk, cc, ll, ee, hh))
        states = nxt
        mass += F(merges + returns + swaps + descents, 2 ** d)
        row = dict(d=d, residual=len(states), new_mergers=merges, new_returns=returns, new_swaps=swaps, covered=str(mass))
        row['new_descents'] = descents
        levels.append(row)
    result = dict(depth=depth, descent=descent, levels=levels, clauses=clauses, expanding_returns=loops, residual_examples=[dict(r=r, ks=ks, cs=cs, kh=kh, ch=ch) for r, ks, cs, kh, ch, hh in states[:20]])
    suffix = '_descent' if descent else ''
    return result
