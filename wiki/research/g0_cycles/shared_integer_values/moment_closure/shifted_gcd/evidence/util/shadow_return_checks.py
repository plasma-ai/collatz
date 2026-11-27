"""Exact declared first tests for zero-shadow return templates.

These are construction obstructions, not exclusions of positive cycles.
All inputs and finite domains are defined here; no search cache is read.
"""

from fractions import Fraction
from functools import lru_cache

from util.support import require


def valuation(n):
    require(n != 0, 'nonzero shadow valuation input')
    return (n & -n).bit_length() - 1


@lru_cache(maxsize=None)
def numerator(word):
    c, e = 0, 0
    for k in word:
        c = 3*c + 2**e*((8**k-1)//7)
        e += 1+3*k
    return c, e


def beta(word):
    b = Fraction(0)
    for k in word:
        b = (3*b+(8**k-1)//7)/(2*8**k)
    return b


def run():
    # The prose proof reduces all drop sizes and tail lengths to these j.
    tested = 0
    for j in range(1, 1025):
        p = 3**(3*j)
        first_order = valuation(p-1)
        if first_order % 3:
            continue
        k = first_order//3
        tested += 1
        require(valuation(p*(8**k-1)+1) <= 3*(j+k),
                'necessary long-tail crossing valuation fails')
    require(tested == 293, 'all 1024 j reduced to 293 possible first Q drops')
    require(valuation(3**2*(2**3-1)+1) == 6,
            'generic exponent bound fails outside the shared delta condition')

    remaining = (8048, 8192, 8503, 8608, 8936, 9047, 9152, 9242, 9559,
                 9712, 9767, 9840, 10240, 10455, 10472, 10664, 10880, 11176, 11200)
    cases = (
        (9840, (0, 0, 0, 0, 1, 0, 0, 1, 0, 0), -1773, 1),
        (10240, (0,)*11+(1,), -33215, 2),
        (10455, (1, 0, 0, 0, 1, 0, 0, 0), -837, 1),
        (10880, (0,)*7+(1, 1, 1), -245, 1),
        (11200, (0,)*6+(1,)+(0,)*4+(1,), -4541, 1),
    )
    require(tuple(a for a in remaining if a % 5 == 0) == tuple(row[0] for row in cases),
            'every remaining fifth-level offset divisible by five is covered')
    for a, word, last, forbidden in cases:
        u = -a//5
        for k in word:
            require(u != 0 and valuation(3*7*u-1) == 3*k,
                    'exact allowed auxiliary negative row')
            n = 3*u+(8**k-1)//7
            require(n % (2*8**k) == 0, 'ordinary negative row is integral')
            u = n//(2*8**k)
        require(u == last and valuation(21*u-1) == forbidden and forbidden % 3 != 0,
                'auxiliary negative shadow encounters its stated forbidden row')

    # Check the one-drop/two-drop numerator formula against affine composition.
    identity_checks = 0
    for j in (1, 2, 4):
        for l in (j+1, j+3):
            for hp in (1, 2, 4):
                hq = hp+l-j
                for k in range(1, hq):
                    for s in (1, 6, 30):
                        p = 3*j+1+s
                        for v in (1, 3*j, 3*j+1, p-1):
                            P = (0,)*(3*j)+(hp,)+(0,)*s
                            Q = [0]*p
                            Q[0], Q[v] = k, hq-k
                            c = 3**s*(3**(3*j)*((8**k-1)//7)-(8**hp-1)//7)
                            c += 3**(3*j+s-v)*2**(v+3*k)*((8**(hq-k)-1)//7)
                            require(Fraction(c, 2**(s+1+3*hp)) == 8**l*beta(Q)-beta(P),
                                    'two independent exact tail-constant calculations')
                            identity_checks += 1
    require(identity_checks == 720, 'declared tail identity sample domain')

    # The next repair has two drops on each path. This is only a finite test.
    templates, integers, crossings = 0, 0, 0
    for l in range(2, 9):
        for j in range(1, min(2, l-1)+1):
            for first_p in (1, 2):
                for second_p in (1, 2):
                    for wait in range(1, 6):
                        for trailing in range(4):
                            P = (0,)*(3*j)+(first_p,)+(0,)*(wait-1)+(second_p,)+(0,)*trailing
                            cp, ep = numerator(P)
                            hq = first_p+second_p+l-j
                            for position in range(1, len(P)):
                                for first_q in range(1, hq):
                                    Q = [0]*len(P)
                                    Q[0], Q[position] = first_q, hq-first_q
                                    cq, eq = numerator(tuple(Q))
                                    require(eq-ep == 3*(l-j), 'two-tail slope compatibility')
                                    templates += 1
                                    an = 8**j*cq-cp
                                    if an % 2**ep:
                                        continue
                                    A = an//2**ep
                                    integers += 1
                                    crossings += int(8**l-1 < 21*A and 14*A < 8**l-1)
    require((templates, integers, crossings) == (52920, 17, 0),
            'complete stated two-drop/two-drop first-test domain')
    print('zero shadows: five exact forbidden paths; 1024 long-tail parameters; 52920 double-tail templates')
