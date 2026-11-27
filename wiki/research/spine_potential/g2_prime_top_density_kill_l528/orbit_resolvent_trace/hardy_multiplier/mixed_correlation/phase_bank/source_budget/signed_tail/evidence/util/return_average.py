"""Exact single-spatial-return trial, with every quadratic cross term kept."""

from tail_paths import require
from collections import Counter
from fractions import Fraction as F
from source_cutoff import complete, full_pd, orbit


def correlation(xs, h, delta):
    return sum((xs[t + h] - xs[t] == delta for t in range(max(0, len(xs) - h))))


def test_trial(xs, h, delta, m, actual_positive):
    N = len(xs)
    require(h >= 1 and delta != 0 and (m >= 1), 'h >= 1 and delta != 0 and (m >= 1)')
    cs = {0: 2 * m, **{j: -1 for j in range(-m, m + 1) if j}}
    product = Counter()
    for t, x in enumerate(xs):
        for j, c in cs.items():
            product[t + j * h, x + j * delta] += c
    exact = F(sum((v * v for v in product.values())), (2 * m) ** 2)
    ac = [N] + [correlation(xs, k * h, k * delta) for k in range(1, 2 * m + 1)]
    deficits = [N - v for v in ac]
    expanded = -sum(
        (
            F(ci * cj, (2 * m) ** 2) * deficits[abs(i - j)]
            for i, ci in cs.items()
            for j, cj in cs.items()
        )
    )
    require(exact == expanded, 'exact == expanded')
    crude_upper = F(2, m) * sum(deficits[1 : m + 1])
    require(exact <= crude_upper, 'exact <= crude_upper')
    ray_bound = F((3 * m + 1) * N - (5 * m + 3), 8 * m)
    if actual_positive:
        require(
            all((ac[k] <= (max(0, N - k * h) + 1) // 2 for k in range(1, 2 * m + 1))),
            'all((ac[k] <= (max(0, N - k * h) + 1) // 2 for k in range(1, 2 * m + 1)))',
        )
        require(exact >= ray_bound, 'exact >= ray_bound')
    return dict(
        N=N,
        h=h,
        delta=str(delta),
        m=m,
        correlations=ac,
        exact_full_energy=str(exact),
        cross_retaining_deficit_formula=str(expanded),
        crude_positive_deficit_upper=str(crude_upper),
        ray_lower=str(ray_bound),
        actual_positive=actual_positive,
    )


def run():
    out = dict(cases=[], full_pd_witness=None)
    for label, n, a, c in [
        ('cycle', 1, 3, 1),
        ('source27', 27, 3, 1),
        ('power', 2**64, 3, 1),
        ('odd_completion', (4**32 - 1) // 3, 3, 1),
        ('glide', 2081751768559, 3, 1),
        ('signed5', 5, 3, -1),
        ('signed17', 17, 3, -1),
        ('quinary13', 13, 5, 1),
        ('quinary7_prefix', 7, 5, 1),
    ]:
        xs = orbit(n, 257, a, c)
        for N in [32, 128, 256]:
            ys = xs[1 : N + 1]
            for h in [1, 2, 3, 8]:
                delta = ys[h] - ys[0]
                if delta == 0:
                    delta = 1
                for m in [1, 2, 4, 8]:
                    rec = test_trial(ys, h, delta, m, True)
                    rec.update(label=label, n=n, a=a, c=c)
                    out['cases'].append(rec)
    xs = orbit(1, 258)
    raw, K, p = complete(1)
    starts = full_pd(xs, K, p, 1)
    require(
        all((t in starts for t in range(0, 256, 2))),
        'all((t in starts for t in range(0, 256, 2)))',
    )
    require(correlation(xs[:256], 1, 1) == 128, 'correlation(xs[:256], 1, 1) == 128')
    out['full_pd_witness'] = dict(
        n=1,
        N=256,
        h=1,
        delta=1,
        repeated_full_pd_starts=128,
        deficit=128,
        successor_trial=test_trial(xs[1:257], 1, 1, 1, True),
    )
    for label, xs in [
        ('affine_nonorbit', [5 + 2 * t for t in range(256)]),
        ('quadratic_nonorbit', [4 * (t + 5) ** 2 + 1 for t in range(256)]),
    ]:
        for m in [1, 4, 16]:
            rec = test_trial(xs, 1, xs[1] - xs[0], m, False)
            rec['label'] = label
            out['cases'].append(rec)
    return out
