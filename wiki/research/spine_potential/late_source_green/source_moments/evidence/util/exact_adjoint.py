"""Certify a positive original-band adjoint contribution with rational intervals.
Every endpoint, odd count, source, reset and fractional-power enclosure is exact.
"""
from fractions import Fraction
from collections import Counter
from pathlib import Path
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
import json
P=80;S=1<<P

def win(x):
    h=max(1,x.bit_length()-1);o=0
    for _ in range(h):
        if x&1:x=(3*x+1)//2;o+=1
        else:x//=2
    return x,h,o

def iroot(a,n=20):
    if not a:return 0
    x=1<<((a.bit_length()+n-1)//n)
    while True:
        y=((n-1)*x+a//x**(n-1))//n
        if y>=x:
            if not x**n<=a<(x+1)**n:raise RuntimeError('root bracket')
            return x
        x=y

def coeff(m,t,o):
    a=m+1;v=0
    while a%3==0:a//=3;v+=1
    num=(3**(7*o))<<(28*v+20*P)
    den=(m+1)**35*2**(7*t)
    r=iroot(num//den)
    if not r**20*den<=num<(r+1)**20*den:raise RuntimeError('coefficient bracket')
    return r,r+1

def reset_roots(m):
    z=m;x=m;t=o=0;out=[]
    for step in range(4096):
        if z<4096:return out
        out.append((z,t,o));g=0
        while True:
            x,h,j=win(x);t+=h;o+=j;g+=1
            if x<=z//2:z=x;break
            if g>=4096:raise RuntimeError('unpaid head')
    raise RuntimeError('unpaid source')

def d_token(m,z,t,o,g):
    x=z
    for _ in range(g):
        x,h,j=win(x);t+=h;o+=j
        if x<=z//2:return None
    old=coeff(m,t,o)
    y,h,j=win(x)
    new=coeff(m,t+h,o+j) if y>z//2 else (0,0)
    low=5*new[0]-4*old[1];high=5*new[1]-4*old[0]
    return low,high,(m,z,t,o,x,y,h,j)

report=[]
for K,H,g in ((14,12,3),(13,12,4)):
    low=high=0;tokens=[];roots=Counter();pos=neg=0
    for m in range(1<<K,1<<(K+1)):
        for z,t,o in reset_roots(m):
            if z.bit_length()-1!=H:continue
            d=d_token(m,z,t,o,g)
            if d is None:continue
            a,b,token=d;low+=a;high+=b;tokens.append((a,b,token));roots[z]+=1
            if a>0:pos+=1
            elif b<0:neg+=1
            else:raise RuntimeError('uncertain atom sign')
    if low<=0:raise RuntimeError('signed positive-band witness failed')
    top=sorted(tokens,reverse=True)[:5]
    r=dict(K=K,H=H,g=g,sources=1<<K,contributing_originals=len(tokens),
           positive_originals=pos,negative_originals=neg,
           denominator=5*S,lower_numerator=low,upper_numerator=high,
           lower=float(Fraction(low,5*S)),upper=float(Fraction(high,5*S)),
           positive_top=[dict(interval=[a,b],token=t) for a,b,t in top],roots=dict(roots))
    report.append(r)
    print(json.dumps({k:v for k,v in r.items() if k!='roots'},sort_keys=True))
(OUT/'exact_adjoint.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS exact guarded paths, original weights, signed compensation, and rational enclosures')
