from fractions import Fraction as F
import itertools

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def follows(n, w):
    x = n
    for b in w:
        if x & 1 != b:
            return None
        x = T(x)
    return x

def least_start(w):
    L = len(w)
    B = 0
    K = 0
    for j, b in enumerate(w):
        if b:
            B = 3 * B + 2 ** j
            K += 1
    mod = 2 ** L
    r = -B * pow(3 ** K, -1, mod) % mod or mod
    if not follows(r, w) is not None:
        raise AssertionError('Failed exact check: follows(r, w) is not None')
    return r

def coeffs(w):
    c = [F(1)]
    for b in w:
        c.append(c[-1] * (F(3, 2) if b else F(1, 2)))
    return c

def live(w):
    c = coeffs(w)
    return all((x > 1 for x in c[1:]))
PRIM = [(1,), (1, 1, 0), (1, 1, 1, 0, 1, 0), (1, 1, 1, 1, 0, 0)]

def run():
    cnt = 0
    for N in range(1, 8):
        for ch in itertools.product(PRIM, repeat=N):
            w = tuple((b for p in ch for b in p))
            r = least_start(w)
            a = follows(r, w)
            c = coeffs(w)
            E = sum((1 / c[j] for j in range(len(w)) if w[j] == 0))
            if not F(a + 1) == c[-1] * (r + 1 + E):
                raise AssertionError((ch,))
            cnt += 1
    return cnt
