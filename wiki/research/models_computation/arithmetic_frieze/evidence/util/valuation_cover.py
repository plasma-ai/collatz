from itertools import combinations
from math import prod
import sympy as s
from .lp import mutate

def run():
    for n in range(2, 7):
        m = s.Symbol('m')
        xs = s.symbols('z:' + str(n + 1))
        count = 0
        for r in range(n):
            for A in combinations(range(n), r):
                if any(((i - 1) % n in A for i in A)):
                    continue
                fs = tuple([m * xs[n] * xs[(i - 1) % n] + 1 for i in range(n)] + [prod(xs[:n]) + 1])
                active = set()
                for i in A:
                    nf, formula = mutate(fs, xs, m, i)
                    if not s.cancel(formula - (m * xs[n] * xs[(i - 1) % n] + 1) / xs[i]) == 0:
                        raise ValueError('exact identity failed')
                    active.add(i)
                    expect = prod((xs[j] for j in active)) + prod((xs[j] for j in range(n) if j not in active))
                    if not s.expand(nf[n] - expect) == 0:
                        raise ValueError((n, A, fs, nf[n], expect))
                    fs = nf
                count += 1
        print('rank', n + 1, 'independent subsets', count, 'all symbolic first-partner and F_U identities pass', flush=True)
