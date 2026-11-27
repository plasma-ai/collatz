"""Exact carry arithmetic and explicit optimized-Python-safe checks."""

from tools import Checker

CHECKER = Checker(quiet=True)


def need(condition, message):
    if not CHECKER.check(str(message), bool(condition)):
        raise RuntimeError(message)


def carry(e, m):
    s = 0
    p = 1
    for i, v in enumerate(e):
        s += p * m ** (len(e) - i - 1)
        p <<= v
    return s


def canon(e):
    return min(e[i:] + e[:i] for i in range(len(e)))


def literal(e, m, b):
    D = (1 << sum(e)) - m ** len(e)
    rs = [b * carry(e[i:] + e[:i], m) for i in range(len(e))]
    if any(r % D for r in rs):
        return None
    ys = [r // D for r in rs]
    need(all(y > 0 and y % 2 for y in ys), (m, b, e, ys))
    need(all(m * y + b == (1 << ex) * z for y, ex, z in zip(ys, e, ys[1:] + ys[:1])), 'literal')
    return ys


def rank(e, ys):
    K = len(e)
    for t in range(1, K+1):
        if K % t == 0 and e[:t] * (K // t) == e:
            return (t, max(ys))
    raise AssertionError('period')


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in comps(total - first, parts - 1):
            yield (first,) + rest


def primitive(w):
    n = len(w)
    for p in range(1, n):
        if n % p == 0 and w == w[p:] + w[:p]:
            return False
    return True
