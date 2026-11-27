"""Full-source upper bound testing deletion at the critical record cap 9/4.

At 27 -> 41 the charged record family is just source 27.  Its full
deletion asks for input demand 1.  All ancestors of 27 are dyadic, so
F(27)=4/3 for any record discount born at 1.  Bound the complete other
basin by its unaged first-hit kernel at 82; the omitted-source error is
82^2/Y.  A negative Bellman margin then disproves this universal cap,
independently of the detailed allocation at other record endpoints.
"""
from fractions import Fraction as F



def require(ok, message):
    if not ok:
        raise AssertionError(message)


def first_hit_clocks(target, Y):
    cache = {target: F(1)}
    total = F(0)
    contributors = []
    for y in range(1, Y+1):
        x, path, seen = y, [], set()
        while x not in cache and x not in seen:
            seen.add(x)
            path.append(x)
            x = (3*x+1)//2 if x & 1 else x//2
        h = cache.get(x)
        # A repeated path avoiding target is a completed other cycle.
        for u in reversed(path):
            h = h*F(3 if u & 1 else 1, 2) if h is not None else None
            cache[u] = h
        if cache[y] is not None:
            h = cache[y]
            total += h*h
            contributors.append(y)
    return total, contributors, len(cache)


def certificate():
    Y = 65536
    gamma, ys, cached = first_hit_clocks(82, Y)
    upper = gamma + F(82**2, Y)
    g6 = F(81, 82)**6
    supplier_upper = F(4, 9) + upper/F(9) + F(4, 3)*(1-g6)
    # D(27)=1 when cap 9/4 removes the one incoming original source.
    require(supplier_upper < 1, 'full-source supplier cannot pay critical deletion')
    require(upper < F(41, 10), 'compact rational Green upper bound')
    require(40*81**6 > 37*82**6, 'own slack is strictly below one tenth')
    require(supplier_upper < F(993, 1000), 'rational negative margin over 7/1000')
    out = {'source_cutoff': Y, 'first_hit_sources': len(ys),
           'cached_states': cached, 'Gamma82_lower': str(gamma),
           'Gamma82_upper': str(upper), 'tail_bound': str(F(82**2, Y)),
           'Gamma82_upper_decimal': float(upper),
           'critical_demand': '1', 'supplier_upper': str(supplier_upper),
           'supplier_upper_decimal': float(supplier_upper),
           'negative_margin': str(supplier_upper-1),
           'contributing_sources': ys}
    return out
