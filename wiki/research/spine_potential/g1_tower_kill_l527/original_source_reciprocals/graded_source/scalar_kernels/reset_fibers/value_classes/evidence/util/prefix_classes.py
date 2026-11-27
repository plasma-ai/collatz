"""Finite-prefix invariance of the complete binary coset and formal tests."""
from pathlib import Path
from fractions import Fraction
from math import log2
import importlib.util
import json

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
spec=importlib.util.spec_from_file_location('window_coset',HERE/'binary_cosets.py')
w=importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
x,c,b,t,p=w.x,w.c,w.b,w.t,w.p


def shifted_actual(seed,d,s,N):
    data=w.full_data('actual',seed,d,s,N)
    h=data['width']-1
    w.need(h>=0,'retained source has a new binary boundary class')
    record=w.solve_layer(data,h)
    modulus=1<<(data['nu']+h+1)
    residues=[v%modulus for v in data['values']]
    shifts=[]
    for B in [128,256,512]:
        center=data['C']+(1<<B)
        fs,gs=t.source('actual',N+2,center-1)
        w.need(fs==data['fs'] and gs==data['gs'],
               'distinct positive source shares every full source coefficient used')
        values=[p.eval_poly(poly,center) for poly in data['images']]
        w.need([v%modulus for v in values]==residues,
               'entire modular evaluation row is unchanged at the distinct center')
        w.need(p.v2(p.eval_poly(record['polynomial'],center))==record['level'],
               'selected exact binary order transfers below the retained prefix precision')
        shifts.append(dict(bits=B,center=str(center),same_coset=True,
                           value_order=record['level']))
    return dict(seed=seed,d=d,s=s,N=N,layer=h,level=record['level'],
                exact_minimum_squared=record['squared'],shifts=shifts)


def formal_trial(kind,d):
    s=d-1
    V=(d+1)*(s+1)+d*(d+1)//2
    N=V//2
    data=w.full_data(kind,1,d,s,N)
    # The whole first nonzero binary layer is valid without a degree drop.
    # A degree-boundary interpretation is explicitly withheld when width=0.
    h=max(0,data['width']-1)
    record=w.solve_layer(data,h,exact=False)
    level=record['level']
    w.need(level<data['precision'],'claimed binary order is resolved, not a residue cutoff')
    center=data['C']
    fs,gs=t.source('actual',N+2,center-1)
    w.need(fs==data['fs'] and gs==data['gs'],
           'finite ordinary center realizes the complete tested formal source head')
    center2=center+(1<<data['precision'])
    fs2,gs2=t.source('actual',N+2,center2-1)
    w.need(fs2==data['fs'] and gs2==data['gs'],
           'second distinct center shares the entire tested formal source head')
    formal1024=p.source_residue(1024,kind)
    for other in [center2,formal1024]:
        w.need((other-center)%(1<<data['precision'])==0,
               'centers agree at the complete declared binary precision')
        w.need(p.v2(p.eval_poly(record['polynomial'],other))==level,
               'binary coset witness has unchanged exact order at the formal extension')
    # The primitive value gives the integer consumer at these compatible
    # centers; another source needs the same nonzero binary value class.
    primitive=record['primitive']
    actual_degree=max(i for i,v in enumerate(primitive) if v)
    order=level-p.v2(record['content'])
    gain=(order-log2(x.norm(primitive)))/max(actual_degree,1)
    w.need(actual_degree>0,'formal test yields a genuine original polynomial')
    result={k:data[k] for k in ['kind','d','s','N','nu','oldnu','width']}
    result.update(center=str(center),prefix_bits=data['precision'],
                  new_degree_class=data['width']>0,witness=record,
                  actual_degree=actual_degree,primitive_integer_lower_log2=gain,
                  coefficient_gain_per_degree=record['raw_coefficient_gain']/d)
    print('PREFIX',kind,d,N,'width',data['width'],
          'coefficient gain/d',round(record['raw_coefficient_gain']/d,6),
          'primitive integer floor',round(gain,6),flush=True)
    return result


def main():
    OUT.mkdir(exist_ok=True)
    actual=[shifted_actual(62,5,4,29),shifted_actual(27,7,6,62)]
    formal=[]
    for kind in ['ramp','half']:
        for d in [3,4,5,6]:
            formal.append(formal_trial(kind,d))
            (OUT/'prefix_classes.json').write_text(json.dumps(dict(
                actual=actual,formal=formal,checks=w.CHECKS,
                helper_checks=x.CHECKS+c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS),indent=2)+'\n')
    print('PASS',w.CHECKS,'direct checks',flush=True)


if __name__=='__main__':
    main()
