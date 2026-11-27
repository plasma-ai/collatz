"""Exact literal reset witnesses for the proposed clipped counters."""

from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def v2(n):
    require(n > 0, 'positive valuation argument')
    return (n & -n).bit_length()-1


def target(n):
    require(n > 1, 'nonhalting source')
    return (3*n+1)//2 if n & 1 else n//2


def cost(n, a0, a1, c, theta):
    odd = n >> v2(n)
    length = odd.bit_length()
    return (c*n.bit_length()
            + a0*max(F(), v2(odd+1)-theta*length)
            + a1*max(F(), v2(3*odd+5)-theta*length))


def literal_path(source, parities):
    n = source
    for parity in parities:
        require(n > 1 and n % 3 and n % 2 == parity,
                'literal guarded unit source')
        n = target(n)
    require(n > 0 and n % 3, 'unit endpoint')
    return n


def replay_counter_resets():
    one, two = 0, 0
    for a in (1, 2, 7):
        for c in (0, 1, 5):
            for theta in (F(0), F(1, 4), F(1, 2), F(3, 4)):
                r = 5
                while a*(1-theta)*r <= c+a+1:
                    r += 6
                source = (2**(r+2)-5)//3
                end = 2**r-1
                require(3*source == 2**(r+2)-5, 'integral first source')
                require(literal_path(source, (1, 0)) == end,
                        'two-step reset endpoint')
                require(v2(source+1) == 1 and source.bit_length() == r+1,
                        'first source valuation and length')
                require(v2(end+1) == r and end.bit_length() == r,
                        'first endpoint valuation and length')
                difference = cost(source, a, 0, c, theta)-cost(end, a, 0, c, theta)
                require(difference <= c+a-a*(1-theta)*r < 0,
                        'strictly negative two-step cost difference')
                one += 1
    require(cost(41, 2, 0, 1, F(1, 2))-cost(62, 2, 0, 1, F(1, 2)) == -5,
            '41 to 62 counterexample')
    require(cost(41, 2, 0, 1, F(1, 2))-cost(31, 2, 0, 1, F(1, 2)) == -4,
            '41 to 31 total difference')

    r, y = 16, 17
    source, end = 1980641, 1114111
    require((16*2**r*y-41) % 27 == 0 and y % 2 == 1,
            'two-centre whole-source congruence')
    require(9*source == 16*2**r*y-23 and end == 2**r*y-1,
            'two-centre affine endpoints')
    require(literal_path(source, (1, 0, 1, 0)) == end,
            'four-step reset endpoint')
    require(v2(source+1) == 1 and v2(3*source+5) == 3 and v2(end+1) == r,
            'two-centre source and target valuations')
    require(source.bit_length() == end.bit_length() == 21,
            'two-centre equal lengths')
    for a0 in (1, 3):
        for a1 in (1, 7):
            for c in (0, 5):
                for theta in (F(1, 4), F(1, 2), F(3, 4)):
                    difference = (cost(source, a0, a1, c, theta)
                                  - cost(end, a0, a1, c, theta))
                    require(difference == -a0*(16-21*theta) < 0,
                            'exact negative four-step difference')
                    two += 1
    return one, two
