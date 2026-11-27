"""Exact certificates for the two affine anticycle half-target languages.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11059_affine_anticycle_half_targets/evidence/main.py

Reads assets/templates.json. Checks both entire U anticycles, physical
legality, target boxes and seams, exact block conjugacies, ordinary local
realizers, signed correction equations and rational cyclic controls.
Python integers/Fraction and repository Checker; a few seconds, under
1 GiB, no writes. The proof supplies the all-order composition argument.
This is author evidence, not a cycle census or independent verification.
"""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def affine(exponents, forcings):
    num, clock = 0, 0
    for e, f in zip(exponents, forcings, strict=True):
        num, clock = 3*num+f*2**clock, clock+e
    return 3**len(exponents), num, 2**clock


def expand(row, loops):
    states, alpha, q, word = [tuple(row['states'][0])], [], [], []
    for j, count in enumerate(loops):
        sign = (-1)**j
        need(states[-1] == tuple(sign*v for v in row['states'][0]),
             'literal reflected block boundary')
        states.extend([states[-1]]*count)
        alpha.extend([1]*count)
        q.extend([0]*count)
        word.extend([1]*count)
        states.extend(tuple(sign*v for v in s) for s in row['states'][1:])
        alpha.extend(row['alpha'])
        q.extend(row['q'])
        word.extend(row['word'])
    return states, alpha, q, word


def check_path(row, loops, S0, forcing):
    states, alpha, qs, word = expand(row, loops)
    S, target = [F(S0)], [F(row['slope'])*(S0+(1+2**abs(states[0][0]))*forcing)-forcing]
    for i, e in enumerate(alpha):
        S.append((3*S[-1]+forcing*(1+2**abs(states[i][0])))/2**e)
        target.append((3*target[-1]+forcing)/2**word[i])
    qs.append(0)
    left, right, B = [], [], []
    for i, ((h, u), s, z, q) in enumerate(zip(states, S, target, qs, strict=True)):
        P, Q = (s+forcing*u)/2, (s-forcing*u)/2
        left.append(P/2**max(-h, 0))
        right.append(Q/2**max(h, 0))
        B.append(min(P, Q))
        need(0 <= q <= abs(h), 'complete target box')
        need(s > 0 and z > 0 and left[-1] > 0 and right[-1] > 0,
             'source and target positivity')
        if i < len(alpha):
            need(word[i] == alpha[i]+qs[i+1]-q, 'target exponent equation')
    for i, e in enumerate(alpha):
        h, hh = states[i][0], states[i+1][0]
        ex = e+max(-hh, 0)-max(-h, 0)
        ey = e+max(hh, 0)-max(h, 0)
        need(ex >= 1 and ey >= 1, 'both physical exponent tracks legal')
        need(2**ex*left[i+1] == 3*left[i]+forcing, 'first physical recurrence')
        need(2**ey*right[i+1] == 3*right[i]+forcing, 'second physical recurrence')
        L = (2**e*B[i+1]-3*B[i])/forcing
        k, kk = 2**qs[i]*target[i]-B[i], 2**qs[i+1]*target[i+1]-B[i+1]
        need(2**e*kk-3*k == forcing*(2**qs[i]-L), 'complete signed correction identity')
    return S, target, left, right


