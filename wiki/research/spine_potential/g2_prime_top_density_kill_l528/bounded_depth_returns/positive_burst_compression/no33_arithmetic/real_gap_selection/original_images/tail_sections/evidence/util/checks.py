"""Recheck retained rows, complete prices, saturation and zero-image controls."""

from __future__ import annotations

import json
import math

from arithmetic import (
    ASSETS,
    P,
    Pricer,
    actual_shift,
    character,
    decode,
    descend,
    gauss,
    l1,
    mask_bits,
    mono,
    paid,
    phi_bits,
    poly_kernel_ok,
    require,
    symbolic_q,
    tail_certificate,
    v2,
    window_ok,
)
from lattice import construct
from formal import long_jet
from model import dim_upper


def prefix_check(n, bits):
    require(
        n >= 2
        and len(bits) == 9 * n + 2
        and all(type(v) is int and v in (0, 1) for v in bits),
        'complete unchanged binary prefix',
    )


def witness_checks():
    count = 0
    cases = {}
    for path in sorted(ASSETS.glob('*.json')):
        if path.name.startswith('general_descent_'):
            continue
        d = json.loads(path.read_text())
        n, t, bits = d['n'], d['t'], d['prefix']
        prefix_check(n, bits)
        R = decode(d['row'], n)
        require(
            window_ok(n, t, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            'retained full coefficient equations and both windows',
        )
        require(l1(R) == d['H'], 'entire retained coefficient height')
        chi, _ = character(n, bits, R)
        if 'chi' in d:
            require(chi == d['chi'], 'retained character value')
        pr = Pricer(n, t, bits)
        D = max(p.degree() for p in R if p)
        first, later, bottom = tail_certificate(n, bits, R, pr.rv(R, 3, D))
        require(
            first < later and first - bottom < 21 * n + 10,
            'row-relative tail certificate',
        )
        excess = d.get('tail_excess', d.get('first_tail_excess'))
        if excess is not None:
            require(first - bottom == excess, 'retained cancellation excess')
        A, B, price, _ = pr.native(R, 3)
        require(
            bool(A or B) and price == d['native3'],
            'complete native-three originals and price',
        )
        require(
            pr.native(R, 5)[2] == d['native5'] < 0,
            'complete native-five price including 25^D',
        )
        require(
            pr.profile_pair(R) != (0, 0), 'nonzero profile-scaled complete originals'
        )
        if 'full_primitive_native3' in d:
            g = math.gcd(A, B)
            primitive = first - v2(g) - max(abs(A // g), abs(B // g)).bit_length()
            require(
                primitive == d['full_primitive_native3'], 'full primitive integer price'
            )
        if path.name.startswith(('formal_terminal_', 'onejet_')):
            free = 2 * n - 1 if path.name.startswith('onejet_') else 0
            jets = long_jet(n, bits, d['K'], free)
            scalar = int(R[free][n * n - free * free // 4])
            require(abs(scalar) == d['scalar_ideal'], 'retained prescribed-jet scalar')
            require(
                all(
                    int(R[k][n * n - k * k // 4 + e]) == scalar * jets[k][e]
                    for k in range(2 * n + 1)
                    for e in range(d['K'] + 1)
                ),
                'every prescribed formal coefficient of the retained section',
            )
        if path.name == 'terminal_character_expensive_n10_t1.json':
            require(
                dim_upper(n, phi_bits(n, bits), t) == 1
                and math.gcd(*(int(c) for p in R for c in p.coeffs())) == 1,
                'primitive vector in a complete rank-one integral lattice',
            )
            require(
                abs(chi) == d['character_ideal']
                and v2(chi) == 1
                and l1(R).bit_length() == 430,
                'exact expensive first-cutoff character generator and height',
            )
        cases[path.name] = d
        count += 1
    require(count == 66, 'exact retained useful-row coverage')
    table = {
        'residual_reduced_tm_n8.json': (261, 1036, -2321),
        'residual_reduced_tm_n10.json': (2236, 1571, -3601),
        'residual_reduced_expensive_n10.json': (3688, 1569, -3560),
        'residual_reduced_rand1_n12.json': (39871, 2212, -5155),
        'terminal_character_tm_n8_t8.json': (680, 1036, -2323),
        'terminal_character_expensive_n10_t10.json': (6744, 1566, -3564),
    }
    for name, expected in table.items():
        d = cases[name]
        require(
            (d['H'], d['native3'], d['native5']) == expected,
            'finite price table inputs',
        )
    names = [
        'terminal_character_circuit_rand1_n16.json',
        'terminal_circuit_rand1_16_adjacent.json',
        'terminal_circuit_rand1_16_even.json',
    ]
    triple = [cases[name] for name in names]
    require(
        all(d['prefix'] == triple[0]['prefix'] for d in triple),
        'same complete order-sixteen source prefix',
    )
    require(
        [d['full_primitive_native3'] for d in triple] == [-242, 2633, -350],
        'same-word failure and repair, not a minimum assertion',
    )


def character_ideals():
    for mask, t, g, dim in (
        (96, 0, 2, 5),
        (752, 0, 16, 1),
        (96, 4, 1, None),
        (752, 4, 1, None),
    ):
        bits = mask_bits(4, mask)
        rows, ctx = construct(4, bits, t, reduce=True)
        require(
            math.gcd(*(character(4, bits, R)[0] for R in rows)) == g,
            'whole saturated integral character ideal',
        )
        if dim is not None:
            require(len(rows) == dim, 'complete lattice dimension')
        for i, R in enumerate(rows):
            F = max(abs(int(ctx['basis'][i, j])) for j in range(ctx['basis'].ncols()))
            require(l1(R) <= F * ctx['path_factor'], 'uncancelled full lift bound')


def descent_checks():
    paths = sorted(ASSETS.glob('general_descent_*.json'))
    require(len(paths) == 6, 'six nonconstant descent fixtures')
    for path in paths:
        d = json.loads(path.read_text())
        n, bits = d['n'], d['prefix']
        prefix_check(n, bits)
        R, W, X = [decode(d[key], n) for key in ('R', 'W', 'X')]
        t = actual_shift(n, R)
        require(
            t == d['raw_t'] and 0 <= t < 6 * n * n + 9 * n + 2, 'descent cutoff domain'
        )
        require(
            window_ok(n, t, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            'input complete lattice',
        )
        require(not symbolic_q(n, R) and descend(n, R) == W, 'exact symbolic division')
        require(X == [mono(n) * p for p in W], 'normalized descended row')
        ph = phi_bits(n, bits)
        for i in range(n + 1):
            require(
                not sum((mono(ph[i - k]) * p for k, p in enumerate(W) if p), P([])),
                'every extra-row kernel equation',
            )
        require(
            window_ok(n, max(0, t - 7 * n - 2), X) and poly_kernel_ok(n, ph, X),
            'all descended profile bounds',
        )
        require(l1(X) == d['H_X'] <= d['H_R'] == l1(R), 'height-nonincreasing descent')
        require(
            Pricer(n, t, bits).profile_pair(R) == (0, 0), 'zero complete original pair'
        )


def mixed_zero_checks():
    for n in (35, 40):
        bits = [0] * (9 * n + 2)
        ph = phi_bits(n, bits)
        j, h = (n - 2) // 2, n // 2
        W = [P([]) for _ in range(2 * n + 1)]
        for m, G in enumerate(gauss(n + 1)):
            W[j + m] = (-1) ** m * mono(n * n + j + 1 - (j + 1) * m) * G
        Z = [-2 * mono(8 * n + 2) * p for p in W]
        for k in range(1, 2 * n + 1):
            Z[k] += 3 * W[k - 1]
        V = [P([]) for _ in range(2 * n + 1)]
        for m, G in enumerate(gauss(n)):
            V[h + m] = (-1) ** m * mono(n * n - h * m) * G
        delta = P([-8, 9])
        R = [z + delta * v for z, v in zip(Z, V)]
        X = [mono(n) * p for p in W]
        require(
            descend(n, Z) == W and not symbolic_q(n, Z), 'explicit symbolic zero factor'
        )
        require(
            symbolic_q(n, R) == delta * symbolic_q(n, V) != 0,
            'mixed symbolic nonzero image',
        )
        require(
            l1(Z) <= 10 * 2**n and l1(R) <= 27 * 2**n, 'zero-slack linear height bounds'
        )
        require(
            actual_shift(n, Z) == 8 * n + j + 3 - j * (n - j),
            'exact zero-row shifted degree',
        )
        for label, row in [('Z', Z), ('R', R), ('X', X)]:
            require(
                window_ok(n, 0, row) and poly_kernel_ok(n, ph, row),
                'full zero-slack lattice',
            )
            pr = Pricer(n, 0, bits)
            D = max(p.degree() for p in row if p)
            rv = pr.rv(row, 3, D)
            require(any(rv) and paid(n, 0, l1(row)), 'paid nonzero point vector')
            first, later, bottom = tail_certificate(n, bits, row, rv)
            zero = pr.profile_pair(row) == (0, 0)
            require(
                zero == (label != 'X'), 'zero originals and useful descended repair'
            )
            require(
                (first < later) == (label == 'X'),
                'no false certificate on zero originals',
            )
            require(pr.native(row, 5)[2] < 0, 'fully charged five control')
            if n == 40:
                expected = {
                    'Z': (-57, 1345644686100),
                    'R': (-57, 1483491902956),
                    'X': (-339, 269128937220),
                }[label]
                require(
                    (actual_shift(n, row), l1(row)) == expected,
                    'order-forty exact fixture',
                )
                if label == 'R':
                    require(
                        first - bottom == 907 > 850,
                        'mixed-row cancellation exceeds window',
                    )


def edge_checks():
    for n in (2, 4, 8, 16):
        for side in ('left', 'right'):
            position = 6 * n + 1 if side == 'left' else 9 * n - 1
            bits = [int(k == position) for k in range(9 * n + 2)]
            j = n - 1 if side == 'left' else n
            row = [P([]) for _ in range(2 * n + 1)]
            for m, G in enumerate(gauss(n)):
                row[j + m] = (-1) ** m * mono(n * n - j * m) * G
            require(
                window_ok(n, 0, row) and poly_kernel_ok(n, phi_bits(n, bits), row),
                'Gaussian edge kernel and windows',
            )
            chi, level = character(n, bits, row)
            require(
                chi == (0 if side == 'left' else (-1) ** n),
                'principal character vanishing or unit',
            )
            tail = sum(
                (
                    mono(phi_bits(n, bits)[n + 1 - k]) * p
                    for k, p in enumerate(row)
                    if p
                ),
                P([]),
            )
            from arithmetic import order

            require(
                order(tail) == level + (side == 'left'), 'higher-order left-edge repair'
            )
            require(l1(row) <= 2**n and paid(n, 0, l1(row)), 'paid Gaussian heights')
            pr = Pricer(n, 0, bits)
            D = max(p.degree() for p in row if p)
            first, later, bottom = tail_certificate(n, bits, row, pr.rv(row, 3, D))
            require(first == bottom < later, 'unique lowest tail term')
            require(
                pr.native(row, 3)[2] > 0 and pr.native(row, 5)[2] < 0,
                'native-three/five edge prices',
            )
