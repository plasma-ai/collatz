"""Complete mixed-unit prefixes in the stated cycle-capture grammar."""

from fractions import Fraction

from .common import pi, rank, require, roots_before_descent, shortcut, valuation

PHASES = (1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)


def forward_prefix(n, record):
    """Exclude the even run whose odd endpoint is the first smaller state."""
    out = [n]
    x = pi(n)
    while rank(x) >= record:
        n = shortcut(n)
        out.append(n)
        odd = n//2**valuation(n, 2)
        x = pi(odd)
        require(len(out) < 100000, 'declared finite prefix completes')
    return out


def phase_hit(source, q0, c, values):
    j, v = source
    Y = 3**q0*v-c
    if Y <= 0:
        return None
    A, B = Fraction(3**(j-q0)), Fraction(3**(j-q0)*c-1)
    for a in range(j, len(values)-1):
        X = values[a]
        require(X == A*Y+B, 'actual residual affine pair')
        if A == 1 and B == 0:
            return a
        ex, ey = X % 2, Y % 2
        An = A*Fraction(3**ex, 3**ey)
        B = (3**ex*B+ex-An*ey)/2
        A, Y = An, shortcut(Y)
    return None


def realizations(source, q0, c):
    j, v = source
    Y = 3**q0*v-c
    require(Y > 0, 'positive residual endpoint')
    out = []
    for k in range(1, j-q0+1):
        length = j-k
        states = {(Y, 0): ''}
        for _ in range(length):
            nxt = {}
            for (n, odds), word in states.items():
                nxt[(2*n, odds)] = '0'+word
                if n % 3 == 2:
                    nxt[((2*n-1)//3, odds+1)] = '1'+word
            states = nxt
        for (y, q), word in states.items():
            i = q-q0
            if i < 0 or not y % 2:
                continue
            require(k+i <= j-q0, 'derived mixed-unit parameter bound')
            c0 = Fraction(2**length*v, 3**i)-y
            require(c0 > 0 and c0.denominator == 3**i, 'positive exact ternary denominator')
            z, shadow = y, c0
            for bit in word:
                require(z % 2 == int(bit) and shadow.denominator % 2
                        and shadow.numerator % 2 == int(bit), 'coupled literal shadow word')
                z = shortcut(z)
                shadow = (3*shadow-1)/2 if int(bit) else shadow/2
                require(shadow > 0, 'positive shadow along inverse realization')
            require(z == Y and shadow == c, 'realized endpoints')
            out.append((k, i, y, word, c0))
    return out


def check_compressor():
    cases = [((16, 28223), (21, 1005, 68, 37, 23)),
             ((24, 1104508127), (22, 1380, 97, 48, 28))]
    for source, expected in cases:
        record = rank(source)
        roots = roots_before_descent(source)
        tested = hits = realized = integer_prefixes = 0
        for x in roots:
            values = forward_prefix(rank(x)-1, record)
            for c in PHASES:
                for q0 in range(x[0]):
                    tested += 1
                    if phase_hit(x, q0, c, values) is None:
                        continue
                    hits += 1
                    for k, i, y, _, _ in realizations(x, q0, c):
                        realized += 1
                        integer_prefixes += (k, i) == (1, 0)
                        require(rank(pi(y)) >= record, 'no smaller original-record realization')
        got = (len(roots), tested, hits, realized, integer_prefixes)
        require(got == expected, 'complete evolved grammar scope')
        print('Complete cycle-prefix class-merger test:', source, got, flush=True)


def check_explicit_prefixes():
    for j, v in [(16, 28223), (24, 1104508127), (55, 1), (163, 1), (487, 1)]:
        for d in range(1, j, 2):
            H = 2**j*v-1
            beta = (2**(d+1)-1)//3
            y = (H-beta)//2
            word = '1'+'0'*(d-1)+'1'*(j-1-d)
            n = y
            for bit in word:
                require(n % 2 == int(bit), 'odd-depth prefix parity')
                n = shortcut(n)
            require(n == 3**(j-d)*v-1, 'odd-depth residual endpoint')
    require(shortcut(29) == 44 and shortcut(29, c=-1) == 43
            and shortcut(29, a=5) == 73, 'prefix sign and multiplier controls')
