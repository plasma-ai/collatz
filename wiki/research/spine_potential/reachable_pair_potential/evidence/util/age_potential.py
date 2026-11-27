"""Exact first tests for age-discounted first-hit potentials.

Common reciprocal age fails at an actual record.  Source-dependent age
A(y)=2**y is tested on a finite set of edges with rigorous bounds for ALL
omitted sources.  A separate analytic envelope covers noncyclic
inputs through (Y+1)*2**(Y/2); it does not complete additional orbits.
"""
from fractions import Fraction as F
import json


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def step(x, sign=1, multiplier=3):
    return (multiplier*x+sign)//2 if x % 2 else x//2


def first_hits(y):
    x, c, t, seen = y, F(1), 0, set()
    while x not in seen:
        seen.add(x)
        yield x, c, t
        c *= F(3 if x % 2 else 1, 2)
        x = step(x)
        t += 1
        require(t < 20000, 'finite fixture bound')
    require(x in (1, 2), 'completed source has expected terminal cycle')


def common_age_witness():
    pair = []
    for y in (27, 82):
        path = list(first_hits(y))
        x, c, t = next(row for row in path if row[0] == 4616)
        require(t == 45, 'phase-zero time')
        require(all(row[0] < x for row in path[:t]), 'actual record prefix')
        nextrow = path[t+1]
        require(nextrow[0] == 2308 and 2308 % 3 == 1,
                'only-even predecessor at next endpoint')
        require(c == F(3**(33 if y == 27 else 32), 2**45),
                'guarded source clock')
        demand = c*c/F((t+1)*(t+2))
        pair.append({'source': y, 'time': t, 'clock': str(c),
                     'age_demand': str(demand)})
    c = F(pair[0]['clock'])
    demand = c*c/F(46*47)
    require(demand > 4, 'one source already defeats common reciprocal age')
    # Thus f_q(4616)-f_q(2308) >= (demand-4)/4616**2 > 0.
    return {'edge': [4616, 2308], 'sources': pair,
            'single_source_difference_lower': str((demand-4)/4616**2)}


def overlap_fixture():
    terms = []
    for y, expected in ((19, F(9, 16)), (56, F(3, 16))):
        x, c, t = next(row for row in first_hits(y) if row[0] == 11)
        require(c == expected and t == 4, '19/56 full first-hit guards')
        age_scale = 1 << y
        value = c*c*F(age_scale, age_scale+t)/x**2
        require(value > 0, 'both source terms are retained separately')
        terms.append({'source': y, 'time': t, 'clock': str(c),
                      'normalized_aged_term': str(value)})
    return {'endpoint': 11, 'separate_source_terms': terms}


def common_age_barrier_checks():
    # Necessity: Delta q(k) <= 4*(4/9)**k for k>=2.
    rows = []
    for k in range(2, 21):
        y, target = 2**k-1, 3**k-1
        x, c = y, F(1)
        for _ in range(k):
            require(x % 2 == 1, 'every prefix guard is odd')
            x = step(x)
            c *= F(3, 2)
        require(x == target and x % 2 == 0, 'exact all-odd endpoint')
        z = x//2
        require(z % 3 == 1 and y != z, 'only-even predecessor source distinction')
        rows.append({'k': k, 'source': y, 'endpoint': x,
                     'necessary_drop_upper': str(4/c**2)})
    # sqrt(2)/9 + sqrt(2/3) < 1, with rational upper enclosures.
    require(F(1415, 1000)**2 > 2, 'sqrt2 upper')
    require(F(817, 1000)**2 > F(2, 3), 'sqrt2over3 upper')
    require(F(1415, 9000)+F(817, 1000) < 1, 'critical discounted contraction')
    require(3**3 > 2**4, 'all-odd contradiction exponential comparison')
    return {'all_odd_fixtures': rows, 'critical_contraction_upper':
            str(F(1415, 9000)+F(817, 1000)), 'comparison': '27 > 16'}


