"""Exact finite evidence for L5481.

Run with uv run --no-sync python and this repository-relative path. Checks
544 fixed-point resets, 735 three-parameter resets, the retained witness,
literal inverse guards, rational shadows, signed weighted boundaries and
four native control cycles. The written proof supplies the infinite ranges.
Uses only exact Python arithmetic and assets/witness.json; a few seconds.
No global coverage or independent verification is claimed.
"""

import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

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


def rank(x):
    z = x+1
    scale = 1
    while z % 3 == 0:
        z //= 3
        scale *= 2
    return z*scale


def merger(n, p, w, u, decreasing=True):
    nw, nx = orbit(n, len(w))
    pw, px = orbit(p, len(u))
    check(nw == w and pw == u[::-1], 'literal forward words')
    check(nx[-1] == px[-1], 'unequal-time meeting')
    check(p > 0 and (p < n or not decreasing), 'positive endpoint and required descent')
    x = nx[-1]
    for ch in u:
        if ch == 'E':
            x *= 2
        else:
            check(x % 3 == 2, 'literal plus-three guard')
            x = (2*x-1)//3
        check(x > 0, 'positive inverse value')
    check(x == p, 'inverse endpoint')
    occupation = Counter(nx[:-1])
    occupation.subtract(px[:-1])
    mass = F(4, (n+1)**2)
    boundary = Counter()
    for x, multiplicity in occupation.items():
        boundary[x] += mass*multiplicity
        boundary[step(x)] -= mass*multiplicity
    boundary = {x: value for x, value in boundary.items() if value}
    expected = Counter({n: mass})
    expected[p] -= mass
    expected = {x: value for x, value in expected.items() if value}
    check(boundary == expected, 'original-mass signed boundary')
    return nx, px


def shadow_return(v, u, root):
    gamma = F(-7, 2)
    for ch in v:
        gamma = gamma/2 if ch == 'E' else (3*gamma+1)/2
    check(gamma.denominator == 2**(len(v)+1), 'exact dyadic cut length')
    for ch in u:
        if ch == 'E':
            gamma *= 2
        else:
            check((2*gamma.numerator-gamma.denominator) % 3 == 0,
                  'shadow inverse guard')
            gamma = (2*gamma-1)/3
        check(gamma.denominator % 3 != 0, 'intermediate 3-integral shadow')
    check(gamma == -root, 'shadow root')


def fixed_point(l, C):
    check(l >= 1 and C > 0 and C % 2 and 9**l*C % 64 == 13, 'fixed-point guard')
    n = 2**(3*l+1)*C-5
    p = 2**(2*l-1)*C-1
    w = 'OOE'*l+'O'+'E'*5+'O'
    u = 'EEOOOE'+'O'*(2*l-1)
    nx, px = merger(n, p, w, u)
    check(len(w) == 3*l+7 and len(u) == 2*l+5, 'fixed-point clocks')
    check(p % 2 and 8*p < n, 'uniform eighth value contraction')
    if n % 3 == 0:
        check(rank(n) == n+1 and 6*rank(p) < rank(n), 'sixth rank contraction')
    return n, p, nx, px


