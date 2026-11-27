"""Actual numerator coefficient norms and a full cubic fiber transport test."""

from __future__ import annotations

import json
import math
from fractions import Fraction as Q

from .critical_word import critical_word
from .nonaffine_norms import (
    OUT,
    b,
    c,
    finite_sum,
    flint,
    lg,
    primitive_stat,
)
from .validation import ensure


def setup(f, L, M, D, p=3, e=1):
    fp = flint.fmpz_poly([f.get(n, 0) for n in range(M + 2)])
    powers = [flint.fmpz_poly([1])]
    for k in range(D):
        powers.append(powers[-1].mul_low(fp, M + 2))
    residual = [
        [int(powers[k][n - i]) for n in range(L + 1, M + 1)]
        for k in range(1, D + 1)
        for i in range(L + 1)
    ]
    eq = flint.fmpz_mat(residual)
    K = b.integer_kernel(eq)
    weights = [2**i * p ** (L - i) for i in range(L + 1)]
    dim = D * (L + 1)
    Bmap = flint.fmpz_mat(
        [
            [int(powers[k][n - i]) if n >= i else 0 for n in range(L + 1)]
            for k in range(1, D + 1)
            for i in range(L + 1)
        ]
    )
    extmap = flint.fmpz_mat(
        [
            [weights[j % (L + 1)] if i == j else 0 for j in range(dim)]
            + [int(Bmap[i, j]) * weights[j] for j in range(L + 1)]
            for i in range(dim)
        ]
    )
    image = []
    for i in range(dim):
        k, qi = divmod(i, L + 1)
        image.append(
            [-sum(int(Bmap[i, j]) * weights[j] for j in range(L + 1))]
            + [(-e) ** j * weights[qi] if j == k + 1 else 0 for j in range(1, D + 1)]
        )
    E = flint.fmpz_mat(image)
    ext = K * extmap
    reduced, U = ext.lll(transform=True)
    V = U * K
    ensure(
        U * ext == reduced and abs(int(U.det())) == 1,
        'Exact obligation: U * ext == reduced and abs(int(U.det())) == 1',
    )
    ensure(
        not any((int(v) for row in (V * eq).tolist() for v in row)),
        'Exact obligation: not any((int(v) for row in (V * eq).tolist() for v in row))',
    )
    alpha = (
        -e
        * sum(
            v * pow(2 * pow(p, -1, 2**2048), n, 2**2048)
            for n, v in f.items()
            if n < 2048
        )
        % 2**2048
    )
    F = finite_sum(f, L, p)
    certs = []
    for vector in V.tolist():
        vv = flint.fmpz_mat([vector])
        coeff = list(map(int, (vv * E).tolist()[0]))
        if not any(coeff):
            continue
        extended = list(map(int, (vv * extmap).tolist()[0]))
        W = sum(map(abs, extended))
        ensure(sum(map(abs, coeff)) <= W, 'Exact obligation: sum(map(abs, coeff)) <= W')
        Bcoeff = list(map(int, (vv * Bmap).tolist()[0]))
        # This is the old finite-F bound on the same literal lift.
        Vbound = sum(
            sum(
                abs(int(vector[(k - 1) * (L + 1) + i])) * weights[i]
                for i in range(L + 1)
            )
            * (1 + F) ** k
            for k in range(1, D + 1)
        )
        ensure(W <= Vbound, 'Exact obligation: W <= Vbound')
        stat = primitive_stat(flint.fmpz_poly(coeff), Q(W), alpha, 2048)
        stat['lift'] = list(map(int, vector))
        stat['B'] = Bcoeff
        stat['old_F_norm'] = str(Vbound)
        stat['norm_saving_bits'] = lg(Vbound / Q(W))
        certs.append(stat)
    allowed = [s for s in certs if s['positive_integer_roots'] == []]
    best = max(allowed, key=lambda s: Q(s['gain']), default=None)
    return {
        'f': f,
        'L': L,
        'M': M,
        'D': D,
        'p': p,
        'e': e,
        'K': K,
        'eq': eq,
        'E': E,
        'extmap': extmap,
        'Bmap': Bmap,
        'alpha': alpha,
        'powers': powers,
        'certificates': certs,
        'best': best,
        'image_rank': (K * E).rank(),
    }


def serial(d, name):
    return {
        'name': name,
        **{k: d[k] for k in ['L', 'M', 'D', 'p', 'e', 'image_rank']},
        'kernel_rank': d['K'].nrows(),
        'best': d['best'],
        'certificates': d['certificates'],
    }


