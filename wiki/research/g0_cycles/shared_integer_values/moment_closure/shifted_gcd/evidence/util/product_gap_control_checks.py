"""A primitive positive control against the product-of-run-gaps repair."""


def run():
    from fractions import Fraction as F
    from functools import reduce
    from math import gcd

    prime = 17
    aa = (3**13*pow(2,-21,prime))%prime
    bb = (3**14*pow(2,-22,prime))%prime
    cc = pow(8,-1,prime)
    if (aa,bb,cc)!=(11,8,15):
        raise ValueError('affine reduction')
    n = 1
    while pow(aa*bb,n,prime)!=1:
        n += 1
    if n!=16:
        raise ValueError('pair multiplier order')
    word = [13,14]*n+[14,13]*n
    if any(word==word[:j]*(len(word)//j) for j in range(1,len(word)) if len(word)%j==0):
        raise ValueError('primitive return word')
    N = 0
    Q = 1
    for t in word:
        N = 3**t*N+2**(t+5)*Q
        Q *= 2**(t+8)
    D = Q-3**sum(word)
    if D<=0 or gcd(D,N)%prime:
        raise ValueError('common prime in full closing')
    gaps = {str((t,j)):(2**((t+8)*j)-3**(t*j))%prime
            for t in (13,14) for j in (1,2)}
    if any(r==0 for r in gaps.values()):
        raise ValueError('prime divides an individual possible run gap')

    # One physical traversal suffices for an even number of swapped returns.
    u = F(N,D)
    x = 6*u-1
    start = x
    P = [1,1,1,1,1,3,3,1,3,3]
    values = []
    exponents = []
    low = True
    for t in word:
        es = [1]*t if low else P+[7]+[1]*(t-12)+[3]
        for e in es:
            values.append(x)
            z = 3*x+1
            if z.denominator%2==0 or (z.numerator&-z.numerator).bit_length()-1 != e:
                raise ValueError('literal valuation')
            x = z/2**e
            exponents.append(e)
        low = not low
    if x != start or min(values)<=1:
        raise ValueError('positive literal closure')
    period = next(j for j in range(1,len(values)+1)
                  if len(values)%j==0 and all(values[k]==values[k%j] for k in range(len(values))))
    q = start.denominator
    if any(x.denominator!=q for x in values):
        raise ValueError('common reduced denominator')
    ns = [x.numerator for x in values[:period]]
    G = reduce(gcd,(z+q for z in ns))
    out = dict(prime=prime,pair_order=n,word=word,T=sum(word),B=sum(word)+8*len(word),
               N=N,D=D,common=gcd(N,D),gap_residues=gaps,
               literal_primitive_length=period,traversal_length=len(values),
               q=q,G=G,minimum=str(min(values)),
               exponents=exponents[:period],numerators=ns)
    from .support import require
    require((period,len(values),len(set(values)),G) == (864,864,864,6),
            'primitive 864-phase product-gap control')
    require(gcd(N,D).bit_length() == 648 and q.bit_length() == 729,
            'raw cancellation and reduced denominator sizes')
    require(G <= 2*q, 'product-gap control preserves shifted-gcd target')
    print('product-gap control: 864 literal rows, common prime seventeen, shifted gcd six')
    return out
