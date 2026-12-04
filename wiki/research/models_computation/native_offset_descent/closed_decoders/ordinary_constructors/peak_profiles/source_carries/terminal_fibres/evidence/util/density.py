"""Exact first tests of terminal density with a fixed entry and finite past.

The unbounded construction is stated in the companion construction.
This script verifies arithmetic classes, native prefixes, and a seven-value
terminal basis; it makes no universal height claim.
"""

from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
from .modular import log_two
from .checks import require

ROOT = Path(__file__).resolve().parents[1] / 'assets'
BASIS = {0: 1, 1: 7, 2: 25, 3: 29, 4: 5, 5: 17}
L13 = {pow(2, j, 13): j for j in range(12)}
L9 = {pow(2, j, 9): j for j in range(6)}


def terminal(c):
    word = []
    while c != 1:
        p = 3 * c + 1
        e = (p & -p).bit_length() - 1
        word.append(e)
        c = p // 2**e
        require(len(word) < 30, 'explicit terminal tail')
    return word


def choose_ray(C, t, K, r3, r13):
    mod3 = 3 ** (t + K)
    R3 = (C + 3**t * r3) % mod3
    R13 = (C + pow(3, t, 13) * r13) % 13
    require(R3 % 3 != 0, 'unit at three')
    if R13 == 0:
        c = 13
        j, order = log_two(R3 * pow(c, -1, mod3) % mod3, t + K)
        return c, j, order
    coset = (L13[R13] - L9[R3 % 9]) % 6
    c = BASIS[coset]
    j, order = log_two(R3 * pow(c, -1, mod3) % mod3, t + K)
    j13 = L13[R13 * pow(c, -1, 13) % 13]
    require((j13 - j) % 6 == 0, 'compatible logarithms')
    j += order * ((j13 - j) // 6 * pow(order // 6, -1, 2) % 2)
    return c, j, 2 * order


def macro_word(ms):
    n = E = C = 0
    for m in ms:
        nn, ee = 5 * m + 7, 8 * m + 11
        C = 3**nn * C + 2 ** (E + 8 * m)
        n += nn
        E += ee
    return n, E, C


def construct(L, r2, K, r3, r13, s=4, b=27):
    mododd = 13 * 3**K
    odd = r3 + 3**K * ((r13 - r3) * pow(3**K, -1, 13) % 13)
    z = r2 + 2**L * ((odd - r2) * pow(2**L, -1, mododd) % mododd)
    if z == 0:
        z += 2**L * mododd
    y = 2**s * z + b
    word = []
    B = 0
    C = b
    while B < L + s or len(word) < 2:
        p = 3 * y + 1
        e = (p & -p).bit_length() - 1
        word.append(e)
        C = 3 * C + 2**B
        B += e
        y = p // 2**e
    C = 3 * C + 2**B
    t = len(word) + 1
    require(C % 2**s == 0, 'integral zero in source coordinate')
    C //= 2**s
    c, J, period = choose_ray(C, t, K, r3, r13)
    threshold = max(L + 10, B - s + 10, C.bit_length() + 10)
    if J < threshold:
        J += ((threshold - J + period - 1) // period) * period
    # The 2-adic source residue and both odd-modulus residues hold at all J.
    require((-C * pow(3**t, -1, 2**L) - r2) % 2**L == 0, 'source forward cylinder')
    mod = 13 * 3 ** (t + K)
    rr = (c * pow(2, J, mod) - C) % mod
    require(rr % 3**t == 0, 'ordinary normalized source')
    zz = rr // 3**t
    require(zz % 13 == r13 and zz % 3**K == r3, 'actual odd guards')
    require(pow(2, period, mod // gcd(c, mod)) == 1, 'whole exponent progression')
    # Native prefix for every sufficiently large parameter, without writing 2^J.
    bits = B + s + L + 30
    zm = -C * pow(3**t, -1, 2**bits) % 2**bits
    ym = (2**s * zm + b) % 2**bits
    for e in word:
        p = (3 * ym + 1) % 2**bits
        require(p != 0 and (p & -p).bit_length() - 1 == e, 'target prefix native')
        ym = p // 2**e
        bits -= e
    return dict(
        L=L,
        r2=r2,
        K=K,
        r3=r3,
        r13=r13,
        s=s,
        b=b,
        t=t,
        prefix_even=B,
        C=C,
        c=c,
        J0=J,
        period=period,
        final_exponent=f'J+{s - B}',
        target_prefix=word,
        tail=terminal(c),
    )


def run():
    for d, c in BASIS.items():
        require((L13[c % 13] - L9[c % 9]) % 6 == d, 'six terminal cosets')
        terminal(c)
    require(terminal(13) == [3, 4], 'thirteenth-multiple terminal coset')
    tests = []
    # Every residue at 13, including the case requiring terminal c=13.
    for r13 in range(13):
        tests.append(construct(12, 256, 7, 1249, r13))
    R = (2, 1, 2, 1, 2)
    for future, past in [
        ((1,), R),
        ((2,), R * 2),
        ((1, 2), R * 3),
        ((2, 1, 2), R * 4),
        ((1, 2, 1, 2, 1, 1), R * 7),
    ]:
        n, E, C = macro_word(future)
        L = E + 8
        r2 = -C * pow(3**n, -1, 2**L) % 2**L
        np, Ep, Cp = macro_word(past)
        r3 = Cp * pow(2**Ep, -1, 3**np) % 3**np
        rec = construct(L, r2, np, r3, 10)
        rec.update(future=future, past=past)
        tests.append(rec)
    print(
        'terminal basis',
        BASIS,
        'and 13; exact finite source guards',
        len(tests),
        flush=True,
    )

    require(len(tests) == 18, 'all retained finite congruence tests')
    return tests
