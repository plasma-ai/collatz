"""Exact retained controls; displayed logarithms are diagnostic only."""

from bisect import bisect_right
import math
from gmpy2 import mpz, mpq
from util.model import IntegerPath, product, log2


def run(checker):
    ck = checker
    cycle=[(11,10,5),(3,6,1),(8,8,23),(4,12,1),(3,10,25)]
    rows=[]
    for reps in (1,10,100,1000):
        p=IntegerPath(ck,1,cycle*reps,f'cycle_{reps}')
        p.check_envelope(ck,2);ck.check('cycle floors',not p.floor_failures())
        ck.check('cycle bank',p.m[-1]==1)
        cuts=[p.n];t=p.n
        while t:
            s=bisect_right(p.B,p.B[t]//60)-1;cuts.append(s);t=s
        cuts.reverse();H=mpz(1);price=mpz(1)
        for s,t in zip(cuts,cuts[1:]):
            source=(mpz(3)**(p.E[t]-p.E[s])*p.m[s])<<p.B[s]
            largest=source
            for i in range(s,t):
                W=(mpz(3)**(p.E[t]-p.E[i+1])*p.seq[i][2])<<p.B[i]
                largest=max(largest,W)
            H*=largest;price*=p.m[s]<<p.B[s]
        carry=mpq(mpz(1)<<p.N,mpz(3)**p.Etot)
        resid=mpq(H,mpz(3)**p.Etot)
        ck.check('exact residual upper bound including carry',resid<=price*carry)
        ck.check('geometric starts',59*sum(p.B[s] for s in cuts[:-1])<=p.N)
        ck.check('U repetition margin positive',mpz(1)<<(97*p.N) > product(c for d,k,c in p.seq)**100)
        s=sum(1+math.log2(k+1) for d,k,c in p.seq)
        rb=log2(resid.numerator)-log2(resid.denominator)
        rows.append(dict(repetitions=reps,N=p.N,E=p.Etot,cuts=cuts,P_res=rb,
            residual_per_period=rb/reps,R=log2(carry.numerator)-log2(carry.denominator),
            A_AC_with_B_zero=(p.Lambda-.01*p.logX-rb)/s))
    loopC=(mpz(1)<<65)-mpz(3)**41
    ck.check('small-cutoff U loop floor',loopC**1000<=mpz(1)<<(951*65))
    ck.check('small-cutoff U loop positive margin',loopC**100<mpz(1)<<(97*65))
    return rows
