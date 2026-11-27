"""Signed source collisions, retaining multiplicities and primitive equations."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,lcm
from residual_model import orbit,formal_skeleton,universal_formula,add,require

def polykey(P):
    den = lcm(*(q.denominator for q in P))
    cs = [q.numerator * (den // q.denominator) for q in P]
    g = gcd(*cs)
    cs = [q // g for q in cs]
    if next((q for q in cs if q)) < 0:
        cs = [-q for q in cs]
    return tuple(cs)

def relation_report(n, N, a=3, c=1):
    xs = orbit(n, a, c, N, False)
    W = formal_skeleton([x % 2 for x in xs], a, c)
    WW = defaultdict(int)
    for (t, (al, be)), v in W.items():
        for (u, (ga, de)), w in W.items():
            add(WW, (t + u, (al * ga, al * de + be * ga, be * de)), v * w)
    byvalue = defaultdict(list)
    for (t, (A, B, C)), v in WW.items():
        byvalue[t, A * n * n + B * n + C].append(((A, B, C), v))
    profiles = defaultdict(lambda: [0, 0])
    raw_events = 0
    for group in byvalue.values():
        for i, (p, v) in enumerate(group):
            for q, w in group[i + 1:]:
                key = polykey(tuple((x - y for x, y in zip(p, q))))
                require(key != (0, 0, 0), 'exact retained identity')
                require(key[0] * n * n + key[1] * n + key[2] == 0, 'exact retained identity')
                profiles[key][0] += 1
                profiles[key][1] += 2 * v * w
                raw_events += 1
    actual = sum((sum((v for _, v in group)) ** 2 for group in byvalue.values()))
    universal = sum((v * v for v in WW.values()))
    require(universal == universal_formula([x % 2 for x in xs]), 'exact retained identity')
    require(sum((v[1] for v in profiles.values())) == actual - universal, 'exact retained identity')
    return dict(n=n, N=N, a=a, c=c, S2=actual, S2ref=universal, signed_excess=actual - universal, raw_pair_events=raw_events, distinct_primitive_polynomials=len(profiles), max_polynomial_multiplicity=max((v[0] for v in profiles.values()), default=0), profiles=[dict(coefficients=list(k), count=v[0], signed_weight=v[1]) for k, v in sorted(profiles.items(), key=lambda row: -row[1][0])])
