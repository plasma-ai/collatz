"""Literal shortcut words and exact original-family cylinders."""

from fractions import Fraction as F
from math import gcd
from .common import require

N0 = 2098057969659
PERIOD = 3 * 2**59
RET = {
    'D': dict(U='OOOOEOOOEEEEOE', V='OEEEEOOOOOOEOE', r=18415, mod=32768),
    'P': dict(U='OOEEEOOOOEO', V='OEOOOEEEOOO', r=4035, mod=4096),
    'E': dict(U='OOEEEOEOEOOOEO', V='OEOOOEOEEOOOEE', r=3075, mod=16384),
}


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x):
    require(x != 0, 'valuation is finite on a nonzero integer')
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def v3(x):
    require(x != 0, 'valuation is finite on a nonzero integer')
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def rank(x):
    u = x >> v2(x)
    w = u + 1
    k = v2(w)
    w >>= k
    s = v3(w)
    w //= 3**s
    return 2 ** (k + s) * w


def pi(u):
    u = u >> v2(u)
    w = u + 1
    k = v2(w)
    w >>= k
    s = v3(w)
    w //= 3**s
    return (k + s, w)


def Q(j, v):
    x = 3**j * v - 1
    x >>= v2(x)
    return pi(x)


def word(n, t):
    w = ''
    a = c = 0
    for i in range(t):
        if n & 1:
            w += 'O'
            a += 1
            c = 3 * c + 2**i
        else:
            w += 'E'
        n = T(n)
    return (w, a, c, n)


def verify_guards():
    """Each guard is exactly the set of odd z mod 2^15 whose source and
    companion (z+6) words are U,V with the stated endpoint behaviour."""
    out = {}
    for name, s in RET.items():
        L = len(s['U'])
        hits = []
        for z in range(1, 2**15, 2):
            wu, au, cu, yu = word(z, L)
            wv, av, cv, yv = word(z + 6, L)
            if wu == s['U'] and wv == s['V']:
                hits.append(z)
        good = []
        for z in hits:
            ok = True
            for h in range(4):
                zz = z + 2**15 * h
                yu = word(zz, L)[3]
                yv = word(zz + 6, L)[3]
                if name == 'E':
                    ok &= yu == yv
                else:
                    ok &= yv == yu + 6 and yu & 1 == 1
            if ok:
                good.append(z)
        expect = [z for z in range(1, 2**15, 2) if z % s['mod'] == s['r']]
        out[name] = dict(
            word_hits=len(hits), guard_hits=len(good), exact=good == expect
        )
        require(good == expect, 'good == expect; ' + str(name))
    return out


def classify(z):
    for name in 'DPE':
        s = RET[name]
        if z % s['mod'] == s['r']:
            return name
    return None


def apply(name, z):
    s = RET[name]
    w, a, c, y = word(z, len(s['U']))
    require(w == s['U'], "w == s['U']")
    return y


def code_map(code):
    A, B, C = (1, 0, 1)
    for letter in code:
        s = RET[letter]
        _, a, c, _ = word(s['r'], len(s['U']))
        a3, cc = (3**a, 2 ** len(s['U']))
        A, B, C = (a3 * A, a3 * B + c * C, cc * C)
    return (A, B, C)


def constructor(code):
    """Least nonnegative l (and its period) whose z executes `code`."""
    A, B, C = code_map(code)
    mod = 2 * C
    r = (C - B) * pow(A, -1, mod) % mod
    _, a, _, z0 = word(N0, 53)
    delta = 3**a * PERIOD // 2**53
    g = gcd(delta, mod)
    require((r - z0) % g == 0, '(r - z0) % g == 0')
    lm = mod // g
    ell = (r - z0) // g * pow(delta // g, -1, lm) % lm
    return (ell, lm)


def actual_path(n, cap=10**4):
    m = (3 * n + 11) // 4
    z = n
    for _ in range(53):
        z = T(z)
    x = m
    for _ in range(51):
        x = T(x)
    require(x == z + 6, 'x == z + 6')
    code = ''
    ts = 53
    while True:
        name = classify(z)
        if name is None or name == 'E':
            return (code, z, ts, name)
        z2 = apply(name, z)
        x2 = word(z + 6, len(RET[name]['U']))[3]
        require(x2 == z2 + 6, 'x2 == z2 + 6')
        z = z2
        code += name
        ts += len(RET[name]['U'])
        if len(code) > cap:
            raise RuntimeError


def qclock(start, end_value):
    """Number of Q steps from pi(start) to pi(end_value) along the orbit."""
    st = pi(start)
    target = pi(end_value)
    q = 0
    while st != target:
        st = Q(*st)
        q += 1
        if q > 10**5:
            raise RuntimeError
    return q
