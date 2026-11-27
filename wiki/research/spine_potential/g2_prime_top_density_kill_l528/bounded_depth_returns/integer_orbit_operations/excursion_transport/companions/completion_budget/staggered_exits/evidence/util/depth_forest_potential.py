"""Exact author checks for the high-depth inverse-forest potential.

The 1/3 weight counts ternary root congruence density. It is not a
pointwise weight on the actual inverse tree of a fixed ordinary root.
"""
from fractions import Fraction as F
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent.parent/"output"
A, R, RHO = F(6, 5), F(3, 2), F(425, 432)


def need(p, why):
    if not p:
        raise ValueError(why)


def factor(d):
    return (1+R**d)/2


def phi(D, d):
    return A**D*factor(d)


def children(D, d):
    out = []
    if D-2 > 15:
        out.append((D-2, 0, F(1)))
    DD = max(3*d+3, D-2)
    if DD > 15:
        out.append((DD, d+1, F(1, 3)))
    return out


def ratio(D, d, divisor=3):
    e = phi(D-2, 0) if D-2 > 15 else F(0)
    DD = max(3*d+3, D-2)
    o = phi(DD, d+1)/divisor if DD > 15 else F(0)
    return (e+o)/phi(D, d)


def main():
    special = [(16, 4), (16, 5), (17, 5), (18, 5), (19, 5), (18, 6)]
    bound_rows = []
    for D, d in special:
        q = ratio(D, d)
        need(q <= RHO, 'boundary-state inequality')
        bound_rows.append(dict(D=D, d=d, weighted_ratio=str(q)))
    # h>=5: the rational function of u=(3/2)^d decreases for u>=1.
    need(F(25, 36)*F(17, 12) == RHO, 'off-run exact extremum')
    need(A**3/F(6) - 2/A**2 < 0, 'near-run monotonicity in u')
    maximum = (F(0), None)
    for D in range(16, 201):
        for d in range(D//3+1):
            q = ratio(D, d)
            need(q <= RHO, 'exact finite state sweep')
            need(ratio(D, d, 5) <= q, 'quinary weighting is no separator')
            if q > maximum[0]:
                maximum = (q, (D, d))
    # Sum word masses, retaining both depth coordinates, for 80 levels.
    states = {(18, 6): F(1)}
    rows = []
    initial = phi(18, 6)
    for N in range(81):
        potential = sum(w*phi(D, d) for (D, d), w in states.items())
        mass = sum(states.values())
        need(potential <= RHO**N*initial, 'potential induction')
        need(mass <= A**2*factor(6)*RHO**N, 'level mass upper bound')
        if N in (0, 1, 2, 4, 8, 16, 32, 64, 80):
            rows.append(dict(N=N, states=len(states), ternary_word_mass=str(mass),
                             potential=str(potential)))
        newer = {}
        for (D, d), w in states.items():
            for DD, dd, c in children(D, d):
                newer[DD, dd] = newer.get((DD, dd), F(0))+w*c
        states = newer
    # A proposed pointwise lift must not inherit the probabilistic 1/3.
    unweighted = ratio(18, 6, 1)
    need(unweighted > 1, 'the density weight was silently retained pointwise')
    report = dict(rho=str(RHO), global_check_maximum=str(maximum[0]),
                  maximizing_state=maximum[1], boundary_checks=bound_rows,
                  unweighted_pd_ratio=str(unweighted), levels=rows,
                  count_bound_prefactor=str(A**2*factor(6)))
    (HERE/'depth_forest_potential.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ('rho','global_check_maximum',
                     'maximizing_state','unweighted_pd_ratio','count_bound_prefactor')}))
    print(json.dumps([dict(N=v['N'], states=v['states'],
                          mass=float(F(v['ternary_word_mass']))) for v in rows]))


if __name__ == '__main__':
    main()
