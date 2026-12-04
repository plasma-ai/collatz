"""Retained exact checks for mixed-motif clocks and their scoped consumers."""

from fractions import Fraction as F

from source_clock_checks import (
    clock_consumer, lower_certificates, need, quotient_record, repeated_body_fall, v2,
)
from mixed_bank import bank, native_prefix_with_exit
from mixed_families import (
    coefficients, cone_failure_and_repair, cone_minimum_checks, controls,
    general_lattice_checks, parameterized_families, source, thue_morse_tests,
)
from mixed_lattice import clock_search, native_replay
from mixed_reconstruction import certificate


def originals():
    return ([27, 41] + [((1 << (6*k+2))-13)//9 for k in range(1, 25)]
            + [(-19*pow(11, -1, 1 << d)) % (1 << d) for d in (8, 16, 32, 64)])


def source_repairs(spec, quick):
    row = lower_certificates(63)
    need((row['T'], row['A'], row['free_t']) == (15, 21, 0), 'post-exhaustion witness')
    need(row['post_t'] > 2*(63).bit_length()+1, 'false remainder allowance')
    row = lower_certificates(3739)
    bound = F(row['optimized'])
    need(row['T'] == 18 and bound == F(3851, 81), 'all-suffix comparison witness')
    need(not row['optimized_pays'] and row['GSC3'], 'certificate failure is not GSC3 failure')
    need((1 << 18)*bound.denominator**3 == 139314069504, 'cleared required value')
    need((bound.numerator+bound.denominator)**3 == 60791173568, 'cleared available value')
    for p, key, expected in ((91, 'boundary_exhaustion', (5, 7, 175, 4)),
                             (27, 'step_exhaustion', (4, 5, 71, 3))):
        record = quotient_record(p)[key]
        need(tuple(record[k] for k in ('t', 'A', 'n', 'post')) == expected,
             'precision reserve witness')
        need(not record['reserve_pays'], 'precision reserve is insufficient')
    for p, wanted in ((27, 5), (63, 5), (3739, 173), (4591, 83419),
                      (4064103, 541789067)):
        record = quotient_record(p)
        need(record['prefixes'][-1]['N'] == wanted, 'retained exact quotient')
    for k in (1, 2, 3, 8, 16, 32, 64):
        repeated_body_fall(k)
    for p in originals():
        clock_consumer(p)
    return 'exact failed source bounds; quotient repair; 30 complete conditional banks'


def families(spec, quick):
    need(cone_minimum_checks() == 2044, 'independent cone minimum checks')
    failure = cone_failure_and_repair()
    need(failure['p'] == 47088540050221127 and failure['h'] == 19,
         'native bounded-comparison failure')
    need(F(failure['all_prefix_cone_upper']) == F(288234529554749819, 830680607615),
         'all-prefix comparison upper bound')
    need(len(parameterized_families()) == 19, 'parameterized family sample coverage')
    rows = thue_morse_tests()
    need(len(rows) == 10 and rows[-1]['h'] == 768 and rows[-1]['source_bits'] == 2305,
         'aperiodic family coverage')
    check = general_lattice_checks()
    need(check['even_residue_classes'] == 37448 and not check['finite_Euclidean_candidate_misses'],
         'general-residue implementation check')
    need([c['D'] for c in controls()] == [4, 2224, -36, -48], 'native controls')
    return 'bounded-window failure and repair; 19 family samples; 10 aperiodic words; controls'


def certificates(spec, quick):
    max_h = 16 if quick else 24
    stack = [(0, 0, '', F(0))]
    inverses = {h: pow(9**h, -1, 2*8**h) for h in range(max_h+1)}
    count = 0
    odd_current_failures = 0
    while stack:
        h, C, word, old_lower = stack.pop()
        historical = old_lower
        if h:
            M = 2*8**h
            p = ((8**h-C)*inverses[h]) % M
            Y = p+5
            lower, _, _, _ = certificate(Y, M, h, False)
            historical = max(historical, lower)
            need(historical >= 1 << h, 'odd historical certificate')
            odd_current_failures += lower < 1 << h
            even_lower, witness, _, _ = certificate(Y, M, h, True)
            need(even_lower >= 1 << h and witness is not None, 'current bounded-height certificate')
            need(Y >= 1 << h, 'MC2 on enumerated words')
            if h <= 12:
                native_replay(p, word)
                hh, cc = coefficients(word)
                need((hh, cc) == (h, C), 'native composition cross-check')
            count += 1
        if h+1 <= max_h:
            stack.append((h+1, 9*C+5*8**h, word+'f', historical))
        if h+2 <= max_h:
            stack.append((h+2, 81*C+73*8**h, word+'g', historical))
    need(count == (4179 if quick else 196416), 'complete mixed-word enumeration')
    if not quick:
        need(odd_current_failures > 0, 'odd current certificates have the retained limitation')
    return f'all {count} words of weight <= {max_h}; fixed-height reconstruction only'


def finite_clock(spec, quick):
    # The theorem's full finite domain is retained even in quick mode.
    result = clock_search(84)
    need(not result['MC2_failures'], 'all inspected words obey MC2')
    need(result['source_range_tree_uncensored'], 'no depth-censored small-source branch')
    need((result['examined'], result['pruned']) == (2307290, 1153646),
         'exhaustive source-tree coverage')
    h, record = result['max_unpruned']
    need(h == 35 and record == {'p': 12886656725813105623599943,
                               'word': 'ggfgfgfgfggffffgfggffffg'}, 'maximum-weight witness')
    need(source(record['word']) == record['p'], 'least-source witness')
    native_replay(record['p'], record['word'])
    return 'all weights <=84; every p+5<2^84 has maximal completed mixed weight <=35'


def banks(spec, quick):
    cases = originals() + [71, 89947]
    for p in cases:
        word, h = native_prefix_with_exit(p)
        need(p+5 >= 1 << h, 'completed source clock at actual exit')
        bank(p, word, exit_last=True)
    for k in (1, 2, 4, 8, 16, 32, 64):
        p = (-73*pow(17, -1, 1 << (6*k+1))) % (1 << (6*k+1))
        bank(p, [1, 1, 2, 2]*k)
    # Positive rational sources do not supply the integer clock.
    p = F(5267, 585)
    need(p+5 < 16, 'positive rational clock failure')
    n = p
    for exponent in [1, 2]*4:
        raw = 3*n+1
        need(v2(raw.numerator)-v2(raw.denominator) == exponent, 'native rational word')
        n = raw/(1 << exponent)
    need(n == F(1133, 65), 'rational terminal')
    return '32 actual originals through their first incompatible edge; repeated g; rational control'
