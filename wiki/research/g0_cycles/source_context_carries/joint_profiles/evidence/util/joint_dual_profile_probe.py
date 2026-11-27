"""Joint bounded dual lift and full-G literal profile, at one fixed class.

The tested classes are explicit generators from the two code relations.
Both sign orientations, all residues and all zero-sum lifts in (-1,1)^K
are exhausted for each coefficient cap.  It is not all quotient classes.
"""
from pathlib import Path
from profile_locations import ROOT, OUTPUT
from fractions import Fraction as F
import json

from dual_profile_probe import source, dual, need, all_relations, target, UTIL

HERE=OUTPUT


def solve(word,G,residues,bound,orientation):
    K=len(word); age=sum(residues)//G; k0=1 if orientation==1 else 0
    full=(1<<G)-1; weights=[]; a=0
    for i,e in enumerate(word):
        weights.append(pow(3,K-1-i,G)*pow(2,a,G)%G);a+=e
    delta=[((1<<word[i-1])*residues[i-1]-3*residues[i])//G for i in range(K)]
    need(all((1<<word[i-1])*residues[i-1]-3*residues[i]==G*delta[i]
             for i in range(K)),'exact quotient residues')
    def height(k):return k if orientation==1 else 1-k
    def allowed(i,k,kn):
        return (word[i]+height(kn)-height(k)>=1 and
                abs(delta[(i+1)%K]-(1<<word[i])*k+3*kn)<=bound)
    def rotate(bits,shift):
        if shift==0:return bits
        return ((bits<<shift)&full)|(bits>>(G-shift))
    layers=[{(k0,k0):1<<(weights[0]*k0%G)}]
    for i in range(K-1):
        nxt={}
        for (k,count),bits in layers[-1].items():
            for kn in [0,1]:
                cn=count+kn
                if cn>age or cn+K-i-2<age or not allowed(i,k,kn):continue
                key=(kn,cn)
                nxt[key]=nxt.get(key,0)|rotate(bits,weights[i+1]*kn%G)
        layers.append(nxt)
    ends=[k for k in [0,1] if allowed(K-1,k,k0) and (layers[-1].get((k,age),0)&1)]
    if not ends:return dict(success=False,bound=bound,orientation=orientation,
                            final_states=sum(v.bit_count() for v in layers[-1].values()))
    k=ends[0];count=age;residue=0;ks=[k]
    for i in range(K-1,0,-1):
        pc=count-k;pr=(residue-weights[i]*k)%G
        options=[kp for kp in [0,1] if allowed(i-1,kp,k) and
                 (layers[i-1].get((kp,pc),0)>>pr)&1]
        need(options,'joint predecessor')
        k=options[0];count=pc;residue=pr;ks.append(k)
    ks.reverse();hs=[height(k) for k in ks]
    zs=[F(r,G)-k for r,k in zip(residues,ks)]
    eps=[(1<<word[i-1])*zs[i-1]-3*zs[i] for i in range(K)]
    need(sum(zs)==0 and all(e.denominator==1 and abs(e)<=bound for e in eps),
         'bounded integral relation with zero charge')
    need(hs[0]==1 and min(hs)==0 and sum(w*h for w,h in zip(weights,hs))%G==0,
         'nonconstant whole-G target profile')
    return dict(success=True,bound=bound,orientation=orientation,
                final_states=sum(v.bit_count() for v in layers[-1].values()),
                profile=hs,dual=[str(z) for z in zs],epsilon=[int(e) for e in eps],
                epsilon_mass=sum(max(int(e),0) for e in eps))


def case(label,word):
    c,xs,D,G=source(word)
    supp,sgn=next(all_relations(xs,word));eps=[0]*len(word)
    for i,s in zip(supp,sgn):eps[i]=s
    zs=dual(word,eps)
    at=xs.index(min(xs));word=word[at:]+word[:at];zs=zs[at:]+zs[:at]
    c,xs,D,G=source(word);residues=[int(G*z)%G for z in zs]
    need(all(F(r,G)-z==int(F(r,G)-z) for r,z in zip(residues,zs)), 'same dual class')
    trials=[];examples=[]
    for bound in range(1,8):
        any_success=False
        for orientation in [1,-1]:
            r=solve(word,G,residues,bound,orientation)
            trials.append({k:v for k,v in r.items() if k not in ['profile','dual','epsilon']})
            if r['success']:
                t=target(word,tuple(r['profile']),c,D,G,xs)
                need(t['lower_min'] and t['admitted'],'joint literal descent')
                r['target']=t;examples.append(r);any_success=True
        if any_success:break
    out=dict(label=label,word=word,c=c,D=D,G=G,source_min=min(xs),source_max=max(xs),
             class_residues=residues,age=sum(residues)//G,trials=trials,examples=examples)
    print(label,'age',out['age'],'trials',trials,flush=True)
    return out


def main():
    data=json.loads((UTIL.parent/'assets/words.json').read_text())
    out=[case('bad40',list(map(int,'2222112211222122211122221112212221122121'))),
         case('relation40',data['relation40'])]
    (HERE/'joint_dual_profile_results.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
