"""Test the exact integral split and source-local head guard of joint lifts."""
from fractions import Fraction as F
from util.full_conductor import check
import math

from util.lattices import normalize



def one(r):
    source=r['source']; a,b=r['map']; m=r['m']
    A,B,P=r['polynomials']
    yy,ff,counts=normalize(source,a,b,m)
    t=[2**j*y for j,y in enumerate(yy)]
    I=[sum((F(B[j])*ff[k-j] for j in range(len(B)) if 0<=k-j<m),F(0)) for k in range(m)]
    check((all(x.denominator==1 for x in I)), 'integral_split: all(x.denominator==1 for x in I)')
    I=list(map(int,I))
    head=sum(x*2**j for j,x in enumerate(B))
    WB=sum(abs(x)*2**j for j,x in enumerate(B))
    ZB=source*head+sum(x*2**j for j,x in enumerate(I))
    endpoint=sum((F(x)*2**j*t[m-j] for j,x in enumerate(B)),F(0))
    check((ZB==endpoint and ZB%(1<<m)==0), 'integral_split: ZB==endpoint and ZB%(1<<m)==0')
    PA=[(P[k] if k<len(P) else 0)-I[k] for k in range(m)]
    ZA=source*sum(x*2**j for j,x in enumerate(A))+sum(x*2**j for j,x in enumerate(PA))
    check((ZA%(1<<m)==0 and ZA+ZB==r['image']*(1<<m)), "integral_split: ZA%(1<<m)==0 and ZA+ZB==r['image']*(1<<m)")
    split_poly_bill=source*sum(abs(x)*2**j for j,x in enumerate(A))+sum(abs(x)*2**j for j,x in enumerate(PA))
    bound_I=WB*sum(abs(ff[k])*2**k for k in range(m))
    norm_I=sum(abs(x)*2**j for j,x in enumerate(I))
    check((norm_I<=bound_I), 'integral_split: norm_I<=bound_I')
    guard=None
    if b==1:
        check((all(t[j+1]>=t[j] for j in range(m))), 'integral_split: all(t[j+1]>=t[j] for j in range(m))')
        error=sum((abs(x)*2**j*(t[m]-t[m-j])/t[m] for j,x in enumerate(B)),F(0))
        check((abs(F(ZB)/t[m]-head)<=error), 'integral_split: abs(F(ZB)/t[m]-head)<=error')
        if error<abs(head):
            check((ZB), 'integral_split: ZB')
        if WB*t[m]<(1<<m):
            check((ZB==0), 'integral_split: ZB==0')
        if error<1 and ZB==0:
            check((head==0), 'integral_split: head==0')
        guard=dict(error=str(error),certified_nonzero=error<abs(head),
                   integral_zero_bound=str(WB*t[m]/(1<<m)),
                   coefficient_root=not head,head=str(head))
    return dict(source=source,map=[a,b],m=m,lengths=r['lengths'],
                normalized_value_quotient=str(ZB//(1<<m)),ordinary_value_quotient=str(ZA//(1<<m)),
                normalized_head=str(head),normalized_weighted_norm=str(WB),
                normalized_product_degree=max((j for j,x in enumerate(I) if x),default=-1),
                ordinary_remainder_degree=max((j for j,x in enumerate(PA) if x),default=-1),
                normalized_integer_product=I,ordinary_remainder=PA,
                original_poly_bill=r['polynomial_bill'],split_poly_bill=str(split_poly_bill),
                norm_I=str(norm_I),bound_I=str(bound_I),guard=guard)



def endpoint_rows():
    endpoints=[]
    for source,a,b in [(27,3,1),(871,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1)]:
        yy,ff,counts=normalize(source,a,b,120)
        states=[int(y*a**o) for y,o in zip(yy,counts)]
        for m in range(2,121):
            if not states[m-1]%2:
                continue
            ell=0
            while ell<m and states[m-1-ell]%2:
                ell+=1
            D=a**(counts[m]-ell)
            coeff=[a*states[m-1],-states[m]]
            ip=[sum((F(coeff[j])*ff[k-j] for j in range(2) if k>=j),F(0)) for k in range(m)]
            actual=math.lcm(*(x.denominator for x in ip))
            check((D==actual), 'integral_split: D==actual')
            B=[D*x for x in coeff]
            I=[int(D*x) for x in ip]
            check((math.gcd(*B,*I)==1), 'integral_split: math.gcd(*B,*I)==1')
            check((B[0]+2*B[1]==-b*D), 'integral_split: B[0]+2*B[1]==-b*D')
            check((source*(B[0]+2*B[1])+sum(x*2**j for j,x in enumerate(I))==0), 'integral_split: source*(B[0]+2*B[1])+sum(x*2**j for j,x in enumerate(I))==0')
            check((I[-1]), 'integral_split: I[-1]')
            record=dict(source=source,map=[a,b],m=m,terminal_odd_run=ell,
                        odd_count=counts[m],clear=str(D),B=list(map(str,B)),
                        I=list(map(str,I)),head=str(-b*D),product_degree=m-1)
            if b==1:
                tprev=2**(m-1)*yy[m-1]; tm=2**m*yy[m]
                error=2*abs(B[1])*(tm-tprev)/tm
                check((error==D), 'integral_split: error==D')
                record['guard_error']=str(error)
            endpoints.append(record)
    return endpoints
