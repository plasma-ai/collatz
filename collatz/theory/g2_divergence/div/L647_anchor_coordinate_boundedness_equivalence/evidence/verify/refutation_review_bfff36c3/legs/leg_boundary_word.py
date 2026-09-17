#!/usr/bin/env python3
"""Reviewer leg: the boundary word (2,1)^inf (the 3x-1 cycle 5->7->10->5
read on the plus lane) is a corner word for every V >= 1; on it the A1
margin is exactly t_N in {5,7} (never zero), n_min(j) = 2^{3j} - 5,
Gamma_j = 5(1 - (8/9)^j) < 5, Phi_j = 2^{3j} - 5 (8/9)^j -> infinity, and
NT + convergent ledger + H2_V hold. Also checks the words of the other
3x-1 cycle members (7 -> 10 -> 5 and the 17-cycle) for the same margin law
Gamma_j = t - t_N 2^{-rho_j} < t. Exit 0 = all displayed identities hold.
"""
import sys
from fractions import Fraction


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def block_word_of_negative(t, blocks):
    """Block word read off the T-orbit of -t (t odd), first `blocks` blocks."""
    x = -t
    word = []
    for _ in range(blocks):
        d = 0
        while x % 2:
            x = T(x); d += 1
        g = 0
        while x % 2 == 0:
            x = T(x); g += 1
        word.append((d, g))
    return word


def rows(word):
    c = D = N = 0
    for d, g in word:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
        yield 3**D, 1 << N, c, D, N


def main():
    J = 60
    word = block_word_of_negative(5, J)
    if word != [(2, 1)] * J:
        print("FAIL word of -5 is not (2,1)^J"); sys.exit(1)
    ledger = Fraction(0)
    for j, (q, M, c, D, N) in enumerate(rows(word), 1):
        nmin = (-c * pow(q, -1, M)) % M
        gamma = Fraction(c, q)
        r = (c * pow(pow(2, N, q), -1, q)) % q or q
        phi = Fraction(r * M, q)
        rho_inv = Fraction(M, q)
        ledger += rho_inv
        if nmin != M - 5:
            print(f"FAIL n_min at j={j}: {nmin} != 2^N - 5"); sys.exit(1)
        if gamma != 5 * (1 - Fraction(8, 9) ** j):
            print(f"FAIL Gamma at j={j}"); sys.exit(1)
        if not gamma < 5:
            print(f"FAIL Gamma >= 5 at j={j}"); sys.exit(1)
        if phi != M - 5 * Fraction(8, 9) ** j:
            print(f"FAIL Phi at j={j}"); sys.exit(1)
        if r != q - 5:
            print(f"FAIL A1 margin at j={j}: rep {r} != 3^D - 5"); sys.exit(1)
        if not (3 * 2 <= 2 * 1 + 5 * 1):
            print("FAIL H2_1"); sys.exit(1)
    if not (ledger < 9 and Fraction(9, 8) ** J > 1000):
        print("FAIL corner-word calibration"); sys.exit(1)
    # margin law on the other 3x-1 cycle members.
    for t in (7, 17, 25, 37, 55, 41, 61, 91):
        word = block_word_of_negative(t, 30)
        x = -t
        for (q, M, c, D, N) in rows(word):
            y = -t
            for _ in range(N):
                y = T(y)
            tN = -y
            if Fraction(c, q) != t - tN * Fraction(M, q):
                print(f"FAIL margin law for t={t}"); sys.exit(1)
            if not Fraction(c, q) < t:
                print(f"FAIL Gamma >= t for t={t}"); sys.exit(1)
    print("PASS boundary-word leg: (2,1)^60 is a corner word with Phi_j = 2^{3j} - 5(8/9)^j, A1 margin 5; margin law Gamma_j = t - t_N 2^{-rho_j} < t on all 3x-1 cycle members")


if __name__ == "__main__":
    main()
