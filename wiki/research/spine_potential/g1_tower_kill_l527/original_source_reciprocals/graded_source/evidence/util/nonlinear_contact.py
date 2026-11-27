"""Hermite-Pade repair using the complete native source and its powers."""
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path

from flint import fmpq_mat, fmpz_poly
import native_contact as nc

p = nc.p
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
sys.path.insert(0,str(nc.SOURCE_UTIL))
from guarded_pair_lattice import guarded


def nullspace(rows):
    mat=fmpq_mat([[nc.fmp(x) for x in row] for row in rows])
    rr,rank=mat.rref()
    piv=[next(j for j in range(rr.ncols()) if rr[i,j]) for i in range(rank)]
    free=[j for j in range(rr.ncols()) if j not in piv]
    basis=[]
    for j in free:
        v=[F(0)]*rr.ncols(); v[j]=F(1)
        for i,col in enumerate(piv):v[col]=-nc.frac(rr[i,j])
        nc.check(all(sum(x*y for x,y in zip(row,v))==0 for row in rows),
                 'complete coefficient kernel')
        basis.append(v)
    return basis,rank


def trial(a,n,degree=2):
    target=(degree+1)*(n+1)-2
    u,aa,bb,gg=p.setup(a+target+5)
    cs=[p.q4**p.h.choose2(j)*gg[a+j] for j in range(target+4)]
    powers=[[F(1)]+[F(0)]*(len(cs)-1),cs]
    for d in range(2,degree+1):powers.append(p.mul(powers[-1],cs)[:len(cs)])
    # q0 is the negative low part; high constraints determine q1,...,q_degree.
    columns=[(d,j) for d in range(1,degree+1) for j in range(n+1)]
    rows=[[powers[d][k-j] if k>=j else F(0) for d,j in columns]
          for k in range(n+1,target)]
    ker,rank=nullspace(rows)
    outputs=[];forms=[]
    w=p.q4**a
    for vector in ker:
        qs=[[F(0)]*(n+1) for _ in range(degree+1)]
        for value,(d,j) in zip(vector,columns):qs[d][j]=value
        combined=[sum(qs[d][j]*powers[d][k-j]
                      for d in range(1,degree+1) for j in range(min(n,k)+1))
                  for k in range(target)]
        qs[0]=[-x for x in combined[:n+1]]
        nc.check(all(not x for x in combined[n+1:]),'full nonlinear contact')
        poly=[F(0)]*(degree+1);up=[F(1)]
        for d in range(degree+1):
            coef=p.val(qs[d],w)*(-1)**d
            for j,x in enumerate(up):poly[j]+=coef*x
            up=p.mul(up,u[a])
        while len(poly)>1 and not poly[-1]:poly.pop()
        den=lcm(*(x.denominator for x in poly))
        raw=[int(x*den) for x in poly];g=gcd(*raw)
        if not g:
            outputs.append(dict(zero_image=True));continue
        pp=[x//g for x in raw]
        if pp[-1]<0:pp=[-x for x in pp]
        norm=sum(map(abs,pp));prec=max(norm.bit_length()+128,256)
        xi,terms=p.fast_source('thue',prec)
        ev=int(fmpz_poly(pp)(xi)%(1<<prec))
        nc.check(bool(ev),'nonlinear actual value decided')
        v=nc.valuation(ev,2);guard,roots=guarded(pp)
        out=dict(polynomial=list(map(str,pp)),degree=len(pp)-1,V=v,
                 norm_bits=norm.bit_length(),gain=(v-log2(norm))/(len(pp)-1),
                 guard=guard,positive_roots=roots,source_precision=prec,
                 source_terms=terms)
        forms.append(fmpz_poly(pp));outputs.append(out)
    resultant=int(forms[0].resultant(forms[1])) if len(forms)>=2 else 0
    result=dict(start=a,n=n,degree=degree,target=target,rank=rank,
                kernel_dimension=len(ker),resultant_nonzero=bool(resultant),
                resultant_bits=abs(resultant).bit_length(),outputs=outputs)
    print(json.dumps({**{k:v for k,v in result.items() if k!='outputs'},
                     'outputs':[{k:v for k,v in x.items() if k!='polynomial'}
                                for x in outputs]}),flush=True)
    return result


def main():
    cases=[(a,n,d) for d in (2,3) for a in (0,1,4) for n in (1,2,4,6)]
    rows=[]
    for a,n,d in cases:
        rows.append(trial(a,n,d))
        (HERE/'nonlinear_contact.json').write_text(json.dumps(
            dict(checks=nc.CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',nc.CHECKS,flush=True)


if __name__=='__main__':main()
