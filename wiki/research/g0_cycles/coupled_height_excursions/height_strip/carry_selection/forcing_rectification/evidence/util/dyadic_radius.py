"""Complete coverage diagnosis of the new correction family on two fixtures.

Target enumeration is used to determine the exact failed bound, not as input
to the source-built constructor. The constructor then independently replays
the least successful bound.
"""
import json
from pathlib import Path
from util.dyadic_selection import OWNER, profile, complete_targets, class_projected_rows, require


def check_dyadic_radius():
    f=json.loads((OWNER/'assets/fixtures.json').read_text())
    j=json.loads((OWNER/'assets/joint_sources.json').read_text())
    outs=[]
    for case in [f['interior'],dict(forcing=2617,word=j['switch_word'])]:
        d=case['forcing'];p=profile(case['word'],d);t=p['t']
        B=[int(d*(p['S'][i]+(-1)**i*p['U'][i])/2) for i in range(t)]
        scored=[]
        for R in complete_targets(p,d):
            costs=[]
            for i in range(t):
                eta=R[i]%d;W=(B[i]-eta)//d;n=(R[i]-eta)//d;cc=[]
                for b in range(max(abs(W)+abs(n),1).bit_length()+3):
                    rem=W%(1 << b)
                    if (n-rem)%(1 << b)==0:
                        cc.append(abs((n-rem)//(1 << b)))
                costs.append(min(cc))
            scored.append((max(costs),R))
        score,R=min(scored)
        check=class_projected_rows(p,d,d,score)
        require(any(tuple(z['R'])==R for z in check['targets']), 'least radius constructor replay')
        require(score=={5063:7,2617:6}[d], 'exact least radius in this stated family')
        out=dict(d=d,minimum_radius=score,targets_at_minimum=check['constructed_count'],
                 example=next(z for z in check['targets'] if tuple(z['R'])==R),
                 radius_distribution={str(k):sum(s[0]==k for s in scored)
                                      for k in sorted({s[0] for s in scored})})
        outs.append(out)
        print(json.dumps(out))
    (OWNER/'output/dyadic_minimal_radius.json').write_text(json.dumps(outs,indent=2)+'\n')
