"""Exact native GE arithmetic used by the finite applicability probes."""
from fractions import Fraction as F
from math import gcd, log, log2
from checks import require
P, Q, R = 243, 128, 115

def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1

def realizer(word):
    n = len(word)
    mod = Q ** n
    a = sum((e * P ** (n - 1 - j) * Q ** j for j, e in enumerate(word)))
    res = -R * a * pow(P, -n, mod) % mod
    return res + mod * ((106 - res) * pow(mod, -1, R) % R)

def digit(y):
    r = y % Q
    return 0 if r == 0 else 1 if r == Q - 1 else None

def step(y):
    e = digit(y)
    if e is None:
        return (None, None)
    return ((P * y + R * e) // Q, e)

def pred(y):
    for e in (0, 1):
        num = Q * y - R * e
        if num % P == 0:
            x = num // P
            if x > 0 and digit(x) == e:
                return x
    return None

def history(y):
    """Root, then the complete forward history to the first stop."""
    root = y
    back = 0
    while True:
        x = pred(root)
        if x is None:
            break
        root = x
        back += 1
    ys, word = ([root], [])
    while True:
        nxt, e = step(ys[-1])
        if nxt is None:
            break
        word.append(e)
        ys.append(nxt)
        if len(word) > 10000:
            raise RuntimeError('long chain')
    return (root, back, ys, word)

def staircase(ys, word):
    """Runs, cofactors and the two-log form at every switch."""
    stages = []
    i = 0
    n = len(word)
    while i < n:
        e = word[i]
        j = i
        while j < n and word[j] == e:
            j += 1
        m = j - i
        z = ys[i] + e
        require(z % Q ** m == 0 and z > 0, 'z % Q ** m == 0 and z > 0')
        W = z // Q ** m
        zend = P ** m * W
        require(zend == ys[j] + e, 'zend == ys[j] + e')
        st = {'m': m, 'e': e, 'z_bits': z.bit_length(), 'W_bits': W.bit_length(), 'W': W}
        if j < n:
            znew = ys[j] + word[j]
            sgn = znew - zend
            require(sgn in (1, -1) and sgn == (1 if e == 0 else -1), 'sgn in (1, -1) and sgn == (1 if e == 0 else -1)')
            st['V_next'] = v2(znew)
            st['liouville_bits'] = (P ** m * W + 1).bit_length()
        stages.append(st)
        i = j
    return stages

def term_count_ok(stages):
    for m in range(1, 13):
        for mp in range(1, 13):
            if abs(3 ** (5 * m) - 2 ** (7 * mp)) == 1:
                return False
    return True
