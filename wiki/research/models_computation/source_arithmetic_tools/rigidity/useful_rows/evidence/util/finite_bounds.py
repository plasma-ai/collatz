"""Exact finite falsification and certified inequalities for finite source ceilings.

All inputs are synthetic words or explicitly realized finite sources. No
infinite source or uniform last-minimum estimate is inferred. Run with -O.
"""
from pathlib import Path
from itertools import product
from math import gcd, log2
from fractions import Fraction as F
import json
import random
import sys

from flint import arb, ctx, fmpz_mat

HERE = Path(__file__).resolve().parents[1] / "output"
from common import realized, require, content_and_cycles  # noqa: E402


def kernel(word, R, k):
    H = fmpz_mat([[word[r+j] for j in range(k)] for r in range(R+1)])
    T, U = H.hnf(transform=True)
    require(T == U*H, 'HNF certificate')
    rows = [[int(U[i,j]) for j in range(R+1)] for i in range(R+1)
            if all(T[i,j] == 0 for j in range(k))]
    B = fmpz_mat(rows)
    if rows:
        B = B.lll()
        require(B*H == fmpz_mat(B.nrows(), k), 'LLL exact annihilation')
        require(B.rank() == len(rows), 'spanning rank')
    return H, B


def lhad(k):
    return arb(k+1).log()*F(k+1, 2).numerator/F(k+1, 2).denominator - k*arb(2).log()


def ceiling_checks():
    ctx.prec = 160
    result = []
    # Fixed windows, exact integer source ceilings. Concavity handles
    # every intermediate k; increasing y only worsens these inequalities.
    for p,q,d,Ypower,k0,k1 in [(9,8,1,3,8,173),
                              (243,128,115,840,1596,13693),
                              (2187,2048,139,125782,120576,14121039)]:
        Y = arb(10)**Ypower
        ly = (Y+1).log()
        lr = (arb(p)/q).log()
        lmu = 2*arb(k0).log()+lhad(k0-1)+ly+(k0+1)*lr
        lpm = ((p+q)*lmu.exp()+d).log()
        margins = [k*arb(q).log()-lhad(k)-ly-(k+1)*lr-(arb(p)/d).log()
                   for k in [k0,k1]]
        margins.append(arb(d).log()-lpm+(k1+1-k0)*lr)
        require(all(x>0 for x in margins), 'strict certified ceiling')
        result.append(dict(p=p,q=q,source_ceiling_power10=Ypower,
                           k0=k0,k1=k1,excluded_endpoint=2*k1+1,
                           margins=[str(x) for x in margins]))
    return result


