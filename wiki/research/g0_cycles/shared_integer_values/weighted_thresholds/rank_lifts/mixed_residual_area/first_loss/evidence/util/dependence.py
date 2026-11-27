"""Test the exact noncentral denominator bound and equal-profile branch."""

from fractions import Fraction as F
from itertools import product
import json
from .terminal import L, R, OUT, dependent, state


def branch(rec,d):
    a,order,m=rec['a'],rec['order'],rec['m']
    if any(x<L.rho(x,6*d) for x in a):
        return None
    b=[(x-L.rho(x,d))/d for x in a]
    u=[L.rho(x,2) for x in b]
    v=[L.rho(x,3) for x in b]
    b2=[(x-y)/2 for x,y in zip(b,u)]
    b3=[(x-y)/3 for x,y in zip(b,v)]
    if not dependent(b2,b3):
        return dict(kind='independent')
    if not any(b2) or not any(b3):
        L.need(rec['q']==1,'surviving zero pair requires integer source')
        return dict(kind='zero')
    i=next(i for i,x in enumerate(b3) if x)
    lam=b2[i]/b3[i]
    L.need(lam>0,'positive proportionality')
    if lam==F(3,2):
        L.need(u==v and all(x in (0,1) for x in u),'central digit equality')
        h2=R.direct_lift([x.numerator*(rec['q']//x.denominator) for x in rec['y']],rec['q'],order,4*d,rec['lower'])
        h3=R.direct_lift([x.numerator*(rec['q']//x.denominator) for x in rec['y']],rec['q'],order,6*d,rec['lower'])
        h6=R.direct_lift([x.numerator*(rec['q']//x.denominator) for x in rec['y']],rec['q'],order,12*d,rec['lower'])
        L.need(h2==h3==h6,'central branch equal physical lifts')
        return dict(kind='central',lambda_=lam,h=h2)
    beta=2*lam/(2*lam-3)
    t=[y-x for x,y in zip(u,v)]
    L.need(b==[x+beta*y for x,y in zip(u,t)],'noncentral alphabet')
    if beta>1:
        L.need(all(x in (0,1,2) for x in t),'positive signed-digit cone')
    else:
        L.need(beta<=-2 and all(x in (-1,0) for x in t),'negative signed-digit cone')
    f=R.apply_A(rec['word'],L.prefix(t,order),m)
    L.need(any(f),'nonzero incidence vector')
    L.need(all(x%rec['q']==0 for x in f),'common denominator divides every incidence')
    mass=sum(abs(x) for x in t)
    bound=max(m,1<<max(rec['word']))*mass
    L.need(rec['q']<=max(abs(x) for x in f)<=bound,'explicit small denominator bound')
    return dict(kind='noncentral',lambda_=lam,beta=beta,t=t,f=f,bound=bound)


def main():
    result=[]; counts={}; tested=0
    # Literal controls and retained large unit shadows, all admissible dyadic scales.
    data=L.main()
    for rec in data:
        rec['lower']=1 if rec['name']=='trivial' else 3
    # Complete canonical primitive bounded words, with positive unit source above one.
    words=0
    for K in range(2,9):
        for tup in product(range(1,5),repeat=K):
            word=list(tup)
            if word != min(word[j:]+word[:j] for j in range(K)):
                continue
            num,q=R.reduced(*R.cycle(word))
            if min(num)<=q or len(set(num))!=K:
                continue
            words+=1
            rec=L.source('bounded_unit',word)
            rec['lower']=3
            data.append(rec)
    for rec in data:
        for d in (1,2,4,8,16,32,64,128,256,512):
            if rec['q']%3==0:
                continue
            r=branch(rec,d)
            if r is None:
                continue
            tested+=1
            counts[r['kind']]=counts.get(r['kind'],0)+1
            if r['kind'] not in ('independent','zero'):
                result.append(dict(name=rec['name'],word=rec['word'],m=rec['m'],c=rec['c'],q=rec['q'],d=d,branch=r))
    print('coverage',words,'positive distinct bounded unit sources;',tested,'surviving states',counts,flush=True)
    for r in result:
        print(r,flush=True)
    # Fixed equal-lift residue cell. It passes the algebraic residues and order,
    # but its true unit closure violates the physical rank floors.
    word=[1,1,2,4]; h=[7,11,17,13]; num,q=R.reduced(*R.cycle(word))
    L.need(R.apply_A(word,h)==[1,1,1,73],'congruent literal unit rows')
    L.need(all((x-1)%24==0 for x in R.apply_A(word,h)),'exact 24 congruence')
    order=sorted(range(4),key=num.__getitem__)
    lifts=[R.direct_lift(num,q,order,M) for M in (8,12,24)]
    L.need(lifts==[h,h,h],'equal-lift residue example')
    L.need(R.certificate(num,q,24) is not None,'floor survival is a separate requirement')
    # Clearing by a constant congruent to one preserves all the same local unit
    # residues while making every physical rank floor pass.
    cleared=L.source('offset1225',word,3,1225)
    cleared['lower']=3
    L.need(cleared['y']==[511,1379,2681,2317],'literal offset-1225 integer cycle')
    L.need(branch(cleared,1)['kind']=='independent','positive initial area')
    L.need(branch(cleared,2)['kind']=='central','first dyadic area loss with nonzero vectors')
    L.need(all(x%24==1 for x in R.apply_A(word,cleared['y'])),'unit residues retained')
    old,new=state(cleared,1),state(cleared,2)
    L.need(old['survives12'] and new['survives12'],'all relevant floor systems survive')
    pairs=[]
    for scale in (1,2):
        b=[x//scale for x in cleared['a']]
        pair=[R.apply_A(word,L.prefix([x//p for x in b],cleared['order'])) for p in (2,3)]
        pairs.append(pair)
    L.need(pairs==[[[305,305,307,301],[204,204,204,192]],[[153,153,153,144],[102,102,102,96]]], 'displayed full residual vectors')
    v,w=pairs[0]
    gram=sum(x*x for x in v)*sum(x*x for x in w)-sum(x*y for x,y in zip(v,w))**2
    L.need(gram==22561200,'displayed strict initial Gram area')
    print('cleared counterexample',cleared['y'],'a',cleared['a'],'branch',branch(cleared,2),flush=True)
    dataout=dict(bounded_sources=words,tested=tested,counts=counts,dependent=result,
                 equal_lift_failure=dict(word=word,h=h,y=[F(x,q) for x in num],q=q),
                 congruent_offset_counterexample=dict(word=word,c=1225,y=cleared['y'],a=cleared['a'],old=old,new=new))
    (OUT/'dependence.json').write_text(json.dumps(dataout,default=str,indent=2)+'\n')

    return dataout
