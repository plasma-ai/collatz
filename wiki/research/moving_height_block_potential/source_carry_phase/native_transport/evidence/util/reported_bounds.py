"""Compare the displayed table bounds to this run's exact generated capacities.

The entry point runs every producer first. Stored float display fields are
never used to establish a comparison; all bounds here use integer units,
Fractions and rational root enclosures.
"""

from fractions import Fraction as F
import json
import sys

from common import OUT, SCALE, lam, need


def read(name):
    return json.loads((OUT / name).read_text())


def allowance(h, carried=False):
    factor = 18002 * F(1 << (h - 1)) if carried else F(1 << (h - 2))
    return [factor * endpoint ** (2 * h) for endpoint in lam]


def bounds(units, error, scale, allowed):
    return F(max(0, units - error), scale) / allowed[1], F(units, scale) / allowed[0]


quick = sys.argv[1:] == ['quick']
moment_rows = {
    12: (311, [97, 214], '0.404997396', '0.322477326', '0.26177333', '0.26177335'),
    16: (5118, [1624, 3494], '0.388455243', '0.234248096', '0.1404478476', '0.1404478516'),
    20: (56571, [17674, 38897], '0.341793722', '0.147716846', '0.0518064741', '0.0518064786'),
}
for h in ([12] if quick else [12, 16, 20]):
    count, families, one, four, optlo, opthi = moment_rows[h]
    data = read(f'flow_summary_h{h}.json')
    need((data['N'], data['families']) == (count, families), f'h{h} unchanged core census')
    need(data['scale'] == SCALE, 'moment capacity scale')
    error = data['rounding_error_upper_units']
    allowed = allowance(h)
    allswap = data['modes']['all_swap']
    for depth, limit in [(0, one), (3, four)]:
        need(F(allswap['split_upper_units'][depth], SCALE) < F(limit) * allowed[0], f'h{h} reported split upper')
    lo, hi = bounds(allswap['optimal_upper_units'], error, SCALE, allowed)
    need(F(optlo) < lo <= hi < F(opthi), f'h{h} reported optimum interval')
    equal = data['modes']['equal_type']
    need(bounds(equal['isolated_upper_units'], error, SCALE, allowed)[0] > 1, f'h{h} true isolated equal-type failure')
    if h == 16:
        adjacent = data['modes']['adjacent']
        need(bounds(adjacent['optimal_upper_units'], error, SCALE, allowed)[0] > F('1.0166092550'), 'h16 adjacent lower bound')
    if h == 20:
        need(error == 1239842, 'h20 complete interval-width sum')
        adjacent = data['modes']['adjacent']
        need(bounds(adjacent['optimal_upper_units'], error, SCALE, allowed)[1] < F('0.963'), 'h20 adjacent upper bound')
        need(bounds(equal['isolated_upper_units'], error, SCALE, allowed)[0] > F('1.3676992131'), 'h20 equal-type isolated lower')
        need(bounds(equal['optimal_upper_units'], error, SCALE, allowed)[0] > F('1.5027162553'), 'h20 equal-type optimal lower')

for h, upper, lower in [(12, '0.552458326', '1.0511255634'), (16, '0.586506578', '1.2933233138')]:
    if quick and h != 12:
        continue
    data = read(f'energy_certificate_h{h}.json')
    allowed = allowance(h)
    need(F(data['signed_Hellinger_upper_units']) / SCALE < F(upper) * allowed[0], f'h{h} signed energy upper')
    need(F(data['true_sign_free_global_lower_units'], SCALE) > F(lower) * allowed[1], f'h{h} unsigned energy lower')

if not quick:
    for h, count, families, units, limit in [
        (20, 56571, [17674, 38897], 72357667491177, '0.256290600'),
        (22, 207193, [66139, 141054], 284176270656040, '0.288968649'),
    ]:
        data = read(f'exact_transport_h{h}_s1.json')
        need((data['N'], data['family_counts']) == (count, families), f'h{h} greedy census')
        need(data['total_remaining_upper_units']['all_swap'] == units, f'h{h} greedy residual units')
        need(F(units, SCALE) < F(limit) * allowance(h)[0], f'h{h} greedy reported ratio')

    data = read('carried_summary_h20.json')
    need((data['N'], data['families'], data['scale']) == (56571, [17674, 38897], 1 << 20), 'full carried census and scale')
    allowed = allowance(20, carried=True)
    split = data['split_upper_units']
    need(split[0] == 115836788551725, 'full carried one-pass exact units')
    for index, limit in [(0, '0.04667709510'), (3, '0.01869797916')]:
        need(F(split[index], 1 << 20) < F(limit) * allowed[0], 'full carried reported split ratio')
    optimum = sum(row['optimal_residual'] for row in read('carried_flow_h20.json'))
    lo, hi = bounds(optimum, data['rounding_error_upper_units'], 1 << 20, allowed)
    need(F('0.00621942265') < lo <= hi < F('0.00621942660'), 'full carried optimum interval')

    high_rows = {
        75: (72, 946498, 1669, 89, '2.09e-21', {
            '50781706253437442251879': ('1.0107786968', '1.0107787069'),
            '60226439219176732679271': ('0.7381461720', '0.7381461809'),
            '69671172184916023106663': ('0.7256782487', '0.7256782620'),
        }),
        90: (83, 1352207, 1463, 110, '1.96e-27', {
            '1246201574395779596013403703': ('0.8955026585', '0.8955026776'),
            '1865171594038469733462965815': ('0.6314491773', '0.6314492009'),
        }),
    }
    for h, (r, profiles, donors, samples, limit, intervals) in high_rows.items():
        data = read(f'high_competition_h{h}_r{r}.json')
        need((data['native_profiles_examined'], data['donor_count'], data['independent_native_sample_checks']) == (profiles, donors, samples), f'h{h} full donor competition census')
        need({row['x'] for row in data['selected']} == set(intervals), f'h{h} selected positive sources')
        scale = data['rho_scale']
        cost = F(0)
        for row in data['selected']:
            lo, hi = [F(z, scale) for z in row['rho_interval_units']]
            left, right = map(F, intervals[row['x']])
            need(left < lo <= hi < right, f'h{h} exact displayed sharing interval for {row["x"]}')
            cost += F(row['residual_upper'])
        need(cost < F(limit) * allowance(h)[0], f'h{h} selected residual ratio')

    for h, size, slack, depths in [(75, 4515, 52263116138, 77), (90, 6232, 29015163987, 89)]:
        data = read(f'local_transport_h{h}.json')
        need(data['native_union_size'] == size, f'h{h} local native union')
        need(len(data['rows']) == depths, f'h{h} all positive-demand depths')
        need(data['deficiency_upper_units'] == 0, f'h{h} every local Hall inequality')
        need(min(row['minimum_Hall_margin_units'] for row in data['rows']) == slack, f'h{h} exact minimum local Hall margin')
    local_control = read('local_transport_h4.json')
    need(local_control['native_union_size'] == 1 and local_control['deficiency_upper_units'] > 0, 'x27 has no native exchange donor and positive residual')

print('All displayed finite bounds checked with rational comparisons from fresh capacities.')
