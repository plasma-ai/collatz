"""First tests of squared-height pricing and paid late-defect repairs."""
import json
from pathlib import Path
from bezout_test import fam, OWNER, need
from source_pairs import pair


OUT = Path(__file__).resolve().parents[1] / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    out={'quadratic_transfer_first_test':[],'periodic_defects':[]}
    for group in ['native','control','periodic']:
        for case in json.loads((OWNER/f'evidence/assets/{group}_inverses.json').read_text()):
            if case['J']>24:
                continue
            u,v,_=pair(case['word'],case['J'])
            height=sum(map(abs,u))*sum(map(abs,v))
            _,_,_,bound,_=fam.family(case)
            out['quadratic_transfer_first_test'].append(dict(
                group=group,J=case['J'],payer=str(bound),product_height=height,
                fits_J2H2=bound<=case['J']**2*height**2))
    for d in [7,13,25,41]:
        j=d-1
        per=[1,1,0,1]+[0]*(d-4)
        base=(per*4)[:3*j+1]
        uv=pair(base,j)
        for pos in [None,2*d,3*d-4]:
            e=base[:]
            if pos is not None:
                e[pos]^=1
            c,_,_,_,_,_=fam.matrices(e,j)
            need(pair(e,j)==uv,'late defect leaves the complete primitive source pair fixed')
            index,delta=fam.image_invariants(c)
            out['periodic_defects'].append(dict(d=d,flip=pos,linear_scalar=str(uv[2]),
                product_scalar=str(delta),index=str(index)))
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
