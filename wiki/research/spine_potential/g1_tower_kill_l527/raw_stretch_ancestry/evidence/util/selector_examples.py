"""Finite full-basis, block, profile and staircase controls."""
from fractions import Fraction
from flint import fmpz_poly
from .selector_core import need, coeff_unit, kernel, pair

def blocks():
    rows=[]
    for L,n in [(2,64),(4,128),(8,128),(12,192)]:
        m=4*n//5
        need(n-m>L,'separated free interval')
        c=[0]*(n+m+1)
        for k,v in [(0,1),(L,2),(n,4),(n+L,8)]: c[k]=v
        rs,qs=kernel(c,n,m)
        t=m//L
        # Every q with a nonzero q_s, 1<=s<=L, has a recurrence chain of
        # at least floor(m/L) entries, multiplying by -2 each time.
        for q in qs:
            need(all(q[s]+2*q[s-L]==0 for s in range(L+1,m+1)),'long dyadic chain')
        need(any(any(q[s] for s in range(1,L+1)) for q in qs),'basis sees chain directions')
        lower=1 << (t-1)
        need(max(sum(abs(v) for v in r) for r in rs)>=lower,'full basis lower bound')
        q0=[0]*(n+1); q0[0]=1; q0[n]=-4
        j=m+1
        q1=[0]*(n+1); q1[j]=1
        for q in [q0,q1]:
            need(all(sum(q[h]*c[k-h] for h in range(n+1))==0 for k in range(n+1,n+m+1)),'explicit cheap kernel')
        A0,B0=pair(c,q0); A1,B1=pair(c,q1)
        need(A0*B0>0 and A1*B1>0,'positive evaluated pairs')
        need(A0*B1-A1*B0!=0,'two cheap image directions')
        rec={'L':L,'n':n,'m':m,'support':4,'kernel_rank':len(rs),
             'lambda_last_lower_bits':t-1,'lll_max_bits':max(sum(abs(t) for t in r).bit_length() for r in rs),
             'explicit_norms':[5,1],'image_rank':2}
        rows.append(rec)
    return rows

