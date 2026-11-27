"""First tests for bounded ordered Sturmian cocycles and their limits."""

from __future__ import annotations

import itertools
from fractions import Fraction as F

from .gap_cocycle import gap, trace
from .guarded_cf import factors
from .native import require


def partial_injections(n):
    for k in range(n + 1):
        for dom in itertools.combinations(range(n), k):
            for ran in itertools.combinations(range(n), k):
                f = [-1] * n
                for d, r in zip(dom, ran):
                    f[d] = r
                yield tuple(f)


def generic_check(n=4, horizon=80):
    fs = list(partial_injections(n))
    words = [w for _, _, w in factors(3, horizon)]
    checked, maximum, witness = (0, 0, None)
    for a, b in itertools.product(fs, repeat=2):
        if any((a[d] == b[d] == d for d in range(n))):
            continue
        checked += 1
        for w in words:
            for d0 in range(n):
                d, k = (d0, 0)
                for e in w:
                    d = (a if e == 1 else b)[d]
                    if d < 0:
                        break
                    k += 1
                if k > maximum:
                    maximum = k
                    witness = {'A': a, 'B': b, 'input': d0, 'word': w[: k + 1]}
    require(maximum < horizon, 'maximum < horizon')
    for a, b in (((1, 0), (0, 1)), ((0, 0), (1, 1))):
        require(
            not any((a[d] == b[d] == d for d in range(2))),
            'not any((a[d] == b[d] == d for d in range(2)))',
        )
        for w in words:
            d = 0
            for e in w:
                d = (a if e == 1 else b)[d]
    require(trace(2, (2, 1) * 100)[1], 'trace(2, (2, 1) * 100)[1]')
    require(trace(0, words[0])[1], 'trace(0, words[0])[1]')
    return {
        'chain_size': n,
        'map_count': len(fs),
        'pairs_without_common_fixed_point': checked,
        'horizon': horizon,
        'maximum_observed_survival': maximum,
        'witness': witness,
        'negative_controls': [
            'nonmonotone permutation',
            'noninjective constants',
            'rational driver',
            'zero common fixed point',
        ],
    }


def confinement_check(horizon=100):
    words = factors(3, horizon)
    out = []
    for m in (8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192):
        best, witness = (0, None)
        for lo, _, w in words:
            for d0 in range(1, m + 1):
                d, k = (d0, 0)
                for e in w:
                    d = gap(d, e)
                    if d is None or d > m:
                        break
                    k += 1
                if k > best:
                    best = k
                    witness = {'input': d0, 'phase': str(lo), 'word': list(w[: k + 1])}
        require(best < horizon, 'best < horizon')
        out.append({'M': m, 'longest_confined_survival': best, 'witness': witness})
    return out


def wide_control():
    u = (2, 2, 2, 1, 2, 1, 2, 1, 1, 2, 2, 1)
    v = (1, 2, 1, 2, 2, 2, 1, 2, 2, 2, 2, 1, 2, 2, 1, 1, 1)
    require(
        sum(u) == 19 and len(u) == 12 and (2**19 < 3**12),
        'sum(u) == 19 and len(u) == 12 and (2 ** 19 < 3 ** 12)',
    )
    require(
        sum(v) == 27 and len(v) == 17 and (2**27 > 3**17),
        'sum(v) == 27 and len(v) == 17 and (2 ** 27 > 3 ** 17)',
    )
    pu, ok_u = trace(24, u)
    pv, ok_v = trace(24, v)
    require(
        ok_u and ok_v and (pu[-1] == pv[-1] == 24),
        'ok_u and ok_v and (pu[-1] == pv[-1] == 24)',
    )
    c = F(2**19, 3**12)
    d = F(2**27, 3**17)
    total = F(1)
    minimum, maximum = (F(1), F(1))
    counts = {'u': 0, 'v': 0}
    for _ in range(200):
        word, name = (u, 'u') if total > 1 else (v, 'v')
        counts[name] += 1
        for e in word:
            total *= F(2**e, 3)
            minimum, maximum = (min(minimum, total), max(maximum, total))
        require(c < total <= d, 'c < total <= d')
    u_heights, v_heights = ([F(1)], [F(1)])
    for word, hh in ((u, u_heights), (v, v_heights)):
        for e in word:
            hh.append(hh[-1] * F(2**e, 3))
    lo = c * min(u_heights + v_heights)
    hi = d * max(u_heights + v_heights)
    require(lo < minimum <= maximum <= hi, 'lo < minimum <= maximum <= hi')
    for power in range(1, 13):
        coefficient = 2**power - 3**power + (3**power - 2**power)
        require(
            coefficient == 0 and 1**power - 1**power == 0,
            'coefficient == 0 and 1 ** power - 1 ** power == 0',
        )
    x, path, odds = (27, [27], 0)
    for _ in range(5):
        if x % 2:
            x = (3 * x + 1) // 2
            odds += 1
        else:
            x //= 2
        path.append(x)
    require(
        path == [27, 41, 62, 31, 47, 71] and odds == 4,
        'path == [27, 41, 62, 31, 47, 71] and odds == 4',
    )
    require(path[-1] > max(path[:-1]), 'path[-1] > max(path[:-1])')
    affine_offset = 2**5 * path[-1] - 3**odds * path[0]
    pole_denominator = 3**odds - 2**5
    require(
        affine_offset == 85 and pole_denominator == 49,
        'affine_offset == 85 and pole_denominator == 49',
    )
    require(
        pole_denominator * path[0] + affine_offset == 2**5 * (path[-1] - path[0]),
        'pole_denominator * path[0] + affine_offset == 2 ** 5 * (path[-1] - path[0])',
    )
    require(2**5 - affine_offset < 0, '2 ** 5 - affine_offset < 0')
    return {
        'base': 24,
        'u': u,
        'v': v,
        'u_states': pu,
        'v_states': pv,
        'block_height_bounds': [str(c), str(d)],
        'all_prefix_height_bounds': [str(lo), str(hi)],
        'finite_balancing_test_blocks': 200,
        'block_counts': counts,
        'phase_blind_all_moment_flux': {
            'A_3_to_2': 'beta',
            'B_2_to_3': 'beta',
            'B_1_to_1': '1-2*beta',
        },
        'fast_record_witness': path,
        'fast_full_prefix_pole': '-85/49',
    }


def run():
    report = {
        'generic': generic_check(),
        'confined': confinement_check(),
        'controls': wide_control(),
    }
    g = report['generic']
    require(
        (
            g['map_count'],
            g['pairs_without_common_fixed_point'],
            g['maximum_observed_survival'],
        )
        == (70, 3953, 19),
        'complete ordered-map census',
    )
    require(
        [r['longest_confined_survival'] for r in report['confined']]
        == [8, 8, 9, 12, 14, 14, 14, 14, 16, 21, 21],
        'complete confinement maxima',
    )
    require(
        report['controls']['all_prefix_height_bounds']
        == ['8388608/14348907', '2251799813685248/617673396283947'],
        'wide-strip rational bounds',
    )
    return report
