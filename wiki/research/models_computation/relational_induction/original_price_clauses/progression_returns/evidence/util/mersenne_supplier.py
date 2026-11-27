"""Test fixed incoming prefixes at the exact one-odd-head family terminal.
A prefix with k odd letters is uniform on the exponent class only if that
class fixes 2^b modulo 3^k. No witness is treated as universal without this.
"""
from .common import require
from itertools import product
from .progression_return import affine, end
from .one_odd_head import construct

def main():
    rows = []
    for a in (159, 239, 103):
        B = construct(a, 0, 'EE')
        b = B['b']
        v = (1 << b + 1) - 1
        n = (1024 * (1 << b) - 1024 - 3 * {159: 19, 239: 35, 103: 59}[a]) // 729
        sols = []
        uniform = []
        for L in range(1, 10):
            for word in product('EO', repeat=L):
                w = ''.join(word)
                A, C, D = affine(w)
                num = D * v - C
                if num % A or not 0 < num // A < n:
                    continue
                m = num // A
                require(end(m, w) == v, 'end(m, w) == v')
                rec = {'word': w, 'L': L, 'k': w.count('O'), 'm_minus_n': m - n, 'slope_num': 729 * D, 'slope_den': 512 * A, 'uniform_on_b_class': w.count('O') <= 6}
                sols.append(rec)
                if rec['uniform_on_b_class']:
                    uniform.append(rec)
            if uniform:
                break
        rows.append({'a': a, 'b0': b, 'b_period': 486, 'uniform': uniform, 'shortest_discovered': min(sols, key=lambda r: r['L']) if sols else None, 'scope': 'all literal words length at most 9; this is not all incoming prefixes'})
    return rows
