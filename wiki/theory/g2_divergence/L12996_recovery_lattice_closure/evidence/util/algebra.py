"""Exact off-fixture checks of both recovery orientations and contraction."""
from fractions import Fraction as F
from math import gcd, lcm


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def core(n):
    need(n != 0, 'nonzero core')
    n=abs(n)
    for p in (2,3):
        while n%p==0:
            n//=p
    return n


triples=[]
for i in range(1,7):
    for j in range(1,5):
        for a in (1,5,7):
            for b in (1,5,7):
                x,y=a*2**i,b*3**j
                if gcd(x,y)!=1:
                    continue
                M,N=max(x,y),min(x,y)
                triples.append(dict(M=M,N=N,D=M-N,p=2 if x>y else 3,
                                    two=2**i,three=3**j,u=a if x>y else b,
                                    v=b if x>y else a,Q=3**j if x>y else 2**i))
orientations=set()
contractions=0
for old in triples:
    for new in triples:
        M,N,D=old['M'],old['N'],old['D']
        m,d=new['M'],new['D']
        g=gcd(d,D)
        d1,D1=d//g,D//g
        L=gcd(old['two'],new['two'])*gcd(old['three'],new['three'])
        w=F(D1*m,d1*M)
        same=old['p']==new['p']
        numerator=D1*m-d1*M if same else D1*m+d1*N
        need(numerator%L==0,'common native divisibility')
        k=numerator//L
        need(w==(1+F(k*L,d1*M) if same else F(k*L,d1*M)-F(N,M)),
             'normalized recovery lattice')
        orientations.add(same)
        if w!=1:
            loss=old['two']*old['three']//L
            need(L<=(w+1)*d1*M,'different bounded recovery')
            need(loss*d1>=F(old['Q'],old['u'])/(w+1),'native loss or collateral')

        r1,r2=F(M,D),F(m,d)
        ell=lcm(D,d)
        E=(r1-r2)*ell
        need(E.denominator==1,'integral common-denominator difference')
        if not 0<abs(E)<ell:
            continue
        contractions+=1
        V=next(p for p in (11,13,17,19,23,29) if ell%p)
        q=F(9*ell,8*V)
        residual=q*abs(E)/ell
        predicted=core(E.numerator)//gcd(V,core(E.numerator))
        need(core(residual.numerator)==predicted<ell,'strict numerator-core decrease')
        need(residual/(F(9,8*V))==abs(E),'fixed rational lattice')
        if not same:
            first,second=(old,new) if old['p']==2 else (new,old)
            rr1,rr2=F(first['M'],first['D']),F(second['M'],second['D'])
            dd,ee=first['D'],second['D']
            gg=gcd(dd,ee)
            ll=lcm(dd,ee)
            EE=((rr1-rr2)*ll).numerator
            need((EE+ll)%gcd(first['two'],second['two'])==0,'binary contraction congruence')
            need((EE-ll)%gcd(first['three'],second['three'])==0,'ternary contraction congruence')
            beta1=(rr1-1)/(first['u']*first['v'])
            beta2=(rr2-1)/(second['u']*second['v'])
            need(beta1<F(2*ee,gg) or beta2<F(2*dd,gg),'contraction cost restriction')
need(orientations=={False,True} and contractions>0,'nonvacuous off-fixture checks')
z=F(35,11)
need(z*F(16,7)==F(80,11) and z*F(9,5)==F(63,11),'resolved contraction endpoints')
need(z*(F(16,7)-F(9,5))==F(17,11),'resolved contraction residual')
print('Both orientations, strict contractions, core decrease and fixed-lattice identities checked.')
