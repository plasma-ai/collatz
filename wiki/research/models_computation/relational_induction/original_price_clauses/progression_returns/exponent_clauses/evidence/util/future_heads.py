"""Exact finite checks; infinite scope is supplied by the owning proof."""


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def stats(N):
    x = 3**N - 1
    t = o = 0
    while x != 1:
        if t > 200000:
            raise RuntimeError(('cap', N))
        o += x & 1
        x = T(x)
        t += 1
    return (t, o, 2 * N + 2 * o - t)


def run():
    q = 1016
    rows = []
    ceiling = 2
    while 4**ceiling <= 2**q * (3**ceiling - 1):
        ceiling += 1
    for N in range(527, ceiling):
        t, o, c = stats(N)
        if c == q:
            rows.append({'N': N, 'time': t, 'odd': o, 'charge': c})
    return {'charge': q, 'first_excluded_exponent': ceiling, 'matching_exponents': rows}
