"""Test the submultiplicative full coefficient norm on exact lifted squares."""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as Q

from .critical_word import critical_word
from .nonaffine_norms import OUT, c, evalq, flint, lg, primitive_stat, roots


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def full_norm(coefficients, L, p=3):
    return sum(
        abs(int(A[i])) * 2**i * p ** (L - i) for A in coefficients for i in range(L + 1)
    )


def lifted(s, L, D, e):
    return [flint.fmpz_poly([-a for a in s['B']])] + [
        flint.fmpz_poly(s['lift'][(k - 1) * (L + 1) : k * (L + 1)]) * (-e) ** k
        for k in range(1, D + 1)
    ]


def main():
    inherited = json.loads((OUT / 'degree_release.json').read_text())
    old = next(row for row in inherited if row['L'] == 63)
    square = old['square']
    coeff = [flint.fmpz_poly(row) for row in square['coefficient_polynomials']]
    W = full_norm(coeff, 126)
    oldnorm_repair = {
        **square,
        'actual_W': str(W),
        'actual_gain': str(Q(2 ** square['order'] * square['content'], W)),
    }
    check(Q(oldnorm_repair['actual_gain']) > 1, 'inherited square margin repair')
    print(
        {
            'inherited_square_new_gain_bits_per_degree': lg(
                Q(oldnorm_repair['actual_gain'])
            )
            / 6
        },
        flush=True,
    )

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
    rows = json.loads((OUT / 'actual_numerator_norm.json').read_text())
    results = []
    for row in rows:
        L, M, D, p, e = [row[key] for key in ['L', 'M', 'D', 'p', 'e']]
        certs = row['certificates']
        pairs = []
        for i, j in itertools.combinations(range(len(certs)), 2):
            a, b = certs[i], certs[j]
            if a['order_is_lower_bound'] or b['order_is_lower_bound']:
                continue
            R, S = [flint.fmpz_poly(x['primitive']) for x in [a, b]]
            if roots(R.gcd(S)) == []:
                ga, gb = Q(a['gain']), Q(b['gain'])
                bound = 2 / (1 / ga**2 + 1 / gb**2)
                pairs.append((bound, i, j))
        if not pairs:
            results.append(
                {key: row[key] for key in ['name', 'L', 'M', 'D', 'p', 'e', 'bank']}
                | {'square': None}
            )
            continue
        bound, i, j = max(pairs)
        a, b = certs[i], certs[j]
        T = math.lcm(a['content'], b['content'])
        kappa = max(a['order'], b['order'])
        scales = [T // s['content'] * 2 ** (kappa - s['order']) for s in [a, b]]
        sources = [lifted(s, L, D, e) for s in [a, b]]
        output = [flint.fmpz_poly() for _ in range(2 * D + 1)]
        for source, scale in zip(sources, scales):
            for u in range(D + 1):
                for v in range(D + 1):
                    output[u + v] += source[u] * source[v] * scale**2
        Wnew = full_norm(output, 2 * L, p)
        upper = sum(
            Q(s['W']) * scale**2 * Q(s['W']) for s, scale in zip([a, b], scales)
        )
        check(Wnew <= upper, 'submultiplicative coefficient norm')
        Rnew = flint.fmpz_poly([evalq(A, 2 * L, p) for A in output])
        expected = sum(
            (
                flint.fmpz_poly(s['polynomial']) ** 2 * scale**2
                for s, scale in zip([a, b], scales)
            ),
            flint.fmpz_poly(),
        )
        check(Rnew == expected, 'exact evaluation of aligned squares')
        check(roots(Rnew) == [], 'positive integer root exclusion')
        if row['name'] == 'integer_control':
            seed = (row['bank'] - e) // (p - 2)
            parity = []
            for _ in range(4200):
                parity.append(seed % 2)
                seed = (p * seed + e) // 2 if seed % 2 else seed // 2
            f = c.series_from_parities(parity)[0]
        else:
            f = fs[row['name']]
        fp = flint.fmpz_poly([f.get(n, 0) for n in range(2 * M + 2)])
        power = flint.fmpz_poly([1])
        residual = flint.fmpz_poly()
        for k, A in enumerate(output):
            residual += (A * (-e) ** k).mul_low(power, 2 * M + 2)
            power = power.mul_low(fp, 2 * M + 2)
        check(not residual, 'full doubled contact residual')
        mod = 2**2048
        alpha = (
            -e
            * sum(
                v * pow(2 * pow(p, -1, mod), n, mod) for n, v in f.items() if n < 2048
            )
            % mod
        )
        stat = primitive_stat(Rnew, Q(Wnew), alpha, 2048)
        check(
            not stat['order_is_lower_bound'],
            'square order is exact at working precision',
        )
        check(
            stat['order'] + c.v2(stat['content']) == 2 * c.v2(T) + 2 * kappa + 1,
            'exact equal-order square valuation',
        )
        check(Q(stat['gain']) >= bound, 'harmonic gain lower bound')
        check(bound >= min(Q(a['gain']), Q(b['gain'])) ** 2, 'no normalized gain loss')
        if row['bank'] is not None:
            N = row['bank']
            check(int(Rnew(N)) > 0, 'control retains nonzero integer value')
            check(Q(stat['gain']) <= N ** (2 * D), 'control valuation ceiling')
        result = {key: row[key] for key in ['name', 'L', 'M', 'D', 'p', 'e', 'bank']}
        result.update(
            {
                'source_indices': [i, j],
                'common_content_scale': T,
                'scales': scales,
                'coefficient_polynomials': [list(map(int, A.coeffs())) for A in output],
                'square': stat,
                'guaranteed_gain': str(bound),
                'gain_bits_per_degree': stat['gain_bits'] / (2 * D),
            }
        )
        results.append(result)
        print(
            {
                key: result[key]
                for key in ['name', 'L', 'M', 'D', 'gain_bits_per_degree']
            },
            flush=True,
        )
    result = {
        'inherited_square_repair': oldnorm_repair,
        'cases': results,
        'successful_squares': sum(row['square'] is not None for row in results),
    }
    (OUT / 'actual_square_norm.json').write_text(json.dumps(result, indent=2) + '\n')
    print('PASS', result['successful_squares'], 'actual aligned squares', flush=True)


if __name__ == '__main__':
    main()
