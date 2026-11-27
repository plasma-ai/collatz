"""First test of per-column fixed refinements on original pd banks.

Each column lowers its own canonical level to a prescribed initial residual
level. The original clock still aligns the shifts. This is a new charged
family, not a cost identification with raw forks or canonical columns.
"""

import math
from collections import defaultdict
from fractions import Fraction as Q

from flint import fmpz_mat

from .common import need
from .refined_transport import data, normalize, report
from .return_data import int_kernel
from .return_shadow import pd_indices
from .source_orbits import orbit, pd_times


def refined_column(D, L, t, h, s):
    j = t + s
    a = L['a'][j] - h
    need(a >= 0, 'available residual level')
    r = D['vals'][j] % D['p'] ** a
    u = D['vals'][j] // D['p'] ** a
    weight = Q(D['P'][j] + abs(D['E'][j] - 2**j * r), D['p'] ** a * 2**j)
    return a, r, u, weight


def full_pair(D, L, starts, hh, gamma, s):
    T = max(starts) + s
    counts = [L['O'][t + s] - L['O'][t] for t in starts]
    need(len(set(counts)) == 1, 'same clock profile has unit alignment')
    AA = BB = NN = 0
    cost = Q(0)
    for t, h, c in zip(starts, hh, gamma):
        a, r, u, w = refined_column(D, L, t, h, s)
        j = t + s
        divisor = D['p'] ** a
        need(D['P'][j] % divisor == 0, 'source division')
        need((D['E'][j] - 2**j * r) % divisor == 0, 'full constant division')
        AA += c * (D['P'][j] // divisor) * 2 ** (T - j)
        BB += c * ((D['E'][j] - 2**j * r) // divisor) * 2 ** (T - j)
        NN += c * u
        cost += abs(c) * w
    need(AA * D['vals'][0] + BB == 2**T * NN, 'one fixed-seed full image')
    return (AA, BB, NN), cost


def optimal_unit(D, L, starts, hh, m, profile, kernel, a0):
    """Exact image optimum at J=1; the displayed coefficient lift is not cheapest."""
    b = min(starts)
    T = max(starts) + m
    prime_power = D['O'][b] - a0 + profile[m]
    scale = D['p'] ** prime_power
    image_rows = []
    for gamma in kernel:
        pair, _ = full_pair(D, L, starts, hh, gamma, m)
        need(pair[0] % scale == 0, 'full original-prefix prime content')
        image_rows.append([pair[2], pair[0] // scale])
    H, U = fmpz_mat(image_rows).hnf(transform=True)
    rank = fmpz_mat(image_rows).rank()
    if rank < 2:
        return dict(image_rank=rank, unit_optimum=None)
    gJ, K0 = int(H[0, 0]), int(H[0, 1])
    gK = int(H[1, 1])
    need(gJ > 0 and int(H[1, 0]) == 0 and gK > 0, 'triangular full image lattice')
    out = dict(
        image_rank=rank,
        target_multiplier=str(gJ),
        source_offset=str(K0),
        source_step=str(gK),
    )
    if gJ != 1:
        return out
    lifts = []
    for i in (0, 1):
        lifts.append(
            [
                sum(int(U[i, j]) * kernel[j][k] for j in range(len(kernel)))
                for k in range(len(starts))
            ]
        )
    z0 = D['vals'][0]
    target = Q(2**T, z0 * scale)
    nn = math.floor((target - K0) / gK)
    choices = []
    for n in (nn - 1, nn, nn + 1, nn + 2):
        K = K0 + n * gK
        if not K:
            continue
        gamma = [v + n * w for v, w in zip(*lifts)]
        pair, cost = full_pair(D, L, starts, hh, gamma, m)
        need(pair[0] == scale * K and pair[2] == 1, 'whole-lattice unit image lift')
        score = abs(pair[0]) + abs(pair[1])
        choices.append((score, n, gamma, pair, cost))
    score, n, gamma, pair, cost = min(choices, key=lambda c: c[0])
    rec = report(*pair, z0, T)
    need(
        Q(2 ** rec['precision'], int(rec['height'])) == Q(2**T, score),
        'unit-value full-content ratio',
    )
    need(Q(2**T, score) <= Q(2**T, scale), 'unit source divisibility height bound')
    rec.update(
        gamma=gamma,
        l1=str(sum(abs(c) for c in gamma)),
        source_nonzero=True,
        log2_charged_cost=math.log2(cost.numerator) - math.log2(cost.denominator),
    )
    out['optimum'] = rec
    return out


def case(tag, seed, m, a0):
    if tag == 'collatz':
        xs = orbit(seed)
        D = data(tag, seed, len(xs) - 1)
        pd = pd_times(xs)
        end = 399 if seed == 1980976057694848447 else len(xs) - 7
    else:
        D = data(tag, seed, 700)
        pd = set(pd_indices(D['vals']))
        end = 600
    L = normalize(D)
    groups = defaultdict(list)
    for t in sorted(pd):
        if t + m >= end or L['a'][t] < a0:
            continue
        h = L['a'][t] - a0
        if min(L['a'][t : t + m + 1]) < h:
            continue
        profile = tuple(L['O'][t + s] - L['O'][t] for s in range(m + 1))
        groups[profile].append(t)
    profile, eligible = max(groups.items(), key=lambda kv: len(kv[1]))
    ncols = min(2 * m + 4, len(eligible))
    out = dict(
        map=tag,
        seed=str(seed),
        m=m,
        a0=a0,
        eligible=len(eligible),
        pd_scope='global' if tag == 'collatz' else 'finite_suffix',
    )
    if ncols < m + 3:
        out['failure'] = 'insufficient same-profile bank'
        return out
    starts = eligible[-ncols:]
    hh = [L['a'][t] - a0 for t in starts]
    rows = [
        [refined_column(D, L, t, h, s)[2] for t, h in zip(starts, hh)]
        for s in range(m + 1)
    ]
    innovations = []
    for s in range(m):
        e = profile[s + 1] - profile[s]
        for j in range(ncols):
            digit = 2 * rows[s + 1][j] - D['p'] ** e * rows[s][j]
            need(-2 <= digit <= D['p'], 'bounded refined innovations')
            innovations.append(digit)
    K = int_kernel([[1] * ncols] + rows[:m], ncols)
    reduced = fmpz_mat(K).lll()
    vectors = [
        [int(reduced[i, j]) for j in range(ncols)] for i in range(reduced.nrows())
    ]
    images = []
    for gamma in vectors:
        need(sum(gamma) == 0, 'sum-zero coefficient vector')
        for row in rows[:m]:
            need(sum(c * u for c, u in zip(gamma, row)) == 0, 'all requested zero rows')
        pair, cost = full_pair(D, L, starts, hh, gamma, m)
        if not pair[2]:
            continue
        base, _ = full_pair(D, L, starts, hh, gamma, 0)
        need(
            base[2] == 0 and pair[0] == D['p'] ** profile[m] * base[0],
            'exact zero start and surviving scaled source',
        )
        rec = report(*pair, D['vals'][0], max(starts) + m)
        rec.update(
            gamma=gamma,
            l1=sum(abs(c) for c in gamma),
            first_value=str(pair[2]),
            source_nonzero=bool(pair[0]),
            log2_charged_cost=math.log2(cost.numerator) - math.log2(cost.denominator),
        )
        if pair[0]:
            active = [t for t, c in zip(starts, gamma) if c]
            b, n = min(active), max(active)
            span = n - b
            alpha = Q(D['P'][b], 2**b)
            endpoint_c = Q(D['E'][n], D['P'][n])
            xi = D['vals'][0] + endpoint_c
            terms = []
            source = Q(0)
            error = Q(0)
            for t, h, c in zip(starts, hh, gamma):
                if not c:
                    continue
                at = Q(D['P'][t], 2**t)
                f = at * (endpoint_c - Q(D['E'][t], D['P'][t]))
                _, r, _, _ = refined_column(D, L, t, h, 0)
                terms.append(f + r)
                source += c * at / D['p'] ** a0
                error += c * (f + r) / D['p'] ** a0
            need(xi * source == error, 'finite-endpoint source/error identity')
            source_numerator = source * D['p'] ** a0 * 2**span / alpha
            need(
                source_numerator.denominator == 1 and source_numerator != 0,
                'nonzero local integer source numerator',
            )
            need(max(terms) > 0, 'nonzero source has nonzero rounding/deposit budget')
            sharp = xi * alpha / (2**span * max(terms))
            coarse = Q(D['vals'][b], 2**span * (2**span + D['p'] ** a0 - 2))
            need(
                rec['l1'] >= sharp >= coarse,
                'exact and uniform local source cost bounds',
            )
            rec.update(
                active_span=span,
                source_cost_bound=str(sharp),
                source_cost_log2=math.log2(sharp.numerator)
                - math.log2(sharp.denominator),
                uniform_source_cost_bound=str(coarse),
            )
        images.append(rec)
    images.sort(key=lambda r: r['surplus'], reverse=True)
    nonscalar = [r for r in images if r['source_nonzero']]
    out.update(
        starts=starts,
        refinements=hh,
        profile=list(profile),
        kernel_rank=len(K),
        innovation_range=[min(innovations), max(innovations)],
        firing_basis_vectors=len(images),
        scalar_firings=len(images) - len(nonscalar),
        best=images[0] if images else None,
        best_nonscalar=nonscalar[0] if nonscalar else None,
    )
    out['unit_image_lattice'] = optimal_unit(D, L, starts, hh, m, profile, K, a0)
    return out


def period_row():
    # Same fractional jump, different periods: the missing column is n_s K.
    n = [4, 6, 3]
    eps = Q(1, 100)
    left = Q(1, 3) - eps
    right = Q(1, 3) + eps
    # The jump at 1/3 affects rows 1 and 2; subtract the row-1 jump at 1/6.
    vv = [right, left, Q(1, 6) + eps, Q(1, 6) - eps]
    gamma = [1, -1, -1, 1]
    for kk in ([0, 0, 0, 0], [1, 0, 0, 0]):
        K = sum(c * k for c, k in zip(gamma, kk))
        N = [
            sum(c * math.floor(ns * (k + v)) for c, k, v in zip(gamma, kk, vv))
            for ns in n
        ]
        need(
            N == [ns * K + int(s == 2) for s, ns in enumerate(n)],
            'exact period-row charge',
        )
    return dict(
        frequencies=n,
        fractions=[str(v) for v in vv],
        gamma=gamma,
        equal_period_target=[0, 0, 1],
        changed_period_target=[4, 6, 4],
    )


def run():
    rows = [
        case(tag, seed, m, a)
        for tag, seed in [('collatz', 1980976057694848447), ('V', 1), ('quinary', 7)]
        for m in (2, 4, 8)
        for a in (2, 4)
    ]
    result = dict(period_row=period_row(), cases=rows)
    return result
