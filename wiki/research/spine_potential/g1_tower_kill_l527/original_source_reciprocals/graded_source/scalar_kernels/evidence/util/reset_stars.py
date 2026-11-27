"""Growing reset-star repair, with complete original head and source price."""
import json
from fractions import Fraction as Q
from math import gcd, log2
from pathlib import Path
from reset_cores import need, source, primitive, polynomial, interval_core, R, residue, v2
import reset_cores as core

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def star_pair(n,b):
    # Unit ramp. All gaps in these later windows exceed n-1.
    indices=[k for k in range(n) if R(k)<n and k>0]
    need(indices and b>=n,'nonempty early reset support and separated late windows')
    smax=R(indices[-1]); kmax=indices[-1]
    D=R(b+smax)+b-kmax
    # U_l=3^R_l * S_(R_l), complete original prefix.
    U=[]; value=0; prev=0
    for l in range(b+smax+1):
        value=3**(R(l)-prev)*value+(1<<(l+R(l)))
        U.append(value); prev=R(l)
    A=B=1<<D
    for k in indices:
        s=R(k)
        Ds=R(b+s)+b-k
        A-=(1<<(D-Ds))*3**(R(b+s)-s)
        B-=(1<<(D-Ds))*3**(b+1)*U[b+s-1]
    g=gcd(A,B)
    need(g%6 not in (0,2,3,4),'star content has no factor two or three')
    need(A<0 and B<0,'unit-ramp star has a positive-source nonroot guard')
    A,B=-A//g,-B//g
    blocks=[(1,k+2) for k in range(b+smax+100)]
    bits=D+3*b+4*n+100
    rho=residue(blocks,bits)
    value=(A*rho+B)%(1<<bits)
    need(value!=0,'star source precision is exact, not capped')
    e=v2(value)
    need((1<<e)<A+B,'tested complete star gain is negative by exact integer comparison')
    if n<=16:
        I=list(range(n)); J=[0]+[R(b+j)-j for j in range(1,n)]
        cs,rs=source(blocks,max(I)+max(J))
        raw,prim=polynomial(cs,I,J)
        need(prim==(A,B),'closed star equals the primitive complete determinant')
        # Independent arrowhead extraction after row differences.
        y=[c*Q(2,3)**i for i,c in enumerate(cs)]
        sums=[]; total=Q(0)
        for val in y: total+=val; sums.append(total)
        aa=Q(1);bb=sums[0];scalar=Q(1)
        for i in range(1,n):
            z=y[R(b+i)]
            scalar*=z
            aa-=y[i]/z
            bb-=y[i]/z*sums[J[i]]
        scale=3**(sum(I)+sum(J))
        need((aa*scalar*scale,bb*scalar*scale)==raw,'arrowhead determinant includes the entire head')
    return dict(n=n,b=b,early_reset_count=len(indices),last_early=smax,
                binary_denominator=D,content_bits=g.bit_length(),content=str(g),
                exact_v=e,extra_v=e-D,norm_bits=(A+B).bit_length(),
                gain=e-log2(A+B),a=str(A) if n<=16 else None,bcoef=str(B) if n<=16 else None)


def main():
    rows=[]
    for n in [4,6,8,12,16,24,32,48,64,96,128]:
        k=max(k for k in range(n) if R(k)<n)
        # The second b aligns the first two residual binary orders when admissible.
        bs=sorted({n,max(n,R(k+1)+k-7)})
        for b in bs:
            row=star_pair(n,b);rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in ('a','bcoef','content')}),flush=True)
    (HERE/'reset_stars.json').write_text(json.dumps(dict(checks=core.CHECKS,rows=rows),indent=2)+'\n')
    print(json.dumps(dict(checks=core.CHECKS,rows=len(rows))))


if __name__=='__main__':main()
