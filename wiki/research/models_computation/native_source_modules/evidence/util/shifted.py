"""Exact shifted original-source refunds and full-prefix repair prices.

All inputs and checks are specified in ../../shifted_contact.md.
No scratch data, network request, cached success or floating predicate is used.
"""
from fractions import Fraction as F
import math
from functools import lru_cache

from .checks import require
from .modules import native, v2
from .full_conductor import quotient, unit_hankel, poly_product

def check(p,msg):
    require(msg,p)

def price(row,N):
    A,B=row
    return N*sum(abs(c)*2**j for j,c in enumerate(A))+sum(abs(c)*2**j for j,c in enumerate(B))

def local_one(x,a,b,u,v):
    xs,ff,ee=native(x,a,b,2)
    check(ee[1]==1,'unit local order')
    f1=ff[1]
    A=[F(2*v-xs[1]*u,f1),F(xs[2]*u-v,f1)]
    P=poly_product(A,list(map(F,ff)))[:2]
    check(A[0]+2*A[1]==u,'local head')
    check(x*u+P[0]+2*P[1]==4*v,'local value')
    return A,P,xs,ff

def shifted(N,a,b,k,u,v):
    xs,ff,ee=native(N,a,b,k+2)
    G=a**sum(ee[:k]); E=2**k*xs[k]-G*N
    A,P,_,_=local_one(xs[k],a,b,u,v)
    h=math.gcd(G*u,v)
    R=[[F(G)*z/h for z in A],[(E*z+2**k*p)/h for z,p in zip(A,P)]]
    D=math.lcm(*(z.denominator for q in R for z in q))
    nums=[[int(D*z) for z in q] for q in R]
    alpha=nums[0][0]+2*nums[0][1]
    beta=nums[1][0]+2*nums[1][1]
    c=math.gcd(alpha,beta)
    check(c==D,'entire original affine content after refund')
    av,bv=alpha//c,beta//c
    val=N*av+bv
    check(math.gcd(av,bv)==1 and val!=0,'primitive nonzero source pair')
    check(v2(val)==k+2,'full primitive conductor')
    check(price(R,N)>=abs(val),'real paid floor')
    defect=poly_product(R[0],list(map(F,ff)))
    for j,z in enumerate(R[1]): defect[j]-=z
    defect_order=next((j for j,z in enumerate(defect) if z),None)
    return dict(source=N,map=[a,b],k=k,x=xs[k],odd_count=sum(ee[:k]),
                G=G,E=E,u=u,v=v,refund=h,clearing=D,
                row=[[str(z) for z in r] for r in R],
                original_pair=[av,bv],value=val,price=str(price(R,N)),
                global_contact_defect_order=defect_order)

@lru_cache(None)
def global_basis(N,d):
    return quotient(N,3,1,d,False)

