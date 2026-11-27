"""Odd saturation and full-prefix tests on slowly changing depth profiles."""

from __future__ import annotations

import json
from math import gcd, isqrt, log2
from pathlib import Path

from flint import fmpz_mat

from .guards import require

HERE = Path(__file__).resolve().parent.parent / 'output'


def v2(x):
    require(x, 'Exact obligation: x')
    return (abs(x) & -abs(x)).bit_length() - 1


def depth_word(ds, q=3, sign=1):
    O = L = E = 0
    for d in ds:
        E = q**d * E + 2**L * sign * 2**d
        O += d
        L += d + 1
    return (O, L, E)


def stage(D, selector):
    o = 6 * D + 8
    b = 7 * D + 13
    emax = (3 ** (o + 1)).bit_length() - 1 - b - 2
    e = emax - (emax - 2) % 6
    require(
        e >= 2 and 3 ** (o + 1) >= 2 ** (b + e + 2),
        'Exact obligation: e >= 2 and 3 ** (o + 1) >= 2 ** (b + e + 2)',
    )
    require(
        3 ** (o + 1) < 2 ** (b + e + 8),
        'Exact obligation: 3 ** (o + 1) < 2 ** (b + e + 8)',
    )
    mid = [D + 1, D + 2]
    if selector:
        mid.reverse()
    ds = [D] + mid + [D + 3] + [2] * (D + 1) + [0] * e
    O, L, E = depth_word(ds)
    require((O, L) == (o, b + e), 'Exact obligation: (O, L) == (o, b + e)')
    return (O, L, E, ds)


