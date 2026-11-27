from math import prod
import sympy as s
from .lp import mutate
from .pair import mutate_pair

def run():
    m = s.Symbol('m')
    for n, period in [(2, 5), (3, 6), (4, 8)]:
        xs = s.symbols('z:' + str(n + 1))
        ys = xs[:n - 1]
        d, u = xs[n - 1:]
        f = s.expand(sum((m ** (n - 1 - r) * u ** (n - 1 - r) * prod(ys[:r]) for r in range(n))))
        fs = tuple([d + m ** n * u ** n] * (n - 1) + [f, d + 1])
        base = fs
        pair = (f, d + 1)
        D, U = s.symbols('D U')
        vals = {**dict(zip(ys, ys)), d: D, u: U}
        for j in range(period):
            i = n if j % 2 == 0 else n - 1
            k = i - (n - 1)
            fs, e = mutate(fs, xs, m, i)
            pair, pe = mutate_pair(pair, (d, u), xs, m, k)
            if not (pair == fs[n - 1:] and s.cancel(e - pe) == 0):
                raise ValueError((n, j))
            vals[xs[i]] = s.cancel(e.subs(vals, simultaneous=True))
            print('n', n, 'step', j + 1, 'verified full formula', flush=True)
        if n == 2:
            if not (s.cancel(vals[d] - U) == 0 and s.cancel(vals[u] - D) == 0):
                raise ValueError('exact identity failed')
            perm = {d: u, u: d}
            expected = list(base)
            expected[n - 1], expected[n] = (expected[n], expected[n - 1])
            expected = tuple((f.subs(perm, simultaneous=True) for f in expected))
            if not fs == expected:
                raise ValueError('exact identity failed')
        else:
            if not (s.cancel(vals[d] - D) == 0 and s.cancel(vals[u] - U) == 0):
                raise ValueError('exact identity failed')
            if not fs == base:
                raise ValueError('exact identity failed')
        print('n', n, 'period', period, 'formal return verified', flush=True)
