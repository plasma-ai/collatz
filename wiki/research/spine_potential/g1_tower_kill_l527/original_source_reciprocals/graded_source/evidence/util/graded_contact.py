"""Unequal coefficient degrees: a first test of an arithmetic grading repair."""
import json
from fractions import Fraction as F
from math import gcd,lcm,log2
from pathlib import Path
from flint import fmpz_poly
import native_contact as nc
from nonlinear_contact import nullspace,guarded

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
p=nc.p


def trial(a,degrees):
    target=sum(d+1 for d in degrees)-2
    u,aa,bb,gg=p.setup(a+target+4)
    cs=[p.q4**p.h.choose2(j)*gg[a+j] for j in range(target+2)]
    powers=[[F(1)]+[F(0)]*(len(cs)-1),cs,p.mul(cs,cs)[:len(cs)]]
    columns=[(d,j) for d,n in enumerate(degrees) for j in range(n+1)]
    rows=[[powers[d][k-j] if k>=j else F(0) for d,j in columns]
          for k in range(target)]
    ker,rank=nullspace(rows)
    w=p.q4**a;up=[[F(1)],u[a],p.mul(u[a],u[a])]
    out=[]
    for vector in ker:
        poly=[F(0)]*3
        for v,(d,j) in zip(vector,columns):
            coef=v*w**j*(-1)**d
            for i,x in enumerate(up[d]):poly[i]+=coef*x
        while len(poly)>1 and not poly[-1]:poly.pop()
        den=lcm(*(x.denominator for x in poly));raw=[int(x*den) for x in poly]
        content=gcd(*raw)
        if not content:out.append(dict(zero_image=True));continue
        pp=[x//content for x in raw]
        if pp[-1]<0:pp=[-x for x in pp]
        h=sum(map(abs,pp));prec=max(h.bit_length()+128,256)
        xi,terms=p.fast_source('thue',prec);value=int(fmpz_poly(pp)(xi)%(1<<prec))
        nc.check(bool(value),'graded source value decided')
        v=nc.valuation(value,2);guard,roots=guarded(pp)
        out.append(dict(polynomial=list(map(str,pp)),degree=len(pp)-1,V=v,
                        norm_bits=h.bit_length(),gain=(v-log2(h))/(len(pp)-1),
                        guard=guard,positive_roots=roots,source_precision=prec))
    if len(out)==2 and all('polynomial' in r for r in out):
        resultant=fmpz_poly(list(map(int,out[0]['polynomial']))).resultant(
            fmpz_poly(list(map(int,out[1]['polynomial']))))
    else:resultant=0
    result=dict(start=a,degrees=degrees,target=target,rank=rank,
                kernel_dimension=len(ker),resultant_nonzero=bool(resultant),outputs=out)
    print(json.dumps({**{k:v for k,v in result.items() if k!='outputs'},
                     'outputs':[{k:v for k,v in r.items() if k!='polynomial'}
                                for r in out]}),flush=True)
    return result


if __name__=='__main__':
    rows=[]
    for n0 in range(7):
        for n1 in range(7-n0):
            rows.append(trial(1,[n0,n1,6-n0-n1]))
            (HERE/'graded_contact.json').write_text(json.dumps(
                dict(checks=nc.CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',nc.CHECKS,flush=True)
