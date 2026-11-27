"""Exact conductor filter for a different-cell strict-rank repair."""
from pathlib import Path
from math import gcd,lcm
from itertools import combinations_with_replacement
import json
from phase_seeds import source,rank,require

HERE = Path(__file__).resolve().parents[1] / "output"

def screen(w):
    w=tuple(w);d,g,c,x=source(w);k,a=len(w),sum(w);E=a-k
    require(gcd(c,6)==1,'native conductor is prime to 6')
    common=1;cells=[]
    for et in range(1,E+1):
        # D_t>0 implies k_t<2E_t, since (3/2)^2>2.
        for kt in range(1,2*et):
            at=kt+et;dt=2**at-3**kt
            if dt<=0 or (kt,at)==(k,a):continue
            paid=gcd(c,dt)
            common=lcm(common,paid)
            cells.append((kt,at,paid))
    H=c//common
    ds=[v-c for v in x]
    relations=[]
    if H>1:
        def keep(plus,minus):
            val=sum(ds[i] for i in plus)-sum(ds[i] for i in minus)
            require(val%H==0,'exact residue certificate')
            if val:relations.append({'plus':plus,'minus':minus,'value':val})
        # Each relation and its negative cover every signed support <=3.
        for i in range(k):
            if ds[i]%H==0:keep((i,),())
        pair={}
        for i,j in combinations_with_replacement(range(k),2):
            r=(ds[i]+ds[j])%H;pair.setdefault(r,[]).append((i,j))
            if r==0:keep((i,j),())
            if i!=j and (ds[i]-ds[j])%H==0:keep((i,),(j,))
        for h in range(k):
            for i,j in pair.get(ds[h]%H,[]):keep((i,j),(h,))
            for i,j in pair.get(-ds[h]%H,[]):keep((i,j,h),())
    return {'K':k,'A':a,'E':E,'c':c,'positive_cells':len(cells),'lcm_shared_conductor_parts':common,
            'necessary_seed_divisor':H,'nonzero_radius3_contrasts_divisible_by_H':relations,
            'screen_vacuous':H==1,'cells_sharing_nontrivial_conductor':[(kt,at,v) for kt,at,v in cells if v>1]}

def run():
    data=json.loads((HERE/'phase_seeds.json').read_text())
    cases={k:v['source'] for k,v in data.items()}
    cases['signed_first_failure']=json.loads((HERE/'first_failure.json').read_text())['first_failure']['source']
    cases['long_word']=tuple(map(int,json.loads((HERE/'long_word.json').read_text())['word']))
    out={k:screen(w) for k,w in cases.items()}
    (HERE/'rank_cells.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:{q:v[q] for q in ('K','A','E','c','positive_cells','lcm_shared_conductor_parts','necessary_seed_divisor','screen_vacuous')} | {'nonzero_contrasts':len(v['nonzero_radius3_contrasts_divisible_by_H'])} for k,v in out.items()},indent=2))

if __name__=='__main__':run()
