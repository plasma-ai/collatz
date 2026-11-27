"""Exact minima for future-multiplication binary cost; bounded exhaustive proof."""
from fractions import Fraction
from pathlib import Path
from functools import lru_cache
import json

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
CHECKS=0

def check(ok,label):
    global CHECKS
    CHECKS+=1
    if not ok: raise AssertionError(label)

def v2(n): return (n&-n).bit_length()-1

@lru_cache(None)
def minimum(M,kappa):
    check(M>0 and M%2,'positive odd bank')
    p,q=kappa.numerator,kappa.denominator
    product=M
    best=q*(M-1).bit_count()
    witness=0
    a=0
    while p*a<=best:
        candidate=q*(product-1).bit_count()+p*a
        if candidate<best:
            best,witness=candidate,a
        product*=3
        a+=1
        check(best>=0,'nonnegative minimum')
    check(p*a>best,'every omitted exponent has larger penalty alone')
    return Fraction(best,q),witness,a

def F(n,kappa):
    d=v2(n+1)
    M=(n+1)//2**d
    return d+minimum(M,kappa)[0]

def main():
    rows=[]
    for kappa in (Fraction(1,2),Fraction(1),Fraction(2)):
        for p in (5,9,17,33,65):
            for r in (8,20,80):
                M=(2**(p*r)-1)//(2**p-1)
                before,ab,stopb=minimum(M,kappa)
                after,aa,stopa=minimum(3*M,kappa)
                check(before<=r-1,'initial zero-lookahead candidate')
                for d in (4,8,16):
                    n=2**d*M-1
                    nxt=(3*n+1)//2
                    check(v2(n+1)==d,'actual deep positive integer')
                    check(F(nxt,kappa)-F(n,kappa)==after-before-1,'exact deep-step reduction')
                rows.append({'kappa':str(kappa),'period':p,'repetitions':r,
                             'initial':str(before),'next':str(after),'increase':str(after-before),
                             'minimizing_exponents':[ab,aa],
                             'exhaustive_exponent_stops':[stopb,stopa]})
    # All three maps retain ordinary cyclic telescopes for the finite function.
    for mult,offset,seed in ((3,1,1),(3,-1,5),(5,1,1),(5,1,13)):
        cycle=[]
        n=seed
        for i in range(100):
            cycle.append(n)
            n=(mult*n+offset)//2 if n%2 else n//2
            if n==seed: break
        check(n==seed,'control cycle closed')
        for k in (Fraction(1,2),Fraction(1),Fraction(2)):
            total=sum(F(cycle[(i+1)%len(cycle)],k)-F(x,k) for i,x in enumerate(cycle))
            check(total==0,'control telescoping preserves cycles')
    # The uniform block-popcount lower bound used in the written proof.
    for p in (3,5,7,9):
        q=2**p-1
        for r in (2,3,5,8):
            M=(2**(r*p)-1)//q
            for a in range(100):
                A=3**(a+1)
                quotient,rem=divmod(A,q)
                check(rem>0,'odd period avoids divisibility by 3')
                t=(quotient+1).bit_length()//p+1
                # t is an easy rigorous overestimate; exact t is used in prose.
                check((A*M-1).bit_count()>=max(0,r-t-1),'repeated nonzero blocks survive low subtraction')
    result={'checks':CHECKS,'rows':rows,
            'scope':'Each displayed minimum is globally exact: exponents stop only when their penalty alone exceeds the best value. Unbounded drift uses the written all-exponent block argument, not a finite fit.'}
    (BASE/'binary_lookahead_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':CHECKS,'cases':len(rows),'last_cases':rows[-3:]},indent=2))

if __name__=='__main__': main()
