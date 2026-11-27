"""Exact finite evidence for L5480, run from the repository root.

Use uv run --no-sync python followed by this file's repository-relative path.
Checks 544 guarded sources (l=1..32,64,128; sixteen C values per l), all
literal inverse letters, unequal forward clocks, canonical ranks, signed
occupation boundaries, the fixed rational shadow calculation, the retained
long-packet witness, and four native control cycles. Python integers and
fractions only; no external input beyond assets/witness.json. A few seconds.
The universal parameter range is justified by the written proof. No global
coverage, independent verification or original-source extinction is claimed.
"""

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

V = 'OOEOOEEOEE'
U0 = 'OEEEOEOEEOO'
CHECKER = Checker(quiet=True)


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x, multiplier=3, offset=1):
    return (multiplier*x+offset)//2 if x % 2 else x//2


def orbit(x, length, multiplier=3, offset=1):
    values = [x]
    word = ''
    for _ in range(length):
        word += 'O' if x % 2 else 'E'
        x = step(x, multiplier, offset)
        values.append(x)
    return word, values


def rank(x):
    z = x+1
    s = 0
    while z % 3 == 0:
        z //= 3
        s += 1
    return z*2**s


def case(l, C):
    n = 2**(3*l+1)*C-5
    p = (3*n-5)//4
    w = 'OOE'*l+'OE'+V
    u = U0+'OOE'*(l-1)+'OO'
    check(C > 0 and C % 2 == 1 and (9**l*C) % 2048 == 639, 'source guard')
    nw, nx = orbit(n, len(w))
    pw, px = orbit(p, len(u))
    check(nw == w and pw == u[::-1], 'literal forward words')
    check(nx[-1] == px[-1], 'unequal-time meeting')
    check(0 < p and p % 2 == 1 and 4*p == 3*n-5 and 4*p < 3*n,
          'positive uniform contraction')
    x = nx[-1]
    for ch in u:
        if ch == 'E':
            x *= 2
        else:
            check(x % 3 == 2, 'inverse plus-three legality')
            x = (2*x-1)//3
        check(x > 0, 'positive intermediate inverse')
    check(x == p, 'inverse endpoint')
    if n % 3 == 0:
        check(rank(n) == n+1 and 4*rank(p) < 3*rank(n), 'canonical rank contraction')
    h = Counter(nx[:-1])
    h.subtract(px[:-1])
    boundary = Counter(h)
    for x, mass in h.items():
        boundary[step(x)] -= mass
    boundary = {x: m for x, m in boundary.items() if m}
    check(boundary == {n: 1, p: -1}, 'signed finite occupation boundary')
    return n, p, nx, px


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    gamma = Fraction(-935, 2048)
    expected = [Fraction(-653, 1024), Fraction(-653, 512), Fraction(-653, 256),
                Fraction(-653, 128), Fraction(-239, 64), Fraction(-239, 32),
                Fraction(-85, 16), Fraction(-85, 8), Fraction(-85, 4),
                Fraction(-29, 2), Fraction(-10)]
    for ch, target in zip(U0, expected, strict=True):
        gamma = 2*gamma if ch == 'E' else (2*gamma-1)/3
        check(gamma == target and gamma.denominator % 3 != 0, 'fixed shadow prefix')
    count = 0
    for l in list(range(1, 33))+[64, 128]:
        C0 = 639*pow(9**l, -1, 2048) % 2048
        for z in range(16):
            case(l, C0+2048*z)
            count += 1
    check(count == 544, 'declared parameter grid')
    witness = json.loads((Path(__file__).parent/'assets/witness.json').read_text())
    n, p, nx, px = case(witness['l'], witness['C'])
    check((n, p, nx[-1]) == (witness['n'], witness['p'], witness['meeting']),
          'retained exact witness')
    check(all(x >= n for x in nx) and nx[-1] % 2 == 1, 'no forward value descent')
    check(all(rank(x) >= rank(n) for x in nx if x % 2), 'no forward rank descent')
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for multiplier, offset, cycle in cycles:
        images = [step(x, multiplier, offset) for x in cycle]
        check(images == cycle[1:]+cycle[:1] and 1 not in cycle, 'complete native cycle')
        mass = {x: Fraction(1, (x+1)**2) for x in cycle}
        moved = {step(x, multiplier, offset): a for x, a in mass.items()}
        check(set(moved) == set(cycle) and sum(moved.values()) == sum(mass.values()) > 0,
              'positive native cycle mass preserved')
    for multiplier, offset in ((3, -1), (5, 1)):
        _, a = orbit(1131, 15, multiplier, offset)
        _, b = orbit(847, 13, multiplier, offset)
        check(a[-1] != b[-1], 'literal rule does not transfer to the control')
    print('544 guarded cases, fixed shadow, long witness, four complete native cycles')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
