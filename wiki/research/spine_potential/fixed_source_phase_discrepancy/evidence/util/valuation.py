"""Exact original-cut valuation identities, integer burst families and the absolute-norm witness."""

from .checks import need
from fractions import Fraction as F
import json
from math import factorial


def v2(n):
    need(n > 0, 'n > 0')
    return (n & -n).bit_length() - 1


def trajectory(m, H, a=3, c=1):
    xs = [m]
    ps = [1]
    os = [0]
    for u in range(H):
        x = xs[-1]
        odd = x & 1
        xs.append((a * x + c) // 2 if odd else x // 2)
        ps.append(ps[-1] * (a if odd else 1))
        os.append(os[-1] + odd)
    return (xs, ps, os)


def check_identity(m, H, q=0, a=3, c=1):
    xs, ps, os = trajectory(m, H, a, c)
    K = next((u for u in range(1, H + 1) if ps[u] < 2**u), H)
    need(q < K, 'q < K')
    ks = [v2((a - 2) * x + c) for x in xs]
    z = F(31, 32)
    n = K - q
    left_a = (1 - z) * sum((z ** (u - q) * os[u] for u in range(q, K)), F(0))
    left_b = -(1 - z) * sum((z ** (u - q) * u for u in range(q, K)), F(0))
    centered = [ks[u + 1] - 1 if xs[u] % 2 == 0 else 0 for u in range(K)]
    right_a = (
        F(os[q])
        + F(ks[q], 2)
        + F(1, 2) * z * sum((z ** (u - q) * centered[u] for u in range(q, K)), F(0))
        + F(1, 2) * z * (1 - z**n) / (1 - z)
        - z**n * (F(os[K]) + F(ks[K], 2))
        - F(1, 2) * (1 - z) * sum((z ** (u - q) * ks[u] for u in range(q, K)), F(0))
    )
    right_b = -q - z * (1 - z**n) / (1 - z) + z**n * K
    need(
        (left_a, left_b) == (right_a, right_b), '(left_a, left_b) == (right_a, right_b)'
    )
    for u in range(K):
        need(
            2 * (xs[u] & 1) - 1 == ks[u] - ks[u + 1] + centered[u],
            '2 * (xs[u] & 1) - 1 == ks[u] - ks[u + 1] + centered[u]',
        )
        if (a, c) == (3, 1):
            phase = sum(
                (xs[u] + 2) % 2 ** (j + 1) == 0
                for j in range(1, (xs[u] + 2).bit_length())
            )
            phase -= int(xs[u] % 2 == 0)
            need(centered[u] == phase, ('exact dyadic burst masks', m, u))
            if xs[u] % 2 == 0:
                y = xs[u] // 2
                need(
                    centered[u] == y.bit_count() - (y + 1).bit_count(),
                    ('adjacent digital burst identity', m, u),
                )
    weighted = sum(((K - 1 - u) * centered[u] for u in range(K - 1)))
    need(
        2 * sum(os[:K]) == K * ks[0] + K * (K - 1) // 2 + weighted - sum(ks[:K]),
        '2 * sum(os[:K]) == K * ks[0] + K * (K - 1) // 2 + weighted - sum(ks[:K])',
    )
    return dict(m=m, H=H, q=q, K=K, a=a, c=c)


def burst_family(j, window, multiplier, u=2):
    L = multiplier * 2 * 3 ** (u + j - 1) - 1
    need(L > window, 'L > window')
    numerator = 2 ** (j + u) * (2 ** (L + 1) - 1)
    need(numerator % 3 ** (j + u) == 0, 'numerator % 3 ** (j + u) == 0')
    m = numerator // 3 ** (j + u) - 1
    xs, ps, _ = trajectory(m, window + u + 1)
    need(
        all((ps[v] >= 2**v for v in range(window + u + 2))),
        'all((ps[v] >= 2 ** v for v in range(window + u + 2)))',
    )
    ks = [v2(x + 1) for x in xs]
    delta = [ks[i + u + 1] - ks[i + u] for i in range(window + 1)]
    need(
        delta == [L if i == j else -1 for i in range(window + 1)],
        'delta == [L if i == j else -1 for i in range(window + 1)]',
    )
    return dict(
        j=j,
        window=window,
        multiplier=multiplier,
        u=u,
        L=L,
        source_bits=m.bit_length(),
        delta=delta,
    )


def collision_formula_controls():
    rows = []
    for m, H in [(3, 5), (1, 2), (15, 11)]:
        xs, ps, os = trajectory(m, H)
        k = v2(m + 1)
        ell = v2(xs[-1] + 1)
        if (m + 1) // 2**k != (xs[-1] + 1) // 2**ell:
            continue
        p, q = (ps[-1], 2**H)
        B = q * xs[-1] - p * m
        E = B + q - p
        core = F(E, q * 2**ell - p * 2**k)
        need(core == (m + 1) // 2**k, 'core == (m + 1) // 2 ** k')
        rows.append(dict(m=m, H=H, end=xs[-1], k=k, ell=ell, core=int(core)))
    need(len(rows) >= 2, 'len(rows) >= 2')
    return rows


def absolute_norm_failure():
    m, H = (63728127, 327)
    xs, ps, os = trajectory(m, H)
    _, stopping_coefficients, _ = trajectory(m, 376)
    need(
        next(u for u in range(1, 377) if stopping_coefficients[u] < 2**u) == 376,
        'absolute-burst witness coefficient stopping time',
    )
    need(
        all((ps[u] >= 2**u for u in range(H + 1))),
        'all((ps[u] >= 2 ** u for u in range(H + 1)))',
    )
    ks = [v2(x + 1) for x in xs]
    rs = [0 if xs[u] & 1 else ks[u + 1] - 1 for u in range(H)]
    tri = H * (H - 1) // 2
    double_even = sum((H - 1 - u for u in range(H - 1) if xs[u] % 4 == 0))
    eabs = (
        H * ks[0]
        + tri
        + sum(((H - 1 - u) * abs(rs[u]) for u in range(H - 1)))
        - sum(ks[:H])
    )
    esigned = 2 * sum(os[:H])
    need(
        (eabs, esigned, tri, double_even) == (80826, 70574, 53301, 5126),
        'absolute-burst exact exponents and mod-four payment',
    )
    need(eabs == esigned + 2 * double_even, 'eabs == esigned + 2 * double_even')
    rhs = 2 ** (2 * tri) * (m + 1) ** (2 * H) * factorial(H) ** 2
    need(3**eabs > rhs, '3 ** eabs > rhs')
    need(3**esigned <= rhs, '3 ** esigned <= rhs')
    need(
        3 ** (esigned // 2) <= 2**tri * (m + 1) ** H,
        '3 ** (esigned // 2) <= 2 ** tri * (m + 1) ** H',
    )
    return dict(
        m=m,
        H=H,
        eabs=eabs,
        esigned=esigned,
        tri=tri,
        double_even_weight=double_even,
        source_coefficient_alive=True,
    )


def run():
    cases = []
    for H, qs in [(22, [10, 8]), (55, [11, 8]), (65, [11, 8])]:
        for m, q in zip([27, 31], qs):
            cases.append(check_identity(m, H, q))
    for m in [3, 7, 703, 10087, 63728127, 319804831, 1008932249296231]:
        cases.append(check_identity(m, 1000))
    for H in [20, 40, 80, 160]:
        cases.append(check_identity(2**H - 1, H))
    cases.append(check_identity(5, 318, a=3, c=-1))
    cases.append(check_identity(7, 40, a=5, c=1))
    bursts = [burst_family(j, 6, mul) for j in range(7) for mul in [2, 3]]
    bursts += [burst_family(j, 3, mul, u=3) for j in range(4) for mul in [2, 3]]
    controls = collision_formula_controls()
    witness = absolute_norm_failure()
    need(len(cases) == 19 and len(bursts) == 22, 'valuation test domain coverage')
    print(
        json.dumps(
            dict(
                cut_cases=len(cases),
                integer_burst_cases=len(bursts),
                collision_controls=controls,
                absolute_norm_failure=witness,
            ),
            sort_keys=True,
        )
    )
