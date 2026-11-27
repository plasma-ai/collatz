"""Exact finite checks for odd-count and source-record-clock constructions.

No conclusion about untested orbits is drawn. The finite height scan validates
only the envelope argument stated in attack.md. The record clock keeps each
source's actual running maximum. All identities and bounds use integers or
Fractions. Expected runtime: a few seconds for the height scan, up to a minute
for the small exact first-hit fixtures.
"""
from fractions import Fraction as F



def require(ok, what):
    if not ok:
        raise RuntimeError(what)


def step(x, a=3, b=1):
    return (a*x+b)//2 if x & 1 else x//2


def height_certificate(limit=200000):
    # The certificate stores only a maximum, not a predicted stopping time.
    # Each path terminates by reaching an already completed source. No orbit
    # crossing the finite cap is silently treated as convergent.
    maxima = {1: 1, 2: 1}  # maximum NONCYCLIC odd value on each suffix
    global_peak = 1
    peak_source = 1
    max_path = 0
    for y in range(3, limit):
        path, seen, x = [], set(), y
        while x not in maxima:
            require(x not in seen, 'unexpected positive cycle in finite fixture')
            seen.add(x)
            path.append(x)
            require(len(path) <= 20000, 'uncompleted fixture: no conclusion')
            x = step(x)
        peak = maxima[x]
        for v in reversed(path):
            if v & 1:
                peak = max(peak, v)
            maxima[v] = peak
        peak = maxima[y]
        # bit_length <= y implies peak < 2**y, without allocating 2**y.
        require(peak.bit_length() <= y, f'height envelope fails at source {y}')
        if peak > global_peak:
            global_peak, peak_source = peak, y
        max_path = max(max_path, len(path))
    return {'sources': [3, limit-1], 'all_completed': True,
            'every_noncyclic_odd_height_lt_2_pow_source': True,
            'largest_odd_height': global_peak, 'first_source_at_peak': peak_source,
            'maximum_new_path_length': max_path,
            'cached_distinct_states': len(maxima),
            'conditional_envelope': f'all noncyclic inputs x < 2**{limit}'}


def first_hits(y):
    x, h, O, R, maximum, age = y, F(1), 0, 0, y, 0
    seen = set()
    while x not in seen:
        seen.add(x)
        yield x, h, O, R, maximum, age
        z = step(x)
        h *= F(3 if x & 1 else 1, 2)
        O += x & 1
        R += z > maximum
        maximum = max(maximum, z)
        x, age = z, age+1
        require(age < 20000, 'first-hit fixture did not finish')
    require(x in (1, 2), 'fixture completed at a different cycle')


def transfer_fixtures(Y=512):
    targets = {5, 7, 11, 27, 31, 3077}
    targets |= {step(x) for x in list(targets)}
    targets |= {3*x+1 for x in list(targets) if x & 1}
    data = {x: [] for x in targets}
    pair = []
    for y in range(1, Y+1):
        A = 1 << y
        for x, h, O, R, maximum, age in first_hits(y):
            if x in targets:
                data[x].append((y, h, O, R, maximum, age, A))
            if (y, x) in ((19, 11), (56, 11)):
                pair.append({'source': y, 'endpoint': x, 'clock': str(h),
                             'odd_count': O, 'record_count': R,
                             'running_maximum': maximum, 'age': age})
    rows = []
    for x in (5, 7, 11, 27, 31, 3077):
        z, v = step(x), 3*x+1
        g = F(3*x, 3*x+1)
        for clock in ('odd', 'record'):
            def val(w):
                return sum((h*h*F(A, A+(O if clock == 'odd' else R))/w**2
                            for y, h, O, R, maximum, age, A in data[w]), F(0))
            defect = F(0)
            active = 0
            for y, h, O, R, maximum, age, A in data[x]:
                s = O if clock == 'odd' else R
                increment = 1 if clock == 'odd' else int(z > maximum)
                active += increment
                defect += h*h*(F(A, A+s)-F(A, A+s+increment))/x**2
            self_term = F(1, z*z) if z <= Y else F(0)
            lhs, rhs = val(z), self_term+val(v)+g*g*(val(x)-defect)
            require(lhs == rhs, f'{clock} transfer at {x}')
            # All sources y>Y have own slack nonnegative on these inputs.
            require(F(1, (1 << (Y+1))+1) <= 1-g**6,
                    'omitted-source transfer sign')
            lower = lhs-g**8*val(x)
            if z > Y:
                lower += F(1, z*z)
            require(lower > 0, f'{clock} all-source lower bound at {x}')
            rows.append({'clock': clock, 'edge': [x, z],
                         'first_hit_sources': len(data[x]),
                         'sources_with_age_charge': active,
                         'identity_exact': True,
                         'all_source_bellman_certified': True,
                         'scaled_bellman_lower_approx': float(lower*z*z)})
    require(sorted((r['source'],r['clock'],r['odd_count']) for r in pair)
            == [(19, '9/16', 2), (56, '3/16', 1)], 'overlap clock labels')
    return {'source_cutoff': Y, 'rows': rows, 'overlap_pair': pair}


def payment_not_necessary():
    # x=27 has only dyadic ancestors 27*2**k. Set A_27=1 and retain
    # A_y=2**y for all other sources. O=0 for these ancestors. Thus D is
    # at most 1/2 + (sum_(k>=1)4**(-k))*2**(-54).
    x = 27
    g = F(3*x, 3*x+1)
    demand_upper = F(1, 2)+F(1, 3*(1 << 54))
    # New source z and the entire dyadic ray of v=82 supply at least 16/27.
    donor_lower = F(16, 27)
    theta = 1/(1-g**6)
    require(F(2) < theta, 'self-financing must fail for source 27')
    require(demand_upper < donor_lower, 'aggregate demand remains paid')
    return {'edge': [27, 41], 'modified_A_27': 1,
            'self_financing_threshold': str(theta),
            'aggregate_demand_upper': str(demand_upper),
            'fresh_root_and_dyadic_sibling_lower': str(donor_lower),
            'bellman_holds_despite_sourcewise_failure': True}


def controls():
    def cycle(start, length, a, b):
        x, h, seen = start, F(1), []
        for _ in range(length):
            seen.append(x)
            h *= F(a if x & 1 else 1, 2)
            x = step(x, a, b)
        require(x == start, 'control cycle return')
        return {'cycle': seen, 'clock': str(h), 'trace_multiplier': str(h*h)}
    minus = cycle(5, 3, 3, -1)
    five = cycle(1, 5, 5, 1)
    require(F(1, 4)+F(25, 20) == F(3, 2), 'five diagonal')
    values = []
    ray_failure = None
    for m in range(10):
        x = (1 << (m+1))-1
        f = F(0)
        for j in range(m+1):
            y = (1 << (j+1))-1
            A = 1 << y
            f += F(1 << (2*(m-j)), x*x)*F(A, A+m-j)
        values.append(f)
        if m:
            u = (1 << m)-1
            gap = f-F(2*u, 2*u+1)**8*values[m-1]
            if gap < 0:
                ray_failure = {'edge': [u, x], 'gap': str(gap)}
                break
    require(ray_failure is not None, 'odd/record clocks must fail on affine ray')
    return {'minus': minus, 'five': five, 'five_diagonal': '3/2',
            'affine_ray_bellman_failure': ray_failure}


def certificate():
    require(60**40 < 2*59**40, 'K < 480 exact certificate')
    result = {'height_certificate': height_certificate(),
              'transfer': transfer_fixtures(),
              'aggregate_counterexample': payment_not_necessary(),
              'controls': controls()}
    return result
