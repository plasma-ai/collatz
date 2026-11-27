"""Exact checks of lost components, admissible slot intervals, and mixed division."""
from fractions import Fraction as F
from math import gcd
import json
import sys
import flint
from member_tests import word_data,dvec,rotate_capped,cycle_values,core


def eg(a,b):
    if b==0:
        return 1,0
    x,y=eg(b,a%b)
    return y,x-(a//b)*y


def t_mod(k,e,d,m=3):
    a,b=eg(k,e)
    if a*k+b*e!=1:
        raise ValueError("coprime totals required")
    return pow(2,a,d)*pow(m,b,d)%d


def orbit(x,m,c):
    seen={};xs=[];w=[]
    while x not in seen:
        seen[x]=len(xs);xs.append(x);v=m*x+c;e=0
        if v<=0:
            raise ValueError("positive native controls only")
        while v%2==0:
            v//=2;e+=1
        w.append(e);x=v
    if seen[x]!=0:
        raise ValueError("not the claimed cycle")
    return w,xs


def phi_derivative(w,m,c):
    w=rotate_capped(w);k,e,_,d,C=word_data(w,m)
    D=abs(d);t=t_mod(k,e,D,m)
    ds=dvec(w)
    phi=c*sum(pow(t,-di,D) for di in ds)%D
    derivative=c*sum(-di*pow(t,-di-1,D) for di in ds)%D
    return {"word":w,"m":m,"c":c,"D":d,"t":t,
            "forcing_phi_mod_D":phi,"forcing_derivative_mod_D":derivative}


def interval(k,e,a,b):
    ks=[int(a<=r<b) for r in range(k)]
    w=[]
    for j in range(k):
        r=j*e%k;nr=(j+1)*e%k
        w.append(((j+1)*e)//k-(j*e)//k+ks[r]-ks[nr])
    p=[0]*(b+1);p[b]+=1;p[b-a]-=1;p[0]+=1
    modulus=flint.fmpz_poly([-2]+[0]*(k-1)+[1])
    O=abs(int(modulus.resultant(flint.fmpz_poly(p))))
    while O%2==0:
        O//=2
    return w,O


def projection():
    w=[1,1,1,1,1,5];k,e,_,d,C=word_data(w)
    xs=cycle_values(w);ds=dvec(w);lam=[F(0)]*k
    for x,di in zip(xs,ds):
        q,r=divmod(-di,k);lam[r]+=x*F(2)**q
    beta=[0]*k;q,r=divmod(e,k);beta[r]+=2**q;beta[0]-=3
    f=flint.fmpz_poly([-2]+[0]*(k-1)+[1])
    return {"word":w,"D":d,"C":C,"values":list(map(str,xs)),
            "lambda_coordinates":list(map(str,lam)),
            "norm_beta":int(f.resultant(flint.fmpz_poly(beta)))}


if __name__=="__main__":
    print(json.dumps({"projection":projection()}))
    for m,c,x in [(3,-1,17),(5,1,13),(5,1,17),(3,5,187)]:
        w,xs=orbit(x,m,c)
        print(json.dumps({"mixed_quotient":phi_derivative(w,m,c)}))
    bad=[];bad_admissible=[];checked=0
    for k in [12,17,29,41,53,94,147]:
        e=next(e for e in range(k+1,2*k+1) if 2**e>3**k)
        if gcd(k,e)!=1:continue
        for a in range(1,k):
            for b in range(a+1,k+1):
                w,O=interval(k,e,a,b)
                admissible=min(w)>=1
                if admissible!=(b<=e-k):
                    raise RuntimeError((k,e,a,b,w))
                checked+=1
                if b<k and O>=2**e-3**k:
                    row={"K":k,"E":e,"a":a,"b":b,"O":O,"D":2**e-3**k,
                         "admissible":admissible,"zero_positions":[j for j,x in enumerate(w) if x<1]}
                    bad.append(row)
                    if admissible:bad_admissible.append(row)
    print(json.dumps({"interval_profiles":checked,"bad_below_K":bad,"bad_admissible":bad_admissible}))