def candidate_case(name, f, L, M, D, p=3, e=1, bank=None):
    d = setup(f, L, M, D, p, e)
    if bank is not None:
        ensure(
            d['alpha'] == bank % 2**2048,
            "Exact obligation: d['alpha'] == bank % 2 ** 2048",
        )
        for s in d['certificates']:
            R = flint.fmpz_poly(s['polynomial'])
            val = int(R(bank))
            ensure(
                abs(val) <= bank**D * Q(s['W']),
                "Exact obligation: abs(val) <= bank ** D * Q(s['W'])",
            )
            if val:
                ensure(
                    s['order'] == c.v2(val // s['content']),
                    "Exact obligation: s['order'] == c.v2(val // s['content'])",
                )
                ensure(
                    Q(s['gain']) <= bank**D,
                    "Exact obligation: Q(s['gain']) <= bank ** D",
                )
    result = serial(d, name)
    result['bank'] = bank
    best = d['best']
    print(
        {
            'name': name,
            'L': L,
            'M': M,
            'D': D,
            'image_rank': d['image_rank'],
            'gain_bits_per_D': None if best is None else best['gain_bits'] / D,
            'same_lift_F_norm_saving': None
            if best is None
            else best['norm_saving_bits'],
        },
        flush=True,
    )
    return result


def qrow(values):
    return flint.fmpq_mat([[str(x) for x in values]])


def transport(f, L, M0, M1, D):
    first = setup(f, L, M0, D)
    best = first['best']
    ensure(best is not None, 'Exact obligation: best is not None')
    current = [Q(x) for x in best['lift']]
    target = best['polynomial']
    order = best['order']
    content = best['content']
    initialW = Q(best['W'])
    rows = []
    old = first
    for M in range(M0 + 1, M1 + 1):
        ell = flint.fmpz_mat(
            [
                [int(old['powers'][k][M - i])]
                for k in range(1, D + 1)
                for i in range(L + 1)
            ]
        )
        K, Y = old['K'], old['K'] * old['E']
        zero = b.integer_kernel(Y)
        fiber = zero * K
        ensure(
            not any((int(x) for rr in (fiber * old['E']).tolist() for x in rr)),
            "Exact obligation: not any((int(x) for rr in (fiber * old['E']).tolist() for x in rr))",
        )
        weighted = fiber * old['extmap']
        if fiber.nrows():
            red, U = weighted.lll(transform=True)
            fiber = U * fiber
            vals = fiber * ell
            choices = [
                (Q(sum(abs(int(x)) for x in row), abs(int(vals[i, 0]))), i)
                for i, row in enumerate(red.tolist())
                if vals[i, 0]
            ]
        else:
            choices = []
        residual = sum(current[i] * int(ell[i, 0]) for i in range(len(current)))
        if not choices:
            ensure(
                residual == 0,
                'prescribed polynomial cannot be transported by this fiber',
            )
            h = [Q(0)] * len(current)
        else:
            _, i = min(choices)
            h = [Q(int(x), int(vals[i, 0])) for x in fiber.tolist()[i]]
            ensure(
                sum((h[j] * int(ell[j, 0]) for j in range(len(h)))) == 1,
                'Exact obligation: sum((h[j] * int(ell[j, 0]) for j in range(len(h)))) == 1',
            )
        updated = [x - residual * y for x, y in zip(current, h)]
        new = setup(f, L, M, D)
        cleared = math.lcm(*(v.denominator for v in updated))
        integer = [int(v * cleared) for v in updated]
        vv = flint.fmpz_mat([integer])
        ensure(
            not any((int(x) for rr in (vv * new['eq']).tolist() for x in rr)),
            "Exact obligation: not any((int(x) for rr in (vv * new['eq']).tolist() for x in rr))",
        )
        ensure(
            list(map(int, (vv * new['E']).tolist()[0]))
            == [cleared * x for x in target],
            "Exact obligation: list(map(int, (vv * new['E']).tolist()[0])) == [cleared * x for x in target]",
        )
        W = sum(
            abs(Q(str(x)))
            for x in (qrow(updated) * flint.fmpq_mat(new['extmap'])).tolist()[0]
        )
        gain = Q(2**order * content, 1) / W
        row = {
            'M': M,
            'repair': [str(x) for x in h],
            'residual': str(residual),
            'lift_denominator': cleared,
            'integer_lift': integer,
            'transported_W': str(W),
            'transported_gain': str(gain),
            'transported_gain_bits_per_D': lg(gain) / D,
            'renewed_best': new['best'],
        }
        rows.append(row)
        print(
            {
                'transport_M': M,
                'old_polynomial_bits_per_D': lg(gain) / D,
                'renewed_best_bits_per_D': None
                if new['best'] is None
                else new['best']['gain_bits'] / D,
            },
            flush=True,
        )
        current, old = updated, new
    return {
        'L': L,
        'M0': M0,
        'M1': M1,
        'D': D,
        'initial': serial(first, 'critical_start'),
        'initial_polynomial': target,
        'primitive_order_unchanged': order,
        'initial_W': str(initialW),
        'rows': rows,
    }


def main():
    critical, anchors = critical_word(4096)
    bits = []
    for s in range(1, 45):
        ceil = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits += [1] * (4 * s) + [0] * (1 + 6 * s - 2 * ceil)
    allzero = c.series_from_parities(bits)[0]
    cases = []
    for name, f in [
        ('tm', c.word(2048, 'tm')),
        ('shallow', c.word(2048, 'shallow')),
        ('critical', critical),
    ]:
        for L, M, D in [(10, 27, 2), (10, 27, 3), (20, 57, 3)]:
            cases.append(candidate_case(name, f, L, M, D))
    for D in [2, 3]:
        cases.append(candidate_case('allzero_hole', allzero, 63, 186, D))
    for p, e, x in [
        (3, 1, 6),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, -1, 1),
        (5, 1, 7),
    ]:
        values = []
        current = x
        for _ in range(4200):
            values.append(current % 2)
            current = (p * current + e) // 2 if current % 2 else current // 2
        f = c.series_from_parities(values)[0]
        cases.append(
            candidate_case('integer_control', f, 6, 15, 2, p, e, (p - 2) * x + e)
        )
    (OUT / 'actual_numerator_norm.json').write_text(json.dumps(cases, indent=2) + '\n')
    # One full critical odd-run coefficient block, including every residual
    # equation from its new deposit until the next deposit.
    j = 6
    M0, M1 = anchors[j]['S'] - 1, anchors[j + 1]['S'] - 1
    result = transport(critical, 12, M0, M1, 3)
    result['anchor_indices'] = [j, j + 1]
    (OUT / 'cubic_transport.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        'PASS',
        len(cases),
        'kernels and',
        len(result['rows']),
        'actual fiber corrections',
        flush=True,
    )


if __name__ == '__main__':
    main()
