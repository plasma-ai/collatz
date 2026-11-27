"""Exact contact projections from the complete ordinal source."""
from fractions import Fraction as F
import math


from common import check


def word_of(x, L):
    w = []
    for _ in range(L):
        if x % 2:
            w.append(1)
            x = (3 * x + 1) // 2
        else:
            w.append(0)
            x //= 2
    return w


def source(word, a=3, eta=1):
    """Ordinal source f_m = eta 2^J_(m-1) (2^e_m - 1), e_m even letters after
    the m-th odd letter (e_0: before the first)."""
    gaps = [0]
    for b in word:
        if b:
            gaps.append(0)
        else:
            gaps[-1] += 1
    # gaps[0] = leading evens, gaps[m] = evens after the m-th odd letter
    f, J = [], []
    Jprev = 0
    for m, e in enumerate(gaps):
        f.append(eta * (2 ** Jprev) * (2 ** e - 1))
        Jprev += e
        J.append(Jprev)
    return f, J


def proj_quad(C, y):
    n = len(y)
    return sum(y[i] * C[i][j] * y[j] for i in range(n) for j in range(n))


def test_transverse(seed, n, a=3):
    Y = seed + 1
    w = word_of(seed, 40 * n + 60)
    f, J = source(w, a)
    check(len(f) > 2 * n + 2, 'enough ordinals')
    weights = [2 ** (n - m) * a ** m for m in range(n + 1)]
    S, s = [], F(0)
    for m in range(n + 1):
        s += F(f[m] * 2 ** m, a ** m)
        S.append(s)
    y = [Y + S[m] for m in range(n + 1)]
    C = [[F(int(i == j)) for j in range(n + 1)] for i in range(n + 1)]
    rows = []
    for j in range(0, n):
        # metric from current projector
        H = [[sum(T1 * C[i][k] * T2 for i, T1 in enumerate(c1) for k, T2 in enumerate(c2))
              for c2 in ([F(1)] * (n + 1), S)] for c1 in ([F(1)] * (n + 1), S)]
        detH = H[0][0] * H[1][1] - H[0][1] * H[1][0]
        if detH == 0:
            rows.append(dict(j=j, kind='rank_drop'))
            break
        Q = [[H[1][1] / detH, -H[0][1] / detH], [-H[1][0] / detH, H[0][0] / detH]]
        r = (F(1), F(-Y))
        alpha = sum(r[i] * Q[i][k] * r[k] for i in range(2) for k in range(2))
        detQ = Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]
        gamma2 = detQ / alpha
        yy = proj_quad(C, y)
        check(gamma2 * yy == 1, 'transverse identity gamma2 = 1/(y^t C y)')
        check(yy <= sum(v * v for v in y), 'projection shrinks the value vector')
        price = max(abs(v) for v in y)
        check(gamma2 * (n + 1) * price ** 2 >= 1, 'transverse floor')
        rows.append(dict(j=j, gamma2_bits=math.log2(gamma2) / 2,
                         floor_bits=-math.log2((n + 1) ** 0.5 * float(price)),
                         ratio_bits=math.log2(alpha / gamma2) / 2))
        if j == n - 1:
            break
        # next contact functional: h_m = f_(m+j+1)/weights_m
        h = [F(f[m + j + 1], weights[m]) for m in range(n + 1)]
        Ch = [sum(C[i][k] * h[k] for k in range(n + 1)) for i in range(n + 1)]
        h2 = sum(h[i] * Ch[i] for i in range(n + 1))
        if h2 == 0:
            continue
        C = [[C[i][k] - Ch[i] * Ch[k] / h2 for k in range(n + 1)] for i in range(n + 1)]
    return dict(seed=seed, Y=Y, n=n, rows=rows)
