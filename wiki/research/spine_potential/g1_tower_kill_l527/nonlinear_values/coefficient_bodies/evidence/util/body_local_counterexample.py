"""Test exact one-equation monotonicity on small full quotient bodies."""

from .body_bounds import c, b, Q, OUT, area, lg, save
from .gauge_polygon import body, root_barrier, hull
import math


def one(f, L, M, alpha):
    K = b.full_kernel(f, L, M)
    basis, _ = b.evaluate_kernel(K, f, L, M)
    if len(basis) != 2 or not 2 <= K.nrows() <= 4:
        return None
    H, fs, norm, rays = body(f, L, M)
    sat = c.odd_saturation(basis)
    g = math.gcd(*(x for row in sat for x in row))
    sat = [[x // g for x in row] for row in sat]
    h = c.v2(sat[1][1])
    res = -sat[0][1] % (1 << h)
    vals = [(a * alpha + bb) % (1 << 1200) for a, bb in sat]
    if not all(vals):
        raise AssertionError('Exact obligation failed: all(vals)')
    order = min(map(c.v2, vals))
    F = Q(c.evaluate({i: v for i, v in f.items() if i <= L}, L), 3**L)
    A = area(H)
    R, z = root_barrier(res, h, norm)
    return {
        'L': L,
        'M': M,
        'rank': K.nrows(),
        'lattice_order': h,
        'common_order': order,
        'F': str(F),
        'area': str(A),
        'exact_S_squared': str(Q(1 << 2 * order, 4 * (1 << h)) * A / (1 + F) ** 4),
        'root_pass': R**2 > Q(4 * (1 << h)) / A,
        'root_norm': str(R),
        'root_witness': z,
        'body': H,
        'facets': fs,
        'canonical': order == h and res == alpha % (1 << h),
    }


def run():
    ans = []
    for family in ['shallow', 'tm']:
        f = c.word(1201, family)
        alpha = c.alpha_mod(f, 1200)
        for L in [4, 5, 6, 7, 8]:
            previous = None
            retained = 0
            for M in [3 * L - 3, 3 * L - 2, 3 * L - 1]:
                row = one(f, L, M, alpha)
                if row is None:
                    ans.append({'family': family, 'L': L, 'M': M, 'degenerate': True})
                    previous = None
                    continue
                row['family'] = family
                retained = max(retained, row['common_order'])
                if row['canonical']:
                    row['retained_S_squared'] = str(
                        Q(row['exact_S_squared'])
                        * (1 << retained - row['common_order'])
                    )
                if previous is not None:
                    ratio = Q(row['exact_S_squared']) / Q(previous['exact_S_squared'])
                    row['raw_S_change_bits'] = lg(ratio) / 2
                    if 'retained_S_squared' in row and 'retained_S_squared' in previous:
                        rat = Q(row['retained_S_squared']) / Q(
                            previous['retained_S_squared']
                        )
                        row['retained_S_ratio_squared'] = str(rat)
                        row['retained_S_change_bits'] = lg(rat) / 2
                    print(
                        {
                            k: row[k]
                            for k in [
                                'family',
                                'L',
                                'M',
                                'common_order',
                                'lattice_order',
                                'raw_S_change_bits',
                            ]
                        }
                        | {k: row[k] for k in ['retained_S_change_bits'] if k in row},
                        flush=True,
                    )
                ans.append(row)
                previous = row
    save('body_local_counterexample.json', ans)
    small = next(
        (r for r in ans if r['family'] == 'shallow' and r['L'] == 4 and (r['M'] == 10))
    )
    if (
        not Q(small['retained_S_ratio_squared'])
        == Q(53623937537800, 85119464193293)
        < 1
    ):
        raise AssertionError(
            "Exact obligation failed: Q(small['retained_S_ratio_squared']) == Q(53623937537800, 85119464193293) < 1"
        )
    for M in [9, 10]:
        directions = [(0, 1), (1, 0), (1, 8)] + ([(3, -128)] if M == 10 else [])
        points = []
        for u, v in directions:
            cost = 381 * abs(u) + 32 * abs(v - 8 * u) + 108 * abs(v)
            if M == 10:
                cost += 9 * abs(128 * u + 3 * v)
            z = (Q(-91 * u + 32 * v, cost), Q(16 * u, cost))
            points.extend([z, tuple((-x for x in z))])
        simple = hull(points)
        exact = next(
            (
                r
                for r in ans
                if r['family'] == 'shallow' and r['L'] == 4 and (r['M'] == M)
            )
        )
        if not (simple == exact['body'] and area(simple) == Q(exact['area'])):
            raise AssertionError(
                "Exact obligation failed: simple == exact['body'] and area(simple) == Q(exact['area'])"
            )
    bits = b.density_blocks(2)[0][:14]
    finite, _ = c.series_from_parities(bits)
    seed = (c.alpha_mod(finite, 14) - 1) % (1 << 14)
    if not (seed == 15663 and finite == {4: 1, 5: 2, 6: 4}):
        raise AssertionError(
            'Exact obligation failed: seed == 15663 and finite == {4: 1, 5: 2, 6: 4}'
        )
    x = seed
    observed = []
    for bit in bits:
        observed.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    if not observed == bits:
        raise AssertionError('Exact obligation failed: observed == bits')
    save(
        'body_local_witness.json',
        {
            'seed': seed,
            'parity_prefix': bits,
            'f': finite,
            'squared_scalar_ratio': small['retained_S_ratio_squared'],
        },
    )


def probe():
    run()
