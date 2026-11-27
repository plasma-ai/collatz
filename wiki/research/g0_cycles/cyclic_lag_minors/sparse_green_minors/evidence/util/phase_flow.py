"""Couple every phase's mixed-context residue on one actual closed source."""
from fractions import Fraction as F
from pathlib import Path
import json

from common import cycle_of,rotate_to_min,L2171,req
from common import fixtures
from basis import ctx

HERE=Path(__file__).resolve().parent


def phase_flow(word,f,p,mu=3,c=1):
    word,m=rotate_to_min(list(word),mu,c)
    d,s,x=cycle_of(word,mu,c)
    k=len(word)
    r,delta=[],[]
    for i in range(k):
        future=[word[(i+j)%k]for j in range(f)]
        past=[word[(i-p+j)%k]for j in range(p)]
        a,b=ctx(past,future,mu,c);r.append(a);delta.append(b)
    flow=[(x[i]-r[i])/delta[i]for i in range(k)]
    h=[]
    for i in range(k):
        j=(i+1)%k;e=word[(i+f)%k]
        num=mu*r[i]+c-2**word[i]*r[j]
        req(num%delta[i]==0,'integer phase carry from overlap of both contexts')
        z=num//delta[i];h.append(z)
        req(2**word[i]*delta[j]==2**e*delta[i],'full moving-modulus cost')
        req(2**e*flow[j]==mu*flow[i]+z,'exact quotient row including closing seam')
        if c==1:
            req(-2**e<z<mu+F(c,delta[i]),'native carry range')
    bs=sh=0
    shift=f%k
    for i,e in enumerate(word[shift:]+word[:shift]):
        sh=mu*sh+2**bs*h[i];bs+=e
    req(d*flow[0]==sh,'weighted full-cycle quotient closure')
    if m.denominator==1 and m>0:
        req(all(t.denominator==1 and t>=0 for t in flow),'ordinary nonnegative quotient source')
    return dict(word=word,m=m,mu=mu,c=c,f=f,p=p,D=d,
                residues=r,moduli=delta,quotients=flow,carries=h,weighted_sum=sh,
                negative_carries=sum(z<0 for z in h),positive_carries=sum(z>0 for z in h),
                zero_carries=sum(z==0 for z in h),root_quotient=flow[0],
                nonzero_quotients=sum(z!=0 for z in flow),
                negative_quotients=sum(z<0 for z in flow))


def flow_tests():
    out={}
    for name,w,mu,c in fixtures():
        z=phase_flow(w,7,7,mu,c);out[name]=z
        print(name,{k:z[k]for k in ('negative_carries','positive_carries','zero_carries',
                                    'negative_quotients','nonzero_quotients')},flush=True)
    control=phase_flow([1,2],0,1,3,-1)
    req(control['quotients']==[0,1] and control['carries']==[2,-3],
        'native nonnegative quotient excursion from zero')
    out['zero_quotient_excursion_3x-1']=control
    control=phase_flow([1,1,2,4,3],1,1,3,19)
    req(control['quotients']==[0,1,1,0,0] and control['carries']==[2,1,-3,0,0],
        'positive offset closed quotient excursion')
    out['zero_quotient_excursion_3x+19']=control
    w,m=rotate_to_min(list(L2171));q=m.denominator;n=int(q*m)
    p=0
    while 2*3**p<=n:p+=1
    control=phase_flow(w,0,p,3,q)
    req(p==306 and control['root_quotient']==0 and
        sum(t>0 for t in control['quotients'])==304,
        'literal 306-state clearing has a positive quotient excursion')
    req(n>q and all(1-2**w[i]<=h<=2 for i,h in enumerate(control['carries'])),
        'positive forcing, minimum above forcing, same unit carry range')
    out['cleared306_full_past_excursion']=control
    print('cleared306 full-past excursion',dict(p=p,forcing=q,minimum=n,
          positive_quotients=304,carry_min=min(control['carries']),
          carry_max=max(control['carries']),weighted_sum=control['weighted_sum']))
    print('two exact ordinary excursion controls',
          {k:{j:out[k][j]for j in ('m','residues','moduli','quotients','carries','weighted_sum')}
           for k in ('zero_quotient_excursion_3x-1','zero_quotient_excursion_3x+19')})
    return out
