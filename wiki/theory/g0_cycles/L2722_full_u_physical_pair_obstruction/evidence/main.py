"""Exact author evidence for L2722's full-U physical-pair obstruction.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2722_full_u_physical_pair_obstruction/evidence/main.py
Reads assets/word.json only; standard library and tools.Checker. Direct
closed-word sums, exact integer/Fraction arithmetic, all physical and S
pairs, displayed repairs, minimum-root interval, and integer controls.
Under one minute and 512 MiB; writes no files. No uniform coverage claim.
"""

import json
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def need(ok, reason):
    if not CHECKER.check(reason, bool(ok)):
        raise ValueError(reason)


def core(value, primes=(2, 3)):
    value = abs(value)
    if not value:
        raise ValueError('core is defined here only for nonzero integers')
    for prime in primes:
        while value % prime == 0:
            value //= prime
    return value


def norm(z, primes=(2, 3)):
    z = F(z)
    return F(core(z.numerator, primes), core(z.denominator, primes))


def closed_word(w, multiplier=3, forcing=1):
    """Defining sum at each rotation, without a rotation recurrence."""
    n = len(w)
    denominator = 2**sum(w)-multiplier**n
    powers = [multiplier**(n-1-j) for j in range(n)]
    numerators = []
    for root in range(n):
        total, rho = 0, 0
        for j in range(n):
            rho += powers[j] * 2**total
            total += w[(root+j) % n]
        numerators.append(forcing*rho)
    return [F(v, denominator) for v in numerators], numerators


def minimum_pair(values):
    best = None
    nonzero = 0
    for i in range(len(values)):
        for j in range(i+1, len(values)):
            if values[i] == values[j]:
                continue
            nonzero += 1
            value = norm(values[i]-values[j])
            if best is None or value < best[0]:
                best = (value, i, j)
    return best, nonzero


def actual_root_bound(w, x):
    n, s = len(w), sum(w)
    root = min(range(n), key=x.__getitem__)
    need(root == 467, 'specified minimum root')
    slopes = []
    upper = None
    lam, beta = F(1), F(0)
    for k in range(n):
        i = (root+k) % n
        slopes.append(lam)
        need(lam*x[root]+beta == x[i], 'literal affine phase at minimum root')
        if lam < 1:
            bound = beta/(1-lam)
            upper = bound if upper is None else min(upper, bound)
        lam, beta = 3*lam/2**w[i], (3*beta+1)/2**w[i]
    weight = sum(min(F(1), 1/lam) for lam in slopes)
    bound = weight*F(2**s+3**n, 6*(2**s-3**n))
    lo, hi = 0, 1
    while (3*hi+1)**n >= 2**s*hi**n:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if (3*mid+1)**n < 2**s*mid**n:
            hi = mid
        else:
            lo = mid
    upper = min(bound, hi) if upper is None else min(upper, bound, hi)
    need(3 <= x[root] <= upper, 'actual root retained by all stated minimum bounds')
    need(F(7664) < upper < F(7665), 'reported upper-bound interval')


