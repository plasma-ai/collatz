"""Actual-root rotation divisors, without a resultant norm."""
from fractions import Fraction as F
from math import gcd
from random import Random
import json

def polynomials(bits):
    k = len(bits)
    s = 0
    Q = []
    for b in bits:
        Q.append(2 ** s)
        s += b
    Fs = [Q[i] - Q[i - 1] for i in range(1, k)] + [2 ** s - Q[-1]]
    while len(Fs) > 1 and Fs[0] == 0:
        Fs = Fs[1:]
    return (Q, Fs, s)

def homogeneous(coeffs, N, Q):
    d = len(coeffs) - 1
    return sum((v * N ** (d - i) * Q ** i for i, v in enumerate(coeffs)))

def row(bits, n, m, H):
    Q = 2 ** m
    N = 3 ** n
    poly, core, h = polynomials(bits)
    D = Q ** len(bits) * 2 ** h - N ** len(bits)
    if D <= 0:
        return None
    P = homogeneous(poly, N, Q)
    C = homogeneous(core, N, Q)
    delta = gcd(D, P)
    if not C % delta == 0:
        raise AssertionError('C % delta == 0')
    if not (N - Q) * P == Q ** (len(bits) - len(core) + 1) * C - D:
        raise AssertionError('(N - Q) * P == Q ** (len(bits) - len(core) + 1) * C - D')
    if not (sum(core) == 2 ** h - 1 and all((x >= 0 for x in core))):
        raise AssertionError('sum(core) == 2 ** h - 1 and all((x >= 0 for x in core))')
    if bits[0] == 0 and h and (N < Q):
        if not len(core) - 1 <= len(bits) - 2:
            raise AssertionError('len(core) - 1 <= len(bits) - 2')
        if not D > C * Q ** 2:
            raise AssertionError('D > C * Q ** 2')
    R = 3 ** n - 2 ** n
    return dict(k=len(bits), degree=len(core) - 1, gcd_DP=delta, gcd_DC=gcd(D, C), C_bits=C.bit_length(), passes=D // gcd(D, C) > (2 ** H + 1) * R)

def main():
    first = []
    for core in [(1, 1, 0, 1), (1, 0, 0, 0, 1, 1, 1), (1, 0, 0, 1, 0, 1)]:
        rows = []
        seenC = set()
        for j in range(1, 21):
            bits = (0,) * j + core
            r = row(bits, 36, 57, 21)
            if r is None:
                continue
            poly, Fc, h = polynomials(bits)
            seenC.add(homogeneous(Fc, 3 ** 36, 2 ** 57))
            if len(bits) % 2:
                rows.append(r)
        if not len(seenC) == 1:
            raise AssertionError('len(seenC) == 1')
        first.append(dict(core=core, Fcoeffs=polynomials((0,) + core)[1], rows=rows))
    print(json.dumps(dict(repeated_defect=first)))
    rng = Random(2059)
    count = 0
    for n in range(1, 10):
        for H in range(1, 7):
            m = max(n + H, (3 ** n).bit_length())
            for k in [3, 5, 7, 11]:
                for _ in range(5):
                    bits = [0] + [rng.randrange(4) for _ in range(k - 1)]
                    if not any(bits):
                        bits[-1] = 1
                    row(bits, n, m, H)
                    prefix = [1] * (n - 1)
                    if prefix:
                        prefix[0] += m - H - n
                    word = prefix + [m - sum(prefix)]
                    R = 0
                    E = 0
                    for a in word:
                        R = 3 * R + 2 ** E
                        E += a
                    if not (word[-1] >= H + 1 and (2 ** H + 1) * R < 2 ** (2 * m)):
                        raise AssertionError('word[-1] >= H + 1 and (2 ** H + 1) * R < 2 ** (2 * m)')
                    count += 1
    print(json.dumps(dict(nonexpanding_common_prefix_tests=count)))
    bits = [0, 1, 1, 1, 1]
    n = 3
    m = 4
    H = 1
    poly, Fc, h = polynomials(bits)
    D = 2 ** (m * len(bits) + h) - 3 ** (n * len(bits))
    C = homogeneous(Fc, 3 ** n, 2 ** m)
    R = 3 ** n - 2 ** n
    if not (D, C, (2 ** H + 1) * R, gcd(D, C)) == (2428309, 103427, 57, 1):
        raise AssertionError('(D, C, (2 ** H + 1) * R, gcd(D, C)) == (2428309, 103427, 57, 1)')
    if not D < C * (2 ** H + 1) * R:
        raise AssertionError('D < C * (2 ** H + 1) * R')
    print(json.dumps(dict(expanding_size_bound_failure=dict(D=D, C=C, source_factor=57, gcd_DC=1))))
if __name__ == '__main__':
    main()
