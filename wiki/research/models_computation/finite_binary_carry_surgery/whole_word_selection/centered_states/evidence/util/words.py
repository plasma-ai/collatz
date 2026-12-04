"""Literal word arithmetic; no cached data or floating-point values."""
from __future__ import annotations

import itertools
from collections import defaultdict
from fractions import Fraction as F

from .checks import require


def num(w: str, mult: int = 3) -> int:
    s = 0
    for i, b in enumerate(w):
        if b == '1':
            s = mult * s + (1 << i)
    return s


def canon(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def necklaces(n: int):
    a = [0] * (n + 1)

    def gen(t, per):
        if t > n:
            if per == n:
                yield ''.join(map(str, a[1:]))
            return
        a[t] = a[t - per]
        yield from gen(t + 1, per)
        for j in range(a[t - per] + 1, 2):
            a[t] = j
            yield from gen(t + 1, t)

    yield from gen(1, 1)


def peak_num(w: str) -> int:
    d = (1 << len(w)) - 3 ** w.count('1')
    x = x0 = num(w)
    peak = x
    for b in w:
        z = 3 * x + d if b == '1' else x
        require(z % 2 == 0, 'z % 2 == 0')
        x = z // 2
        peak = max(peak, x)
    require(x == x0, 'x == x0')
    return peak


def centered_library(lim: int, m: int):
    out = {}
    for length in range(1, lim + 1):
        tables = defaultdict(dict)
        for bits in itertools.product('01', repeat=length):
            w = ''.join(bits)
            k = w.count('1')
            e = num(w) + 3**k - (1 << length)
            require(e not in tables[k], 'e not in tables[k]')
            tables[k][e] = w
        for tab in tables.values():
            for e, w in tab.items():
                if e % (1 << m) == 0 and e // (1 << m) in tab:
                    out[w] = tab[e // (1 << m)]
    return out


def compile_word(w: str, pairs: dict[str, str]):
    lens = sorted({len(u) for u in pairs})
    out = {0: ''}
    for i in range(len(w)):
        if i not in out:
            continue
        for length in lens:
            j = i + length
            if j > len(w):
                break
            v = pairs.get(w[i:j])
            if v is not None:
                acc = out[i] + v
                require(j not in out or out[j] == acc, 'j not in out or out[j] == acc')
                out[j] = acc
    return out.get(len(w))


U = '110111011101'
L9595 = [
    (
        'H59',
        59,
        39,
        32,
        {U: '101110111011', U + '00': '10111010110101', U + '000': '101110101001110'},
    ),
    (
        'H4345',
        4345,
        -1155,
        2048,
        {U + '0': '1001110111011', U + '000': '101110011011100'},
    ),
    (
        'H3769',
        3769,
        2109,
        2048,
        {U + '00': '10111010101110', U + '0000': '1010110011101010'},
    ),
]


def short_swap_excluded(w: str, length: int = 8) -> bool:
    p = len(w)
    d = (1 << p) - 3 ** w.count('1')
    rots = {w[i:] + w[:i] for i in range(p)}
    for r in rots:
        for yl in range(2, min(length, p - 1) + 1):
            x, y = (r[:-yl], r[-yl:])
            for cut in range(1, yl):
                b0, b1 = (y[:cut], y[cut:])
                r1 = x + b1 + b0
                if r1 != r and r1 in rots:
                    delta = num(b1 + b0) - num(b0 + b1)
                    if delta % d:
                        return True
    return False


def reachable(start, adj):
    seen, todo = ({start}, [start])
    while todo:
        u = todo.pop()
        for v in adj.get(u, ()):
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen


def phases(w, x):
    out = [x]
    for b in w:
        x = (3 * x + 1) / 2 if b == '1' else x / 2
        out.append(x)
    return out


def affine_phases(w, a=F(1), b=F(0)):
    out = [(a, b)]
    for bit in w:
        if bit == '1':
            a, b = (3 * a / 2, (3 * b + 1) / 2)
        else:
            a, b = (a / 2, b / 2)
        out.append((a, b))
    return out


def decode(s, length, k):
    w = []
    for i in range(length):
        b = s % 2
        w.append(str(b))
        if b:
            if k <= 0:
                return None
            s = (s - 3 ** (k - 1)) // 2
            k -= 1
        else:
            s //= 2
        if s < 0:
            return None
    return ''.join(w) if s == 0 and k == 0 else None
