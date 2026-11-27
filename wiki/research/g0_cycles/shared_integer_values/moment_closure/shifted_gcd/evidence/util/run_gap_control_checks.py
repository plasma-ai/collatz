"""Replay the primitive four-run cancellation control as literal rows."""


def run():
    from fractions import Fraction as F
    from functools import reduce
    from math import gcd

    word = [13]*3+[14]+[13]+[14]*6
    N = 0
    Q = 1
    for t in word:
        N = 3**t*N+2**(t+5)*Q
        Q *= 2**(t+8)
    D = Q-3**sum(word)
    u = F(N,D)
    x = 6*u-1
    start = x
    P = [1,1,1,1,1,3,3,1,3,3]
    exponents = []
    values = []
    low = True
    for t in word*2:
        es = [1]*t if low else P+[7]+[1]*(t-12)+[3]
        for e in es:
            values.append(x)
            z = 3*x+1
            if z.denominator%2==0 or (z.numerator & -z.numerator).bit_length()-1 != e:
                raise ValueError('literal exact valuation')
            x = z/2**e
            exponents.append(e)
        low = not low
    if x != start or min(values)<=1:
        raise ValueError('positive literal closing control')
    period = next(j for j in range(1,len(values)+1)
                  if len(values)%j==0 and all(values[k]==values[k%j] for k in range(len(values))))
    q = start.denominator
    if any(x.denominator != q for x in values):
        raise ValueError('one common reduced denominator')
    ns = [x.numerator for x in values[:period]]
    G = reduce(gcd,(n+q for n in ns))
    out = dict(return_word=word,T=sum(word),N=N,D=D,gcd=gcd(N,D),
               primitive_literal_length=period,traversal_length=len(values),
               exponents=exponents[:period],numerators=ns,q=q,G=G,
               ratio=str(F(G,2*q)),minimum=str(min(values)),
               contracting_run_lengths=[3,1],expanding_run_lengths=[1,6],
               run_gap_mod5=[(2**63-3**39)%5,(3**14-2**22)%5,
                             (2**21-3**13)%5,(3**84-2**132)%5])
    from .support import require
    require((period,len(values),len(set(values)),G,gcd(N,D)) == (300,300,300,6,5),
            'primitive 300-phase common-factor control')
    require(q == 14344656231893821894224718546806596954079574765836353143043429004281339,
            'common reduced denominator of termwise control')
    require(out['run_gap_mod5'] == [1,0,4,0], 'termwise run-gap supplier fails')
    print('termwise common-factor control: 300 literal rows, common factor five, shifted gcd six')
    return out
