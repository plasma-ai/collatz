"""Exact weighted macro kernel and source-zero quotient for fixed histories."""
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpz_mat

from .checks import need as req
from .hankel import prefix, v2


def power(a, k):
    return F(a**k) if k >= 0 else F(1,a**(-k))


def eval_poly(cs, z):
    value=F(0)
    for c in reversed(cs):
        value=value*z+c
    return value


def check(n, blocks, r, a=3, b=1):
    ell0,o0=7,5
    saturated=True
    kernel_method="hnf"
    cs=[]
    carry_quotient=[]
    t,O=0,0
    Atot,Btot=1,0
    for j,w in enumerate(blocks):
        Aj,Bj=prefix(w,a,b)[-1]
        odd=sum(w)
        cs.append(F(Bj*(1<<(t-ell0*j)))*power(a,o0*j-O-odd))
        Btot=Aj*Btot+Bj*(1<<t)
        Atot*=Aj
        t+=len(w)
        O+=odd
        if n is not None:
            xend=F(Atot*n+Btot,1<<t)
            req(xend.denominator==1,"one fixed actual source")
            carry_quotient.append(-power(a,o0*j-O)*(1<<(t-ell0*(j+1)))*xend)
    p=(3*r)//5
    rows=[]
    for k in range(p+1,r):
        row=[cs[k-j] for j in range(p+1)]
        den=lcm(*(c.denominator for c in row))
        row=[int(c*den) for c in row]
        g=gcd(*row)
        rows.append([v//g for v in row] if g else row)
    transpose=fmpz_mat(rows).transpose()
    hnf,transform=transpose.hnf(transform=True)
    req(hnf==transform*transpose,"exact integer transform")
    req(abs(int(transform.det()))==1,"unimodular kernel transform")
    basis=[[int(transform[i,j]) for j in range(p+1)]
           for i in range(p+1)
           if all(hnf[i,j]==0 for j in range(len(rows)))]
    req(len(basis)==p+1-transpose.rank(),"all kernel dimensions recovered")
    before=fmpz_mat(basis)
    after,shortener=before.lll(transform=True)
    req(after==shortener*before and abs(int(shortener.det()))==1,
        "unimodular LLL transform")
    basis=after.tolist()
    alpha=F(1<<ell0,a**o0)
    gs=[]
    if n is not None:
        for k in range(r):
            g=((a**o0)*gs[-1]-cs[k])/(1<<ell0) if k else -(n+cs[0])/(1<<ell0)
            gs.append(g)
            req(g==carry_quotient[k],"quotient coefficients are actual carries")
    forms=[]
    for row in basis:
        qs=list(map(int,row))
        ps=[sum((qs[j]*cs[k-j] for j in range(k+1)),F(0)) for k in range(p+1)]
        req(all(sum((qs[j]*cs[k-j] for j in range(p+1)),F(0)) == 0
                for k in range(p+1,r)),"weighted coefficient cancellation")
        qa,pa=eval_poly(qs,alpha),eval_poly(ps,alpha)
        if n is not None:
            hp=sum((qs[j]*gs[p-j] for j in range(p+1)),F(0))
            req(hp == -F((a**o0)**p,(1<<ell0)**(p+1))*(n*qa+pa),
                "source-zero module evaluation identity")
            if n*qa+pa==0:
                req(all(sum((qs[j]*gs[k-j] for j in range(p+1)),F(0))==0
                        for k in range(p,r)),"source-zero Pade quotient")
        den=lcm(qa.denominator,pa.denominator)
        aa,bb=int(qa*den),int(pa*den)
        content=gcd(aa,bb)
        if not content:
            forms.append({"zero_pair":True})
            continue
        A,B=aa//content,bb//content
        precision=ell0*r-v2(content)
        val=A*n+B
        if precision>=0:
            req(val % (1<<precision)==0,"same-source weighted divisibility")
        h=abs(A)+abs(B)
        forms.append({"zero_pair":False,"precision":precision,
                      "height_bits":h.bit_length(),"surplus":precision-log2(h),
                      "at_actual_source_zero":None if n is None else A*n+B==0,
                      "one_sign":A*B>=0,"Q_height_bits":sum(map(abs,qs)).bit_length(),
                      "A":str(A),"B":str(B)})
    good=[f for f in forms if not f["zero_pair"]]
    return {"map":a,"offset":b,"seed":n,"r":r,"p":p,
            "saturated":saturated,
            "kernel_method":kernel_method if saturated else "rational_basis",
            "actual_carry_quotient_checked":n is not None,
            "ell0":ell0,"o0":o0,"dimension":len(basis),
            "best_surplus":max((f["surplus"] for f in good),default=None),
            "best_nonzero_at_actual":max((f["surplus"] for f in good
                 if f["at_actual_source_zero"] is False),default=None),
            "zero_at_actual":sum(f["at_actual_source_zero"] is True for f in good),
            "forms":forms}
