"""Check balanced-fork witnesses and exact adaptive rematching.

This is a finite convergent Collatz orbit, not an occurrence or height law.
"""

from .common import need
import math
from fractions import Fraction as Q
from .certificate_geometry import completed_orbit, v2
from .dense_banks import global_pd
from .return_data import data, normalize
from .return_pairs import normalized_pair, report
from .return_pairs import pair


def run():
    starts = [5, 6, 7, 21]
    gamma = [-12, 12, 1, -1]
    xs = completed_orbit(27)
    need(set(starts) <= set(global_pd(xs)), 'set(starts) <= set(global_pd(xs))')
    D = data('collatz', 27, 100)
    L = normalize(D)
    initial = pair(D, starts, gamma)
    need(initial == (747711, -20935908, 0), 'initial == (747711, -20935908, 0)')
    need(
        pair(D, [t + 1 for t in starts], gamma)[2] == 0,
        'pair(D, [t + 1 for t in starts], gamma)[2] == 0',
    )
    current = [D['vals'][t + 1] for t in starts]
    need(current == [108, 162, 243, 891], 'current == [108, 162, 243, 891]')
    need(sum(gamma[:2]) == sum(gamma[2:]) == 0, 'sum(gamma[:2]) == sum(gamma[2:]) == 0')
    de, do = (current[0] - current[1], current[2] - current[3])
    g = math.gcd(de, do)
    need(
        [do // g, -do // g, -de // g, de // g] == gamma,
        '[do // g, -do // g, -de // g, de // g] == gamma',
    )
    final = pair(D, [t + 2 for t in starts], gamma)
    need(final[2] == de * do // g == 648, 'final[2] == de * do // g == 648')
    final_image = report(*final, 28, max(starts) + 2)
    need(
        final_image['primitive'] == ['2386989', '273172'],
        "final_image['primitive'] == ['2386989', '273172']",
    )
    need(final_image['content'] == '81', "final_image['content'] == '81'")
    need(final_image['precision'] == 26, "final_image['precision'] == 26")
    need(final_image['height'] == '2660161', "final_image['height'] == '2660161'")
    constituent = []
    for cuts in [[6, 7], [8, 22]]:
        F = pair(D, cuts, [1, -1])
        r = report(*F, 28, max(cuts))
        constituent.append(r)
    ratios = [Q(2 ** r['precision'], int(r['height'])) for r in constituent]
    ratio = Q(2**26, 2660161)
    need(ratio > max(ratios), 'ratio > max(ratios)')
    need(
        ratio / max(ratios) == Q(3407872, 2660161),
        'ratio / max(ratios) == Q(3407872, 2660161)',
    )
    rematched = []
    for j in range(3):
        ss = [t + j for t in starts]
        gg = [c * 3 ** L['a'][t] for c, t in zip(gamma, ss)]
        mu = sum((c * L['r'][t] for c, t in zip(gamma, ss)))
        F = normalized_pair(D, L, ss, gg, mu)
        need(F == pair(D, ss, gamma), 'F == pair(D, ss, gamma)')
        rematched.append(
            dict(
                shift=j,
                levels=[L['a'][t] for t in ss],
                coefficients=gg,
                constant=mu,
                pair=list(map(str, F)),
            )
        )
    out = dict(
        seed=27,
        z0=28,
        starts=starts,
        coefficients=gamma,
        globally_pd=True,
        initial=list(map(str, initial)),
        source=str(Q(initial[0], 2 ** max(starts))),
        first_raw_failure_shift=2,
        raw_value=648,
        image=final_image,
        constituents=constituent,
        ratio=str(ratio),
        relative_improvement=str(ratio / max(ratios)),
        rematched=rematched,
        status='finite convergent witness; rematching retains full pair and all content',
    )
    abc = [6, 43, 60]
    d, r, s = (1, 2, 4)
    ccuts = [6, 43, 44, 61]
    coeff = [14, -14, 9, -9]
    pd = set(global_pd(xs))
    need(
        all((t in pd and t + 1 in pd for t in abc)),
        'all((t in pd and t + 1 in pd for t in abc))',
    )
    need(
        all((D['vals'][t + d] % 4 == 2 for t in abc)),
        "all((D['vals'][t + d] % 4 == 2 for t in abc))",
    )
    need(v2(D['vals'][abc[0] + d] - D['vals'][abc[1] + d]) == r, 'first exact contact')
    need(v2(D['vals'][abc[1] + d] - D['vals'][abc[2] + d]) == s, 'second exact contact')
    C0 = pair(D, ccuts, coeff)
    need(
        C0[0] == 5137283683615131549 and C0[2] == 0,
        'C0[0] == 5137283683615131549 and C0[2] == 0',
    )
    need(coeff[-1] % 2 and C0[0] % 2, 'coeff[-1] % 2 and C0[0] % 2')
    C1 = pair(D, [t + d + 1 for t in ccuts], coeff)
    CI = report(*C1, 28, max(ccuts) + d + 1)
    need(
        CI['precision'] == max(ccuts) + d + s == 66,
        "CI['precision'] == max(ccuts) + d + s == 66",
    )
    need(CI['content'] == '729', "CI['content'] == '729'")
    need(
        CI['primitive'] == ['-17627429117992617681', '-22940818760074150180'],
        "CI['primitive'] == ['-17627429117992617681', '-22940818760074150180']",
    )
    need(CI['primitive_odd'] == '7', "CI['primitive_odd'] == '7'")
    out['canonical_contact_fork'] = dict(
        pair_starts=abc,
        cuts=ccuts,
        contacts=[r, s],
        coefficients=coeff,
        initial_multiplier=str(C0[0]),
        image=CI,
    )
    return out
