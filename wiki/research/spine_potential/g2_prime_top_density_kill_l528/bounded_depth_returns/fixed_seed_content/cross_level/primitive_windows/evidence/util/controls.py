"""Exact interface controls, gain identities and independent finite checks.

The ruler tape is a formal H2 control with positive multiplier drift, never
an asserted positive-integer orbit. The deep-pd family has varying sources.
"""
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
from evidence_paths import output_path
import json
import linear_exits as al
import adaptive_kernels as ad
ar, ker = al.ar, al.ker


def v2(n):
    return (n & -n).bit_length()-1


def digit_sum(n,base):
    out=0
    while n:
        n,r=divmod(n,base); out+=r
    return out


def ruler():
    al.need(3**14>2**22,'strict positive formal drift')
    total=0
    records=[]
    ks=[]
    for i in range(1,100001):
        k=1+v2(i)//3
        ks.append(k); total+=k
        al.need(7*total==8*i-digit_sum(i,8),'exact ruler contraction count')
        if i in (8,64,512,4096,32768,100000):
            records.append(dict(blocks=i,zero_steps=total,total_steps=total+2*i))
    for G in range(3,8):
        period=8**(G-2)
        for i,k in enumerate(ks,1):
            al.need((k+2>G)==(i%period==0),'every bounded-gap bank meets periodic barrier')
    return dict(exact_count_checks=100000,records=records,
                drift_integer_witness=[3**14,2**22],max_EEC_run=7,
                scope='formal bounded-depth-two tape; no ordinary integer realization asserted')


def deep_pd():
    al.need(3**63<2**100,'global future score domination')
    records=[]
    for L in (1,2,4,8,16,32):
        M=21*L; z=2**M
        H=ker.generalized_history(z,M+2,3,1,False)
        al.need(H[M][0]==3**M,'one shared exit')
        for t in range(L+1):
            al.need(H[t][1:3]==(3**t,0),'rank-one original prefix bank')
            al.need(v2(H[t][0])==M-t,'descending depths')
            al.need((3**(3*M)) <= 2**(5*M-5*t),'all later scores bounded below this score')
        records.append(dict(L=L,M=M,pd_count=L+1,distinct_exits=1))
    return records


