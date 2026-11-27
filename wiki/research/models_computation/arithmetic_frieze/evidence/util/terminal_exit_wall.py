from fractions import Fraction as Q
from math import prod
import sympy as s
from .lp import mutate, hats, calibration

def run():
    m = s.Symbol('m')
    for n in range(2, 5):
        xs = s.symbols('z:' + str(n + 1))
        ys = xs[:n - 1]
        D, V = xs[n - 1:]
        d = n - 1
        C = s.expand(sum((m ** (d - r) * V ** (d - r) * prod(ys[:r]) for r in range(n))))
        fs = tuple([D + m ** n * V ** n] * (n - 1) + [C, D + 1])
        fs, e = mutate(fs, xs, m, n)
        if not (e == (D + 1) / V or s.cancel(e - (D + 1) / V) == 0):
            raise ValueError('exact identity failed')
        fs, e = mutate(fs, xs, m, n - 1)
        rh = s.expand(sum((m ** (d - r) * V ** r * prod(ys[:r]) for r in range(n))))
        if not s.cancel(e - rh / D) == 0:
            raise ValueError('exact identity failed')
        hh = hats(fs, xs, m)
        Z = D
        W = (Z + m ** d) / V
        for j in range(1, n):
            H = sum((m ** (j - 1 - r) * V ** r * prod(ys[:r]) for r in range(j)))
            A = sum((m ** (d - r) * V ** (r - 1) * prod(ys[:r]) for r in range(1, j)))
            proposed = (m ** j * (W + A) ** n + H * Z ** d) / prod(ys[:j])
            if not s.cancel(hh[j - 1] / ys[j - 1] - proposed) == 0:
                raise ValueError((n, j))
        print('symbolic exit formulas verified', n, flush=True)
    for name, x, mult, c in [('rational19', [Q(19, 5), Q(31, 5), Q(49, 5)], 3, 1), ('five13', [Q(13), Q(33), Q(83)], 5, 1), ('five17', [Q(17), Q(43), Q(27)], 5, 1), ('terminal', [Q(1)] * 4, 3, 1)]:
        n = len(x)
        qq = [(mult * x[i - 1] + c) / x[i] for i in range(n)]
        D = prod(qq) - mult ** n
        for k in range(n):
            ys = [qq[(k + r) % n] for r in range(1, n)]
            vv = D + 1
            zz = sum((mult ** (n - 1 - r) * vv ** r * prod(ys[:r]) for r in range(n))) / D
            ww = (zz + mult ** (n - 1)) / vv
            print(name, 'cut', k, 'source max', max(x), 'D', D, 'V', vv, 'Z', zz, 'W', ww, flush=True)
            if mult == 3 and n >= 3:
                if not zz > max(x):
                    raise ValueError('exact identity failed')
            if mult == 3 and n >= 4:
                if not ww > max(x):
                    raise ValueError('exact identity failed')
            if name == 'five13' and k == 0:
                if not (zz == 43 and zz < max(x) and (ww == 17)):
                    raise ValueError('exact identity failed')
    for n in range(3, 30):
        for D in range(5, 100):
            if not (2 * (D + 1)) ** (n - 1) > (3 ** n + D) * (Q(3, 2) ** n - 1):
                raise ValueError('exact identity failed')
            if n >= 5:
                if not 2 ** (n - 1) * (D + 1) ** (n - 2) > (3 ** n + D) * (Q(3, 2) ** n - 1):
                    raise ValueError('exact identity failed')
    print('finite inequality assertions passed', flush=True)
