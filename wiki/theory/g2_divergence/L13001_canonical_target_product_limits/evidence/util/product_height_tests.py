"""Exact first tests for real/2-adic product and moving-target repairs.

The rational real completion uses the actual fixture prefix followed by
the formal word (110)^infinity. It is NOT the actual future of the source.
All checks survive Python -O. No external theorem is imported.
"""
from fractions import Fraction as F
from math import gcd, log
from pathlib import Path
import json


def need(p, text):
    if not p:
        raise ArithmeticError(text)


def val(p, z):
    z = abs(z)
    need(z != 0, 'nonzero valuation argument')
    k = 0
    while z % p == 0:
        z //= p
        k += 1
    return k


def pnorm(p, z):
    if z == 0:
        return F(0)
    z = F(z)
    e = val(p, z.numerator)-val(p, z.denominator)
    return F(p)**(-e)


def core(z):
    return abs(z)//(2**val(2,z)*3**val(3,z))


def source(n, length):
    xs, ps, ss, bits = [n], [F(1)], [0], []
    for t in range(length):
        bit = xs[-1] % 2
        xs.append((3*xs[-1]+1)//2 if bit else xs[-1]//2)
        ps.append(ps[-1]*(F(3,2) if bit else F(1,2)))
        ss.append(ss[-1]+bit)
        bits.append(bit)
    return xs, ps, ss, bits


def product(q, kappa, n):
    E, A = q.numerator, q.denominator
    b = E-n*A
    need(gcd(b,A)==1, 'primitive original vector')
    f = val(3,E)-val(3,A)
    need(f < 0, 'negative ternary orientation')
    need(b % 3 != 0, 'ternary unit linear form')
    ans = abs(E-kappa*A)*A*pnorm(2,E)*pnorm(2,A)*pnorm(3,b)*pnorm(3,A)
    U,V = core(E),core(A)
    need(ans == U*V*abs(kappa/q-1), 'exact full three-place product')
    return ans


n = 59718906902231428199135911
xs, ps, ss, bits = source(n,149)
# R=5 is the real-tail fixed point of the formal block 110.
kappa = F(xs[-1]+5)/ps[-1]
rs = [kappa*p-x for p,x in zip(ps,xs)]
need(rs[-1]==5, 'declared formal continuation')
for t, bit in enumerate(bits):
    need(rs[t] == ((2*rs[t+1]+1)/3 if bit else 2*rs[t+1]), 'tail recurrence')
    need(rs[t]>=1, 'positive formal real tail floor')

zero, plus = [], []
for t,x in enumerate(xs):
    if t==149:
        continue
    q=F(x)/ps[t]
    if val(3,q.numerator)<val(3,q.denominator):
        a=val(2,x)
        if t+a<=149 and bits[t:t+a]==[0]*a:
            prod=product(q,kappa,n)
            need(prod==rs[t]/2**a and prod>=1, 'zero-shift product floor')
            zero.append(dict(t=t,product=str(prod),v2=a))
    q=F(x+1)/ps[t]
    if val(3,q.numerator)<val(3,q.denominator):
        d,b=val(2,x+1),val(3,x+1)
        if t+d<149 and bits[t:t+d]==[1]*d and bits[t+d]==0:
            prod=product(q,kappa,n)
            need(prod==(rs[t]-1)/(2**d*3**b), 'shift-one exact product')
            need(prod>=F(1,3**(d+b)), 'shift-one product floor with ternary content')
            plus.append(dict(t=t,product=str(prod),d=d,b=b,
                             beats_d_only_floor=prod<F(1,3**d)))

# Random-looking small rational grids, including negative dyadic valuation.
grid=0
for e in range(-5,7):
    for f in range(-7,0):
        for U in (1,5,7,11,35,91):
            for V in (1,5,13,19):
                if gcd(U,V)==1:
                    q=F(2)**e*F(3)**f*F(U,V)
                    product(q,F(1234567,991),n)
                    grid+=1

# Lagged rational targets repair algebraicity but lose strict smallness
# whenever their logarithmic height is o(that of the current birth).
lagged=[0,0]
for shift in (0,1):
    births=[F(x+shift)/p for x,p in zip(xs,ps)]
    for t,q in enumerate(births):
        H=max(q.numerator,q.denominator)
        need(2**t<=H<=(n+1)*3**t, 'canonical birth height bracket')
        if val(3,q.numerator)>=val(3,q.denominator):
            continue
        for s,qs in enumerate(births[:t]):
            if q==qs:
                continue
            need(q>qs, 'canonical births are nondecreasing')
            lower=(F(2,3)**s/3 if shift==0 else F(2,3)**(s+val(2,xs[s]+1)))
            need(q-qs>=lower, 'first active injection lower bound')
            prod=product(q,qs,n)
            need(prod>=lower/kappa, 'lagged-target product floor')
            lagged[shift]+=1

# A sharp counterexample to omitting ternary content. Only the prefix
# through the first even at 40 belongs to the actual ordinary orbit 331.
xx,pp,sss,bb=source(331,11)
need(xx[:9]==[331,497,746,373,560,280,140,70,35], 'actual prefix 331')
t=8
need(bb[t:t+3]==[1,1,0], 'actual local run 110')
R=F(239,99)
kp=F(xx[t])+R
kp/=pp[t]
qp=F(xx[t]+1)/pp[t]
small=product(qp,kp,331)
need(small==F(35,891) and small<F(1,9), 'ternary factor is indispensable')
need(qp==F(1024,3), 'primitive plus-one original')
# The formal continuation after 110 is (1110)^infinity, with tail23/11.
need(R-1==F(2,3)**2*(2*F(23,11)-1), 'formal tail calculation')
word=[1,1,0]+[1,1,1,0]*16
for j in range(len(word)-4):
    d=0
    while j+d<len(word) and word[j+d]:
        d+=1
    need(3*d<=6+2*j, 'depth-two full-pd envelope on periodic formal future')


def height_check(n,t,x,s,q):
    E,A=q.numerator,q.denominator
    y=F(3**s,2**t)*q
    a=y.denominator
    need(a*a<=x**3 and 0<y<=2*x, 'complete current body')
    need(a*E>=2**t, 'original-height denominator floor')
    H=max(E,A)
    need(H*H*x**3>=4**t, 'squared height lower bound')
    need(H*H<=4*4**t*x**5, 'squared height upper bound')
    need(3**s*n<=2**t*x, 'positive ordinary affine inequality')
    return H


# Complete rows from the independently replayed adaptive witness.
wd=Path(__file__).resolve().parents[3]/'L12999_adaptive_source_exchange_blocks/evidence/assets/adaptive_witness.json'
w=json.loads(wd.read_text())
qs=[F(A*n+B,A) for A,B in w['originals']]
wchecks=[]
for k,edge in enumerate(w['edges']):
    t,u=edge['t'],edge['terminal']
    for label,q,c in [('incoming',qs[k],t),('outgoing',qs[k+1],t),('terminal',qs[k+1],u)]:
        H=height_check(n,c,xs[c],ss[c],q)
        wchecks.append(dict(edge=k,kind=label,t=c,height_bits=H.bit_length()))

# Arbitrary local rows test the height bound without support or H2 assumptions.
hgrid=0
for nn in (1,2,3,27,331,n):
    xg,pg,sg,bg=source(nn,80)
    for t in range(81):
        x=xg[t]
        for a in (1,2,3,5,11,31,127):
            if a*a>x**3:
                continue
            for N in (1,a*x,max(1,2*a*x-1)):
                y=F(N,a)
                q=y/pg[t]
                height_check(nn,t,x,sg[t],q)
                hgrid+=1

alpha=log(2)-1.5*log(1.5)
beta=log(2)+2.5*log(1.5)
out=dict(product_grid_checks=grid,zero_shift_checks=len(zero),
         plus_one_checks=len(plus),lagged_target_checks=lagged,
         zero_min=min(zero,key=lambda r:F(r['product'])),
         plus_examples=sorted(plus,key=lambda r:F(r['product']))[:6],
         dropped_ternary_factor_counterexample=dict(source=331,t=8,formal_R=str(R),
                q=str(qp),product=str(small),ordinary_future_asserted=False),
         witness_height_checks=wchecks,height_grid_checks=hgrid,
         logarithmic_height_coefficients=dict(lower=alpha,upper=beta,ratio=alpha/beta),
         formal_continuation_only=True)
(Path(__file__).resolve().parents[1]/'output/product_height_tests.json').write_text(json.dumps(out,indent=2)+'\n')
print('product grid',grid,'actual-prefix zero/plus tests',len(zero),len(plus))
print('exact ternary-factor counterexample',small,'<',F(1,9))
print('height checks',len(wchecks),hgrid,'positive ratio floor',alpha/beta)
print('lagged zero/plus rational-target tests',lagged)
