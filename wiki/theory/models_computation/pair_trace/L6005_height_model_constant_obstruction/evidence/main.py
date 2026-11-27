"""Exact upper-reference counterexample for L6005.

From repository root: uv run --no-sync python <this file>.
Both modes replay every start in I_16 through time 80 and count the
length-49 upper-model words from the surviving heights at time six.
Exact Python integers/Fractions; standard library and tools harness;
typically below a second. The necessary-condition word count upper-bounds
the rational model; it is not a count of actual continuations.
"""
import sys
from fractions import Fraction as F
from tools import Checker, evidence_parser


def upper(x,m,L):
    counts={0:1}
    for i in range(1,L+1):
        nxt={}
        for a,c in counts.items():
            for b in (a,a+1):
                if x*(3*m+1)**b >= m**(b+1)*2**i:
                    nxt[b]=nxt.get(b,0)+c
        counts=nxt
    return sum(counts.values())


def main():
    evidence_parser('Verify L6005; full coverage in either mode.').parse_args()
    check=Checker()
    heights,taus={},{}
    for m in range(17,33):
        x=m
        for t in range(1,81):
            x=(3*x+1)//2 if x&1 else x//2
            if t==6:
                heights[m]=x
            if x<m and m not in taus:
                taus[m]=t
        if m not in taus:
            raise RuntimeError('first-descent guard exhausted')
    alive=[m for m in range(17,33) if taus[m]>6]
    check.check('literal surviving starts and first descents',
                alive==[27,31] and (taus[27],taus[31])==(59,56)
                and (heights[27],heights[31])==(107,121))
    u=F(sum(upper(heights[m],m,49) for m in alive),2**49)
    check.check('exact upper reference fraction',u==F(29357014177405,562949953421312))
    check.check('17/2 and every smaller nonnegative constant fail',
                2>u and (2-u)**2>F(17,2)**2*u)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
