"""Exhaustive orbit search for positive integer cycles of two-letter analog maps.

Analog (s0,r0), offset d: domain z>0 with v2(z)=s in {s0,s0+1}, r=r0+(s-s0),
T(z)=3^r*(z>>s)+d.  Requires 3^r0<2^s0 and 3^(r0+1)>2^(s0+1).
Every z<=X whose first k letters exist is found by a DFS on exact 2-adic
classes (modulus 2^(L+1)); k is chosen with 2^(k*s0+1)>X, so each leaf class
has at most one representative <=X.  Each such representative is iterated;
a return to it is a cycle whose some phase is <=X (its minimum is found).
"""
from math import gcd
from .checks import require

def search(s0, r0, d, X, max_steps=4000):
    require(s0 >= 2 and r0 >= 1 and d > 0 and gcd(d,6) == 1 and X > 0, 'analogue domain')
    require(3**r0 < 2**s0 and 3**(r0+1) > 2**(s0+1), 'analogue slope interval')
    k = 1
    while k * s0 + 1 <= X.bit_length():
        k += 1
    cycles = {}
    survivors = 0
    longest = 0
    # node: (c, L, R, S) meaning z = c mod 2^(L+1); T_u(z)=(3^R z + d S)/2^L
    def T(z):
        s = (z & -z).bit_length() - 1
        if s not in (s0, s0 + 1):
            return None
        return 3 ** (r0 + s - s0) * (z >> s) + d
    stack = []
    for x in (0, 1):
        s = s0 + x
        stack.append((1 << s, s, r0 + x, 1 << s, 1))  # z = 2^s mod 2^(s+1)
    # S convention: T_u(z) = (3^R z + d*Sx)/2^L ; for one letter Sx = 2^s
    while stack:
        c, L, R, Sx, depth = stack.pop()
        if depth >= k:
            if 0 < c <= X:
                survivors += 1
                z, steps = c, 0
                while steps < max_steps:
                    z = T(z)
                    steps += 1
                    if z is None:
                        break
                    if z == c:
                        cyc = [c]
                        y = T(c)
                        while y != c:
                            cyc.append(y)
                            y = T(y)
                        m = min(cyc)
                        cycles[m] = len(cyc)
                        break
                else:
                    raise RuntimeError('orbit continuation limit exhausted; no exclusion is certified')
                longest = max(longest, steps)
            continue
        w0num = 3 ** R * c + d * Sx
        require(w0num % (1 << L) == 0, 'exact prefix evaluation')
        w0 = w0num >> L
        if w0 & 1:
            continue
        for x in (0, 1):
            s = s0 + x
            # need w0 + 2*3^R*t == 2^s (mod 2^(s+1))
            rhs = ((1 << s) - w0) >> 1
            inv = pow(3 ** R, -1, 1 << s)
            t = (rhs * inv) % (1 << s)
            c2 = c + (t << (L + 1))
            # new map: T_{ux}(z) = 3^r * T_u(z)/2^s + d
            #  = (3^(R+r) z + d*(3^r*Sx + 2^(L+s)))/2^(L+s)
            r = r0 + x
            stack.append((c2, L + s, R + r, 3 ** r * Sx + (1 << (L + s)), depth + 1))
    return {"s0": s0, "r0": r0, "d": d, "Xbits": X.bit_length(), "depth": k,
            "leaf_survivors": survivors, "longest_survival": longest,
            "cycles": sorted([[str(mn), ln] for mn, ln in cycles.items()], key=lambda p: int(p[0]))}


def structured(max_length=300):
    """Finite structured samples; a failed search is not a uniform floor."""
    import random
    from .reference_selection import C, data
    require(max_length > 0, 'positive sample length')
    rng=random.Random(20261029)
    low=min(2**422-3**266,3**267-2**423)
    rows=[]
    for m in range(1,max_length+1):
        lo,hi=0,m
        while lo < hi:
            mid=(lo+hi+1)//2
            if 2**(422*m+mid)>3**(266*m+mid):
                lo=mid
            else:
                hi=mid-1
        for n in {lo,max(lo-1,0)}:
            words={'mechanical':[((i+1)*n)//m-(i*n)//m for i in range(m)],
                   'two_run':[0]*(m-n)+[1]*n}
            for index in range(3):
                word=[0]*(m-n)+[1]*n
                rng.shuffle(word)
                words['random'+str(index)]=word
            for family,word in words.items():
                p,q,ss=data(word)
                require(q>p, 'positive closing sample')
                d0=(q-p)//gcd(q-p,ss)
                rows.append({'word':''.join(map(str,word)), 'm':m,'n':n,
                             'family':family,'d0_bits':d0.bit_length(),
                             'le_C':d0<=C,'lt_low':d0<low,'divides_C':C%d0==0})
    return {'samples':len(rows), 'any_le_C':any(row['le_C'] for row in rows),
            'any_lt_low':any(row['lt_low'] for row in rows),
            'any_divides_C':any(row['divides_C'] for row in rows), 'rows':rows}
