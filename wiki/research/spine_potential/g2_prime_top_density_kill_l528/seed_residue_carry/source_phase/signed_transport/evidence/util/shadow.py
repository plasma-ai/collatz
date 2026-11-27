"""Finite real-shadow diagnostics and an exact periodic-tape drift test."""
from .checks import require
from fractions import Fraction as F
from .histories import v2
from .returns import affine

def history(n):
    out = []
    while n != 1:
        out.append(n)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return out + [1]

def run():
    records = []
    for n in [1, 3, 27, (4 ** 8 - 1) // 3, 2 ** 30, 2 ** 30 - 1, 59047, 514176091]:
        xs = history(n)
        R = len(xs) - 1
        lam = [F(1)] * len(xs)
        for t in range(R - 1, -1, -1):
            lam[t] = lam[t + 1] * F(2, 3 if xs[t] % 2 else 1)
        sig = [l - x for l, x in zip(lam, xs)]
        require(all((s >= 0 for s in sig)), 'all((s >= 0 for s in sig))')
        ext = xs + [2, 1, 2, 1]
        ds = [v2(x + 1) for x in ext]
        score = [3 * d - 2 * t for t, d in enumerate(ds)]
        suffix = [0] * len(score)
        best = -10 ** 9
        for t in range(len(score) - 1, -1, -1):
            best = max(best, score[t])
            suffix[t] = best
        pd = [t for t in range(R) if ds[t] <= 2 and score[t] == suffix[t]]
        rises = {}
        for label, values in [('lambda', lam), ('x_over_sigma', [None if s == 0 else F(x) / s for x, s in zip(xs, sig)]), ('lambda_over_1_plus_sigma', [l / (1 + s) for l, s in zip(lam, sig)])]:
            for t, u in zip(pd, pd[1:]):
                if values[t] is not None and values[u] is not None and (values[u] > values[t]):
                    rises[label] = {'times': [t, u], 'states': [xs[t], xs[u]], 'values': [values[t], values[u]]}
                    break
        records.append({'source': n, 'end': R, 'cycle': [1, 2], 'infinite_Lambda': 'infinite', 'pd_depth_at_most_2': len(pd), 'finite_shadow_rises': rises})
    aa = (1,) * 10 + (4, 1, 1, 2, 5)
    M, B, L = affine(aa)
    sigma = F(B, M - 2 ** L)
    P = F(M, 2 ** L)
    x = F(1)
    nx = P * x + F(B, 2 ** L)
    require(P > 1 and nx > x and (sigma > 0), 'P > 1 and nx > x and (sigma > 0)')
    require(nx + sigma == P * (x + sigma), 'nx + sigma == P * (x + sigma)')
    data = {'complete_histories': records, 'periodic_real_test': {'odd_exponents': aa, 'P': P, 'sigma': sigma, 'x': x, 'next_x': nx, 'lambda_before': x + sigma, 'lambda_after': nx + sigma, 'ratio_before': x / sigma, 'ratio_after': nx / sigma}}
    return data