def three_parameter(l, j, h, z):
    modulus = 2**(3*j+h+4)
    b = pow(3, h+1, 4)
    a0 = (1+2**(h+1)*b)*pow(9**j, -1, 2**(h+3)) % 2**(h+3)
    c0 = (2**(3*j+1)*a0-1)*pow(9**l, -1, modulus) % modulus
    C = c0+z*modulus
    U = 9**l*C
    A = (U+1)//2**(3*j+1)
    B = (9**j*A-1)//2**(h+1)
    check(A > 0 and A % 2 and U+1 == 2**(3*j+1)*A, 'second packet valuation')
    check(B > 0 and B % 4 == b and 9**j*A-1 == 2**(h+1)*B, 'odd-run valuation')
    tail = 'EEEEOO' if j == 1 else 'EEOE'+'OOE'*(j-2)+'OEEOO'
    v = 'OOE'*j+'E'+'O'*h+'EE'
    u0 = 'OE'+'O'*(h-1)+tail
    check(len(u0) == len(v)+1 and u0.count('O') == v.count('O'),
          'head length and odd allowance')
    shadow_return(v, u0, 10)
    n = 2**(3*l+1)*C-5
    p = (3*n-5)//4
    w = 'OOE'*l+'OE'+v
    u = u0+'OOE'*(l-1)+'OO'
    merger(n, p, w, u)
    check(len(w) == 3*l+3*j+h+5 and len(u) == len(w)-2, 'three-parameter clocks')
    check(p % 2 and 4*p == 3*n-5 and 4*p < 3*n, 'three-quarter value contraction')
    if n % 3 == 0:
        check(4*rank(p) < 3*rank(n), 'three-quarter rank contraction')
    if (l, j, h, z) == (1, 1, 1, 2):
        check((C, n, p, rank(n), rank(p)) == (535, 8555, 6415, 5704, 6416),
              'rank-hypothesis counterexample recomputed')
        check(n % 3 != 0 and rank(p) > rank(n),
              'value contraction alone does not imply canonical-rank contraction')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    shadow_return('EEEEO', 'EEOOOE', 1)
    count = 0
    for l in list(range(1, 33))+[64, 128]:
        c0 = 13*pow(9**l, -1, 64) % 64
        for z in range(16):
            fixed_point(l, c0+64*z)
            count += 1
    check(count == 544, 'fixed-point parameter grid')
    count = 0
    for l in (1, 3, 4, 20, 50):
        for j in (1, 2, 3, 4, 10, 20, 40):
            for h in (1, 2, 3, 4, 10, 32, 64):
                for z in range(3):
                    three_parameter(l, j, h, z)
                    count += 1
    check(count == 735, 'three-parameter grid')
    count = 0
    inputs = [('OEEEE', 5, 'OOEOEE', 21),
              ('EEOEOEEEE', 7, 'OOEEEOEOOE', 452),
              ('EOOEEEEEE', 10, 'OEEOEEEOEO', 454)]
    for v, root, head, residue in inputs:
        shadow_return(v, head, root)
        modulus = 2**(len(v)+1)
        for l in (2, 3, 8):
            C = (2*residue+7)*pow(3*9**l, -1, modulus) % modulus+modulus
            n = 2**(3*l+1)*C-5
            s = 2*l+1+v.count('O')-head.count('O')
            cycle = {5: 'EOO', 7: 'OEO', 10: 'OOE'}[root]
            for b in range(s//2+1):
                p = 3**(s-2*b)*8**b*C-root
                merger(n, p, 'OOE'*l+'OE'+v, head+cycle*b, decreasing=False)
                count += 1
    check(count == 39, 'general cycle compiler grid')
    witness = json.loads((Path(__file__).parent/'assets/witness.json').read_text())
    n, p, nx, _ = fixed_point(witness['l'], witness['C'])
    check((n, p, nx[-1]) == (witness['n'], witness['p'], witness['meeting']),
          'retained witness recomputed')
    check(n % 3 == 0 and min(nx) >= n, 'witness has no forward value descent')
    check(all(rank(x) >= rank(n) for x in nx if x % 2), 'witness has no forward rank descent')
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for a, c, cycle in cycles:
        _, values = orbit(cycle[0], len(cycle), a, c)
        check(values == cycle+[cycle[0]], 'complete native control cycle')
        check(1 not in values and all(F(1, (x+1)**2) > 0 for x in cycle),
              'control cycle retains positive nonabsorbed mass')
        check(Counter(cycle) == Counter(step(x, a, c) for x in cycle),
              'native cycle has zero signed boundary')
    for a, c in ((3, -1), (5, 1)):
        _, xn = orbit(7803, 13, a, c)
        _, xp = orbit(487, 9, a, c)
        check(xn[-1] != xp[-1], 'plus-three rule does not transfer universally')
    print('544 fixed-point cases, 735 three-parameter cases, 39 compiler cases, long witness, four native cycles')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
