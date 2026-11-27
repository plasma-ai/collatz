"""Full finite dual-class sign-cut repair of dual_profile_probe.

For each of the two specified 40-letter sources, the first subset relation
generates the complete G-element dual quotient.  Every nonzero class is
balanced by subtracting one from its largest fractional coordinates.  Test
both sign cuts after exact legal closure.  This does not enumerate all masks,
all integer lifts, or all signed profiles.
"""
from pathlib import Path
from profile_locations import ROOT, OUTPUT
from math import gcd, lcm
import json

from dual_profile_probe import dual, target, source, need, all_relations, UTIL

HERE=OUTPUT


def complete_classes(label, word, mult=3, sign=1):
    c,xs,D,G=source(word,mult,sign)
    K=len(word)
    supp,sgn=next(all_relations(xs,word))
    eps=[0]*K
    for i,s in zip(supp,sgn):eps[i]=s
    zs=dual(word,eps,mult)
    q=lcm(*(z.denominator for z in zs))
    need(q==G, 'chosen relation generates full quotient')
    Z=[int(q*z) for z in zs]
    need(all(gcd(z,G)==1 for z in Z), 'unit cyclic dual coordinates')
    full=(1<<K)-1
    ones=sum(1<<i for i,e in enumerate(word) if e==1)
    def closure(mask):
        while True:
            v=mask&ones
            w=mask|((v<<1)&full)|(v>>(K-1))
            if w==mask:return mask
            mask=w
    weights=[]; a=0
    for i,e in enumerate(word):
        weights.append(pow(mult,K-1-i,G)*pow(2,a,G)%G);a+=e
    seen=set();nonconstant=0;admitted=[];boundary_ties=0
    example=None
    residues=[0]*K
    for t in range(1,G):
        residues=[(r+z)%G for r,z in zip(residues,Z)]
        mass=sum(residues)
        need(mass%G==0, 'integer fractional total')
        r=mass//G
        need(0<r<K, 'nonzero balanced class')
        order=sorted(range(K),key=lambda i:(residues[i],i),reverse=True)
        if residues[order[r-1]]==residues[order[r]]:boundary_ties+=1
        negative=sum(1<<i for i in order[:r])
        balanced=[v-G*((negative>>i)&1) for i,v in enumerate(residues)]
        need(sum(balanced)==0,'canonical balanced lift')
        need(all(((1<<word[i-1])*balanced[i-1]-mult*balanced[i])%G==0
                 for i in range(K)), 'integral corrected relation')
        for sign_label,mask in [('negative',negative),('positive',full^negative)]:
            mask=closure(mask)
            if mask in (0,full) or mask in seen:continue
            seen.add(mask);nonconstant+=1
            residue=sum(w for i,w in enumerate(weights) if (mask>>i)&1)%G
            if residue:continue
            hs=tuple((mask>>i)&1 for i in range(K))
            result=target(word,hs,c,D,G,xs,mult)
            need(result['admitted'],'binary full-G test agrees')
            result.update(class_parameter=t,sign_cut=sign_label,mask=mask)
            admitted.append(result)
            if example is None or result['minimum']<example['minimum']:example=result
        if t%40000==0:print(label,'classes',t,'profiles',len(seen),
                             'admitted',len(admitted),flush=True)
    out=dict(label=label,word=word,c=c,D=D,G=G,
             complete_classes=G-1,canonical_boundary_ties=boundary_ties,
             profiles=len(seen),admitted=len(admitted),
             lower_min=sum(r['lower_min'] for r in admitted),
             lower_max=sum(r['lower_max'] for r in admitted),
             same_cycle=sum(r['same_cycle'] for r in admitted),
             source_min=min(xs),source_max=max(xs),best=example,
             first_admitted=admitted[:5])
    print({k:v for k,v in out.items() if k not in ['word','D','first_admitted','best']},flush=True)
    return out


def main():
    data=json.loads((UTIL.parent/'assets/words.json').read_text())
    out=[complete_classes('bad40',list(map(int,'2222112211222122211122221112212221122121'))),
         complete_classes('relation40',data['relation40']),
         complete_classes('minus17',[1,1,1,2,1,1,4],sign=-1)]
    (HERE/'dual_class_results.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
