"""Full actual-value fibers, including every polynomial-root correction.

Exploratory author calculation. Finite positive sources are controls, not H1
orbits. Every integer kernel and quotient retains the entire coefficient set.
"""
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path
import importlib.util
import json
import time

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'output'
UTIL = HERE.parents[2] / 'evidence/util/boundary_constructor.py'
spec = importlib.util.spec_from_file_location('value_constructor', UTIL)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
b, t, p = c.b, c.t, c.p
CHECKS = 0


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ArithmeticError(message)


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def frac(x):
    return Fraction(str(x))


def ceilfrac(q):
    return -((-q.numerator)//q.denominator)


def norm(v):
    return sum(map(abs, v))


def setup(kind, seed, d, s, N, precision=256):
    _, gs, variables, columns = b.blocks(d,s,N+2,kind,seed)
    columns = [v[:N] for v in columns]
    K = b.kernel(columns,N)
    images = [t.image_row(v,variables,d,s) for v in K]
    C = seed+1 if kind=='actual' else p.source_residue(precision,kind)
    values = [p.eval_poly(v,C) for v in images]
    delta = gcd(*values)
    need(delta > 0, 'nonzero complete value ideal')
    hb, zeros = c.transformed_hnf([[v] for v in values],K)
    need(len(hb)==1 and hb[0][0]==[delta], 'entire integer value quotient')
    u = hb[0][1]
    L = c.lll_basis([v for _,v in zeros])
    need(len(L)==len(K)-1, 'entire actual-root coefficient kernel')
    need(all(p.eval_poly(t.image_row(v,variables,d,s),C)==0 for v in L), 'all correction directions are actual roots')
    need(all(dot(v,row)==0 for v in L for row in zip(*columns)), 'all full contact rows retained')
    if L:
        G = fmpz_mat(L)*fmpz_mat(L).transpose()
        inv = G.inv()
        duals = [[sum(frac(inv[i,j])*L[j][k] for j in range(len(L))) for k in range(len(u))] for i in range(len(L))]
        need(all(dot(v,row)==int(i==j) for i,v in enumerate(duals) for j,row in enumerate(L)), 'whole-root dual basis is exact')
        phase = [dot(v,u) for v in duals]
        parallel = c.combine(phase,L)
    else:
        duals,phase = [],[]
        parallel = [0]*len(u)
    perp = [x-y for x,y in zip(u,parallel)]
    need(all(dot(perp,v)==0 for v in L), 'exact real perpendicular projection')
    need(all(dot(perp,row)==0 for row in zip(*columns)), 'perpendicular projection keeps full contact')
    need(p.eval_poly(t.image_row(perp,variables,d,s),C)==delta, 'perpendicular projection keeps the actual value')
    R2 = dot(perp,perp)
    need(R2>0, 'primitive value has positive real price')
    # The projected evaluation covector q=delta*perp/R2 is intrinsic.
    q = [delta*x/R2 for x in perp]
    need(all(dot(q,v)==vv for v,vv in zip(K,values)), 'intrinsic evaluation covector on the full contact span')
    need(dot(q,q)*R2==delta*delta, 'exact real primitive-value price')
    return dict(kind=kind,seed=seed,d=d,s=s,N=N,C=C,variables=variables,columns=columns,K=K,L=L,u=u,duals=duals,phase=phase,perp=perp,R2=R2,delta=delta,gram=c.gram_schmidt(L) if L else None)


def one_value(data,multiple):
    u = [multiple*x for x in data['u']]
    lift,_ = c.balance(u,data['L'],data['gram'])
    poly = t.image_row(lift,data['variables'],data['d'],data['s'])
    C,delta=data['C'],data['delta']
    need(p.eval_poly(poly,C)==multiple*delta, 'full value kept after root correction')
    need(all(dot(lift,row)==0 for row in zip(*data['columns'])), 'every original coefficient equation')
    certificates=[]
    for dual in data['duals']:
        pairing=dot(dual,lift)
        rem=pairing-pairing.numerator//pairing.denominator
        dist=min(rem,1-rem)
        denominator=max(map(abs,dual))
        certificates.append((dist/denominator,dual,pairing))
    best=max(certificates,key=lambda r:r[0]) if certificates else (Fraction(0),[],Fraction(0))
    perp=[multiple*x for x in data['perp']]
    real_lower=dot(perp,perp)/max(map(abs,perp))
    lower=ceilfrac(max(real_lower,best[0]))
    need(lower<=norm(lift), 'certified complete-value lower bound versus upper lift')
    primitive,content=p.primitive(poly)
    need(abs(p.eval_poly(primitive,C))*content==multiple*delta, 'complete primitive content retained, up to the recorded primitive sign')
    return dict(multiple=multiple,lift=lift,polynomial=poly,primitive=primitive,content=content,value=str(multiple*delta),
                value_order=p.v2(multiple*delta),upper_l1=norm(lift),lower_l1=lower,
                perpendicular_squared=str(multiple*multiple*data['R2']),real_l1_lower=str(real_lower),
                modular_l1_lower=str(best[0]),dual=[str(x) for x in best[1]],dual_pairing=str(best[2]),
                primitive_norm=norm(primitive),primitive_order=p.v2(multiple*delta)-p.v2(content))


def trial(kind,seed,d,s,N,multiples):
    start=time.monotonic()
    data=setup(kind,seed,d,s,N)
    records=[one_value(data,v) for v in multiples]
    answer={k:data[k] for k in ('kind','seed','d','s','N')}
    answer.update(C=str(data['C']),delta=str(data['delta']),kernel_rank=len(data['K']),root_rank=len(data['L']),
                  perpendicular_squared=str(data['R2']),phase_order=str(lcm(*(v.denominator for v in data['phase']))),
                  root_basis=data['L'],primitive_lift=data['u'],cases=records,seconds=round(time.monotonic()-start,3))
    print(json.dumps({k:answer[k] for k in ('kind','seed','d','s','N','kernel_rank','root_rank','seconds')} | {'prices':[(v['multiple'],v['lower_l1'],v['upper_l1']) for v in records]}),flush=True)
    return answer


def main():
    OUT.mkdir(exist_ok=True)
    cases=[('actual',62,5,4,29,[1,2,3,4,8]),('actual',27,5,4,29,[1,2,3,4,8]),
           ('actual',62,7,6,54,[1,2,3,4,8])]
    reports=[]
    for args in cases:
        reports.append(trial(*args))
        (OUT/'full_value.json').write_text(json.dumps(dict(cases=reports,checks=CHECKS,helper_checks=c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS),indent=2)+'\n')
    print('PASS',CHECKS,'direct checks',flush=True)


if __name__=='__main__':
    main()
