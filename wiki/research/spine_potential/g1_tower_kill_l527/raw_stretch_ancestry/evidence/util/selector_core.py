"""Exact literal-source identities and integer convolution kernels."""
from fractions import Fraction as F
from math import gcd
from flint import fmpz_mat
from .checks import checks, require as need

def word(a, x, odd_stop):
    """Literal even coefficients, no initial extra one; h=(a-2)x+1."""
    c = [0] * (odd_stop + 1)
    states = {}
    o = e = 0
    h0 = (a-2)*x+1
    while o <= odd_stop:
        if x % 2 == 0:
            c[o] += 1 << e
            e += 1
            x //= 2
        else:
            states[o] = (e, x)
            x = (a*x+1)//2
            o += 1
    return h0, c, states

def eval_scaled(q, a=3):
    n = len(q)-1
    return sum(v*2**j*a**(n-j) for j, v in enumerate(q))

def kernel(c, n, m, beta=F(0)):
    w = [1 << (beta.numerator*j//beta.denominator) for j in range(n+1)]
    rows=[]
    for k in range(n+1,n+m+1):
        row=[w[j]*c[k-j] for j in range(n+1)]
        g=0
        for v in row: g=gcd(g,v)
        rows.append([v//g for v in row] if g else row)
    at=fmpz_mat([[rows[i][j] for i in range(m)] for j in range(n+1)])
    h,u=at.hnf(transform=True)
    need(u*at==h,'HNF transformation')
    ker=[[int(u[i,j]) for j in range(n+1)] for i in range(n+1)
         if all(h[i,j]==0 for j in range(m))]
    rr=fmpz_mat(ker).lll(delta=0.99)
    rs=[[int(rr[i,j]) for j in range(n+1)] for i in range(len(ker))]
    qs=[[w[j]*r[j] for j in range(n+1)] for r in rs]
    for q in qs:
        need(all(sum(q[j]*c[k-j] for j in range(n+1))==0 for k in range(n+1,n+m+1)), 'kernel row')
    return rs,qs

def pair(c,q,a=3):
    n=len(q)-1
    p=[sum(q[j]*c[k-j] for j in range(k+1)) for k in range(n+1)]
    return eval_scaled(p,a),eval_scaled(q,a)

def identities():
    cases=[]
    for a,seeds in [(3,[2,7,26,795]),(5,[3,7,21])]:
        for x in seeds:
            C,c,st=word(a,x,80)
            g=[]
            for k in range(len(c)):
                g.append(F((C if k==0 else a*g[k-1])+c[k],2))
                E,X=st[k]
                need(g[k].denominator==1,'integral orbit series')
                need(g[k]==F(2)**(E-1)*((a-2)*X+1),'orbit coefficient')
                phi=C+sum(c[j]*F(2,a)**j for j in range(k+1))
                need(phi==F(2)**E*F(2,a)**k*((a-2)*X+1),'real partial product')
            n,m=24,16
            rs,qs=kernel(c,n,m)
            for q in qs:
                A,B=pair(c,q,a)
                yn=sum(q[j]*g[n-j] for j in range(n+1))
                ym=sum(q[j]*g[n+m-j] for j in range(n+1))
                need(A+C*B==2**(n+1)*yn,'escape coefficient')
                need(a**m*yn==2**m*ym,'complete filtered gap')
                L=n+m
                full=[sum(q[j]*c[k-j] for j in range(n+1) if 0<=k-j<=L) for k in range(L+n+1)]
                phi=C+sum(c[k]*F(2,a)**k for k in range(L+1))
                tail=sum(full[k]*F(2,a)**k for k in range(L+1,L+n+1))
                need(A+C*B==a**n*(F(B,a**n)*phi-tail),'finite exact arch identity with boundary tail')
            cases.append({'a':a,'x0':x,'C':C,'first_g':str(g[0]),'kernel_rank':len(qs)})
    # The original-exit convention must not add a separate 1.
    C,c,st=word(3,26,8)
    need(C==27 and c[0]==1, 'seed-seven exit fixture')
    bad_g0=F(C+c[0]+1,2)
    need(bad_g0==F(29,2), 'extra-one nonintegrality witness')
    # The inverse-square projection center fails even for Z and e=1/10.
    mu,e=F(1,2),F(1,10)
    bad_center=2*mu*e/(e*e)
    need(bad_center==10 and bad_center>3*mu, 'rounding center counterexample')
    return {'cases':cases,'extra_one_g0':str(bad_g0),'bad_rounding_center':str(bad_center),'checks_passed':checks.passed}

def coeff_unit(depths, K):
    c=[0]*(K+1)
    pos=idx=0
    while pos<=K:
        c[pos]=1<<idx
        pos+=depths(idx+1)
        idx+=1
    return c
