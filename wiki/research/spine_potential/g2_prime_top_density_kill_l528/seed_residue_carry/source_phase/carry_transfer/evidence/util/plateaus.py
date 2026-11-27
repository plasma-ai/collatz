"""Exact source-height plateaus and the finite-horizon real residual."""
from util.checks import require
from fractions import Fraction as F
from util.graph import graph, v2

def run():
    checks = 0
    sample = []
    for h in range(1, 97):
        for s in range(1, 7):
            n = 2 ** h - 1
            y0 = 2 ** s * (n + 1) - 1
            H = h - 1
            x, y = (n, y0)
            lx, ly = (F(n), F(y0))
            P = F(1)
            for j in range(H):
                a = v2(3 * x + 1)
                e = v2(3 * y + 1)
                require(a == e == 1, 'a == e == 1')
                require(y == 2 ** s * x + 2 ** s - 1, 'y == 2 ** s * x + 2 ** s - 1')
                lx += 1 / (3 * P)
                ly += 1 / (3 * P)
                x = (3 * x + 1) // 2
                y = (3 * y + 1) // 2
                P *= F(3, 2)
                checks += 1
            q = 1 - F(1, 2 ** s)
            delta = ly / 2 ** s - lx
            require(delta == q * F(2, 3) ** H, 'delta == q * F(2, 3) ** H')
            require(P * delta == q, 'P * delta == q')
            require((x + 1) % 4 == 2, 'the original fixed source reaches the end of its odd run')
            if h in (2, 16, 96) and s == 3:
                sample.append({'h': h, 'source': n, 'companion': y0, 'plateau_odd_steps': H, 'normalized_carry': str(q), 'limit_difference_at_H': str(delta)})
    _, edges = graph(4, 5)
    long = [((3, 15), (3, 19), 1, 1), ((3, 19), (3, 25), 1, 1), ((3, 25), (3, 17), 2, 2), ((3, 17), (2, 11), 1, 2), ((2, 11), (3, 15), 2, 1)]
    short = [((3, 15), (3, 19), 1, 1), ((3, 19), (4, 25), 2, 1), ((4, 25), (3, 15), 1, 2)]
    for path in (long, short):
        for u, v, a, e in path:
            require((v, a, e) in edges[u], '(v, a, e) in edges[u]')
        require(sum((a for u, v, a, e in path)) == sum((e for u, v, a, e in path)), 'sum((a for u, v, a, e in path)) == sum((e for u, v, a, e in path))')
    prices = [F(3 ** len(path), 2 ** sum((a for u, v, a, e in path))) for path in (long, short)]
    require(prices == [F(243, 128), F(27, 16)], 'prices == [F(243, 128), F(27, 16)]')
    result = {'source_pairs': 96 * 6, 'actual_odd_steps': checks, 'sample': sample, 'branching_cycles': {'long': long, 'short': short, 'prices': list(map(str, prices))}}
    return result
