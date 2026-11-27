"""H2-priced integer digit roots and their complete carry lattice.

Contracting prefix differences are exactly (0,2^s). The current integer's
binary digits, grouped between those actual times, give a genuine source root.
The adjacent power-of-two carry relations span the complete representation
kernel in this dictionary. Only the listed finite positive histories are used.
"""
from pathlib import Path
from evidence_paths import output_path
from fractions import Fraction
from math import gcd
import json
import linear_exits as al
import adaptive_kernels as ad
ker,ar=al.ker,al.ar


def construct(z,H,T):
    y=H[T][0]; e=ar.v2(y); h=y.bit_length()
    times=[v for v in range(h) if H[T+v][0]%2]
    al.need(times and times[0]==e,'first contracting digit position')
    gaps=[b-a for a,b in zip(times,times[1:]+[h])]
    digits=[(y>>v)%2**g for v,g in zip(times,gaps)]
    al.need(sum(d*2**v for d,v in zip(digits,times))==y,'finite ordinary integer digit expansion')
    D=[]
    for v in times:
        w=[0]*(h+1);w[v]=-1;w[v+1]=1;D.append(w)
    root=[int(t==0)-sum(d*w[t] for d,w in zip(digits,D)) for t in range(h+1)]
    carries=[tuple(2**g*u-v for u,v in zip(D[i],D[i+1])) for i,g in enumerate(gaps[:-1])]
    K=[tuple(root)]+carries
    P0=[tuple(r[1:3]) for r in H[T:T+h+1]]
    a=H[T][1]
    al.need(ker.mix(root,P0)==(a,-z*a),'complete original-source root')
    al.need(all(ker.mix(w,P0)==(0,0) for w in carries),'formal zero carry directions')
    al.need(sum(w*2**t for t,w in enumerate(root))==1-y,
            'exact price-span invariant of the integer digit root')
    al.need(all(sum(w*2**t for t,w in enumerate(v))==0 for v in carries),
            'carry moves preserve the price-span invariant')
    G=(2*h+3*e+5)//5
    al.need(all(5*g<=2*h+3*e+5 for g in gaps),'pd gap bound for every actual/truncated digit block')
    bound=1+2*h*(2**G-1)
    al.need(sum(map(abs,root))<=bound,'H2-specific original coefficient price')
    al.need(all(sum(map(abs,w))<=2*(2**G+1) for w in carries),'H2 carry generator price')
    return dict(y=y,e=e,h=h,G=G,times=times,gaps=gaps,digits=digits,
                root=root,K=K,price_bound=bound)


def test(z,H,T,do_opt=True):
    data=construct(z,H,T)
    h=data['h'];K=data['K'];root=data['root'];e=data['e'];y=data['y']
    rows=lambda j:[tuple(r[1:3]) for r in H[T+j:T+h+j+1]]
    a0=H[T][1]
    aa=[r[1] for r in H[T:T+h+1]]
    RR=rows(1);ee=[ker.val(F,z) for F in RR]
    F=ker.mix(root,RR);ev=ker.val(F,z)
    if e>0:
        al.need(ev!=0 and ar.v2(ev)==T+e,'forced first failure for every shallow expanding anchor')
        al.need(all(ker.val(ker.mix(w,RR),z)%2**(T+e+1)==0 for w in K[1:]),
                'every carry changes only higher evaluation bits')
    al.need(F[0]%2==1,'odd complete content at the actual first failure')
    q=ar.Qfrac(F,z)
    a1=a0
    al.need(F[0]%a1==0,'leading coordinate keeps the common original prefix multiplier')
    result={k:v for k,v in data.items() if k!='K'}
    result.update(z=z,T=T,root_price=sum(map(abs,root)),root_row=F,root_content=gcd(*F),
                  root_Q=q,root_precision=ar.v2(ev//gcd(*F)),
                  v3_odd_evaluation=0)
    kk=abs(ev//2**(T+e)) if e>0 else abs(ev//2**ar.v2(ev))
    while kk and kk%3==0:
        result['v3_odd_evaluation']+=1;kk//=3
    if not do_opt:
        return result
    rho=[1]*(h+1)
    # Full carry family, including every generator. Enumerations that hit the
    # cap remain explicitly incomplete rather than becoming negative results.
    result['minimum']=ad.search(K,rho,aa,ee,RR,z,cap=15000)
    result['quality']=ad.search(K,rho,aa,ee,RR,z,budget=result['root_price'],cap=15000)
    for rec in (result['minimum'],result['quality']):
        if 'weights' not in rec:
            continue
        w=rec['weights'];F=ker.mix(w,RR);ev=ker.val(F,z)
        al.need(sum(c*2**t for t,c in enumerate(w))==sum(w)*(1-y),
                'all adaptive carries preserve the priced dyadic moment')
        support=max(t for t,c in enumerate(w) if c)
        al.need(2**support*sum(map(abs,w))>=abs(sum(w))*(y-1),
                'coefficient savings cannot erase their full prefix span')
        al.need(ker.val(ker.mix(w,rows(0)),z)==0,'initial root preserved after carry optimization')
        if e>0:
            al.need(ar.v2(ev)==T+e,'no free dyadic precision from these carries')
        if F[0]:
            v3=0;k=abs(ev//2**ar.v2(ev))
            while k and k%3==0:
                v3+=1;k//=3
            cap=Fraction(2**(T+e)*3**v3,a0)
            al.need(ar.Qfrac(F,z)<=cap,'complete odd-content bound by the ternary part of the odd evaluation')
            rec['ternary_content_upper_bound']=cap
            rec['v3_odd_evaluation']=v3
    return result


def main():
    out=[]; count=0
    for z in (28,704,77032,63728128):
        H=ker.generalized_history(z,2500,3,1,False)
        seen=set();end=len(H)
        for t,(y,*_) in enumerate(H):
            if y in seen:
                end=t;break
            seen.add(y)
        al.need(any(y==2 for y,*_ in H),'certified main-map cycle tail')
        suf=-10**12;pds=[]
        for t in range(len(H)-1,-1,-1):
            d=ar.v2(H[t][0]); score=3*d-2*t;suf=max(suf,score)
            if score==suf and 1<=d<=3 and t<end-3:
                pds.append(t)
        pds.sort()
        for T in pds:
            construct(z,H,T);count+=1
        if not pds:
            continue
        selected=sorted(set(pds[min(len(pds)-1,i*len(pds)//5)] for i in range(5)))
        for T in selected:
            out.append(test(z,H,T))
    result=dict(global_pd_digit_constructions=count,cases=out)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print('global_pd_digit_constructions',count)
    for r in out:
        print(json.dumps({k:r[k] for k in ('z','T','y','e','h','G','price_bound','root_price','root_Q','root_precision')} |
                         {k:{a:r[k].get(a) for a in ('verdict','rank','nodes','price','Q','v3_odd_evaluation')}
                          for k in ('minimum','quality')},default=str))


if __name__=='__main__':
    main()
