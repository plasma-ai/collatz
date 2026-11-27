"""Exact instances of the infinite ordinary family refuting L10332.

The proof is on the refutation page. Witnesses use middle cofactor five.
Large integers are recomputed; only compact witness parameters are returned.
"""
from fractions import Fraction as F


def need(test, message):
    if not test:
        raise ValueError(message)


def v2(x):
    need(x > 0, 'positive valuation argument')
    return (x & -x).bit_length()-1


def witness(c):
    modulus = 1 << (c+4)
    target = ((1 << (c+3))-1)*pow(5, -1, modulus) % modulus
    b = 1
    for j in range(3, c+4):
        current = 1 << (j+1)
        if pow(3, b, current) != target % current:
            b += 1 << (j-2)
        need(pow(3, b, current) == target % current, 'power-of-three lift')
    period = 1 << (c+2)
    # b is odd already.  Reconcile b=2 mod 3 with its exact dyadic class.
    for j in range(3):
        candidate = b+j*period
        if candidate % 3 == 2:
            b = candidate
            break
    while b < c+10:
        b += 3*period
    need(b % 6 == 5 and pow(3, b, modulus) == target, 'simultaneous congruences')
    r, rem = divmod(5*(1 << (b+2))-1, 9)
    need(rem == 0 and r > 0 and r % 2, 'ordinary source cofactor')
    p = 3**b
    W, rem = divmod(3*(5*p+1), 8)
    need(rem == 0 and v2(W) == c, 'exact third ascent length')
    need(9*r+1 == 5*(1 << (b+2)), 'same middle cofactor in first descent')
    need(3**(b+1)*5+3 == 8*W, 'same middle cofactor in second descent')
    need(v2(9*r-1) == 1, 'first descent exponent two')
    need(v2(15*p-1) == 2, 'second descent exponent three')
    B = 1 << (b+5)
    need(0 < r < B and 16*r >= B, 'least source lies in proved safe region')
    P = 3**(b+3)
    C = 3**(b+1)+3*(1 << (b+2))
    need(P*r+C == B*W, 'base residue and quotient identity')
    d = b+c-2
    need((1 << d) > r, 'one-bit bound fails')
    need(80*(1 << d) > 9*(1 << c)*r, 'unbounded failure ratio')
    if c <= 10:
        need(3**d <= (1 << d)*r*r, 'original R3 inequality still holds')
    return dict(a=1, b=b, c=c, e=2, f=3, middle_cofactor=5,
                source_cofactor_bits=r.bit_length(),
                quotient_bits=W.bit_length(),
                lower_bound_on_one_bit_ratio=str(F(9*(1 << c), 80)))


def check():
    result = dict(formula='r=(5*2^(b+2)-1)/9, W=3*(5*3^b+1)/8',
                  witnesses=[witness(c) for c in range(4, 17)])
    need([row['b'] for row in result['witnesses']] == [149,53,629,1013,245,1781,10997,4853,41717,66293,17141,312053,115445], 'exact lifted family')
    return result
