"""Exact augmentation tests; support-list completeness is conditional on L7856.

Universal conclusions use the owning proofs. Only the illustrative logarithmic
scale comparison is floating point; no theorem uses that comparison.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod, log, log1p, exp
from pathlib import Path
import json
import sys
import importlib.util

ROOT = Path(__file__).resolve().parents[7]
OUTPUT = Path(__file__).resolve().parents[1] / 'output'


def load_pell():
    source = ROOT / 'wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util'
    name = '_junction_support_pell'
    spec = importlib.util.spec_from_file_location(
        name, source / '__init__.py', submodule_search_locations=[str(source)])
    package = importlib.util.module_from_spec(spec)
    sys.modules[name] = package
    spec.loader.exec_module(package)
    spec = importlib.util.spec_from_file_location(name + '.pell_count', source / 'pell_count.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.enumerate_support, module.fundamental


enumerate_support, fundamental = load_pell()


def check(ok, what):
    if not ok:
        raise AssertionError(what)


def fac(n):
    n = abs(n)
    check(n > 0, n)
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0)+1
    return out


def factor_over(n, support):
    out = {}
    for p in support:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        out[p] = e
    check(n == 1, ('unsupported integer', n, support))
    return out


def row(t, m=3):
    for z, even, sign in [(t, t+1, 1), (t+1, t, -1)]:
        if z % m == 0 and z % (m*m) and z % 2 and even % 2 == 0:
            u = z//m
            E, v = 0, even
            while v % 2 == 0:
                E += 1
                v //= 2
            check(m*u+sign == 2**E*v, (t,m,u,E,v,sign))
            return dict(t=t,u=u,E=E,v=v,sign=sign)
    return None


def pell_index(t, support):
    factors = factor_over(t*(t+1), support)
    d = prod(p for p,e in factors.items() if e % 2)
    u,v = fundamental(d)
    x,y,j = 1,0,0
    while x < 2*t+1:
        x,y = x*u+d*y*v,x*v+y*u
        j += 1
    check(x == 2*t+1, (t,d,u,v,j,x))
    return dict(d=d,full_index=j,fundamental_x=u,
                odd_x_index=(j if u % 2 else j//2))


def window_coset(r, states, exponents, support):
    """Unique integer coefficients on the independent coprime path states."""
    vals = factor_over(r['v'],support)
    uv = factor_over(r['u'],support)
    vals = {p:vals[p]-uv[p] for p in support}
    g = []
    for n in states:
        block = fac(n)
        candidates = {Q(vals[p],e) for p,e in block.items()}
        if len(candidates) != 1:
            return None
        value = candidates.pop()
        if value.denominator != 1:
            return None
        g.append(int(value))
    if sum(g):
        return None
    h, running = [], 0
    for z in g[:-1]:
        running -= z
        h.append(running)
    if sum(h) != 1 or sum(a*b for a,b in zip(exponents,h)) != r['E']:
        return None
    ratio = Q(1)
    for n,hj in zip(states,h):
        ratio *= Q(3*n+1,3*n)**hj
    check(ratio == Q(3*r['u']+r['sign'],3*r['u']), (r,h))
    return h


def support_test(name, support, states=None):
    raw = enumerate_support(support)
    rows = []
    for t in raw['values']:
        r = row(t)
        if r:
            r.update(pell_index(t,support))
            if states:
                exponents=[]
                for a,b in zip(states,states[1:]):
                    q,rmd=divmod(3*a+1,b)
                    check(not rmd and q>0 and q&(q-1)==0,(a,b))
                    exponents.append(q.bit_length()-1)
                r['coset_h']=window_coset(r,states,exponents,support)
            rows.append(r)
    summary=dict(name=name,S=support,count=len(raw['values']),
                 maximum=raw['maximum'],eligible=len(rows),
                 positive=sum(r['sign']==1 for r in rows),
                 negative=sum(r['sign']==-1 for r in rows),
                 odd_nonfundamental=[r for r in rows if r['full_index']>1 and r['full_index']%2],
                 square=[r for r in rows if r['full_index']%2==0],
                 coset=[r for r in rows if r.get('coset_h') is not None],
                 rows=rows)
    (OUTPUT / (name+'_certificate.json')).write_text(json.dumps(raw,indent=1)+'\n')
    print('support', {k:v for k,v in summary.items() if k not in ['rows','coset']},flush=True)
    return summary


def charges():
    tests=0
    for k in range(2,7):
        a=tuple(1+(i%3) for i in range(k))
        A=sum(a)
        b=[Q(i*A,k)-sum(a[:i]) for i in range(k)]
        for H in product(range(-1,2),repeat=k):
            N=sum(H)
            delta=[H[i-1]-H[i] for i in range(k)]
            if any(z%2 for z in delta):
                continue
            c=[-z//2 for z in delta]
            s=sum(ai*hi for ai,hi in zip(a,H))-Q(A*N,k)
            check(sum(c)==0,(k,H,c))
            check((N+2*sum(i*ci for i,ci in enumerate(c)))%k==0,(k,H,c))
            check(s==2*sum(bi*ci for bi,ci in zip(b,c)),(a,H,c,s,b))
            tests+=1
    # Algebraic counterexamples to the incomplete linear tests, not cycles.
    a=(1,2,3); c=(1,-1,0); b=[Q(0),Q(1),Q(1)]
    check(sum(c)==0 and sum(x*y for x,y in zip(b,c))==-1,(a,c,b))
    # Delta H=-2c has H=(0,2,2)+z*1 and never sum H=1.
    # For c=0, k=3, N=1 no integral H exists either.
    no_integer=dict(k=3,N=1,c=[0,0,0],forced_H=['1/3']*3)
    return dict(exact_tests=tests,missing_dyadic=dict(a=a,c=c,b=b,
                degree_charge=0,slope_charge=-2),missing_integrality=no_integer)


def index_fixtures():
    # An even index in the odd-X subgroup need not have dyadic valuation zero.
    check(2*3*3-1 == 2*8+1, 'T_2(3)=17')
    check(row(8) is None and fac(8)[2]==3, 'v3(9)=2 excludes eligibility')
    # The 256*x1^5 bound is positive-orientation only.
    X=5; W=4*X*X+2*X-1; V=4*X*X-2*X-1
    t=2*W*W
    check(t+1==3*V*V,('negative index five',t))
    negative=row(t)
    check(negative is not None and negative['sign']==-1,negative)
    check(t+1 < 256*3**5,(t+1,256*3**5))
    # The multiplier-five index-three control is ordinary and eligible.
    m5=row(1444,5)
    check(m5==dict(t=1444,u=289,E=2,v=361,sign=-1),m5)
    return dict(even_oddX=dict(t=8,E_even_entry=3,eligible=False),
                negative_fifth=dict(W=W,V=V,row=negative,x=t+1,
                                    proposed_lower_bound=256*3**5),
                multiplier5_third=m5)


def rank(columns):
    if not columns:
        return 0
    rows=[list(map(Q,row)) for row in zip(*columns)]
    pivot=0
    for j in range(len(columns)):
        i=next((i for i in range(pivot,len(rows)) if rows[i][j]),None)
        if i is None:
            continue
        rows[pivot],rows[i]=rows[i],rows[pivot]
        scale=rows[pivot][j]
        rows[pivot]=[v/scale for v in rows[pivot]]
        for i in range(len(rows)):
            if i!=pivot and rows[i][j]:
                scale=rows[i][j]
                rows[i]=[x-scale*y for x,y in zip(rows[i],rows[pivot])]
        pivot+=1
    return pivot


def rich_window():
    # A positive ordinary index-five row, followed by two actual successors.
    # Test whether its supported deflation can continue in the augmented group.
    ns=[391757527]
    exponents=[]
    for _ in range(3):
        nextn=3*ns[-1]+1
        a=0
        while nextn%2==0:
            nextn//=2; a+=1
        ns.append(nextn); exponents.append(a)
    factors=[fac(n) for n in ns]
    S=sorted({2,3}.union(*(set(f) for f in factors)))
    ratios=[Q(3*n+1,3*n) for n in ns[:-1]]
    deflation=Q(22,21)
    target=Q(34,33)
    def valvec(q):
        numerator=fac(q.numerator); denominator=fac(q.denominator)
        return [numerator.get(p,0)-denominator.get(p,0) for p in S]
    cols=[valvec(r) for r in ratios]
    augmented=cols+[valvec(deflation)]
    target_support=set(fac(target.numerator))|set(fac(target.denominator))
    check(target_support<=set(S),('target support',S,target_support))
    r0,r1,r2=rank(cols),rank(augmented),rank(augmented+[valvec(target)])
    check(r1==r0+1 and r2==r1+1, (ns,S,r0,r1,r2))
    return dict(states=ns,exponents=exponents,factors=factors,S=S,
                deflation=str(deflation),desired_successor=str(target),
                source_rank=r0,augmented_rank=r1,with_successor_rank=r2,
                successor_in_rational_span=False)


def anchor_test():
    """Test the quotient lemma, including the powerful exceptional pattern."""
    tested=0
    dependent=0
    for N in product(range(1,6),repeat=3):
        if 1 not in N:
            continue
        divisors=[u for u in product(*(range(e%2,e+1,2) for e in N))
                  if min(u)==0 and any(u)]
        for u in divisors:
            for v in divisors:
                tested+=1
                if rank([N,u,v])<3:
                    dependent+=1
                    check(u==v,('anchor quotient counterexample',N,u,v))
    N=(3,4,4); u=(1,4,0); v=(1,0,2)
    check(all(2*vi+ui==ni for ni,ui,vi in zip(N,u,v)),(N,u,v))
    check(rank([N,u,v])==2,(N,u,v))
    return dict(tested=tested,dependent=dependent,
                all_anchored_dependent_pairs_equal=True,
                powerful_exception=dict(N=N,u=u,v=v,relation='N=u+2v'))


def powerful_pair():
    # A literal positive row with both odd endpoints powerful. No factorization
    # of the huge squares is required to certify all prime exponents >= 2.
    X,j=43,77
    check(fundamental(462)==(43,2), 'base 7 -> 11 is fundamental')
    Us=[1,2*X]
    for _ in range(2,(j-1)//2+1):
        Us.append(2*X*Us[-1]-Us[-2])
    W=Us[-1]+Us[-2]
    V=Us[-1]-Us[-2]
    u=7*W*W; v=11*V*V
    check(3*u+1==2*v,(u,v))
    check(W%7==0 and V%11==0,(W,V))
    check(u==7**3*(W//7)**2 and v==11**3*(V//11)**2,(u,v,W,V))
    check(u%2 and v%2 and u%3 and v%3,(u,v))
    return dict(index=j,X=X,W=W,V=V,u=u,v=v,E=1,
                input_powerful_certificate=[7,3,W//7,2],
                output_powerful_certificate=[11,3,V//11,2],
                input_digits=len(str(u)),output_digits=len(str(v)))


def characters():
    # Exact Galois characters for the quadratic classes of literal rows.
    out={}
    for name,ts,S in [('T1',[3],[2,3]),('M5',[14,20],[2,3,5,7])]:
        ds=[]
        masks=[]
        for t in ts:
            fs=factor_over(t*(t+1),S)
            mask=sum(1<<i for i,p in enumerate(S) if fs[p]%2)
            masks.append(mask)
            ds.append(prod(p for p in S if fs[p]%2))
        gram=[[sum((-1)**((mask & g).bit_count()+(other & g).bit_count())
                   for g in range(1<<len(S))) for other in masks] for mask in masks]
        check(all(gram[i][j]==((1<<len(S)) if i==j else 0)
                  for i in range(len(ts)) for j in range(len(ts))),(name,gram))
        out[name]=dict(t=ts,d=ds,masks=masks,gram=gram)
    return out


def C(w,m):
    result,power=0,1
    for a in w:
        result=m*result+power
        power*=2**a
    return result


def states(w,m,c):
    D=2**sum(w)-m**len(w)
    ns=[Q(c*C(w[i:]+w[:i],m),D) for i in range(len(w))]
    check(all(m*n+c==2**a*ns[(i+1)%len(w)] for i,(n,a) in enumerate(zip(ns,w))),(w,m,c,ns))
    return ns


def conductor_test():
    # Changed exponent totals: d_v C(w)-D C(v), the exact exchange charge.
    # Include both signs, multiplier 5, and the rational/offset-47 pair.
    controls={'T1':(3,1,(2,)), 'M5':(3,-1,(1,2)),
              'M17':(3,-1,(1,1,1,2,1,1,4)),
              'F13':(5,1,(1,1,5)),'F17':(5,1,(1,3,3)),
              'R47':(3,1,(1,1,1,4)),'O47':(3,47,(1,1,1,4))}
    out={}
    for name,(m,c,w) in controls.items():
        ns=states(w,m,c); D=2**sum(w)-m**len(w)
        n=ns[0]
        checks=[]
        # Paired local insertions; no broad word census.
        variants=[w+(1,), (1,)+w, w+(2,), (2,)+w,
                  (1,)+w+(2,), (2,)+w+(1,)]
        for v in variants:
            Dp=2**sum(v)-m**len(v)
            K=c*C(v,m)-Dp*n
            target=states(v,m,c)
            check(target[0]==n+K/Dp,(name,v,K))
            if n.denominator==1:
                check((K%Dp==0)==(target[0].denominator==1),(name,v,K,Dp))
            checks.append(dict(word=v,Dp=Dp,K=K,state=target[0],
                               integral=target[0].denominator==1,
                               positive=all(x>0 for x in target)))
        out[name]=dict(source=ns,D=D,checks=checks)
    return out


def coupled_test():
    out=[]
    for m,c,w,v,z in [(3,-1,(1,1,1,2,1,1,4),(1,),(2,)),
                       (5,1,(1,1,5),(1,),(3,3)),
                       (3,47,(1,1,1,4),(1,1,1,1),(4,))]:
        n=states(w,m,c)[0]
        check(n.denominator==1, (m,c,w,n))
        Xv,Yv=2**sum(v),m**len(v)
        Xz,Yz=2**sum(z),m**len(z)
        Rv=c*C(v,m)-(Xv-Yv)*n
        Rz=c*C(z,m)-(Xz-Yz)*n
        K=Yz*Rv+Xv*Rz
        Dp=Xv*Xz-Yv*Yz
        target=states(v+z,m,c)
        check(target[0]==n+K/Dp,(m,c,w,v,z,K,Dp,target))
        check((K%Dp==0)==(target[0].denominator==1),(K,Dp,target))
        out.append(dict(m=m,c=c,source_word=w,v=v,z=z,n=n,
                        Rv=Rv,Rz=Rz,K=K,Dp=Dp,target=target))
    return out


def scale_test():
    # Arithmetic first test only: no Matveev theorem is invoked as a premise.
    # Evaluate the real-Q Corollary 2.3 expression on exact control rows.
    out=[]
    for m,sgn,u in [(3,1,1),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,31)]:
        numerator=m*u+sgn; den=m*u
        lhs=fac(numerator); rhs=fac(den)
        S=sorted(set(lhs)|set(rhs))
        n=len(S)
        B=max(abs(lhs.get(p,0)-rhs.get(p,0)) for p in S)
        const=min(exp(1)/2*30**(n+3)*n**4.5,2**(6*n+20))
        loss=const*prod(log(p) for p in S)*(1+log(B))
        actual=-log(abs(log1p(sgn/den)))
        out.append(dict(m=m,sign=sgn,u=u,S=S,n=n,B=B,
                        formal_loss=loss,actual_log_inverse_form=actual,
                        margin=loss/actual))
    return out


def run():
    OUTPUT.mkdir(exist_ok=True)
    out=dict(charges=charges(),characters=characters(),index_fixtures=index_fixtures(),
             anchors=anchor_test(),
             powerful_pair=powerful_pair(),
             rich_window=rich_window(),coupled=coupled_test(),
             changed_conductors=conductor_test(),matveev_scale=scale_test())
    print('charges',out['charges'],flush=True)
    print('characters',out['characters'],flush=True)
    print('anchors',out['anchors'],flush=True)
    print('rich window',out['rich_window'],flush=True)
    print('coupled conductor',out['coupled'],flush=True)
    print('Matveev expression scale',out['matveev_scale'],flush=True)
    out['window']=support_test('window31_four',[2,3,7,23,31,47,71,107],
                               [31,47,71,107,161])
    out['primes31']=support_test('primes_through31',[2,3,5,7,11,13,17,19,23,29,31])
    check((out['window']['count'],out['window']['eligible'])==(34,7),out['window'])
    check([r['u'] for r in out['window']['coset']]==[31,47,71,107],out['window']['coset'])
    check(all(r['full_index']==1 for r in out['window']['coset']),out['window']['coset'])
    check((out['primes31']['count'],out['primes31']['eligible'])==(482,86),out['primes31'])
    check(all(r['odd_x_index']==1 for r in out['primes31']['rows']),out['primes31']['rows'])
    return out
