"""Exact finite RIG domain; the r=1,d=e_L family is separately unbounded."""
import json
from pathlib import Path

from tools import Checker

CHECKER=Checker(quiet=True)
OUTPUT=Path(__file__).resolve().parents[1]/'output'


def strip3(n):
    while n%3==0:n//=3
    return n


def height_window(r,F,h):
    # |r log2(3)-F-h|<101/100, with no floating-point cutoff.
    power=3**(100*r)
    low=100*(F+h)-101;high=100*(F+h)+101
    return (low<0 or power>2**low) and high>=0 and power<2**high


def main():
    rows=[];shapes=0
    for r in range(1,201):
        for t in range((r+6)//4+1):
            F=r+2*t;N=abs(3**r-2**F);shapes+=1
            floor=(3**r).bit_length()-1-F
            for h in range(floor-2,floor+4):
                if not h or not height_window(r,F,h):continue
                m=abs(h)
                for f in range(1,m+1):
                    if m%f:continue
                    gH=2**f-1;d=1
                    while 2**d<=81*f*f*d*d*N*N:d+=1
                    dmax=d+2
                    # 2^d/d^2 is strictly increasing for d>=3. The first
                    # failed bound is beyond that point, so no tail is lost.
                    if not CHECKER.check('monotone proper-divisor cutoff',d>=4):
                        raise ArithmeticError('nonmonotone d cutoff')
                    residue=1
                    for d in range(1,dmax+1):
                        residue=(2*residue)%N if N>1 else 0
                        if N>1 and gH*(residue-1)%N:continue
                        rest=gH*(2**d-1)//N
                        for e in range(1,d+1):
                            if d%e:continue
                            gL=2**e-1
                            if rest%gL==0 and strip3(rest//gL)==1:
                                rows.append([r,F,N,m,f,d,e])
    result=dict(shapes=shapes,finite_tuples=len(rows),
                surviving_shapes=sorted({(r[0],r[1]) for r in rows}),
                unbounded_family='r=F=m=f=1, d=e_L arbitrary, j=0',rows=rows)
    (OUTPUT/'rigidity.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}))


if __name__=='__main__':main()
