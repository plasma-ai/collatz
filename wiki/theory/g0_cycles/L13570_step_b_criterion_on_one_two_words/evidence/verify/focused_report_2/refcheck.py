from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import ceil, comb, floor, gcd, perm, prod


def carry(w):
    s = 0
    for i, b in enumerate(w):
        if b:
            s = 3*s + (1 << i)
    return s


def turn(y, c):
    return (3*y+c)//2 if y % 2 else y//2


def cap(a, k, c):
    g = gcd(a, k)
    a, k = a//g, k//g
    def fits(m):
        left, right = m**k << a, max(0, 3*m+c)**k
        return left <= right if c > 0 else left >= right
    lo, hi = 0, 1
    while fits(hi):
        hi *= 2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if fits(mid):
            lo = mid
        else:
            hi = mid
    assert fits(lo) and not fits(lo+1)
    return lo


def cycles(a, k, c):
    found = []
    for m in range(1, cap(a,k,c)+1, 2):
        y, odds = m, 0
        for p in range(1, a+1):
            odds += y % 2
            y = turn(y, c)
            if y <= m:
                if y == m and a % p == 0 and odds*a == k*p:
                    found.append((m,p,odds))
                break
    return found


def phase():
    assert 7**700 < 2**1493*3**300 and 7**476 < 2**1013*3**204
    assert 10**4 < 2**7*3**4 and 2**100000 < 3**63093
    assert 100000**100000 > 2**94990*63093**63093*36907**36907
    for a in range(1,13):
        seen = set()
        for w in product((0,1), repeat=a):
            k, s = sum(w), carry(w)
            d = 2**a-3**k
            assert (k,s) not in seen
            seen.add((k,s))
            x = 7
            for j,b in enumerate(w):
                x = 3**b*x + (b << j)
            assert x == 7*3**k+s
            for j in {0,1,a//2,a}:
                u,v = w[:j],w[j:]
                assert s == 3**sum(v)*carry(u) + 2**j*carry(v)
                assert d == 3**sum(v)*(2**j-3**sum(u))+2**j*(2**len(v)-3**sum(v))
                assert 2**j*carry(v+u) == 3**sum(u)*s + carry(u)*d
            if k and s % d == 0:
                y = s//abs(d)
                for b in w:
                    assert y % 2 == b
                    y = turn(y, 1 if d>0 else -1)
                assert y == s//abs(d)
        for k in range(a+1):
            mass = comb(a,k)*k**k*(a-k)**(a-k)
            assert mass <= a**a <= (a+1)*mass
    for a,k,q in [(2,1,1),(11,7,139),(12,7,23),(12,7,83)]:
        assert (2**a-3**k) % q == 0
        hist = Counter(sum(2**j*3**(k-1-i) for i,j in enumerate(v)) % q
                       for v in combinations(range(a),k))
        dif = Counter()
        for i,ni in hist.items():
            for j,nj in hist.items():
                dif[(i-j)%q] += ni*nj
        for counts in (hist,dif):
            coeff = [0]*q
            for z,nz in counts.items():
                for h in range(q):
                    coeff[h*z%q] += nz
            coeff[0] -= q*counts[0]
            assert len(set(coeff)) == 1 and (q>1 or coeff == [0])
    for w,r in [((0,),2),((1,0),10009),((1,0,1,1,0),10002),((1,1,0),10011)]:
        a,k = len(w),sum(w)
        Q,B = 2**a,3**k
        phi,rem = divmod(Q**r-B**r,Q-B)
        assert not rem and carry(w*r) == phi*carry(w)
        if Q>B and r*(Q-B)>=Q:
            assert 2*B**r <= Q**r
    a,k = 50010,30006
    N = comb(a,k)
    assert 7**(7*a) > 2**7*(4**4*3**3)**a*(7*(a+k)**3*N)**7
    for a,k,sign in ((2,1,1),(5,3,5),(3,2,-1),(11,7,-1)):
        for m,p,_ in cycles(a,k,sign):
            y, factors = m, []
            for _ in range(a):
                if y%2:
                    factors.append(F(3*y+sign,3*y))
                y = turn(y,sign)
            assert y==m and len(factors)==k and prod(factors)==F(2**a,3**k)
    for a,k in ((1,0),(4,2),(5,3),(3,2)):
        for r in (1,2,3):
            A,K = a*r,k*r
            d = abs(2**A-3**K)
            q = d//abs(2**a-3**k)
            H = sum(sum(2**j*3**(K-1-i) for i,j in enumerate(v))%q==0
                    for v in combinations(range(A),K))
            assert H >= comb(a,k)


def fence_pin():
    for c,limit in ((5,28),(1,5),(-1,35)):
        graph = {}
        for m in range(1,limit+1,2):
            y,odds = m,0
            for p in range(1,16):
                odds += y%2
                y = turn(y,c)
                if y<=limit and y%2:
                    graph[m] = (y,p,odds)
                    break
            else:
                raise AssertionError(m)
        loops = []
        for m in graph:
            path, y, steps, odds = set(),m,0,0
            while y not in path:
                path.add(y)
                y,p,b = graph[y]
                steps,odds = steps+p,odds+b
            if y==m==min(path):
                loops.append((m,steps,odds))
        print("cycles",c,loops)
    assert [cap(5,3,c) for c in (5,1)] == [28,5]
    assert [cap(a,k,-1) for a,k in ((3,2),(11,7))] == [5,35]
    for a,k,c,H in [(27,17,5,54),(24,15,13,80),(31,18,17,31),
                    (38,22,49,38),(43,26,23,43),(5,3,5,10),(5,3,1,0),
                    (50010,30006,5,10),(30033,20022,-1,3),(110077,70049,-1,11),
                    (11,7,-139,330),(121,77,-139,330),(440,280,-139,418)]:
        assert sum(p for _,p,_ in cycles(a,k,c)) == H
    assert 2*27**4 > 32**4 and 2*27**5 < 32**5
    for a,k,s in [(5,3,35),(8,5,22)]:
        assert (2**a*k**k*(a-k)**(a-k))**s > 2**a*a**(a*s)
    for r in (6,8,10,10002):
        a,k = 5*r,3*r
        z = F(2*(32**r-27**r),comb(a,k))
        if r < 11:
            assert round(z*10000) == {6:158699,8:260002,10:390420}[r]
        assert z**5 <= (2*(a+1))**5*F(2**5*3**3*2**2,5**5)**a
    for a,k,c,H,scale,cut in [(486,306,5,54,1,2160276514),(62,36,17,31,10**5,3878469)]:
        assert cut < F(scale*H*(2**a-3**k),c*comb(a,k)) < cut+1
    best = {}
    for a in range(1,601):
        for k in range(1,a+1):
            q,b = 2**a,3**k
            d, sign = abs(q-b), 1 if q>b else -1
            m = cap(a,k,sign)
            assert (m==0) == (a>2*k) and 3*d*m <= k*max(q,b)
            assert (3*d*m == k*max(q,b)) == (a==k==1)
            if 2*d >= q:
                assert (3*m <= 2*k if sign==1 else m <= k)
                if k>=2:
                    assert 3*((m+1)//2) <= 2*k
            if a<=300 and k<a:
                key = sign
                best[key] = max(best.get(key,(0,)),(F(3*d*m,k*max(q,b)),a,k,m))
    assert best[1][1:] == (233,147,6724) and best[-1][1:] == (84,53,8460)
    assert [round(best[s][0]*10**6) for s in (1,-1)] == [996271,998896]
    assert cycles(27,17,5) == [(187,27,17),(347,27,17)]
    for a,k,H in [(1,1,1),(12,8,3),(6001,6001,1),(60006,30003,2),(50010,30006,0)]:
        d = 2**a-3**k
        assert sum(p for _,p,_ in cycles(a,k,1 if d>0 else -1)) == H
        if 2*abs(d)>=2**a:
            assert (3*H>2*a*k) == (a==k==1)


def point(x):
    return F(x), F(x)


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def sub(x,y):
    return x[0]-y[1], x[1]-y[0]


def mul(x,y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def div(x,y):
    assert y[0]*y[1] > 0
    return mul(x,(1/y[1],1/y[0]))


@cache
def unitlog(z):
    v = 1-1/z
    assert 0 <= v <= F(1,2)
    s = sum(v**j/j for j in range(1,101))
    return s, s+v**101/(101*(1-v))


@cache
def log_at(z):
    e = z.numerator.bit_length()-z.denominator.bit_length()
    u = z/F(2)**e
    if u < 1:
        e, u = e-1, 2*u
    lo,hi = add(unitlog(u),mul(point(e),unitlog(F(2))))
    scale = 1 << 90
    return F(floor(lo*scale),scale), F(ceil(hi*scale),scale)


def log_iv(x):
    return log_at(x[0])[0], log_at(x[1])[1]


def kernel():
    for q in (3,9,81,2187):
        n, h = q//4, 4*q
        c, s = F(h*h-1,h*h+1), F(2*h,h*h+1)
        re,im,x,y,total = 1,0,0,0,0
        for j in range(n+1):
            x, y = x+re, y+im
            total += (n+1 if j==0 else 2*(n+1-j))*re
            re, im = c*re-s*im, s*re+c*im
        assert x*x+y*y == total
        assert F(total,n+1)**4/(n+1)**3 > F(64*q,3**8)


def mirror():
    one, l2, l3 = point(1), log_at(F(2)), log_at(F(3))
    kap = div(l2,l3)
    p = div(l2,add(l3,point(F(1,600000))))
    co = sub(one,p)
    alpha = add(one,div(add(mul(p,log_iv(p)),mul(co,log_iv(co))),mul(p,l3)))
    scale = 10**10
    assert 500422912 < scale*alpha[0] <= scale*alpha[1] < 500422913
    for y,a,b,digits in [(1,1,1,5807795407),(5,3,2,1271307450),(17,11,7,623237742)]:
        rho, B = F(3**b,2**a), 4*(1+y)
        lr = log_at(rho)
        lb = add(mul(point(b),log_iv(kap)),mul(point(a-b),log_iv(sub(one,kap))))
        E = add(one,div(lb,mul(point(b),l3)))
        beta = div(sub(point(0),lb),lr)
        assert digits < scale*E[0] <= scale*E[1] < digits+1 and E[0]>alpha[1]
        orbit, z = [], y
        for _ in range(a):
            orbit.append(z%2)
            z = turn(z,-1)
        v = tuple(orbit)
        assert z == y and sum(v)==b and carry(v)==y*(3**b-2**a)
        k,L = 9,13
        du = 3**k-2**L
        pin = 0
        while rho**pin < B*k:
            pin += 1
        good = 0
        for ones in combinations(range(L),k):
            u = tuple(int(j in ones) for j in range(L))
            su = carry(u)
            good += 3*su <= 2*k*du
            assert 3*min(carry(u[j:]+u[:j]) for j in range(L)) <= 2*k*du
            for i,j in ((0,1),(pin,3)):
                w, q = v*i+u+v*j, 3**(j*b)
                D = 3**sum(w)-2**len(w)
                z = carry(w)*pow(q,-1,D) % D
                assert carry(w) == y*D + q*2**(i*a)*(su-y*du)
                dist = F(q*min(z,D-z),D)
                assert dist*rho**i <= abs(F(su,du)-y)
                if i==pin and 3*su<=2*k*du:
                    assert 4*dist<=1
        assert good*L >= comb(L,k)
        u, i, j = (1,1,0)*777, 167, 55
        w, q = v*i+u+v*j, 3**(b*j)
        D, du = 3**sum(w)-2**len(w), 3**sum(u)-2**len(u)
        z = carry(w)*pow(q,-1,D) % D
        assert carry(w)==y*D+q*2**(i*a)*(carry(u)-y*du)
        assert F(q*min(z,D-z),D)*rho**i <= abs(F(carry(u),du)-y)
        for t in (400,4211,10**6,2000003):
            k = (b*t)**2
            cut = div(mul(point(k),l3),l2)
            L = floor(cut[0])-1
            assert L+1 == floor(cut[1])
            i = ceil(div(log_at(F(B*k)),lr)[1])
            assert rho**(i-1) < B*k <= rho**i
            assert t >= 2*(1+log_at(F(B*b*b))[1]/lr[0])
            if t!=400:
                assert t*lr[0]**2 >= 16
            assert t*b*b >= 4*a
            assert cut[0]-F(k*a,b) >= 2 and i<=t
            x, U, V = a*(i+t), b*(i+t), (a-b)*(i+t)
            A,K = L+x,k+U
            assert k<=L<=2*k and kap[1]<F(k,L)<=F(b,a)
            assert 2*x<=A and x*x*b*b<=4*a*a*A and k<=K<(b*(t+1))**2
            assert K*l3[0] >= (A+1)*l2[1] and K>A*kap[1]
            assert x*log_at(F(L,A))[0] >= -8*F(a,b)**2
            assert F(k,L)**b*F(L-k,L)**(a-b) >= kap[1]**b*(1-kap[0])**(a-b)
            if t in (400,4211):
                num,den = perm(K,U)*perm(A-K,V),perm(A,x)
                assert num*A**x >= den*k**U*(L-k)**V
            else:
                assert F(K,A)<2*kap[0]-p[1]
                # Log lower bound for (R1 165)/(10^5 A^4 q^alpha), using pi<4.
                gain = b*t*l3[0]*(E[0]-alpha[1])
                cost = ((1+beta[1])*log_at(F(K))[1]+beta[1]*log_at(F(B))[1]
                        +8*F(a,b)**2-lb[0]+log_at(F(4**8*10**5,32))[1]
                        +4*log_at(F(A))[1])
                assert gain>cost
                if y==17:
                    print("mirror",t,i,A,K,b*t)
    w = (1,1,0)+(1,1)+(1,1,0)
    D = 3**sum(w)-2**len(w)
    assert F(9*(carry(w)*pow(9,-1,D)%D),D) == F(2817,473)
    t,l = 500024,84968
    D = 2**(3*t+l)-9**t
    X = 5*(2**l-1) << (3*(t-1))
    assert 36*abs(X-D)<D and D>=9**t and (9*X)%D
    assert (3*t+l)*l2[1] < 2*t*(l3[0]+F(1,600000))
    kernel()


def class_scan(word, flat=False):
    w = tuple(map(int, word))
    k = len(w)
    d = 2**sum(w) - 3**k
    inv = pow(3, -1, d)
    mult = [(2**e * inv) % d for e in w]
    hits = []
    accounted = 0

    # On this progression t, last numerator and partial height numerator
    # are affine in the index, with respective positive or zero slopes.
    def visit(j, count, t, ts, u, us, mass, ms):
        nonlocal accounted
        if flat or count <= 24 or j == k-1:
            accounted += count
            for i in range(count):
                z, total = u + us*i, mass + ms*i
                for f in mult[j:-1]:
                    z = z*f % d
                    total += z
                    if total >= d:
                        break
                if total < d:
                    hits.append(t + ts*i)
            return
        for r in range(min(3, count)):
            length = (count-1-r)//3 + 1
            z = ((u+us*r)*mult[j]) % d
            step = (2**w[j]*us) % d
            start = 0
            while start < length:
                span = length-start
                if step:
                    span = min(span, (d-1-z)//step + 1)
                v = mass + ms*(r+3*start) + z
                slope = 3*ms + step
                keep = min(span, max(0, (d-1-v)//slope+1))
                accounted += span-keep
                if keep:
                    visit(j+1, keep, t+ts*(r+3*start), 3*ts,
                          z, step, v, slope)
                start += span
                z = (z+span*step) % d

    visit(0, d, 0, 1, 0, 1, 0, 1)
    assert accounted == d
    # Build inverse rows directly by accumulating the cyclic exponents.
    rows = []
    for i in range(k):
        row, prefix = [0]*k, 0
        for s in range(k):
            pos = (i+s) % k
            row[pos] = 3**(k-1-s) << prefix
            prefix += w[pos]
        rows.append(row)
    states = list(map(sum, rows))
    expected = {0}
    for i, state in enumerate(states):
        j, h = (i+1) % k, (i+2) % k
        assert 2**w[i]*states[j] == 3*state+d and state >= d
        if k >= 3 and (w[i], w[j]) == (1, 2):
            vec = [x-y for x, y in zip(rows[h], rows[i])]
            assert min(vec) > 0 and 8*sum(vec) == state+5*d
            if state < 3*d:
                t = vec[0]
                assert t not in expected and sum(vec) < d
                for s in range(k):
                    assert (2**w[s]*vec[s]-3*vec[(s+1)%k]
                            == d*(int((s+1)%k == h)-int((s+1)%k == i)))
                expected.add(t)
    assert sorted(hits) == sorted(expected)
    return d, sorted(hits)


if __name__ == "__main__":
    phase()
    fence_pin()
    mirror()
    for k in range(1,8):
        for w in product((1,2),repeat=k):
            if 2**sum(w)>3**k:
                class_scan(w,True)
    for w in ("1222","11222"*3,"111122222222122","1"*9+"2"*14,
              "11212222"*3,"1222"*6):
        result = class_scan(w,flat=len(w)<=15)
        if len(w)<=15:
            assert result == class_scan(w)
        print("classes",w,*result)
    print("all assertions passed")
