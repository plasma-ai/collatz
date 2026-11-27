"""Exact first tests of height-gap signs and generated-field smoothing."""

from fractions import Fraction as F

from . import positive_law as base


def geom4(values):
    q = len(values)
    remaining = set(range(q))
    cycles = []
    while remaining:
        start = min(remaining)
        cycle = [start]
        remaining.remove(start)
        r = 2*start % q
        while r != start:
            cycle.append(r)
            remaining.remove(r)
            r = 2*r % q
        cycles.append(cycle)
    full = max(map(len, cycles))
    denominator = 4**full-1
    out = [0]*q
    for cycle in cycles:
        d = len(cycle)
        base.check(full % d == 0, "quarter-geometric cycle divides full period")
        first = sum(3*4**(d-b)*values[cycle[b % d]] for b in range(1, d+1))
        first *= denominator // (4**d-1)
        out[cycle[0]] = first
        for j in range(1, d):
            out[cycle[j]] = 4*out[cycle[j-1]]-3*denominator*values[cycle[j]]
        base.check(4*out[cycle[-1]]-3*denominator*values[cycle[0]] == first,
                   "quarter-geometric recurrence")
    base.check(min(out) >= 0 and sum(out) == denominator*sum(values),
               "quarter-geometric positive mass")
    return base.primitive(out, denominator)


def push_geom(values, denominator, count, function):
    for _ in range(count):
        values, d = function(values)
        denominator *= d
    return base.primitive(values, denominator)


def primitive_product_sum(left, left_den, right, right_den):
    values = base.convolve(left, right)
    q = len(values)
    return F((q//3)*(2*values[0]-values[q//3]-values[2*q//3]), left_den*right_den)


def gap_law(values, denominator, d):
    q = len(values)
    inv = pow(2, -d, q)
    dilated = [0]*q
    for r, value in enumerate(values):
        dilated[r*inv % q] += value
    product = base.convolve(values, dilated)
    if d == 0:
        return product, denominator**2
    z = (2**d-(-1)**(d//3))//9
    phase = z*inv % q
    shifted = [0]*q
    for r, value in enumerate(product):
        shifted[(r+phase) % q] += value
        shifted[(r-phase) % q] += value
    return base.primitive(shifted, 2*denominator**2)


def run():
    base.CHECKS = 0
    cache = {0: ([1], 1)}
    rows = []
    coherent_history = []
    for child_n in [2, 4]:
        f, f_den = base.law(child_n, cache)
        aa, aa_den = push_geom(f, f_den, 2, base.geometric)
        for p in [32, 64]:
            old = base.moment_of_law(f, f_den, p)
            if p == 64:
                full_power = base.power(f, p)
                full_moment = F(len(f)*full_power[0], f_den**p)
                base.check(1/full_moment > F(99,100),
                           "one/two-step generated cone fails three-fifths smoothing")
                coherent_history.append({"generations":child_n//2,
                                         "all_frequency_moment":float(full_moment),
                                         "lower_smoothing_ratio":float(1/full_moment)})
            smooth = base.moment_of_law(aa, aa_den, p)/old
            ap = base.power(aa, p-2)
            ap_den = aa_den**(p-2)
            components = {}
            for d in [0, 3, 6, 9]:
                h, h_den = gap_law(f, f_den, d)
                g2, g2_den = push_geom(h, h_den, 2, geom4)
                g3, g3_den = push_geom(g2, g2_den, 1, geom4)
                s2 = primitive_product_sum(ap, ap_den, g2, g2_den)
                s3 = primitive_product_sum(ap, ap_den, g3, g3_den)
                value = (F(2,27)*s3+F(d+1,9)*s2)/2**d
                value *= F(9,2) if d == 0 else 9
                components[d] = value/old
            base.check(components[3] > 0, "height-three nonpositive sign supplier is false")
            if p == 64 and child_n == 2:
                base.check(smooth > F(3,5), "all-conductor three-fifths smoothing is false")
            if p == 64 and child_n == 4:
                base.check(components[3] > F(13,588),
                           "universal height-three margin supplier is false")
                base.check(smooth < F(3,5), "next exact cell passes eventual smoothing candidate")
            rows.append({"n": child_n+2, "p": p, "smoothing_ratio": float(smooth),
                         "height_gap_components": {d: float(v) for d,v in components.items()},
                         "exact_signs": {d: (v>0)-(v<0) for d,v in components.items()}})
    a=F(7,8)
    w=1-a**64-8*a**63
    base.check(F(153,98)**32*F(3,5)**31 < F(24,25)**32,
               "eventual smoothing gives quadratic factor below 24/25")
    base.check(9*a**64+w*F(24,25) < F(31,32),
               "eventual smoothing would give a moment rate")
    result={"checks": base.CHECKS, "rows": rows,
            "coherent_history":coherent_history,
            "scope": "Exact child conductors 2 and 4, p=32,64; no eventual estimate."}
    return result
