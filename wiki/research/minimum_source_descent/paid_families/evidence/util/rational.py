"""Rational-core H1 chain first tests: denominator persistence and new classes.

The exact word-identity chain has invariant prime-to-6 scale core p/q.
Every stretch deposit must be divisible by q.  This script recomputes
the prefix-gcd diagnostic and replays three admitted rational classes.
Finite tapes certify identities and admission, not infinite realization.
"""

from .checks import need
from fractions import Fraction as F
from math import gcd
import json,random
from .words import info,D1,source,follow

def deposit(w,mult=3):
    d=o=0
    for j,c in enumerate(w):
        if c=='1':d*=mult;o+=1
        else:d+=2**j
    return d

def coprime_core(d):
    while d%2==0:d//=2
    while d%3==0:d//=3
    return d

def witness(R,Rp,denom,depths):
    a=len(Rp)-len(R);ratio=F(D1(Rp),D1(R)*2**a)
    need((Rp.count('1')-R.count('1')==a and 0<ratio<1), "exact obligation: Rp.count('1') - R.count('1') == a and 0 < ratio < 1")
    W=''.join('1'*d+R for d in depths)+'1'*(max(depths)+3)
    n=source(W);period=2**len(W)
    n+=period*((-1-n)*pow(period,-1,denom)%denom)
    b=ratio*(n+1)-1
    need((b.denominator==1 and 0<b<n), 'exact obligation: b.denominator == 1 and 0 < b < n')
    x,y=n,int(b);cx=cy=F(1);rows=[]
    for d in depths:
        wi,wo='1'*d+R,'1'*(d-a)+Rp
        x,y=follow(x,wi),follow(y,wo)
        ni,oi,_=info(wi);no,oo,_=info(wo)
        cx*=F(3**oi,2**ni);cy*=F(3**oo,2**no)
        need((y+1==ratio*(x+1) and cx==cy and (x+1)%denom==0), 'exact obligation: y + 1 == ratio * (x + 1) and cx == cy and ((x + 1) % denom == 0)')
        rows.append(dict(depth=d,x=str(x),y=str(y)))
    return dict(R=R,Rp=Rp,a=a,D=D1(R),Dp=D1(Rp),price=str(ratio),
                admission_modulus=denom,source=str(n),donor=str(b),rows=rows)

def cycle(n,a,c):
    x=n;seen={};xs=[];bits=[]
    while x not in seen:
        seen[x]=len(xs);xs.append(x);b=x%2;bits.append(str(b))
        x=(a*x+c)//2 if b else x//2
    need((x==n), 'exact obligation: x == n')
    clock=F(a**sum(int(b) for b in bits),2**len(bits))
    return dict(mult=a,constant=c,source=n,states=xs,word=''.join(bits),clock=str(clock),
                completion='zero' if clock>1 else 'infinite')

def main():
    words=['0'+format(i,'013b') for i in range(8192)];rng=random.Random(441)
    rows=[]
    for trial in range(120):
        tape=[rng.choice(words) for _ in range(12)];g=0;gs=[]
        for R in tape:g=gcd(g,coprime_core(D1(R)));gs.append(g)
        rows.append(dict(trial=trial,tape=tape,gcds=gs))
    counts=[sum(row['gcds'][k]>1 for row in rows) for k in range(12)]
    need((counts==[120,7,2,0,0,0,0,0,0,0,0,0]), 'exact obligation: counts == [120, 7, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0]')
    ww=[witness('0001','01100',7,[3,4,5,6,7,8,9,10]),
        witness('0010','01100',17,[3,4,5,6,7,8,9,10]),
        witness('001110','011100',113,[3,4,5,6,7,8,9,10])]
    need((D1('00')==3 and D1('0')==1), "exact obligation: D1('00') == 3 and D1('0') == 1")
    need((D1('001110')==113 and D1('011100')==75), "exact obligation: D1('001110') == 113 and D1('011100') == 75")
    cc=[cycle(n,3,-1) for n in [1,5,17]]+[cycle(n,5,1) for n in [1,13,17]]
    native=[dict(R=R,Rp=Rp,mult=a,price=str(F(deposit(Rp,a),2*deposit(R,a))))
            for R,Rp in [('0001','01100'),('0010','01100')] for a in [3,5]]
    need([row['price'] for row in native] == ['11/14', '7/10', '33/34', '49/46'],
         'native rational class prices')
    need([row['clock'] for row in cc] == ['3/2', '9/8', '2187/2048',
                                         '25/32', '125/128', '125/128'],
         'six native control clocks')
    out=dict(scope='fixed parse, invariant rational core, a<=10 compiler comparison',
             nontrivial_gcd_counts=counts,rows=rows,witnesses=ww,controls=cc,native_prices=native)
    print('nontrivial denominator counts',counts)
    print('rational class prices',[w['price'] for w in ww])
    print('native prices',native)
    print('literal eight-stretch witnesses and six native cycles passed')

if __name__=='__main__':main()
