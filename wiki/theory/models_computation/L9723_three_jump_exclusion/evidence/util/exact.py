from fractions import Fraction
from .checks import require


def numer(w):
    N = A = 0
    for a in w:
        N = 3 * N + 2**A
        A += a
    return N


def profile(w):
    n, E = len(w), sum(w)
    f = [None] * n
    A = 0
    for j, a in enumerate(w):
        f[j * E % n] = A - (j * E) // n
        A += a
    require(None not in f, 'coprime phase profile')
    return f


def J(w):
    f = profile(w)
    return sum(f[r] != (f[r - 1] if r else f[-1] - 1) for r in range(len(f)))


def word(n, E, f):
    cuts = [j * E // n + f[j * E % n] for j in range(n)] + [E]
    return tuple(cuts[j + 1] - cuts[j] for j in range(n))


def determinant(a):
    a = [r[:] for r in a]
    n = len(a)
    sign = 1
    prev = 1
    for k in range(n - 1):
        p = next((j for j in range(k, n) if a[j][k]), None)
        if p is None:
            return 0
        if p != k:
            a[k], a[p] = (a[p], a[k])
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                t = a[i][j] * pivot - a[i][k] * a[k][j]
                require(t % prev == 0, 'required: t % prev == 0')
                a[i][j] = t // prev
        for i in range(k + 1, n):
            a[i][k] = 0
        prev = pivot
    return sign * a[-1][-1]


def norm(n, u, v):
    a = [[0] * n for _ in range(n)]
    for j in range(n):
        for k, c in ((v, 1), (v - u, 2), (0, -2)):
            q, r = divmod(j + k, n)
            a[r][j] += c * 2**q
    value = abs(determinant(a))
    require(value > 0, 'required: value > 0')
    return (value, value // (value & -value))
