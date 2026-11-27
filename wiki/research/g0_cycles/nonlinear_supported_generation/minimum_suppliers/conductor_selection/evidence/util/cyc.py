from storage import output_path
from fractions import Fraction as F
import sys


def step(Y, d):
    t = 3 * Y + d
    a = 0
    while t % 2 == 0:
        t //= 2
        a += 1
    return (t, a)


def orbit(Y, d, lim=200000):
    seen = {}
    seq = []
    y = Y
    while y not in seen and len(seq) < lim:
        seen[y] = len(seq)
        z, a = step(y, d)
        seq.append((y, a))
        y = z
    if y not in seen:
        return None
    s = seen[y]
    cyc = seq[s:]
    return cyc


def word(cyc):
    return [a for _, a in cyc]


def primper(w):
    n = len(w)
    for p in range(1, n + 1):
        if n % p == 0 and w == w[p:] + w[:p]:
            return p


def fixed(w):
    n = len(w)
    A = sum(w)
    C = 0
    s = 0
    for i, a in enumerate(w):
        C += 3 ** (n - 1 - i) * 2**s
        s += a
    return F(C, 2**A - 3**n)


if __name__ == '__main__':
    d = int(sys.argv[1])
    Y = int(sys.argv[2])
    c = orbit(Y, d)
    w = word(c)
    m = min((y for y, _ in c))
    print(
        'n',
        len(w),
        'A',
        sum(w),
        'prim',
        primper(w),
        'min',
        m,
        'norm',
        F(m, d),
        'word',
        ''.join(map(str, w)) if len(w) < 80 else '...',
    )
