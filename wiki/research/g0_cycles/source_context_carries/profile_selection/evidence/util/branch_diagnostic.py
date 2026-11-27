"""Diagnose premature height promotion against source-constructed witnesses.

The witness is used as a test oracle here, not as a claimed selector.
"""
from pathlib import Path
import json
from binary_profiles import solve
from triple_spans import source,fixtures,require
from integer_closure import close,legalize,ceil_div

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def main():
    results=[]
    for name,word,g,sign in fixtures():
        if name not in ('bad40','relation40','one7_two10','small11222'):
            continue
        target=solve(word,g)
        word,xs,c,d=source(word,g)
        tu,th=target['carry'],target['height']
        q=tu[0]*pow(xs[0],-1,c)%c
        residue=[q*x%c for x in xs]
        hs,_=legalize(word,[1]+[0]*(len(word)-1))
        u=None
        record={'name':name,'diagnostic_class':q,'target_minimum':target['target_minimum']}
        for step in range(100):
            require(all(a<=b for a,b in zip(hs,th)),'retained lower height')
            required=[(1<<h)-1 for h in hs]
            u,cs,_,_=close(word,g,c,residue,required,u)
            require(all(a<=b for a,b in zip(u,tu)),'least closure under target')
            bad=next((i for i,a in enumerate(cs) if a.bit_length()>th[i]),None)
            if bad is not None:
                i=bad
                needed=ceil_div((1<<word[i])*u[(i+1)%len(word)]-c*required[i],g)
                needed=residue[i]+c*ceil_div(needed-residue[i],c)
                require(u[i]<needed<=tu[i],'safe upstream carry branch')
                trial=u.copy()
                trial[i]=needed
                repaired,_,_,_=close(word,g,c,residue,required,trial)
                require(all(a<=b for a,b in zip(repaired,tu)),'branch retains the witness')
                record.update(outcome='premature_height_promotion',row=i,
                    lower_height=hs[i],target_height=th[i],current_charge=cs[i],
                    greedy_height=cs[i].bit_length(),current_carry=u[i],
                    next_carry=u[(i+1)%len(word)],safe_carry_floor=needed,
                    target_carry=tu[i],repair_reaches_target=repaired==tu)
                break
            if u==tu:
                record['outcome']='witness_reached_without_conflict'
                break
            hs=[max(h,a.bit_length()) for h,a in zip(hs,cs)]
            hs,_=legalize(word,hs)
        else:
            record['outcome']='diagnostic_bound'
        results.append(record)
    (HERE/'branch_diagnostic.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
