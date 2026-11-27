"""First test of actual contracting contexts with a fixed forcing ceiling.

Every core has at most h odd steps, affine slope <1, and fixed point
S/(2^a-3^k)<=43289/1909. Contexts and both cyclic overlaps are exact.
This computes a scope diagnostic; it does not import the h=7 dictionary's
finite period constants or claim the three-run theorem for the new class.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
import time

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
import affine_guard as ag
from all_blocks import D,SMAX,FBAR,MINIMUM


def slope_bound(h):
    best=(F(0),None)
    for k in range(1,h+1):
        u=3**k; smin=u-2**k
        a=u.bit_length()
        while D*smin>SMAX*((1<<a)-u):
            a+=1
        alpha=F(u,1<<a)
        if alpha>best[0]:
            best=(alpha,(a,k))
    alpha,totals=best; C=1; R=1
    lam0=F(MINIMUM*D-SMAX,(MINIMUM+1)*D)
    while F(3,2)*alpha**C>=1:
        C+=1
    while alpha**R>=lam0:
        R+=1
    return {'max_slope':str(alpha),'max_slope_totals':list(totals),
            'core_count_L_coefficient':C,'core_count_run_coefficient':R,
            'odd_count_L_coefficient':h*C+1,'odd_count_run_coefficient':h*R,
            'minimum_to_boundary_height_factor_power':h}


def parse(word,h):
    K=len(word); hh=min(h,K); ext=word+word[:hh]
    if all(e==1 for e in word):
        return {'h':h,'minimum_unabsorbed_runs':1,'selected_ones':K,
                'selected_core_tokens':0,'cut':0,'closing_state':1,'eligible_contexts':0}
    edges=[]
    for i in range(K):
        S=A=0; allowed=[]
        for j in range(hh):
            S=3*S+(1<<A); A+=ext[i+j]; k=j+1
            d=(1<<A)-3**k
            if d>0 and D*S<=SMAX*d:
                allowed.append(k)
        edges.append(allowed)
    best=None
    for shift in range(hh):
        root=(-shift)%K
        for initial in [0,1]:
            table=[[None,None] for _ in range(K+1)]; table[0][initial]=(0,0,0)
            for i in range(K):
                pos=(root+i)%K; a,b=table[i]
                if a is None and b is None:
                    continue
                c=b if a is None else a if b is None else min(a,b)
                core=(c[0],c[1],c[2]+1)
                for length in edges[pos]:
                    j=i+length
                    if j>K:
                        break
                    old=table[j][0]
                    if old is None or core<old:
                        table[j][0]=core
                if word[pos]==1:
                    choices=[]
                    if a is not None:
                        choices.append((a[0]+1,a[1]+1,a[2]))
                    if b is not None:
                        choices.append((b[0],b[1]+1,b[2]))
                    val=min(choices); old=table[i+1][1]
                    if old is None or val<old:
                        table[i+1][1]=val
            value=table[K][initial]
            if value is not None and (best is None or value<best['cost']):
                best={'cost':value,'cut':root,'closing_state':initial}
    ag.require(best is not None,'every exponent has an eligible primitive token')
    return {'h':h,'minimum_unabsorbed_runs':best['cost'][0],
            'selected_ones':best['cost'][1],'selected_core_tokens':best['cost'][2],
            'cut':best['cut'],'closing_state':best['closing_state'],
            'eligible_contexts':sum(map(len,edges))}


def main():
    started=time.monotonic(); data=json.loads((ag.ASSETS/'sources.json').read_text())
    sources=[(name,w) for name,w,mu,c in data['sources'] if len(w)>10]
    sources += [('long '+str(rec['trial']),rec['word']) for rec in data['long']]
    out={'fixed_point_ceiling':str(F(SMAX,D)),'bounds':[],'sources':[]}
    for h in [7,16,32]:
        bounds={'h':h,**slope_bound(h)}; out['bounds'].append(bounds); print('charged bounds',bounds,flush=True)
        for name,w in sources:
            rec={'name':name,'A':sum(w),'K':len(w),**parse(w,h)}
            out['sources'].append(rec); print(rec,flush=True)
    out['wall_seconds']=time.monotonic()-started
    (HERE/'context_compression.json').write_text(json.dumps(out,indent=2))
    print('PASS context compression first tests, seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