def reduce_image(bits, m, n, T, P, Q, e0, e1, prefix):
    require(Q & Q - 1 == 0, 'Exact obligation: Q & Q - 1 == 0')
    L = Q.bit_length() - 1
    po, pt, pe = prefix
    starts = list(range(n + 1)) + [T]
    rows = [bits[i : i + m] for i in starts] + [[-1] * m]
    R = fmpz_mat(rows)
    H, U = R.hnf(transform=True)
    require(U * R == H, 'Exact obligation: U * R == H')
    rank = R.rank()
    delta = e0 - e1
    E = [0]
    for i, bit in enumerate(bits):
        E.append(P * E[-1] + Q**i * (e0 - delta * bit))
    columns = []
    for i in starts:
        a = (P - Q) * P**i * Q ** (T - i)
        b = (P - Q) * E[i] * Q ** (T - i) + e0 * Q**T
        columns.append((a * 3**po, a * pe + 2**pt * b))
    columns.append((0, -delta * Q**T * 2**pt))
    images = []
    for i in range(rank, len(rows)):
        coeff = [int(U[i, j]) for j in range(len(rows))]
        require(
            all(
                (
                    sum((c * row[j] for c, row in zip(coeff, rows))) == 0
                    for j in range(m)
                )
            ),
            'Exact obligation: all((sum((c * row[j] for c, row in zip(coeff, rows))) == 0 for j in range(m)))',
        )
        images.append(
            [sum((c * col[j] for c, col in zip(coeff, columns))) for j in (0, 1)]
        )
    F = fmpz_mat(images)
    require(F.rank() == 2, 'Exact obligation: F.rank() == 2')
    J, V = F.hnf(transform=True)
    require(V * F == J, 'Exact obligation: V * F == J')
    basis = fmpz_mat([[int(J[i, j]) for j in (0, 1)] for i in (0, 1)])
    determinant = abs(int(basis.det()))
    nu = v2(determinant)
    odd_index = determinant >> nu
    augmented = fmpz_mat(
        [[int(basis[i, j]) for j in (0, 1)] for i in (0, 1)] + [[2**nu, 0], [0, 2**nu]]
    )
    sat = augmented.hnf()
    saturated = fmpz_mat([[int(sat[i, j]) for j in (0, 1)] for i in (0, 1)])
    require(
        abs(int(saturated.det())) == 2**nu,
        'Exact obligation: abs(int(saturated.det())) == 2 ** nu',
    )
    reduced = saturated.lll()
    M = pt + L * (T + m)
    total_modulus = 2**pt * Q ** len(bits)
    total_power = 3**po * P ** len(bits)
    total_deposit = P ** len(bits) * pe + 2**pt * E[-1]
    seed = -total_deposit * pow(total_power, -1, total_modulus) % total_modulus
    require(total_modulus == 2**M, 'Exact obligation: total_modulus == 2 ** M')
    ordinary = fmpz_mat([[1, -seed], [0, total_modulus]]).lll()
    ordinary_forms = []
    for i in (0, 1):
        a, b = (int(ordinary[i, j]) for j in (0, 1))
        g = gcd(a, b)
        a, b = (a // g, b // g)
        precision = M - v2(g)
        require(
            (a * seed + b) % 2 ** max(precision, 0) == 0,
            'Exact obligation: (a * seed + b) % 2 ** max(precision, 0) == 0',
        )
        ordinary_forms.append(
            dict(
                A_bits=abs(a).bit_length(),
                B_bits=abs(b).bit_length(),
                M=precision,
                surplus=precision - log2(abs(a) + abs(b)),
                integer_root_possible=abs(a) == 1,
                exact_evaluation_nonzero=a * seed + b != 0,
            )
        )
    forms = []
    for i in (0, 1):
        a, b = (int(reduced[i, j]) for j in (0, 1))
        x0, remainder = divmod(odd_index * a, int(basis[0, 0]))
        require(not remainder, 'Exact obligation: not remainder')
        x1, remainder = divmod(odd_index * b - x0 * int(basis[0, 1]), int(basis[1, 1]))
        require(not remainder, 'Exact obligation: not remainder')
        require(
            odd_index * a == x0 * int(basis[0, 0]) + x1 * int(basis[1, 0]),
            'Exact obligation: odd_index * a == x0 * int(basis[0, 0]) + x1 * int(basis[1, 0])',
        )
        require(
            odd_index * b == x0 * int(basis[0, 1]) + x1 * int(basis[1, 1]),
            'Exact obligation: odd_index * b == x0 * int(basis[0, 1]) + x1 * int(basis[1, 1])',
        )
        g = gcd(a, b)
        a, b = (a // g, b // g)
        if a < 0:
            a, b = (-a, -b)
        precision = M - v2(g)
        value = a * seed + b
        require(
            value % 2 ** max(precision, 0) == 0,
            'Exact obligation: value % 2 ** max(precision, 0) == 0',
        )
        if value:
            require(
                2**precision <= abs(value) <= max(seed, 1) * (abs(a) + abs(b)),
                'Exact obligation: 2 ** precision <= abs(value) <= max(seed, 1) * (abs(a) + abs(b))',
            )
        forms.append(
            dict(
                A_bits=abs(a).bit_length(),
                B_bits=abs(b).bit_length(),
                A_sign=(a > 0) - (a < 0),
                B_sign=(b > 0) - (b < 0),
                primitive=True,
                integer_root_possible=abs(a) == 1,
                M=precision,
                height_bits=(abs(a) + abs(b)).bit_length(),
                surplus=precision - log2(abs(a) + abs(b)),
                saturation_content_valuation=v2(g),
                image_lift_coordinate_bits=max(
                    abs(x0).bit_length(), abs(x1).bit_length()
                ),
                exact_evaluation_nonzero=value != 0,
            )
        )
    return (
        dict(
            row_rank=rank,
            image_rank=2,
            m=m,
            n=n,
            T=T,
            word=bits,
            prefix_odd_count=po,
            prefix_time=pt,
            prefix_deposit_bits=pe.bit_length(),
            macro_odd_power_bits=P.bit_length(),
            macro_length=L,
            deposit_difference_valuation=v2(delta),
            determinant_valuation=nu,
            odd_saturation_multiplier_bits=odd_index.bit_length(),
            raw_precision=M,
            forms=forms,
            ordinary_prefix_forms=ordinary_forms,
            finite_seed_bits=seed.bit_length(),
        ),
        seed,
    )


def run():
    out = []
    for s in (6, 10, 16):
        j = s * s
        D = 8 + s
        plateau_length = 2 * s + 1
        m = (plateau_length - 2) // 3
        n = 2 * m
        T = n + 2
        N = T + m
        require(N <= plateau_length, 'Exact obligation: N <= plateau_length')
        po = pt = pe = 0
        all_depths = []
        for k in range(j):
            o, l, e, ds = stage(8 + isqrt(k), k.bit_count() % 2)
            pe = 3**o * pe + 2**pt * e
            po += o
            pt += l
            all_depths.extend(ds)
        o, l, e0, ds0 = stage(D, 0)
        o1, l1, e1, ds1 = stage(D, 1)
        require((o, l) == (o1, l1), 'Exact obligation: (o, l) == (o1, l1)')
        require(
            e0 - e1 == 2 ** (2 * D + 2) * 3 ** (4 * D + 6),
            'Exact obligation: e0 - e1 == 2 ** (2 * D + 2) * 3 ** (4 * D + 6)',
        )
        bits = [(j + k).bit_count() % 2 for k in range(N)]
        r, seed = reduce_image(bits, m, n, T, 3**o, 2**l, e0, e1, (po, pt, pe))
        for bit in bits:
            all_depths.extend(ds1 if bit else ds0)
        z = seed
        require(z > 0, 'Exact obligation: z > 0')
        for d in all_depths:
            require(v2(z) == d, 'Exact obligation: v2(z) == d')
            numerator = 3**d * z + 2**d
            require(
                numerator % 2 ** (d + 1) == 0,
                'Exact obligation: numerator % 2 ** (d + 1) == 0',
            )
            z = numerator // 2 ** (d + 1)
        banks = []
        Delta = 3**D - 2 ** (D + 1)
        deep_o, deep_l, deep_e = depth_word(ds1[:4] if bits[0] else ds0[:4])
        cut_o, cut_t = (po + deep_o, pt + deep_l)
        cut_e = 3**deep_o * pe + 2**pt * deep_e
        for name, a, b, M, expected_gcd in (
            ('ones', 3**po, pe, pt + D, 1),
            ('deep', Delta * 3**po, Delta * pe + 2 ** (pt + D), pt + 2 * D + 1, 3),
            ('shallow', 3**cut_o, cut_e + 4 * 2**cut_t, cut_t + 3 * (D + 1), 9),
        ):
            g = gcd(a, b)
            require(g == expected_gcd, 'Exact obligation: g == expected_gcd')
            a, b = (a // g, b // g)
            require(v2(a * seed + b) == M, 'Exact obligation: v2(a * seed + b) == M')
            banks.append(dict(name=name, M=M, full_gcd=g, surplus=M - log2(a + b)))
        r.update(
            stage_index=j,
            depth=D,
            plateau_length=plateau_length,
            literal_depth_blocks_replayed=len(all_depths),
            prescribed_three_banks=banks,
            source='slow_depth_full_prefix',
        )
        require(
            all(
                (
                    not f['integer_root_possible'] and f['exact_evaluation_nonzero']
                    for f in r['forms']
                )
            ),
            "Exact obligation: all((not f['integer_root_possible'] and f['exact_evaluation_nonzero'] for f in r['forms']))",
        )
        out.append(r)
        print(
            'stage',
            j,
            'D',
            D,
            'm',
            m,
            'prefix time',
            pt,
            'odd multiplier bits',
            r['odd_saturation_multiplier_bits'],
            'precisions',
            [f['M'] for f in r['forms']],
            'surpluses',
            [round(f['surplus'], 3) for f in r['forms']],
            'three banks',
            [round(f['surplus'], 3) for f in banks],
            'ordinary prefix',
            [round(f['surplus'], 3) for f in r['ordinary_prefix_forms']],
            'integer root possible',
            [f['integer_root_possible'] for f in r['forms']],
            flush=True,
        )
    for m in (6, 12):
        n, T = (2 * m, 2 * m + 12)
        z = 4
        digits = []
        for i in range(T + m):
            digit = -243 * z % 128
            digits.append(digit)
            z = (243 * z + digit) // 128
        r, seed = reduce_image(digits, m, n, T, 243, 128, 0, 1, (0, 0, 0))
        require(seed == 4, 'Exact obligation: seed == 4')
        require(
            sum((f['exact_evaluation_nonzero'] for f in r['forms'])) == 1,
            "Exact obligation: sum((f['exact_evaluation_nonzero'] for f in r['forms'])) == 1",
        )
        require(
            all(
                (f['surplus'] <= 2 for f in r['forms'] if f['exact_evaluation_nonzero'])
            ),
            "Exact obligation: all((f['surplus'] <= 2 for f in r['forms'] if f['exact_evaluation_nonzero']))",
        )
        r['source'] = 'same_seed_full_digit_control'
        out.append(r)
        print(
            'integer control m',
            m,
            'surpluses',
            [round(f['surplus'], 3) for f in r['forms']],
            'ordinary prefix',
            [round(f['surplus'], 3) for f in r['ordinary_prefix_forms']],
            'nonzero',
            [f['exact_evaluation_nonzero'] for f in r['forms']],
            flush=True,
        )
    (HERE / 'saturation_results.json').write_text(json.dumps(out, indent=2) + '\n')
