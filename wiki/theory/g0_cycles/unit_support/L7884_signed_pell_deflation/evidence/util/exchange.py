"""Exact first tests of square data, exchanges, and repeated source words.

No S-unit bound or completeness of a support enumerator is used.  Every Pell
index below uses a direct search for the least solution below the given one.
The small composition censuses are finite statements only.
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt


def require(condition, witness):
    if not condition:
        raise AssertionError(witness)


def factors(n):
    n = abs(n)
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def C(w, m):
    value, power = 0, 1
    for a in w:
        value = m * value + power
        power <<= a
    return value


def states(w, m, c):
    D = 2 ** sum(w) - m ** len(w)
    ns = [Fraction(c * C(w[i:] + w[:i], m), D) for i in range(len(w))]
    require(all(m * n + c == 2**a * ns[(i + 1) % len(w)]
                for i, (n, a) in enumerate(zip(ns, w))), (w, ns))
    return ns


def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def support(ns, m):
    out = {2} | set(factors(m))
    for n in ns:
        out |= set(factors(n.numerator)) | set(factors(n.denominator))
    return out


def pell(t):
    D = 1
    for p, e in factors(t * (t + 1)).items():
        if e % 2:
            D *= p
    target = 2 * t + 1
    for u in range(2, target + 1):
        q, r = divmod(u * u - 1, D)
        if not r and isqrt(q) ** 2 == q:
            v = isqrt(q)
            break
    else:
        raise AssertionError(t)
    x, y, index = 1, 0, 0
    while x < target:
        x, y = x * u + D * y * v, x * v + y * u
        index += 1
    require(x == target, (t, D, u, v, x))
    if index % 2 == 0:
        require(isqrt(t + 1)**2 == t + 1, (t, index))
    return dict(t=t, D=D, fundamental=[u, v], index=index,
                upper_square=isqrt(t + 1)**2 == t + 1)


def analyze(name, m, c, w):
    ns = states(w, m, c)
    k, A = len(w), sum(w)
    D = 2**A - m**k
    S = support(ns, m)
    integral = all(n.denominator == 1 for n in ns)
    pell_rows = [pell(min(m * int(n), m * int(n) + c))
                 for n in ns] if integral and abs(c) == 1 else []
    even_cuts = [i for i, row in enumerate(pell_rows) if row['index'] % 2 == 0]
    transpositions = []
    for i in range(1, k):
        for j in range(i + 1, k + 1):
            u, v, x = w[:i], w[i:j], w[j:]
            du, dv = 2**sum(u)-m**len(u), 2**sum(v)-m**len(v)
            delta_C = C(v+u+x, m)-C(w, m)
            require(delta_C == m**len(x)*(dv*C(u,m)-du*C(v,m)), (w,i,j))
            n, p, q = ns[0], ns[i], ns[j % k]
            delta = (2**(sum(u)+sum(v))*(p-q) + m**(len(u)+len(v))*(n-p)
                     + 2**sum(v)*m**len(u)*(q-n))
            require(delta == c*(dv*C(u,m)-du*C(v,m)), (name,i,j,delta))
            w2 = v+u+x
            ns2 = states(w2,m,c)
            new_integral = all(n.denominator == 1 for n in ns2)
            if integral:
                require((delta % D == 0) == new_integral, (name,i,j,delta))
            transpositions.append(dict(cuts=[0,i,j%k], word=w2,
                delta=delta, residue=delta % abs(D), integral=new_integral,
                rotation=canon(w2)==canon(w),
                even_cut=any(z in even_cuts for z in [0,i,j%k]),
                new_primes=sorted(support(ns2,m)-S) if new_integral else None))
    transfers = []
    for i in range(k):
        for j in range(k):
            if i == j:
                continue
            for t in range(1,w[i]):
                w2 = list(w)
                w2[i] -= t
                w2[j] += t
                w2 = tuple(w2)
                lo,hi = sorted([i,j])
                Cy = C(w[lo+1:hi+1],m)
                ns2 = states(w2,m,c)
                new_integral = all(n.denominator == 1 for n in ns2)
                # The difference criterion is valid when the source is integral.
                if integral:
                    modulus = abs(D)//gcd(abs(D),abs(c))
                    require(((2**t-1)*Cy % modulus == 0) == new_integral,
                            (name,i,j,t))
                transfers.append(dict(i=i,j=j,t=t,word=w2,Cy=Cy,
                    residue=(2**t-1)*Cy % abs(D),integral=new_integral,
                    rotation=canon(w2)==canon(w),
                    states=ns2 if new_integral else None,
                    new_primes=sorted(support(ns2,m)-S) if new_integral else None))
    arc_tests = []
    if integral and abs(c)==1 and k>=2:
        for i in range(k):
            for ell in range(1,k):
                if gcd(ell,k)!=1:
                    continue
                B = sum(w[(i+z)%k] for z in range(ell))
                for shift in range(-2,3):
                    d = pow(ell,-1,k)+shift*k
                    if d in [-1,0,1]:
                        continue
                    b=(1-d*ell)//k
                    E=b*A+d*B
                    ni,nj=int(ns[i]),int(ns[(i+ell)%k])
                    g=gcd(ni,nj)
                    U,V=(ni//g,nj//g) if d>0 else (nj//g,ni//g)
                    gap=2**E*V**abs(d)-m*U**abs(d) if E>0 else None
                    arc_tests.append(dict(i=i,ell=ell,b=b,d=d,E=E,gap=gap,
                                          accepted=gap==c))
    return dict(name=name,m=m,c=c,word=w,D=D,states=ns,S=sorted(S),
                pell=pell_rows,even_cuts=even_cuts,
                transpositions=transpositions,transfers=transfers,arcs=arc_tests)


def census(m,c,k,A):
    D=2**A-m**k
    found={}
    tested=0
    for cuts in combinations(range(1,A),k-1):
        bounds=(0,)+cuts+(A,)
        w=tuple(bounds[i+1]-bounds[i] for i in range(k))
        tested+=1
        if c*C(w,m)%D==0:
            ns=states(w,m,c)
            require(all(n.denominator==1 and n>0 for n in ns), (w,ns))
            cw=canon(w)
            found[cw]=states(cw,m,c)
    return dict(m=m,c=c,k=k,A=A,tested=tested,
                classes=[dict(word=w,states=ns) for w,ns in sorted(found.items())])


def square_split(m,n):
    """Split one literal positive unit row when its upper entry is a square."""
    upper=m*n+1
    s=isqrt(upper)
    if s*s!=upper:
        return None
    require(n%2==1 and gcd(n,m)==1, (m,n))
    sign=1 if s%m==1 else -1
    require(s%m in [1,m-1], (m,n,s))
    u=(s-sign)//m
    a=0
    v=s
    while v%2==0:
        a+=1
        v//=2
    require(m*u+sign==2**a*v, (m,n,u,sign,a,v))
    require(n==u*(s+sign), (m,n,u,sign,s))
    require(u%2==v%2==1 and gcd(u,m)==1, (m,n,u,v))
    require(support([Fraction(u),Fraction(v)],m)
            <=support([Fraction(n),Fraction(v*v)],m), (m,n,u,v))
    require(u<n or n==1, (m,n,u))
    return dict(m=m,n=n,upper=upper,root=s,u=u,sign=sign,a=a,v=v)


def coupled(name,m,c,w):
    """Two full-period blocks with independently altered exponent words."""
    k,A=len(w),sum(w)
    X,Y=2**A,m**k
    ns=states(w,m,c)
    require(all(n.denominator==1 for n in ns), name)
    variants={w}
    for i in range(k):
        for j in range(k):
            if i==j:
                continue
            for t in range(1,w[i]):
                v=list(w)
                v[i]-=t
                v[j]+=t
                variants.add(tuple(v))
    S=support(ns,m)
    hits=[]
    novel=[]
    for v in sorted(variants):
        dv=C(v,m)-C(w,m)
        for z in sorted(variants):
            dz=C(z,m)-C(w,m)
            require(C(v+z,m)-C(w+w,m)==Y*dv+X*dz,(v,z))
            accepted=c*(Y*dv+X*dz)%(X*X-Y*Y)==0
            if accepted:
                out=states(v+z,m,c)
                require(all(n.denominator==1 for n in out), (v,z,out))
                record=dict(v=v,z=z,each_base_integral=[c*C(v,m)%(X-Y)==0,
                           c*C(z,m)%(X-Y)==0],
                           new_primes=sorted(support(out,m)-S),
                           source_repeat=canon(v+z)==canon(w+w))
                hits.append(record)
                if not record['source_repeat']:
                    novel.append(record)
    # Full-period phase mixing: exact weighted barycentres and source bounds.
    phase_hits=[]
    for i in range(k):
        for j in range(k):
            value=(Y*ns[i]+X*ns[j])/(X+Y)
            if value.denominator==1:
                phase_hits.append([i,j,value])
    phase_tested=0
    mixed_integral=0
    for length in range(2,5):
        H=sum(Y**(length-1-r)*X**r for r in range(length))
        for phases in product(range(k),repeat=length):
            value=sum(Y**(length-1-r)*X**r*ns[p]
                      for r,p in enumerate(phases))/H
            phase_tested+=1
            require(min(ns)<=value<=max(ns),(name,phases,value))
            if value.denominator==1 and len(set(phases))>1:
                mixed_integral+=1
    require(max(ns)-min(ns)<2*max(X,Y) and mixed_integral==0,
            (name,mixed_integral))
    return dict(name=name,variants=len(variants),tested=len(variants)**2,
                accepted=len(hits),novel=novel,phase_hits=phase_hits,
                phase_tested=phase_tested,mixed_integral=mixed_integral,
                span=max(ns)-min(ns),X=X,Y=Y)


def square_chain(m,n):
    original=n
    upper=m*n+1
    a0=0
    while upper%2==0:
        a0+=1
        upper//=2
    budget=0
    aq=a0
    while aq%2==0:
        budget+=1
        aq//=2
    chain=[]
    while (row:=square_split(m,n)) is not None:
        chain.append(row)
        if row['sign']==-1:
            break
        n=row['u']
    require(len(chain)<=budget,(m,original,a0,chain))
    return dict(m=m,n=original,exponent=a0,budget=budget,chain=chain)


def augmented_closure(m,positive_inputs):
    def ratio(n,sign):
        return Fraction(m*n+sign,m*n)
    original={ratio(n,1) for n in positive_inputs}
    seeds=set(original)
    for n in positive_inputs:
        for row in square_chain(m,n)['chain']:
            seeds.add(ratio(row['u'],row['sign']))
    S={2,m}
    for r in original:
        S|=set(factors(r.numerator))|set(factors(r.denominator))
    def accepted(r):
        num,den=r.numerator,r.denominator
        return (abs(num-den)==1 and den%m==0 and (den//m)%2==1
                and gcd(den//m,m)==1 and num%2==0)
    seen=set(seeds)
    sizes=[len(seen)]
    closed=False
    for iteration in range(8):
        require(len(seen)<=100,('finite safety guard',m,positive_inputs,len(seen)))
        new=set()
        for a in seen:
            for b in seen:
                ab=a*b
                for c in seen:
                    r=ab/c
                    if accepted(r):
                        new.add(r)
        if new<=seen:
            closed=True
            break
        seen|=new
        sizes.append(len(seen))
    require(all(set(factors(r.numerator))|set(factors(r.denominator))<=S
                for r in seen), (positive_inputs,seen))
    return dict(m=m,inputs=positive_inputs,S=sorted(S),original=len(original),
                seeds=len(seeds),sizes=sizes,triple_closed=closed,
                rows=[dict(n=r.denominator//m,sign=r.numerator-r.denominator,
                           ratio=r) for r in sorted(seen)])


def run():
    controls={
      'T1':(3,1,(2,)), 'M5':(3,-1,(1,2)),
      'M17':(3,-1,(1,1,1,2,1,1,4)),
      'F1':(5,1,(1,4)), 'F13':(5,1,(1,1,5)),
      'F17':(5,1,(1,3,3)), 'R47':(3,1,(1,1,1,4)),
      'O47':(3,47,(1,1,1,4)), 'F1_twice':(5,1,(1,4,1,4)),
    }
    results={name:analyze(name,*args) for name,args in controls.items()}
    censuses=[census(3,-1,4,6),census(3,-1,14,22),
              census(5,1,4,10),census(5,1,6,14)]
    # Literal control: a square-based positive transfer need not be
    # supported, and an even Pell index does not force a block exchange.
    leaking=[r for r in results['F13']['transfers']
             if r['integral'] and not r['rotation']]
    require(leaking and all(r['new_primes']==[17,43] for r in leaking), leaking)
    bad_even=[r for r in results['F1_twice']['transpositions']
              if r['even_cut'] and not r['integral']]
    require(bad_even, results['F1_twice'])
    require(not results['F13']['even_cuts'], results['F13']['pell'])
    for name,row in results.items():
        print(name,'states',list(map(str,row['states'])),
              'Pell indices',[p['index'] for p in row['pell']],
              'even cuts',row['even_cuts'],
              'arc accepts',sum(a['accepted'] for a in row['arcs']))
    print('F13 leaking transfers',leaking)
    print('F1 twice failed even-cut exchanges',bad_even)
    for row in censuses:
        print('census', {k:v for k,v in row.items() if k!='classes'},
              'words',[r['word'] for r in row['classes']])
    square_witnesses=[square_split(m,n) for m,n in
                     [(3,1),(3,5),(3,65),(3,85),(3,43681),(5,3)]]
    square_counts={}
    for m in [3,5]:
        chains=[square_chain(m,n) for n in range(1,10002,2) if n%m]
        rows=[item['chain'][0] for item in chains if item['chain']]
        rows=[r for r in rows if r is not None]
        square_counts[m]=dict(tested=len([n for n in range(1,10002,2) if n%m]),
                              hits=len(rows),positive=sum(r['sign']==1 for r in rows),
                              negative=sum(r['sign']==-1 for r in rows),
                              maximum_chain=max(len(item['chain']) for item in chains))
    chain_witnesses=[square_chain(3,n) for n in [1,5,65,85,21845,43681]]
    pairs=[coupled(name,*controls[name]) for name in ['M5','M17','F1','F13','F17']]
    closures=[augmented_closure(m,inputs) for m,inputs in
              [(3,[1]),(5,[1,3]),(3,[65,49]),(3,[85])]]
    generators=[Fraction(256,255),Fraction(16,15),Fraction(4,3),Fraction(2,3)]
    h=(1,-3,2,1)
    r=Fraction(1)
    for g,e in zip(generators,h):
        r*=g**e
    require(sum(h)==1 and r==Fraction(50,51), (generators,h,r))
    require(all(row['ratio']!=r for row in closures[-1]['rows']), closures[-1])
    box_rows={}
    for h0,h1,h2 in product(range(-3,4),repeat=3):
        h3=1-h0-h1-h2
        if not -3<=h3<=3:
            continue
        hs=(h0,h1,h2,h3)
        E=8*h0+4*h1+2*h2+h3
        if E<=0:
            continue
        value=Fraction(1)
        for g,e in zip(generators,hs):
            value*=g**e
        p,q=value.numerator,value.denominator
        if abs(p-q)==1 and q%3==0 and (q//3)%2 and q%9:
            box_rows[value]=dict(n=q//3,sign=p-q,h=hs,E=E)
    root_lattice=dict(generators=generators,witness_h=(1,-3,2,1),
                      witness_ratio=r,box_rows=[box_rows[key] for key in sorted(box_rows)])
    rational_transfer=dict(m=5,c=1,source_word=(1,2,4),target_word=(3,2,2),
                           D=3,t=2,Cy=9)
    require((2**2-1)*9%3==0 and
            states((1,2,4),5,1)[0]==Fraction(43,3) and
            states((3,2,2),5,1)[0]==Fraction(97,3),rational_transfer)
    print('square split witnesses',square_witnesses)
    print('square split finite checks',square_counts)
    print('square chain lengths',[(item['n'],item['exponent'],len(item['chain']))
                                 for item in chain_witnesses])
    for row in pairs:
        print('coupled',row)
    for row in closures:
        print('square augmented closure',row)
    print('square augmented coefficient box',root_lattice)
    return dict(controls=results,censuses=censuses,square_witnesses=square_witnesses,
                square_counts=square_counts,square_chains=chain_witnesses,
                coupled=pairs,augmented_closures=closures,
                root_lattice=root_lattice,rational_transfer=rational_transfer)
