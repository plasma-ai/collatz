"""Turn the finite seed test into an exact, explicitly bounded period test.

This does not bound the period of every cycle. It records the first period
where the elementary product bound no longer puts a possible violation
inside the searched seed interval.
"""
import json
from math import gcd
from pathlib import Path

HEIGHTS = (4, 5, 6, 7, 8, 9, 10, 11, 12, 14)
BOUND = 20_000_000


def verify_report(h, transcript):
    f = (1 << h) + 1
    lines = transcript.splitlines()
    summary = dict(x.split('=') for x in lines[-1].split()[1:])
    if summary != {k: str(v) for k, v in dict(
        H=h, p=3, seed_bound=BOUND, cycles=int(summary['cycles']),
        above=int(summary['above']), bad=0, unresolved=0).items()}:
        raise ArithmeticError(summary)
    cycles = []
    for line in lines[:-1]:
        head, values = line.split(' values=')
        data = dict(x.split('=') for x in head.split()[1:])
        cyc = list(map(int, values.strip(',').split(',')))
        if min(cyc) != cyc[0] or cyc[0] <= f or any(x%2 == 0 for x in cyc):
            raise ArithmeticError('Invalid above-one cycle')
        word = []
        for x, y in zip(cyc, cyc[1:]+cyc[:1]):
            num = 3*x+f
            alpha = (num & -num).bit_length()-1
            if num >> alpha != y:
                raise ArithmeticError('Cycle transport')
            word.append(alpha)
        d = f // gcd(f,cyc[0])
        if d != int(data['delta']) or d <= 1 or max(word) != int(data['max']):
            raise ArithmeticError('Denominator or maximum')
        if max(word) > h:
            raise ArithmeticError('SH failure')
        cycles.append(dict(values=cyc, word=word, denominator=d))
    if len(cycles) != int(summary['above']):
        raise ArithmeticError('Missing positive cycle')
    return dict(summary=summary, cycles=cycles)


def first_uncovered(h, cap=20000):
    f = (1 << h)+1
    power3 = 1
    for n in range(1,cap+1):
        power3 *= 3
        # high alpha>=H+1 and all remaining alpha>=1 give b>=n+H.
        # positivity gives 2^b>3^n, while min(z)>1 gives b<2n.
        start_b = max(n+h, power3.bit_length())
        good_b = None
        for b in range(start_b, min(2*n, start_b+2*h)):
            if gcd(pow(2,b,f)-pow(3,n,f),f) > 1:
                good_b = b
                break
        if good_b is None:
            continue
        p2 = 1 << good_b
        D = p2-power3
        # The bound decreases strictly as b increases, so the first
        # compatible b is sufficient for every larger compatible b.
        if f*n*p2 > 3*BOUND*D:
            return dict(periods_certified_through=n-1, first_uncovered=n,
                        total=good_b, gcd_D_f=gcd(D,f),
                        bound_S_floor=f*n*p2//(3*D),
                        bound_S_formula='(2^H+1)*n*2^b/[3*(2^b-3^n)]')
    return dict(periods_certified_through=cap, first_uncovered=None)
