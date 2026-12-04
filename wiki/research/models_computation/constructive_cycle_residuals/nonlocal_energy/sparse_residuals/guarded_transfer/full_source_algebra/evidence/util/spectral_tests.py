"""Trace projections and the discarded nonreal contribution on complete sources.

Exact integer recurrences are checked; spectral displays are exploratory MPFR
values and are not used as proofs of inequalities.
"""
import json
import os
from pathlib import Path
import time

import gmpy2 as g
from gmpy2 import mpz, mpfr

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
OWNER = Path(__file__).resolve().parents[3]
g.get_context().precision=192


def require(value, message):
    if not value:
        raise AssertionError(message)


def compose(w,p):
    # Affine block numerator: p^K*x + S, divided by 2^A.
    if len(w)<=64:
        a=0; P=mpz(1); N=mpz(0)
        for e in w:
            N=p*N+(mpz(1)<<a)
            a+=e; P*=p
        return a,P,N
    cut=len(w)//2
    a,p1,n1=compose(w[:cut],p)
    b,p2,n2=compose(w[cut:],p)
    return a+b,p1*p2,p2*n1+(n2<<a)


def run(name,w,p=3,c=1):
    start=time.time()
    K=len(w); A,P,N=compose(w,p)
    D=(mpz(1)<<A)-P
    N*=c
    rho=g.exp2(mpfr(A)/K)
    delta=rho-p
    # h_j = K*s_j-A*j. Scale by max h to keep all weights <=1.
    hs=[]; s=0
    for j,e in enumerate(w):
        hs.append(K*s-A*j)
        s+=e
    hmax=max(hs)
    weights=[g.exp2(mpfr(h-hmax)/K) for h in hs]
    W=sum(weights,mpfr(0))
    common=c*W/(K*delta)
    nu=N
    remainders=[]; chosen=[]; minx=None; maxx=None
    max_identity_error=mpfr(0)
    rhs=sum((weights[(j+1)%K]-weights[j] for j in range(K)),mpfr(0))
    require(abs(rhs)<g.exp2(-160), "cyclic weights")
    # Nonreal aggregate after removing the real embedding from the exact trace.
    weighted_x=mpfr(0)
    for j,e in enumerate(w):
        x=mpfr(nu)/D
        real=common/weights[j]
        nonreal=x-real
        remainders.append(nonreal)
        weighted_x+=weights[j]*x
        minx=x if minx is None else min(minx,x)
        maxx=x if maxx is None else max(maxx,x)
        if j in (0,K//2,K-1) or (abs(nonreal)<1 and len(chosen)<8):
            chosen.append(dict(j=j,x=str(x),real_part=str(real),nonreal_part=str(nonreal)))
        nn,rem=divmod(p*nu+c*D,1<<e)
        require(rem==0,"exact source recurrence")
        nu=nn
    require(nu==N,"source closure")
    relerror=abs(weighted_x-c*W/delta)/max(abs(weighted_x),mpfr(1))
    require(relerror<g.exp2(-140),"weighted identity at working precision")
    crossings=[]
    for j in range(K):
        a,b=remainders[j],remainders[(j+1)%K]
        if c*a<0<c*b:
            require(abs(a)<mpfr(1)/p and abs(b)<g.exp2(-w[j]),
                    'crossing lemma at working precision')
            if len(crossings)<3:
                crossings.append(dict(j=j,e=w[j],left=str(a),right=str(b)))
    result=dict(name=name,K=K,A=A,p=p,c=c,D_bits=abs(D).bit_length(),
                delta=str(delta), min_rotation=str(minx),max_rotation=str(maxx),
                log2_weight_ratio=str(mpfr(max(hs)-min(hs))/K),
                min_abs_nonreal=str(min(map(abs,remainders))),
                max_abs_nonreal=str(max(map(abs,remainders))),
                nonreal_abs_below_one=sum(0<abs(r)<1 for r in remainders),
                nonreal_abs_below_two=sum(0<abs(r)<2 for r in remainders),
                real_weighted_identity_relative_error=str(relerror),samples=chosen,
                source_integral=bool(N%D==0),crossings=crossings,
                seconds=time.time()-start)
    print({k:result[k] for k in ['name','K','min_rotation','max_rotation',
                                'min_abs_nonreal','max_abs_nonreal',
                                'nonreal_abs_below_one','source_integral','seconds']},flush=True)
    return result


def main():
    print('pid',os.getpid(),flush=True)
    out=[]
    fixtures=[('cal122',[1,2,2],3,1),('cal113',[1,1,3],3,1),
              ('native3minus5',[1,2],3,-1),
              ('native3minus17',[1,1,1,2,1,1,4],3,-1),
              ('native5plus13',[1,1,5],5,1),('native5plus17',[1,3,3],5,1),
              ('terminal',[2],3,1),('terminal_repetition',[2]*6,3,1),
              ('noncoprime_positive',[1,1,1,1,1,5],3,1)]
    for args in fixtures:
        out.append(run(*args))
    for name,path in [('complete15601',OWNER/'evidence/assets/near_critical_word.json'),
                      ('complete190537',OWNER/'mixed_fibres/evidence/assets/complete_word.json')]:
        out.append(run(name,json.loads(path.read_text())))
    for K in (5,12,53,306):
        A=(mpz(3)**K).bit_length()
        out.append(run('dilute'+str(K),[1]*(K-1)+[A-K+1]))
    (HERE/'spectral_tests.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
