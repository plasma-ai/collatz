#!/usr/bin/env python3
"""Reviewer leg (structurally different from the author's E1): A1 via the
negative seed of the cylinder.

Route: the least positive member n_min(j) of the j-prefix cylinder and the
largest negative member -t = n_min(j) - 2^{N_j} share the class. Following
the word for N_j steps from -t under T (T maps Z_{<0} into Z_{<0}) gives
T^{N_j}(-t) = -t_N with t_N >= 1, and MASTER at both seeds gives
   X := (3^{D_j} n_min + c_j)/2^{N_j} = T^{N_j}(-t) + 3^{D_j} = 3^{D_j} - t_N,
so X lies in [1, 3^{D_j} - 1] and equals the least positive representative
of c_j 2^{-N_j} mod 3^{D_j}: A1 with margin exactly t_N. The leg computes
X by ITERATING T on the negative seed (not by modular inversion), and
compares with rep computed by modular inversion, on: every (d,g) word with
1 <= d,g <= 4 and length <= 5 (exhaustive), plus 20,000 random words with
1 <= d,g <= 9 and length up to 40. Exit 0 = every prefix agrees.
"""
import random
import sys
from fractions import Fraction
from itertools import product


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def prefix_rows(word):
    c = D = N = 0
    for d, g in word:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
        yield 3**D, 1 << N, c, D, N


def rep_modinv(c, N, q):
    r = (c * pow(pow(2, N, q), -1, q)) % q
    return r if r else q


def follows(seed, word):
    """Does seed's T-parity vector match the word's letters?"""
    x = seed
    for d, g in word:
        for _ in range(d):
            if x % 2 == 0:
                return False
            x = T(x)
        for _ in range(g):
            if x % 2 != 0:
                return False
            x = T(x)
    return True


def check_word(word):
    rows = list(prefix_rows(word))
    phi_prev = None
    nmin_prev = None
    for j, (q, M, c, D, N) in enumerate(rows, 1):
        pre = word[:j]
        # n_min by modular arithmetic (author-style) ...
        nmin = (-c * pow(q, -1, M)) % M or M
        if nmin == M:
            return f"class 0 mod 2^N at {pre}"
        # ... and its negative partner, followed by ITERATING T.
        t = M - nmin
        if not follows(-t, pre) or not follows(nmin, pre):
            return f"cylinder identification fails at {pre}"
        y = -t
        for _ in range(N):
            y = T(y)
        if y >= 0:
            return f"negative seed left Z_<0 at {pre}"
        X_iter = y + q                     # = 3^D - t_N
        X_master = (q * nmin + c) // M
        if (q * nmin + c) % M or X_iter != X_master:
            return f"MASTER/negative-seed mismatch at {pre}"
        if not (1 <= X_iter <= q - 1):
            return f"A1 margin fails at {pre}: X={X_iter}, 3^D={q}"
        if X_iter != rep_modinv(c, N, q):
            return f"rep mismatch at {pre}"
        phi = Fraction(X_iter * M, q)
        if phi != nmin + Fraction(c, q):
            return f"Phi decomposition fails at {pre}"
        if nmin_prev is not None and nmin < nmin_prev:
            return f"ladder decreases at {pre}"
        if phi_prev is not None and phi <= phi_prev:
            return f"Phi not strictly increasing at {pre}"
        nmin_prev, phi_prev = nmin, phi
    return None


def main():
    n_words = 0
    for L in range(1, 6):
        for word in product(product(range(1, 5), range(1, 5)), repeat=L):
            err = check_word(word)
            if err:
                print("FAIL", err)
                sys.exit(1)
            n_words += 1
    rng = random.Random(647)
    for _ in range(20000):
        L = rng.randint(1, 40)
        word = tuple((rng.randint(1, 9), rng.randint(1, 9)) for _ in range(L))
        err = check_word(word)
        if err:
            print("FAIL", err)
            sys.exit(1)
        n_words += 1
    print(f"PASS negative-seed A1 leg: {n_words} words, every prefix in [1, 3^D - 1] with X = 3^D - t_N")


if __name__ == "__main__":
    main()
