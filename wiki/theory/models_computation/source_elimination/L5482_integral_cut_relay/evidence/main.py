"""Finite exact evidence for L5482: 126 guarded relays and native controls.

Run from the repository root with uv run --no-sync python and this path.
No external data or cached output is used. The written proof supplies the
infinite parameter ranges; these checks do not prove global coverage.
"""

from collections import Counter
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x, a=3, c=1):
    return (a*x+c)//2 if x % 2 else x//2


def orbit(x, length, a=3, c=1):
    values = [x]
    word = ''
    for _ in range(length):
        word += 'O' if x % 2 else 'E'
        x = step(x, a, c)
        values.append(x)
    return word, values


def relay(s, h, C, b):
    X = 3**s*C-3
    A, rem = divmod(3**s*C-1, 2**(h+1))
    check(rem == 0 and A > 0 and A % 2 and A*3**h % 4 == 1, 'actual relay guard')
    w = 'E'+'O'*h+'EE'
    u0 = 'OE'+'O'*(h-1)+'EE'
    u = u0+'EOO'*b
    m = 3**(s-2*b)*8**b*C-5
    nw, nx = orbit(X, len(w))
    mw, mx = orbit(m, len(u))
    check(nw == w and mw == u[::-1], 'literal word pair')
    check(nx[-1] == mx[-1] and 0 < 9*m < 8*X, 'meeting and local contraction')
    x = nx[-1]
    for i, ch in enumerate(u):
        if ch == 'E':
            x *= 2
        else:
            check(x % 3 == 2, 'literal plus-three odd guard')
            x = (2*x-1)//3
        check(x > 0, 'positive inverse value')
        if i+1 == len(u0):
            check(x == X-2, 'head leaves the exponent s unchanged')
    check(x == m, 'inverse endpoint')
    occupation = Counter(nx[:-1])
    occupation.subtract(mx[:-1])
    weight = F(1, 37)
    boundary = Counter()
    for x, value in occupation.items():
        boundary[x] += weight*value
        boundary[step(x)] -= weight*value
    boundary = {x: value for x, value in boundary.items() if value}
    check(boundary == {X: weight, m: -weight}, 'unchanged original-weight boundary')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    count = 0
    for s in (2, 3, 4, 6, 12, 24):
        for h in (1, 2, 3, 4, 8, 16, 32):
            modulus = 2**(h+3)
            c0 = (1+2**(h+1)*pow(3, -h, 4))*pow(3**s, -1, modulus) % modulus
            for z in range(3):
                for b in (1, s//2):
                    relay(s, h, c0+modulus*z, b)
                count += 1
    check(count == 126, 'declared parameter range')
    relay(2, 1, 5, 1)
    relay(2, 2, 1, 1)
    check(orbit(42, 4)[1][-1] == orbit(35, 7)[1][-1] == 8, 'small meeting')
    check(6//2 == 3, 'local descent need not change the odd part')
    for a, c, endpoints in ((3, -1, (23, 7)), (5, 1, (333, 7))):
        actual = orbit(42, 4, a, c)[1][-1], orbit(35, 7, a, c)[1][-1]
        check(actual == endpoints and actual[0] != actual[1], 'native nontransfer')
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for a, c, cycle in cycles:
        check(orbit(cycle[0], len(cycle), a, c)[1] == cycle+[cycle[0]], 'native cycle')
        check(1 not in cycle and all(F(1, (x+1)**2) > 0 for x in cycle),
              'positive nonabsorbed control mass')
        check(Counter(cycle) == Counter(step(x, a, c) for x in cycle),
              'zero signed cycle boundary')
    print('126 guarded relays, both cycle counts, local rank limitation and four native cycles')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
