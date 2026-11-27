"""Exact complete-word fixtures and named, optimization-safe obligations."""
from tools import Checker

_checker = None

def bind_checker(checker):
    global _checker
    _checker = checker

def check(ok, name):
    if _checker is not None:
        _checker.check(name, bool(ok))
    if not ok:
        raise AssertionError(name)

def val(x, p):
    if not x:
        return None
    x = abs(x)
    if p == 2:
        return (x & -x).bit_length()-1
    r = 0
    while x % p == 0:
        x //= p
        r += 1
    return r


def prefix(depths, gaps=None, fast=False):
    # The main tests have all gaps E. Generic positive-three gaps are read
    # by the complete affine map in y=x+1; O maps y to 3y/2, E to (y+1)/2.
    if gaps is None:
        gaps = ['E']*(len(depths)-1)
    N, S, B = [0], [0], [0]
    for i, gap in enumerate(gaps):
        A, o, G = 0, 0, len(gap)
        for t, letter in enumerate(gap):
            if letter == 'O':
                A *= 3
                o += 1
            else:
                A += 2**t
        D = depths[i]+o
        K = G+depths[i+1]
        N.append(N[-1]+K)
        S.append(S[-1]+D)
        B.append(3**D*B[-1]+2**N[-2]*A)
    modulus = 2**(N[-1]+1)
    M = ((2**N[-1]-B[-1])*pow(3**S[-1], -1, modulus)) % modulus
    if not M:
        M += modulus
    m = M
    for i, gap in enumerate(gaps):
        x = 2**depths[i]*m-1
        letters = 'O'*depths[i]+gap
        if fast:
            # Odd-run identity proves every skipped parity: an odd bank
            # has exact depth d, and O decreases that depth by exactly one.
            check(val(x+1,2) == depths[i], 'fast exact initial depth')
            x=3**depths[i]*m-1
            check(x % 2 == 0, 'fast complete odd-run exit')
            letters=gap
        for letter in letters:
            check(x % 2 == (letter == 'O'), 'literal ordinary parity')
            x = (3*x+1)//2 if x % 2 else x//2
        check((x+1) % 2**depths[i+1] == 0, 'next bank integral')
        m = (x+1)//2**depths[i+1]
        check(m > 0 and m % 2 == 1, 'next exact positive odd bank')
        check(2**N[i+1]*m == 3**S[i+1]*M+B[i+1], 'complete prefix')
    return dict(N=N, S=S, B=B, M=M)
