"""Exact reset identities, complete-gap costs, and scoped logarithmic tests.

Run under the memory wrapper. Decimal/log columns are diagnostics only.
The asserted checks use integers/Fractions. Formal real banks are explicitly
not integer orbit realizers. No finite grid establishes a cofinal supplier.
"""

from __future__ import annotations

from source_checks import require

from fractions import Fraction
from math import gcd, log, log2
from pathlib import Path


def v2(n):
    require(n, 'n')
    n = abs(n)
    return (n & -n).bit_length() - 1


def lg(n):
    n = abs(n)
    require(n, 'n')
    k = max(0, n.bit_length() - 53)
    return k + log2(n >> k)


def lgr(x):
    return lg(x.numerator) - lg(x.denominator)


def deposit(word, a=3):
    mult, c, t = 1, 0, 0
    for b in word:
        if b:
            mult *= a
            c *= a
        else:
            c += 1 << t
        t += 1
    return mult, c


def bl_cap(A, m, c, a=3):
    h = gcd(m, c)
    height = max(m // h, c // h, 2)
    L = lg(height) * log(2)
    pterm = max(log(A / L + 1 / log(a)) + log(log(2)) + .4, 10)
    return 48 * log(a) / log(2)**4 * L * pterm**2


def power_of_three_ratio(m, c):
    h = gcd(m, c)
    m, c = m // h, c // h
    while m % 3 == 0:
        m //= 3
    while c % 3 == 0:
        c //= 3
    return m == c == 1


def actual_hops(limit=4096):
    checked, dependent = 0, 0
    records = []
    for seed in range(1, limit + 1):
        orbit, x = [], seed
        while x != 1:
            orbit.append(x)
            x = (3*x+1)//2 if x % 2 else x//2
            require(len(orbit) < 2000, 'len(orbit) < 2000')
        orbit.append(1)
        depths = [v2(x+1) for x in orbit]
        pd, best = [False]*len(orbit), -10**9
        for t in range(len(orbit)-1, -1, -1):
            score = 3*depths[t]-2*t
            if score >= best:
                pd[t] = True
                best = score
        anchors = [t for t in range(len(orbit))
                   if pd[t] and depths[t] and (t == 0 or orbit[t-1] % 2 == 0)]
        for t, u in zip(anchors, anchors[1:]):
            d, dn = depths[t], depths[u]
            gap = [x % 2 for x in orbit[t+d:u]]
            require(gap and gap[0] == 0, 'gap and gap[0] == 0')
            g, o = len(gap), sum(gap)
            mult, c = deposit(gap)
            m, mn = (orbit[t]+1) >> d, (orbit[u]+1) >> dn
            A, B = d+o, dn+g
            require(mult == 3 ** o, 'mult == 3 ** o')
            require(c % 2 == 1 and 0 < c <= 3 ** o * ((1 << g) - 1), 'c % 2 == 1 and 0 < c <= 3 ** o * ((1 << g) - 1)')
            require((1 << B) * mn == 3 ** A * m + c, '(1 << B) * mn == 3 ** A * m + c')
            require(v2(3 ** A * m + c) == B, 'v2(3 ** A * m + c) == B')
            require(gcd(m, c) == gcd(m, mn), 'gcd(m, c) == gcd(m, mn)')
            require(3 * dn <= 5 * d + 2 * g, '3 * dn <= 5 * d + 2 * g')
            checked += 1
            dep = power_of_three_ratio(m, c)
            if dep:
                require(B <= 2, 'B <= 2')
                dependent += 1
            records.append(dict(seed=seed, t=t, u=u, d=d, dn=dn, g=g,
                                o=o, c=c, m=m, mn=mn, B=B,
                                reduced_height=max(m//gcd(m,c), c//gcd(m,c),2),
                                clearance=3*dn-2*g,
                                dependent=dep, diagnostic_cap=bl_cap(A,m,c)))
    return dict(seed_limit=limit, identities=checked, dependent=dependent,
                positive_clearance=sum(r['clearance']>0 for r in records),
                largest_B=sorted(records,key=lambda r:r['B'],reverse=True)[:6],
                largest_toll=sorted(records,key=lambda r:r['c'],reverse=True)[:3])


def formal_costs(count=128):
    out = {}
    for name in ('ramp', 'mixed'):
        m = Fraction(1)
        D, K, C = 0, 0, 0
        rows = []
        for i in range(count):
            if name == 'ramp':
                d, dn, g, o, c = 4+i, 5+i, 1, 0, 1
            else:
                d = 7+5*i+(i.bit_count()%2)
                dn = 7+5*(i+1)+((i+1).bit_count()%2)
                N = 5+i
                gap = [0]+[1,1,0,1,0]*N
                g, o = len(gap), sum(gap)
                mult, c = deposit(gap)
                require(c == (56 * 32 ** N - 51 * 27 ** N) // 5, 'c == (56 * 32 ** N - 51 * 27 ** N) // 5')
                require(mult == 3 ** o, 'mult == 3 ** o')
            A, B = d+o, dn+g
            if i in (8,16,32,64,127):
                rows.append(dict(i=i,d=d,dn=dn,g=g,o=o,toll_bits=lg(c),
                                 real_bank_log2=lgr(m),
                                 complete_D=D,complete_K=K,
                                 complete_toll_bits=lg(C) if C else None,
                                 local_demand=B))
            C = 3**A*C + c*2**K
            D, K = D+A, K+B
            m = (3**A*m+c)/2**B
            require(m == Fraction(3 ** D + C, 2 ** K), 'm == Fraction(3 ** D + C, 2 ** K)')
        out[name] = dict(note='Positive real recurrence from bank 1; not an integer orbit.',rows=rows)
    return out


def controls():
    rows=[]
    for a,eta,d,g,m in ((3,1,1,1,1),(3,-1,2,1,1),(5,1,2,3,1)):
        c=2**g-1
        B=d+g
        require(a ** d * m + eta * c == 2 ** B * m, 'a ** d * m + eta * c == 2 ** B * m')
        require(v2(a ** d * m + eta * c) == B, 'v2(a ** d * m + eta * c) == B')
        rows.append(dict(a=a,eta=eta,d=d,g=g,m=m,c=c,B=B))
    require(Fraction(9, 4096) * (7 - 7) == 0, 'Fraction(9, 4096) * (7 - 7) == 0')
    return rows
