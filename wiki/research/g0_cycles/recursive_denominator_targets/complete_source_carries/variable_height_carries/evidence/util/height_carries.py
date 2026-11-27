"""Exact first tests of bounded-height carries on a complete closed source."""
from fractions import Fraction
from math import gcd

from replay import data, orbit, require


def height(c, level):
    if c == 0:
        return level
    v = (c & -c).bit_length() - 1
    return None if v == level else min(v, level)


def carry(w, delta, level, seed, retain=False):
    q = 2**level
    c = seed
    h = height(c, level)
    if h is None:
        return None
    cs = [c]
    hs = [h]
    target = []
    for e in w:
        cn, rem = divmod(3*c + delta*(q - 2**h), 2**e)
        if rem:
            return None
        hn = height(cn, level)
        if hn is None:
            return None
        f = e + hn - h
        if f < 1:
            return None
        target.append(f)
        c, h = cn, hn
        if retain:
            cs.append(c)
            hs.append(h)
    return dict(final=c, target=target, carries=cs, heights=hs)


def source(word):
    w = tuple(map(int, word))
    xs = orbit(w)
    i = min(range(len(w)), key=xs.__getitem__)
    w = w[i:] + w[:i]
    k, a, n, d = data(w)
    g = gcd(n, d)
    return w, g, d//g, tuple(int(x*(d//g)) for x in orbit(w))


def test(word, levels):
    w, g, delta, xs = source(word)
    k, a, n, d = data(w)
    summaries = []
    for level in levels:
        q = 2**level
        hits = []
        tested = 0
        for y in range(1, xs[0], 2):
            tested += 1
            seed = q*(xs[0]-y)
            row = carry(w, delta, level, seed)
            if row is None or row['final'] != seed:
                continue
            row = carry(w, delta, level, seed, True)
            t = tuple(row['target'])
            kt, at, nt, dt = data(t)
            ys = orbit(t, c=delta)
            require((kt, at, dt) == (k, a, d), 'original complete cell')
            require(ys[0] == y and all(z.denominator == 1 and z.numerator % 2 for z in ys), 'native ordinary target')
            require(all(Fraction(q*xs[i]-row['carries'][i],2**row['heights'][i]) == ys[i] for i in range(k)), 'literal transport')
            require(nt % g == 0, 'entire original gcd')
            require(gcd(nt, d) == g*gcd(y, delta), 'complete target gcd charge')
            hits.append(dict(seed=seed, initial_target=y, target=''.join(map(str,t)),
                             target_list=t, heights=row['heights'], carries=row['carries'],
                             blocks=sum(e>1 for e in t), minimum=int(min(ys)),
                             exact_gcd=gcd(nt,d)==g, target_gcd=gcd(nt,d)))
        summaries.append(dict(level=level,seeds=tested,hits=hits))
        print('level',level,'seeds',tested,'hits',len(hits),'exact',sum(h['exact_gcd'] for h in hits), flush=True)
    return dict(word=''.join(map(str,w)),K=k,A=a,G=g,delta=delta,source_minimum=xs[0],levels=summaries)
