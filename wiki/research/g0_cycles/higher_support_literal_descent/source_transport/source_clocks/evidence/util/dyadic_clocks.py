"""Allow dyadic clock intermediates, then clear their common denominator.

The target's odd numerators remain ordinary for the chosen native forcing.
Negative clock height is not loss of target integrality. No random or long
transient search is used: every accepted target returns at the original K.
"""
import json
from fractions import Fraction as F

from quotient_recovery import cycle, require, rots, comps
from scalar_rounding import ceilf, floorf


def valuate(t):
    require(t > 0 and t.denominator & (t.denominator - 1) == 0,
            'positive dyadic clock state')
    a = (t.numerator & -t.numerator).bit_length() - 1
    b = t.denominator.bit_length() - 1
    return t.numerator >> a, a - b


def two(h):
    return F(1 << h) if h >= 0 else F(1, 1 << -h)


def clock_loop(w, q, m, b, root, max_value, ns=None, p=1, width=None):
    Q = q // p
    K = len(w)
    r = F(root)
    ts, hs, ys = [], [], []
    for i, e in enumerate(w):
        if r <= 0:
            return None
        if ns is not None and width is not None:
            ratio = r * p / ns[i]
            if not 1 <= ratio <= width:
                return None
        odd, h = valuate(r)
        ts.append(r)
        hs.append(h)
        ys.append(F(odd, Q))
        r = (m * r + b * Q * two(h)) / (1 << e)
    if r != root:
        return None
    v = tuple(w[i] + hs[(i + 1) % K] - hs[i] for i in range(K))
    require(min(v) >= 1 and sum(v) == sum(w), 'all target exponents and counts')
    require(cycle(v, m, b) == ys, 'literal closure including seam')
    period = next(k for k in range(1, K + 1) if K % k == 0 and v == v[:k] * (K // k))
    if period == 1 or max(ys) >= max_value:
        return None
    B = max(0, -min(hs))
    integers = [int(t * (1 << B)) for t in ts]
    require(all(F(n) == t * (1 << B) for n, t in zip(integers, ts)),
            'all intermediate denominators cleared')
    for i, e in enumerate(w):
        require((1 << e) * integers[(i+1) % K] - m * integers[i]
                == b * Q * (1 << (hs[i] + B)), 'normalized integral forcing')
    return {'root': str(root), 'target_word': v, 'period': period,
            'cycle': list(map(str, ys[:period])), 'height': hs,
            'minimum_height': min(hs), 'normalized_lift': integers,
            'normalizing_shift': B, 'max': str(max(ys)), 'q': ys[0].denominator}


def compare(name, w, m, b, p=1, width=2):
    xs = cycle(w, m, b)
    q = xs[0].denominator
    ns = [int(q*x) for x in xs]
    anchor = min(range(len(w)), key=lambda i: ns[i])
    w = w[anchor:] + w[:anchor]
    ns = ns[anchor:] + ns[:anchor]
    accepted = {}
    for root in range(ceilf(F(ns[0],p)), floorf(F(width*ns[0],p))+1):
        r = clock_loop(w, q, m, b, root, max(xs), ns, p, width)
        if r:
            key = min(rots(tuple(r['target_word'])[:r['period']]))
            accepted.setdefault(key, r)
    return {'name': name, 'source': w, 'width': width,
            'accepted': list(accepted.values())}


def native_window_failures(b, K, A):
    classes = {}
    for w in comps(A,K):
        xs = cycle(w,3,b)
        if xs[0].denominator != 1 or len(set(xs)) != K:
            continue
        classes.setdefault(min(rots(w)), max(xs))
    results = []
    for w, M in sorted(classes.items(), key=lambda t:t[1]):
        lower = sum(N < M for N in classes.values())
        if lower:
            a = compare('native', w, 3, b, width=2)
            results.append({'source': w, 'max': str(M), 'known_lower_classes': lower,
                            'window2_targets': len(a['accepted']),
                            'example': a['accepted'][:1]})
    return {'b':b, 'counts':[K,A], 'ordinary_primitive_classes':len(classes), 'results':results}


def main():
    out = {'dyadic_repair': [], 'native_window_tests': []}
    for name,w,m,b,p in [
        ('retained',(1,)*12+(2,3,7),3,1,186793),
        ('quotient269',tuple(map(int,'1111125114')),3,1,1),
        ('five13',(1,1,5),5,1,1),
        ('five17',(1,3,3),5,1,1),
        ('five1',(1,4),5,1,1),
        ('minus5',(1,2),3,-1,1),
        ('minus17',(1,1,1,2,1,1,4),3,-1,1),
        ('offset59',(1,2,1,2,1,3),3,59,1),
        ('offset281',(5,1,2,3),3,281,1),
    ]:
        for width in (2,4):
            result = compare(name,w,m,b,p,width)
            if name == 'quotient269' and width == 2:
                require(len(result['accepted']) == 5
                        and any(t['minimum_height'] < 0 for t in result['accepted']),
                        'dyadic intermediates repair the width-two miss')
            out['dyadic_repair'].append(result)
    # A single exact circuit whose negative clock height must be normalized.
    w=tuple(map(int,'1111125114'))
    xs=cycle(w)
    z=clock_loop(w,269,3,1,F(347),max(xs))
    require(z is not None and z['minimum_height'] == -1, 'dyadic-intermediate witness')
    out['negative_height_witness']=z
    for args in [(59,6,10),(281,4,11),(233,8,13)]:
        result = native_window_failures(*args)
        require(all(t['window2_targets'] > 0 for t in result['results']),
                'specified nonleast native calibration')
        out['native_window_tests'].append(result)
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
