from fractions import Fraction as Q
from math import prod
import sympy as s
from .lp import mutate

def run():
    for name, source, mm, c, word_kind in [('literal7', [7, 11, 17], 3, 1, 'both'), ('literal11', [11, 17, 13], 3, 1, 'both'), ('A3_trap', [3, 5, 3], 3, 1, 'both'), ('rational5/7', [Q(5, 7), Q(11, 7)], 3, 1, 'both'), ('minus5', [5, 7], 3, -1, 'sum'), ('minus17', [17, 25, 37, 55, 41, 61, 91], 3, -1, 'sum')]:
        n = len(source)
        m = s.Symbol('m')
        ss = s.symbols('z:' + str(n + 2))
        xx = ss[:n]
        u, v = ss[n:]
        base = tuple([m * u * v * xx[(i - 1) % n] + c for i in range(n)] + [prod(xx) + 1, xx[0] + xx[1]])
        print('input', name, 'x', list(map(str, source)), 'm', mm, 'literal unit', c, flush=True)
        words = [('sum', [n + 1, 1])]
        if word_kind == 'both':
            words.append(('product', list(range(1, n)) + [n, 0]))
        for kind, word in words:
            fs = base
            values = list(map(s.Rational, list(source) + [1, 1]))
            for i in word:
                fs, e = mutate(fs, ss, m, i)
                values[i] = s.cancel(e.subs({m: mm, **dict(zip(ss, values))}, simultaneous=True))
            print(kind, 'values', list(map(str, values)), flush=True)
        if name == 'literal7':
            if not values[0] == s.Rational(223, 7):
                raise ValueError('exact identity failed')
        if name == 'literal11':
            if not values[0] == s.Rational(547, 11):
                raise ValueError('exact identity failed')
        if name == 'A3_trap':
            if not values[0] == s.Rational(3283, 27):
                raise ValueError('exact identity failed')
        if name == 'rational5/7':
            if not (values[0] == 8 and values[n] == s.Rational(19, 7)):
                raise ValueError('exact identity failed')
