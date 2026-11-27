"""Finite calibration of an analytic additive-readout obstruction.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L9491_mixed_radix_additive_obstruction/evidence/main.py

Runtime is a few seconds. All checks use exact integers and Fractions and
remain active under python -O. --quick has the same coverage. The limiting
proof is analytic; this finite calibration does not establish its limits.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def target(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2

def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def steering(a, b, v, d):
    """An actual finite orbit from the first cylinder to the second."""
    z, r = (a, 0)
    for _ in range(b):
        r += z & 1
        z = target(z)
    e = b + r
    mm = 3 ** min(e, d)
    k = next((k for k in range(2 * 3 ** (min(e, d) - 1)) if (2 ** k * v - z) % mm == 0))
    modulus = 2 ** (k + d) * 3 ** d
    g = gcd(3 ** e, modulus)
    period = modulus // g
    t = (2 ** k * v - z) // g * pow(3 ** e // g, -1, period) % period
    t += period
    n = a + 6 ** b * t
    end = n
    for i in range(b + k):
        require(end > 1 and end % 3, 'Exact calibration failed')
        if i >= b:
            require(end % 2 == 0, 'Exact calibration failed')
        end = target(end)
    require(end > 1 and end % 6 ** d == v, 'Exact calibration failed')
    require(n % 6 ** b == a, 'Exact calibration failed')
    require(end == (z + 3 ** e * t) // 2 ** k, 'Exact calibration failed')
    return dict(a=a, b=b, v=v, d=d, k=k, source=str(n), target=str(end))

def window_check(mult, offset, start, count, base, i, ell):
    unit, bins = (base ** i, base ** ell)
    period = unit * bins
    hist = Counter(((mult * z + offset) // unit % bins for z in range(start, start + count)))
    tv = sum((abs(F(hist[j], count) - F(1, bins)) for j in range(bins)), F()) / 2
    g = gcd(mult, period)
    low = F(g, unit) + F(period, g * count)
    high = F(4 * mult, unit) + F(4 * period, mult * count)
    require(tv <= min(F(1), low, high), (mult, offset, start, count, base, i, ell, tv, low, high))
    return tv

def centre_digits(a, den, base):
    """Pure period for -den < a < 0, coprime to den."""
    seen, out = ({}, [])
    while a not in seen:
        seen[a] = len(out)
        digit = a * pow(den, -1, base) % base
        out.append(digit)
        a = (a - digit * den) // base
    require(seen[a] == 0, 'Exact calibration failed')
    return out

def centre_blocks(base, den, a, ell):
    word = centre_digits(a, den, base)
    p = len(word)
    hist = Counter((sum((word[(i + j) % p] * base ** j for j in range(ell))) for i in range(p)))
    errors = [abs(F(hist[j]) - F(p, base ** ell)) for j in range(base ** ell)]
    require(max(errors) <= 2, 'Exact calibration failed')
    return p

def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    steer = [steering(a, b, v, d) for b in (1, 2) for d in (1, 2) for a in range(1, 6 ** b) if a % 3 for v in range(1, 6 ** d) if v % 3]
    windows = 0
    for base in (6, 12, 18):
        for r in (1, 3, 7, 11):
            for mult in (3 * 2 ** r, 3 ** (r + 1), 5 * 2 ** r, 7 * 3 ** r):
                for start, count in ((7, 53), (157, 367), (1000, 1001)):
                    for i in (0, 1, 3, 6, 10):
                        for ell in (1, 2):
                            window_check(mult, -1, start, count, base, i, ell)
                            windows += 1
    for base, prime in ((2, 3), (3, 2)):
        for r in (1, 4, 9, 15):
            for i in (0, 1, 4, 10, 18):
                for ell in (1, 2, 3):
                    window_check(prime ** r, -17, 157, 367, base, i, ell)
                    windows += 1
    periods = []
    for base in (2, 3):
        for e in range(3, 11):
            den = (3 if base == 2 else 2) ** e
            for a in (-1, -5):
                if gcd(a, den) > 1:
                    continue
                for ell in range(1, 5):
                    p = centre_blocks(base, den, a, ell)
                periods.append(dict(base=base, exponent=e, numerator=a, period=p))
    chains = 0
    for r in range(1, 61):
        for z in (1, 2, 7, 103):
            n = 3 * 2 ** r * z - 1
            for j in range(r):
                require(n == 3 ** (j + 1) * 2 ** (r - j) * z - 1, 'Exact calibration failed')
                require(n > 1 and n % 2 and n % 3, 'Exact calibration failed')
                n = target(n)
            require(n == 3 ** (r + 1) * z - 1, 'Exact calibration failed')
            chains += 1
    backward = []
    for e in range(1, 7):
        a, d = (4 ** e, 3 ** e)
        c = 2 * a - d
        for r in range(2, 27):
            residue = (c + 2 * d) * pow(a * 2 ** r, -1, 3 * d) % (3 * d)
            yy = residue + 3 * d * 100
            n = (a * 2 ** r * yy - c) // d
            end = 2 ** r * yy - 1
            x = n
            for j in range(2 * e):
                require(x > 1 and x % 3, 'Exact calibration failed')
                require(x % 2 == 1 - j % 2, 'Exact calibration failed')
                x = target(x)
            require(x == end, 'Exact calibration failed')
            require(n % 2 ** r == -c * pow(d, -1, 2 ** r) % 2 ** r, 'Exact calibration failed')
            backward.append(dict(e=e, r=r))
    halving = 0
    for e in range(3, 11):
        for k in range(2, 27):
            yy = pow(3 ** k, -1, 2 ** e) + 100 * 2 ** e
            n = 3 ** k * yy - 1
            require(n % 2 ** e == 0, 'Exact calibration failed')
            end = n // 2 ** e
            require(end % 3 ** k == -pow(2 ** e, -1, 3 ** k) % 3 ** k, 'Exact calibration failed')
            x = n
            for _ in range(e):
                require(x > 1 and x % 3 and (x % 2 == 0), 'Exact calibration failed')
                x //= 2
            require(x == end, 'Exact calibration failed')
            halving += 1
    cycles = []
    for aa, bb, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        nn, orbit = (seed, [])
        while nn not in orbit:
            orbit.append(nn)
            nn = (aa * nn + bb) // 2 if nn & 1 else nn // 2
        require(nn == seed and all((x > 1 for x in orbit)), 'Native control cycle')
        cycles.append(sum((x & 1 for x in orbit)))
    checker.check('784 literal unit-cylinder transfers', len(steer) == 784)
    checker.check('1560 exact non-coprime and coprime AP-window bounds', windows == 1560)
    checker.check('128 cyclic block-count bounds on 32 rational periods', len(periods) == 32)
    checker.check('240 correlated odd chains', chains == 240)
    checker.check('150 backward-centre blocks', len(backward) == 150)
    checker.check('200 halving-centre blocks', halving == 200)
    checker.check('native cycles have positive odd margins and telescoping differences', cycles == [2, 7, 3, 3])
    return checker.finish()

if __name__ == "__main__":
    raise SystemExit(main())
