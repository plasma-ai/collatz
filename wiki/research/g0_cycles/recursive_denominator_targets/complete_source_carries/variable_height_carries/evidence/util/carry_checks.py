"""Exact replay of carry identities, fixed witnesses, and native controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json

HERE=Path(__file__).resolve().parents[1]
from replay import data,orbit,require,native_control
from height_carries import height,carry,source


def adaptive_form():
    row=json.loads((HERE/'assets'/'binary_pair_word.json').read_text())
    w=tuple(map(int,row['word']))
    xs=orbit(w)
    require(w[:2]==(1,2),'literal two-row window')
    # Nearest point of the exact ordinary 12-prefix residue class.
    r=11+16*((xs[0]-11)/16+F(1,2)).__floor__()
    aa=(1-3*r)//16
    bb=-(r+1)//4
    require(16*aa==1-3*r and 4*bb==-(r+1),'integer coefficient congruences')
    value=aa*(xs[1]-xs[0])+bb*(xs[2]-xs[1])
    require(value==(xs[0]-r)/8 and 0<abs(value)<1,'adaptive subunit identity')
    require((-aa,aa-bb,bb)==(1772,591,-2363),'fixed actual coefficient charge')
    # Every ordinary realization of this literal window gives zero, even at
    # arbitrarily large height. It must not be treated as an exclusion.
    ordinary=[]
    for j in (0,1,10,2**100):
        x=11+16*j
        x1=(3*x+1)//2
        x2=(3*x1+1)//4
        a=(1-3*x)//16;b=-(x+1)//4
        require(a*(x1-x)+b*(x2-x1)==0,'ordinary zero is retained')
        ordinary.append(str(x))
    # Native minus-one control has the opposite residue, with the forcing
    # retained in the homogeneous relation.
    x,x1,x2=5,7,5
    runit=-5
    a=(1-3*runit)//16;b=-(runit+1)//4
    require(a*(x1-x)+b*(x2-x1)==(x-(-1)*runit)/8==0,'native signed control')
    return dict(word=row['word'],phase=0,residue=r,coefficients=[-aa,aa-bb,bb],
                value=str(value),ordinary_zero_examples=ordinary)


def fixed_height_witnesses():
    rows=json.loads((HERE/'output'/'height_mitm.json').read_text())
    summaries=[]
    for row in rows:
        w=tuple(map(int,row['word']))
        k,a,n,d=data(w)
        g=gcd(n,d);delta=d//g
        xs=orbit(w,c=delta)
        require(min(xs)==xs[0] and len(set(xs))==k,'original primitive minimum cut')
        for hit in row['hits']:
            hs=tuple(hit['heights']);t=tuple(hit['target'])
            kt,at,nt,dt=data(t)
            require(hs[0]==2 and max(hs)==2 and min(hs)>=0,'complete height range')
            require(t==tuple(w[i]+hs[(i+1)%k]-hs[i] for i in range(k)),'literal target exponents')
            require((kt,at,dt)==(k,a,d) and all(e>=1 for e in t),'original cell unchanged')
            weighted=0;s=0
            for i,e in enumerate(w):
                weighted+=2**hs[i]*3**(k-1-i)*2**s;s+=e
            require(weighted==4*nt,'weighted numerator identity')
            require(nt%g==0 and nt<n,'entire gcd and strict minimum-cut numerator')
            ys=orbit(t,c=delta)
            cs=[4*xs[i]-2**hs[i]*ys[i] for i in range(k)]
            require(all(c.denominator==1 and c>0 and c<4*xs[i] for i,c in enumerate(cs)),'positive integral complete carries')
            require(all(2**w[i]*cs[(i+1)%k]==3*cs[i]+delta*(4-2**hs[i]) for i in range(k)),'all intermediate divisor transport rows')
            require(all(height(int(cs[i]),2)==hs[i] for i in range(k)),'exact height decoding')
            require(gcd(nt,d)==g*gcd(int(ys[0]),delta),'full gcd charge')
            require(sum(e>1 for e in t)<=a-k and min(ys)<min(xs),'original binary rank charge')
            require(sum(t)<2*len(t),'target is not the unit-cycle repetition')
        summaries.append(dict(word=row['word'],K=k,A=a,G=g,delta=delta,
                              seeds_or_height_patterns='all legal height patterns, split at the original full gcd',
                              hits=len(row['hits']),exact_gcd=sum(h['exact_gcd'] for h in row['hits']),
                              strict_blocks=sum(h['blocks']<a-k for h in row['hits']),
                              minimum_blocks=min(h['blocks'] for h in row['hits'])))
    first=json.loads((HERE/'output'/'height_carries.json').read_text())
    seed_hits={tuple(h['target_list']) for h in first['levels'][1]['hits']}
    require(seed_hits=={tuple(h['target']) for h in rows[0]['hits']} and len(seed_hits)==2,'independent complete seed and height enumerations agree')
    minimum=first['source_minimum'];delta=first['delta']
    require((minimum+delta)//8==23159 and (minimum+delta)%8==0,'actual native initial quotient')
    require({h['seed']//32 for h in first['levels'][1]['hits']}=={5559,4743},'exact quotient seed interface')
    require(all(h['seed']%32==0 and h['initial_target']==minimum-8*(h['seed']//32) for h in first['levels'][1]['hits']),'initial one-run divisibility and target charge')
    return summaries


def compositions(n,k):
    if k==1:
        yield (n,)
        return
    for a in range(1,n-k+2):
        for tail in compositions(n-a,k-1):
            yield (a,)+tail


def dominance(w,t):
    lag=0;maximum=0
    for e,f in zip(w,t):
        lag+=e-f
        if lag<0:return None
        maximum=max(maximum,lag)
    require(lag==0,'equal-total dominance')
    return maximum


def hierarchy_scope():
    reports=[]
    for word in ('12122122','11122222','111111324'):
        w,g,delta,xs=source(word)
        k,a,n,d=data(w);excess=a-k
        admissible=[]
        for t in compositions(a,k):
            lag=dominance(w,t)
            if lag is None:continue
            require(lag<=excess,'universal height saturation')
            nt=data(t)[2]
            if nt%g or t==w:continue
            h=[excess];cur=excess
            for e,f in zip(w,t):
                cur+=f-e;h.append(cur)
            seed=2**excess*(xs[0]-nt//g)
            row=carry(w,delta,excess,seed,True)
            require(row is not None and row['final']==seed and tuple(row['target'])==t,'prefix-dominance completeness')
            admissible.append(t)
        reports.append(dict(word=''.join(map(str,w)),K=k,A=a,G=g,delta=delta,
                            saturation_level=excess,proper_dominated_admitted_targets=len(admissible)))
    require(reports[-1]['proper_dominated_admitted_targets']==0,'nonbinary obstruction survives the complete hierarchy')
    # A legal strict block descent need not lie in the minimum-cut ideal.
    w=tuple(map(int,'11122222'));t=tuple(map(int,'11211223'))
    require(sum(w)==sum(t) and len(w)==len(t),'same cell scope countercontrol')
    require(min(orbit(w))==orbit(w)[0],'actual source minimum cut')
    require(gcd(data(w)[2],data(w)[3])==1,'whole gcd admission is automatic in this example')
    require(sum(e>1 for e in t)<sum(e>1 for e in w),'strict original block descent')
    require(all(dominance(w,t[i:]+t[:i]) is None for i in range(len(t))),'all target rotations lie outside the hierarchy at the fixed source minimum')
    # Free the initial height to recover this complete strict target.
    diffs=[0]
    for e,f in zip(w,t):diffs.append(diffs[-1]+f-e)
    hs=tuple(2-max(diffs)+d for d in diffs[:-1])
    xs=orbit(w,c=data(w)[3]);ys=orbit(t,c=data(w)[3])
    seed=int(4*xs[0]-2**hs[0]*ys[0])
    row=carry(w,data(w)[3],2,seed,True)
    require(hs==(1,1,1,2,1,0,0,0) and seed==25170,'free-cut exact repair')
    require(row is not None and row['final']==seed and tuple(row['target'])==t,'free-cut target recovered')
    return dict(saturation_checks=reports,outside_ideal=dict(source=w,target=t,
                 recovered_heights=hs,seed=seed,source_native_minimum=int(min(xs)),target_native_minimum=int(min(ys))))


def primitive_rank(w,delta):
    k=len(w)
    for period in range(1,k+1):
        if k%period==0 and w==w[:period]*(k//period):
            root=w[:period]
            return sum(root)-period,sum(e>1 for e in root),min(orbit(root,c=delta))
    raise ArithmeticError('primitive root exists')


def free_height_completeness():
    w,g,delta,xs=source('111111324')
    k,a,n,d=data(w);level=a-k;q=2**level
    source_rank=primitive_rank(w,delta)
    admitted=[]
    for t in compositions(a,k):
        nt=data(t)[2]
        if nt%g:continue
        diff=[0]
        for e,f in zip(w,t):diff.append(diff[-1]+f-e)
        require(max(diff)-min(diff)<=level,'cyclic excess gives complete height bound')
        hs=tuple(level-max(diff)+v for v in diff[:-1])
        ys=orbit(t,c=delta)
        cs=[q*xs[i]-2**hs[i]*ys[i] for i in range(k)]
        require(all(c.denominator==1 for c in cs),'complete admitted source carries are integral')
        require(all(c>=0 for c in cs) and (t==w or all(c>0 for c in cs)),'free-cut positive weighted numerator transport')
        seed=int(cs[0]);row=carry(w,delta,level,seed,True)
        require(row is not None and row['final']==seed and tuple(row['target'])==t,'all same-cell targets recovered by the finite complete hierarchy')
        require(tuple(row['heights'][:-1])==hs,'canonical maximal height is preserved')
        rank=primitive_rank(t,delta)
        require(rank>=source_rank,'known nonbinary original primitive rank obstruction survives every target')
        admitted.append((t,rank))
    require(len(admitted)==504,'complete composition enumeration agrees with retained nonbinary obstruction')
    smallest=min(admitted,key=lambda z:z[1][2])
    classes={min(t[i:]+t[:i] for i in range(k)) for t,_ in admitted}
    require(len(classes)==56,'all primitive phase classes retained')
    return dict(source=w,source_rank=list(map(str,source_rank)),complete_level=level,
                admitted_presentations=len(admitted),classes=len(classes),
                globally_smallest_native_minimum=str(smallest[1][2]),
                example_target=smallest[0],example_primitive_rank=list(map(str,smallest[1])))


def repeated_presentations():
    rows=json.loads((HERE/'output'/'height_mitm.json').read_text())
    count=0
    for row in rows:
        w=tuple(map(int,row['word']))
        hit=next(h for h in row['hits'] if h['exact_gcd'])
        t=tuple(hit['target']);hs=tuple(hit['heights'])
        k,a,n,d=data(w);g=gcd(n,d);delta=d//g
        target_rank=primitive_rank(t,delta);source_rank=primitive_rank(w,delta)
        require(target_rank<source_rank,'strict rank is charged to original primitive source')
        for reps in (2,3,5):
            wr=w*reps;tr=t*reps
            _,_,nr,dr=data(wr);_,_,ntr,dtr=data(tr)
            multiplier=dr//d
            require(dr==d*multiplier and nr==n*multiplier,'source repeated numerator and determinant multiplier')
            require(gcd(nr,dr)==g*multiplier==gcd(ntr,dtr),'entire repeated gcd preserved exactly')
            require(primitive_rank(wr,delta)==source_rank and primitive_rank(tr,delta)==target_rank,'original primitive rank is unchanged by presentation')
            cr=carry(wr,delta,2,hit['seed'],True)
            require(cr is not None and cr['final']==hit['seed'] and tuple(cr['target'])==tr,'same closed carry repeats without added rank cost')
            count+=1
    return dict(original_sources=len(rows),repetitions=[2,3,5],checked_presentations=count)


def order_checks():
    count=0
    for forcing in (-1,1):
        allowed=[c for c in range(10001) if height(c,2) is not None]
        vals=[3*c+forcing*(4-2**height(c,2)) for c in allowed]
        require(all(a<=b for a,b in zip(vals,vals[1:])),'unit level-two numerator monotonicity')
        count+=len(allowed)
    require(height(15,3)==0 and height(16,3)==3,'higher-level comparison inputs')
    a=(3*15+8-1)//4;b=(3*16+8-8)//4
    require((a,b)==(13,12) and height(a,3)==0 and height(b,3)==2,'valid level-three local order reversal')
    require(2+height(a,3)-height(15,3)==2 and 2+height(b,3)-height(16,3)==1,'both target exponent rows remain positive')
    return dict(unit_level_two_inputs=count,level_three_local_reversal=[15,16,a,b])


def native_controls():
    reports=[]
    for mu,forcing,start in ((3,1,1),(3,-1,1),(3,-1,5),(3,-1,17),
                             (3,1,-1),(3,1,-5),(3,1,-17),(5,1,1),(5,1,13),(5,1,17)):
        ctl=native_control(mu,forcing,start)
        w=tuple(ctl['word']);xs=orbit(w,mu,forcing)
        cut=min(range(len(w)),key=xs.__getitem__)
        w=w[cut:]+w[:cut];xs=orbit(w,mu,forcing)
        k,a,n,d=data(w,mu)
        admitted=[]
        for tail in product(range(3),repeat=k-1):
            hs=(2,)+tail
            t=tuple(w[i]+hs[(i+1)%k]-hs[i] for i in range(k))
            if min(t)<1:continue
            nt=data(t,mu)[2]
            if (forcing*nt)%d:continue
            ys=orbit(t,mu,forcing)
            cs=[4*xs[i]-2**hs[i]*ys[i] for i in range(k)]
            require(all(z.denominator==1 and z.numerator%2 for z in ys),'native target ordinary, sign and forcing retained')
            require(all(2**w[i]*cs[(i+1)%k]==mu*cs[i]+forcing*(4-2**hs[i]) for i in range(k)),'native complete transport')
            require(all(height(int(cs[i]),2)==hs[i] for i in range(k)),'native parity decoder')
            if t!=w:
                admitted.append(dict(target=t,positive=min(ys)>0,blocks=sum(e>1 for e in t),minimum=str(min(ys))))
        reports.append(dict(multiplier=mu,forcing=forcing,start=start,word=w,proper_targets=admitted))
    require(orbit((2,2))==[F(1),F(1)],'explicit repeated unit boundary')
    return reports


def run():
    result=dict(adaptive_form=adaptive_form(),height_repairs=fixed_height_witnesses(),
                hierarchy=hierarchy_scope(),free_height_completeness=free_height_completeness(),
                repeated_presentations=repeated_presentations(),
                order=order_checks(),native_controls=native_controls())
    return result
