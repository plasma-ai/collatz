"""Exact rational identities and explicitly scoped fixtures."""

from array import array
from collections import deque
from fractions import Fraction as F

from .checks import require

ROOTS = [
    (11, '11221133'),
    (59, '121213'),
    (73, '11312133'),
    (83, '1113213'),
    (209, '11312132'),
    (233, '12121222'),
    (499, '1121221213'),
    (827, '1121231141313'),
    (1201, '1221223'),
    (1753, '113121221213'),
    (2617, '121221222'),
    (2777, '112221321412'),
    (9097, '1222122221232'),
    (10289, '1212221222'),
    (67033, '12213122213'),
    (103427, '112212212213'),
    (384001, '12222221223'),
    (1358857, '1212221222123'),
]


def v2(a):
    return (a & -a).bit_length() - 1


def pts(word):
    w = tuple(map(int, word)) if isinstance(word, str) else tuple(word)
    n = len(w)
    E = sum(w)
    N = sum((3 ** (n - 1 - j) * 2 ** sum(w[:j]) for j in range(n)))
    D = 2**E - 3**n
    x = F(N, D)
    out = []
    for a in w:
        out.append(x)
        x = (3 * x + 1) / 2**a
    require(x == out[0], 'x == out[0]')
    return (w, out, N, D)


def cycles(d, A):
    count = (A + 1) // 2
    nxt = array('i', [-1]) * count
    indeg = array('i', [0]) * count
    for i in range(count):
        z = 3 * (2 * i + 1) + d
        b = z >> v2(z)
        if b <= A:
            j = (b - 1) // 2
            nxt[i] = j
            indeg[j] += 1
    queue = deque((i for i in range(count) if not indeg[i]))
    while queue:
        i = queue.popleft()
        j = nxt[i]
        nxt[i] = -1
        if j >= 0:
            indeg[j] -= 1
            if indeg[j] == 0:
                queue.append(j)
    out = []
    for i in range(count):
        if nxt[i] < 0:
            continue
        c = []
        j = i
        while nxt[j] >= 0:
            c.append(2 * j + 1)
            k = nxt[j]
            nxt[j] = -1
            j = k
        require(j == i, 'j == i')
        es = tuple((v2(3 * a + d) for a in c))
        if sum(es) < 2 * len(es):
            out.append(
                {
                    'n': len(c),
                    'E': sum(es),
                    'lo': min(c),
                    'hi': max(c),
                    'word': es,
                    'nums': c,
                }
            )
    return sorted(out, key=lambda r: r['hi'])


def factors(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def main():
    for d, word in ROOTS:
        w, xs, _, _ = pts(word)
        bound = max(xs) * d
        require(
            bound.denominator == 1 and all(x.denominator == d for x in xs),
            'root common reduced denominator',
        )
        require(all(p % 8 in (1, 3) for p in factors(d)), 'root prime residue classes')
        found = cycles(d, int(bound))
        require(
            len(found) == 1
            and found[0]['hi'] == bound
            and found[0]['n'] == len(w)
            and found[0]['E'] == sum(w),
            'unique root orbit at or below candidate complete height',
        )
