"""One cheap ray versus exponential second price on actual native prefixes.

This refutes a finite density-only renewal estimate, not the DIV/H2 supplier.
The source grows with the cylinder length. Full future pd is checked by
running each displayed ordinary source to its actual shifted 2,3 cycle.
"""
from fractions import Fraction as F
from math import gcd
import json

from body_arithmetic import orbit, v, need


def finish_orbit(z, maxsteps=200000):
    ys = [z]
    while ys[-1] not in (2, 3):
        need(len(ys) <= maxsteps, 'finite fixture must actually reach cycle')
        y = ys[-1]
        ys.append(3*y//2 if y % 2 == 0 else (y+1)//2)
    entry = len(ys)-1
    for _ in range(2):
        y = ys[-1]
        ys.append(3*y//2 if y % 2 == 0 else (y+1)//2)
    return ys, entry


def pd(ys, t):
    d = v(ys[t], 2)
    return all(3*v(ys[u], 2) <= 3*d+2*(u-t) for u in range(t, len(ys)))


def check(e, J, q, j):
    # e=2 gives EEC; e=3 gives EEEC, outside the binary W98 fixture.
    a, b, c = 3**e, 2**(e+1), 2**e
    Delta = a-b
    N = (e+1)*J
    # z = (u*2^N-c)/Delta > 0, in the periodic word's unique 2-adic cylinder.
    u = (c*pow(2**N, -1, Delta)) % Delta if Delta > 1 else 1
    if u == 0:
        u = Delta
    z = (u*2**N-c)//Delta
    need(z > 1 and Delta*z+c == u*2**N, 'exact cylinder source')
    ys, entry = finish_orbit(z)
    need(len(ys) > N, 'prefix exists before cycle')
    word = ('E'*e+'C')*J
    need(''.join('E' if y % 2 == 0 else 'C' for y in ys[:N]) == word,
         'actual whole prescribed prefix')
    need(min(ys[:N+1]) >= z, 'entire original floor through prefix')
    t = (e+1)*j
    Y = ys[t]
    need(Delta*Y+c == u*a**j*2**(N-t), 'macro identity at current state')
    need(pd(ys, 0) and pd(ys, t), 'entire ordinary future is pd at both cuts')
    # For any local pair with D=Delta*beta-c*alpha != 0,
    # |D| <= (Delta+c)P < 2^(N-t) implies
    # Q <= (b/a)^j * |D|/alpha <= (b/a)^j*(Delta*P+c).
    ratio = F(a, b)**j
    # Largest integer P with both strict inequalities.
    price_by_quality = (ratio.numerator-q*c*ratio.denominator-1)//(q*Delta*ratio.denominator)
    price_by_clock = (2**(N-t)-1)//(Delta+c)
    lower = min(price_by_quality, price_by_clock)
    need(lower >= 1, 'nonempty price exclusion')
    need(q*(Delta*lower+c) < ratio and (Delta+c)*lower < 2**(N-t),
         'both exact lower bound hypotheses')
    # Explicit enumeration corroborates the lower bound at a capped price;
    # the symbolic bound itself need not enumerate its exponentially many rows.
    P = min(lower, 80)
    _, aa, ee, _ = orbit(z, 3, t)
    good = []
    checked = 0
    for al in range(1, P+1):
        for be in range(-P, P+1):
            if gcd(al, be) != 1:
                continue
            S = al*Y+be
            if S <= 0:
                continue
            A0, B0 = aa[t]*al, ee[t]*al+2**t*be
            g = gcd(A0, B0)
            A, B = A0//g, B0//g
            V = A*z+B
            nu = v(V, 2)
            Q = F(2**nu, A+abs(B))
            D = Delta*be-c*al
            if D:
                bound = F(b, a)**j*F(abs(D), al)
                need(Q <= bound <= F(b, a)**j*(Delta*P+c),
                     'complete native quality bound')
            if A % 2 and nu >= e and Q >= F(1, q):
                good.append([al, be])
            checked += 1
    persistent = [Delta, c]
    need(gcd(*persistent) == 1, 'persistent ray primitive')
    need(all(row == persistent for row in good) and len(good) <= 1,
         'at most one cheap ray; no independent pair')
    persistentQ = F(2**v(Delta*z+c, 2), Delta+c)
    need(persistentQ >= F(1, q), 'persistent original has unchanged good quality')
    return {'E_run': e, 'J': J, 'q': q, 'j': j, 'source_z': z,
            'source_bits': z.bit_length(), 'cut': t, 'Y': Y,
            'Y_over_source': str(F(Y, z)), 'cycle_entry': entry,
            'max_depth': max(v(y, 2) for y in ys), 'full_pd_initial': True,
            'full_pd_cut': True, 'floor_through': N,
            'persistent_original_and_local': persistent, 'persistent_Q': str(persistentQ),
            'Bq_strictly_greater_than': lower, 'tested_local_P': P,
            'tested_pairs': checked, 'good_pairs_within_test': good}


fixtures = [(2, 96, 2, 64), (2, 192, 8, 144), (2, 384, 1024, 288),
            (3, 32, 2, 24), (3, 64, 32, 48), (3, 192, 1024, 144)]
res = [check(*fixture) for fixture in fixtures]
print(json.dumps(res, indent=2))
