"""Guarded-walk normal form and source-height tests, all exact.

Only bounded tests are performed here. A clock cutoff is a declared
search cutoff, never an assertion that an unvisited path is absent.
"""
from fractions import Fraction as F
import json
import random

from util.center_math import check, literal, clock


def forward(x, a=3, b=1):
    return (a*x+b)//2 if x%2 else x//2


class Walk:
    def __init__(self,n,a=3,b=1):
        self.n=self.z=self.endpoint=n
        self.a,self.b=a,b
        self.t=0
        self.A=F(1)
        self.gamma=F(1)
        self.head=[]
        self.cancellations=0

    def advance(self):
        bit=self.z%2
        k=F(self.a if bit else 1,2)
        self.z=forward(self.z,self.a,self.b)
        self.gamma/=k
        if self.head:
            check(self.head[0]==bit,'normal form first edge')
            self.head.pop(0)
            self.cancellations+=1
        else:
            check(self.z==forward(self.endpoint,self.a,self.b),'empty-head advance')
            self.endpoint=self.z
            self.t+=1
            self.A*=k

    def inverse(self,bit):
        if bit:
            check((2*self.z-self.b)%self.a==0,'whole inverse edge guard')
            self.z=(2*self.z-self.b)//self.a
        else:
            self.z*=2
        check(self.z>0 and self.z%2==bit,'inverse positivity and parity')
        self.gamma*=F(self.a if bit else 1,2)
        self.head.insert(0,bit)

    def verify(self):
        y=self.z
        K=F(1)
        for bit in self.head:
            check(y%2==bit,'replay parity')
            K*=F(self.a if bit else 1,2)
            y=forward(y,self.a,self.b)
        check(y==self.endpoint and K/self.A==self.gamma,'normal-form endpoint and clock')
        # Positive carry is needed here; do not apply to the minus control.
        if self.b>0:
            check(self.gamma*self.z<=F(self.endpoint)/self.A,'physical budget')


def random_walk_tests():
    rng=random.Random(1161)
    rows=[]
    for a,b,n in ((3,1,31),(3,1,1567),(3,-1,5),(5,1,7)):
        w=Walk(n,a,b)
        for _ in range(40):w.advance();w.verify()
        for j in range(4000):
            choices=['f','i0']
            z=(2*w.z-b)
            if z%a==0 and z//a>0 and (z//a)%2:
                choices.append('i1')
            choice=rng.choice(choices)
            if choice=='f':w.advance()
            else:w.inverse(int(choice[1]))
            w.verify()
        rows.append({'a':a,'b':b,'n':n,'steps':4000,
                     'cancelled_pairs':w.cancellations,
                     'original_t':w.t,'remaining_head':len(w.head)})
    return rows


def high_peak_family(k):
    check(k>=4 and k%2==0,'even family parameter')
    n=5*2**k-1
    m=15*2**(k-2)-1
    xs,w=literal(n,k+2)
    ys,v=literal(m,k)
    check(w=='1'*k+'00' and v=='1'*(k-2)+'01','whole words')
    check(xs[-1]==ys[-1] and clock(v)/clock(w)==F(4,3),'family join')
    check(n%3 and m%3 and m<n,'positive unit source order')
    for h in range(1,len(w)+1):check(clock(w[:h])>=1,'noncontracting original')
    peak=max(ys)
    check(peak==5*3**(k-1)-1,'exact incoming peak')
    # Replay the incoming path with its exact state-dependent height ceiling.
    target=xs[-1]
    A=clock(w)
    z=target
    gamma=1/A
    B=F(target)/A
    for bit in reversed(v):
        if bit=='0':
            z*=2; gamma/=2
        else:
            check((2*z-1)%3==0,'full odd guard')
            old_gamma=gamma
            z=(2*z-1)//3; gamma*=F(3,2)
            B-=old_gamma/2
        check(gamma*z==B and z<=F(target)/(A*gamma),'exact moving cap')
    check(z==m,'recovered donor')
    return {'k':k,'n':n,'m':m,'incoming_peak':peak,
            'peak_over_n':str(F(peak,n)),'gain':'4/3'}


def boundary_head(n,t,m,M):
    xs,w=literal(n,t)
    ys,v=literal(m,M)
    check(xs[-1]==ys[-1],'actual calibration head')
    A=clock(w)
    # A_t>=1 is the domain of the inverse first-crossing statement.
    check(A>=1,'noncontracting endpoint')
    gamma=1/A
    z=xs[-1]
    taken=[]
    crossing=None
    for bit in reversed(v):
        if bit=='0':z*=2;gamma/=2
        else:
            check((2*z-1)%3==0,'boundary guard')
            z=(2*z-1)//3;gamma*=F(3,2)
        check(z%3,'every intermediate of a unit head is a unit')
        taken.insert(0,bit)
        if gamma>1:
            crossing=(z,''.join(taken),gamma)
            break
    check(crossing is not None,'some boundary crossing')
    mm,vv,gg=crossing
    check(vv[0]=='1' and 1<gg<=F(3,2),'bounded overshoot')
    for h in range(1,len(vv)+1):
        check(clock(vv[:h])>=gg,'strong prefix clock bound')
    return {'n':n,'t':t,'given_m':m,'given_M':M,
            'boundary_m':mm,'boundary_M':len(vv),'boundary_P':vv.count('1'),
            'gain':str(gg),'budget':str(gg*mm)}


if __name__=='__main__':
    out={'normal_form':random_walk_tests(),
         'unbounded_peaks':[high_peak_family(k) for k in (4,6,8,16,32,64,128)],
         'boundary':[boundary_head(1567,7,703,74),
                     boundary_head(8191,0,4255,26),
                     boundary_head(2047,0,1819,3),
                     boundary_head(1065252552699,39,(1065252552699-27)//32,34)]}
    print(json.dumps(out,indent=2))
