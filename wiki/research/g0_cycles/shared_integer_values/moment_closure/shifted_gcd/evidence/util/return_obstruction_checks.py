"""Exact author replay of retained cyclic-return mathematics.

Uses no discovery producer. This is not independent review.
"""

from .support import require
from .return_inputs import load_asset
from fractions import Fraction as F
from math import gcd


def v2(n):
    require(n!=0,'nonzero valuation')
    return (abs(n)&-abs(n)).bit_length()-1

def walk(u,word,ordinary=False):
    us=[u]
    for e in word:
        n=14*u-5
        require(n>5 and n.numerator%2==n.denominator%2==1,'positive odd numerator coordinate')
        z=3*n+5
        require(v2(z.numerator)-v2(z.denominator)==e and e%3==1,'actual permitted exponent')
        n=z/2**e
        u=(n+5)/14
        if ordinary:require(u.denominator==1 and u.numerator%5!=0,'ordinary and reduced denominator five')
        us.append(u)
    return us

def crossing(l,a):
    return l>0 and 5*(8**l-1)<21*a and 14*a<5*(8**l-1)

def main():
    tw=load_asset('relaxed_height_witness.json')
    P=tw['prefix'];h,t=tw['descending'],tw['rising']
    word=P+[4]*h+[1]*t
    u=F(tw['u']);us=walk(u,word)
    require(us[-1]==8**5*u-8048,'full twisted endpoint')
    require(min(us)>26,'all displayed low values above 26')
    require(min(us)<27 and 2**436<u<2**437,'stated minimum and endpoint magnitude')
    require(u>len(word)*3**((sum(word)+15+9)//10),'counterexample to proposed exponential estimate')
    require((u.numerator*pow(u.denominator,-1,2**90))%2**90==tw['residual'],'retained 90-bit cylinder')
    require(min(walk(us[-1],tw['high_prefix']))>26,'retained high prefix')
    p=len(P);EP=C=0
    for e in P:
        C=3*C+5*((2**(e-1)-1)//7)*2**EP
        EP+=e
    E=sum(word);j=len(word);D=2**(E+15)-3**j
    N=u*D
    require(N.denominator==1,'twisted numerator integral')
    A=13*3**p*8048+8**5*(13*C-5*2**EP)
    X=A*2**t+5*3**(p+t)
    require(13*3**p*N-(5*2**EP-13*C)*D==2**(E-t)*X,'compressed-divisor identity')
    require(0<X<D,'compressed numerator excludes ordinary integrality')
    require(u.denominator!=1,'rational countermodel only')
    print('twisted countermodel: j',j,'E',E,'D bits',D.bit_length(),'compressed X bits',X.bit_length())

    ex=load_asset('first_crossing_expansion.json')
    l,a=ex['entry']['root'];u=F(ex['input'])
    require(u.denominator==1 and u.numerator%5 and (8**l*u-a).numerator%5,'ordinary reduced initial pair')
    p=walk(u,ex['words'][0],True);q=walk(8**l*u-a,ex['words'][1],True)
    require(min(p+q)>=1,'ordinary positivity')
    EP=EQ=0;hits=[]
    for k in range(len(p)):
        if k:
            EP+=ex['words'][0][k-1];EQ+=ex['words'][1][k-1]
        require((EP-EQ)%3==0,'allowed clock difference')
        L=l+(EP-EQ)//3
        lo,hi=(p[k],q[k]) if L>=0 else (q[k],p[k])
        aa=8**abs(L)*lo-hi
        require(aa.denominator==1,'integer offset on actual pair')
        if crossing(abs(L),aa):hits.append([k,abs(L),int(aa)])
    require(hits==ex['crossings']==[[0,5,8048],[2281,5,11356]],'complete first crossing, with no omitted crossing')
    ratio=max(p[-1],q[-1])/max(p[0],q[0])
    require(ratio==F(ex['ratio']) and ratio>10**7,'strict increase by over ten million')
    print('ordinary first crossing: rows',len(p)-1,'input bits',int(u).bit_length(),'maximum ratio > 10^7')

    one=load_asset('single_crossing_cycle.json')
    us=[F(x) for x in one['values']];w=one['word']
    require(walk(us[0],w)==us+[us[0]],'single-crossing rational cycle')
    require(len(set(us))==len(us) and min(us)>1,'primitive cycle above one in U')
    cs=[]
    for i,x in enumerate(us):
        for k,y in enumerate(us):
            if x<=y:continue
            power=8;l=1
            while power*(y-F(5,14))<x-F(5,14):
                aa=power*y-x
                if crossing(l,aa):cs.append([k,i,l,str(aa)])
                power*=8;l+=1
    require(cs==one['crossings']==[[1,6,1,'1140/499']],'exactly one geometric crossing')
    print('triple-forcing geometric control: one crossing, offset 1140/499, nonordinary U')

    # Check the general entropy threshold by rational logarithm intervals.
    def logs(x,n=180):
        if x<1:
            lo,hi=logs(1/x,n)
            return -hi,-lo
        z=(x-1)/(x+1)
        L=2*sum((z**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
        U=L+2*z**(2*n+1)/((2*n+1)*(1-z*z))
        return L,U
    # s=5/3 (looser than log2(158/51)); mean k=2/9.
    # Natural word entropy H(mu)=(1+mu)ln(1+mu)-mu ln(mu).
    # At s=5/3 this threshold is slightly too large; use s=33/20 instead.
    s=F(33,20);mu=(s-1)/3
    l2,h2=logs(F(2));lA,hA=logs(1+mu);lB,hB=logs(mu)
    Hupper=(1+mu)*hA-mu*lB
    require(158**20 < 2**33*51**20,'ordinary minimum gives exponent mean below 33/20')
    require(2*Hupper < s*l2,'two independent thin-word entropies below bit entropy')
    print('scalar entropy inequality: 2 H(13/60) < (33/20) ln2; not an intersection theorem')
    p13=walk(F(120,13),[1,1,1,4,1])
    q13=walk(F(180,13),[1,1,4,1,1])
    require(p13[-1]==p13[0] and q13[-1]==q13[0] and min(p13+q13)>1,'thin periodic rational pair')
    require(q13[0]==8*p13[0]-60,'integral pair offset in the thin entropy regime')
    print('entropy warning control: S(1,60), periodic pair (120/13,180/13), exponent mean 8/5')
