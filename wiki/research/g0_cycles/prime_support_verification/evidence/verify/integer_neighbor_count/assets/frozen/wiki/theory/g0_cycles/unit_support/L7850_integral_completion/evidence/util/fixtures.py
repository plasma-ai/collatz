"""Exact literal control equations and elementary arithmetic helpers."""
from fractions import Fraction
from sympy import factorint
from sympy.solvers.diophantine.diophantine import diop_DN

def odd_part(n):
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    return (n, a)

def cycle_rows(start, mult, c, steps_max=1000):
    """Odd-to-odd rows of x -> (mult*x + c)/2^a starting at an odd integer."""
    rows = []
    x = start
    for _ in range(steps_max):
        y, a = odd_part(mult * x + c)
        rows.append((x, a, y))
        x = y
        if x == start:
            return rows
    raise RuntimeError('no return')

def pairs_of(rows, mult, c, denom=1):
    """Return (Big, Small) with Big - Small = |c| (as Fractions over denom)."""
    out = []
    for x, a, y in rows:
        lhs = Fraction(mult * x, denom)
        rhs = Fraction(2 ** a * y, denom)
        if c > 0:
            out.append((rhs, lhs))
        else:
            out.append((lhs, rhs))
    return out

def support(fracs):
    s = set()
    for f in fracs:
        for v in (f.numerator, f.denominator):
            s |= set(factorint(abs(v)).keys())
    s.discard(1)
    return sorted(s)

def val_vec(f, primes):
    fn = factorint(abs(f.numerator))
    fd = factorint(abs(f.denominator))
    return [fn.get(p, 0) - fd.get(p, 0) for p in primes]
FIX = {}
r = cycle_rows(65, 3, 47)
FIX['R47'] = dict(rows=r, mult=3, c=47, denom=47, note='3x+1 rational (1,1,1,4)/47')
FIX['Q47'] = dict(rows=r, mult=3, c=47, denom=1, note='offset-47 integer clearing')
FIX['T1'] = dict(rows=cycle_rows(1, 3, 1), mult=3, c=1, denom=1, note='3x+1 {1}')
FIX['M5'] = dict(rows=cycle_rows(5, 3, -1), mult=3, c=-1, denom=1, note='3x-1 {5,7}')
FIX['M17'] = dict(rows=cycle_rows(17, 3, -1), mult=3, c=-1, denom=1, note='3x-1 {17..91}')
FIX['F13'] = dict(rows=cycle_rows(13, 5, 1), mult=5, c=1, denom=1, note='5x+1 {13,33,83}')
FIX['F17'] = dict(rows=cycle_rows(17, 5, 1), mult=5, c=1, denom=1, note='5x+1 {17,43,27}')
FIX['F1'] = dict(rows=cycle_rows(1, 5, 1), mult=5, c=1, denom=1, note='5x+1 {1,3}')

def pell_index(Y):
    """Consecutive pair (Y, Y+1): x=2Y+1, x^2-1 = D y^2.  Return D, y, j, descent."""
    x = 2 * Y + 1
    N = x * x - 1
    f = factorint(N)
    D = 1
    ysq = 1
    for p, e in f.items():
        if e % 2:
            D *= p
        ysq *= p ** (e // 2)
    y = ysq
    if not x * x - D * y * y == 1:
        raise ValueError('Failed exact obligation: x * x - D * y * y == 1')
    sol = diop_DN(D, 1)
    x1, y1 = sol[0]
    xt, yt = (x1, y1)
    j = 1
    seq = [(x1, y1)]
    while xt < x:
        xt, yt = (xt * x1 + D * yt * y1, xt * y1 + yt * x1)
        j += 1
        seq.append((xt, yt))
    if not (xt, yt) == (x, y):
        raise ValueError('Failed exact obligation: (xt, yt) == (x, y)')
    desc = []
    for t in range(1, j):
        if j % t == 0:
            xt_, yt_ = seq[t - 1]
            if xt_ % 2 == 1:
                desc.append(((xt_ - 1) // 2, (xt_ + 1) // 2))
    return (D, y, j, (x1, y1), desc)