def witness():
    path = Path(__file__).resolve().parent/'assets/word.json'
    w = tuple(json.loads(path.read_text()))
    need(all(isinstance(e, int) and e >= 1 for e in w), 'positive integer exponents')
    n, s = len(w), sum(w)
    need((n, s) == (612, 970), 'exact full cell')
    t, a = n//2, s//2
    D, M = 2**a-3**t, 2**a+3**t
    need(3**t < 2**a < 4**t and gcd(D, 6*M) == 1, 'positive band and conductor coprimality')
    need(all(w != w[d:]+w[:d] for d in range(1, n) if n % d == 0), 'primitive word')
    x, N = closed_word(w)
    need(len(set(x)) == n, 'all physical phases distinct')
    need(F(7656) < min(x) < F(7657), 'strict minimum interval')
    need(all(v.denominator == D for v in x) and D > 1, 'entire physical denominator is D')
    need(all(v % M == 0 for v in N), 'M conductor at every physical phase')
    for i, e in enumerate(w):
        need(2**e*x[(i+1) % n] == 3*x[i]+1, 'literal unit source recurrence')
        need(x[i].numerator % 2 == 1 and x[i].denominator % 2 == 1, 'exact odd-step exponent')
    h = [sum(w[(i+j) % n] for j in range(t))-a for i in range(n)]
    ell, rr = [max(-z, 0) for z in h], [max(z, 0) for z in h]
    need((min(map(abs, h)), max(map(abs, h))) == (0, 10), 'changing absolute half-height')
    P = [2**ell[i]*x[i] for i in range(n)]
    Q = [2**rr[i]*x[(i+t) % n] for i in range(n)]
    U = [u-v for u,v in zip(P,Q)]
    S = [u+v for u,v in zip(P,Q)]
    need(all(u.denominator == 1 for u in U), 'full integer U')
    need(U[0] == -25 and max(map(abs, U)) == 1485, 'named U values')
    need(all(z.denominator == D for z in S), 'entire S denominator is D')
    need(S[:t] == S[t:] and U[t:] == [-u for u in U[:t]], 'S periodic and U antiperiodic')
    alpha = [w[i]+ell[i]-ell[(i+1) % n] for i in range(n)]
    need(min(alpha) >= 1 and alpha[:t] == alpha[t:] and sum(alpha[:t]) == a, 'normalized clock')
    c = [3**(t-1-i)*2**sum(alpha[:i]) for i in range(t)]
    Nl = sum(ci*2**li for ci, li in zip(c,ell))
    Nr = sum(ci*2**ri for ci, ri in zip(c,rr))
    need(Nl+Nr == D*S[0] and Nr-Nl == M*U[0], 'simultaneous same-source closure equations')
    xp, count = minimum_pair(x)
    need(count == comb(n, 2) and xp[0] == 1, 'complete physical-pair obstruction')
    need(x[14]-x[320] == -4, 'named norm-one physical pair')
    sp, count = minimum_pair(S[:t])
    need(count > 0 and sp[0] > 3, 'all nonzero half-period S differences exceed three')
    need(0 < norm(x[315]-4*x[520]) < F(1,2), 'strict weighted physical repair')
    need((ell[315], ell[520]) == (5,7), 'weighted repair is a P difference')
    need(norm(P[315]-P[520]) == norm(x[315]-4*x[520]), 'P repair equality')
    need(0 < norm(x[23]+x[461]) < F(1,3), 'strict positive-pair repair')
    need(norm(2*x[23]+x[461]+x[461]) == norm(x[23]+x[461]), 'positive (2,1,1) repair')
    need(0 < norm(S[56]-32*S[162]) < F(3,4), 'strict weighted S repair')
    actual_root_bound(w, x)
    print('Exact 612-letter full-U obstruction, all pair comparisons, and named repairs passed.')


def controls():
    for multiplier, forcing, start, w in (
        (3, -1, 5, (1,2)),
        (3, -1, 17, (1,1,1,2,1,1,4)),
        (5, 1, 13, (1,1,5)),
        (5, 1, 17, (1,3,3)),
    ):
        x, _ = closed_word(w, multiplier, forcing)
        need(x[0] == start and all(z.denominator == 1 and z > 0 for z in x), 'native ordinary control')
        for i,e in enumerate(w):
            need(2**e*x[(i+1) % len(w)] == multiplier*x[i]+forcing, 'native exact closure')
        for u in x:
            for v in x:
                for scale in (1,4,32):
                    for sign in (-1,1):
                        z = u-sign*scale*v
                        if z:
                            need(norm(z, (2,multiplier)) >= 1, 'native integer cut preserved')
    print('Native 3x-1 and 5x+1 controls passed; no even-even separation is inferred.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    witness()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
