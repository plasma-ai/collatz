"""Exact native-Pade identity and independent literal-word price replay."""
import json
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from flint import fmpq_mat,fmpz,fmpz_poly
import native_contact as nc

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
p=nc.p


def det(rows):
    return nc.frac(fmpq_mat([[nc.fmp(x) for x in row] for row in rows]).det())


def literal_source(precision):
    mod=fmpz(2)**precision
    a=fmpz(19);odds=3;clock=4;k=0
    while clock<precision:
        d=7+5*k+(k.bit_count()%2);m=5+k
        a=(pow(fmpz(3),d,mod)*a+(fmpz(2)**clock)
           *(fmpz(3)**d-fmpz(2)**d))%mod
        odds+=d;clock+=d+1
        carry=23*(fmpz(32)**m-fmpz(27)**m)//5
        a=(pow(fmpz(27),m,mod)*a+(fmpz(2)**clock)*carry)%mod
        odds+=3*m;clock+=5*m;k+=1
    return int(-a*pow(fmpz(3),-odds,mod)%mod)


def identities():
    delta=-p.h.c0/p.h.c1
    nc.check(0<delta<F(1,2),'complete paired negative node bound')
    nc.check(p.h.z1>delta*p.h.z0,'remaining paired mode is positive')
    nc.check(p.h.r*(1-delta)>F(1,3),'uniform normalized lower bound')
    nc.check(1+p.h.r*p.h.z1<2,'uniform normalized upper bound')
    s=p.h.q**2
    nc.check(4*s/(1-s)<F(1,3),'all-order strict diagonal dominance')
    rows=json.loads((HERE/'native_contact.json').read_text())['rows']
    for row in rows:
        a,n=row['start'],row['n'];w=p.q4**a
        u,_,_,gg=p.setup(a+2*n+5)
        cs=[p.q4**p.h.choose2(j)*gg[a+j] for j in range(2*n+3)]
        q,r,_=nc.pade(cs,n)
        ts=[w**j*x for j,x in enumerate(cs)]
        hdet=det([[ts[i+j] for j in range(n)] for i in range(n)])
        nc.check(bool(hdet),'native Hankel full rank')
        for X in (0,1,7):
            base=p.val(u[a],F(X))
            sums=[base]
            for t in ts:sums.append(sums[-1]+t)
            left=det([[sums[i+j] for j in range(n+1)] for i in range(n+1)])
            right=(-1)**n*hdet*(p.val(q,w)*base+p.val(r,w))
            nc.check(left==right,'exact complete-head determinant identity')
    return len(rows)


def prices():
    count=0;seen=set()
    for stem,key in [('native_contact','pair'),('nonlinear_contact','outputs'),
                     ('graded_contact','outputs')]:
        for row in json.loads((HERE/(stem+'.json')).read_text())['rows']:
            for item in row[key]:
                pp=tuple(map(int,item['polynomial']))
                if pp in seen:continue
                seen.add(pp);precision=item['V']+109
                xi=literal_source(precision)
                nc.check(xi==p.fast_source('thue',precision)[0],
                         'independent literal parity source')
                value=int(fmpz_poly(list(pp))(xi)%(1<<precision))
                nc.check(value and nc.valuation(value,2)==item['V'],
                         'exact source valuation at fresh precision')
                norm=sum(map(abs,pp))
                nc.check(gcd(*pp)==1,'complete original primitive content')
                nc.check(norm.bit_length()==item['norm_bits'],
                         'complete original coefficient norm')
                nc.check(norm>2**item['V'],'finite failure is exact, not a decimal')
                count+=1
    return count


if __name__=='__main__':
    n=identities();count=prices()
    result=dict(checks=nc.CHECKS,identity_cases=n,distinct_replayed_polynomials=count)
    (HERE/'identity_and_replay.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
