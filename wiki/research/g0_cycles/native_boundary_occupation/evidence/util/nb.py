"""Native boundary occupation: runs, run-end levels and the exact terminal graph."""

from fractions import Fraction as F
from collections import defaultdict

P = [1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]


def T(q, x):
    return (3 * x + q) // 2 if x % 2 else x // 2


def split(n):
    a = b = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    while n % 3 == 0:
        n //= 3
        b += 1
    return (n, a, b)


def core(n):
    return split(n)[0]


def w(n):
    _, a, b = split(n)
    return a + 2 * b


def cycle(q, x0):
    X = [x0]
    y = T(q, x0)
    while y != x0:
        X.append(y)
        y = T(q, y)
    return X


NEXT = {}
for i, a in enumerate(P):
    y = -a
    z = (3 * y + 1) // 2 if y % 2 else y // 2
    NEXT[a] = -z
if not all((b in P for b in NEXT.values())):
    raise ArithmeticError(
        'Failed exact obligation: all((b in P for b in NEXT.values()))'
    )


def theta(q, z, b):
    return w(z + b * q) - (1 if z == 2 * q else 0)


def boundary_states(q, X, mode='numerator'):
    """All (i,a,z,b) with chart from X[i] (anchor a) to terminal z (anchor b)."""
    N = len(X)
    K = sum((x % 2 for x in X))
    D = abs(2**N - 3**K)
    out = []
    for i, x in enumerate(X):
        for a in P:
            cx = core(x + a * q)
            for z in (q, 2 * q):
                for b in P:
                    cz = core(z + b * q)
                    if cz % cx:
                        continue
                    c = cz // cx
                    if mode == 'numerator' and D % c:
                        continue
                    if mode == 'smooth' and c != 1:
                        continue
                    out.append((i, a, z, b, c))
    return out


def prefix(X):
    """E(i) cumulative excess 2k-n over first i steps, i=0..N."""
    E = [0]
    for x in X:
        E.append(E[-1] + (2 * (x % 2) - 1))
    return E


def level(q, X, E, st, wind=0):
    i, a, z, b, c = st
    N = len(X)
    return E[i] + wind * E[N] - w(X[i] + a * q) + theta(q, z, b)


def run_end(q, X, i, a):
    """Follow the run of (i,a); return (steps, end index mod N, end anchor)."""
    N = len(X)
    s = 0
    while (X[i] + a * q) % 2 == 0:
        i = (i + 1) % N
        a = NEXT[a]
        s += 1
        if s > 4 * N + 200:
            raise RuntimeError('run wraps')
    return (s, i, a)
