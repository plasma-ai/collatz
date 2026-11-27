"""Regression evidence for the uniform packet-exit inverse-odd barrier.

The proof is L5253, beside the source-elimination claims. Finite cut checks corroborate, but do not replace,
the potential argument uniform in packet length and inverse clock.
"""

from fractions import Fraction as F

from .frontier import frontier
from .stages import c, check


def potential_cube(n):
    return {5: 125, 7: 375, 10: 1125}.get(n, n**3)


def minus(n):
    return (3*n-1)//2 if n % 2 else n//2


def full_cut(t, q, b):
    rows = [(b, 0, '')]
    count = 0
    for r in range(t+1):
        den = 2**(t-r)
        for B, k, path in rows:
            delta = F(2**r*3**q, 2**t*3**k)
            check(delta >= 1 and B >= 0, ('cut_bound', t, q, r, B, k))
        count += len(rows)
        if r < t:
            following = []
            for B, k, path in rows:
                following.append((B, k, path+'E'))
                if (B-den//2) % 3 == 0:
                    following.append(((B-den//2)//3, k+1, path+'O'))
            rows = following
    check(sorted(rows) == frontier(t, b), 'independent frontier recurrence')
    small = []
    for beta, k, path in rows:
        delta = F(3**q, 3**k)
        if beta in (1, 2, 3, 4, 5, 8):
            check(delta >= beta, ('small_positive_cut', beta, delta))
            small.append([beta, str(delta), k, path])
        if beta == 0:
            check(delta >= 1, 'zero_cut')
    return {'clock': t, 'forward_odds': q, 'total_cut_nodes': count,
            'integer_leaves': len(rows), 'small_positive_leaves': sorted(small),
            'zero_leaves': [[k, path] for beta, k, path in rows if beta == 0]}


def run():
    # The infinite odd range is discharged by monotonicity of 6n/(3n-1).
    check(F(54, 26)**3 <= 9, 'odd boundary at nine')
    check(2**3 <= 9, 'even boundary')
    for n in (5, 7, 10):
        check(27**(n % 2)*potential_cube(n) == 9*potential_cube(minus(n)),
              ('cycle_equality', n))
    for n in range(5, 1001):
        if minus(n) >= 5:
            check(27**(n % 2)*potential_cube(n) <= 9*potential_cube(minus(n)),
                  ('potential', n))
        check(potential_cube(n) >= n**3, ('potential_majorizes', n))

    small_minus = {n: [] for n in (7, 10, 11, 12, 13, 14, 19)}
    for n in small_minus:
        current, seen = n, set()
        while current not in seen:
            seen.add(current)
            small_minus[n].append(current)
            current = minus(current)
        check(current in (1, 5, 7, 10), ('unexpected_small_minus_cycle', n))

    cuts = []
    for length in range(3, 9):
        t, q = 3*length+2, 2*length+1
        b = 5*3**q-7*2**(t-1)
        canonical = full_cut(t, q, b)
        other = full_cut(t+1, q+1, 3*b+2**t)
        cuts.append({'packet_length': length, 'canonical_fiber_endpoint': canonical,
                     'other_fiber_endpoint': other})

    # A positive control where the negative-shadow cancellation does exist.
    witness = next((row for row in frontier(5, 49) if row[0] == -1), None)
    check(witness is not None, 'negative cut positive control absent')
    controls = []
    for multiplier, sign in ((3, 1), (3, -1), (5, 1)):
        x, y = 93, 61
        for _ in range(5):
            x = c.step(x, multiplier, sign)
        for _ in range(6):
            y = c.step(y, multiplier, sign)
        check((x == y) == (multiplier == 3 and sign == 1), ('fork_control', multiplier, sign))
        controls.append({'map': [multiplier, sign], 'T5_93': x, 'T6_61': y})

    result = {'standing': 'Author-recorded barrier; no extinction or convergence claim.',
              'potential': {'lambda_cube': 9, 'V_cubes': {'5': 125, '7': 375, '10': 1125},
                            'odd_boundary_cube': str(F(54, 26)**3), 'regression_limit': 1000},
              'small_minus_trajectories': small_minus, 'cut_regressions': cuts,
              'negative_shadow_positive_control': list(witness), 'literal_map_controls': controls}
    return result
