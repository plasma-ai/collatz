"""First tests of unbounded ordinary past and corrected half-turn closure."""
from closed_source_tests import component, OUT, require, cylinder
from util.order_grammar import edges, GO
from fractions import Fraction as F
from math import gcd
import json

H=(73,101,143,103)


def v3(n):
    t=0
    while n%3==0:
        t+=1
        n//=3
    return t


def long_past(r):
    m=(3**(2*r)-1)//8
    e=3**(2*r+1)
    require(e==24*m+3, 'e and m')
    L=(3*2**e-143)//17
    seed=(e,L,0,0)
    U=70*(2**e+1)
    require(U==H[0]*2**e-H[0]-17*L, 'shifted seed')
    n=2*r+2
    require(v3(U)==n, 'LTE')
    s=seed
    records=[]
    pure_back={0:(3,2),3:(2,2),2:(1,1),1:(0,1)}
    for j in range(n):
        p,a=pure_back[s[2]]
        opts=[(t,aa,bb) for t,aa,bb in edges(s,True,True)
              if (t[2],t[3],aa,bb)==(p,p,a,a)]
        require(len(opts)==1, ('pure backward continuation',r,j))
        t,aa,bb=opts[0]
        UU=H[t[2]]*2**e-H[t[3]]-17*t[1]
        require(3*UU==2**aa*U,'zero-kick law')
        records.append((a,a))
        U=UU
        s=t
    # A finite ordinary lift is constructed from the oldest pair. The left
    # cylinder's free translates make both values positive.
    w=tuple(z[0] for z in records[::-1])
    # Include the actual crossing row as well as the whole ordinary past.
    X=cylinder(w+(2,))
    mod=2**(sum(w)+3)
    while 2**e*X+s[1]<=0:
        X+=mod
    Y=2**e*X+s[1]
    require(X%2==1 and Y%2==1, 'ordinary lift parity')
    for a in w:
        require((3*X+1)%(2**(a+1))==2**a,'left native exponent')
        require((3*Y+1)%(2**(a+1))==2**a,'right native exponent')
        X,Y=(3*X+1)//2**a,(3*Y+1)//2**a
    require(Y==2**e*X+L,'lift reaches seed')
    require((3*X+1)%8==4 and (3*Y+1)%8==4,'actual crossing row')
    require(3*L+1<2**e,'crossing sign')
    g,_=component(seed,True,cap=100000)
    return dict(r=r,m=m,e=e,pure_past_rows=n,ordinary_lift=True,**g)


def rho(w):
    R=A=0
    for a in w:
        R=3*R+2**A
        A+=a
    return R


def cycle(labels):
    w=sum(((1,)*s+(2,2) for s in labels),())
    D=2**sum(w)-3**len(w)
    require(D>0,'positive rational source')
    X=F(rho(w),D)
    xs=[]
    for a in w:
        xs.append(X)
        X=(3*X+1)/2**a
    require(X==xs[0],'source closes')
    return w,xs


def closure():
    w,xs=cycle((0,1,1,2,1,1))
    k=len(w)//2
    a=sum(w)//2
    rows=[]
    for i in range(len(w)):
        ww=w[i:]+w[:i]
        al,be=ww[:k],ww[k:]
        d=a-sum(al)
        X,Y=xs[i],xs[(i+k)%len(w)]
        f=F(2)**d
        R1,R2=rho(al),rho(be)
        U,V=2**a,3**k
        S=f*X+Y
        M=f*X-Y
        require(S==(f*R1+R2)/(U-V),'shifted delta equation')
        require(M==(R2-f*R1)/(U+V),'shifted sigma equation')
        Sf=F(2)**(-d)*Y+X
        Mf=F(2)**(-d)*Y-X
        require(Sf==S/f and Mf==-M/f,'scaled half-turn law')
        require(sum(be)-sum(al)==2*d,'clock swap')
        rows.append(dict(i=i,d=d,S=str(S),S_half=str(Sf),unchanged=(S==Sf)))
    scaled=[]
    for i in range(len(w)):
        ww=w[i:]+w[:i]
        al,be=ww[:k],ww[k:]
        if sum(al)!=a:
            continue
        x,y=7493*xs[i],7493*xs[(i+k)%len(w)]
        require(x.denominator==y.denominator==1,'scaled ordinary control')
        delta=2**a-3**k
        pa=F(7493*rho(al),delta)
        pb=F(7493*rho(be),delta)
        gap=abs(int(x-y))
        den=delta//gcd(delta,gap)
        require(pa.denominator==pb.denominator==den,'half-cycle denominator')
        scaled.append(dict(cut=i,source=[str(x),str(y)],forcing=7493,
                           half_fixed=[str(pa),str(pb)],denominator=den))
    return dict(corrected_half_turns=rows,scaled_forcing_control=scaled)


def main():
    data=dict(long_past=[long_past(r) for r in range(1,5)],closure=closure())
    (OUT/'past_closure_repair.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__=='__main__':
    main()