def guard_scope():
    word = [0,1]
    ys = realized(243,128,word,(115,251,36))
    N = (36*ys[0]-251)//115
    # H=(0,1)^t; the unique primitive kernel row is (1,0).
    alpha = 128
    ao,bo = 115*alpha,251*alpha
    g = gcd(ao,bo)
    require(ys[0]%128 == 0 and ys[0]%115 == 106, 'native fixture')
    require(ao*N+bo == 36*128*ys[0], 'unchanged original pullback')
    def v2(x):
        return (abs(x)&-abs(x)).bit_length()-1
    return dict(word=word,states=ys,N=N,row=[1,0],full_pair=[ao,bo],
                gcd=g,primitive_pair=[ao//g,bo//g],ambient_K=16,
                primitive_value=(ao*N+bo)//g,
                primitive_valuation=v2((ao*N+bo)//g),
                cofactor_sum=1,delta_hankel=1)


def contact_sign_identity():
    rng=random.Random(832)
    count=0
    for p,q in [(9,8),(243,128),(2187,2048),(3,2)]:
        c=p-q
        for d in range(1,13):
            for _ in range(5):
                word=[rng.randrange(2) for _ in range(2*d+2)]
                mu=[rng.randrange(-9,10) for _ in range(d)]
                M=list(reversed(mu))
                A=[q*v for v in M]+[0]
                for i,v in enumerate(M):A[i+1]-=p*v
                A[d]-=c
                P=[sum(A[i]*word[n-i] for i in range(n+1)) for n in range(d)]
                beta=F(q,p)
                ae=sum(v*beta**i for i,v in enumerate(A))
                pe=sum(v*beta**i for i,v in enumerate(P))
                y0=sum(mu[i]*word[i] for i in range(d))
                require(ae == -c*beta**d,'constructed A sign')
                require(pe == p*beta**d*y0,'constructed P boundary')
                require(p*y0*ae+c*pe==0,'constructed source value identically zero')
                count+=1
    return dict(exact_algebraic_cases=count,positive_realizability_claimed=False)


def spanning_tests():
    rng = random.Random(511037)
    rows = []
    for k in [4,8,12,16,24,32,48]:
        for R in [3*k//2,2*k,4*k]:
            for family in ['random','thue','delayed','periodic']:
                n = R+k
                if family == 'random':
                    word = [rng.randrange(2) for _ in range(n)]
                elif family == 'thue':
                    word = [i.bit_count()%2 for i in range(n)]
                elif family == 'delayed':
                    word = [int(i == n//2) for i in range(n)]
                else:
                    word = [int(i%7 in [0,2,5]) for i in range(n)]
                H,B = kernel(word,R,k)
                l1 = max(sum(abs(int(x)) for x in row) for row in B.tolist())
                # LLL is an exhibited spanning upper bound, never the
                # exact last successive minimum.
                rows.append(dict(k=k,R=R,family=family,rank=H.rank(),
                                 dimension=B.nrows(),lll_max_l1=l1,
                                 log2_l1_per_k=log2(l1)/k,
                                 had_log2=((k+1)/2)*log2(k+1)-k))
    return rows


def zero_blocks():
    out = []
    for m in [4,8,16,32]:
        # The same ordinary integer y0=q^(2m) realizes all zero digits
        # in this rectangle; it has no implied infinite continuation.
        word = [0]*(2*m)+[1]+[0]*(2*m)
        tests = 0
        for s in range(m+1):
            for k in range(1,m//2+1):
                D = fmpz_mat([[word[s+i+j] for j in range(k)] for i in range(k)])
                require(D.det() == 0, 'forced rectangular zero block')
                tests += 1
        D = fmpz_mat([[word[i+j] for j in range(2*m+1)] for i in range(2*m+1)])
        require(abs(int(D.det())) == 1, 'first anti-diagonal unit')
        out.append(dict(m=m,zero_rectangle_cases=tests,first_normal=2*m+1,
                        source_for_zero_rectangle=f'128^{2*m}'))
    return out


def minor_content():
    # Exhaust all GE words through length 12 to choose the longest finite
    # native cylinders that actually meet y0<10^30. All prefixes of each
    # retained source are kept at that same source.
    rng = random.Random(114)
    rows=[]
    for ell in [8,10,12]:
        candidates=[]
        for w in range(2**ell):
            word=[(w>>i)&1 for i in range(ell)]
            ys=realized(243,128,word,(115,251,36))
            candidates.append((ys[0],word))
        y,word=min(candidates)
        if y>=10**30:
            continue
        controls=[('minimum_native',word)]
        controls += [('random', [rng.randrange(2) for _ in range(ell)]) for _ in range(5)]
        for kind,word in controls:
            for k in range(1,ell//2+1):
                H=[[word[r+j] for j in range(k)] for r in range(k+1)]
                cof=[int(fmpz_mat(H[:r]+H[r+1:]).det()) for r in range(k+1)]
                g=0
                for v in cof:
                    g=gcd(g,v)
                if not g:
                    continue
                def vp(x,p):
                    n=0
                    while x%p == 0:
                        n+=1;x//=p
                    return n
                rows.append(dict(length=ell,k=k,kind=kind,
                                 original_y=y if kind=='minimum_native' else None,
                                 word=''.join(map(str,word)),g=g,v2=vp(g,2),v5=vp(g,5)))
    return rows


def main():
    out = dict(ceilings=ceiling_checks(),guard_scope=guard_scope(),
               contact_sign=contact_sign_identity(),
               spanning=spanning_tests(),zero_blocks=zero_blocks(),
               minor_content=minor_content(),controls=content_and_cycles())
    (HERE/'finite_bounds.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({key:len(value) if isinstance(value,list) else value
                      for key,value in out.items()},indent=2))


if __name__ == '__main__':
    main()
