"""Exact two-row inverse phase price on the C=2,T crossing family."""
from closed_source_tests import OUT, require
from itertools import product
import json

KAPPA=(210,126,0)
HEIGHT=(2,3,4)


def main():
    rows=[]
    allowed=set()
    for p,q in product(range(3),repeat=2):
        h=min(HEIGHT[p],HEIGHT[q])
        period=3**h
        modulus=3**(h+2)
        A=1120-3*KAPPA[p]
        B=1120+3*KAPPA[q]
        residues=[m for m in range(period)
                  if (A*pow(2,24*m+3,modulus)+B)%modulus==0]
        require(len(residues)==1,'unique ternary class')
        residue=residues[0]
        allowed.update(m for m in range(81) if m%period==residue)
        rows.append(dict(p=p,q=q,h=h,A=A,B=B,m_modulus=period,m_residue=residue))
    excluded=sorted(set(range(81))-allowed)
    # Every initial ternary class is represented with e>=27. Explicit graph
    # replay checks that exclusion by the phase price has a finite past.
    from closed_source_tests import component
    checks=[]
    for m0 in excluded:
        m=m0+81
        e=24*m+3
        L=(3*2**e-143)//17
        z,_=component((e,L,0,0),True)
        require(z['complete'] and not z['boundaries'],'phase exclusion replay')
        checks.append(z['max_depth'])
    result=dict(rows=rows,allowed_mod81=sorted(allowed),excluded_mod81=excluded,
                excluded_count=len(excluded),max_excluded_depth=max(checks))
    (OUT/'past_phase_cover.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