def clusters():
    rows=[]
    for L,b,delta in [(2,64,1),(8,128,3),(12,192,11)]:
        v=L+delta
        n=b+v
        m=min(4*n//5,2*b-n-1)
        need(n+m<2*b,'formal contact budget')
        c=[0]*(2*b+2*v+1)
        for k,t in [(0,1),(L,2),(b,4),(b+v,8)]: c[k]=t
        q=[0]*(n+1)
        for k,t in [(0,1),(L,2),(b,-4),(b+v,-8)]: q[k]=t
        p=[0]*(n+1); p[0]=1; p[L]=4; p[2*L]=4
        product=[sum(q[j]*c[k-j] for j in range(n+1) if 0<=k-j<len(c)) for k in range(len(c)+n)]
        need(all(product[k]==(p[k] if k<=n else 0) for k in range(2*b)), 'difference of squares gap')
        A,B=pair(c,q)
        need(A>0 and B>0,'positive source escape')
        V=2*b
        minC=max(1,((1<<V)-A+B-1)//B)
        rows.append({'L':L,'b':b,'delta':delta,'n':n,'m':m,'norm1':15,'contact':V,
                     'minimum_C':minC,'A':A,'B':B,'Q':q})
    # A unit tape with depths 4+i+parity(i) has no separated-head criterion:
    # previous support / current support ->1, whereas the square construction
    # requires 2*previous_support <= degree cap < 2*b/log_2(3).
    # Test 2u > (5/4)b at indices 20 through 100;
    # asymptotic proof comes from S_i = i^2/2+O(i).
    pos=[0]
    for i in range(1,101): pos.append(pos[-1]+4+i+(i.bit_count()%2))
    need(all(8*pos[i-1]>5*pos[i] for i in range(20,101)),'TM head too long for the paid cluster gap')
    return rows

def profiles():
    def high_prefix(N):
        return (N+4)**2//4-4

    E=2
    start=2
    rows=[]
    for stage in range(7):
        end=1 << (1 << (stage+1))
        high=(stage%2==1)
        E += (high_prefix(end)-high_prefix(start)) if high else (end-start)
        S=end*(end+9)//2
        ratio=Fraction(E,S)
        rows.append({'stage':stage,'end_i':end,'high':high,'E':E,'S':S,'E_over_S':float(ratio)})
        start=end
    # Exact pd score comparison within and between anchor runs.
    for i in list(range(1000))+[2**16,2**32,2**64]:
        d=i+4
        for r in (1,(i+5)//2):
            nextd=d+1
            need(2*r<=nextd,'even gap cap')
            need(3*nextd-2*(d+r)<3*d,'strictly decreasing anchor score')
            need(3*nextd>2*r,'every even point covered by next anchor')
            last_s=min(d-1,(2*d+2*r-3)//5)
            min_pd=d-last_s
            need(5*min_pd>=3*d-2*r+3,'minimum pd depth')
    need(3**2>2**3,'positive growth margin alpha-3/2')
    return rows

def bm(s,p=3):
    C=[1]; B=[1]; L=0; since=1; old=1; nz=major=0
    for N in range(len(s)):
        d=sum(C[i]*s[N-i] for i in range(min(L,N)+1))%p
        if not d:
            since+=1; continue
        nz+=1
        T=C[:]
        coef=d*pow(old,-1,p)%p
        if len(C)<len(B)+since: C += [0]*(len(B)+since-len(C))
        for j,v in enumerate(B): C[j+since]=(C[j+since]-coef*v)%p
        if 2*L<=N:
            L=N+1-L; B=T; old=d; since=1; major+=1
        else: since+=1
    need(all(sum(C[j]*s[k-j] for j in range(L+1))%p==0 for k in range(L,len(s))), 'BM recurrence')
    return {'complexity':L,'nonzero_updates':nz,'major_updates':major}

def carry():
    rows=[]
    for label,dep in [('tm',lambda i:4+i+(i.bit_count()%2)),('slow',lambda i:8+i.bit_length()),('jitter',lambda i:8+i//2+(17*i*i+13*i)%11)]:
        for K in (256,1024,4096):
            c=coeff_unit(dep,K)
            # B_0=1, B_{k+1}=B_k+c_k. For F=c, c_0=1, these
            # cumulative values are exactly the literal powers of two.
            b=[1]
            for ck in c: b.append(b[-1]+ck)
            need(all(x>0 and x&(x-1)==0 for x in b), 'literal powers of two')
            need(all(c[k]==b[k+1]-b[k] for k in range(len(c))), 'carry difference')
            rec={'case':label,'K':K,'support':sum(bool(t) for t in c),**bm([v%3 for v in c])}
            rows.append(rec)
    # Kernel equivalence: on n<k<=n+m, (QF)_k=0 iff
    # (QB)_{k+1}=(QB)_k, with all finite boundary terms retained.
    c=coeff_unit(lambda i:4+i+(i.bit_count()%2),300)
    b=[1]
    for ck in c: b.append(b[-1]+ck)
    n,m=128,115
    rs,qs=kernel(c,n,m)
    certs=[]
    for r,q in zip(rs,qs):
        y=[sum(q[j]*b[k-j] for j in range(min(n,k)+1)) for k in range(n+m+2)]
        need(all(y[k+1]-y[k]==0 for k in range(n+1,n+m+1)), 'constant filtered B')
        A,B=pair(c,q)
        if A*B>=0 and (A or B):
            aa,bb=abs(A),abs(B)
            V=n+m+1
            need(bb>0,'nonzero denominator in fixture')
            minC=max(1,((1<<V)-aa+bb-1)//bb)
            certs.append({'norm1':sum(abs(t) for t in r),'A':A,'B':B,'V':V,'minimum_C':minC,'Q':q})
    best=max(certs,key=lambda v:v['minimum_C'])
    poly=fmpz_poly(best['Q'])
    content,factors=poly.factor()
    brief={'n':n,'m':m,'minimum_C':best['minimum_C'],'norm_bits':best['norm1'].bit_length(),
           'factor_degrees':[(f.degree(),e) for f,e in factors],
           'short_q_nonzero':sum(bool(x) for x in best['Q'])}
    return {'updates':rows,'best':best,'factor_summary':brief}
