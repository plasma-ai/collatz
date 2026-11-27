"""First test of primitive, unit-congruent equal-profile closure."""

from math import gcd
import json
from .terminal import R,L,OUT
from .dependence import branch


def main():
    tested=above=stages=truncated=0; records=[]
    for c in range(25,602,24):
        finished=set(); found=set()
        for seed in range(1,2002,2):
            if seed in finished:
                continue
            trail=[]; positions={}; x=seed
            for _ in range(3000):
                if x in positions:
                    cycle=trail[positions[x]:]
                    minimum=min(cycle)
                    if minimum not in found:
                        found.add(minimum)
                        if gcd(c,*cycle)==1:
                            tested+=1
                            if minimum>c:
                                above+=1
                                j=cycle.index(minimum); cycle=cycle[j:]+cycle[:j]
                                word=[((3*x+c)&-(3*x+c)).bit_length()-1 for x in cycle]
                                order=sorted(range(len(cycle)),key=cycle.__getitem__)
                                a=[(cycle[order[0]]-3)//2]+[(cycle[j]-cycle[i])//2-1 for i,j in zip(order,order[1:])]
                                d=1
                                while (c-1)%(12*d)==0:
                                    stages+=1
                                    b=[x//d for x in a]
                                    if max(b)>=6 and all(x%6 in (0,1) for x in b):
                                        rec=L.source('primitive_central_counterexample',word,3,c)
                                        rec['lower']=3
                                        result=branch(rec,d)
                                        L.need(result['kind']=='central','actual primitive central source')
                                        record=dict(c=c,word=word,y=cycle,d=d,initial=branch(rec,1),prior=branch(rec,d//2) if d>1 else None,current=result)
                                        records.append(record)
                                        print('COUNTEREXAMPLE',record,flush=True)
                                        (OUT/'offset_counterexample.json').write_text(json.dumps(record,default=str,indent=2)+'\n')
                                        raise ValueError('primitive central counterexample found')
                                    d*=2
                    break
                if x in finished:
                    break
                positions[x]=len(trail); trail.append(x)
                z=3*x+c; x=z//(z&-z)
                if x.bit_length()>256:
                    truncated+=1; break
            else:
                truncated+=1
            finished.update(trail)
        print('offset',c,'primitive cycles',tested,'above forcing',above,'eligible states',stages,'truncated',truncated,flush=True)
    summary=dict(offsets='25..601 step24',seeds='odd 1..2001',step_guard=3000,bit_guard=256,primitive_cycles=tested,above_forcing=above,eligible_states=stages,truncated=truncated,counterexamples=records)
    (OUT/'offset_search.json').write_text(json.dumps(summary,default=str,indent=2)+'\n')

    return summary
