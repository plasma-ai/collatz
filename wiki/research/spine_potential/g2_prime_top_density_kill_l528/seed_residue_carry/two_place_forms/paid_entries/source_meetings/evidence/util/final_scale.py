"""Exact final-scale entry enumeration, with no intermediate-scale cutoff.

For 0<=s<=10, L4730 gives 0<=d<2^s*287/115 and y=2^s*x+d odd.
Replay each of these finitely many actual y for the full 5K odd clocks.
This enumerates the whole bounded-FINAL-scale part of S_K. It also tests
the earlier inverse search's stronger bound on every intermediate scale.
New entries receive a 48-odd-step greedy test and a complete search of all
earlier prefixes with at most 24 odd steps that could pay the full price.
"""

from exact_checks import require
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from time import monotonic

root=Path(__file__).resolve().parents[3]
path=root/'evidence/util/entry_states.py'
spec=importlib.util.spec_from_file_location('entry_states',path)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def need(ok, label):
    require(ok, label)

def step(x):
    z=3*x+1;a=(z&-z).bit_length()-1
    return z//2**a,a

def complete_prefix_test(y,threshold,depth=24):
    # Any winning prefix of <=depth odd steps must remain winnable after
    # appending formal exponent-one steps to depth. This exact price cap
    # supplies the total halving budget and does not cap individual exponents.
    numerator=3**depth*threshold.denominator
    denominator=threshold.numerator
    max_cost=((numerator-1)//denominator).bit_length()-1
    stack=[(y,0,0,())];nodes=0;best=None
    while stack:
        z,k,A,rev=stack.pop();nodes+=1
        if 3**k*threshold.denominator>2**A*threshold.numerator:
            gain=F(3**k,2**A)
            if best is None or gain>best[0]:best=(gain,z,rev)
        if k==depth or z%3==0:continue
        first=1 if z%3==2 else 2
        cap=max_cost-A-(depth-k-1)
        for b in range(first,cap+1,2):
            source=(2**b*z-1)//3
            if source>0:stack.append((source,k+1,A+b,rev+(b,)))
    return best,nodes

start=monotonic();rows=[]
for K,m0,baseline in module.CASES:
    x=36*m0+31;original=[x];costs=[0];word=[]
    for i in range(5*K):
        xn,a=step(original[-1]);word.append(a)
        original.append(xn);costs.append(costs[-1]+a)
    need(costs[-1]==7*K,'unchanged GE original price')
    capped,_=module.states(tuple(word),cap=10)
    all_entries={};missed=[];paid=[];trials=0
    for s in range(11):
        for d in range((287*2**s-1)//115+1):
            if (d%2==0)!=(s==0):continue
            trials+=1;y0=2**s*x+d;y=y0;A=0;exponents=[];maxscale=s
            for i in range(1,5*K+1):
                y,a=step(y);A+=a;exponents.append(a)
                sj=s+costs[i]-A;maxscale=max(maxscale,sj)
                if y==original[i] and A==costs[i]+s:
                    # Extend the first merger by the unchanged original future.
                    suffix=tuple(exponents)+tuple(word[i:])
                    need(module.literal(y0,suffix)==original[-1],'literal whole suffix')
                    need(sum(suffix)==7*K+s,'exact whole suffix multiplier')
                    all_entries[s,d]=suffix
                    need(((s,d) in capped)==(maxscale<=10),'intermediate-cutoff comparison')
                    if maxscale>10:
                        gain,z,pref=module.greedy(y0,cap=48)
                        ratio=gain/2**s
                        rec=dict(s=s,d=d,first_common_odd_clock=i,max_intermediate_scale=maxscale,
                                 normalized_gain=str(ratio),over_whole_entry=str(ratio/baseline),
                                 source=z,prefix=list(reversed(pref)),suffix=list(suffix))
                        need(module.literal(z,tuple(reversed(pref))+suffix)==original[-1],
                             'complete earlier prefix and common future')
                        full,visited=complete_prefix_test(y0,baseline*2**s)
                        rec['complete_prefix_odd_cap']=24
                        rec['complete_prefix_nodes']=visited
                        rec['complete_prefix_paid']=full is not None
                        if full is not None:
                            fullgain,fullsource,fullrev=full
                            need(module.literal(fullsource,tuple(reversed(fullrev))+suffix)==original[-1],
                                 'full bounded-prefix paid witness')
                            rec['complete_paid_witness']=dict(source=fullsource,gain=str(fullgain),
                                                             prefix=list(reversed(fullrev)))
                        missed.append(rec)
                        if ratio>baseline or full is not None:paid.append(rec)
                    break
                if y==1:break
    need(set(capped)<=set(all_entries),'all earlier entries retained')
    need({(s,d) for s,d in all_entries if s==0}=={(0,0)},'zero-scale rigidity')
    rows.append(dict(K=K,head=x,baseline=str(baseline),candidate_count=trials,
                     exact_final_scale_entries=len(all_entries),old_intermediate_scale_entries=len(capped),
                     previously_missed_entries=missed,paid=paid))
require(not module.fails, 'imported entry-state obligations')
print(json.dumps(dict(final_scale_cap=10,greedy_odd_cap=48,cases=rows,
                     seconds=monotonic()-start,
                     scope='Complete bounded final-scale suffix enumeration; prefix supply remains bounded.'),indent=2))
