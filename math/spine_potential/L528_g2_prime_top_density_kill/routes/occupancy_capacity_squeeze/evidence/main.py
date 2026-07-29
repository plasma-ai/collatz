#!/usr/bin/env python3
"""Exact algebraic check of the nontrivial-conductor (1,1,3) return family."""
import argparse, json, sys

def v2(n): return (n & -n).bit_length()-1
def ceildiv(a,b): return -((-a)//b)

def row(j):
    lo=ceildiv(32*(1<<j)-19,27); hi=(1<<(j+1))-1
    first=lo+((55-lo)%64); n=0 if first>hi else (hi-first)//64+1
    samples=[] if not n else [first,first+64*(n//2),first+64*(n-1)]
    for e in samples:
        y1=(3*e+1)//2; y2=(3*y1+1)//2; y3=(3*y2+1)//8
        assert [v2(3*e+1),v2(3*y1+1),v2(3*y2+1)] == [1,1,3]
        assert y2 >= 1<<(j+1) and (1<<j) <= y3 < 1<<(j+1)
        assert 32*y3 == 27*e+19
    C=1<<(j-1)
    return dict(j=j,count=n,capacity=C,error_432n_minus_11C=432*n-11*C,
                first=(first if n else None),last=(first+64*(n-1) if n else None))

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--j-min',type=int,default=8)
    ap.add_argument('--j-max',type=int,default=80); a=ap.parse_args()
    rows=[row(j) for j in range(a.j_min,a.j_max+1)]
    print(json.dumps(dict(word=[1,1,3],carry=19,conductor=5,
        asymptotic="count = (11/432) capacity + O(1)",rows=rows),indent=2))
    return 0
if __name__=='__main__': sys.exit(main())
