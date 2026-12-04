"""Check declared coverage and finite outcomes from this invocation's outputs."""
from fractions import Fraction as Q
import json

from locations import OUTPUT
from straightening_check import need


def read(name):
    return json.loads((OUTPUT / (name + '_result.json')).read_text())


s = read('straightening')
need(s['elementary']['words_checked'] == 16380, 'all short-word extrema cases')
need(len(s['native_controls']) == 3, 'all native nonzero controls')
need([r['straightened'] for r in s['prefixes']] == [166, 99, 16478], 'complete prefix sizes')
need(all(r['original'] == r['straightened'] for r in s['prefixes']), 'native core comparisons')
p = read('pd_strip')
need(len(p['witnesses']) == 12, 'both pd orders at six sizes')
need(all(r['source_depth'] <= 3 and r['endpoint_depth'] == 1 for r in p['witnesses']), 'pd depths')
need(Q(p['witnesses'][-1]['center']) > 27000, 'large ordinary affine center')
i = read('interior_analysis')
need(i['sizes'] == {'12': [2, 0], '18': [1, 2], '27': [19, 6],
                   '40': [188, 71], '60': [9601, 1550], '91': [4616928, 271401]},
     'full six-label sizes')
need(i['prefix_pairs'] == 585 and i['prefix_failures_q9_q27'] == [15, 0], 'prefix pair failures')
need(all(max(r['common_scaled_defects']) <= 0 for r in i['profiles']), 'both full common blocks contract')
need(i['corrections'] == {'-1': 19, '1': 20, '0': 127}, 'actual correction signs')
need((i['exchange']['active'], i['exchange']['isolated']) == (55, 40), 'adjacent exchange failures')
need(i['exchange']['witness']['p'] == 1166016130152597608, 'ordinary isolated witness')
need(i['telescoping'] == {'exact_label_cases': 400, 'signed_identities': 18}, 'telescoping coverage')
t = read('type_analysis')
expected = [('none', 1, 6521, Q(259739, 1020)),
            ('counts', 16, 9056, Q(3655198564867, 14555197800)),
            ('counts_terminal', 25, 9997, Q(24794039024529701, 99074376104880))]
upper = []
for mode, roots, nodes, budget in expected:
    v = t['results'][mode]
    tree = v['tree60']
    need((tree['roots'], tree['internal_nodes'], tree['leaves']) == (roots, nodes, 1020), 'complete typed tree')
    need(Q(tree['energy']) == Q(tree['budget']) == budget, 'whole-tree variance identity')
    need(Q(v['actual_error']) == Q(v['marginal_error']) == 0, 'finite full path errors')
    upper.append(Q(v['total_upper']))
need(0 < upper[2] < upper[1] < upper[0] < Q(1028, 10**13), 'rigorous weighted upper bounds')
packet = read('packet_transfer')
need(len(packet['identities']) == 24 and len(packet['resonances']) == 21, 'packet identity coverage')
a = packet['actual_packet_test']
need((a['formal_words'], a['packets'], a['actual']) == (7739, 1509, 166), 'whole packet reconstruction')
need((a['actual_nonempty_packets'], a['relevant_singleton_packets']) == (95, 82), 'packet occupancy')
need(Q(a['within_packet_covariance']) == Q(43, 12) and
     Q(a['total_covariance']) == Q(-137, 111) and
     Q(a['between_packet_covariance']) == Q(-713, 148), 'missing between-packet term')
full = read('full_type_transfer')
need(len(full['exact_identities']) == 24 and len(full['character_tests']) == 43, 'full type coverage')
need(all(r['window_below_843e4'] for r in full['character_tests']), 'outward-rounded window inequalities')
need(all(r['above_word_square_root'] for r in full['character_tests'] if r['packet_resonant_frequency']),
     'unit-constant unweighted counterexamples')
f = read('future_phase_transfer')
need([r['ordinary_values'] for r in f['full_bands']] == [2, 1, 19, 188], 'future phase reconstruction')
need((f['native']['formal_words'], f['native']['ordinary_values']) == (11628, 467), 'native future type')
need([r['coefficients'] for r in f['native']['cells']] == [[1, 1, 1, 0], [1, 1, 1, 1], [0]*4, [0]*4],
     'selected future coefficients')
r = read('repetition')
need((r['words'], r['pairs'], r['max_agreement']) == (411, 841317, 21), 'periodic comparison coverage')
need(Q(r['max_ratio_2^L_over_bound']) == 1 and all(r['controls'].values()), 'sharp periodic bound and controls')
print('Declared finite coverage and outcomes passed; uniform estimates remain open.')
