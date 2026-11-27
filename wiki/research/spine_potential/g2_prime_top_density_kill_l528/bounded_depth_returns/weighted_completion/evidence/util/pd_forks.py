"""Three-plus-one genuine forks forced by repeated deep pd descents."""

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
    padding_checks = 0
    endpoint_images = {}
    for seed in [27, 77671, 837799, 2**181 - 1]:
        xs = completed_orbit(seed)
        pd = set(global_pd(xs))
        D = data('collatz', seed, len(xs) + 40)
        depths = [v2(z) for z in D['vals']]
        for d in range(1, min(20, max(depths) - 2) + 1):
            triples = [
                t
                for t in sorted(pd)
                if t + 1 in pd and t + 2 in pd and (depths[t] == d + 2)
            ]
            odds = [t for t in sorted(pd) if depths[t] == d]
            chosen = None
            for a in triples:
                for b in odds:
                    if b <= a + d + 2:
                        continue
                    c1, c2 = (Q(D['E'][a], D['P'][a]), Q(D['E'][b], D['P'][b]))
                    if c1 < c2 and D['vals'][a + 2 + d] != D['vals'][b + d]:
                        chosen = (a, b, c1, c2)
                        break
                if chosen:
                    break
            if not chosen:
                continue
            a, b, c1, c2 = chosen
            starts = [a, a + 1, a + 2, b]
            current = [D['vals'][t + d] for t in starts]
            e1, e2, o1, o2 = current
            need(
                (v2(e1), v2(e2), v2(o1), v2(o2)) == (2, 1, 0, 0),
                '(v2(e1), v2(e2), v2(o1), v2(o2)) == (2, 1, 0, 0)',
            )
            need(
                Q(e2, e1) == Q(3, 2) and Q(o1, e1) == Q(9, 4),
                'Q(e2, e1) == Q(3, 2) and Q(o1, e1) == Q(9, 4)',
            )
            de, do = (e1 - e2, o1 - o2)
            g = math.gcd(de, do)
            gamma = [do // g, -do // g, -de // g, de // g]
            F0 = pair(D, starts, gamma)
            T = max(starts)
            source = Q(F0[0], 2**T)
            alpha = Q(D['P'][a + d], 2 ** (a + d))
            beta = Q(D['P'][b + d], 2 ** (b + d))
            need(
                Q(3, 2) ** d * source == alpha * beta * (c2 - c1) / (2 * g) > 0,
                'Q(3, 2) ** d * source == alpha * beta * (c2 - c1) / (2 * g) > 0',
            )
            for s in range(d + 1):
                need(
                    pair(D, [t + s for t in starts], gamma)[2] == 0,
                    'pair(D, [t + s for t in starts], gamma)[2] == 0',
                )
            F = pair(D, [t + d + 1 for t in starts], gamma)
            need(F[2] == de * do // g != 0, 'F[2] == de * do // g != 0')
            need(v2(F[2]) == v2(do), 'v2(F[2]) == v2(do)')
            image = report(*F, seed + 1, T + d + 1)
            constituent_ratios = []
            for ids in [[0, 1], [2, 3]]:
                tt = [starts[i] + d for i in ids]
                G = pair(D, tt, [1, -1])
                I = report(*G, seed + 1, max(tt))
                constituent_ratios.append(Q(2 ** I['precision'], int(I['height'])))
            ratio = Q(2 ** image['precision'], int(image['height']))
            key = (seed, a + d + 2, b + d)
            if key in endpoint_images:
                need(endpoint_images[key] == F, 'endpoint_images[key] == F')
                padding_checks += 1
            endpoint_images[key] = F
            out.append(
                dict(
                    seed=str(seed),
                    d=d,
                    starts=starts,
                    coefficients=gamma,
                    current_values=list(map(str, current)),
                    deposits=[str(c1), str(c2)],
                    source=str(source),
                    initial_multiplier=str(F0[0]),
                    first_failure=d + 1,
                    contact=v2(do),
                    image=image,
                    ratio=str(ratio),
                    relative_improvement=str(ratio / max(constituent_ratios)),
                    exit_pair=[a + d + 2, b + d],
                )
            )
    need(
        any((Q(r['relative_improvement']) > 1 for r in out)),
        "any((Q(r['relative_improvement']) > 1 for r in out))",
    )
    return dict(witnesses=out, fixed_exit_padding_checks=padding_checks)
