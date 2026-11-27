"""Complete image indices on forty retained positive-source windows."""
from pathlib import Path
from math import gcd,log2
import json
from gap_selection import contacts,fmpq_poly,image,orbit_data,v2,require
HERE=Path(__file__).resolve().parent.parent/'assets'

def index(cs,constant,n,N):
    bs=contacts(fmpq_poly(cs),n,N)
    ims=[image(U,n) for U in bs]
    det=0
    for i,(a,b) in enumerate(ims):
        for c,d in ims[i+1:]:
            det=gcd(det,a*d-b*c)
    if not det:
        return dict(rank=len(bs),image_rank='<2')
    vals=[a*constant+b for a,b in ims]
    delta=gcd(*vals)
    V=v2(delta) if delta else None
    t=v2(det)
    return dict(rank=len(bs),image_index=det,value_ideal=delta,V=V,
                two_excess=t-V if V is not None else None,
                odd_bits=round(log2(det>>t),2))


def run():
    inputs=json.loads((HERE/'saturated_images.json').read_text())
    require(len(inputs)==40,'complete forty-window image domain')
    out=[]
    equal=0
    for row in inputs:
        x,n,N=row['x0'],row['n'],row['N']
        cs,_=orbit_data(x,160)
        result={key:row[key] for key in ('kind','x0','k','d','n','N')}
        result.update(index(cs,x+1,n,N))
        require(all(result[key]==row[key] for key in result if key!='odd_bits'),
                'complete recomputed integer image index and actual value ideal')
        if result['rank'] in (7,8):
            require(result['image_index']==3*2**result['V'], 'full wide image has the exact residue-lattice index')
            require(all(image(U,n)[1]%3==0 for U in contacts(fmpq_poly(cs),n,N)), 'complete image lies in the stated ternary class')
            equal+=1
        out.append(result)
    require(equal==20,'all twenty full wide-image equalities checked')
    return out
