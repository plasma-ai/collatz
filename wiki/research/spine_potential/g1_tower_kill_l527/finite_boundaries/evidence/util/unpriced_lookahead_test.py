"""Finite arithmetic checks for the S-unit proof of unpriced-lookahead failure."""
from pathlib import Path
import json

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
CHECKS=0

def check(ok,label):
    global CHECKS
    CHECKS+=1
    if not ok: raise AssertionError(label)

def v3(n):
    n=abs(n)
    v=0
    while n%3==0:
        n//=3
        v+=1
    return v

def main():
    rows=[]
    for r in (2,3,4,6):
        for p in (3,5,9,17,33,65):
            M=(2**(p*r)-1)//(2**p-1)
            best=None
            witness=None
            for h in range(1,201):
                A=3**h
                value=A*M-1
                ns=[i for i in range(value.bit_length()) if (value>>i)&1]
                terms=[A*2**(r*p),-A,-2**p,1]
                terms += [-2**(n+p) for n in ns]
                terms += [2**n for n in ns]
                check(sum(terms)==0,'expanded fixed-term S-unit identity')
                check(terms[0]+terms[1]!=0,'the two three-bearing terms cannot cancel')
                for term in terms[2:]:
                    check(v3(terms[0])-v3(term)==h,'projective ternary exponent readout')
                if A<2**p-1:
                    check(value.bit_count()==(r-1)*A.bit_count()+(A-1).bit_count(),
                          'separated base-two block formula')
                    check(value.bit_count()>=2*r-1,'fixed multiplier separated-block lower bound')
                if best is None or len(ns)<best:
                    best,witness=len(ns),h
            rows.append({'r':r,'p':p,'minimum_over_h_1_to_200':best,
                         'witness':witness,'eventual_theorem_value':2*r-1})
    check((3**2*9-1).bit_count()==2,'small-period exception prevents a universal threshold claim')
    result={'checks':CHECKS,'rows':rows,
            'scope':'Finite h<=200 checks and the exact small-period exception only. No all-exponent minimum or effective eventual period threshold is inferred. The all-exponent theorem uses the written minimal-subsum projective-finiteness argument.'}
    (BASE/'unpriced_lookahead_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':CHECKS,'families':len(rows),'exceptions':[r for r in rows if r['minimum_over_h_1_to_200']<r['eventual_theorem_value']]}))

if __name__=='__main__': main()
