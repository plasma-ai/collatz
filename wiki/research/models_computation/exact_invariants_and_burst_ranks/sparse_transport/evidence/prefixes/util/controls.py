"""Carry invariant, boundary witnesses, and native positive-source controls."""

from collections import Counter
from fractions import Fraction

from .common import Q, iterate, pi, quotient_prefix, rank, require, shortcut


def check_carries():
    count = runs = 0
    for h in range(7):
        for B in range(-40, 0):
            for Y in range(1, 65):
                X = 3**h*Y+B
                if X <= 0:
                    continue
                ex, ey = X % 2, Y % 2
                hp = h+ex-ey
                Ap = Fraction(3)**hp
                Bp = (3**ex*B+ex-Ap*ey)/2
                require(shortcut(X) == Ap*shortcut(Y)+Bp, 'literal pair update')
                if hp >= 0:
                    require(Bp.denominator == 1 and Bp <= -1, 'negative carry invariant')
                count += 1
        for r in range(1, 13):
            for z in (1, 3, 17):
                X, Y = 3**h*2**r*z-1, 2**r*z
                for t in range(r):
                    require(X % 2 == 1 and Y % 2 == 0, 'mismatch phase letters')
                    X, Y = shortcut(X), shortcut(Y)
                    require(X == 3**(h+t+1)*Y-1, 'mismatch phase compression')
                hp = h+r-1
                require(Y == z and X % 2 == 0, 'mismatch phase exit parity')
                require(shortcut(X) == 3**hp*shortcut(Y)-(1+3**hp)//2,
                        'mismatch phase exit carry')
                runs += 1
    require((count, runs) == (16752, 252), 'carry test scope')
    H, y = 1849622527, 924811263
    require(iterate(H, 19) == 9*iterate(y, 18)-1, 'principal negative-carry entry')
    require((iterate(H, 94), iterate(y, 93)) == (1319524756, 1319524931),
            'principal negative-carry endpoint')


