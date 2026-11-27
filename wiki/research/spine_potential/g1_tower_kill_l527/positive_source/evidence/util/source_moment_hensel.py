"""Local center branches and their fully paid rational reconstructions."""
import json
from fractions import Fraction as Q
from math import gcd, lcm, comb
from pathlib import Path
from flint import fmpq_mat, fmpz_mat
from source_moments import CHECKER, OUTPUT, ramp_nodes, burst_nodes, orbit_nodes, fq, val, certificate, check


def poly_for(rows,n,L,Y):
    theta=Q(2,3)
    moments=[sum((c*theta**((k+1)*s) for s,e,c in rows[:L]),Q(0)) for k in range(2*n+1)]
    A=fmpq_mat([[str(moments[i+j]) for j in range(n+1)] for i in range(n+1)])
    determinant=fq(A.det())
    inv=A.inv()
    B=[sum((determinant*fq(inv[i,k-i]) for i in range(max(0,k-n),min(n,k)+1)),Q(0)) for k in range(2*n+1)]
    G=[(Y+moments[0])*b for b in B]
    G[0]-=determinant
    den=lcm(*(x.denominator for x in G))
    check(den%2==1,'moment coefficient clearing is dyadically a unit')
    integers=[int(x*den) for x in G]
    content=gcd(*integers)
    return [v//content for v in integers],val(content,2),min(val(b,2) for b in B if b)


def evaluate(cs,x):
    y=0
    for c in reversed(cs):
        y=y*x+c
    return y


def substitute(cs,a,b):
    return [sum(cs[j]*comb(j,i)*a**(j-i)*b**i for j in range(i,len(cs))) for i in range(len(cs))]


def root_balls(cs,precision,reciprocal):
    # Every accepted disc is checked coefficientwise. Singular branches stay
    # as discs instead of enumerating all of their residues modulo 2^precision.
    stack=[(substitute(cs,0,2),0,1)] if reciprocal else [(cs,0,0)]
    accepted=[]
    while stack:
        poly,r,k=stack.pop()
        c=min(val(x,2) for x in poly if x)
        if c>=precision:
            check(all(x%2**precision==0 for x in substitute(cs,r,2**k)), 'whole accepted root disc satisfies its congruence')
            accepted.append((r,k))
            continue
        primitive=[x//2**c for x in poly]
        for bit in (0,1):
            if evaluate(primitive,bit)%2==0:
                stack.append((substitute(poly,bit,2),r+2**k*bit,k+1))
    return accepted


def cheap_rationals(a,m,even=False):
    basis=fmpz_mat([[m,0],[a,1]]).lll()
    out=set()
    for x in range(-4,5):
        for y in range(-4,5):
            A=x*int(basis[0,0])+y*int(basis[1,0])
            B=x*int(basis[0,1])+y*int(basis[1,1])
            if not B or B%2==0 or gcd(A,B)!=1 or (A-a*B)%m:
                continue
            if even and A%2:
                continue
            out.add(Q(A,B))
    return sorted(out,key=lambda z:max(abs(z.numerator),z.denominator))[:4]


def full_order(record,rows):
    a=Q(record['exact_image'][1]); b=Q(record['exact_image'][0])
    F=sum((c*Q(2,3)**s for s,e,c in rows[:-1]),Q(0))
    cap=rows[-1][0]+rows[-1][1]
    observed=val(a-b*F,2)
    return cap if observed is None else min(cap,observed)


branches=[]; records=[]
for name,rows,actual in [('ramp',ramp_nodes(55),None),('curved',burst_nodes(150),None),('seed27',orbit_nodes(27,100),28)]:
    cap=rows[-1][0]+rows[-1][1]
    F=sum((c*Q(2,3)**s for s,e,c in rows[:-1]),Q(0))
    Y=actual if actual is not None else (-F.numerator*pow(F.denominator,-1,2**cap))%(2**cap)
    for n in (1,2,3):
        for L in (n+1,2*n+2):
            cs,content,bfloor=poly_for(rows,n,L,Y)
            if actual is None:
                check(cap+bfloor-content>=64,'finite source fixes every normalized polynomial congruence being tested')
            for reciprocal in (False,True):
                coeff=list(reversed(cs)) if reciprocal else cs
                for k in (8,16,32,64):
                    balls=root_balls(coeff,k,reciprocal)
                    derivative=[i*coeff[i] for i in range(1,len(coeff))]
                    hensel=[(root,depth,val(evaluate(derivative,root),2)) for root,depth in balls]
                    branches.append(dict(name=name,n=n,L=L,reciprocal=reciprocal,k=k,balls=balls,roots=len(balls),derivative_orders=hensel,content_v2=content,source_stable_bits=cap+bfloor-content,stopped='no_roots' if not balls else None))
                    if not balls:
                        break
                    for root,depth in balls:
                        for x in cheap_rationals(root,2**depth,even=reciprocal):
                            if reciprocal and not x:
                                continue
                            center=1/x if reciprocal else x
                            rec=certificate(name,rows,n,L,center,seed=27 if actual else None)
                            extra=full_order(rec,rows)
                            check(extra>=rec['V'],'extended source preserves lower precision')
                            rec.update(hensel_bits=k,center_disc_bits=depth,reciprocal=reciprocal,full_precision=extra,
                                       full_gain_bits=extra-rec['height_bits'],center_height_bits=max(abs(center.numerator),center.denominator).bit_length())
                            records.append(rec)
    local=[r for r in records if r['name']==name]
    if local:
        best=max(local,key=lambda r:r['full_gain_bits'])
        print(json.dumps({k:v for k,v in best.items() if k not in ('exact_image','exact_actual_value')}),flush=True)
    print(name,'branch outcomes',[(r['n'],r['L'],r['reciprocal'],r['k'],r['roots']) for r in branches if r['name']==name and (r.get('stopped') or r['k']==64)],flush=True)
(OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(branches=branches,certificates=records),indent=2)+'\n')
print('PASS:',len(records),'paid local-center reconstructions;',len(branches),'explicit branch records')

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
