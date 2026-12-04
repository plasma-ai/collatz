"""Fixed source-only witnesses, control domains and supplied-pair obligations."""

from fractions import Fraction as Q
from math import lcm

from .bridge import require
from .collars import candidate, reconstruct, select, source_rows, valuation
from .minimax import optimum


def source_only():
    result = select(10289, 19615)
    cert = result['certificate']
    require(result['radius'] == 19614 and result['attempts'] == 214)
    require(result['counts'] == {'odd_cap': 123, 'collar_exit': 90, 'success': 1})
    require(cert['seed'] == 107 and cert['word'] == '10101101101100101')
    require(cert['minimum'] == 26747 and cert['maximum'] == 128932)
    require(cert['phases'] == [45265, 73042, 36521, 59926, 29963, 50089, 80278,
                              40139, 65353, 103174, 51587, 82525, 128932, 64466,
                              32233, 53494, 26747])
    require(cert['integral_carries'] == [856, -9968, -14952, -31792, -47688,
                                       -28172, -21680, -8130, 18672, 28008])
    require(cert['scale_exponent'] == 3 and cert['source_laps'] == 1)
    return result


def controls():
    specifications = [
        (71, 3985, 3, 3984, {'odd_cap': 4547, 'collar_exit': 3422}),
        (1, 1, 3, 0, {'odd_cap': 1}),
        (-1, 5, 3, 3, {'odd_cap': 4, 'nonzero_winding': 2, 'collar_exit': 1}),
        (-1, 17, 3, 16, {'odd_cap': 21, 'collar_exit': 12}),
        (1, 17, 5, 16, {'odd_cap': 29, 'collar_exit': 3, 'nonzero_winding': 1}),
    ]
    results = []
    for offset, start, multiplier, radius, counts in specifications:
        result = select(offset, start, multiplier)
        require('certificate' not in result and result['radius'] == radius)
        require(result['counts'] == counts and result['attempts'] == 2 * radius + 1)
        results.append(dict(source=[multiplier, offset, start], **result))
    result = select(1, 13, 5)
    require(result['radius'] == 12 and result['attempts'] == 7)
    require(result['certificate']['minimum'] == 17)
    require(result['certificate']['maximum'] == 108)
    require(result['certificate']['seed'] == -3)
    results.append(dict(source=[5, 1, 13], **result))
    return results


def local_failure():
    maximum, radius, seed = 37, 2, 2
    following = (3 * maximum + 1) // 16
    y = maximum - seed
    y_next = (3 * y + 1) // 2
    carry_next = following - Q(1, 8) * y_next
    require(following == 7 and y_next == 53 and carry_next == Q(3, 8))
    require(min(maximum, following) > 3 * radius and maximum > 2 * radius)
    require(abs(seed) <= radius and abs(carry_next) <= radius and y < maximum < y_next)
    # Carry one at this maximum merges with the source at the next odd phase.
    e = valuation(maximum - 1)
    y = (maximum - 1) // 2**e
    t = valuation(3 * y + 1)
    require(e == 2 and e + t - 4 == 0 and (3 * y + 1) // 2**t == following)
    return dict(source_segment=[37, 56, 28, 14, 7], target_odd_edge=[35, 53],
                radius=radius, carries=['2', '3/8'])


def interior_and_optima():
    phases, odds, gaps = source_rows(251, 13)
    hits = []
    for seed in range(-18, 19):
        outcome, cert = candidate(phases, odds, gaps, 13, 3, 18, seed, physical=False)
        if outcome == 'success':
            hits.append(cert)
    require(min(phases) > 13 * 18)
    require(any(c['seed'] == 18 and c['minimum'] == 283 and c['maximum'] == 986
                for c in hits), 'interior source-only repair')
    interior = optimum(251, 283, 13, restricted=True)
    require(interior['radius'] == '18')
    require(interior['carries'] == ['18', '27/4', '21/2', '16', '12'])
    relaxed = optimum(893, 1081, 235)
    restricted = optimum(893, 1081, 235, restricted=True)
    require(relaxed['radius'] == '3/5' and not relaxed['dyadic'])
    require(relaxed['carries'] == ['3/5', '1/10', '2/5'])
    require(restricted['radius'] == '4' and restricted['dyadic'])
    require(restricted['carries'] == ['4', '3/2', '5/2'])
    phases, odds, gaps = source_rows(893, 235)
    outcome, cert = candidate(phases, odds, gaps, 235, 3, 4, 4, physical=False)
    require(outcome == 'success' and cert['minimum'] == 1081)
    return dict(interior=interior, relaxed=relaxed, restricted=restricted)


def large_scale():
    best = optimum(19615, 20587, 10289, restricted=True)
    require(best['rotation'] == 4 and best['exponent'] == -70)
    require(best['phase_congruence'] == (5074, 5144))
    require(Q(best['radius']) == Q(10399969163860823044845, 1180591620717411303424))
    require(Q(best['radius']) < 9)
    phases, ns, gaps = source_rows(19615, 10289)
    _, ys, target_gaps = source_rows(20587, 10289)
    e, rotation, rows = best['exponent'], best['rotation'], []
    for j in range(lcm(len(ns), len(ys))):
        i, h = j % len(ns), (j + rotation) % len(ys)
        carry = (ns[i] - Q(2)**e * ys[h]) / 10289
        rows.append((i, ys[h], e, carry))
        e += target_gaps[h] - gaps[i]
    require(e == best['exponent'])
    cert = reconstruct(rows, phases, ns, gaps, 10289, 3, 10289)
    require(cert['scale_exponent'] == 74 and cert['maximum'] == 124306)
    require(cert['word'] == '11001101110101100')
    return dict(optimum=best, certificate=cert)