def source_age_edges(Y=512):
    D = 1 << 512
    lower, counts, visits = {}, {}, 0
    for y in range(1, Y+1):
        age_scale = 1 << y
        for x, c, t in first_hits(y):
            value = c*c*F(age_scale, age_scale+t)/x**2
            units = (value.numerator*D)//value.denominator
            lower[x] = lower.get(x, 0)+units
            counts[x] = counts.get(x, 0)+1
            visits += 1
    failures, smallest = [], None
    rows = []
    even_tail = F(1, (1 << Y)*(Y+1)**2)
    for x in sorted(lower):
        z = step(x)
        g = F(3*x, 3*x+1) if x % 2 else F(1)
        fz_lower = F(lower[z], D)
        fx_upper = F(lower[x]+counts[x], D)
        delta_lower = fz_lower-g**8*fx_upper
        # Source z is a guaranteed new summand if omitted and noncyclic.
        # Every endpoint here is proved to enter {1,2}; z>Y>=2 is noncyclic.
        if z > Y:
            delta_lower += F(1, z*z)
        if x % 2:
            require(F(1, (1 << (Y+1))+1) <= 1-g**6,
                    'all omitted odd-edge source contributions nonnegative')
        else:
            delta_lower -= even_tail
        normalized = delta_lower*z*z
        if smallest is None or normalized < smallest[0]:
            smallest = (normalized, x, z)
        if delta_lower <= 0:
            failures.append({'edge': [x, z], 'scaled_lower_float': float(normalized)})
        if x in (1, 2, 5, 7, 8, 11, 27, 41, 4616, 9232, 19682):
            rows.append({'edge': [x, z], 'scaled_lower_float': float(normalized),
                         'scaled_lower_exact': str(normalized),
                         'positive_certified': delta_lower > 0})
    # All endpoints outside the finite union have no sources <=Y.  For a
    # noncyclic input, its successor is a new source relative to that input,
    # and this self-source together with the geometric age tail
    # certify the even edge through R; the odd edge uses the sourcewise sign.
    R = (Y+1)*(1 << (Y//2))
    require(Y % 2 == 0 and R*R*even_tail == 1,
            'closed finite-source envelope')
    require(R*3+1 < (1 << (Y+1))+1,
            'omitted odd-source sign throughout envelope')
    require(max(lower) < R, 'all explicitly checked edges are in envelope')
    return {'original_sources_completed': Y, 'first_hit_terms': visits,
            'edges_with_all_source_enclosures': len(lower),
            'maximum_endpoint': max(lower), 'fixed_point_denominator_bits': 512,
            'failure_count': len(failures), 'failed_lower_bounds': failures[:30],
            'minimum_scaled_lower': str(smallest[0]),
            'minimum_edge': [smallest[1], smallest[2]], 'selected_edges': rows,
            'all_edges_certified': not failures,
            'noncyclic_edge_envelope': str(R),
            'envelope_scope': 'x <= R and x noncyclic; known cycle edges checked separately'}


def controls():
    minus_clock = F(1)
    x = 5
    for _ in range(3):
        minus_clock *= F(3 if x % 2 else 1, 2)
        x = step(x, sign=-1)
    require(x == 5 and minus_clock**2 == F(81, 64), 'minus cycle obstruction')
    five_clock = F(1)
    x = 1
    for _ in range(5):
        five_clock *= F(5 if x % 2 else 1, 2)
        x = step(x, multiplier=5)
    require(x == 1 and five_clock == F(25, 32), 'five-map ordinary cycle')
    require(F(1, 4)+F(25, 4)*F(1, 5) == F(3, 2), 'five-map diagonal')
    # U(x)=2x+1 has exactly the earlier positive ray points as ancestors.
    # Exact fractions suffice for the first actual Bellman failure.
    vals, failure = [], None
    for M in range(15):
        x = 2**(M+1)-1
        total = F(0)
        for j in range(M+1):
            y = 2**(j+1)-1
            age_scale = 1 << y
            total += F(2**(2*(M-j))*age_scale,
                       x*x*(age_scale+M-j))
        vals.append(total)
        if M:
            previous = 2**M-1
            g = F(2*previous, 2*previous+1)
            delta = vals[M]-g**8*vals[M-1]
            if delta < 0:
                failure = {'edge': [previous, x], 'time': M-1,
                           'difference_negative': True,
                           'difference_exact': str(delta),
                           'difference_float': float(delta)}
                break
    require(failure is not None, 'growing ray must defeat age candidate Bellman')
    return {'minus_cycle_clock': str(minus_clock),
            'minus_cycle_trace_multiplier': str(minus_clock**2),
            'five_cycle_clock': str(five_clock), 'five_diagonal': '3/2',
            'affine_ray_source_age_failure': failure}


if __name__ == '__main__':
    print(json.dumps({'common_reciprocal_age': common_age_witness(),
                      'overlap_fixture': overlap_fixture(),
                      'common_age_class': common_age_barrier_checks(),
                      'source_dependent_age': source_age_edges(),
                      'controls': controls()}, indent=2))
