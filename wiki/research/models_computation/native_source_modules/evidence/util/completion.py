"""Author replay of the guarded native BB cylinder, with all checks active under -O.

The infinite argument and completion-minimum deduction are in the completion_minimum.md. No finite sample proves acquisition of the cylinder.
"""
from fractions import Fraction as F
from itertools import product

from util.checks import require as _require


def check(p, why):
    _require(why, p)


def affine(word, a=3, b=1):
    slope, shift = F(1), F(0)
    for bit in word:
        slope *= F(a if bit == '1' else 1, 2)
        shift = (a*shift+b)/2 if bit == '1' else shift/2
    return slope, shift


def follow(n, word, a=3, b=1):
    states = [n]
    for bit in word:
        check(states[-1] % 2 == int(bit), 'entire literal native parity')
        states.append((a*states[-1]+b)//2 if bit == '1' else states[-1]//2)
        check(states[-1] > 0, 'positive ordinary native state')
    return states


def run():
    check(5**40 < 2**55*3**24, 'reciprocal word-count certificate')
    check(3**24 < 2**39, 'reciprocal endpoint-compression certificate')
    check(3**40 < 2**79, 'reciprocal terminal-correction certificate')
    blocks = 'AAABBABBABABAA'
    encode = lambda text: ''.join({'A': '110', 'B': '101'}[c] for c in text)
    output = lambda text: ''.join({'A': '110', 'B': '011'}[c] for c in text)
    word = encode(blocks)
    head = '111111111010111011101110101010100111110010'
    A, B = affine(word), affine(head)
    p, q = F(5, 2), F(15, 2)
    donor = F(5, 6), F(19, 6)
    check((len(word), word.count('1'), len(head), head.count('1')) == (42, 28, 42, 29),
          'both original clocks')
    check((B[0]*donor[0], B[0]*donor[1]+B[1]) == (p*A[0], p*A[1]+q),
          'both coefficients of the complete original head')
    check(p*A[0]/B[0] == F(5, 6), 'original completion price')
    for c in 'AB':
        ai, bi = affine(encode(c))
        ao, bo = affine(output(c))
        check((ao*p, ao*q+bo) == (p*ai, p*bi+q), 'exact common future conjugacy')
    witnesses = []
    for bits in product('AB', repeat=5):
        tail = ''.join(bits)
        whole = encode(blocks+tail+'AA')
        slope, constant = affine(whole)
        M = len(whole)
        den = 2**M
        check((slope*den).denominator == (constant*den).denominator == 1, 'full affine clearing')
        lift = -int(constant*den)*pow(int(slope*den), -1, den) % den
        lift += den*((1-lift)*pow(den, -1, 3) % 3)
        for repeat in [0, 1, 7]:
            n = lift+3*den*repeat
            b = donor[0]*n+donor[1]
            check(n > 19 and n % 3 == 1 and b.denominator == 1 and 0 < b < n,
                  'whole unchanged source and donor guards')
            b = int(b)
            full = follow(n, whole)
            xx = follow(n, word)
            yy = follow(b, head)
            check(F(yy[-1]) == p*xx[-1]+q, 'actual complete head endpoint')
            xf = follow(xx[-1], encode(tail))
            yf = follow(yy[-1], output(tail))
            for j in range(0, 3*len(tail)+1, 3):
                check(F(yf[j]) == p*xf[j]+q, 'every common native boundary')
            witnesses.append(dict(source=n, donor=b, tail=tail,
                                  original_prefix=xx, donor_prefix=yy,
                                  source_continuation=xf, donor_continuation=yf))
    # The native signed map requires the opposite constants and source residue.
    Am, Bm = affine(word,3,-1), affine(head,3,-1)
    check((Bm[0]*donor[0], Bm[0]*(-donor[1])+Bm[1]) == (p*Am[0], p*Am[1]-q),
          'minus-map native constants')
    for n in range(1, 18, 2):
        check((F(5*n-19,6).denominator == 1) == (n % 3 == 2), 'minus native source residue')
    # Solve the two quinary companion constant equations, and pay the denominator.
    pq, qq = F(7,2), F(35,34)
    for c in 'AB':
        ai, bi = affine(encode(c),5,1)
        ao, bo = affine(output(c),5,1)
        check((ao*pq,ao*qq+bo) == (pq*ai,pq*bi+qq), 'quinary companion forced coefficients')
    check(all((119*n+35) % 17 == 1 for n in range(17)), 'quinary ordinary-integrality obstruction')
    # Actual small sources exclude n<=19 from any global divergent minimum.
    small = []
    for n in range(1, 20):
        v, seen = n, set()
        while v != 1:
            check(v not in seen, 'small source has no other cycle')
            seen.add(v)
            v = (3*v+1)//2 if v % 2 else v//2
        small.append([n,len(seen)])
    check(len(witnesses) == 96, 'complete stated finite scope')
    print('96 literal native continuations, both complete original coefficients and clocks, price5/6, signed/quinary constants, three reciprocal certificates, and sources1..19 passed.')

    return dict(witnesses=witnesses,small=small)
