"""Exact checks of retained full coefficient witnesses, including modular nonvanishing."""

from __future__ import annotations

import json
import math
from fractions import Fraction as Q

from .actual_square_norm import check, full_norm, lifted
from .critical_word import critical_word
from .nonaffine_norms import OUT, c, evalq, flint, lg, primitive_stat


def main():
    rows = json.loads((OUT / 'actual_numerator_norm.json').read_text())
    bits = []
    for s in range(1, 45):
        ceil = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits += [1] * (4 * s) + [0] * (1 + 6 * s - 2 * ceil)
    fs = {
        'tm': c.word(2048, 'tm'),
        'shallow': c.word(2048, 'shallow'),
        'critical': critical_word(4096)[0],
        'allzero_hole': c.series_from_parities(bits)[0],
    }
    checked = 0
    modular = []
    for row in rows:
        L, M, D, p, e = [row[key] for key in ['L', 'M', 'D', 'p', 'e']]
        if row['name'] == 'integer_control':
            seed = (row['bank'] - e) // (p - 2)
            parity = []
            for _ in range(4200):
                parity.append(seed % 2)
                seed = (p * seed + e) // 2 if seed % 2 else seed // 2
            f = c.series_from_parities(parity)[0]
        else:
            f = fs[row['name']]
        fp = flint.fmpz_poly([f.get(n, 0) for n in range(M + 1)])
        powers = [flint.fmpz_poly([1])]
        for _ in range(D):
            powers.append(powers[-1].mul_low(fp, M + 1))
        mod = 2**2048
        alpha = (
            -e
            * sum(
                v * pow(2 * pow(p, -1, mod), n, mod) for n, v in f.items() if n < 2048
            )
            % mod
        )
        for index, s in enumerate(row['certificates']):
            coeffs = lifted(s, L, D, e)
            residual = sum(
                (
                    (A * (-e) ** k).mul_low(powers[k], M + 1)
                    for k, A in enumerate(coeffs)
                ),
                flint.fmpz_poly(),
            )
            check(not residual, 'original full contact equations')
            R = flint.fmpz_poly([evalq(A, L, p) for A in coeffs])
            check(list(map(int, R.coeffs())) == s['polynomial'], 'evaluated polynomial')
            W = full_norm(coeffs, L, p)
            check(Q(s['W']) == W, 'actual coefficient norm')
            check(sum(abs(int(a)) for a in R) <= W, 'evaluation contraction')
            check(W <= Q(s['old_F_norm']), 'comparison with old norm')
            renewed = primitive_stat(R, Q(W), alpha, 2048)
            for key in [
                'primitive',
                'content',
                'order',
                'order_is_lower_bound',
                'gain',
                'positive_integer_roots',
            ]:
                check(renewed[key] == s[key], 'literal primitive certificate ' + key)
            if row['bank'] is not None:
                N = row['bank']
                check(alpha == N % mod, 'same signed integer bank')
                check(abs(int(R(N))) <= N**D * W, 'signed finite ceiling')
                if int(R(N)):
                    check(Q(s['gain']) <= N**D, 'signed primitive gain ceiling')
            if row['name'] == 'critical':
                values = [
                    sum(a * pow(z, k, 3) for k, a in enumerate(s['primitive'])) % 3
                    for z in range(3)
                ]
                if all(values):
                    check(
                        s['positive_integer_roots'] == [],
                        'modular root exclusion agrees',
                    )
                    modular.append(
                        {
                            'L': L,
                            'M': M,
                            'D': D,
                            'index': index,
                            'polynomial_mod3': [a % 3 for a in s['primitive']],
                            'values_mod3': values,
                            'gain': s['gain'],
                            'gain_bits_per_degree': lg(Q(s['gain'])) / D,
                        }
                    )
            checked += 1
    hard = next(row for row in rows if row['name'] == 'allzero_hole' and row['D'] == 3)
    critical = next(row for row in rows if row['name'] == 'critical' and row['L'] == 20)
    check(2**141 < Q(hard['best']['gain']) < 2**142, 'hard cubic exact interval')
    check(2**35 < Q(critical['best']['gain']) < 2**36, 'critical cubic exact interval')
    check(Q(critical['best']['gain']) > 128**3, 'cubic exceeds every single truncation')
    modular_best = max(modular, key=lambda row: Q(row['gain']) ** (6 // row['D']))
    check(modular_best['D'] == 3 and modular_best['L'] == 20, 'selected modular case')
    check(2**34 < Q(modular_best['gain']) < 2**35, 'modular cubic exact interval')

    transport = json.loads((OUT / 'cubic_transport.json').read_text())
    L, D = transport['L'], transport['D']
    first = transport['initial']['best']
    current = [Q(x) for x in first['lift']]
    f = fs['critical']
    fp = flint.fmpz_poly([f.get(n, 0) for n in range(transport['M1'] + 1)])
    powers = [flint.fmpz_poly([1])]
    for _ in range(D):
        powers.append(powers[-1].mul_low(fp, transport['M1'] + 1))

    def unscaled(v, n):
        return sum(
            v[(k - 1) * (L + 1) + i] * int(powers[k][n - i])
            for k in range(1, D + 1)
            for i in range(min(L, n) + 1)
        )

    def evaluated(v):
        B = [unscaled(v, n) for n in range(L + 1)]
        weights = [2**i * 3 ** (L - i) for i in range(L + 1)]
        value = [-sum(B[i] * weights[i] for i in range(L + 1))]
        value += [
            (-1) ** k * sum(v[(k - 1) * (L + 1) + i] * weights[i] for i in range(L + 1))
            for k in range(1, D + 1)
        ]
        W = sum(
            abs(v[(k - 1) * (L + 1) + i]) * weights[i]
            for k in range(1, D + 1)
            for i in range(L + 1)
        )
        W += sum(abs(B[i]) * weights[i] for i in range(L + 1))
        return value, W

    for row in transport['rows']:
        M = row['M']
        h = [Q(x) for x in row['repair']]
        check(
            all(unscaled(h, n) == 0 for n in range(L + 1, M)),
            'repair preserves old residuals',
        )
        check(evaluated(h)[0] == [Q(0)] * (D + 1), 'repair has zero evaluated image')
        residual = unscaled(current, M)
        check(residual == Q(row['residual']), 'actual new residual')
        check(not any(h) or unscaled(h, M) == 1, 'normalized fiber direction')
        current = [a - residual * b for a, b in zip(current, h)]
        check(
            [a * row['lift_denominator'] for a in current] == row['integer_lift'],
            'cleared actual lift',
        )
        check(
            all(unscaled(current, n) == 0 for n in range(L + 1, M + 1)),
            'all corrected residuals',
        )
        value, W = evaluated(current)
        check(
            value == transport['initial_polynomial'],
            'prescribed full polynomial preserved',
        )
        check(W == Q(row['transported_W']), 'actual transported norm')
        check(
            Q(row['transported_gain']) == Q(2 ** first['order'] * first['content']) / W,
            'unchanged actual order',
        )
    loss = Q(transport['rows'][-1]['transported_W']) / Q(transport['initial_W'])
    check(1 < loss < 2, 'complete block norm loss interval')

    squares = json.loads((OUT / 'actual_square_norm.json').read_text())
    check(
        2**228 < Q(squares['inherited_square_repair']['actual_gain']) < 2**229,
        'repair of inherited square norm',
    )
    hard_square = next(
        row
        for row in squares['cases']
        if row['name'] == 'allzero_hole' and row['D'] == 3
    )
    critical_square = next(
        row for row in squares['cases'] if row['name'] == 'critical' and row['L'] == 20
    )
    check(
        2**284 < Q(hard_square['square']['gain']) < 2**285,
        'hard aligned square interval',
    )
    check(
        2**73 < Q(critical_square['square']['gain']) < 2**74,
        'critical aligned square interval',
    )
    result = {
        'status': 'PASS',
        'literal_lifts_checked': checked,
        'survey_kernels': len(rows),
        'modular_nonvanishing_candidates': modular,
        'modular_best': modular_best,
        'actual_fiber_corrections': len(transport['rows']),
        'transport_norm_ratio': str(loss),
        'transport_norm_loss_bits': lg(loss),
        'hard_cubic_log_gain_interval': [141, 142],
        'critical_cubic_log_gain_interval': [35, 36],
        'inherited_square_actual_log_gain_interval': [228, 229],
        'hard_aligned_square_log_gain_interval': [284, 285],
        'critical_aligned_square_log_gain_interval': [73, 74],
    }
    (OUT / 'witness_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        json.dumps(
            {
                key: value
                for key, value in result.items()
                if key not in ['modular_nonvanishing_candidates', 'modular_best']
            },
            indent=2,
        ),
        flush=True,
    )
    print(
        'modular selector:',
        {
            key: modular_best[key]
            for key in ['L', 'M', 'D', 'index', 'values_mod3', 'gain_bits_per_degree']
        },
    )


if __name__ == '__main__':
    main()
