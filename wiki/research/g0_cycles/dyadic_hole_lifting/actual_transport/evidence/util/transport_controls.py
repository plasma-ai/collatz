"""Exact native controls, graded-relation countertests and full-map decoding."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from affine_responses import need

HERE=Path(__file__).resolve().parents[1] / 'output'
ASSETS=HERE.parent / 'assets'
HERE.mkdir(exist_ok=True)


def orbit(q,c,start):
    xs=[];es=[];x=start
    while x not in xs:
        xs.append(x);n=q*x+c;e=0
        while n%2==0:n//=2;e+=1
        es.append(e);x=n
        need(len(xs)<100, 'exact control: len(xs)<100')
    need(x==start, 'exact control: x==start')
    return xs,es


def native(q,c,start):
    xs,es=orbit(q,c,start);K=len(xs)
    S=[0]
    for e in es:S.append(S[-1]+e)
    D=2**S[-1]-q**K;P=F(c*q**(K-1),D);F0=F(xs[0],1)/P
    mu=[F(q**i,2**S[i]) for i in range(K)]
    off=[F(xs[i])-mu[i]*xs[0] for i in range(K)]
    ak=sum((F(2**S[j],q**(j+1)) for j in range(K)),F(0))
    need(F0==q*ak, 'exact control: F0==q*ak')
    C=[c*mu[i]*ak-off[i] for i in range(K)]
    cnt=0
    for cut in range(K):
        gam={i:F((-1)**i*(i+1),2**(i%3)) for i in range(K)}
        lam=sum(gam[i]*mu[i] for i in gam)
        suf=sum(gam[i]*mu[i] for i in gam if i>cut)
        w=P*lam+F(c,q)*suf
        z=sum(gam[i]*xs[i] for i in gam)
        rhs=sum(gam[i]*(off[i] if i<=cut else -C[i]) for i in gam)
        need(z-F0*w==rhs, 'exact control: z-F0*w==rhs')
        cnt+=1
    for i,e in enumerate(es):
        if e==1:
            need(xs[(i+1)%K]-xs[i]==F(q-2,2)*(xs[i]+F(c,q-2)), 'exact control: xs[(i+1)%K]-xs[i]==F(q-2,2)*(xs[i]+F(c,q-2))')
    return dict(q=q,c=c,start=start,states=xs,exponents=es,shift=str(F(c,q-2)),identities=cnt)


def encode(word):
    S=N=0
    for e in word:N=3*N+2**S;S+=e
    return len(word),S,N


def decode(r,S,N):
    # Numerator of T_word(0), when r and S (the full multiplier) are known.
    ans=[]
    while r>1:
        t=N-3**(r-1)
        need(t>0, 'exact control: t>0')
        e=(t&-t).bit_length()-1
        need(e>=1, 'exact control: e>=1')
        ans.append(e);N=t>>e;S-=e;r-=1
    need(N==1 and S>=1, 'exact control: N==1 and S>=1')
    return tuple(ans+[S])


def main():
    rows=[native(*a) for a in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17))]
    n=0
    for L in range(1,6):
        for word in product(range(1,6),repeat=L):
            need(decode(*encode(word))==word, 'exact control: decode(*encode(word))==word')
            n+=1
    image=lambda word:F(encode(word)[2],2**encode(word)[1])
    need(image((1,))==4*image((3,)) and (1,)!=(3,), 'exact control: image((1,))==4*image((3,)) and (1,)!=(3,)')
    # All-one affine images satisfy a three-term relation, not pair equality.
    vals=[F(0),image((1,)),image((1,1))]
    slopes=[F(1),F(3,2),F(9,4)]
    need(sum(c*v for c,v in zip((3,-5,2),vals))==0, 'exact control: sum(c*v for c,v in zip((3,-5,2),vals))==0')
    need(sum(c*v for c,v in zip((3,-5,2),slopes))==0, 'exact control: sum(c*v for c,v in zip((3,-5,2),slopes))==0')
    for m in (16,100,1024):
        d=m
        need(2**(m+d)-2**(2*m)==0, 'exact control: 2**(m+d)-2**(2*m)==0')
    # For all nonclosing BOD intervals, contraction can occur only at n<36.
    need(3**36>2**57, 'exact control: 3**36>2**57')
    contraction=[]
    for r in range(1,36):
        for s in range(r,r+2*((r+6)//4)+1,2):
            p=F(3**r,2**s)
            if p<1:contraction.append((p,r,s))
    p,r,s=max(contraction)
    need((r,s)==(17,27) and 64/(1-p)<2048, 'exact control: (r,s)==(17,27) and 64/(1-p)<2048')
    out=dict(native_controls=rows,full_map_decodes=n,
             weighted_identity='3 T_empty(0) - 5 T_1(0) + 2 T_11(0) = 0; coefficients sum to zero and slopes cancel too',
             weighted_scope='algebraic zero-sum relation, not asserted canonical',
             resonant_scales='m=d makes 2^(m+d)-2^(2m)=0 with both local coefficients nonzero',
             contraction_multiplier_maximum=dict(multiplier=str(p),length=r,exponent_sum=s,
                 number_of_contractions=len(contraction),source_minimum_threshold=2048))
    (HERE/'transport_controls_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
