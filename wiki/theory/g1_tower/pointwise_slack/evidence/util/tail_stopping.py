"""Exact retained controls; displayed logarithms are diagnostic only."""

import math
import gmpy2 as gp
from gmpy2 import mpz, mpq
from util.model import IntegerPath, log2, require


def run(checker):
    ck = checker
    theta=math.log2(3)-1;rho=.049

    def src(seq):
        N=sum(k for d,k,c in seq);e=b=0;t=mpz(0)
        for d,k,c in seq:e+=d;t+=(mpz(3)**(N-e)*c)<<b;b+=k
        mod=mpz(1)<<(N+1);M=(((mpz(1)<<N)-t)*gp.invert(mpz(3)**N,mod))%mod
        if M%3==0:M+=mod
        return M

    def row(name,K,actual=True,alternating=False):
        S=[math.inf]*(len(K)+1);tip=[None]*len(K)
        for j in range(len(K)-1,-1,-1):
            if rho*K[j]<=S[j+1]:S[j]=(theta+rho)*K[j];tip[j]=j
            else:S[j]=theta*K[j]+S[j+1];tip[j]=tip[j+1]
        # Direct independent sum and arg-min replay.
        largest=0.;soft=0.
        for j in range(len(K)):
            t=0;terms=[]
            for i in range(j,len(K)):
                t+=K[i];terms.append(theta*t+rho*K[i])
            require(ck, 'diagnostic stopping recursion', abs(min(terms)-S[j])<=1e-7)
            mult=sum(2**(S[j]-x) for x in terms)
            bound=8+math.log2(K[j]+1)
            require(ck, 'diagnostic analytic packing bound', mult<=bound+1e-8)
            largest=max(largest,mult);soft+=math.log2(mult)
        result=dict(name=name,n=len(K),N=sum(K),effective_loss=sum(S[:-1])-theta*sum(K),
            analytic_price=sum(math.log2(8+math.log2(k+1)) for k in K),
            actual_ceiling_softmax_price=soft,max_softmax_multiplier=largest,
            record_joins=sum(tip[j]!=j for j in range(len(K))),clock_sequence=K)
        if actual:
            seq=[]
            for i,k in enumerate(K):
                c=(mpz(1)<<((951*k)//1000))-1
                while c%2==0 or c%3==0:c-=1
                if alternating and i%2==0:c=mpz(1)
                seq.append((k,k,c))
            M=src(seq);p=IntegerPath(ck,M,seq,name);p.check_envelope(ck,1)
            ck.check('all floors',not p.floor_failures())
            r=mpq(0);qt=0.;tail_logs=0.
            for d,k,c in reversed(seq):
                factor=1+(mpz(1)<<k)*r/c
                qt+=log2(gp.numer(factor))-log2(gp.denom(factor))
                r=(c+(mpz(1)<<k)*r)/mpz(3)**k
                ck.check('tail below four fifths',0<r<mpq(4,5))
                tail_logs+=log2(gp.denom(r))-log2(gp.numer(r))
            result.update(source=str(M),eta_minus_source=str(r),Q_bits=qt,tail_excess=tail_logs-theta*sum(K))
        return result
    res=[]
    for name,K in [('monotone',list(range(30,94))),('equal',[60]*64),
        ('one_drop',[1000,30]),('spikes',[k for j in range(2,22) for k in (j**3,j)])]:
        res.append(row(name,K))
    res.append(row('monotone_alternating_tolls',list(range(60,124)),alternating=True))
    # A clock-only asymptotic control; no assertion of an infinite ordinary-source path.
    for n in [20,40,80,160,320]:
        res.append(row(f'cubic_spikes_{n}',[k for j in range(2,n+2) for k in (j**3,j)],False))
    return res
