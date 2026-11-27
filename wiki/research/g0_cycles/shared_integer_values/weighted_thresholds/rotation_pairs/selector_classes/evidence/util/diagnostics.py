"""Exact attack checks. Diagnostic samples do not prove uniform coverage."""
from fractions import Fraction as F
from math import gcd, log2
from functools import reduce
from random import Random
import json


def require(ok, text):
    if not ok:
        raise ValueError(text)


def nums(w):
    k = len(w)
    e = sum(w)
    d = 2**e - 3**k
    p, n = 0, 0
    for j, x in enumerate(w):
        n += 3 ** (k - 1 - j) * 2**p
        p += x
    ns = [n]
    for x in w:
        n, rem = divmod(3*n+d, 2**x)
        require(rem == 0, 'nonintegral affine numerator')
        ns.append(n)
    require(ns[-1] == ns[0], 'nonclosure')
    return d, ns[:-1]


def primitive(w):
    return all(w != w[h:] + w[:h] for h in range(1, len(w)))


def core(n):
    n = abs(n)
    require(n != 0, 'zero difference')
    n //= n & -n
    while n % 3 == 0:
        n //= 3
    return n


def mu(w):
    k = len(w)
    prefs = []
    for i in range(k):
        p = 0
        row = []
        for j in range(k-1):
            p += w[(i+j) % k]
            row.append(p)
        prefs.append(row)
    return min(sum(x != y for x,y in zip(prefs[i], prefs[j]))
               for i in range(k) for j in range(i))


def flat_records(w):
    k = len(w)
    d, ns = nums(w)
    rho = F(3**k, 2**sum(w))
    h = F(k, 3*(1-rho))
    q = 0
    while 2**q < h:
        q += 1
    t = q + 1
    records = []
    for i in range(k):
        gains = [F(1)]
        for j in range(k):
            gains.append(gains[-1] * F(3, 2**w[(i+j) % k]))
        if not all(u > rho for u in gains[:-1]):
            continue
        exposure = max(3*gains[j]*(h-1) /
                       (2**(1+sum(w[(i+j+s) % k] for s in range(t))) * 3**t)
                       for j in range(k-1))
        records.append((i, exposure))
    return h, t, records