def check_boundaries():
    require(Q((3, 1)) == (1, 7) and Q((1, 7)) == (2, 1), 'height-seven descent')
    for p in [(1, 1), (2, 1)]:
        require(rank(p) < 8 and Q(p) == (1, 1), 'all smaller height-seven states')
    H, p = 1849622527, 1647545611
    require(iterate(H, 95) == iterate(p, 14), 'literal quotient-boundary merger')
    require(iterate(H, 94) < H and all(iterate(H, t) >= H for t in range(94)),
            'first ordinary descent boundary')
    xx, yy = quotient_prefix(H, 95), quotient_prefix(p, 14)
    joins = [(a, b, x) for a, x in enumerate(xx) for b, y in enumerate(yy) if x == y]
    require(min(joins, key=lambda row: row[0]+row[1]) == (21, 6, (1, 164940595)),
            'first quotient-boundary meeting')
    require(rank(pi(p)) == p+1 and 9**27*(p+1)**8 > 8**27*(H+1)**8,
            'boundary witness fails charge payment')
    require(9*(p+1) > 8*(H+1), 'boundary witness fails constant record factor')
    H = 2**55-1
    for d, qb in [(3, 8), (5, 10)]:
        p = (H-(2**(d+1)-1)//3)//2
        xx, yy = [pi(H)], [pi(p)]
        for _ in range(7):
            xx.append(Q(xx[-1]))
        for _ in range(qb):
            yy.append(Q(yy[-1]))
        require(xx[-1] == yy[-1], 'positive odd-depth quotient merger')
        require(9**(7+qb)*rank(pi(p))**8 < 8**(7+qb)*(H+1)**8,
                'positive odd-depth original payment')
        if d == 3:
            require(max(map(rank, xx+yy)) == 87224605504560089535585254,
                    'positive witness inside the finite search envelope')
        else:
            require(9*rank(pi(p)) < 2*(H+1), 'depth-five canonical contraction')
    require(iterate(47, 26) == 283 and 283 == 6*47+1,
            'counterexample to unqualified no-sideways-merger assertion')


def check_native_cycles():
    def burst(n, a, c):
        while n % 2:
            n = shortcut(n, a, c)
        while not n % 2:
            n //= 2
        return n

    for a, c, cycle in [(3, -1, (5,)), (3, -1, (17, 41)),
                        (5, 1, (13,)), (5, 1, (17, 27))]:
        for n, nxt in zip(cycle, cycle[1:]+cycle[:1], strict=True):
            require(burst(n, a, c) == nxt, 'native complete-burst cycle')
        for horizon in (12, 24):
            visits = Counter(cycle[t % len(cycle)] for t in range(horizon))
            require(sum(v*v for v in visits.values()) == horizon*horizon//len(cycle),
                    'persistent native-cycle quadratic energy')
    for horizon in (12, 24):
        require(sum(v*v for v in Counter(range(horizon)).values()) == horizon,
                'persistent simple-ray linear energy')


def check_common_phases():
    phases = (1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)
    count = 0
    for c in phases:
        word = [c]
        n = shortcut(c, c=-1)
        while n != c:
            require(len(word) < 12, 'known common-cycle phase')
            word.append(n)
            n = shortcut(n, c=-1)
        length = len(word)
        for turns in (1, 2, 3):
            for lift in (1, 3, 7, 17, 31):
                z = 2*c+lift
                Y = 2**(length*turns)*z-c
                X = 2*Y+c
                shadow = c
                for t in range(length*turns):
                    require(X % 2 == Y % 2 == shadow % 2, 'common phase literal letters')
                    X, Y = shortcut(X), shortcut(Y)
                    shadow = shortcut(shadow, c=-1)
                    require(X == 2*Y+shadow, 'common phase pair identity')
                    # The exact remaining binary fuel is length*turns-t-1.
                    fuel = Y+shadow
                    require(fuel > 0 and (fuel & -fuel) == 2**(length*turns-t-1),
                            'common phase dyadic fuel')
                require(shadow == c and X % 2 != Y % 2, 'first common-phase mismatch')
                if c % 2:
                    A, B = Fraction(6), Fraction(3*c+1, 2)
                else:
                    A, B = Fraction(2, 3), Fraction(c, 2)-Fraction(1, 3)
                require(shortcut(X) == A*shortcut(Y)+B, 'common-phase mismatch exit')
                count += 1
    require(count == 225, 'common-cycle phase scope')


def check_lifted_companion():
    def affine(n, length):
        A, B, word = Fraction(1), Fraction(0), ''
        for _ in range(length):
            odd = n % 2
            A = 3**odd*A/2
            B = (3**odd*B+odd)/2
            word += str(odd)
            n = shortcut(n)
        return n, A, B, word

    H0 = 2**55-1
    x = affine(H0, 81)
    y = affine((H0-5)//2, 80)
    require(x[0] == y[0] and x[3].count('1') == y[3].count('1') == 63,
            'lifted companion base words')
    require(x[1] == y[1]/2 and x[2] == y[2]-5*y[1]/2,
            'lifted companion affine identity')
    for z in (0, 1, 2, 3, 7, 31, 255):
        H = H0+3*2**81*z
        p = (H-5)//2
        xx, yy = affine(H, 81), affine(p, 80)
        require(xx[0] == yy[0] and xx[3] == x[3] and yy[3] == y[3],
                'literal binary class lifts')
        require(rank(pi(H)) == H+1 and rank(pi(p)) == p+1, 'canonical class lifts')
        xs, ys = quotient_prefix(H, 81), quotient_prefix(p, 80)
        require(xs[-1] == ys[-1] and len(xs)+len(ys)-2 <= 15,
                'variable quotient-clock correction bound')
        require(9**15*(p+1)**8 < 8**15*(H+1)**8, 'whole-class sufficient payment')
    require(9**15 < 2**8*8**15, 'half-rank pays fifteen quotient letters')
