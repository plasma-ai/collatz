#!/usr/bin/env python3
"""Grader spot-check of A1 by a third route: pure brute force.

No modular inversion, no MASTER identity. For each prefix of each small
block word: n_min is found by scanning n = 1, 2, ... and simulating T for
N steps until the parity vector matches; X = T^N(n_min) is computed by
iteration; rep is found by scanning r = 1..3^D for 2^N r == c (mod 3^D);
c is computed by the per-step carry law (c <- 3c + 2^k at odd steps).
Checks: A1 (rep == X, i.e. rep*2^N == 3^D n_min + c), 1 <= X <= 3^D - 1,
the margin X == 3^D - t_N with t_N = -T^N(n_min - 2^N), Gamma < t,
n_min nondecreasing and Phi strictly increasing along the word.
"""
import sys
from fractions import Fraction
from itertools import product


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parities(x, N):
    out = []
    for _ in range(N):
        out.append(x % 2)
        x = T(x)
    return out


def word_parities(word):
    out = []
    for d, g in word:
        out += [1] * d + [0] * g
    return out


def carry(word):
    c = k = 0
    for d, g in word:
        for _ in range(d):
            c = 3 * c + (1 << k)
            k += 1
        k += g
    return c


def check(word):
    nmin_prev = None
    phi_prev = None
    for j in range(1, len(word) + 1):
        pre = word[:j]
        D = sum(d for d, g in pre)
        N = sum(d + g for d, g in pre)
        q, M = 3**D, 1 << N
        target = word_parities(pre)
        c = carry(pre)
        nmin = None
        for n in range(1, M + 1):
            if parities(n, N) == target:
                nmin = n
                break
        if nmin is None:
            return f"no positive seed follows {pre}"
        X = nmin
        for _ in range(N):
            X = T(X)
        rep = None
        for r in range(1, q + 1):
            if (M * r - c) % q == 0:
                rep = r
                break
        if rep != X:
            return f"A1 fails at {pre}: rep {rep} X {X}"
        if not (1 <= X <= q - 1):
            return f"X out of range at {pre}"
        if rep * M != q * nmin + c:
            return f"storage identity fails at {pre}"
        t = M - nmin
        y = -t
        for _ in range(N):
            y = T(y)
        if y >= 0 or X != q + y:
            return f"margin law fails at {pre}: X {X} 3^D {q} T^N(-t) {y}"
        gamma = Fraction(c, q)
        if not gamma < t:
            return f"Gamma >= t at {pre}"
        phi = Fraction(rep * M, q)
        if phi != nmin + gamma:
            return f"Phi decomposition fails at {pre}"
        if nmin_prev is not None and nmin < nmin_prev:
            return f"ladder decreases at {pre}"
        if phi_prev is not None and phi <= phi_prev:
            return f"Phi not strictly increasing at {pre}"
        nmin_prev, phi_prev = nmin, phi
    return None


def main():
    words = 0
    prefixes = 0
    for L, alpha in ((1, 4), (2, 3), (3, 2)):
        for word in product(product(range(1, alpha + 1), range(1, alpha + 1)), repeat=L):
            err = check(word)
            if err:
                print("FAIL", err)
                sys.exit(1)
            words += 1
            prefixes += L
    print(f"PASS grader brute-force A1: {words} words, {prefixes} prefixes, rep == T^N(n_min) in [1, 3^D-1], margin t_N >= 1 everywhere")


if __name__ == "__main__":
    main()
