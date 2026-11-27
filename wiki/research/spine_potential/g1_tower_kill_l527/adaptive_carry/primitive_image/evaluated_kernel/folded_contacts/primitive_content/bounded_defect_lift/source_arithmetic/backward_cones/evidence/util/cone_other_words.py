"""First tests of the positive cone on diffuse and shallow-burst H1 words.

Each word is a single compatible formal source. Integer controls have one
fixed actual seed. Finite word tests do not assert positive integer H1.
"""
import json
import math
import sys
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)
from backward_cone import gauss

if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)


def require(condition,message):
    if not checker.check(message, bool(condition)):
        raise AssertionError(message)


def tape(name,blocks):
    out=''
    d=4
    for i in range(blocks):
        if name=='diffuse':
            out+='1'*d+'0'
            d+=1+i.bit_count()%2
        else:
            d=16+i
            ceilroot=math.isqrt(d)+(math.isqrt(d)**2!=d)
            b=(3*(d+1)-ceilroot-2)//4
            out+='1'*d+'0'+'10'*b
    return out


def data(word,multiplier=3):
    c,s=0,0
    for t,letter in enumerate(word):
        if letter=='1':
            c=multiplier*c+2**t
            s+=1
    return c,s,len(word)


def formal_source(name,bits):
    blocks=8
    word=tape(name,blocks)
    while len(word)<bits:
        blocks*=2
        word=tape(name,blocks)
    c,s,t=data(word[:bits])
    return -c*pow(3**s,-1,2**bits)%(2**bits)


def actual_word(seed,cut,multiplier=3):
    x=seed
    word=''
    for _ in range(cut):
        bit=x%2
        word+=str(bit)
        x=(multiplier*x+1)//2 if bit else x//2
    return word,x


def test(name,cut,seed=None,multiplier=3):
    if seed is None:
        word=tape(name,cut)
    else:
        word,x=actual_word(seed,cut,multiplier)
    c,s,t=data(word,multiplier)
    D=multiplier**s
    residue=c*pow(2**t,-1,D)%D
    b1,b2=gauss((D,0),(-residue,1))
    n1=sum(z*z for z in b1)
    require(abs(b1[0]*b2[1]-b1[1]*b2[0])==D,"lattice determinant")
    if seed is not None:
        require(n1*2**(2*t)<=seed**2*(D+c+2**t)**2,"actual orbit bounds first-minimum criterion")
    choices={(u,v) for u in range(-5,6) for v in range(-5,6)}
    # A guaranteed positive cone point from the basis parallelogram.
    R=max(abs(b1[j])+abs(b2[j]) for j in range(2))+1
    z=2*R
    det=b1[0]*b2[1]-b1[1]*b2[0]
    nums=[z*(b2[1]-b2[0]),z*(b1[0]-b1[1])]
    if det<0:
        det=-det
        nums=[-n for n in nums]
    choices.add(tuple((2*n+det)//(2*det) for n in nums))
    candidates=[]
    for u,v in choices:
        b,a=(u*b1[j]+v*b2[j] for j in range(2))
        if min(a,b)<=0:
            continue
        numerator=a*c+2**t*b
        require(numerator%D==0,"exact original substitution")
        intercept=numerator//D
        g=math.gcd(a,intercept)
        p=(intercept//g,a//g)
        candidates.append((sum(p),p,a,b,g))
    require(candidates,"positive cone has a witness")
    norm,p,a,b,g=min(candidates)
    bits=max(t,norm.bit_length())+512
    rho=formal_source(name,bits) if seed is None else seed
    value=(p[0]+p[1]*rho)%(2**bits)
    require(value!=0,"exact value resolves")
    H=(value&-value).bit_length()-1
    rho2=formal_source(name,bits+127) if seed is None else seed
    value2=(p[0]+p[1]*rho2)%(2**(bits+127))
    require(value2 and (value2&-value2).bit_length()-1==H,"longer source agrees")
    if seed is not None:
        require(2**H<=seed*norm,"integer control respects the ceiling")
    return dict(name=name,seed=seed,multiplier=multiplier,cut=cut,t=t,s=s,H=H,
                norm_bits=math.log2(norm),gain=H-math.log2(norm),
                cone_criterion_log=t+math.log2(n1)/2-math.log2(D+c+2**t),
                coefficients=[str(z) for z in p],endpoint=[str(b),str(a)],
                full_gcd=str(g),source_bits=bits,positive_gain=norm<2**H)


if __name__=='__main__':
    rows=[]
    for name in ('diffuse','burst'):
        for cut in (12,20,40):
            rows.append(test(name,cut))
    for seed,multiplier in ((7,3),(27,3),(1,5)):
        for cut in (50,100,200):
            rows.append(test('actual',cut,seed,multiplier))
    (OUTPUT / (Path(__file__).stem+'.json')).write_text(json.dumps(rows,indent=2)+'\n')
    for row in rows:
        print(json.dumps({k:v for k,v in row.items() if k not in ('coefficients','endpoint','full_gcd')}))
