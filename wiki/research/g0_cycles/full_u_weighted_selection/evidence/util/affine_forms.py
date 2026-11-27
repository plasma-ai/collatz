"""All-minimum-root bounds for specified exact smooth-normalized forms."""

import gmpy2 as g

from model import norm, profile


def certify(word, forms, bound, count, need):
    """Every surviving root has one paired coefficient bound below bound."""
    p = profile(word)
    n, total = len(word), sum(word)
    forms = [{i: g.mpq(c) for i, c in form.items()} for form in forms]
    for form in forms:
        value = sum((c*g.mpq(p['x'][i].numerator, p['x'][i].denominator)
                     for i, c in form.items()), g.mpq(0))
        need(0 < abs(value) < 1 and norm(value) == abs(value), 'strict fully normalized form')
    hi = 1
    while (3*hi+1)**n >= 2**total*hi**n:
        hi *= 2
    lo = 0
    while hi-lo > 1:
        mid = (lo+hi)//2
        if (3*mid+1)**n < 2**total*mid**n:
            hi = mid
        else:
            lo = mid
    scalar, rows = hi, []
    for root in range(n):
        slopes, offsets = [None]*n, [None]*n
        slope, offset, C, upper = g.mpq(1), g.mpq(0), g.mpq(0), g.mpq(scalar)
        for k in range(n):
            i = (root+k) % n
            slopes[i], offsets[i] = slope, offset
            C += min(1, 1/slope)
            if slope < 1:
                upper = min(upper, offset/(1-slope))
            slope, offset = 3*slope/2**word[i], (3*offset+1)/2**word[i]
        upper = min(upper, C*g.mpq(2**total+3**n, 6*(2**total-3**n)))
        if upper < 3:
            continue
        paired = []
        for form in forms:
            A = sum((c*slopes[i] for i, c in form.items()), g.mpq(0))
            B = sum((c*offsets[i] for i, c in form.items()), g.mpq(0))
            paired.append(upper*abs(A)+abs(B))
        need(min(paired) < bound, 'strict paired coefficient bound at surviving root')
        rows.append((root, upper, min(paired)))
    actual = min(range(n), key=p['x'].__getitem__)
    need(len(rows) == count and any(r == actual for r, _, _ in rows),
         'all roots counted and actual minimum retained')
    need(next(u for r, u, _ in rows if r == actual) >= p['x'][actual], 'actual point inside bound')
    return rows
