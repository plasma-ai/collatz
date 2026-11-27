"""Exact native orbits and finite real Fourier arithmetic."""
from collections import Counter
from fractions import Fraction


def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def orbit(n, length, a=3, c=1):
    out = []
    for _ in range(length):
        out.append(n)
        n = step(n, a, c)
    return out


def complete(n, a=3, c=1, cap=10000):
    out, seen = [], {}
    while n not in seen:
        if len(out) >= cap:
            raise ValueError('orbit completion limit')
        seen[n] = len(out)
        out.append(n)
        n = step(n, a, c)
    return out, seen[n], len(out) - seen[n]


def v2(x):
    if x <= 0:
        raise ValueError('positive anchored coordinate required')
    return (x & -x).bit_length() - 1


def full_pd_cuts(n, length, V):
    xs, pre, period = complete(n)
    # Beyond one whole terminal period after the tested cut, each depth
    # repeats while its allowed right-hand bound can only increase.
    horizon = max(pre, length) + period
    xs = orbit(n, horizon)
    depths = [v2(x + 1) for x in xs]
    return [k for k in range(length) if depths[k] <= V and
            all(depths[t] <= depths[k] + 2 * (t-k) // 3
                for t in range(k, horizon))]


def add(*polys):
    out = Counter()
    for p in polys:
        for k, v in p.items():
            out[k] += v
    return {k:v for k,v in out.items() if v}


def scale(p, a):
    return {k:a*v for k,v in p.items() if a*v}


def product(p, q):
    out = Counter()
    for (t,x),v in p.items():
        for (j,y),w in q.items():
            out[t+j,x+y] += v*w
    return {k:v for k,v in out.items() if v}


def dot(p, q):
    return sum(v*q.get(k,0) for k,v in p.items())


def norm(p):
    return dot(p,p)


def marked(xs):
    return {(t,x):1 for t,x in enumerate(xs)}


def dpoly(N):
    return {(t,0):1 for t in range(N)}


def reset(p, a=3, c=1):
    out = Counter()
    for (t,x),v in p.items():
        out[t+1,step(x,a,c)] += v
    return {k:v for k,v in out.items() if v}


def energy(h, xs):
    return norm(h)+norm(product(h,marked(xs)))+norm(product(h,dpoly(len(xs))))


def density_coefficients(xs):
    out = Counter({(0,0):1})
    for i,x in enumerate(xs):
        for j,y in enumerate(xs):
            out[i-j,x-y] += 1
            out[i-j,0] += 1
    return dict(out)


def plus(p):
    return {k:v for k,v in p.items() if (k[0]>0 or k[0]==0 and k[1]>0) and v}


def affine(word):
    a,b,q = 1,0,1
    for e in word:
        if e:
            a,b = 3*a,3*b+q
        q *= 2
    return a,b,q


def residue(word):
    r,a,b,q = 0,1,0,1
    for e in word:
        if (a*r+b)%q:
            raise ValueError('nonintegral prefix')
        if ((a*r+b)//q)%2 != e:
            r += q
        if ((a*r+b)//q)%2 != e:
            raise ValueError('parity lift failed')
        if e:
            a,b = 3*a,3*b+q
        q *= 2
    return r or q
