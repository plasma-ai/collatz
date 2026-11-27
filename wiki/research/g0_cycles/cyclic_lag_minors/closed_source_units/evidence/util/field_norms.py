"""Paid dual height-field norm, theta^K=2, on the retained exact words."""

from paths import OUTPUT, REPOSITORY, require
import json
from math import gcd
from pathlib import Path
from time import monotonic
from flint import ctx, fmpz_poly

from records import data
from sources import SOURCES

ctx.threads=1
OUT = OUTPUT


def height_norm(word,mu=3,c=1):
    w,D,S,xs,B=data(word,mu,c)
    K,A=len(w),sum(w)
    if gcd(K,A)!=1:
        return {'coprime':False}
    heights=[K*B[t]-A*t for t in range(K)]
    hmin=min(heights)
    coeffs=[0]*K
    for h in heights:
        a,r=divmod(h-hmin,K)
        coeffs[r]+=2**a
    require((coeffs[0]%2==1), 'field_norms: coeffs[0] % 2 == 1')
    Q=fmpz_poly(coeffs)
    mod=fmpz_poly([-2]+[0]*(K-1)+[1])
    N=abs(int(mod.resultant(Q)))
    require((N>0 and N%2==1), 'field_norms: N > 0 and N % 2 == 1')
    require((N%gcd(abs(D),S)==0), 'field_norms: N % gcd(abs(D), S) == 0')
    # Ordinary forcing-c integrality only forces D/gcd(D,c) into the norm.
    E=abs(D)//gcd(abs(D),abs(c))
    if xs[0].denominator==1:
        require((N%E==0), 'field_norms: N % E == 0')
    Ncore=N
    val=0
    while Ncore%mu==0:
        Ncore//=mu
        val+=1
    return {'K':K,'A':A,'mu':mu,'c':c,'h_min':hmin,'h_max':max(heights),
            'dyadic_norm_exponent':hmin,'Q_coefficients':coeffs,
            'Q_degree':Q.degree(),'Q_max_coefficient_bits':max(coeffs).bit_length(),
            'odd_norm':str(N),'norm_bits':N.bit_length(),'D_bits':abs(D).bit_length(),
            'v_native_prime_norm':val,'native_core_norm':str(Ncore),'native_core_bits':Ncore.bit_length(),
            'native_core_less_than_E':Ncore<E,
            'norm_less_than_D':N<abs(D),'D_divides_norm':N%abs(D)==0,
            'effective_modulus':str(E),'E_divides_norm':N%E==0,
            'gcd_norm_D':str(gcd(N,abs(D))),'gcd_S_D':str(gcd(S,abs(D)))}


def main():
    start=monotonic()
    out={}
    cases=[(name,w,mu,c) for name,w,mu,c in SOURCES if name.endswith('306') or len(w)<=7]
    for A,K in [(8,5),(65,41)]:
        Bs=[(3**t).bit_length()-1 for t in range(K)]+[A]
        cases.append((f'balanced {A}/{K}',[Bs[t+1]-Bs[t] for t in range(K)],3,1))
    rec=json.loads((OUT/'height_residues.json').read_text())['modular_cancellation']
    cases.append(('929-cancelling 306',rec['word'],3,1))
    for name,w,mu,c in cases:
        o=height_norm(w,mu,c)
        out[name]=o
        print(name,{k:v for k,v in o.items() if k not in ('Q_coefficients','odd_norm')},
              'seconds',round(monotonic()-start,2),flush=True)
    (OUT/'field_norms.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
