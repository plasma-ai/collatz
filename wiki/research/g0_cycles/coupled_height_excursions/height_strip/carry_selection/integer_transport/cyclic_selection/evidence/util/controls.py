"""Premise checks for the actual composed-carry operation and signed controls."""
import json
from pathlib import Path
import sys
from cycle_cells import need

from paths import OUT, ROOT, EV, ASSETS, half_sources
sys.path.insert(0,str(EV))
from util.model import profile, compositions, rho


def ordinary_cycle(multiplier,forcing,start):
    x=start;values=[];word=[]
    while x not in values:
        values.append(x);top=multiplier*x+forcing
        need(top>0,'positive comparison path')
        e=(top&-top).bit_length()-1;need(e>=1,'odd comparison phase')
        word.append(e);x=top>>e
        need(len(word)<100,'retained comparison bound')
    need(x==start,'literal comparison closure')
    return dict(multiplier=multiplier,forcing=forcing,values=values,word=word,
                period=len(word),total=sum(word))


def main():
    rows=json.loads((EV/'assets/modular_transport.json').read_text())['sources']
    names=('den11','den24917','den1753','forcing59','forcing2741','W1016','W2337','L1077')
    out={}
    for r in rows:
        if r['name'] not in names:continue
        p=profile(r['word']);f=r['f']
        P=[(s+u)/2 for s,u in zip(p['S'],p['U'])]
        needs=dict(full_unit_U=all(u.denominator==1 for u in p['U']),
                   ordinary_unit_reference=all(z.denominator==1 for z in P),
                   ordinary_actual_reference=all((f*z).denominator==1 for z in P))
        need(not(needs['full_unit_U'] and needs['ordinary_unit_reference']),'near-source is excluded by operation premises')
        need(needs['ordinary_actual_reference'],'actual forcing reference is ordinary')
        out[r['name']]=dict(f=f,S_den=p['S'][0].denominator,U_den=p['U'][0].denominator,
                             P_den=P[0].denominator,operation_premises=needs)
    need(set(out)==set(names),'all specified operation-premise controls')
    comparisons=[ordinary_cycle(m,f,s) for m,f,s in ((3,-1,1),(3,-1,5),(3,-1,17),(5,1,1),(5,1,13),(5,1,17))]
    need(all(r['period']%2 or r['total']%2 for r in comparisons),'no primitive even-even comparison antecedent')
    # L1078: the exact cylinder language does not fill the missing endpoint.
    possible=sorted(rho(w) for w in compositions(4,5))
    need(possible==[65,73,85,103],'all positive endpoint branches')
    required=2**5*193-3**4*75
    need(required==101 and required not in possible,'no endpoint interpolation')
    data=dict(source_premises=out,comparison_cycles=comparisons,L1078=dict(required=required,possible=possible))
    (OUT/'controls.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(dict(premises=out,comparisons=[(r['multiplier'],r['forcing'],r['period'],r['total']) for r in comparisons],
                         L1078=data['L1078'])),flush=True)


if __name__=='__main__':main()
