"""Dyadic phase amortization under the complete old binary-value guard."""
from pathlib import Path
import importlib.util
from fractions import Fraction
from math import gcd, log2
import json

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
spec=importlib.util.spec_from_file_location('dyadic_value',HERE/'dyadic_sections.py')
y=importlib.util.module_from_spec(spec)
spec.loader.exec_module(y)
x,c,b,t,p=y.x,y.c,y.b,y.t,y.p


def trial(seed,d,s,N):
    data=x.setup('actual',seed,d,s,N)
    _,_,variables,columns=b.blocks(d-1,s,N+2,'actual',seed)
    old=b.kernel([v[:N] for v in columns],N)
    old_values=[p.eval_poly(t.image_row(v,variables,d-1,s),seed+1) for v in old]
    olddelta=gcd(*old_values)
    delta=data['delta']
    x.need(olddelta%delta==0,'complete old-value ideal embeds in the new one')
    oldnu,newnu=p.v2(olddelta),p.v2(delta)
    width=oldnu-newnu
    x.need(width>=0,'old binary value order does not fall below new')
    modulus=1<<oldnu
    rows=[]
    for h in range(width+3):
        lift,poly,primitive,content,error=y.round_to_target(data,h,data['perp'])
        value=p.eval_poly(poly,seed+1)
        char=value%modulus
        x.need((char!=0)==(h<width),'exact binary boundary-survival window')
        x.need(value!=0,'lost boundary guard is not loss of the actual nonzero value')
        squared=x.dot(lift,lift)
        rel=Fraction(squared,1<<(2*h))/data['R2']-1
        x.need(rel>=0,'finite dyadic lift retains the real lower price')
        rows.append(dict(exponent=h,character=str(char),new_class=char!=0,lift=lift,
                         coefficient_l1=x.norm(lift),relative_squared_error=str(rel),
                         euclidean_gain=newnu+h-0.5*log2(squared)))
    survivors=[r for r in rows if r['new_class']]
    # Real L2 price provides a finite complete q cutoff for beating a supplied
    # surviving dyadic witness. This is a reduction, not a CVP enumeration.
    cutoff=None
    odd_cutoff=None
    if survivors:
        best=max(survivors,key=lambda r:Fraction(1<<(2*r['exponent']),x.dot(r['lift'],r['lift'])))
        M2=Fraction(x.dot(best['lift'],best['lift']),1<<(2*best['exponent']))
        bound2=Fraction(1<<(2*(width-1)))*M2/data['R2']
        cutoff=__import__('math').isqrt(bound2.numerator//bound2.denominator)
        x.need(cutoff**2<=bound2<(cutoff+1)**2,'complete integer cutoff for any better guarded value multiple')
        odd_bound2=M2/data['R2']
        odd_cutoff=__import__('math').isqrt(odd_bound2.numerator//odd_bound2.denominator)
        if odd_cutoff%2==0:
            odd_cutoff-=1
        x.need(odd_cutoff**2<=odd_bound2<(odd_cutoff+2)**2,'exact odd-part cutoff for any better guarded value multiple')
    result=dict(seed=seed,d=d,s=s,N=N,old_delta=str(olddelta),new_delta=str(delta),binary_window=width,
                raw_value_quotient=str(olddelta//delta),phase_order_bits=__import__('functools').reduce(__import__('math').lcm,(q.denominator for q in data['phase']),1).bit_length(),
                better_value_multiple_cutoff=cutoff,better_odd_part_cutoff=odd_cutoff,
                possible_improving_positive_values=width*((odd_cutoff+1)//2) if odd_cutoff else 0,cases=rows)
    print('WINDOW',seed,d,s,N,'width',width,'surviving gains',[(r['exponent'],round(r['euclidean_gain'],6)) for r in survivors],
          'q cutoff',cutoff,flush=True)
    return result


def main():
    OUT.mkdir(exist_ok=True)
    answers=[]
    for args in [(62,5,4,29),(27,5,4,29),(62,7,6,54),(27,7,6,62)]:
        answers.append(trial(*args))
        (OUT/'boundary_window.json').write_text(json.dumps(dict(cases=answers,checks=x.CHECKS,helper_checks=c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS),indent=2)+'\n')
    print('PASS',x.CHECKS,'direct checks',flush=True)


if __name__=='__main__':
    main()
