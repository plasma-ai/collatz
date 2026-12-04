"""First test of local upper-cluster polynomial elimination for H/H forms.

The formal parameter is a realized dyadic height gap, not a claimed
independent random variable. Every gcd and signed normalizer is actual.
"""
from collections import defaultdict
from itertools import combinations
from functools import reduce
from math import gcd
import json
from affine_responses import Source, Q, Z, ASSETS, HERE, PERMS, need, log2
from wrapped_responses import form, height


def local_affine(src, start, end):
    vs={start:Q(1)}
    cs={start:Q(0)}
    for i in range(start,end):
        vs[i+1]=3*vs[i]/(Z(1)<<src.w[i])
        cs[i+1]=(3*cs[i]+1)/(Z(1)<<src.w[i])
    return vs,cs


def h_form(src,labs,Hlow,Hhigh,vs,cs):
    a,b,c=labs
    hs={i:height(src,i) for i in labs}
    if len(set(hs.values()))<3:
        return None
    need(hs[a] < min(hs[b],hs[c]), 'genuine separated H presentation')
    f=form(src,labs)
    if f is None or len(f['coeff'])<3:
        return None
    q=Z(1)<<(Hhigh-Hlow)
    L=Z(1)<<(Hlow-hs[a])
    Hb=Z(1)<<(Hhigh-hs[b])
    Hc=Z(1)<<(Hhigh-hs[c])
    raw=[Hb-Hc,Hc-q*L,q*L-Hb]
    G=abs(reduce(gcd,raw))
    coeff=[v//G for v in raw]
    sign=coeff[0]//f['coeff'][a]
    need(sign in (-1,1) and all(v==sign*f['coeff'][i] for i,v in zip(labs,coeff)),
         'actual primitive temporal orientation')
    u=sign*f['u']
    U=u/G
    A2=U*L*(vs[c]-vs[b])
    A1=U*(Hc*vs[b]-Hb*vs[c])
    B1=U*L*(cs[c]-cs[b])
    B0=U*((Hb-Hc)*Q(src.nums[a],src.D)+Hc*cs[b]-Hb*cs[c])
    Y=Q(src.nums[min(vs)],src.D)
    need(f['value']==(q*A2+A1)*Y+q*B1+B0,'complete H polynomial')
    need(A2!=0,'nonempty upper return has nonzero multiplier difference')
    return dict(labels=labs,coeff=coeff,u=u,G=G,q=q,A2=A2,A1=A1,B1=B1,B0=B0,
                value=f['value'],s=f['s'],t=f['t'])


def sync(src,f,g):
    if f['labels'][1]>g['labels'][1]:
        f,g=g,f
    a,b,c=f['labels']
    ap,bp,cp=g['labels']
    r=bp-b
    need(cp-c==r,'matched H/H return lengths')
    need(f['coeff']==g['coeff'],'matched actual primitive ordered vectors')
    P=src.mu(b,bp)
    need(g['u']*P==f['u'],'matched actual H/H amplitude')
    need(tuple(src.w[b:bp])==tuple(src.w[c:cp]),'upper words synchronize')
    need(tuple(src.w[a:a+r])==tuple(src.w[b:bp]),'actual lower word synchronizes')
    scalar=f['u']*f['coeff'][0]/P
    gap=f['value']-g['value']
    need(gap==scalar*Q(src.nums[a+r]-src.nums[ap],src.D),'full H/H original-pair projection')
    return dict(labels=[list(f['labels']),list(g['labels'])],
                primitive_divisors=[str(f['G']),str(g['G'])],
                units=[str(f['u']),str(g['u'])],coefficients=[str(x) for x in f['coeff']],
                scalar=str(scalar),projected_labels=[a+r,ap],zero=not gap)


def examine(word,low,high):
    src=Source(word)
    Hlow=max(height(src,i) for i in low)
    Hhigh=max(height(src,i) for i in high)
    vs,cs=local_affine(src,min(high),max(high))
    groups=defaultdict(list)
    slopes=defaultdict(list)
    count=0
    for a in low:
        for b,c in combinations(high,2):
            f=h_form(src,(a,b,c),Hlow,Hhigh,vs,cs)
            if f:
                groups[(f['A2'],f['A1'],f['B1'])].append(f)
                slopes[f['q']*f['A2']+f['A1']].append(f)
                count+=1
    matches=0
    nonzero=0
    samples=[]
    for group in groups.values():
        for f,g in combinations(group,2):
            row=sync(src,f,g)
            matches+=1
            nonzero+=not row['zero']
            if len(samples)<3 or (not row['zero'] and all(s['zero'] for s in samples)):
                samples.append(row)
    slope_matches=0
    exceptional_polynomials=0
    intercept_mismatch=None
    for group in slopes.values():
        for f,g in combinations(group,2):
            slope_matches+=1
            if f['A2']!=g['A2'] or f['A1']!=g['A1']:
                exceptional_polynomials+=1
                need(f['A2']!=g['A2'] and f['q']==-(f['A1']-g['A1'])/(f['A2']-g['A2']),
                     'finite-height slope cancellation has its exact exceptional root')
            if f['B1']!=g['B1'] and intercept_mismatch is None:
                intercept_mismatch=dict(labels=[list(f['labels']),list(g['labels'])],
                    units=[str(f['u']),str(g['u'])],q=str(f['q']),
                    leading_slope_equal=f['A2']==g['A2'],
                    constant_slope_equal=f['A1']==g['A1'],
                    B1_difference=str(f['B1']-g['B1']),
                    gap=str(f['value']-g['value']),log2_gap=log2(f['value']-g['value']))
    return dict(K=src.K,E=src.E,low=list(low),high=list(high),forms=count,
                full_matches=matches,nonzero_projections=nonzero,samples=samples,
                slope_matches=slope_matches,exceptional_polynomials=exceptional_polynomials,
                intercept_mismatch=intercept_mismatch)


def main():
    data=json.loads((ASSETS/'residual_inputs.json').read_text())
    literal=json.loads((ASSETS/'literal_inputs.json').read_text())
    d=literal['long_source']
    long=[]
    for t,p in zip(d['types'],d['permutations']):
        long += [1]*4 if t else list(PERMS[p])
    long += [1,d['closing']]
    changed=list(long)
    need(changed[144:160] == [1]*16,'declared perturbation window')
    changed[144:160] = sum((list(p) for p in PERMS),[])
    changed[-1] -= 8
    need(sum(changed)==sum(long) and changed[-1]>0,'mixed-return perturbation stays BOD')
    rows=[]
    # The first upper window is strictly inside the long source, away from closing.
    for word,lo,hi in [(long,range(12),range(144,160)),
                       (changed,range(12),range(144,160)),
                       (data['low'][1]['word'],range(12),range(7784,7800))]:
        row=examine(word,lo,hi)
        rows.append(row)
        print('H/H test',row['K'],row['forms'],row['full_matches'],
              row['nonzero_projections'],'slope',row['slope_matches'],
              'exceptional',row['exceptional_polynomials'],flush=True)
    (HERE/'upper_cluster_matches.json').write_text(json.dumps(dict(sources=rows),indent=2)+'\n')
    print('complete H/H identities and projections passed',flush=True)


if __name__=='__main__':
    main()
