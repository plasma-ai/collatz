"""First exact closing tests for the infinite R_t family, t >= 11."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from util.support import require
import json
HERE = Path(__file__).resolve().parent

def bounded_words(m, remaining, prefix=()):
    if not m:
        yield prefix
        return
    for t in range(11, remaining - 11 * (m - 1) + 1):
        yield from bounded_words(m - 1, remaining - t, prefix + (t,))
reports = []
for m in range(1, 7):
    bound = 11 * m
    while 3 ** (bound + 1) < 2 ** (bound + 1 + 8 * m):
        bound += 1
    total = 0
    integer = []
    least_den = None
    example = None
    for ts in bounded_words(m, bound):
        T = sum(ts)
        require(3 ** T < 2 ** (T + 8 * m), 'exact obligation: 3 ** T < 2 ** (T + 8 * m)')
        Q = 1
        N = 0
        for t in ts:
            N = 3 ** t * N + 2 ** (t + 5) * Q
            Q *= 2 ** (t + 8)
        D = Q - 3 ** T
        dd = D // gcd(D, N)
        total += 1
        if dd == 1:
            integer.append(dict(word=ts, U=N // D))
        if least_den is None or dd < least_den:
            least_den = dd
            example = ts
        u = F(N, D)
        start = u
        for t in ts:
            require((u.numerator & -u.numerator).bit_length() - 1 == t + 5, 'exact obligation: (u.numerator & -u.numerator).bit_length() - 1 == t + 5')
            u = 3 ** t * u / 2 ** (t + 8) + F(1, 8)
        require(u == start, 'exact obligation: u == start')
    rec = dict(returns=m, total_t_bound=bound, words=total, integer_fixed=integer, least_denominator=least_den, least_denominator_word=example)
    reports.append(rec)
    print(json.dumps(rec), flush=True)
require([r['words'] for r in reports] == [3, 21, 165, 1001, 8568, 74613], "exact obligation: [r['words'] for r in reports] == [3, 21, 165, 1001, 8568, 74613]")
require([r['total_t_bound'] for r in reports] == [13, 27, 41, 54, 68, 82], "exact obligation: [r['total_t_bound'] for r in reports] == [13, 27, 41, 54, 68, 82]")
require(all((not r['integer_fixed'] for r in reports)), "exact obligation: all((not r['integer_fixed'] for r in reports))")
