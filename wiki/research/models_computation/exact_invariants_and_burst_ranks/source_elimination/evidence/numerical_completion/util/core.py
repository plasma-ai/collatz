"""Exact packet constants and literal affine arithmetic; no convergence premise."""
from fractions import Fraction

D = 3**23
C0 = 452462283127
N0 = 181549864782
P = 188286357654
JSTAR = 1459496671757834122103436258709470307111638647474261862182822545006511862668855
SOURCE = 'OOE'*10+'EOOO'
FIXTURES = (('jstar', JSTAR), ('jstar+2^256', JSTAR+2**256),
            ('jstar+2^1160', JSTAR+2**1160))


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(x, m=3, c=1):
    return (m*x+c)//2 if x & 1 else x//2


def affine(word, m=3, c=1):
    a, beta = 0, 0
    for k, letter in enumerate(word):
        if letter == 'O':
            a += 1
            beta = m*beta+c*2**k
    return a, beta


def replay(x, word, m=3, c=1):
    for letter in word:
        check((x & 1) == (letter == 'O'), 'wrong native letter')
        x = step(x, m, c)
    return x


def source_checks():
    check(D == 94143178827 and P == 2*D and N0 % 3 == 0,
          'packet constants')
    check(pow(2, P, 3*D) == 1 and
          pow(2, N0+36, 3*D) == C0 % (3*D),
          'full divisor and canonical source residue')
    check((pow(2, P, 3**25)-1) % 3**25 == 3**24,
          'exact first varying ternary digit')
    modulus = 1 << 40
    n = (-C0*pow(D, -1, modulus)) % modulus
    word = ''
    for _ in SOURCE:
        word += 'O' if n & 1 else 'E'
        n = step(n)
    check(word == SOURCE and affine(SOURCE) == (23, C0-5*2**34),
          'literal packet prefix and full affine constant')
    check(C0-D > 4*2**34 and 2**36 < D < 2**37,
          'positive shifted offset and source price coefficients')
    check((2**37-D)*2**39 > C0-D and N0 > 40,
          'uniform 2^(N-1) < R < 2^N')
    check((-C0*pow(D, -1, 16)+1) % 16 == 12,
          'canonical rank is 12 modulo 16')
    return True


def control_cycles():
    rows = []
    for m, c, seed in ((3,-1,5), (3,-1,17), (5,1,13), (5,1,17)):
        orbit, x = [], seed
        while x not in orbit:
            check(len(orbit) < 100, 'control cycle did not close')
            orbit.append(x)
            x = step(x, m, c)
        check(x == seed, 'complete named control cycle')
        word = ''.join('O' if z & 1 else 'E' for z in orbit)
        a, beta = affine(word, m, c)
        check(2**len(word)*seed == m**a*seed+beta,
              'complete control affine equation')
        check(replay(seed, word, m, c) == seed, 'control parity replay')
        rows.append(dict(m=m, c=c, seed=seed, cycle=orbit,
                         word=word, affine_constant=beta))
    check([r['affine_constant'] for r in rows] == [-5, -2363, 39, 51],
          'four full control constants')
    check(Fraction(1,4)+Fraction(1,3)*Fraction(9,4) == 1,
          '3-adic squared weight')
    check(Fraction(1,4)+Fraction(1,5)*Fraction(25,4) == Fraction(3,2),
          '5-adic squared weight differs')
    return rows
