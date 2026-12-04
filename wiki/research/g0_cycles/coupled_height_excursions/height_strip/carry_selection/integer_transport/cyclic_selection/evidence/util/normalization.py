"""Terminating positive cyclic carry normalization, and its 3-avoiding repair.

The output is an integer periodic positive lattice point.  It is a target
only when ALL power, height, valuation and positive-exponent tests succeed.
No terminal digit is silently rounded to a power of two.
"""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
from cycle_cells import need
from affine_roots import sources, profile, rho

from paths import OUT, ROOT, EV, ASSETS, half_sources


def forcing(R,alpha,f):
    values=[F(2**e*R[(i+1)%len(R)]-3*R[i],f) for i,e in enumerate(alpha)]
    need(all(x.denominator==1 for x in values),'whole forcing coefficients are integral')
    return list(map(int,values))


def normalize(seed,alpha,f,avoid3=False,reverse=False):
    R=list(seed);n=len(R);G=forcing(R,alpha,f)
    need(min(R)>0 and min(G)>0,'positive closed seed')
    if avoid3:
        need(f%3!=0 and all(x%3 for x in R),'admitted nonzero ternary phases')
    total=sum(R);moves=0;units=0;trace=[]
    order=list(range(n))
    if reverse:order.reverse()
    while True:
        changed=False
        for i in order:
            j=(i+1)%n;threshold=2**alpha[i]
            z=(G[i]-1)//threshold
            if z<=0:continue
            if avoid3 and (R[j]-f*z)%3==0:z-=1
            if z<=0:continue
            old=R[j];R[j]-=f*z
            G[i]-=threshold*z;G[j]+=3*z
            need(R[j]>0 and min(G)>0,'positive phases and coefficients survive a carry')
            need(not avoid3 or all(x%3 for x in R),'ternary phase exclusion survives')
            if len(trace)<8:trace.append(dict(edge=i,old=old,new=R[j],units=z))
            moves+=1;units+=z;changed=True
            need(moves<100000,'bounded retained normalization first test')
        if not changed:break
    need(sum(R)==total-f*units,'strict integer potential')
    need(G==forcing(R,alpha,f),'same periodic conductor after all carries')
    for i,g in enumerate(G):
        need(1<=g<=(2 if avoid3 else 1)*2**alpha[i],'terminal digit bounds')
        if avoid3:need(g%3!=0,'terminal digit excludes three')
    return dict(R=R,G=G,moves=moves,units=units,trace=trace)


def classify(z,alpha,H,f):
    R=z['R'];G=z['G'];badpowers=[i for i,g in enumerate(G) if g&(g-1)]
    if badpowers:
        return dict(target=False,reason='nonpower forcing',bad=[dict(i=i,g=G[i],alpha=alpha[i]) for i in badpowers])
    q=[g.bit_length()-1 for g in G]
    if any(qi>hi for qi,hi in zip(q,H,strict=True)):
        return dict(target=False,reason='height strip',q=q)
    vals=[(x&-x).bit_length()-1 for x in R]
    exps=[alpha[i]+q[(i+1)%len(q)]-q[i] for i in range(len(q))]
    if vals!=q or min(exps)<1:
        return dict(target=False,reason='literal valuation or exponent',q=q,valuations=vals,exponents=exps)
    for i in range(len(R)):
        y=R[i]//2**q[i];yn=R[(i+1)%len(R)]//2**q[(i+1)%len(R)]
        need(y%2==1 and (3*y+f)==2**exps[i]*yn,'literal inverse phase')
    return dict(target=True,q=q,word=exps)


