"""Bounded inverse quadratic equations on the retained prime rational source."""
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from word_controls import rational_cycle,need


def rstep(x):
    z=3*x+1
    need(z>0 and z.denominator%2,'positive odd denominator')
    e=(z.numerator&-z.numerator).bit_length()-1
    return z/2**e,e


def main():
    w=[1]*12+[2,3,7]
    xs=rational_cycle(w)
    rows=[]
    rejections=[]
    counts=Counter()
    for i,X in enumerate(xs):
        e=w[i]
        S=e+w[(i+1)%len(w)]
        Z=xs[(i+2)%len(w)]
        for U in range(2,25):
            h=Fraction(2)**(U-S)
            for c in range(-32,33,2):
                if 3*abs(c)>2*X:
                    continue
                P=X-c
                if P<9:
                    continue
                for cp in range(-32,33,2):
                    if 3*abs(cp)>2*Z:
                        continue
                    counts['constraints']+=1
                    total=(9*(h-1)*X+9*c+h*(3+2**e)-1-2**U*cp)/3
                    disc=total*total-4*P
                    if disc<0:
                        continue
                    an,ad=isqrt(disc.numerator),isqrt(disc.denominator)
                    if an*an!=disc.numerator or ad*ad!=disc.denominator:
                        continue
                    counts['rational_discriminants']+=1
                    root=Fraction(an,ad)
                    a,b=(total-root)/2,(total+root)/2
                    if min(a,b)<3:
                        counts['factor_height_rejection']+=1
                        if len(rejections)<4:
                            rejections.append(dict(i=i,U=U,c=c,cp=cp,a=str(a),b=str(b),reason='factor_height'))
                        continue
                    if any(x.numerator%2==0 or x.denominator%6 not in (1,5) for x in (a,b)):
                        counts['parity_or_denominator_rejection']+=1
                        continue
                    ap,u=rstep(a)
                    bp,v=rstep(b)
                    if u+v!=U:
                        counts['literal_clock_rejection']+=1
                        continue
                    need(a*b+c==X and ap*bp+cp==Z,'literal quadratic source and target rows')
                    counts['admitted_rows']+=1
                    aa,bb,phase=a,b,i
                    path=[]
                    seen=set()
                    status='cap'
                    for _ in range(300):
                        cc=xs[phase]-aa*bb
                        if (min(aa,bb)<3 or cc.denominator!=1 or cc.numerator%2 or
                            abs(cc)>32 or 3*abs(cc)>2*xs[phase]):
                            status='offset_or_factor_guard'
                            break
                        key=(phase,aa,bb)
                        if key in seen:
                            status='closed'
                            break
                        seen.add(key)
                        path.append(dict(i=phase,a=str(aa),b=str(bb),c=str(cc)))
                        aa=rstep(aa)[0]
                        bb=rstep(bb)[0]
                        phase=(phase+2)%len(w)
                    rows.append(dict(i=i,U=U,c=c,cp=cp,a=str(a),b=str(b),
                                     status=status,path=path))
    return dict(word=w,offset_bound=32,target_clock_max=24,
                counts=dict(counts),rows=rows,rejections=rejections)


if __name__=='__main__':
    out=main()
    (OUT/'unclocked_rational.json').write_text(json.dumps(out,indent=2)+'\n')
    print('SUMMARY',out['counts'],dict(Counter(r['status'] for r in out['rows'])),flush=True)
    print('EXAMPLES',json.dumps(out['rows'][:3]),flush=True)
