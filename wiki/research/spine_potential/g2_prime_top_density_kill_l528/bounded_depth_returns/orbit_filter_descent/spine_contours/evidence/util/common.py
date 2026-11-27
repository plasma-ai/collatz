"""Ordinary shortcut arithmetic with explicit, optimization-safe checks."""

def require(ok, name):
    if not ok:
        raise RuntimeError(name)


def val(x, p):
    require(x > 0, 'positive valuation input')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def T(x, q=3, c=1):
    return (q*x+c)//2 if x % 2 else x//2


def order(x):
    d = val(x+1, 2)
    return ((x+1)//2**d, d)


def psi(x):
    a, b = val(x+1, 2), val(x+1, 3)
    return ((x+1)//(2**a*3**b), a+b)
