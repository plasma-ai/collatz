"""Genuine balanced forks from two original-pd odd-run descents.

The asymmetry of depths d+1 and d+2 prevents the scalar zero-source
construction. Every witness is an actual completed positive orbit.
"""

from .common import need
import math
from fractions import Fraction as Q
from .certificate_geometry import completed_orbit, v2
from .dense_banks import global_pd
from .return_data import data
from .return_pairs import report
from .return_pairs import pair


def run():
    out = []
    for seed in [27, 77671, 837799, 2**181 - 1]:
        xs = completed_orbit(seed)
        pd = set(global_pd(xs))
        D = data('collatz', seed, len(xs) + 40)
        depths = [v2(z) for z in D['vals']]
        for d in range(1, min(20, max(depths) - 2) + 1):
            left = [t for t in sorted(pd) if t + 1 in pd and depths[t] == d + 1]
            right = [
                t
                for t in sorted(pd)
                if t + 1 in pd and t + 2 in pd and (depths[t] == d + 2)
            ]
            chosen = None
            for a in left:
                for b in right:
                    if b <= a + d + 1:
                        continue
                    c1, c2 = (Q(D['E'][a], D['P'][a]), Q(D['E'][b], D['P'][b]))
                    if c1 < c2 and D['vals'][a + 1 + d] != D['vals'][b + 2 + d]:
                        chosen = (a, b, c1, c2)
                        break
                if chosen:
                    break
            if not chosen:
                continue
            a, b, c1, c2 = chosen
            starts = [a, b, a + 1, b + 2]
            current = [D['vals'][t + d] for t in starts]
            e1, e2, o1, o2 = current
            need(
                (v2(e1), v2(e2), v2(o1), v2(o2)) == (1, 2, 0, 0),
                '(v2(e1), v2(e2), v2(o1), v2(o2)) == (1, 2, 0, 0)',
            )
            need(
                Q(o1, e1) == Q(3, 2) and Q(o2, e2) == Q(9, 4),
                'Q(o1, e1) == Q(3, 2) and Q(o2, e2) == Q(9, 4)',
            )
            de, do = (e1 - e2, o1 - o2)
            g = math.gcd(de, do)
            gamma = [do // g, -do // g, -de // g, de // g]
            initial = pair(D, starts, gamma)
            T = max(starts)
            S0 = Q(initial[0], 2**T)
            alpha1 = Q(D['P'][a + d], 2 ** (a + d))
            alpha2 = Q(D['P'][b + d], 2 ** (b + d))
            predicted = Q(3, 4 * g) * alpha1 * alpha2 * (c1 - c2)
            need(
                Q(3, 2) ** d * S0 == predicted != 0,
                'Q(3, 2) ** d * S0 == predicted != 0',
            )
            need(initial[2] == 0, 'initial[2] == 0')
            for s in range(d + 1):
                need(
                    pair(D, [t + s for t in starts], gamma)[2] == 0,
                    'pair(D, [t + s for t in starts], gamma)[2] == 0',
                )
            last = pair(D, [t + d + 1 for t in starts], gamma)
            need(last[2] == de * do // g != 0, 'last[2] == de * do // g != 0')
            need(v2(last[2]) == v2(do), 'v2(last[2]) == v2(do)')
            out.append(
                dict(
                    seed=str(seed),
                    d=d,
                    starts=starts,
                    coefficients=gamma,
                    current_values=list(map(str, current)),
                    deposits=[str(c1), str(c2)],
                    source=str(S0),
                    initial_multiplier=str(initial[0]),
                    first_failure=d + 1,
                    contact=v2(do),
                    image=report(*last, seed + 1, T + d + 1),
                )
            )
    need(out, 'out')
    return out