def template(row):
    states, al, qs, w = row['states'], row['alpha'], row['q'], row['word']
    n, b, sigma = len(al), sum(al), 1+2**states[0][0]
    need(states[-1] == [-v for v in states[0]], 'antiperiodic U seam')
    need(states[0][1] == sigma-2, 'initial fixed U state')
    need(len(states) == n+1 and len(qs) == len(w) == n, 'template lengths')
    for i, e in enumerate(al):
        h, u = states[i]
        hh, uu = states[i+1]
        need(2**e*uu == 3*u+2**max(-h, 0)-2**max(h, 0), 'complete full-U edge')
        need(e+max(-hh, 0)-max(-h, 0) >= 1, 'first template physical exponent')
        need(e+max(hh, 0)-max(h, 0) >= 1, 'second template physical exponent')
        need(0 <= qs[i] <= abs(h), 'template target box')
        need(w[i] == e+qs[(i+1) % n]-qs[i] and w[i] >= 1, 'template target seam')
    p, Q, r = affine(al, [1+2**abs(h) for h, u in states[:-1]])
    pp, N, rr = affine(w, [1]*n)
    c, L = r-p, Q+sigma*(r-p)
    gamma = F(row['slope'])
    need((pp, rr) == (p, r), 'same base target totals')
    need(gamma*L-c == N, 'literal target numerator identity')
    need(L == row['smooth']*row['core'] and gcd(row['core'], 6) == 1,
         'complete smooth part of L')
    need((gamma*row['smooth']).denominator == 1 and int(gamma*row['smooth']) % 2 == 0,
         'ordinary boundary target is odd')
    for l in [0, 1, 3, 4, 5, 11, 12, 19]:
        aa, nn, dd = affine([1]*l+w, [1]*(l+n))
        need((aa, dd) == (3**l*p, 2**l*r), 'arbitrary-loop totals test')
        need(nn == gamma*(2**l*L)-(dd-aa), 'looped conjugacy constant')

    # Exact ordinary local realizers; their boundary smooth class is explicit.
    loops = [0, 3, 1, 5, 0]
    for forcing in [-1, 1, 125, 251]:
        aa, bb, dd = 1, 0, 1
        for l in loops:
            a, d, k = 3**(n+l), 2**(b+l), 2**l*row['core']*forcing
            aa, bb, dd = a*aa, a*bb+k*dd, d*dd
        Z0 = (-bb*pow(aa, -1, dd)) % dd+(abs(forcing)+1)*dd
        S0 = row['smooth']*Z0-sigma*forcing
        S, z, x, y = check_path(row, loops, S0, forcing)
        need(all(v.denominator == 1 for v in S), 'ordinary local S at every phase')
        need(all(v.denominator == 1 and v.numerator % 2 for v in z+x+y),
             'ordinary odd local physical and target phases')
        pos = 0
        for l in loops:
            need((S[pos]+sigma*forcing) % row['smooth'] == 0, 'local boundary smooth lattice')
            need(z[pos] == gamma*(S[pos]+sigma*forcing)-forcing, 'local boundary factor')
            pos += n+l
        need(z[-1] == gamma*(S[-1]+sigma*forcing)-forcing, 'local final factor')

    # Rational cyclic controls are not admitted ordinary sources.
    orders = [[0], [0, 1, 2], [3, 3, 3], [4, 0, 4]]
    if n == 16:
        orders += [[11, 11, 12], [12, 0, 12], [5, 12, 3, 11, 1]]
    for loops in orders:
        states, alpha, qs, word = expand(row, loops)
        ptotal, Num, rtotal = affine(alpha, [1+2**abs(h) for h, u in states[:-1]])
        D = rtotal-ptotal
        need(D > 0 and gcd(D, 6) == 1, 'positive rational cyclic control')
        S, z, x, y = check_path(row, loops, F(Num, D), 1)
        need(S[-1] == S[0] and z[-1] == z[0], 'actual periodic target seam')
        Nq = affine(alpha, [2**q for q in qs])[1]
        need(z[0] == F(Nq, D), 'full D numerator identity')
        need(S[0].denominator > 1 and z[0].denominator > 1, 'rational control is not ordinary admission')
        need(x[-1] == y[0] and y[-1] == x[0], 'physical half seam swaps tracks')
    print(f"{row['name']}: finite factor, local ordinary windows and cyclic rational controls passed.")


def native_controls():
    for multiplier, forcing, start in [(3, -1, 1), (3, -1, 5), (3, -1, 17),
                                        (5, 1, 1), (5, 1, 13), (5, 1, 17),
                                        (3, 1, -1), (3, 1, -5), (3, 1, -17)]:
        values, word = [], []
        x = start
        while x not in values and len(values) < 100:
            values.append(x)
            y = multiplier*x+forcing
            e = (y & -y).bit_length()-1
            need(e >= 1, 'native exact valuation')
            word.append(e)
            x = y//2**e
        need(x == start, 'native cycle closure')
        # The present language has at least seven half steps.
        need(len(values) < 14, 'native controls outside literal source languages')
        for i, e in enumerate(word):
            need(2**e*values[(i+1) % len(values)] == multiplier*values[i]+forcing,
                 'native recurrence')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    rows = json.loads((HERE/'assets/templates.json').read_text())
    need([r['name'] for r in rows] == ['sixteen', 'seven'], 'complete two-template input')
    for row in rows:
        template(row)
    native_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
