"""Exact side maxima and finite lower-bound tests for inverse clocks.

All orbit claims are finite.  Complete small-source orbits certify the
displayed inverse maxima against every inverse length, not a depth cap.
"""

from fractions import Fraction as F
from math import comb
from .joins import aff, finite_orbit, orbit, realize, require

def best_clocks(targets):
    """The affine positive-carry bound excludes sources y>x at clock >=1."""
    best = {x: (F(1), x, 0, 0) for x in targets}
    for y in range(1, max(targets) + 1):
        rows = finite_orbit(y)
        for m, (x, q) in enumerate(rows):
            if x not in best:
                continue
            clock = F(3**q, 2**m)
            if clock > best[x][0]:
                best[x] = (clock, y, m, q)
    return best


def run_checks():
    report = {}
    # The two exponent inequalities used by the subcritical budget have
    # integer certificates.  No floating-point comparison supplies a premise.
    require(3**5 < 2**8, 'log2(3/2) < 3/5')
    p, q = F(1999, 2000), F(122, 125)
    require(p - F(999, 1000) == F(1, 2000), 'long-path exponent margin')
    require(p*q - F(39, 40) == F(8, 15625), 'short-path exponent margin')
    alpha = F(999, 1000)
    require(F(128, 125)*F(39, 40) == F(624, 625) < alpha,
            'short-path distribution exponent')
    require(32*p/(p-alpha) == 63968 < 2**16,
            'distribution-to-moment constant')
    require(5**40 < 2**55*3**24, 'binomial exceptional-count certificate')
    require(3**24 < 2**39, 'state-compression certificate')
    report['exponent_certificates'] = {
        'p': str(p), 'short_path_decay': str(q),
        'long_margin': str(p-F(999, 1000)),
        'short_margin': str(p*q-F(39, 40)),
        'distribution_exponent': str(alpha),
        'improved_moment_constant': 63968,
    }

    # Endpoint clock >=1 is necessary for a prefix to have no homogeneous
    # descent.  It is enough for the counting upper bound, so this census
    # deliberately counts a superset of the allowed maximizing-source heads.
    counts = []
    for k in range(1, 81):
        E = sum(comb(k, a) for a in range(k+1) if 3**a >= 2**k)
        require(E**40 <= 2**(39*k), 'exceptional parity-head count')
        counts.append((k, E))
    for k in range(1, 14):
        endpoint_count = 0
        for y in range(1, 2**k+1):
            rows = orbit(y, k)
            endpoint_count += (3**rows[-1][1] >= 2**k)
        require(endpoint_count == counts[k-1][1], 'actual integer parity census')
    report['source_head_census'] = {
        'binomial_bounds_through_length': 80,
        'actual_integer_residue_checks_through_length': 13,
    }

    rows = orbit(27, 59)
    target_sides = {}
    for s, (x, odd_count) in enumerate(rows[:-1]):
        if x & 1:
            target_sides[s] = (3*x+1, F(1, 3))
        elif x % 6 == 4:
            target_sides[s] = ((x-1)//3, F(3))
    require(len({z for z, _ in target_sides.values()}) == len(target_sides),
            'distinct transient side vertices')
    best = best_clocks({z for z, _ in target_sides.values()})
    details, source_ids, betas = [], set(), [F(0)]*59
    for s, (z, rho) in target_sides.items():
        clock, y, m, odd_count = best[z]
        ys = orbit(y, m)
        require(ys[-1] == (z, odd_count), 'inverse winner hits actual side')
        require(all(3**a >= 2**j for j, (_, a) in enumerate(ys)),
                'a clock maximizer has no homogeneous descent in its head')
        require(y not in source_ids, 'different transient sides have disjoint sources')
        source_ids.add(y)
        x, main_count = rows[s]
        A = F(3**main_count, 2**s)
        beta = rho*clock/A
        Ln = F(2**(s+1)*rows[s+1][0], 3**rows[s+1][1])
        require(beta*y <= Ln, 'the original physical source guard')
        word = ''.join(str(v & 1) for v, _ in ys[:-1])
        M, P, C = aff(word)
        require((2**M*z-C) % 3**P == 0, 'full incoming ternary conductor')
        require((2**M*z-C)//3**P == y, 'the same positive integer source')
        betas[s] = beta
        details.append({'s': s, 'x': x, 'side': z, 'source': y,
                        'length': m, 'count': odd_count, 'clock': str(clock),
                        'beta': str(beta), 'word': word})
    require(betas[44] == F(2**44, 3**33), 'retained pointwise obstruction')
    require(betas[44] < F(1, 45), 'pointwise linear-time arrival lower bound fails')
    final_L = F(2**59*rows[59][0], 3**rows[59][1])
    for threshold in sorted({b for b in betas if b > 0}):
        count = sum(b >= threshold for b in betas)
        ratio = final_L/threshold
        # Raise the rational-exponent assertion to 1000; all arithmetic is exact.
        require(count**1000*ratio.denominator**999 <=
                32**1000*ratio.numerator**999,
                'full threshold distribution bound on the transient first-entry prefix')

    # A concrete return repair, stronger than a pointwise comparison: at
    # least 1/4 total relative side clock in each factor-two forward-clock
    # window.  Test complete factor-two windows inside the transient prefix.
    # Retain any failure with exact endpoints and sum; this is a finite
    # counterexample to that numerical bound, not to arbitrary constants.
    windows, failures = [], []
    clocks = [F(3**a, 2**t) for t, (_, a) in enumerate(rows)]
    for s in range(59):
        t = next((t for t in range(s+1, 60) if clocks[t] >= 2*clocks[s]), None)
        if t is None:
            continue
        total = sum(betas[s:t], F(0))
        row = {'start': s, 'end': t, 'A_start': str(clocks[s]),
               'A_end': str(clocks[t]), 'side_sum': str(total)}
        windows.append(row)
        if total < F(1, 4):
            failures.append(row)
    require(failures, 'factor-two window first test finds a failure at constant 1/4')
    decisive = next(row for row in windows if row['start'] == 43)
    require(decisive['end'] == 45, 'the decisive window is the first factor-two crossing')
    require(F(decisive['side_sum']) == F(43980465111040, 5559060566555523) < F(1, 100),
            'factor-two window first test also refutes constant 1/100')
    require(sum(b >= F(1, s+1) for s, b in enumerate(betas)) == 18,
            'finite first test of the linear-time arrival-rate repair')
    report['27_all_side_maxima'] = {
        'max_source_enumerated': max(z for z, _ in target_sides.values()),
        'complete_side_maxima': details,
        'linear_time_pointwise_failure': details[next(i for i, d in enumerate(details) if d['s'] == 44)],
        'factor_two_window_failures_at_one_quarter': failures,
        'factor_two_windows_checked': len(windows),
        'side_sum_through_time_59': str(sum(betas, F(0))),
        'threshold_distribution_exact_checks': len({b for b in betas if b > 0}),
        'linear_rate_positive_indices': [s for s, b in enumerate(betas) if b >= F(1, s+1)],
    }

    # Generalized early-head identity, checked directly rather than imported
    # from a stem classification.  Failure of its residue test remains open
    # to other heads and to unbounded numbers of runs.
    family_tests = 0
    for k in range(2, 19):
        for c in range(1, 32, 2):
            n, y = c*2**k-1, c*2**(k-1)-1
            if c % 4 != (-1)**k % 4:
                continue
            left, right = '1'*k+'00', '1'*(k-1)+'01'
            require(realize(left, n) == realize(right, y) == (c*3**k-1)//4,
                    'guarded early-head family')
            require(F(3**right.count('1'), 2**len(right)) /
                    F(3**left.count('1'), 2**len(left)) == 2,
                    'early-head family has strict weighted improvement')
            family_tests += 1
    report['guarded_early_head_family'] = {'exact_replays': family_tests,
                                          'k_range': [2, 18], 'odd_c_below': 32}

    # The coefficient-side contradiction is specific to 3x+1.  For 5x+1,
    # endpoint expansion is not a rare parity event.  On the minus cycle,
    # repeating the positive cycle raises the homogeneous multiplier.
    k = 40
    E5 = sum(comb(k, a) for a in range(k+1) if 5**a >= 2**k)
    require(E5**40 > 2**(39*k), 'the same exceptional-count bound fails for multiplier five')
    require(orbit(5, 3, a=3, b=-1)[-1] == (5, 2), 'minus-map 5,7,10 cycle')
    require(F(3**2, 2**3) > 1, 'minus-cycle clock has no finite inverse maximum')
    report['controls'] = {'five_endpoint_expansion_count_length_40': E5,
                          'minus_cycle_multiplier': '9/8',
                          'periodic_word_and_115_57_tests': 'checked by the joint evidence entry point'}

    return report
