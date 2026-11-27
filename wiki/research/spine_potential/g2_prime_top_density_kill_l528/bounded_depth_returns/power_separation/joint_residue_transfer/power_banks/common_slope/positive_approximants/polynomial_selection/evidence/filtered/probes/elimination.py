"""Exact nonlinear-to-linear cancellation and a source-zero irreducible curve."""

from paths import OUTPUT

from pathlib import Path
from math import gcd, isqrt
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filtration import kernel, norm1
from flint import fmpz_mat, fmpz_poly
from util.boundary import require


def main():
    inputs = json.loads((OUTPUT / 'nonlinear_rows.json').read_text())
    output = []
    for data in inputs:
        if data['cuts'] != [0] or len(data['rows']) < 3:
            continue
        K, d = data['K'], data['d']
        a, b, M = data['a'], data['b'], data['M']
        m = data['orders'][0]
        rows = data['rows']
        top = fmpz_mat(
            [[r['specialized_coefficients'][j] for r in rows] for j in range(2, K + 1)]
        )
        weights = kernel(top, len(rows))
        escaped = []
        for w in weights:
            coefficients = [
                sum(wi * ri['coefficients'][j] for wi, ri in zip(w, rows))
                for j in range((d + 1) * (K + 1))
            ]
            p = [
                sum(wi * ri['specialized_coefficients'][j] for wi, ri in zip(w, rows))
                for j in range(K + 1)
            ]
            require(not any(p[2:]), 'all higher evaluated powers canceled')
            J0, J1 = M**K * p[0], -a * M ** (K - 1) * p[1]
            cap = None
            if J1 and abs(J0) < b**m:
                cap = max(0, (b**m - abs(J0) - 1) // abs(J1))
            rec = dict(
                weights=w,
                coefficients=coefficients,
                coefficient_l1=norm1(coefficients),
                specialized_coefficients=p,
                original_common_multiplier=M ** (K - 1),
                source_value_coefficients=[J0, J1],
                absolute_source_cap=cap,
            )
            content = gcd(J0, J1)
            if content:
                L0, L1 = J0 // content, J1 // content
                reduced_modulus = b**m // gcd(b**m, content)
                reduced_cap = None
                if L1 and abs(L0) < reduced_modulus:
                    reduced_cap = max(0, (reduced_modulus - abs(L0) - 1) // abs(L1))
                rec.update(
                    source_polynomial_content=content,
                    primitive_source_value_coefficients=[L0, L1],
                    divided_forced_modulus=reduced_modulus,
                    divided_source_cap=reduced_cap,
                )
            if data['original_N'] is not None:
                # No M^(K-1) or specialization content is silently removed.
                y = data['actual_cut_residues'][0]['source_residue']
                require(
                    (J0 + J1 * y) % b**m == 0,
                    'original source after evaluated cancellation',
                )
                if content:
                    require(
                        (L0 + L1 * y) % reduced_modulus == 0,
                        'exact forced modulus after full content division',
                    )
                if J1:
                    threshold = 2 * abs(J0) // abs(J1) + 2
                    require(
                        data['original_N'] > max(threshold, b**m).bit_length(),
                        'original power above cancellation threshold and modulus',
                    )
                    rec['fully_canceled_original_value_above_modulus'] = True
                else:
                    require(
                        J0 == 0 or abs(J0) >= b**m, 'constant has full forced modulus'
                    )
            if 'actual_source' in rows[0]:
                y0 = rows[0]['actual_source']
                J = J0 + J1 * y0
                require(
                    J % b**m == 0, 'actual complete-digit original after cancellation'
                )
                rec['actual_value'] = J
                if content:
                    require(
                        (L0 + L1 * y0) % reduced_modulus == 0,
                        'complete-digit source after full content division',
                    )
                    rec['divided_actual_value'] = L0 + L1 * y0
                    rec['divided_paid'] = abs(L0) + abs(L1) * y0 < reduced_modulus
                    if rec['divided_paid']:
                        require(
                            rec['divided_actual_value'] == 0,
                            'divided paid control is source-zero',
                        )
            escaped.append(rec)
        source_coefficient_bound = max(norm1(row['source_polynomial']) for row in rows)
        record = dict(
            name=data['name'],
            m=m,
            d=d,
            K=K,
            cancellation_rank=len(weights),
            rows=escaped,
            source_cancellation_coefficient_bound=source_coefficient_bound,
        )
        if data['original_N'] is not None:
            height_bits = max(source_coefficient_bound, b**m).bit_length()
            require(
                data['original_N'] > height_bits + 1,
                'actual original is beyond the whole finite-bank coefficient height',
            )
            record.update(
                original_N=data['original_N'],
                finite_bank_height_bits=height_bits,
                strict_weight_log2_lower_bound=data['original_N'] - 1 - height_bits,
            )
        output.append(record)
        print(
            data['name'],
            'm,d,K',
            m,
            d,
            K,
            'cancel rank',
            len(weights),
            'cap bits',
            [
                r['absolute_source_cap'].bit_length() if r['absolute_source_cap'] else 0
                for r in escaped
            ],
            'divided cap bits',
            [
                r.get('divided_source_cap', 0).bit_length()
                if r.get('divided_source_cap')
                else 0
                for r in escaped
            ],
            'norm bits',
            [r['coefficient_l1'].bit_length() for r in escaped],
            flush=True,
        )
    # Formal irreducibility does NOT remove source-zero curves.
    data = next(
        r for r in inputs if r['name'] == 'T1_1' and r['orders'] == [48] and r['K'] == 2
    )
    witnesses = []
    for row in data['rows']:
        if not row.get('paid'):
            continue
        d = data['d']
        width = d + 1
        A, B, C = [
            fmpz_poly(row['coefficients'][j * width : (j + 1) * width])
            for j in range(3)
        ]
        content = A.gcd(B).gcd(C)
        disc = B * B - 4 * A * C
        dc, df = disc.factor()
        square = (
            dc >= 0 and isqrt(int(dc)) ** 2 == dc and all(e % 2 == 0 for _, e in df)
        )
        require(
            content.degree() == 0 and not square,
            'primitive quadratic irreducible over Q(X)',
        )
        sample = next(
            (
                t
                for t in (0, 1, -1, 2, -2)
                if disc(t) < 0 or isqrt(int(disc(t))) ** 2 != disc(t)
            ),
            None,
        )
        require(sample is not None, 'direct rational nonsquare discriminant witness')
        # Gauss: primitive quadratic over Q[X] is irreducible in Q[X,Y].
        remainder = A - 3 * B + 9 * C
        V, rem = divmod(remainder, fmpz_poly([-2, 3]))
        require(not rem, 'point-ideal division is exact over Z[X]')
        U0, U1 = B - 3 * C, C
        require(
            3 * U0 + fmpz_poly([-2, 3]) * V == A and U0 + 3 * U1 == B and U1 == C,
            'P=(Y+3)U+(3X-2)V exactly',
        )
        require(
            row['actual_value'] == 0 and row['actual_absolute_price'] < 2**48,
            'strictly paid actual source-zero polynomial',
        )
        full_price = 3**d * sum(
            norm1(row['coefficients'][j * width : (j + 1) * width]) * 3**j
            for j in range(3)
        )
        require(
            full_price < 2**48,
            'even the full coefficient and source-power price is paid',
        )
        require(remainder, 'Y+3 is not a formal factor')
        record = dict(
            A=list(map(int, A)),
            B=list(map(int, B)),
            C=list(map(int, C)),
            discriminant=list(map(int, disc)),
            discriminant_content=int(dc),
            discriminant_nonsquare_sample=[sample, int(disc(sample))],
            discriminant_factors=[(list(map(int, f)), int(e)) for f, e in df],
            U=[list(map(int, U0)), list(map(int, U1))],
            V=list(map(int, V)),
            specialized_coefficients=row['specialized_coefficients'],
            specialized_factors=row['factors'],
            absolute_price=row['actual_absolute_price'],
            full_coefficient_price=full_price,
            point_ideal_coordinate_norms=[
                sum(abs(int(c)) for c in U0) + sum(abs(int(c)) for c in U1),
                sum(abs(int(c)) for c in V),
            ],
            forced_modulus=2**48,
        )
        witnesses.append(record)
        print(
            'paid formally irreducible source-zero quadratic: norms',
            row['coordinate_norms'],
            'price',
            row['actual_absolute_price'],
            'modulus',
            2**48,
            flush=True,
        )
    require(
        witnesses, 'at least one rigorous counterexample to formal-factor stripping'
    )
    actual = next(r for r in inputs if r['name'] == 'GE_bin_root18')
    s0, s1 = actual['rows'][:2]
    y0 = s0['actual_source']
    weights = [s1['actual_value'], -s0['actual_value']]
    polynomial = [
        weights[0] * u + weights[1] * v
        for u, v in zip(s0['source_polynomial'], s1['source_polynomial'])
    ]
    J = fmpz_poly(polynomial)
    require(
        J.degree() >= 1 and J(y0) == 0,
        'actual-source dependent cancellation, not a zero polynomial',
    )
    C = max(norm1(s0['source_polynomial']), norm1(s1['source_polynomial']))
    T = actual['b'] ** 8
    require(
        y0 > T and norm1(weights) * C >= y0 - T,
        'full source-aware cancellation weight lower bound',
    )
    source_cancellation_test = dict(
        original_y=y0,
        weights=weights,
        polynomial=polynomial,
        coefficient_bound=C,
        target=T,
        weight_norm=norm1(weights),
    )
    (OUTPUT / 'elimination.json').write_text(
        json.dumps(
            dict(
                eliminations=output,
                irreducible_zero_curves=witnesses,
                source_dependent_cancellation=source_cancellation_test,
            ),
            indent=1,
        )
        + '\n'
    )
    print('ALL EXACT ELIMINATION AND POINT-IDEAL CHECKS PASS', flush=True)


if __name__ == '__main__':
    main()