def rational_and_abc():
    w = list(map(int, '11111221121212122122222221221212222122211'))
    d, ns = nums(w)
    require(d > 0 and primitive(w), 'word domain')
    ys = [F(n,d) for n in ns]
    low, high = min(ys), max(ys)
    obstruction = None
    for j in range(1, 30):
        modulus = 2**j
        for i, n in enumerate(ns):
            r = n * pow(d, -1, modulus) % modulus
            # Least representative in the actual closed real interval.
            ceil_low = -(-low.numerator // low.denominator)
            first = r + (-((r-ceil_low)//modulus))*modulus
            if first > high:
                obstruction = [i,j,r,str(low),str(high),first]
                break
        if obstruction:
            break
    require(obstruction is not None, 'anchored residue exclusion')
    a,b,e,r,v = 11,5,5,1,519
    require(3**(a+1)*r+2**(e-1)-1 == 2**(b+e)*v, 'U witness row')
    u = F(2**(3*b)*(3**(b+1)*v+1)**3, 2**(6*a+6)*r**10)
    require(u < 1, 'safe U witness')
    require(24*(b+e) > 35*0+39*e+6*a-30, 'sufficient margin fails')
    return {'word':w, 'K':len(w),'E':sum(w),'D':d,
            'gcd_numerators': reduce(gcd,ns),
            'range':[str(low),str(high)],
            'min_gap':str(min(y-x for x,y in zip(sorted(ys),sorted(ys)[1:]))),
            'anchored_power_two_exclusion':obstruction,
            'U_with_failed_sufficient_digit_bound':str(u),
            'exact_epsilon_threshold': (2-log2(3))/(log2(3)**2+log2(3)-2)}


def flat_test():
    rng = Random(10345)
    a = [1,1,2,2,2]
    b = [1,2,1,2,2]
    require(nums(a)[0]==nums(b)[0]==13, 'common block contraction')
    require(nums(a)[1][0]==283 and nums(b)[1][0]==319, 'block translations')
    require([n for n in range(21,26) if n%2 and F(283,13)<=n<=F(319,13)]==[23],
            'unique odd boundary occupant')
    require(13*23 not in (283,319), 'no closed integer boundary row')
    reports = []
    for blocks in [8,16,32]:
        tag = [rng.randrange(2) for _ in range(blocks)]
        w = sum((b if z else a for z in tag), [])
        require(primitive(w), 'primitive flat test')
        d,ns = nums(w)
        require(d>0 and min(ns)>d, 'positive nontrivial')
        require(all(283*d<=13*ns[j]<=319*d for j in range(0,len(w),5)),
                'shared block-boundary interval')
        h,t,records = flat_records(w)
        mm = mu(w)
        require(records and all(z<=1 for _,z in records), 'all records flat')
        reports.append({'blocks':tag,'K':len(w),'E':sum(w),'mu':mm,
                        'H':str(h),'depth':t,'record_count':len(records),
                        'max_record_exposure':str(max(z for _,z in records)),
                        'boundary_interval':['283/13','319/13'],
                        'integral_closure':ns[0]%d==0})
    return reports


def sparse_test():
    rng = Random(10346)
    cases, seen = [], set()
    worst = F(0)
    worst_word = None
    qualified = 0
    attempted = 0
    failures = []
    # Build differences P(l)-P_rot_h(l) at exactly three proper cuts;
    # solve w_i-w_(i+h)=delta_(i+1)-delta_i on the h-cycle.
    for k in [10,12,17,19,29,41,53]:
        shifts = [h for h in range(1,k) if gcd(h,k)==1]
        for _ in range(4000):
            attempted += 1
            h = rng.choice(shifts)
            locs = rng.sample(range(1,k),3)
            delta = [0]*(k+1)
            for j in locs:
                delta[j] = rng.choice([-2,-1,1,2])
            diff = [delta[i+1]-delta[i] for i in range(k)]
            w = [None]*k
            w[0] = 0
            i = 0
            for _ in range(k-1):
                ni = (i+h)%k
                w[ni] = w[i]-diff[i]
                i = ni
            require(w[i]-w[0]==diff[i], 'sparse consistency')
            baseline = 1-min(w)
            w = [z+baseline for z in w]
            key = tuple(w)
            if key in seen:
                continue
            seen.add(key)
            if not primitive(w):
                continue
            d,ns = nums(w)
            if d<=0 or min(ns)<=d:
                continue
            require(len(set(ns))==k, 'primitive vertices')
            # Verify the promised sparse pair without computing full mu.
            p0,ph,cnt = 0,0,0
            for j in range(k-1):
                p0 += w[j]
                ph += w[(h+j)%k]
                cnt += p0 != ph
            require(cnt == 3, 'three-cut witness')
            qualified += 1
            best = min(core(ns[i]-ns[j]) for i in range(k) for j in range(i))
            rat = F(best,d)
            if rat > worst:
                worst, worst_word = rat, w
            if best >= d:
                failures.append({'word':w,'D':d,'min_core':best,'shift':h})
                break
        if failures:
            break
    return {'attempted':attempted,'distinct':len(seen),'qualified':qualified,
            'worst_core_ratio':str(worst),'worst_word':worst_word,'failures':failures}


def controls():
    specs = [(3,1,[1]), (3,-1,[5,7]),
             (3,-1,[17,25,37,55,41,61,91]),
             (5,1,[13,33,83]),(5,1,[17,43,27]),
             (3,5,[187,283,427,643,967,1453,1091,1639,2461,
                   1847,2773,2081,781,587,883,1327,1993]),
             (3,59,[217,355,281,451,353,559])]
    result = []
    for m,c,ys in specs:
        es = []
        for i,y in enumerate(ys):
            z = m*y+c
            e = (z & -z).bit_length()-1
            require(z//2**e == ys[(i+1)%len(ys)], 'control closure')
            es.append(e)
        d = 2**sum(es)-m**len(es)
        if m == 3:
            dd, ns = nums(es)
            require(dd==d and all(c*n==d*y for n,y in zip(ns,ys)),
                    'native offset numerators')
        result.append({'m':m,'c':c,'source':ys[0],'word':es,'D':d})
    for a,b,e,r,v,num,den in [(1,1,2,1,1,125,64),
                              (3,2,2,1,5,4913,512)]:
        require(3**(a+1)*r-2**(e-1)+1==2**(b+e)*v,'negative descent')
        u=F(2**(3*b)*(3**(b+1)*v+1)**3,2**(6*a+6)*r**10)
        require(u==F(num,den),'negative U cost')
    return result


if __name__ == '__main__':
    results = {'rational_abc':rational_and_abc(),'flat':flat_test(),
               'sparse':sparse_test(),'controls':controls()}
    print(json.dumps(results,indent=2))