def projected(N,k,u,interval=None):
    d=(k+2)//2
    states,_,_=native(N,3,1,2*d)
    if (k+2)%2 or not unit_hankel(states,d): return None
    r=global_basis(N,d)
    q0,q1=[[F(x) for x in row] for row in r['quotient_basis']]
    weights=[N*2**j for j in range(d+1)]+[2**j for j in range(d+1)]
    if interval is not None:
        lo,hi=interval
        left=2*((lo-1)//2)+1
        if left<lo:left+=2
        right=2*((hi-1)//2)+1
        cand={left,right}
        for a,b in zip(q0,q1):
            if a:
                root=-b/a
                odd=2*((root-1)//2)+1
                cand.update([max(left,min(right,odd)),max(left,min(right,odd+2))])
        objective=lambda t:sum(w*abs(t*a+b) for w,a,b in zip(weights,q0,q1))
        _,u=min((objective(t),t) for t in cand)
        check(left<=u<=right and u%2==1,'exact floor-cone odd minimum')
    Q=[u*x+y for x,y in zip(q0,q1)]
    bill=price([Q[:d+1],Q[d+1:]],N)
    D=math.lcm(*(x.denominator for x in Q))
    alpha=sum(int(D*Q[j])*2**j for j in range(d+1))
    beta=sum(int(D*Q[d+1+j])*2**j for j in range(d+1))
    check(math.gcd(alpha,beta)==D,'projected complete original content')
    check((alpha//D,beta//D)==(u,2**(k+2)-N*u),'same original pair after projection')
    negative=sum(w*max(F(0),-x) for w,x in zip(weights,Q))
    check(bill-2**(k+2)==2*negative,'exact negative coefficient bill')
    if negative:check(D*negative>=1,'least-clearing sign quantization')
    return dict(d=d,u=u,price=str(bill),ratio=str(bill/2**(k+2)),
                original_pair=[u,2**(k+2)-N*u],clearing=D,
                optimal_price=r['mu'],negative_mass=str(negative),
                negative_mass_after_clearing=str(D*negative),row=[str(x) for x in Q])

def wide_repair(r):
    N=r['source']; a,b=r['map']; M=r['k']+2
    A=[F(x) for x in r['row'][0]]
    xs,ff,_=native(N,a,b,M)
    V=sum(A[j]*xs[M-j] for j in range(2))
    P=poly_product(A,list(map(F,ff)))[:M]+[1-V]
    value=N*sum(A[j]*2**j for j in range(2))+sum(P[j]*2**j for j in range(M+1))
    check(value==2**M,'wide repair preserves full original value')
    residual=poly_product(A,list(map(F,ff)))
    check(all(residual[j]==P[j] for j in range(M)),'wide repair full-prefix contact')
    bill=price([A,P],N)
    if r['positive_cone']:
        check(bill==2**M*(V+abs(1-V)),'whole nonunit endpoint paid exactly')
        check(V==r['G'] and bill==2**M*(2*r['G']-1),
              'the odd refund is paid again by the fixed-head contact repair')
    D=math.lcm(*(z.denominator for q in [A,P] for z in q))
    alpha=sum(int(D*A[j])*2**j for j in range(2))
    beta=sum(int(D*P[j])*2**j for j in range(M+1))
    check(math.gcd(alpha,beta)==D,'whole original content of wide repair')
    return dict(endpoint=str(V),price=str(bill),ratio=str(bill/2**M),
                clearing=D,degree=M if V!=1 else M-1)

def band_tests():
    out=[]
    for N,a,b in [(27,3,1),(871,3,1),(63728127,3,1),
                  (5,3,-1),(17,3,-1),(13,5,1),(17,5,1)]:
        xs,_,ee=native(N,a,b,128)
        for d in range(1,65):
            left=sum(ee[1:d]); right=sum(ee[d+1:2*d])
            check(2**(d-1)<=xs[1]*(a+1)**left,
                  'same-source initial-half odd-count lower bound')
            check(4**d<(N+1)*a**(d+1)*(a+1)**right,
                  'same-source terminal-half odd-count lower bound')
            if d<=8:
                H=[[ee[i+j+1] for j in range(d)] for i in range(d)]
                TJ=[row[::-1] for row in H]
                JT=H[::-1]
                check(sum(TJ[0][j] for j in range(1,d))==left and
                      sum(JT[0][j] for j in range(1,d))==right,
                      'literal Hankel reversal superdiagonal counts')
                for T in [TJ,JT]:
                    check(all(T[i][j]==T[i+1][j+1]
                              for i in range(d-1) for j in range(d-1)),
                          'both reversals are Toeplitz')
            out.append(dict(source=N,map=[a,b],d=d,
                            left_superdiagonals=left,right_superdiagonals=right))
    check(len(out)==448,'complete native and control band-count domain')
    return out

def run():
    result=[]
    for N,a,b in [(27,3,1),(871,3,1),(63728127,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1)]:
        xs,ff,ee=native(N,a,b,66)
        for k in range(65):
            if ee[k+1]!=1: continue
            G=a**sum(ee[:k])
            lo=F(G,xs[k+2]); hi=F(2*G,xs[k+1])
            u=2*((lo-1)//2)+1
            if u<lo:u+=2
            # All signs and prices are checked, including signed controls.
            for uu,vv in [(1,1),(3,G),(u,G)]:
                r=shifted(N,a,b,k,uu,vv)
                r['positive_cone']=bool(lo<=uu<=hi and vv==G and b==1)
                if r['positive_cone']:
                    check(F(r['price'])==2**(k+2),'positive-cone floor attainment')
                    check(r['original_pair']==[uu,2**(k+2)-N*uu],'original images')
                    r['wide_repair']=wide_repair(r)
                if a==3 and b==1 and k%2==0 and k<=62 and vv==G and lo<=uu<=hi:
                    r['projection']=projected(N,k,uu)
                    r['cone_projection']=projected(N,k,uu,(lo,hi))
                result.append(r)
    check(len(result)==801, 'complete shifted domain')
    check(sum(r['positive_cone'] for r in result)==152, 'complete positive floor domain')
    projected_rows=[r for r in result if r.get('projection')]
    check(len(projected_rows)==20 and len({(r['source'],r['k']) for r in projected_rows})==19,
          'twenty projections at nineteen unchanged source orders')
    check(all(r['global_contact_defect_order']==0 for r in result if r['positive_cone']),
          'all tested positive floor lifts lose original contact at degree zero')
    for r in projected_rows:
        M=r['k']+2; d=M//2
        A=[F(x) for x in r['row'][0]]+[F(0)]*(d-1)
        Ap=[F(x) for x in r['projection']['row'][:d+1]]
        delta=[x-y for x,y in zip(Ap,A)]
        C=[F(0)]*d
        for j in range(d,0,-1):
            C[j-1]=delta[j]+(2*C[j] if j<d else 0)
        check(delta[0]==-2*C[0], 'balanced head correction has factor X-2')
        _,ff,_=native(r['source'],3,1,M)
        check(sum(C[j]*ff[M-j-1] for j in range(d))==r['G']-1,
              'whole reversed-correction equation')
        r['projection']['head_correction']=[str(x) for x in C]
    pin=next(r for r in result if r['source']==27 and r['k']==6 and r['u']==3 and r['v']==243)
    check(pin['original_pair']==[3,175] and pin['clearing']==26163 and
          F(pin['price'])==256 and F(pin['wide_repair']['ratio'])==485,
          'source 27 complete floor and endpoint repair fixture')
    for N,k,lower in [(871,46,413),(63728127,50,914)]:
        r=next(r for r in result if r['source']==N and r['k']==k and r['positive_cone'])
        p=r['cone_projection']
        check(lower<F(p['ratio'])<lower+1, 'complete floor-cone projection excess')
        check(F(p['optimal_price'])<F(10001,10000)*2**(k+2),
              'different full odd-coset direction remains near floor')
    bands=band_tests()
    print('Shifted-contact tests: 801 transfers, 152 floor lifts, 20 projections '
          'and 448 native band counts pass.',flush=True)
    return dict(shifted_contact=result,native_band_counts=bands)
