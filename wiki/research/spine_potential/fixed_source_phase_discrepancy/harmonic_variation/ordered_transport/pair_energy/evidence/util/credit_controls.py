"""Exact atomic obstruction, original-source tails, and moving-source controls."""
import json
from .energy import F, M, kap, root_interval, endpoints, check
from .cuts import sub, prod, compact
from .fixed_tail import main as fixed_tail


def pair(t, weights):
    result = [F(0), F(0)]
    for i in range(len(t)):
        for j in range(len(t)):
            p = (max(t[i], t[j])**-2 - 1) / 2
            result[0] += weights[i][0] * weights[j][0] * p
            result[1] += weights[i][1] * weights[j][1] * p
    return tuple(result)




def main():
    r, q = 7, 9
    check(endpoints([149], 6) == [(149, r, 1)], "same integral prefix reaches (7,9)")
    ideal = [F(r+q*j, 4*q) for j in range(4)]
    actual, weights = [], []
    child_data = []
    for j in range(4):
        x = r+q*j
        o = 0
        for _ in range(2):
            odd = x % 2
            o += odd
            x = ((1+2*odd)*x+odd)//2
        actual.append(F(x, q*3**o))
        weights.append(tuple(F(z, 4*M) for z in root_interval(o, 2)))
        child_data.append([j, x, o])
    fairweights = [(kap[0]**2/4, kap[1]**2/4)]*4
    initial = (F(q*q, r*r)-1)/2
    credited = sub(sub(pair(actual, weights), pair(ideal, fairweights)),
                   prod((1-kap[1]**4, 1-kap[0]**4), (initial, initial)))
    check(credited[0] > F(19, 100), "universal single-state credited nonpositivity is false")
    print(json.dumps(dict(atomic_state=[r,q], integral_prefix=[149,6],
          children=child_data, credited_debt=compact(credited),
          scope="normalized point law; not the complete canonical source law")), flush=True)

    fixed_tail()

    # Every endpoint comes from the same ordinary source at every horizon.
    for n in (22, 55, 120, 400, 2000):
        rows = endpoints([27,31,41,47], n)
        for m, x, o in rows:
            check(x*2**n >= m*3**o, ("positive carry", m, n))
        print(json.dumps(dict(H=n, original_endpoints=rows)), flush=True)

    # The unique canonical all-odd source is the last source in M_n.
    # At its own phase every canonical fair atom theta=j is already included.
    for n in (12,16,20,24):
        m = 3*2**n-1
        row = endpoints([m], n)[0]
        check(row == (m, 3**(n+1)-1, n), ("canonical all-odd prefix", n))
        theta = F(row[1]*2**n, 3**n)
        check(theta >= m and theta < 3*2**n, "moving terminal phase")
        own = tuple(F(z, M) for z in root_interval(n, n))
        fair = (2**n*kap[0]**n, 2**n*kap[1]**n)
        check(fair[0] > own[1], "complete fair window exceeds the moving atom")
        print(json.dumps(dict(moving_H=n, source=m, terminal=row[1],
              canonical_fair_atoms=2**n, theta=str(theta),
              own_weight=compact(own), fair_window=compact(fair))), flush=True)

    minus = endpoints([5], 3, mult=3, add=-1)[0]
    check(minus == (5,5,2), "minus cycle")
    check(F(9,8)**5 > 1, "minus diagonal energy grows")
    check(5 > 4, "five-map AM-GM reference factor exceeds one")
    print(json.dumps(dict(minus_cycle=minus, minus_energy_factor_squared=str(F(9,8)**5),
          five_reference="kappa_5(s) >= (sqrt(5)/2)^s > 1 for s > 0")), flush=True)
