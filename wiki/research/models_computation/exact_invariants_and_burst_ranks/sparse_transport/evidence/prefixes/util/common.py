"""Exact burst arithmetic and optimization-immune evidence obligations."""

_checker = None


def bind(checker):
    global _checker
    _checker = checker


def require(ok, message):
    if _checker is not None:
        _checker.check(message, bool(ok))
    if not ok:
        raise RuntimeError(message)


def valuation(n, p):
    require(n != 0, 'valuation domain')
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def shortcut(n, a=3, c=1):
    return (a*n+c)//2 if n % 2 else n//2


def pi(n):
    require(n > 0 and n % 2, 'positive odd fiber representative')
    k = valuation(n+1, 2)
    w = (n+1)//2**k
    s = valuation(w, 3)
    return k+s, w//3**s


def rank(x):
    return 2**x[0]*x[1]


def Q(x):
    z = 3**x[0]*x[1]-1
    return pi(z//2**valuation(z, 2))


def fiber(x):
    j, v = x
    return [2**i*3**(j-i)*v-1 for i in range(1, j+1)]


def iterate(n, steps):
    for _ in range(steps):
        n = shortcut(n)
    return n


def quotient_prefix(n, steps):
    """Complete the last even run, also for meetings inside that run."""
    out = [pi(n)]
    for _ in range(steps):
        was_even = not n % 2
        n = shortcut(n)
        if was_even and n % 2:
            require(Q(out[-1]) == pi(n), 'literal quotient clock')
            out.append(pi(n))
    if not n % 2:
        n //= 2**valuation(n, 2)
        require(Q(out[-1]) == pi(n), 'completed final even run')
        out.append(pi(n))
    return out


def roots_before_descent(source):
    record = rank(source)
    x = source
    seen = set()
    out = []
    while x != (1, 1) and rank(x) >= record:
        require(x not in seen, 'finite test reaches canonical descent')
        seen.add(x)
        out.append(x)
        x = Q(x)
    return out
