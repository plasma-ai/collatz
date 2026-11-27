"""Boundary first tests of the uniform sparse-period defect metric."""
import json
import random
from pathlib import Path
from flint import fmpz_mat
from filtered_inverse import construct,fam,need

HERE=Path(__file__).resolve().parent


OUT = HERE.parent / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    out=[]
    cases=json.loads((HERE.parent/'assets/defect_words.json').read_text())
    need(len(cases)==4,'four boundary defect words')
    for fixture in cases:
        d=fixture['D'];j=d-1;per=fixture['period'];defects=fixture['defects']
        w=sum(per);h=len(defects)
        need(len(per)==d and per[0]==1,'period mask and pivot')
        e=(per*4)[:3*j+1]
        need(all(2*d<=pos<=3*d-4 for pos in defects),'late defect positions')
        for pos in defects:e[pos]^=1
        need(e==fixture['word'],'retained complete defect word')
        cap=2*w+h
        case=construct(e,j,[1]+[0]*(d-1)+[-2],cap2=cap**3)
        case.update(period=per,defects=defects,cap=cap)
        need(cap<=16 and cap**3*243**2<128**4,'strict native coefficient-rate margin')
        ys=fam.endpoints(e,int(case['source']),243,128)
        value=ys[d]-ys[0]
        need(value>0 and value%128**d==0,'separate useful period row still has contact d')
        case['period_row_value']=str(value)
        out.append(case)
        print({key:case[key] for key in ['D','cap','minor_scalar','image_invariants',
              'family_bound','coefficient_rate','useful','strict_payer']},flush=True)
        (OUT/'defect_bounds.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
