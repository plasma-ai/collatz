"""An explicit native word with no comparison of l1 height <=128.

Build the binary BCH generator with roots alpha^1,...,alpha^128 in GF(2^13).
Take F=1/g mod X^4096, d=3072. Since deg(g)+d<4096, any comparison
B F-A=0 mod X^4096 over F_2, deg(A),deg(B)<=d, has B=g A.
The Vandermonde bound gives every nonzero such B weight >=129.
An integer comparison of l1 height <=128 reduces, after removing powers of
2 from its coefficients, to an impossible nonzero binary B of weight <=128.

The script verifies the field, roots, degrees, inverse series and one actual
native positive integer realizing all 4096 digits. The distance argument is
proved algebraically in L9320's refutation, not inferred from a weight search.
"""
import json
import sys
from pathlib import Path
import os

sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
OUT = Path(os.environ["COMPARISON_OUTPUT"])
ASSETS = HERE.parent / "assets"
F=0x201B  # X^13+X^4+X^3+X+1
ORDER=8191
N=4096
d=3*N//4


def need(x,msg):
    if not x:
        raise AssertionError(msg)


def mul(a,b):
    out=0
    while b:
        if b&1:
            out^=a
        b>>=1
        a<<=1
        if a&8192:
            a^=F
    return out


def power(a,n):
    out=1
    while n:
        if n&1:
            out=mul(out,a)
        a=mul(a,a)
        n>>=1
    return out


def rem(a,b):
    while a.bit_length()>=b.bit_length():
        a^=b<<(a.bit_length()-b.bit_length())
    return a


def gcd(a,b):
    while b:
        a,b=b,rem(a,b)
    return a


def main():
    need(all(ORDER%q for q in range(2,91)),'8191 prime')
    need(power(2,8192)==2 and gcd(F,6)==1,'degree-13 irreducibility criterion')
    need(power(2,ORDER)==1 and 2!=1,'primitive alpha')
    roots=set()
    for j in range(1,129):
        k=j
        while k not in roots:
            roots.add(k)
            k=2*k%ORDER
    coeff=[1]
    for exponent in sorted(roots):
        root=power(2,exponent)
        new=[0]*(len(coeff)+1)
        for i,c in enumerate(coeff):
            new[i]^=mul(root,c)
            new[i+1]^=c
        coeff=new
    need(all(c in (0,1) for c in coeff),'Frobenius-fixed binary generator')
    need(coeff[0]==coeff[-1]==1 and d+len(coeff)-1<N,'degree guard')
    for j in range(1,129):
        root=power(2,j)
        value=0
        for c in reversed(coeff):
            value=mul(value,root)^c
        need(value==0,'consecutive generator roots')
    eps=[1]
    nonzero=[i for i,c in enumerate(coeff) if c and i]
    for k in range(1,N):
        eps.append(sum(eps[k-i] for i in nonzero if i<=k)%2)
    fbits=sum(e<<i for i,e in enumerate(eps))
    product=0
    for i,c in enumerate(coeff):
        if c:
            product^=fbits<<i
    need(product&((1<<N)-1)==1,'independent polynomial inverse check')
    P,Q,R=243,128,115
    carry=0
    modulus=1
    for e in eps:
        carry=P*carry+R*e*modulus
        modulus*=Q
    residue=-carry*pow(P,-N,modulus)%modulus
    y=residue+modulus*((106-residue)*pow(modulus,-1,R)%R)
    need(y>0 and y%R==106,'native coset')
    original=36*((y+9)//115)-5
    current=original
    z=y
    for e in eps:
        need((P*z+R*e)%Q==0,'native digit integrality')
        z=(P*z+R*e)//Q
        vals=(1,2,1,1,2) if e else (1,1,2,1,2)
        for a in vals:
            nxt=3*current+1
            need((nxt&-nxt).bit_length()-1==a,'literal native valuation')
            current=nxt>>a
        need(current==36*((z+9)//115)-5,'native block dictionary')
    # On either binary block, x at every partial odd prefix is <=1, and
    # monotonic S is bounded by its next complete-block value <m+287/115.
    # Also t+8j <=9t+8 bitlength(m). This prices the entire finite body
    # from the same original bank despite the bounded-height obstruction.
    body_price=original+4+45*N+8*original.bit_length()
    bank=3*(original+5)+12*(original+5).bit_length()+36
    need(bank>=body_price,'original bank pays this finite binary-code body')
    witness=json.loads((ASSETS/'code_word.json').read_text())
    need(coeff==witness['generator_coefficients'] and ''.join(map(str,eps))==witness['digit_word'], 'retained polynomial and word')
    need(y==witness['least_y'] and original==witness['original'], 'retained native original')
    result=dict(N=N,d=d,field_polynomial=F,root_count=len(roots),
                generator_degree=len(coeff)-1,generator_coefficients=coeff,
                digit_word=''.join(map(str,eps)),least_y=y,original=original,
                source_bits=y.bit_length(),odd_steps=5*N,minimum_comparison_height_at_least=129,
                body_price=body_price,original_bank=bank)
    (OUT/'code_word.json').write_text(json.dumps(result,indent=2)+'\n')
    print({k:v for k,v in result.items() if k not in
           ('generator_coefficients','digit_word','least_y','original','body_price','original_bank')},flush=True)


if __name__=='__main__':
    main()
