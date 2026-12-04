"""Exact rational obligations for the original-source birth boundary.

No numerical optimizer, private inputs, or cached successes are used.
The mathematical reduction has author standing only.
"""

from fractions import Fraction as Q
from collections import defaultdict
from .checks import require
from .coupled_test import source_terms
from .full_slack import extra_terms
from util.refund_loan_ledger import marked_free


def expansion(gate):
    N, M = (gate.N, 64 * gate.N)
    p, e, U = (gate.p, gate.e, gate.U)
    variables, rows, incoming, active, aggregate, edges, parents, counts = gate.g
    active = set(active)
    raw, extra = (defaultdict(Q), defaultdict(Q))
    tail_raw = Q(0)
    tail_extra = Q(0)
    for y in range(1, N + 1):
        if edges[y] and edges[y][0] > N:
            raw[y] += Q(1, y * y)
    for y, z, prior in variables:
        if prior is None:
            h2 = incoming[z][y][0]
            raw[y] += Q(2 * z - 1, 2 * z) ** 6 * h2 * p[z]

    def birth_tail(base, factor, price):
        nonlocal tail_raw, tail_extra
        k = 7
        require(
            64 * (base if factor == 1 else (3 * base + 1) // 2) < (1 << k) * base,
            'Exact check: 64 * (base if factor == 1 else (3 * base + 1) // 2) < (1 << k) * base',
        )
        while (1 << k) * base <= M:
            y = (1 << k) * base
            a = factor * Q(1, 4**k) * price
            raw[y] -= a
            extra[y] += a
            k += 1
        remaining = factor * Q(4, 3) * Q(1, 4**k) * price
        tail_raw -= remaining
        tail_extra += remaining

    for z in sorted(active):
        a = Q(2 * z - 1, 2 * z) ** 6
        raw[z] -= p[z]
        free, k = marked_free(z, 64 * z)
        require(k == 7, 'Exact check: k == 7')
        for y, h2 in free.items():
            raw[y] -= h2 * p[z]
        _, donors, _ = source_terms(z, 64 * z)
        for y, zz, o, m, b, peak, rec, h2 in donors:
            if not any((r in active for r in rec)):
                raw[y] -= h2 * p[z]
        birth_tail(z, Q(1), p[z])
        x = (2 * z - 1) // 3
        terms, tail = extra_terms(x, z, 64 * z)
        require(
            tail == Q(9, 4) * Q(4, 3) * Q(1, 4**7),
            'Exact check: tail == Q(9, 4) * Q(4, 3) * Q(1, 4 ** 7)',
        )
        for y, rec, h2 in terms:
            if not any((r in active for r in rec)):
                raw[y] -= (1 - a) * h2 * p[z]
        birth_tail(x, Q(9, 4) * (1 - a), p[z])
    c0 = sum(
        (Q(1, y * y) for y in range(1, N + 1) if edges[y] and edges[y][0] > N), Q(0)
    )
    K = c0 + sum((p[z] * gate.equation[z][1] for z in active), Q(0))
    require(
        sum(raw.values(), Q(0)) + tail_raw == K,
        'Exact check: sum(raw.values(), Q(0)) + tail_raw == K',
    )
    require(tail_extra == -tail_raw, 'Exact check: tail_extra == -tail_raw')
    expected_extra = Q(1, 12288) * sum(
        (p[z] * (1 + Q(9, 4) * (1 - Q(2 * z - 1, 2 * z) ** 6)) for z in active), Q(0)
    )
    require(
        sum(extra.values(), Q(0)) + tail_extra == expected_extra,
        'Exact check: sum(extra.values(), Q(0)) + tail_extra == expected_extra',
    )
    birth = {}
    reduced = {}
    for y in set(raw) | set(extra) | set(range(1, N + 1)):
        B = raw[y] + (Q(1, y * y) if y > N else Q(0))
        d = B + extra[y]
        require(0 <= d <= Q(1, y * y), (y, d))
        if y in active:
            require(d == e[y] - p[y], 'Exact check: d == e[y] - p[y]')
        birth[y], reduced[y] = (B, d)
    ray = defaultdict(Q)
    for z in active:
        odd = z
        while not odd % 2:
            odd //= 2
        ray[odd] += z * z * p[z]
        x = (2 * z - 1) // 3
        ray[x] += Q(9, 4) * x * x * (1 - Q(2 * z - 1, 2 * z) ** 6) * p[z]
    tail_checks = []
    for cutoff in [16, 64, 128, 512, 2048, 32768]:
        correction = Q(0)
        for z in active:
            for base, factor in [
                (z, Q(1)),
                ((2 * z - 1) // 3, Q(9, 4) * (1 - Q(2 * z - 1, 2 * z) ** 6)),
            ]:
                k = 7
                while (1 << k) * base <= cutoff:
                    k += 1
                correction += p[z] * factor * Q(4, 3) * Q(1, 4**k)
        require(
            correction <= Q(5, 64 * cutoff),
            'Exact check: correction <= Q(5, 64 * cutoff)',
        )
        tail_checks.append(
            {
                'R': cutoff,
                'exact_Delta_tail': str(correction),
                'uniform_upper': str(Q(5, 64 * cutoff)),
            }
        )
    require(
        all((b >= 0 for b in birth.values())),
        'Exact check: all((b >= 0 for b in birth.values()))',
    )
    require(max(ray.values()) <= 1, 'Exact check: max(ray.values()) <= 1')

    def shortcut(n):
        return (3 * n + 1) // 2 if n & 1 else n // 2

    k, aa = (14, 2)
    v = 3**aa * 2**k - 1
    r = 256 * v
    boundary = r
    chain = [3 ** (aa + j) * 2 ** (k - j) - 1 for j in range(k + 1)]
    require(
        chain[0] == v and chain[-2] <= r < chain[-1],
        'Exact check: chain[0] == v and chain[-2] <= r < chain[-1]',
    )
    require(
        all((shortcut(x) == y for x, y in zip(chain, chain[1:]))),
        'Exact check: all((shortcut(x) == y for x, y in zip(chain, chain[1:])))',
    )
    chosen = chain[:-1]
    prices = {chosen[-1]: Q(1, chosen[-1] ** 2)}
    for j in range(len(chosen) - 2, -1, -1):
        z = chosen[j + 1]
        prices[chosen[j]] = Q(9, 4) * Q(2 * z - 1, 2 * z) ** 6 * prices[z]
    x, h2, peak, seen = (r, Q(1), r, set())
    raw_debits = Q(0)
    affine_m = affine_o = affine_b = 0
    path_before_exit = [r]
    while x <= r:
        require(x not in seen, 'Exact check: x not in seen')
        seen.add(x)
        odd = x & 1
        if odd:
            affine_b = 3 * affine_b + (1 << affine_m)
            affine_o += 1
        affine_m += 1
        h2 *= Q(9 if odd else 1, 4)
        x = shortcut(x)
        peak = max(peak, x)
        require(
            (1 << affine_m) * x == 3**affine_o * r + affine_b,
            'Exact check: (1 << affine_m) * x == 3 ** affine_o * r + affine_b',
        )
        path_before_exit.append(x)
        if x in prices and peak <= 64 * x:
            delta = 1 - Q(2 * x - 1, 2 * x) ** 6 if odd else Q(1)
            raw_debits += delta * h2 * prices[x]
    require(x == chain[-1], 'Exact check: x == chain[-1]')
    prices[r] = Q(1, r * r) - raw_debits
    require(
        Q(99, 100) < v * v * prices[v] <= 1,
        'Exact check: Q(99, 100) < v * v * prices[v] <= 1',
    )
    require(
        Q(99, 100) < r * r * prices[r] <= 1,
        'Exact check: Q(99, 100) < r * r * prices[r] <= 1',
    )
    orbit, x = ([], v)
    known = {1, 2}
    while x not in known:
        require(x not in set(orbit), 'Exact check: x not in set(orbit)')
        orbit.append(x)
        x = shortcut(x)
        require(len(orbit) < 100000, 'Exact check: len(orbit) < 100000')
    require(set(chosen).issubset(orbit), 'Exact check: set(chosen).issubset(orbit)')
    require(r not in orbit, 'Exact check: r not in orbit')
    source = (1 << 15) * v
    require(source > 64 * boundary, 'Exact check: source > 64 * boundary')
    z = chain[1]
    tail_budget = (
        r * r * prices[r]
        + v * v * prices[v]
        + Q(9, 4) * v * v * (1 - Q(2 * z - 1, 2 * z) ** 6) * prices[z]
    )
    signed_birth = (1 - tail_budget) / source**2
    require(
        signed_birth < -Q(98, 100 * source**2),
        'Exact check: signed_birth < -Q(98, 100 * source ** 2)',
    )
    out = {
        'N': N,
        'expanded_source_cutoff': M,
        'constant_identity_exact': True,
        'source_births_checked': len(birth),
        'original_birth_negative_in_existing_optimum': [
            y for y, b in birth.items() if b < 0
        ],
        'max_full_dyadic_ray_charge': str(max(ray.values())),
        'complete_exact_tail_correction': str(expected_extra),
        'sparse_selector_counterexample': {
            'v': v,
            'r': r,
            'boundary': boundary,
            'source': source,
            'selected_odd_chain': chosen,
            'path_r_to_first_exit': path_before_exit,
            'selected_prices': {str(x): str(px) for x, px in prices.items()},
            'normalized_v_price': str(v * v * prices[v]),
            'normalized_r_price': str(r * r * prices[r]),
            'source_tail_charge_multiple': str(tail_budget),
            'source_signed_birth_coefficient': str(signed_birth),
            'finite_selected_orbit_steps_to_cycle': len(orbit),
            'fixed_mu_complementarity_claimed': False,
        },
        'uniform_absolute_birth_tail_bound': 'sum_{y>R}|B_y| <= 69/(64 R)',
        'exact_tail_checks': tail_checks,
        'all_original_birth_coefficients_nonnegative_at_512': True,
    }
    require(len(birth) == 16271, 'complete finite original birth expansion')
    require(
        birth[31] == birth[82] == 0 and birth[27] > 0 and (birth[1053] > 0),
        'distinct original-source boundary coefficients',
    )
    require(len(orbit) == 83, 'selected odd block reaches the ordinary cycle')
    out['finite_source_decomposition'] = {
        str(y): {'B': str(birth[y]), 'd': str(reduced[y]), 'Delta': str(extra[y])}
        for y in (27, 31, 82, 1053)
    }
    return out
