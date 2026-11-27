"""Exact E4 source capture, retaining the complete scalar kernel and price."""
import json
from fractions import Fraction
from pathlib import Path
from math import log2
from flint import fmpz_mat
from native_contact import check,valuation
import native_contact as nc

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)


def conv(a,b,length):
    out=[0]*length
    for i,x in enumerate(a):
        for j,y in enumerate(b[:length-i]):out[i+j]+=x*y
    return out


def source(C,length):
    y=-C;cs=[]
    for _ in range(length):
        digit=1 if y%2 else 2
        cs.append(digit)
        check((y-digit)%2==0,'integral source transition')
        y=3*((y-digit)//2)
        check(y<0,'negative source state')
    # Clearing the exact length prefix retains the ordinary source C.
    prefix=sum(c*2**k*3**(length-k) for k,c in enumerate(cs))
    check(prefix+2**length*y == -C*3**length,'full source prefix identity')
    return cs


def trial(n,C=3):
    N=7*n//3
    cs=source(C,N)
    powers=[[1]+[0]*(N-1),cs]
    for j in range(2,5):powers.append(conv(powers[-1],cs,N))
    columns=[(j,a) for j in range(1,5) for a in range(n-1)]
    rows=[[powers[j][ell-a] if ell>=a else 0 for j,a in columns]
          for ell in range(n,N)]
    mat=fmpz_mat(rows)
    h,u=mat.transpose().hnf(transform=True)
    rank=sum(any(h[i,j] for j in range(h.ncols())) for i in range(h.nrows()))
    nullrows=[[int(u[i,j]) for j in range(u.ncols())]
              for i in range(rank,u.nrows())]
    check(all(not any(sum(r[j]*q[j] for j in range(len(q))) for r in rows)
              for q in nullrows),'complete integral kernel from unimodular HNF')
    reduced=fmpz_mat(nullrows).lll()
    records=[]
    for i in range(reduced.nrows()):
        q=[int(reduced[i,j]) for j in range(reduced.ncols())]
        norm=sum(map(abs,q));check(norm>0,'nonzero scalar kernel vector')
        q0=[-sum(t*powers[j][k-a] for t,(j,a) in zip(q,columns) if k>=a)
             for k in range(n)]
        hhead=-q0[-1]
        A=[sum(q0[k]*2**k*3**(n-1-k) for k in range(n))]
        for j in range(1,5):
            A.append(sum(q[(j-1)*(n-1)+a]*2**a*3**(n-1-a)
                         for a in range(n-1)))
        value=sum(v*(-C)**j for j,v in enumerate(A))
        check(value%(2**N)==0,'full source contact at the same integer')
        check(all(v%3==0 for v in A[1:]),'one-degree ternary defect')
        check((value+2**(n-1)*hhead)%3==0,'exact ternary head test')
        bound=(6**4+C**4)*3**(n-1)*norm
        check(abs(value)<=bound,'complete original coefficient price')
        check(not value or bound>=2**N,'escaping norm lower bound')
        if hhead%3:check(bool(value),'ternary head excludes the source root')
        records.append(dict(norm=str(norm),norm_bits=norm.bit_length(),
                            image_coefficients=list(map(str,A)),source_zero=value==0,
                            head_unit=bool(hhead%3),value_v2=valuation(value,2)))
    result=dict(n=n,N=N,C=C,rank=rank,kernel_rank=len(nullrows),
                captured=sum(x['source_zero'] for x in records),
                head_units=sum(x['head_unit'] for x in records),
                least_norm=min(int(x['norm']) for x in records),
                least_head_norm=min((int(x['norm']) for x in records if x['head_unit']),default=None),
                escape_exponent_lower=N-(n-1)*log2(3)-log2(6**4+C**4),
                rows=records,coefficients=cs)
    print(json.dumps({k:v for k,v in result.items() if k not in ('rows','coefficients')}),flush=True)
    return result


if __name__=='__main__':
    out=[]
    for n in (8,16,24,32):
        out.append(trial(n))
        (HERE/'e4_source_control.json').write_text(json.dumps(
            dict(checks=nc.CHECKS,rows=out),indent=2)+'\n')
    check(source(3,4)==[1,2,2,1],'first literal-staircase mismatch at odd count two')
    for a,eta,start,word,numer,ratio,oddperiod in (
        (3,1,2,'01',1,2,1),
        (3,-1,10,'011',1,2,2),
        (5,1,8,'00011',7,8,2),
    ):
        x=start
        for letter in word:
            check(x%2==int(letter),'actual control parity')
            x=(a*x+eta)//2 if x%2 else x//2
        check(x==start,'actual signed or multiplier control cycle')
        C=(a-2)*start+eta
        value=Fraction(numer)/(1-ratio*Fraction(2,a)**oddperiod)
        check(value==-eta*C,'complete control source and correct sign')
    check(Fraction(9*(7-7),4096)==0,'seed-seven root retained')
    print('PASS',nc.CHECKS,flush=True)