def main():
    out={};all_modes=Counter()
    for row in sources():
        p=profile(row['word']);t=p['t'];f=row['f'];fullU=all(u.denominator==1 for u in p['U'])
        if not fullU:
            out[row['name']]=dict(admitted=False,reason='minimum-loop coefficient or unit reference is nonintegral',
                S_den=p['S'][0].denominator,U_den=p['U'][0].denominator)
            continue
        B=[int(f*(p['S'][i]-abs(p['U'][i]))/2) for i in range(t)]
        C=[int(f*(p['S'][i]+abs(p['U'][i]))/2) for i in range(t)]
        need(all(F(f*(p['S'][i]-abs(p['U'][i]))/2).denominator==1 for i in range(t)),
             'ordinary actual minimum loop')
        runs={}
        for seedname,seed in (('minimum',B),('maximum',C)):
            for avoid3 in (False,True):
                z=normalize(seed,p['alpha'],f,avoid3)
                backwards=normalize(seed,p['alpha'],f,avoid3,True)
                need(z['R']==backwards['R'],'order-independent terminal vector')
                z.update(classify(z,p['alpha'],p['H'][:t],f))
                # Each operation retains the source-relative antiperiodic seam.
                P=[int(f*(p['S'][i]+p['U'][i])/2) for i in range(2*t)]
                eta0=(z['R'][0]-P[0])%abs(int(p['U'][0]))
                etat=(z['R'][0]-P[t])%abs(int(p['U'][t]))
                A0=(z['R'][0]-P[0]-eta0)//int(p['U'][0])
                At=(z['R'][0]-P[t]-etat)//int(p['U'][t])
                need(eta0==etat and At==-A0-f,'full U carry seam remains exact')
                z.update(A0=A0,At=At,eta0=eta0)
                key=seedname+('_avoid3' if avoid3 else '_positive')
                runs[key]=z;all_modes[(key,z.get('reason','target'))]+=1
        out[row['name']]=dict(admitted=True,f=f,t=t,a=p['a'],unit_S_den=p['S'][0].denominator,runs=runs)
        print(json.dumps(dict(name=row['name'],f=f,
              results={k:dict(reason=v.get('reason','target'),moves=v['moves'],bad=v.get('bad',[])[:3]) for k,v in runs.items()})),flush=True)
    # Ordinary positive periodic seed with integral forcing and the right D
    # seam, but no full closed source.  This isolates why normalization alone
    # does not prove its terminal digits are powers, even at forcing one.
    alpha=[1,1,3];seed=[19,31,49]
    need(forcing(seed,alpha,1)==[5,5,5],'unit lattice seed')
    local={}
    for avoid3 in (False,True):
        z=normalize(seed,alpha,1,avoid3)
        z.update(classify(z,alpha,[20,20,20],1))
        need(not z['target'],'closed integer forcing lattice is insufficient')
        local[str(avoid3)]=z
    # Literal unit fixed-point clock: there is a successful positive control,
    # but its a=2t total is outside the nonfixed commissioned antecedent.
    good=normalize([4,8],[1,3],1,False)
    good.update(classify(good,[1,3],[3,4],1))
    need(good['target'],'ordinary unit positive control')
    damaged=normalize([4,8],[1,3],1,True)
    damaged.update(classify(damaged,[1,3],[3,4],1))
    need(not damaged['target'] and damaged['R']==[4,7] and damaged['G']==[2,11],
         'imposing the final ternary exclusion during correction destroys a literal input')
    repaired=normalize(damaged['R'],[1,3],1,False)
    repaired.update(classify(repaired,[1,3],[3,4],1))
    need(repaired['target'] and repaired['R']==[2,4],
         'dropping the intermediate ternary restriction repairs this exact failure')
    # Even the base positive normalization need not preserve a supplied
    # literal unit target. A signed correction, not further lowering, repairs
    # this case. The exponent total is 2t, so this is an operation control,
    # not an example with the commissioned nonfixed antecedent.
    clock=[1,1,1,5];height=[0,1,2,3];literal=[1,2,4,8]
    need(classify(dict(R=literal,G=literal),clock,height,1)['target'],'unit clock input is literal')
    damaged_base=normalize(literal,clock,1)
    damaged_base.update(classify(damaged_base,clock,height,1))
    need(damaged_base['R']==[1,2,4,7] and damaged_base['G']==[1,2,2,11] and not damaged_base['target'],
         'base normalization can destroy the literal phase condition')
    # In the lower box R0 is forced to 1; literal determinism then forces
    # the unique path (1,2,4,8), which leaves that box.
    forced=[1]
    for e in clock:
        q=(forced[-1]&-forced[-1]).bit_length()-1
        need((3*forced[-1]+2**q)%2**e==0,'forced unit inverse phase')
        forced.append((3*forced[-1]+2**q)//2**e)
    need(forced==[1,2,4,8,1],'no literal repair by further coordinate lowering')
    (OUT/'normalization.json').write_text(json.dumps(dict(sources=out,unit_seed=local,
                 unit_positive_control=good,unit_avoid3_failure=damaged,unit_avoid3_repair=repaired,
                 unit_base_failure=damaged_base,unit_base_signed_repair=dict(R=literal,G=literal,forced_path=forced),
                 summary=[dict(mode=k[0],reason=k[1],count=v) for k,v in all_modes.items()]),indent=2)+'\n')


if __name__=='__main__':main()
