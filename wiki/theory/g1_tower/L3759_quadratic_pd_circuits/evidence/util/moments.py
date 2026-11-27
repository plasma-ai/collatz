"""Exact actual and freely marked positive-coefficient moments."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import factorial

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def power_defect(terms, new_start, degree):
    """A term is (time, positive rational-character value), here integer."""
    lifted = Counter()
    for ix in combinations_with_replacement(range(len(terms)), degree):
        t, v, new = (0, 1, 0)
        mult = factorial(degree)
        for multiplicity in Counter(ix).values():
            mult //= factorial(multiplicity)
        for i in ix:
            t += terms[i][0]
            v *= terms[i][1]
            new += i >= new_start
        lifted[t, v, new] += mult
    actual, tags = (Counter(), defaultdict(list))
    for (t, v, k), value in lifted.items():
        actual[t, v] += value
        tags[t, v].append((k, value))
    ma = sum((v * v for v in actual.values()))
    mf = sum((v * v for v in lifted.values()))
    require(ma >= mf, 'free marking can only split positive coefficients')
    bad = [(key, data) for key, data in tags.items() if len(data) > 1]
    witness = None
    if bad:
        key, data = min(bad)
        want = {k for k, _ in data}
        representative = {}
        for ix in combinations_with_replacement(range(len(terms)), degree):
            t, v, new = (0, 1, 0)
            for i in ix:
                t += terms[i][0]
                v *= terms[i][1]
                new += i >= new_start
            if (t, v) == key and new in want and (new not in representative):
                representative[new] = [terms[i] for i in ix]
                if len(representative) == len(want):
                    break
        witness = dict(time_product_key=key, multiplicities=data, representative=representative)
    return dict(degree=degree, actual_moment=ma, free_moment=mf, defect=ma - mf, mixed_keys=len(bad), witness=witness)
