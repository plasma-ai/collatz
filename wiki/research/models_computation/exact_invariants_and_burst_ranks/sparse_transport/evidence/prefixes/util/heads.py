"""Negative-17-cycle heads, all their eligible depths, and a coupled class."""

from .common import Q, fiber, pi, rank, require, roots_before_descent, shortcut, valuation

ODD_PHASES = (17, 25, 37, 55, 41, 61, 91)


def cycle(c):
    vals = [c]
    n = shortcut(c, c=-1)
    while n != c:
        require(len(vals) < 12, 'native negative-cycle length')
        vals.append(n)
        n = shortcut(n, c=-1)
    return vals


def head(n, c, k):
    require((n+c) % 3**(7*k) == 0, 'head ternary guard')
    p = 2**(11*k)*((n+c)//3**(7*k))-c
    require(p > 0 and p % 2, 'head positive integer')
    z = p
    for phase in cycle(c)*k:
        require(z % 2 == phase % 2, 'head literal parity')
        z = shortcut(z)
    require(z == n, 'head literal endpoint')
    x = pi(p)
    for _ in range(2*k):
        x = Q(x)
    require(x == pi(n), 'head complete quotient clock')
    return p


def check_heads():
    total = 0
    for c in ODD_PHASES:
        word = cycle(c)
        require((len(word), sum(n % 2 for n in word)) == (11, 7), 'cycle word')
        for k in range(1, 7):
            for m in (2, 4, 6, 16, 100):
                n = 3**(7*k)*m-c
                p = head(n, c, k)
                require(9**(2*k)*(p+1)**8 < 8**(2*k)*(n+1)**8, 'head payment')
                total += 1
    for z in range(100):
        n = 8731+34992*z
        p = head(n, 17, 1)
        require(p == 8175+32768*z and pi(n) == (2, 2183+8748*z), 'new head class')
        d = valuation(n-1, 3)
        u = (n-1)//3**d
        s = valuation(1+2**(2*d-1)*u, 3)
        require((d, s, valuation(n+5, 3)) == (2, 1, 1), 'old direct guards fail')
        total += 1
    require(total == 310, 'head finite scope')
    require(2**82 < 3**52 and 2**751 < 3**474, 'coefficient payment bounds')
    modulus = 3**117
    z = (-(1+8*22834846)*pow(8*2**76, -1, modulus)) % modulus
    require(z == 64923225649723316235640600390443686132299434374300354349,
            'coupled residue reconstruction')
    H = 2**16*(28223+2**60*81*z)-1
    u = (H-1)//81
    require((valuation(H-1, 3), valuation(1+128*u, 3)) == (4, 1),
            'coupled low-secondary class')
    p = head(1+144*u, 17, 17)
    x = pi(p)
    for _ in range(36):
        x = Q(x)
    require(x == pi(H), 'composed excursion endpoint')
    require(2**1420 < 3**896 and 9**36*rank(pi(p))**8 < 8**36*(H+1)**8,
            'composed original-record payment')
    require(shortcut(8175) % 2 == 1 and shortcut(8175, c=-1) % 2 == 0
            and shortcut(8175, a=5) % 2 == 0, 'head native-map controls')


def check_head_panels():
    cases = [((16, 28223), 21, 0), ((55, 1), 19, 0), ((163, 1), 110, 21),
             ((487, 1), 341, 25), ((1459, 1), 1099, 55),
             ((24, 1104508127), 22, 0), ((19, 1), 14, 0),
             ((16, 28223+2**60*81), 18, 0), ((16, 28223+2**61*81), 17, 0)]
    for source, layers, eligible in cases:
        roots = roots_before_descent(source)
        require(len(roots) == layers, 'head target scope')
        count = 0
        for x in roots:
            H = rank(x)-1
            d = valuation(H-1, 3)
            u = (H-1)//3**d
            for i in range(d+1):
                rung = pi(1+4**i*3**(d-i)*u)
                end = rung
                for _ in range(i):
                    end = Q(end)
                require(end == x, 'excursion rung replay')
                for n in fiber(rung):
                    for c in ODD_PHASES:
                        for k in range(1, valuation(n+c, 3)//7+1):
                            p = head(n, c, k)
                            require(rank(pi(p)) >= rank(source), 'no original-record improvement')
                            count += 1
        require(count == eligible, 'complete valuation-limited head count')
