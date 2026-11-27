"""Primitive consecutive polynomial circuits by exact cofactor division."""
from flint import fmpz_poly
from algebra import require
def phi_table(n, word):

    def c(m):
        if m >= 0:
            return sum((word[2 * n + j] for j in range(m)))
        return -sum((word[2 * n + j] for j in range(m, 0)))
    return {m: m * (m - 1) // 2 + c(m) for m in range(1 - 2 * n, n + 1)}

def det_bareiss(M):
    M = [row[:] for row in M]
    n = len(M)
    prev = fmpz_poly(1)
    sign = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    M[k], M[r] = (M[r], M[k])
                    sign = -sign
                    break
            else:
                return fmpz_poly(0)
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * M[k][k] - M[i][k] * M[k][j]
                q, r = divmod(num, prev)
                require(r == 0, 'Exact reconstruction: r == 0')
                M[i][j] = q
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def ypow(e):
    return fmpz_poly([0] * e + [1])

def stair(n, word):
    P = phi_table(n, word)
    T = [[ypow(P[i - k]) for k in range(2 * n + 1)] for i in range(1, n + 1)]
    vecs = []
    for h in range(n + 1):
        cols = list(range(h, h + n + 1))
        W = [fmpz_poly(0)] * (2 * n + 1)
        for idx, k in enumerate(cols):
            sub = [[T[i][kk] for kk in cols if kk != k] for i in range(n)]
            W[k] = (-1) ** idx * det_bareiss(sub)
        g = fmpz_poly(0)
        for w in W:
            if w != 0:
                g = w if g == 0 else g.gcd(w)
        if g == 0:
            vecs.append(None)
            continue
        b = [w // g if w != 0 else fmpz_poly(0) for w in W]
        for i in range(n):
            s = fmpz_poly(0)
            for k in range(2 * n + 1):
                s += T[i][k] * b[k]
            require(s == 0, 'Exact reconstruction: s == 0')
        vecs.append((b, g, W))
    return (T, vecs)
