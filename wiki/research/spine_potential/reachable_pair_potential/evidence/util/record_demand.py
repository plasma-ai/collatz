"""Finite-exit tests of the record-clock boundary, with exact enclosures.

The demand at x -> z sums only sources whose first exit from [1,z) is z.
Membership and its full clock/history are decidable in the finite interval.
A separate completed-source calculation certifies the pure-dyadic donor budget
on a finite endpoint envelope. It does not prove the global demand bound.
"""
from fractions import Fraction as F
from .record_clocks import first_hits, step, require



def exits_at(y, z):
    x, h, records, maximum = y, F(1), 0, y
    seen = set()
    while x < z and x not in seen:
        seen.add(x)
        t = step(x)
        if t == z:
            return x, h, records, maximum
        h *= F(3 if x & 1 else 1, 2)
        records += t > maximum
        maximum = max(maximum, t)
        x = t
    # Exit elsewhere, or a repeat below z. Both are finite decisions.
    return None


def exact_exit_fixtures():
    rows = []
    for x in (3, 5, 7, 11, 19, 27, 31):
        z = step(x)
        charged = {}
        D = F(0)
        for y in range(1, z):
            result = exits_at(y, z)
            if result is None:
                continue
            incoming, h, R, peak = result
            require(incoming == x and peak < z, 'unique in-interval predecessor')
            A = 1 << y
            D += h*h*F(A, (A+R)*(A+R+1))
            charged[y] = (h, R, peak)
        full = {}
        for y in range(1, z):
            for w, h, O, R, peak, age in first_hits(y):
                if w == x:
                    if z > peak:
                        full[y] = (h, R, peak)
                    break
        require(charged == full, 'first-exit family equals entire charged family')
        require(D < F(16, 27), 'pure dyadic donor budget in fixture')
        rows.append({'edge': [x, z], 'charged_sources': sorted(charged),
                     'demand': str(D), 'demand_approx': float(D),
                     'all_sources_included': True})
    return rows


def boundary_envelope(Y=512):
    unit = 1 << 512
    lower, count = {}, {}
    transfers = 0
    for y in range(1, Y+1):
        A = 1 << y
        for x, h, O, R, maximum, age in first_hits(y):
            z = step(x)
            if x <= 1 or z <= maximum:
                continue
            require(x & 1, 'only odd edges set a new record')
            term = h*h*F(A, (A+R)*(A+R+1))
            units = term.numerator*unit//term.denominator
            lower[x] = lower.get(x, 0)+units
            count[x] = count.get(x, 0)+1
            transfers += 1
    upper = {x: F(lower[x]+count[x], unit) for x in lower}
    peak = max(upper, key=upper.get)
    R = (Y+1)*(1 << (Y//2-2))
    tail = F(R*R, (1 << Y)*(Y+1)**2)
    require(tail == F(1, 16), 'uniform omitted-source demand bound')
    require(upper[peak]+tail < F(16, 27), 'all-source pure donor certificate')
    require(max(upper) < R, 'computed demand support contained in envelope')
    return {'completed_sources': Y, 'charged_source_edges': transfers,
            'odd_edges_with_small_source_charge': len(upper),
            'maximum_small_source_demand_input': peak,
            'maximum_small_source_demand_upper': str(upper[peak]),
            'maximum_small_source_demand_approx': float(upper[peak]),
            'uniform_tail_bound': '1/16',
            'donor_budget': '16/27',
            'endpoint_envelope': str(R),
            'envelope_formula': '(513)*2**254',
            'global_bound': 'unproved'}


def pure_donor_control():
    # The affine ray has no side predecessor: only its endpoint source pays.
    # At 31 -> 63 all earlier ray points are record-active; its demand
    # exceeds the actual root-plus-slack supply. Use the true affine clock.
    x, z, g = 31, 63, F(62, 63)
    fx = F(0)
    d = F(0)
    for j in range(5):
        y = (1 << (j+1))-1
        A, R = 1 << y, 4-j
        h = F(1 << (4-j))
        fx += h*h*F(A, A+R)/x**2
        d += h*h*F(A, (A+R)*(A+R+1))/x**2
    gap = F(1, z*z)+(g*g-g**8)*fx-g*g*d
    require(gap < 0, 'real affine ray donor must not be invented')
    return {'affine_ray_edge': [x, z], 'true_bellman_gap': str(gap)}
