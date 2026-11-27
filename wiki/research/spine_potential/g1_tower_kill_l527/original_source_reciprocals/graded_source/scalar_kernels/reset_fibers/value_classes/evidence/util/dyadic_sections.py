"""Dyadic value lifts approximate a chosen real section of a full lattice.

Every upper witness has its full integral head and primitive content checked.
Exact rational relative errors are retained; displayed logarithms are diagnostic.
"""
from fractions import Fraction
from math import gcd, log2
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'output'
spec=importlib.util.spec_from_file_location('value_fiber',HERE/'full_value.py')
x=importlib.util.module_from_spec(spec)
spec.loader.exec_module(x)
c,b,t,p=x.c,x.b,x.t,x.p


def round_to_target(data, exponent, target):
    scale=1<<exponent
    raw=[scale*v for v in data['u']]
    residual=[Fraction(v)-scale*q for v,q in zip(raw,target)]
    balanced,coefficients=c.balance(residual,data['L'],data['gram'])
    correction=c.combine(coefficients,data['L'])
    lift=[v-w for v,w in zip(raw,correction)]
    x.need(all(v.denominator==1 if isinstance(v,Fraction) else True for v in lift), 'full rounded section integral')
    lift=list(map(int,lift))
    x.need([Fraction(v)-scale*q for v,q in zip(lift,target)]==balanced, 'exact inhomogeneous rounding error')
    x.need(x.dot(balanced,balanced)<=sum(data['gram'][1],Fraction(0))/4, 'whole Gram-Schmidt rounding error bound')
    x.need(all(x.dot(lift,row)==0 for row in zip(*data['columns'])), 'whole old head survives dyadic section')
    poly=t.image_row(lift,data['variables'],data['d'],data['s'])
    value=p.eval_poly(poly,data['C'])
    x.need(value==scale*data['delta'], 'exact dyadic value with no odd-part loss')
    primitive,content=p.primitive(poly)
    x.need(abs(p.eval_poly(primitive,data['C']))*content==abs(value), 'all original-image content paid')
    return lift,poly,primitive,content,balanced


def actual_section(seed,d,s,N):
    data=x.setup('actual',seed,d,s,N)
    exponents=[0,8,16,32,64,128]
    records=[]
    for h in exponents:
        lift,poly,primitive,content,error=round_to_target(data,h,data['perp'])
        squared=x.dot(lift,lift)
        scaled=squared/Fraction(1<<(2*h))
        residual=scaled-data['R2']
        x.need(residual>=0, 'orthogonal coefficient price is the real lower bound')
        x.need(residual<=sum(data['gram'][1],Fraction(0))/(4*(1<<(2*h))), 'uniform error decays at the exact dyadic rate')
        records.append(dict(exponent=h,lift=lift,image=poly,primitive=primitive,content=content,
                            scaled_squared=str(scaled),relative_error=str(residual/data['R2']),
                            coefficient_gain= p.v2(data['delta'])+h-0.5*log2(squared),
                            primitive_original_gain=(p.v2(p.eval_poly(primitive,data['C']))-log2(x.norm(primitive)))/d))
    return dict(seed=seed,d=d,s=s,N=N,delta=str(data['delta']),
                real_squared=str(data['R2']),phase_order_bits=int(__import__('functools').reduce(__import__('math').lcm,(v.denominator for v in data['phase']),1)).bit_length(),
                coefficient_gain_supremum=p.v2(data['delta'])-0.5*log2(data['R2']),
                cases=records)


def polynomial_section(seed,d,s,N):
    data=x.setup('actual',seed,d,s,N)
    K=data['K']
    images=[t.image_row(v,data['variables'],d,s) for v in K]
    hb,_=c.transformed_hnf(images,K)
    image,lifts=zip(*hb)
    x.need(len(image)==d+1, 'complete raw polynomial image has full real rank')
    C,delta=data['C'],data['delta']
    # Globally minimum real l1 image of evaluation delta at C>1.
    target_poly=[Fraction(0)]*d+[Fraction(delta,C**d)]
    coords=c.row_coordinates(target_poly,image)
    target=c.combine(coords,lifts)
    x.need(t.image_row(target,data['variables'],d,s)==target_poly, 'rational full-contact lift of optimal real image')
    # Root corrections retain the prescribed actual value but may change image.
    records=[]
    for h in [0,16,32,64,128,256]:
        lift,poly,primitive,content,error=round_to_target(data,h,target)
        raw_norm=x.norm(poly)
        scaled=Fraction(raw_norm,1<<h)
        optimum=Fraction(delta,C**d)
        x.need(scaled>=optimum, 'every integral image obeys the ordinary source ceiling')
        # Coefficient rounding is bounded independently of h; so is image error.
        err_poly=t.image_row(error,data['variables'],d,s)
        x.need(abs(scaled-optimum)<=x.norm(err_poly)/Fraction(1<<h), 'full image error paid without a second lift debit')
        x.need(content & (content-1)==0, 'pure binary value makes every primitive image content binary')
        primitive_value=abs(p.eval_poly(primitive,C))
        x.need(primitive_value<=x.norm(primitive)*C**d, 'primitive value integer ceiling')
        records.append(dict(exponent=h,raw_image=poly,primitive=primitive,content=content,
                            scaled_norm=str(scaled),relative_error=str((scaled-optimum)/optimum),
                            primitive_value=str(primitive_value),norm=x.norm(primitive),
                            gain=(p.v2(primitive_value)-log2(x.norm(primitive)))/d))
    return dict(seed=seed,C=C,d=d,s=s,N=N,delta=str(delta),real_image_optimum=str(Fraction(delta,C**d)),
                exact_gain_supremum_log2C=True,cases=records)


def main():
    OUT.mkdir(exist_ok=True)
    reports=[]
    for args in [(62,5,4,29),(27,5,4,29),(62,7,6,54)]:
        r=actual_section(*args)
        reports.append(r)
        print('COEFFICIENT',args,'limit',round(r['coefficient_gain_supremum'],6),
              'gains',[(v['exponent'],round(v['coefficient_gain'],6)) for v in r['cases']],flush=True)
    image_reports=[]
    for args in [(62,5,4,29),(27,5,4,29),(62,7,6,54)]:
        r=polynomial_section(*args)
        image_reports.append(r)
        print('IMAGE',args,'limit',round(log2(r['C']),6),
              'gains',[(v['exponent'],round(v['gain'],6)) for v in r['cases']],flush=True)
    (OUT/'dyadic_sections.json').write_text(json.dumps(dict(coefficient_sections=reports,image_sections=image_reports,checks=x.CHECKS,helper_checks=c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS),indent=2)+'\n')
    print('PASS',x.CHECKS,'direct checks',flush=True)


if __name__=='__main__':
    main()
