"""A paid ordinary-root family tests induction of the relaxed USU ratio."""
from checks import require
from fractions import Fraction
import math

from fixtures import pred,chain,native_ok,history
from staircases import prime_free
P,Q,R=243,128,115
checks=0
def need(ok,msg):
    global checks
    checks+=1
    require(ok, msg)

def ratio(t0,ds):
    ts,actual=chain(t0,len(ds));need(actual==ds,'one actual prefix')
    B=len(ds);dd=[i for i in range(1,B) if ds[i]!=ds[i-1]]
    a,b=R*t0-ds[0],R*ts[-1]-ds[-1]
    terms=[P**B*a,-Q**B*b]+[-(ds[i]-ds[i-1])*Q**i*P**(B-i) for i in dd]
    g=math.gcd(*terms);M=max(abs(x//g) for x in terms)
    price=prime_free(a)*prime_free(b)
    return Fraction(M*M,(1<<(12*len(dd)))*price**3),M,price

def main():
    out=[]
    for g in (1,2,4,8,16,32,64,128):
        # q^(g+1) W = R mod p^2, and q^g W = 106 mod R.
        w0=R*pow(Q,-(g+1),P*P)%(P*P)
        want=106*pow(Q,-g,R)%R
        Wbase=w0+P*P*((want-w0)*pow(P*P,-1,R)%R)
        for k in range(3):
            W=Wbase+k*R*P*P
            u0=(Q**(g+1)*W-R)//(P*P)
            y0=Q*u0
            need(y0%R==106,'unchanged physical coset')
            t0=(y0+9)//R
            if pred(t0)[0] is None: break
        else:raise ArithmeticError('three choices avoid the two predecessor residues')
        ds=[9,8]+[9]*g
        ts,actual=chain(t0,g+2)
        need(actual==ds and native_ok(t0,ds),'entire finite ordinary native word')
        need(history(ts[-1])==(g+2,2,t0),'complete unique inverse history')
        u1=(Q**g*W+1)//P
        need(Q*u1==P*u0+1 and Q**g*W==P*u1-1,'both exact switch equations')
        need(math.gcd(u1,6)==1,'middle endpoint entire nonunit')
        z0,m0,p0=ratio(t0,[9,8]);z1,m1,p1=ratio(t0,[9,8,9])
        need(z1>z0,'local nonincrease is false')
        need(m1==P*m0-Q,'exact new-switch maximum')
        need(p0==prime_free(u0)*u1 and p1==prime_free(u0)*prime_free(W),
             'entire before-and-after nonunit prices')
        need(z1/z0>=Fraction((P-1)**2*Q**(3*g),2**12*P**3),
             'unbounded local ratio lower bound')
        need(z0<=1 and z1<=1,'global USU-half survives finite stress')
        out.append(dict(g=g,root=str(t0),W=W,U0=str(u0),U1=str(u1),
                        Z_before=str(z0),Z_after=str(z1),
                        diagnostic_log2_jump=math.log2((z1/z0).numerator)-math.log2((z1/z0).denominator),
                        complete_depth=g+2))

    return dict(rows=out, checks=checks)
