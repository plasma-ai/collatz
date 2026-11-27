"""Exact constant-height machinery: words, rational cycles, S,U,W,Y,X,V, returns."""
from fractions import Fraction as F
import random, math

def v2(n):
    n = abs(n)
    if n == 0:
        return 10 ** 9
    return (n & -n).bit_length() - 1

def v2q(q):
    q = F(q)
    return v2(q.numerator) - v2(q.denominator)

def v3(n):
    n = abs(n)
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k

def build_word(alpha, J, H, s0):
    """alpha: list length t; J: set of reversal steps (mod t); s0 in {+1,-1}."""
    t = len(alpha)
    s = [s0]
    for i in range(2 * t):
        s.append(-s[-1] if i % t in J else s[-1])
    if not (s[t] == -s[0] and s[2 * t] == s[0]):
        raise ValueError('Required exact check failed: s[t] == -s[0] and s[2 * t] == s[0]')
    e = [0] * (2 * t)
    for i in range(t):
        if i in J:
            if s[i] == 1:
                e[i] = alpha[i] + H
                e[i + t] = alpha[i] - H
            else:
                e[i] = alpha[i] - H
                e[i + t] = alpha[i] + H
        else:
            e[i] = e[i + t] = alpha[i]
    if min(e) < 1:
        return (None, None)
    return (e, s[:2 * t])

def rho(w):
    K = len(w)
    E = 0
    r = 0
    for j in range(K):
        r += 3 ** (K - 1 - j) * 2 ** E
        E += w[j]
    return r

def cycle(w):
    K = len(w)
    A = sum(w)
    Dl = 2 ** A - 3 ** K
    xs = [F(rho(w[i:] + w[:i]), Dl) for i in range(K)]
    for i in range(K):
        if not xs[(i + 1) % K] * 2 ** w[i] == 3 * xs[i] + 1:
            raise ValueError('Required exact check failed: xs[(i + 1) % K] * 2 ** w[i] == 3 * xs[i] + 1')
    return xs

def coords(w, H):
    K = len(w)
    t = K // 2
    a = sum(w) // 2
    xs = cycle(w)
    B = 2 ** H
    b = 3 ** v3(B - 1)
    c = (B - 1) // b
    h = [sum((w[(i + j) % K] for j in range(t))) - a for i in range(K)]
    if not all((abs(x) == H for x in h)):
        raise ValueError(h)
    out = []
    for i in range(t):
        sg = 1 if h[i] > 0 else -1
        m = min(h[i], 0)
        U = F(2) ** (-m) * (xs[i] - F(2) ** h[i] * xs[i + t])
        S = F(2) ** (-m) * (xs[i] + F(2) ** h[i] * xs[i + t])
        W = sg * U / b
        Y = (S - b * W) / (2 * B)
        X = (S + b * W) / 2
        if not {X, Y} == {xs[i], xs[i + t]}:
            raise ValueError('Required exact check failed: {X, Y} == {xs[i], xs[i + t]}')
        V = c * Y + W
        out.append(dict(i=i, s=sg, U=U, S=S, W=W, Y=Y, X=X, V=V))
    return (out, dict(t=t, a=a, B=B, b=b, c=c, D=2 ** a - 3 ** t, M=2 ** a + 3 ** t, h=h, xs=xs))

def random_ch_word(t, H, k, rng, maxa=6):
    """random alpha with k reversals at letters >= H+1."""
    J = sorted(rng.sample(range(t), k))
    alpha = []
    for i in range(t):
        if i in J:
            alpha.append(H + 1 + rng.choice([0, 0, 0, 1, 2]))
        else:
            alpha.append(rng.choice([1, 1, 1, 2, 2, 3, 4][:maxa]))
    s0 = rng.choice([1, -1])
    return (alpha, set(J), s0)
