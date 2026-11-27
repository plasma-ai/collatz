from math import prod
import sympy as s
from .lp import mutate

def run():
    m = s.Symbol('m')
    for n in (2, 3, 4):
        xs = s.symbols('z:' + str(n + 1))
        fs = tuple([m * xs[n] * xs[(i - 1) % n] + 1 for i in range(n)] + [prod(xs[:n]) + 1])
        base = fs
        orig = s.symbols('a:' + str(n + 1))
        vals = dict(zip(xs, orig))
        for i in (n, 0, n, 0, n):
            fs, e = mutate(fs, xs, m, i)
            vals[xs[i]] = s.cancel(e.subs(vals, simultaneous=True))
        expected = dict(zip(xs, orig))
        expected[xs[0]], expected[xs[n]] = (orig[n], orig[0])
        if not all((s.cancel(vals[k] - expected[k]) == 0 for k in xs)):
            raise ValueError('exact identity failed')
        swap = {xs[0]: xs[n], xs[n]: xs[0]}
        ff = list(base)
        ff[0], ff[n] = (ff[n], ff[0])
        ff = tuple((f.subs(swap, simultaneous=True) for f in ff))
        if not fs == ff:
            raise ValueError((n, fs, ff))
        print('full pentagon swaps original X0 and U', n, flush=True)
