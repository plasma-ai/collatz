"""Exact finite obligations for L9771-L9776.

Inputs are literal native integers or stated parameter domains. No scratch
imports, cached success files, floating price decisions, or bare asserts.
The infinite parameter proofs and G0 probability proof are on their cards.
"""
from collections import Counter
from fractions import Fraction as F

from .blocks import block, require, v2
from .exact_inverse import query
from .native_selection import ORIGINALS


def v3(n):
    require(n > 0, 'positive ternary valuation input')
    r = 0
    while n % 3 == 0:
        n //= 3
        r += 1
    return r


def step(n, d=3, c=1):
    if n == 1:
        return 1, 0
    m = d*n+c
    a = v2(m)
    return m >> a, a


def phi(n):
    return F(n*n, 3**v3(n+1))


def residual(n):
    return n % 36 == 17 or n % 576 in (185, 569)


def trace(x, J=32, d=3, c=1, prefix=False):
    n, T, A, C = x, 0, 0, 0
    price = phi(x)
    rows = []
    for j in range(1, J+1):
        h = n.bit_length()-1
        a_block = 0
        earned = False
        while n != 1 and a_block <= h:
            n, a = step(n, d, c)
            C = d*C+c*(1 << A)
            A += a
            a_block += a
            T += 1
            require((n << A) == d**T*x+C, 'full original affine carry')
            earned |= phi(n) < price
        rows.append((n, T, A))
        if (earned if prefix else phi(n) < price):
            return j, rows
        if n == 1:
            break
    return None, rows


