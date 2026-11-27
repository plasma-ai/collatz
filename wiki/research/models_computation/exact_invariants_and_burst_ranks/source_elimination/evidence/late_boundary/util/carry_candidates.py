"""Optional candidate generator; a no-hit beam result is inconclusive."""
from fractions import Fraction
import time,math
from .boundary import need,fixed_case,N0,P,D,C0
from .first_departure import roots

def valuation(v):
    if not v:return 1000000
    r=0
    while v%3==0:r+=1;v//=3
    return r

def replay(N,root,word):
    f,delta,z=root['f'],root['delta'],root['z']
    p=word.count('O');q=len(word)-p
    modulus=3**(p+1);v=(pow(2,N+delta,modulus)*pow(3,f,modulus)-z)%modulus
    u,b,d=1,0,1;partial_O=False
    for k,letter in enumerate(word):
        if letter=='O':
            need(v%3==0,'entire native odd divisor');v=2*v//3;modulus//=3;v%=modulus
            u*=2;b*=2;d*=3
        else:
            if v%3==0:partial_O=True
            v=(2*v-1)%modulus;u*=2;b=2*b+d
    h=max(0,-delta);c=2**(delta+h)*3**f
    L=d*2**(36+h)-D*u*c;K=d*(D-C0)+D*(z*u+b)
    need(N-h>abs(K).bit_length(),'exact source-price sign')
    need(N+delta>(u*z+b).bit_length(),'positive actual endpoint')
    need(word.endswith('O') and v%3!=0,'canonical even ternary unit')
    need(L>0 or (L==0 and K>0),'strict unchanged-original price')
    return dict(word=word,O=p,E=q,u=u,b=b,denominator=d,L=L,K=K,
                source_clock=N+36,donor_clock=root['prefix_length']+len(word),
                total_inverse_odds=root['prefix_odds']+p,root=root,partial_O=partial_O)

def search(j,root,omax,width,blockcap,seconds):
    N=N0+P*j;f,delta,z=root['f'],root['delta'],root['z']
    h=max(0,-delta);c=2**(delta+h)*3**f
    qmax=omax*blockcap
    Cbound=3**omax*abs(D-C0)+D*(z*2**(omax+qmax)+(2**(omax+qmax)-1)*3**omax)
    need(N-h>Cbound.bit_length(),'all candidate signs dominated')
    p3=[3**r for r in range(omax+2)]
    v=(pow(2,N+delta,p3[-1])*pow(3,f,p3[-1])-z)%p3[-1]
    states=[(v,0,0,'')];start=time.monotonic();created=0;levels=[];best=None
    # Each state follows exactly p O letters, retaining coefficient b and all E choices.
    for p in range(omax):
        if time.monotonic()-start>seconds:break
        mod=p3[omax+1-p];newmod=mod//3;out=[];den=p3[p]
        for v,q,b,w in states:
            if v%3==1:continue
            first=0 if v%3==0 else 1
            vv,bb=v,b
            for t in range(blockcap+1):
                if t>=first and (t-first)%2==0:
                    need(vv%3==0,'macro O is native')
                    vn=(2*vv//3)%newmod;qn=q+t;bn=2*bb;wn=w+'E'*t+'O'
                    created+=1;u=2**(p+1+qn);d=p3[p+1]
                    L=d*2**(36+h)-D*u*c
                    K=d*(D-C0)+D*(z*u+bn)
                    if vn%3 and (L>0 or (L==0 and K>0)):
                        cert=replay(N,root,wn)
                        return dict(j=j,root=root,hit=cert,created=created,levels=levels,seconds=time.monotonic()-start,
                                    exhaustive=False,scope='positive candidate with exact replay; search is a heuristic')
                    if vn%3!=1:
                        v3=min(valuation(vn),omax-p-1)
                        score=qn-math.log2(1.5)*v3
                        out.append((score,qn,vn,bn,wn))
                    if best is None or u*best['d']<best['u']*d:best=dict(u=u,d=d,p=p+1,q=qn,word=wn)
                vv=(2*vv-1)%mod;bb=2*bb+den
        out.sort(key=lambda t:(t[0],t[1],len(t[4])))
        dropped=max(0,len(out)-width)
        states=[(v,q,b,w) for _,q,v,b,w in out[:width]]
        levels.append(dict(p=p+1,candidates=len(out),kept=len(states),dropped=dropped,
                           minimum_E=min((r[1] for r in states),default=None)))
        if not states:break
    return dict(j=j,root=root,hit=None,created=created,levels=levels,best=best,seconds=time.monotonic()-start,
                exhaustive=False,scope='no candidate found by this bounded heuristic; NO exclusion follows')
