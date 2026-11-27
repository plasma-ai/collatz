"""Separate finite path enumeration for negative decoder tests and controls.

Positive claims are replayed as complete integer cycles.  Negative small-cap
claims use direct binary paths, without the residue-bitset DP.  Control height
boxes use direct Cartesian enumeration.  The full 124584-class sign-cut counts
remain the scope of dual_class_probe, which reconstructs them from its inputs.
"""
from itertools import product
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json

from dual_profile_probe import need, source, target
from profile_residue_solver import solve_box

HERE=OUTPUT


def direct_joint(data,bound,orientation):
    word=data['word'];G=data['G'];rs=data['class_residues'];K=len(word)
    age=sum(rs)//G; initial=1 if orientation==1 else 0
    weights=[];a=0
    for i,e in enumerate(word):
        weights.append(pow(3,K-1-i,G)*pow(2,a,G)%G);a+=e
    d=[((1<<word[i-1])*rs[i-1]-3*rs[i])//G for i in range(K)]
    def h(k):return k if orientation==1 else 1-k
    def legal(i,k,kn):
        return word[i]+h(kn)-h(k)>=1 and abs(d[(i+1)%K]-(1<<word[i])*k+3*kn)<=bound
    paths=paid=0
    stack=[([initial],initial,weights[0]*initial%G)]
    while stack:
        bits,count,residue=stack.pop();i=len(bits)-1
        if len(bits)==K:
            if count==age and legal(K-1,bits[-1],initial):
                paths+=1;paid+=int(residue==0)
            continue
        for kn in [0,1]:
            cn=count+kn
            if cn<=age<=cn+K-i-2 and legal(i,bits[-1],kn):
                stack.append((bits+[kn],cn,(residue+weights[i+1]*kn)%G))
    need(paid==0,'direct complete bounded-class exclusion')
    return dict(label=data['label'],bound=bound,orientation=orientation,
                complete_paths=paths,paid=paid)


def main():
    joint=json.loads((HERE/'joint_dual_profile_results.json').read_text())
    direct=[];positive=0
    for data in joint:
        for result in data['trials']:
            if not result['success']:
                direct.append(direct_joint(data,result['bound'],result['orientation']))
        c,xs,D,G=source(data['word'])
        for result in data['examples']:
            replay=target(data['word'],tuple(result['profile']),c,D,G,xs)
            need(replay==result['target'],'full witness reconstructs without DP')
            need(replay['lower_min'] and replay['admitted'],'positive full-G certificate')
            positive+=1
    controls=[]
    for word,mult,sign in [([1,1,3],3,1),([1,2],3,-1),
                           ([1,1,1,2,1,1,4],3,-1),([1,1,5],5,1),
                           ([1,3,3],5,1),([2],3,1)]:
        c,xs,D,G=source(word,mult,sign);at=xs.index(min(xs))
        word=word[at:]+word[:at];c,xs,D,G=source(word,mult,sign)
        for height in range(1,sum(word)-len(word)+1):
            count=0
            for tail in product(range(height+1),repeat=len(word)-1):
                hs=(height,)+tail
                if min(hs)==height or any(e+hs[(i+1)%len(word)]-hs[i]<1
                                            for i,e in enumerate(word)):continue
                lo=min(hs);hs=tuple(h-lo for h in hs)
                r=target(word,hs,c,D,G,xs,mult)
                if r['admitted']:
                    need(r['start']<min(xs),'peaked consumer')
                    count+=1
            dp=solve_box(word,G,height,mult)
            need(dp['success']==(count>0),'DP agrees with complete Cartesian test')
            controls.append(dict(word=word,mult=mult,c=c,height=height,paid=count))
    fixed=json.loads((HERE/'profile_fixed_forcing_descent.json').read_text())
    last=fixed['steps'][-1];w=last['word'];c=fixed['c'];D=fixed['D'];G=fixed['G']
    # Recover this terminal at the unchanged forcing, without using a native
    # renormalization that could silently change the comparison scale.
    from dual_profile_probe import numerator, valuation
    x=numerator(w)//G;xs=[]
    for e in w:
        xs.append(x);v=3*x+c
        need(valuation(v,2)==e,'terminal literal row');x=v>>e
    need(x==xs[0]==last['minimum'],'terminal seam and anchor')
    terminal=[]
    for height in range(1,sum(w)-len(w)+1):
        stack=[(height,)];checked=paid=0
        while stack:
            hs=stack.pop()
            if len(hs)==len(w):
                if min(hs)==height:continue
                checked+=1;lo=min(hs)
                r=target(w,tuple(h-lo for h in hs),c,D,G,xs)
                paid+=r['admitted'];continue
            lower=max(0,hs[-1]-w[len(hs)-1]+1)
            stack.extend(hs+(h,) for h in range(lower,height+1))
        need(paid==0,'complete direct peaked-profile terminal exclusion')
        terminal.append(dict(height=height,legal_nonconstant_profiles=checked,paid=paid))
    need(sum(r['legal_nonconstant_profiles'] for r in terminal)==1034,
         'complete terminal profile count')
    out=dict(direct_joint_exclusions=direct,positive_joint_witnesses=positive,
             complete_control_boxes=controls,complete_terminal_boxes=terminal)
    (HERE/'dual_profile_verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)


if __name__=='__main__':main()
