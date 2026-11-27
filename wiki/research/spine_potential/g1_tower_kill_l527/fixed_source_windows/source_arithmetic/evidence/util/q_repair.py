"""Pay the least formal-q overhead and both full original-source residuals."""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
import importlib.util
import json
import sys
from q_polynomial import ranktest

from common import OUT as HERE
from common import model
sys.set_int_max_str_digits(0)
need=model.need
q=F(2,3);z=F(2**18,3**17)


def form(r, vector, fixed):
    rho,rows,banks=fixed
    m,n=3*r,2*r;L=m+n+1
    E=m*(m+1)//2+m*n+18*L
    c=[];bb=0
    for i in range(len(rows)+n+2):
        bb+=isqrt(i);c.append(i*(i-1)//2+bb)
    coeff=[F() for _ in range(n+1)]
    for j,e,b in vector: coeff[j]+=int(b)*q**e
    Q=sum((a*z**j for j,a in enumerate(coeff)),F())
    pc=[sum((coeff[j]*q**c[k-j] for j in range(min(n,k)+1)),F()) for k in range(m+1)]
    P=sum((a*z**k for k,a in enumerate(pc)),F())
    den=lcm((3**16*Q).denominator,P.denominator)
    Ar,Br=int(den*3**16*Q),int(den*P)
    gg=gcd(Ar,Br)
    need(gg>0,'formal vector has nonzero evaluated pair')
    A,B=Ar//gg,Br//gg
    power,C,K=model.compose(3,rows)
    source_real=F(3**16*C,3**power)
    need(source_real==sum((q**c[i]*z**i for i in range(len(rows))),F()),'literal full nonlinear series')
    endpoint=F(den,gg)*3**16*Q*F(2**K*banks[-1],3**power)
    residual=F(den,gg)*(Q*source_real-P)
    value=A*rho+B
    need(value==endpoint-residual,'both original-source residuals with whole content')
    precision=E-model.vp(gg,2)
    need(model.vp(endpoint,2)>=precision and model.vp(residual,2)>=precision,'both original-source residuals pay E')
    need(value!=0,'fixed ordinary integer is not a zero')
    need(F(2)**precision<=max(abs(A),abs(B))*(rho+1),'ordinary integer price consumer')
    W=sum((abs(a)*z**j for j,a in enumerate(coeff)),F())
    return dict(r=r,source_bits=rho.bit_length(),A=str(A),B=str(B),content=str(gg),
                precision=precision,endpoint_precision=model.vp(endpoint,2),residual_precision=model.vp(residual,2),
                paid_gain=precision-model.lg(max(abs(A),abs(B))),height=model.lg(max(abs(A),abs(B))),
                logW=model.lg(W),coefficient_denominator_log=model.lg(den),
                positive_pair=A*B>0,ternary_guard=A%3==0 and B%3!=0,
                Q=str(Q),P=str(P),coefficients=[str(a) for a in coeff],vector=vector,
                max_polynomial_coefficient=max(abs(int(b)) for _,_,b in vector))


def main():
    depths=[16+i+isqrt(i) for i in range(83)]
    rows=[(depths[i],1,depths[i+1]+1) for i in range(82)]
    rho,anchors=model.source(rows,depths)
    fixed=rho,rows,[a[2] for a in anchors]
    records=[]
    for r in [1,2,3,4,6,8]:
        tests={}
        def test(t):
            if t not in tests:
                rr=ranktest(r,'native',t)
                tests[t]={k:v for k,v in rr.items() if k not in ('lo','hi','vectors')}
            return tests[t]['modular_nullity']
        high=1
        while not test(high):
            high*=2
        low=-1
        while high-low>1:
            mid=(high+low)//2
            if test(mid): high=mid
            else: low=mid
        exact=ranktest(r,'native',high,exact=True)
        need(exact.get('exact_nullity',0)>0,'modular candidate has an exact rational kernel')
        need(low<0 or test(low)==0,'rank certificate excludes every smaller overhead')
        vectors=[]
        for v in exact['vectors']:
            gg=0
            for _,_,b in v: gg=gcd(gg,abs(int(b)))
            vectors.append([(j,e,str(int(b)//gg)) for j,e,b in v])
        forms=[form(r,v,fixed) for v in vectors]
        rec=dict(r=r,minimum_overhead=high,rank_certificates=list(tests.values()),
                 exact_nullity=exact['exact_nullity'],forms=forms)
        records.append(rec)
        print(dict(r=r,minimum_overhead=high,nullity=exact['exact_nullity'],
                   forms=[{k:f[k] for k in ('paid_gain','positive_pair','ternary_guard','logW','max_polynomial_coefficient')} for f in forms]),flush=True)
        (HERE/'q_repair.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__': main()
