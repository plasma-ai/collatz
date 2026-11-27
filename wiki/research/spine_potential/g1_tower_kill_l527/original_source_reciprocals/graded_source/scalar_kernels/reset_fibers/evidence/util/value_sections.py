"""Exact finite minimum in a whole scalar-value lattice.

Balanced base-C digits minimize l1 at a fixed integer value. A finite value
bound then proves the minimum over a complete nonzero value layer, when the
entire contact image is the scalar evaluation lattice. This is a control of
the proposed constructor, not an H1 supplier.
"""
from functools import lru_cache
from pathlib import Path
import importlib.util
import json

from flint import fmpz_mat

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
spec=importlib.util.spec_from_file_location('constructor',HERE/'boundary_constructor.py')
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
a,b,t,p=c.a,c.b,c.t,c.p
CHECKS=0
from tools import Checker, evidence_parser
CHECKER=Checker(quiet=True)


def need(ok,message):
    global CHECKS
    CHECKS+=1
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


@lru_cache(None)
def minimum_digits(value,C,D):
    if D==0:
        return (value,)
    r=value%C
    digits=[r] if 2*r<C else [r-C] if 2*r>C else [r,r-C]
    choices=[]
    for digit in digits:
        tail=minimum_digits((value-digit)//C,C,D-1)
        choices.append((digit,)+tail)
    return min(choices,key=lambda v:(sum(map(abs,v)),v))


def minimum_value_layer(image,C,nu,old_nu=None):
    D=len(image)-1
    index=abs(int(fmpz_mat(image).det()))
    pure=index==2**nu
    need(all(p.eval_poly(v,C)%(2**nu)==0 for v in image),'whole image lies in its scalar value congruence')
    candidate=list(minimum_digits(2**nu,C,D))
    need(p.eval_poly(candidate,C)==2**nu,'balanced digits preserve the exact first value')
    present=b.member(candidate,image)
    if not present:
        return dict(pure_scalar=pure,first_balanced_present=False)
    B=sum(map(abs,candidate))
    limit=B*C**D//2**nu
    need(limit<=10000,'exact finite value enumeration stays inside its stated small domain')
    minima=[]
    for m in range(1,limit+1):
        if old_nu is not None and m%(2**(old_nu-nu))==0:
            continue
        digits=list(minimum_digits(m*2**nu,C,D))
        norm=sum(map(abs,digits))
        need(p.eval_poly(digits,C)==m*2**nu,'complete finite value bound preserves each exact value')
        if pure:
            need(b.member(digits,image),'every canonical section belongs to the complete scalar lattice')
        minima.append(dict(multiplier=m,norm=norm,polynomial=digits,present=b.member(digits,image)))
    best=min(minima,key=lambda r:r['norm'])
    exact=best['present']
    need(best['norm']<=B,'minimum no worse than retained exact-value section')
    return dict(pure_scalar=pure,first_balanced_present=True,fixed_value_norm=B,
                fixed_value_polynomial=candidate,finite_multiplier_bound=limit,
                minimum_norm=best['norm'],minimum_polynomial=best['polynomial'],
                minimum_multiplier=best['multiplier'],minimum_exact=exact,
                candidates=minima)


def fixture(seed,d,s,N,old_nu=None):
    _,gs,variables,columns=b.blocks(d,s,N+2,'actual',seed)
    kernel=b.kernel([v[:N] for v in columns],N)
    raw=b.hnf([t.image_row(v,variables,d,s) for v in kernel],d+1)
    image=b.odd_image(raw,d+1)
    C=seed+1
    jd=a.jets(image,C)
    nu=jd['exponents'][0]
    result=minimum_value_layer(image,C,nu,old_nu)
    result.update(C=C,d=d,s=s,N=N,nu=nu,jets=jd)
    if result.get('minimum_exact'):
        poly=result['minimum_polynomial']
        result['integral_lift']=c.image_lift(poly,kernel,variables,d,s)
        primitive,content=p.primitive(poly)
        result['primitive_polynomial']=primitive
        result['content']=str(content)
        result['precision_after_content']=p.v2(p.eval_poly(primitive,C))
        result['primitive_norm']=sum(map(abs,primitive))
    return result


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    results=[]
    for args in [(62,5,4,29,39),(62,6,6,45,None),(62,7,7,55,None),
                 (27,7,6,62,81),(27,6,6,45,None),(27,7,7,55,None)]:
        result=fixture(*args)
        results.append(result)
        print(json.dumps({k:result.get(k) for k in ('C','d','s','N','nu','pure_scalar','fixed_value_norm','minimum_norm','minimum_multiplier','finite_multiplier_bound','minimum_exact')}),flush=True)
        (OUT/'value_sections.json').write_text(json.dumps(dict(cases=results,checks=CHECKS),indent=2)+'\n')
    print('PASS',CHECKS,'direct checks;',c.CHECKS+a.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS,'helper checks',flush=True)


if __name__=='__main__':
    main()