def convergent_pd_collapse():
    records=[]
    for M in range(1,8):
        K=3**(M-1)
        al.need((2**K+1)%3**M==0,'compact positive integer completion')
        z=2**M*((2**K+1)//3**M)
        H=ker.generalized_history(z,M+K+6,3,1,False)
        al.need(H[M][0]==2**K+1 and H[M+K][0]==2,'specified expanding and contracting runs')
        depths=[v2(y) for y,*_ in H]
        for t in range(M):
            al.need(all(3*depths[s]-2*s<=3*depths[t]-2*t for s in range(t,len(H))),
                    'global pd through certified cycle')
            al.need(H[t][1:3]==(3**t,0),'one prefix direction')
        records.append(dict(M=M,K=K,z=z,pd_times=list(range(M)),one_exit=M))
    return records


def linear_image_indices():
    count=0; rank_tests=0
    for z,p in ((28,3),(704,3),(77032,3),(63728128,3),(22,5)):
        H=ker.generalized_history(z,800,p,1,False)
        E=[e for e in ker.generalized_exits(z,H) if e['u']+2<len(H)][:60]
        for k0 in range(len(E)-2):
            bank=E[k0:k0+3]
            ks=[e['u']-e['T'] for e in bank]
            k=min(ks)
            if ks.count(k)!=1:
                continue
            i=ks.index(k); j,l=[j for j in range(3) if j!=i]
            ns=[e['a']*z+e['b'] for e in bank]
            K,delta,_=ker.kernel_Z([ns])
            FF=[ker.mix(w,al.rows(bank,H,k)) for w in K]
            actual=abs(FF[0][0]*FF[1][1]-FF[0][1]*FF[1][0])
            W=bank[j]['a']*ns[l]-bank[l]['a']*ns[j]
            ex=bank[i]
            expected=abs(ex['y']*2**ex['u']*((p-1)*ex['q']+p-2)*W)//delta
            al.need(actual==expected and actual>0,'complete linear three-exit image index')
            expected_v=bank[1 if i<2 else 2]['u']
            al.need(v2(actual)==expected_v,'second dyadic Smith valuation')
            gg=0
            for f in FF:
                gg=gcd(gg,gcd(*f))
            al.need(gg%2==1,'first Smith invariant odd')
            count+=1
        for k in (1,2,3):
            bank=[e for e in E if e['u']-e['T']==k]
            def fg(e):
                n=e['a']*z+e['b']
                return (Fraction(e['a']*(1-(p-1)*e['y']),n),
                        Fraction(e['y']*((p-1)*e['q']+p-2),e['q']))
            if len(bank)<3:
                continue
            f0,g0=fg(bank[0])
            index=next((i for i in range(1,len(bank)) if fg(bank[i])[1]!=g0),None)
            if index is None:
                continue
            f1,g1=fg(bank[index]); lam=(f1-f0)/(g1-g0); nu=f0-lam*g0
            threshold=max([-al.df.vq(x) for x in (lam,nu) if x])
            for e in bank[index+1:]:
                f,g=fg(e)
                al.need(al.df.vq(f)==-e['u'] and al.df.vq(g)==0,'linear tied dyadic directions')
                if e['u']>threshold:
                    al.need(f!=lam*g+nu,'dyadic separation forces rank two')
                    rank_tests+=1
                    break
    return dict(unique_minimum_indices=count,tied_rank_thresholds=rank_tests)


def independent_lattice_check():
    C=[[2,3,5,7]]; rho=[1,2,3,4]; aa=[1,3,1,5]
    ee=[4,8,6,12]; RR=[(a,e-3*a) for a,e in zip(aa,ee)]
    K=ad.saturated(C,4)
    results=[]
    for B in (8,15):
        candidates=[]
        for w in product(*(range(-(B//r),B//r+1) for r in rho)):
            if sum(abs(x)*r for x,r in zip(w,rho))>B or ad.dot(w,C[0]):
                continue
            if ad.dot(w,aa)%2==0 or ad.dot(w,ee)==0:
                continue
            F=ker.mix(w,RR)
            candidates.append((sum(abs(x)*r for x,r in zip(w,rho)),-ar.Qfrac(F,3),w,F))
        if not candidates:
            continue
        brute_price=min(candidates)
        brute_Q=min(candidates,key=lambda x:(x[1],x[0]))
        exact=ad.search(K,rho,aa,ee,RR,3,budget=B)
        exact_price=ad.search(K,rho,aa,ee,RR,3)
        al.need(exact['verdict']=='complete' and exact_price['verdict']=='complete','finite enumeration completed')
        al.need((exact['Q'],exact['price'])==(-brute_Q[1],brute_Q[0]),'independent original-coordinate quality census')
        al.need(exact_price['price']==brute_price[0],'independent original-coordinate minimum')
        results.append(dict(budget=B,original_vectors=len(candidates),price=exact_price['price'],Q=exact['Q']))
    return results


def price_separation_cycle():
    records=[]
    for m in (1,2,4,8,16,32):
        H=ker.generalized_history(2,4*m+6,3,1,False)
        byT={e['T']:e for e in ker.generalized_exits(2,H)}
        bank=[byT[2*m+1],byT[4*m+1]]
        F=al.rows(bank,H,1)
        aa=[e['a'] for e in bank]
        es=[ker.val(f,2) for f in F]
        al.need(es[1]==4**m*es[0],'exact evaluation ratio')
        zero=(4**m,-1)
        al.need(ker.val(ker.mix(zero,F),2)==0 and ad.dot(zero,aa)%2,'genuine primitive zero vector')
        Q=Fraction(2*4**(m+1),2*4**(m+1)-3**(m+1))
        al.need(ar.Qfrac(F[0],2)==Q and ar.Qfrac(F[1],2)<Q,'cheapest nonzero quality')
        records.append(dict(m=m,nonzero_minimum_price=7,zero_minimum_price=7*(4**m+1),Q=Q))
    return records


def single_pd_and_accounting():
    count=0; identities=0; prefix_calibrations=0
    for z in (28,704,77032,63728128):
        H=ker.generalized_history(z,2500,3,1,False)
        al.need(any(y==2 for y,*_ in H),'eventual cycle certified for finite test source')
        E=ker.generalized_exits(z,H)
        byT={e['T']:e for e in E}
        depths=[v2(y) for y,*_ in H]
        suffix=-10**12
        pds=[]
        for t in range(len(H)-1,-1,-1):
            score=3*depths[t]-2*t
            suffix=max(suffix,score)
            if score==suffix and t+40<len(H) and 1<=depths[t]<=4:
                pds.append(t)
        for t in pds:
            e=depths[t]; T=t+e
            if T not in byT or T+2>=len(H):
                continue
            ex=byT[T]; k=ex['u']-T; q=ex['q']
            h=v2(q+1)
            al.need(3*h<=5*e+2*k,'actual original-pd depth inequality')
            F=al.rows([ex],H,1)[0]
            Q=ar.Qfrac(F,z)
            if k>=2:
                al.need(gcd(*F)==1 and Q<=Fraction(1,q),'single-root nonprefix upper bound')
            else:
                al.need(F==tuple((1-2*ex['y'])*x for x in H[T+1][1:3]),'ordinary prefix reconstruction')
                al.need(Q<=Fraction(z*2**((5*e+2)//3),q+1),'pd-specific single-root upper bound')
                prefix_calibrations+=1
            count+=1
    data=json.loads(output_path('linear_exits.json').read_text())
    for rec in data['minima']:
        if rec.get('verdict')!='complete_price_minimum':
            continue
        z=rec['z']; p=rec['p']; j=rec['J']
        H=ker.generalized_history(z,800,p,1,False)
        byT={e['T']:e for e in ker.generalized_exits(z,H)}
        bank=[byT[t] for t in rec['times']]; w=rec['weights']
        F=ker.mix(w,al.rows(bank,H,j)); ev=ker.val(F,z); g=gcd(*F)
        Tmin,Tmax=min(rec['times']),max(rec['times']); L=Tmax+j+1
        y,a,E,_=H[L]; rawheight=sum(map(abs,F))
        B=sum((2*ex['y']+1)*abs(ww) for ww,ex in zip(w,bank))
        extra=ar.v2(ev//g)-(Tmin+j+1)
        Gamma=Fraction(B*(a+E),rawheight)
        pref=Fraction(a*z+E,a+E)
        al.need(g%2 and extra>=0 and Gamma>=1,'linear identity domains')
        rhs=pref*Fraction(2)**(extra-(Tmax-Tmin))*g*Gamma/(B*y)
        al.need(rhs==ar.Qfrac(F,z),'complete linear-bank quality identity')
        identities+=1
    return dict(global_pd_checks=count,ordinary_prefix_calibrations=prefix_calibrations,
                full_content_gain_identities=identities)


if __name__=='__main__':
    result=dict(ruler=ruler(),deep_pd=deep_pd(),convergent_pd_collapse=convergent_pd_collapse(),
                linear_image_indices=linear_image_indices(),
                lattice_check=independent_lattice_check(),cycle=price_separation_cycle(),
                single_pd=single_pd_and_accounting())
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps(result,indent=2,default=str))
