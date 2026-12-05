from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod
from random import Random


def S(w):
    s = 0
    for i, b in enumerate(w):
        if b == "1":
            s = 3*s + (1 << i)
    return s


def delta(w):
    return (1 << len(w)) - 3**w.count("1")


def rot(w, i):
    return w[i:] + w[:i]


def words(a, k):
    for ones in combinations(range(a), k):
        bits = ["0"]*a
        for i in ones:
            bits[i] = "1"
        yield "".join(bits)


def step(x, c):
    return (3*x + c)//2 if x % 2 else x//2


def divide(p,z):
    p = list(p)
    h = [0]*max(0,len(p)-len(z)+1)
    while len(p)>=len(z):
        i = len(p)-len(z)
        h[i] = p[-1]
        for j,v in enumerate(z):
            p[i+j] -= h[i]*v
        p.pop()
    return h,p


def basic():
    assert 10**4 < 2**7 * 3**4
    assert 7**700 < 2**1493 * 3**300 and 7**476 < 2**1013 * 3**204
    assert 2**100000 < 3**63093
    assert 100000**100000 > 2**94990 * 63093**63093 * 36907**36907
    assert (2**5 * 3**3 * 2**2)**7 > 2 * 5**35
    assert (2**8 * 5**5 * 3**3)**11 > 2**4 * 8**88
    cyclo = {}
    for q in range(1,65):
        f = [-1]+[0]*(q-1)+[1]
        for j in range(1,q):
            if q%j==0:
                f,r = divide(f,cyclo[j])
                assert not any(r)
        cyclo[q] = f
    for a, k in [(a,k) for a in range(1,11) for k in range(1,a+1)] + [(31,3),(65,2),(88,87)]:
        d, n = (1 << a)-3**k, comb(a,k)
        v = k**k * (a-k)**(a-k)
        assert n*v <= a**a <= (a+1)*n*v
        carries = set()
        for w in words(a,k):
            s = S(w)
            assert s not in carries
            carries.add(s)
            assert s == sum((1 << i)*3**w[i+1:].count("1") for i in range(a) if w[i]=="1")
            for i in {0,1,a//2,a}:
                u, v = w[:i], w[i:]
                assert s == 3**v.count("1")*S(u) + (1 << i)*S(v)
                assert d == (1 << i)*delta(v) + 3**v.count("1")*delta(u)
                assert (1 << i)*S(rot(w,i)) == 3**u.count("1")*s + d*S(u)
            r = 19
            phi = delta(w*r)//d
            assert phi == sum(2**(i*a)*3**((r-1-i)*k) for i in range(r))
            assert gcd(phi,6)==1 and S(w*r)==phi*s
            if d > 0:
                r = ((1 << a)+d-1)//d
                assert 2*3**(r*k) <= 1 << (r*a)
            if s % d == 0:
                x = s//d
                for b in w:
                    assert x%2 == int(b)
                    x = step(x,1)
                assert x == s//d
            if a<=8:
                sr = [S(rot(w,i)) for i in range(a)]
                assert prod(F(3*z+d,3*z) for z,b in zip(sr,w) if b=="1")==F(1<<a,3**k)
            if d>0 and w[-1]=="1":
                assert gcd(s,S(w[-1]+w[:-1]))==gcd(s,d)==gcd(*(S(rot(w,i)) for i in range(a)))
        if abs(d) <= 64:
            def rootsum(q,masses,value):
                coeff = [0]*q
                for s,count in masses.items():
                    for h in range(q):
                        coeff[h*s%q] += count
                coeff[0] -= value
                assert not any(divide(coeff,cyclo[q])[1])
            for q in range(1,abs(d)+1):
                if d%q==0:
                    rootsum(q,Counter(carries),q*sum(s%q==0 for s in carries))
            q = abs(d)
            rootsum(q,Counter(s-t for s in carries for t in carries),q*sum(v*v for v in Counter(s%q for s in carries).values()))


def crossing():
    direct = 0
    for a in range(2,21,2):
        for k in range(4*a//7+1,a):
            d = (1 << a)-3**k
            if d <= 0:
                continue
            h = jclose = total = 0
            m, j = a//2, k//2-1
            for w in words(a,k):
                def inslice(t):
                    return t[0]=="0" and t[m-1]=="1" and t[:m-1].count("1")==j
                assert any(inslice(rot(w,i)) for i in range(a))
                closed = S(w)%d == 0
                h += closed
                total += inslice(w)
                jclose += closed and inslice(w)
                if inslice(w):
                    u, v = w[1:m-1], w[m:]
                    assert S(w)//2 == 3**(k-j)*S(u) + (1 << (m-1))*S(v) + (1 << (m-2))*3**(k-j-1)
            assert total == comb(m-2,j)*comb(m,k-j-1) and h <= a*jclose
            direct += comb(a,k)
    # Exact census by exhausting possible minima for the entire grid.
    limit, top = 10000001, 30000
    for n in range(3,limit+1,2):
        x = step(n,1)
        while x >= n:
            x = step(x,1)
    k = cells = 0
    p = 1
    best = F(0)
    for a in range(2,top+1,2):
        while (3*p).bit_length() <= a:
            k += 1
            p *= 3
        if k > 4*a//7:
            cells += k-4*a//7
            best = max(best,F(k,a))
    k,a = best.numerator,best.denominator
    assert (3*limit+1)**k < (limit**k << a)
    print("slice",direct,cells,best)


def half_counts():
    cells = 0
    for m in range(2,21):
        halves = [[(S(w),w[0]=="0" and w[-1]=="1") for w in words(m,j)] for j in range(m+1)]
        for k in range(8*m//7+1,2*m):
            d = (1 << (2*m))-3**k
            if d<=0:
                continue
            cells += 1
            for M in ([d,d//5] if (m,k)==(20,24) else [d]):
                h = jclose = 0
                for j in range(max(0,k-m),min(k,m)+1):
                    counts = Counter(s%M for s,_ in halves[k-j])
                    factor = -3**(k-j)*pow(1 << m,-1,M)
                    for s,marked in halves[j]:
                        hits = counts[factor*s%M]
                        h += hits
                        if marked and j==k//2:
                            jclose += hits
                assert h<=2*m*jclose
                if M==d:
                    assert h==jclose==0
                else:
                    assert h==10
                    print("two-half cofactor",h,jclose)
    print("two-half strip cells",cells)


def pin(a,k,c):
    g = gcd(a,k)
    a,k = a//g,k//g
    def allowed(m):
        rhs = 3*m+c
        lhs = m**k << a
        return lhs <= rhs**k if c>0 else rhs<=0 or rhs**k<=lhs
    lo,hi = 0,1
    while allowed(hi):
        lo,hi = hi,2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if allowed(mid):
            lo = mid
        else:
            hi = mid
    return lo


def census(bound,c):
    # An odd minimum must return before going below itself. Hitting a
    # repeated point other than the start also decides its candidacy.
    found = []
    for m in range(1,bound+1,2):
        path = {}
        x = m
        while x >= m and x not in path:
            path[x] = len(path)
            x = step(x,c)
        if x == m:
            found.append(tuple(path))
    return found


def matches(orbit,a,k):
    p = len(orbit)
    return a%p==0 and sum(x%2 for x in orbit)*a==p*k


def fences():
    for a,k,c,want in [(5,3,5,10),(5,3,1,0),(3,2,-1,3),(11,7,-1,11),(11,7,-139,330)]:
        bound = pin(a,k,c)
        if c == -139:
            # Count this base divisor at finite repeats by a bounded traversal.
            for r,expected in [(1,330),(11,330),(40,418),(101,330)]:
                assert finite_count(r*a,r*k,c)==expected>=want
            continue
        cycles = census(bound,c)
        print("minima",a,k,c,bound,[(p[0],len(p),sum(x%2 for x in p)) for p in cycles])
        for r in (1,2,5,11,12,101,1001):
            A,K = a*r,k*r
            good = [p for p in cycles if matches(p,A,K)]
            h = sum(map(len,good))
            assert h==want
            D = abs((1<<A)-3**K)
            for p in good:
                w = "".join(str(x%2) for x in p)
                assert S(w*(A//len(p)))*abs(c)==D*p[0]
            if A%2==0 and 2*K>A and K<A:
                j = 0
                for p in good:
                    w = "".join(str(x%2) for x in p)
                    for i in range(len(p)):
                        z = rot(w,i)*(A//len(p))
                        j += z[0]=="0" and z[A//2-1]=="1" and z[:A//2-1].count("1")==K//2-1
                assert h<=A*j
                if c==5 and r==12: print("cofactor slice",h,j)
            if D>=1<<(A-1):
                assert 2*D*h*a**A >= (want*comb(A,K) << A)*(k**k*(a-k)**(a-k))**r
    assert 2*27**4 > 32**4 and 2*27**5 < 32**5
    for a,k,e,count in [(27,17,5,54),(24,15,13,80),(31,18,17,31),(38,22,49,38),(43,26,23,43)]:
        assert finite_count(a,k,e)==count
    for a,k,e,h in [(486,306,5,54),(62,36,17,31),(30,18,5,10),(40,24,5,10),(50,30,5,10)]:
        z = F(((1<<a)-3**k)*h,e*comb(a,k))
        print("cofactor ratio floor in millionths",a,k,z*10**6//1)


def finite_count(a,k,c):
    count = 0
    for m in range(1,pin(a,k,c)+1,2):
        x,odds = m,0
        for p in range(1,a+1):
            odds += x%2
            x = step(x,c)
            if x<m:
                break
            if x==m:
                if a%p==0 and a*odds==p*k:
                    count += p
                break
    return count


def pins():
    cells = [(a,k) for a in range(1,513) for k in range(1,a+1)]
    cells += [(1054,665),(1539,971),(3170,2000)]
    cells += [(a*r,k*r) for a,k in [(1,1),(2,1),(3,2),(11,7),(5,3)] for r in (513,1001)]
    rows = []
    high = {1:0,-1:0}
    for a,k in cells:
        d = (1 << a)-3**k
        c = 1 if d>0 else -1
        m = pin(a,k,c)
        rows.append((a,k,d,c,m))
        high[c] = max(high[c],m)
    orbits = {c:census(high[c],c) for c in high}
    assert [p[0] for p in orbits[1]]==[1] and [p[0] for p in orbits[-1]]==[1,5,17]
    failures = []
    best = {}
    for a,k,d,c,m in rows:
        D,n = abs(d),comb(a,k)
        good = [p for p in orbits[c] if matches(p,a,k)]
        h = sum(map(len,good))
        assert all(p[0]<=m for p in good)
        assert h<=a*m and 3*D*m<=k*max(1<<a,3**k)
        if c>0 and a!=2*k:
            assert h<=a*max(0,m-10000001)
        assert 3*D*h<=a*k*max(1<<a,3**k) and (not h or D*h>=D)
        if c>0 and 2*k>=a:
            if h:
                assert 3*D*h*a**a <= ((a+1)*a*k*n << a)*k**k*(a-k)**(a-k)
            assert (a+1)*a*k <= (a+k)**3
        if 2*D>=1<<a and 3*h>2*a*k:
            failures.append((a,k))
        if a<=300:
            score = F(3*D*m,k*max(1<<a,3**k))
            for tag in [c]+(["interior"] if k<a else []):
                best[tag] = max(best.get(tag,(F(-1),0,0)),(score,a,k))
    assert failures==[(1,1)]
    print("pin",len(rows),high,failures,[(t,v[1:]) for t,v in best.items()])
    for a,k in [(24727,15601),(50508,31867)]:
        d=(1<<a)-3**k
        m=pin(a,k,1 if d>0 else -1)
        assert 3*abs(d)*m <= k*max(1<<a,3**k)
        print("large pin",a,k,m)


def christ(n,k):
    return "".join(str((i+1)*k//n-i*k//n) for i in range(n))


def farey(top):
    for a in range(1,top+1):
        for b in range(1,top+1):
            if gcd(a,b)==1:
                l = pow(a,-1,b) if b>1 else 1
                yield christ(a,(a*l-1)//b),christ(b,l)


def column_test(parts):
    u,v = sorted(set(parts))
    w = "".join(parts)
    cu = cv = 0
    pre = 0
    post = w.count("1")
    for z in parts:
        post -= z.count("1")
        weight = 3**post << pre
        cu += weight*(u==z)
        cv += weight*(v==z)
        pre += len(z)
    d,s = delta(w),S(w)
    assert (d,s)==(delta(u)*cu+delta(v)*cv,S(u)*cu+S(v)*cv)
    X = delta(u)*S(v)-delta(v)*S(u)
    assert delta(u)*s-S(u)*d==cv*X and delta(v)*s-S(v)*d==-cu*X
    if X and delta(u)*delta(v)>0:
        core = abs(X)
        for p in (2,3):
            while core%p==0:
                core //= p
        g = gcd(s,d)
        assert core*gcd(cu,cv)%g==0
        assert g*(abs(delta(u))+abs(delta(v)))<=core*abs(d)


def blocks():
    pairs = same = cases = 0
    removed = set()
    for u,v in farey(72):
        a,b,k,l = len(u),len(v),u.count("1"),v.count("1")
        assert a*l-b*k==1 and u+v==christ(a+b,k+l)
        assert [i for i in range(a+b) if (u+v)[i]!=(v+u)[i]]==[b-1,b]
        assert (u+v)[b-1:b+1]=="01"
        assert S(u+v)-S(v+u)==delta(u)*S(v)-delta(v)*S(u)==3**k << (b-1)
        pairs += 1
        if delta(u)*delta(v)<=0:
            continue
        same += 1
        edge = delta(u)*delta(v)==1
        if edge:
            removed.add((u,v))
        column_test([u,v,v,u,v,u,u])
        for f,g in [(u,v),(v,u)]:
            cap = 65 if edge else 11
            fp = [(delta(f*m),S(f*m)) for m in range(1,cap)]
            gp = [(delta(g*n),S(g*n)) for n in range(1,cap)]
            for m,(dm,sm) in enumerate(fp,1):
                for n,(dn,sn) in enumerate(gp,1):
                    s = 3**(n*g.count("1"))*sm + (sn << (m*len(f)))
                    d = 3**(n*g.count("1"))*dm + (dn << (m*len(f)))
                    G = gcd(s,d)
                    assert gcd(dm//delta(f),dn//delta(g))%G==0 and 3*G<=abs(d)
                    if m==n==cap-1:
                        assert (s,d)==(S(f*m+g*n),delta(f*m+g*n))
                    cases += 1
    assert removed=={("0","01"),("011","1")}
    for a in range(1,5):
        for b in range(1,5):
            for u in product("01",repeat=a):
                for v in product("01",repeat=b):
                    if u!=v:
                        column_test(["".join(x) for x in (u,v,u,u,v)])
    for w in ("10","110","11110111000"):
        shifts = {rot(w,i) for i in range(len(w))}
        parses = set()
        for u,v in farey(len(w)):
            for m in range(1,len(w)//len(u)+1):
                for n in range(1,(len(w)-m*len(u))//len(v)+1):
                    if u*m+v*n in shifts:
                        parses.add((u,v))
        print("two runs",w,sorted(parses))
    print("blocks",pairs,same,cases,sorted(removed))


def pt(x):
    return (F(x),F(x))


def op(x,y,f):
    z = [f(a,b) for a in x for b in y]
    return min(z),max(z)


def plus(x,y): return op(x,y,lambda a,b:a+b)
def minus(x,y): return op(x,y,lambda a,b:a-b)
def times(x,y): return op(x,y,lambda a,b:a*b)
def over(x,y): return op(x,y,lambda a,b:a/b)


def logpoint(z):
    u = (z-1)/(z+1)
    s = sum(2*u**(2*j+1)/(2*j+1) for j in range(40))
    err = 2*abs(u)**81/(81*(1-u*u))
    scale = 10**23
    return F((s-err)*scale//1,scale),-F(((-s-err)*scale)//1,scale)


def ln(x):
    return logpoint(x[0])[0],logpoint(x[1])[1]


def rates():
    one = pt(1)
    l2,l3 = ln(pt(2)),ln(pt(3))
    kap = over(l2,l3)
    weight = times(pt(3),times(kap,minus(one,kap)))
    assert F(6985721988,10**10)<weight[0]<=weight[1]<F(6985721989,10**10)
    p = over(l2,plus(l3,pt(F(1,600000))))
    def entropy(z):
        v = minus(one,z)
        return over(minus(pt(0),plus(times(z,ln(z)),times(v,ln(v)))),l2)
    alpha = minus(one,over(entropy(p),times(p,over(l3,l2))))
    rates = [alpha]
    for a,k in [(1,1),(3,2),(11,7)]:
        b = plus(times(pt(k),ln(kap)),times(pt(a-k),ln(minus(one,kap))))
        rates.append(plus(one,over(b,times(pt(k),l3))))
    for x in [kap,p]+rates+[minus(one,entropy(pt(F(k,a)))) for a,k in [(7,4),(5,3),(8,5)]]:
        print("interval in units 1e-10",x[0]*10**10//1,-((-x[1]*10**10)//1))
    assert min(x[0] for x in rates[1:])>alpha[1] and rates[1][0]>F(58,100)
    return kap,p


def period(y):
    x,w = y,""
    while not w or x!=y:
        w += str(x%2)
        x = step(x,-1)
    return w


def kernels():
    for q in (3,9,27,81,243,729):
        n,t = q//4,F(1,2*q)
        c,s = (1-t*t)/(1+t*t),2*t/(1+t*t)
        x,y = F(1),F(0)
        fourier = F(1)
        for j in range(1,n+2):
            x,y = c*x-s*y,s*x+c*y
            fourier += 2*F(n+1-j,n+1)*x
        fejer = (1-x)/((n+1)*(1-c))
        assert fejer==fourier and fejer**4/(n+1)**3 >= F(64*q,3**8)


def mirror():
    kap,p = rates()
    kernels()
    rng = Random(613)
    for y in (1,5,17):
        v = period(y)
        a,b = len(v),v.count("1")
        rho = F(3**b,1<<a)
        def prefix(k):
            i = 0
            while rho**i < 4*(1+y)*k:
                i += 1
            return i
        def check(u,i,j):
            w,q = v*i+u+v*j,3**(b*j)
            d,s = -delta(w),S(u)
            z = S(w)*pow(q,-1,d)%d
            assert (z-((s+y*delta(u)) << (i*a)))%d==0
            dist = F(q*min(z,d-z),d)
            assert dist<=abs(F(s,-delta(u))-y)/rho**i
            return dist
        cells = [(L,next(k for k in range(L+1) if 3**k >= 2 << L)) for L in (35,62,97,133)]
        cells += [(3*r,2*r) for r in (31,52)]+[(11*r,7*r) for r in (13,23)]
        for L,k in cells:
            for trial in range(5):
                s = set(rng.sample(range(L),k))
                u = "".join(str(int(i in s)) for i in range(L))
                check(u,trial,9)
                u = min((rot(u,i) for i in range(L)),key=S)
                assert 3*S(u)<=2*k*(-delta(u))
                assert check(u,prefix(k),max(1,isqrt(k)//b))<=F(1,4)
        for r in (20,61):
            assert check(v*r,7,3)==0
        bucket = list(words(8,6))
        pinned = [u for u in bucket if 3*S(u)<=12*(-delta(u))]
        assert 8*len(pinned)>=len(bucket)
        assert all(check(u,prefix(6),2)<=F(1,4) for u in pinned)
        for t in (400,1000000):
            k = (b*t)**2
            lo,hi = (k/z for z in kap[::-1])
            assert lo//1==hi//1
            L = lo//1-1
            i = prefix(k)
            x,T = (i+t)*a,(i+t)*b
            A,K = L+x,k+T
            assert i<=t and isqrt(K)//b==t and L>=k and k*a<=L*b
            assert 2*x<=A and x*x*b*b<=4*a*a*A
            if t==400:
                assert L==(3**k).bit_length()-2
                def fall(n,r): return prod(range(n-r+1,n+1))
                assert fall(K,T)*fall(A-K,x-T)*A**x>=fall(A,x)*k**T*(L-k)**(x-T)
            else:
                assert kap[1]<F(K,A)<2*kap[0]-p[1]
                print("inside reflected window",y,i,A,K,b*t)
    # Exact negative-decoration wrap in the positive domain, corpus (36).
    t,l = 500024,84968
    A,K = 3*t+l,2*t
    d=(1<<A)-9**t
    X=(5*((1<<l)-1)) << (3*(t-1))
    assert 9*5*(9**(t-1)-(1 << (3*(t-1))))+(5 << (3*(t-1)+l))==9*X-5*d
    assert 2*d>=1<<A and F(K,A)>=p[1] and 36*abs(X-d)<d and (9*X)%d!=0


if __name__=="__main__":
    basic()
    crossing()
    half_counts()
    fences()
    pins()
    blocks()
    mirror()
