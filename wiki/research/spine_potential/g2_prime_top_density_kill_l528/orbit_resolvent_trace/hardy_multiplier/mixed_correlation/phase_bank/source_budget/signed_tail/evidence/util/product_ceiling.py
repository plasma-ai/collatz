"""All-degree ceiling for the one-return algebra at source 27, cut 64."""

from tail_paths import require
from collections import Counter
from fractions import Fraction as F
import scale_dissipation as p


def convolve(f, g):
    h = Counter()
    for i, a in f.items():
        for j, b in g.items():
            h[i + j] += a * b
    return dict(h)


def run(product_records):
    n, N, r = (27, 64, 4)
    xs, starts = p.complete_case(n, N + 1)
    features, _, _ = p.current_features(xs[:N], starts, r)
    require(
        features == [{(15, 486): 2, (-15, -486): 2}],
        'features == [{(15, 486): 2, (-15, -486): 2}]',
    )
    ac = p.parity_counts(xs[:N], xs[1 : N + 1], N)
    moments = [ac[15 * k, 486 * k] for k in range(5)]
    require(moments == [64, 2, 1, 0, 0], 'moments == [64, 2, 1, 0, 0]')
    D = {-2: 1, -1: 2, 1: 2, 2: 1}
    power = {0: 1}
    terms = []
    series = F(0)
    degree = 10
    for j in range(degree + 1):
        mu = power.get(0, 0)
        terms.append(mu)
        series += F((-1) ** j * mu, 320**j)
        power = convolve(power, D)
    center = 1 - F(4, 5) * series
    rho = F(3, 160)
    err = F(4, 5) * rho ** (degree + 1) / (1 - rho)
    low, high = (center - err, center + err)
    results = product_records
    row = next((v for v in results if v['label'] == 'source27'))
    old, quadratic = (F(row['old_w']), F(row['product_w']))
    require(
        F(61, 317) <= low < high <= quadratic <= old,
        'F(61, 317) <= low < high <= quadratic <= old',
    )
    require(quadratic - low < F(1, 10**8), 'quadratic - low < F(1, 10 ** 8)')
    result = dict(
        n=n,
        N=N,
        r=r,
        alpha=[15, 486],
        ray_correlations=moments,
        conditional_density='64+4*cos(theta)+2*cos(2*theta)=61+4*(cos(theta)+1/2)^2',
        density_lower=61,
        pointwise_cost_lower='61/317',
        neumann_degree=degree,
        exact_constant_terms=terms,
        uniform_ratio=str(rho),
        mean_inverse_error=str(err),
        all_degree_cost_interval=[str(low), str(high)],
        old_cost=str(old),
        quadratic_cost=str(quadratic),
        total_gain_upper=str(old - low),
        further_gain_upper=str(quadratic - low),
    )
    return result
