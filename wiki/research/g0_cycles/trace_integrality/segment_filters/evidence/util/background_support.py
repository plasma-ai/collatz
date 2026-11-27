"""Exact constant-term test for singular denominators of background multipliers.

If an irreducible monic f divides Y^K-2^A, every root has modulus
2^(A/K), hence abs(f(0))=2^(A*deg(f)/K). The constant term must be a
power of two, and its exponent fixes the only possible source density.
"""

from checks import require
from pathlib import Path
import json
import sympy as sp
from segment_checks import Z, polynomial

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def inspect(poly):
    content,factors=sp.factor_list(poly.as_expr(),Z)
    rows=[]
    for f,mult in factors:
        fp=sp.Poly(f,Z)
        constant=abs(int(fp.TC()))
        leading=abs(int(fp.LC()))
        degree=int(fp.degree())
        power_two=bool(constant and constant&(constant-1)==0)
        s=constant.bit_length()-1 if power_two else None
        possible=bool(leading==1 and power_two and 3**degree<2**s<4**degree)
        rows.append(dict(factor=str(f),multiplicity=int(mult),degree=degree,
                         leading=leading,constant=constant,
                         power_two=power_two,exponent=s,
                         possible_positive_ordinary_density=possible))
    return dict(content=str(content),factors=rows,
                unit_for_every_ordinary_density=not any(x['possible_positive_ordinary_density'] for x in rows))


def main():
    out=[]
    for k,a in ((2,3),(5,8),(12,19),(41,65)):
        B=[((j+1)*a)//k-(j*a)//k for j in range(k)]
        rB=polynomial(B).as_expr()
        dB=2**a-Z**k
        for C in ([2],[2,2],[3]):
            phi=sp.Poly(dB*polynomial(C).as_expr()-rB*(2**sum(C)-Z**len(C)),Z)
            row=dict(k=k,a=a,background=B,core=C,phi=str(phi.as_expr()),**inspect(phi))
            out.append(row)
            print(k,a,C,'unit for ordinary strip',row['unit_for_every_ordinary_density'],
                  [(f['degree'],f['constant'],f['possible_positive_ordinary_density']) for f in row['factors']],flush=True)
    (ROOT/'background_support.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
