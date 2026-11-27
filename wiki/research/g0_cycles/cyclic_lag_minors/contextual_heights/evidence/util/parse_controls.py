"""Minimum cyclic number of unabsorbed one-runs for the actual dictionary.

Allowed core tokens are one exponent >=2, or seven positive exponents
with sum 12. The other token is one exponent equal to 1. The two-state
DP counts transitions from a core token to a one token on the circle.
Only seven cuts need examination: every cyclic parsing has a boundary
at most six odd phases before a fixed phase. The two end states agree.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
import time

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
PRIOR = OUTPUT
import affine_guard as ag
from controls import from_bits,norm


def parse(word):
    K=len(word); best=None
    if all(e==1 for e in word):
        return {'A':K,'K':K,'minimum_unabsorbed_runs':1,'selected_ones':K,
                'selected_core_tokens':0,'cut_odd_phase':0,'closing_state':1}
    # Cost tuple = (number of cyclic one-runs, number of unabsorbed ones,
    # number of core tokens). Only the first entry is optimized for the
    # claimed minimal-run count; other entries break ties deterministically.
    for shift in range(min(K,7)):
        offset=(-shift)%K
        w=word[offset:]+word[:offset]
        prefix=[0]
        for e in w:
            prefix.append(prefix[-1]+e)
        for initial in [0,1]:
            table=[[None,None] for _ in range(K+1)]
            table[0][initial]=(0,0,0)
            for i,e in enumerate(w):
                for previous,cost in enumerate(table[i]):
                    if cost is None:
                        continue
                    opts=[]
                    if e==1:
                        opts.append((i+1,1,(cost[0]+(previous==0),cost[1]+1,cost[2])))
                    else:
                        opts.append((i+1,0,(cost[0],cost[1],cost[2]+1)))
                    if i+7<=K and prefix[i+7]-prefix[i]==12:
                        opts.append((i+7,0,(cost[0],cost[1],cost[2]+1)))
                    for j,state,value in opts:
                        old=table[j][state]
                        if old is None or value<old:
                            table[j][state]=value
            ans=table[K][initial]
            if ans is not None and (best is None or ans<best['cost']):
                best={'cost':ans,'cut_odd_phase':offset,'closing_state':initial}
    ag.require(best is not None,'single exponent tokens always parse the word')
    return {'A':sum(word),'K':K,'minimum_unabsorbed_runs':best['cost'][0],
            'selected_ones':best['cost'][1],'selected_core_tokens':best['cost'][2],
            'cut_odd_phase':best['cut_odd_phase'],'closing_state':best['closing_state']}


def oddword(bs):
    positions=[i for i,b in enumerate(bs) if b]
    ag.require(positions[0]==0,'declared word starts at an odd phase')
    return [v-u for u,v in zip(positions,positions[1:]+[len(bs)])]


def main():
    started=time.monotonic(); sources=json.loads((ag.ASSETS/'sources.json').read_text())
    reports=[]; controls=[]
    for name,w,mu,c in sources['sources']:
        if len(w)>10:
            row={'name':name,**parse(w)}; reports.append(row); print(row,flush=True)
        else:
            ns,bs,D=ag.source(w,mu,c)
            xs=[F(n,D) for n in ns]; q=math.lcm(*(x.denominator for x in xs))
            xx=[q*x for x in xs]; cc=q*c
            vals=[(mu-2)*x+cc for x in xx]
            for v in vals:
                if v:
                    ag.require(v.denominator==1 and norm(v,mu)>=1,'native paid shift floor')
            for i,bit in enumerate(bs):
                if bit:
                    ag.require(vals[(i+1)%len(bs)]==F(mu,2)*vals[i],'native odd-row shift identity')
            controls.append({'name':name,'mu':mu,'c':cc,**parse(w),
                             'nonzero_shift_forms':sum(v!=0 for v in vals)})
    for row in sources['long']:
        rec={'name':'long '+str(row['trial']),**parse(row['word'])}; reports.append(rec); print(rec,flush=True)
    bridge=json.loads((PRIOR/'closed_bridge.json').read_text())
    w=bridge['prefix']+[1]*(bridge['L']-1)+[bridge['E']+1]+bridge['suffix']
    rec={'name':'constant real-shadow bridge',**parse(w)}; reports.append(rec); print(rec,flush=True)
    ifs=json.loads((PRIOR/'ifs_tail.json').read_text())
    ds=json.loads((PRIOR/'ifs_tail_digits.json').read_text()); alphabet=dict(ds['alphabet'])
    def bits(w):
        return [b for e in w for b in [1]+[0]*(e-1)]
    bs=bits(ifs['prefix'])+[b for d in ds['digits'] for b in alphabet[d]]+[0]*ifs['E']+bits(ifs['suffix'])
    rec={'name':'positive terminal-tail bridge',**parse(oddword(bs))}; reports.append(rec); print(rec,flush=True)
    for j,s in enumerate(sources['controls']['short_interleaved_words']):
        bs=list(map(int,s)); w=oddword(bs); xs=from_bits(bs,3,1)
        q=math.lcm(*(x.denominator for x in xs))
        for x in xs:
            ag.require(norm(q*(x+1),3)>=1,'literal interleaving shifted form')
        controls.append({'name':'interleaving '+str(j+1),'mu':3,'c':q,**parse(w)})
    hc=sources['controls']['high_control']; bs=list(map(int,hc['word']))
    xs=from_bits(bs,3,hc['c'])
    for x in xs:
        ag.require(norm(x+hc['c'],3)>=1,'native high-offset shifted form')
    controls.append({'name':'native offset 5077565','mu':3,'c':hc['c'],**parse(oddword(bs))})
    out={'actual_unit_sources':reports,'native_or_cleared_controls':controls,
         'wall_seconds':time.monotonic()-started}
    (HERE/'parse_controls.json').write_text(json.dumps(out,indent=2))
    print('PASS native controls',len(controls),'seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
