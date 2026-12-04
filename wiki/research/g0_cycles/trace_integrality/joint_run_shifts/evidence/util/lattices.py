"""Exact signed relation lattices and successive minima in four specified cells."""
from checks import require
from common import HERE
import json
from fractions import Fraction as F
from math import floor, gcd
from pathlib import Path
from sympy import factorint, n_order

def egcd(a, b):
    if not b:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - a // b * y)

def norm(v, A, K):
    return max(F(abs(v[0]), A), F(abs(v[1]), K))

def det(v, w):
    return v[0] * w[1] - v[1] * w[0]

def lattice(K, A):
    D = 2 ** A - 3 ** K
    order = int(n_order(2, D))
    T = order // 2 if order % 2 == 0 and pow(2, order // 2, D) == D - 1 else order
    if gcd(K, T) == 1:
        a0 = A * pow(K, -1, T) % T
        cmin = 1 if pow(2, a0, D) in (3, D - 3) else K
    else:
        a0, cmin = (None, K)
    u = (A, K)
    if cmin == K:
        w, index = ((T, 0), K * T)
    else:
        m0 = (A - K * a0) // T
        g, s, t = egcd(K, m0)
        if g == -1:
            g, s, t = (-g, -s, -t)
        require(g == 1, 'g == 1')
        n = -t
        w, index = ((s * T + n * a0, n), T)
    require(abs(det(w, u)) == index, 'abs(det(w, u)) == index')
    H = F(index, A * K)
    center = -(F(w[0], A) + F(w[1], K)) / 2
    ns = (floor(center), floor(center) + 1)
    upper = max(F(1), min((norm((w[0] + n * A, w[1] + n * K), A, K) for n in ns)))
    qmax = floor(2 * upper / H)
    require(qmax < 100000, 'qmax < 100000')
    candidates = [(F(1), u)]
    for q in range(1, qmax + 1):
        lo = max(-upper - F(q * w[0], A), -upper - F(q * w[1], K))
        hi = min(upper - F(q * w[0], A), upper - F(q * w[1], K))
        low = -floor(-lo)
        high = floor(hi)
        c = -(F(q * w[0], A) + F(q * w[1], K)) / 2
        testns = sorted({low, high, floor(c) - 1, floor(c), floor(c) + 1, floor(c) + 2})
        for n in testns:
            if low <= n <= high:
                v = (q * w[0] + n * A, q * w[1] + n * K)
                candidates.append((norm(v, A, K), v))
    candidates.sort()
    first = candidates[0]
    second = min((x for x in candidates if det(x[1], first[1]) != 0))
    for _, v in (first, second):
        ratio = pow(2, v[0], D) * pow(3, -v[1], D) % D
        require(ratio in (1, D - 1), 'ratio in (1, D - 1)')
    return dict(K=K, A=A, D=D, factors={str(p): int(e) for p, e in factorint(D).items()}, order2=order, signed_order2=T, c_projection=cmin, basis=[u, w], index=index, norm='max(abs(a)/A,abs(c)/K)', lambda1=str(first[0]), v1=first[1], lambda2=str(second[0]), v2=second[1], qmax=qmax, two_prefix_moves_excluded=first[1] == u and second[0] > 2)
if __name__ == '__main__':
    rows = []
    for K, A in [(17, 27), (19, 31), (29, 46), (41, 65)]:
        row = lattice(K, A)
        rows.append(row)
        print(json.dumps(row), flush=True)
    (HERE / 'lattices.json').write_text(json.dumps(rows, indent=2) + '\n')