def transfer_checks():
    transfers = 0
    for x in range(3, 10000, 2):
        require(phi(x) > x-1, 'properness bound')
        n, T, A, C, D = x, 0, 0, 0, 0
        for _ in range(24):
            if n == 1:
                break
            y, a = step(n)
            r, rr = v3(n+1), v3(y+1)
            if a == 1:
                require(rr == r+1 and phi(y) < phi(n), 'valuation-one credit')
            elif a % 2 == 0:
                require(rr == 0, 'even-valuation reset')
            else:
                s = v3(a-1)
                expected = 1+min(r, s) if r != s else (
                    r+1+v3((n+1)//3**r+((1 << a)-2)//3**(r+1)))
                require(rr == expected, 'odd-valuation unit sum')
            if n % 12 != 5:
                require(phi(y) < phi(n), 'one-edge easy region')
            Dnext = 3*D+(1 << A)*((1 << a)-2)
            C = 3*C+(1 << A)
            T += 1
            A += a
            D, n = Dnext, y
            require(D == C+(1 << A)-3**T and D >= 0, 'shifted carry')
            require((n+1)*(1 << A) == 3**T*(x+1)+D, 'shifted identity')
            if D == 0:
                expected = T+v3(x+1)
            elif v3(D) != T+v3(x+1):
                expected = min(v3(D), T+v3(x+1))
            else:
                r0 = v3(x+1)
                expected = T+r0+v3((x+1)//3**r0+D//3**(T+r0))
            require(v3(n+1) == expected, 'exact cumulative tied valuation')
            require(phi(n)/phi(x) == F((3**T*x+C)**2*3**v3(x+1),
                                      (1 << (2*A))*x*x*3**v3(n+1)),
                    'original-source price ratio')
            transfers += 1
    require(transfers == 97553, 'complete stated transfer panel')
    require(step(13) == (5, 3) and v3(6) == 1, 'no compulsory tied cancellation')
    require([2+c-d for d, c in ((3, 1), (3, -1), (5, 1))] == [0, -2, -2],
            'native control shifted increments')


def cover_and_panels():
    endpoints, prefixes = Counter(), Counter()
    r1_count = r1_bad = three_bad = 0
    for x in range(3, 65536, 2):
        n, paid, vals = x, False, []
        for _ in range(3):
            n, a = step(n)
            vals.append(a)
            paid |= phi(n) < phi(x)
        require(paid or residual(x), 'three-edge residue cover')
        three_bad += not paid
        if x % 12 == 5 and v3(x+1) == 1:
            bad = x % 576 in (185, 569)
            require((not paid) == bad, 'exact credit-one classification')
            require(not bad or vals == [2, 1, 2], 'native exceptional word')
            r1_count += 1
            r1_bad += bad
        j, _ = trace(x)
        k, _ = trace(x, prefix=True)
        require(j is not None and k is not None, 'finite census complete')
        endpoints[j] += 1
        prefixes[k] += 1
    require((r1_count, r1_bad, three_bad) == (3641, 227, 849), 'cover census counts')
    require(endpoints == {1:28628, 2:3088, 3:726, 4:223, 5:62, 6:31, 7:9},
            'endpoint credit census below 2^16')
    require(prefixes == {1:32601, 2:127, 3:25, 4:8, 5:4, 6:2},
            'prefix credit census below 2^16')
    for x, expected in zip(ORIGINALS, (7, 8, 12, 3, 3, 4, 13), strict=True):
        j, rows = trace(x)
        require(j == expected and v3(x+1) == 0, 'seven endpoint calibrations')
        require(trace(x, prefix=True)[0] == 1, 'seven first-edge calibrations')
        z, T, _ = rows[-1]
        s = min(v3(z+1), T+2*v3(x)+4)
        p = ((z+1) << s)//3**s-1
        require(0 < p < x, 'guarded canonical ordinary price')
        n = p
        for _ in range(s):
            n, a = step(n)
            require(a == 1, 'native canonical incoming word')
        require(n == z, 'canonical actual meeting')
    for r in range(1, 129):
        require(trace(2*3**r-1)[0] in range(1, 7), 'finite ternary power panel')
    # Keep precisely the five commissioned controls, including 27.
    controls = ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27))
    for d, c, x in controls:
        require(trace(x, d=d, c=c)[0] is None, 'unpaid native cycle endpoints')
        got = trace(x, d=d, c=c, prefix=True)[0]
        require(got == (1 if (d, c, x) == (5, 1, 27) else None),
                'native prefix control leaves a cycle minimum unpaid')


def family_checks():
    for h in list(range(5, 128, 2))+[255, 511, 1023]:
        x = ((1 << (h+2))-5)//3
        w = block(x)
        require(w.h == h and w.vals == (2,)+(1,)*(h-1), 'paid native word and clock')
        require(w.end == 2*3**(h-1)-1 and w.A == h+1, 'paid endpoint')
        require(v3(x+1) == v3(h+1) and v3(w.end+1) == h-1, 'paid credits')
        require(phi(w.end)/phi(x) < F(243, 256) and w.end > x, 'paid exact guard')
    for k in list(range(1, 128, 2))+[255, 511]:
        x = 6*8**k-7
        w = block(x)
        require(w.h == 3*k+2 and w.vals == (2, 1)*k+(1,)*3, 'unpaid native word')
        require(w.end == (81*9**k-85)//4 and w.A == 3*k+3, 'unpaid endpoint clock')
        require(v3(x+1) == 1 and v3(w.end+1) == 4, 'unpaid credits')
        require((phi(w.end) > phi(x)) == (k >= 5), 'parameter endpoint comparison')
        require((trace(x, 1, prefix=True)[0] is None) == (k >= 5), 'all prefix comparisons')
    require(trace(196601)[0] == 3 and trace(196601, prefix=True)[0] == 2,
            'prefix transport pays before the endpoint test')
    require(phi(1195721)/phi(196601) == F(1429748709841, 1043602736427),
            'literal unpaid-cell ratio')
    for k in (3, 5, 7, 9, 15, 31, 63, 127):
        x = 2**(2*k)-1
        w = block(x)
        require(w.vals == (1,)*(2*k-1)+(4,), 'Mersenne reset word')
        require(w.end == (9**k-1)//8 and w.A == 2*k+3, 'Mersenne endpoint')
        require(v3(x+1) == v3(w.end+1) == 0 and phi(w.end) > phi(x), 'reset debt')


def exclusion_and_charge_checks():
    small = {1,3,5,7,9,11,13,15,17,23,29,35,53}
    require({p for p in range(1, 322, 2) if phi(p) < phi(161)} == small,
            'complete properness-bounded credit sublevel')
    require(all(step(p)[0] in small for p in small), 'credit sublevel forward closure')
    j, rows = trace(161)
    require(j == 6 and rows == [(155,5,8), (445,11,16), (319,17,26),
                               (1367,24,35), (61,30,49), (5,34,59)], '161 actual boundaries')
    require(all(y not in small for y, _, _ in rows[:5]), 'all-depth credit exclusions')
    ordinary = {1,3,5,7,9,11,13,15,17,19,21,23,25,29,35,53}
    require(set(range(1, 27, 2)) <= ordinary and 71 not in ordinary,
            'all smaller ordinary sources and excluded endpoint')
    require(all(step(p)[0] in ordinary for p in ordinary), 'ordinary forward closure')
    require(block(27).end == 71 and phi(71) < phi(27), 'unbridged credit payment')
    for k in range(1, 128, 2):
        p, n = 4*8**k-5, 6*8**k-7
        require(step(p) == (n, 1) and v3(p+1) == 0 and v3(n+1) == 1, 'incoming phase')
        require((v2(n+7)-1)//3 == k, 'exact charged pair count')
        z = n
        for _ in range(k):
            z, a = step(z)
            require(a == 2, 'charged pair first valuation')
            z, a = step(z)
            require(a == 1, 'charged pair second valuation')
        require(z == 6*9**k-7 and phi(z) > phi(p), 'charge failure family')
    require(phi(47)/phi(27) == F(2209, 2187), 'minimal displayed charge failure')


def later_guard_checks():
    rows = ((34719,281555,12,16,35675,24,38,5,23783),
            (42735,115519,11,16,52043,21,33,3,34695),
            (50919,137641,11,16,69761,23,36,3,46507),
            (63231,256379,12,17,86627,23,36,3,57751),
            (65055,791329,13,17,66845,24,38,3,44563))
    for x, y, T1, A1, z, T2, A2, last, p in rows:
        w, u = block(x), block(y)
        require((w.end,w.t,w.A,u.end,w.t+u.t,w.A+u.A,u.vals[-1]) ==
                (y,T1,A1,z,T2,A2,last), 'literal two-boundary native path')
        require(x.bit_length()-1 == 15 and 2*v3(x)+4 == 6, 'unchanged height and reserve')
        require(query(y, T1+6, x, cap=20000)[0] == 'none', 'complete first-boundary exclusion')
        n = x
        for _ in range(T2):
            n, _ = step(n)
            require(n >= x, 'no smaller source on the original spine')
        require(x < z and 2*z < 3*x+1 and z % 3 == 2, 'variable-word later guard')
        require(p == (2*z-1)//3 and p < x and step(p) == (z,1), 'non-spine later payer')


def graft_constant_checks():
    require(F(147,80)**2 > F(27,8), 'positive radical upper bound')
    require(F(2049,1444)**2 > 2, 'M(3/2) less than 19/20')
    require(F(147,80)*F(8,7) == F(21,10), 'first generation weight')
    mass, pair = F(147,80)*F(72,511), F(147,80)*F(9,64)
    require(mass < F(26,100) and pair < F(259,1000) and mass-pair < F(1,1000),
            'forced phases and unforced frontier weights')
    hit = 42*(F(26,100)*F(259,1000)+F(1,1000))/8
    require(hit == F(71757,200000), 'conditional hit upper bound')
    require((1-hit)/27 == F(128243,5400000) and (1-hit)/27 > F(1,50),
            'positive infinite graft survival constant')


def phases():
    return [('proper ternary credit and exact shifted carry', transfer_checks),
            ('three-edge residue cover, finite census and native controls', cover_and_panels),
            ('unbounded credit families: finite native parameter tests', family_checks),
            ('all-depth closed-set exclusions and charged incoming phases', exclusion_and_charge_checks),
            ('variable-word later payments and complete early exclusions', later_guard_checks),
            ('independent-graft model rational constants', graft_constant_checks)]
