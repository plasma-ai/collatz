"""Integer and rational cyclic arithmetic; every guard survives optimization."""
from fractions import Fraction as Q
from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def numerators(e, g=3):
    n = len(e)
    D = 2**sum(e)-g**n
    p = 1
    rho = 0
    for i, a in enumerate(e):
        rho += g**(n-1-i)*p
        p <<= a
    rows = [rho]
    for a in e[:-1]:
        z = g*rows[-1]+D
        need(z % 2**a == 0, 'numerator division')
        rows.append(z//2**a)
    need(g*rows[-1]+D == (1 << e[-1])*rows[0], 'complete source wrap')
    return rows, D


def forcing_solution(e, forcing):
    n = len(e)
    D = 2**sum(e)-3**n
    B = 0
    rho = 0
    for i, a in enumerate(e):
        rho += 3**(n-1-i)*2**B*forcing[i]
        B += a
    rows = [Q(rho, D)]
    for i, a in enumerate(e[:-1]):
        rows.append((3*rows[-1]+forcing[i])/2**a)
    need(3*rows[-1]+forcing[-1] == 2**e[-1]*rows[0], 'forcing wrap')
    return rows


def masks(e):
    """All matchings of adjacent source ones, including the cyclic edge."""
    n = len(e)
    edges = [i for i in range(n) if e[i] == e[(i+1)%n] == 1]
    def rec(j, used, chosen):
        if j == len(edges):
            h = tuple(int((i-1)%n in chosen) for i in range(n))
            yield h
            return
        i = edges[j]
        yield from rec(j+1, used, chosen)
        ends = {i, (i+1)%n}
        if not used.intersection(ends):
            yield from rec(j+1, used | ends, chosen | {i})
    yield from rec(0, set(), set())


def primitive(w):
    for d in range(1, len(w)+1):
        if len(w)%d == 0 and tuple(w[:d])*(len(w)//d) == tuple(w):
            return tuple(w[:d])
    raise RuntimeError('period')


def rotation(e, f):
    return any(tuple(e[i:])+tuple(e[:i]) == tuple(f) for i in range(len(e)))
