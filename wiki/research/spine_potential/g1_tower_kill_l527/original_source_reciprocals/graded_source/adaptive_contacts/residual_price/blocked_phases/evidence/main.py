"""Exact controls for complete block transitions and changed value characters.

Run from the repository root with:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/main.py

Scope: the inputs in assets/inputs.json, literal sources explicitly constructed
below, and the stated nonliteral C=2 series. The general identities and the
infinite reset family have separate proofs. Integer HNF and rational Gram
calculations use python-flint. Every check survives Python -O. Witnesses are
verified against reconstructed complete kernels; no cached success is consumed.
The full replay normally finishes within two minutes.
The C63 lower bound uses one exact dual witness, not an unbounded search or a
claim that a numerical closest-vector search finished. No H1 estimate is tested.
"""

import importlib
import json
import sys
import types
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser
from util.boundary import shift, whole_powers
from util.division import divide_actual
from util.exact import (
    Module,
    apply,
    ev,
    hnf_rows,
    kernel,
    norm_C,
    odd_sat,
    pmul,
    ppow,
    source,
    split,
    v2,
)
from util.lattice import babai, lift_of, lll
from util.metric import metric_case
from util.modular import modular_kernel, value_section
from util.phase import phase
from util.projection import transition
from util.residual import block

sys.set_int_max_str_digits(0)
INPUTS = json.loads((Path(__file__).parent / 'assets/inputs.json').read_text())


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def retained_helpers():
    """Load the existing frame and cycle checks under an isolated package name."""
    name = '_complete_block_retained_helpers'
    package = types.ModuleType(name)
    package.__path__ = [str(Path(__file__).parents[2] / 'evidence/util')]
    sys.modules[name] = package
    return (
        importlib.import_module(name + '.frames'),
        importlib.import_module(name + '.root_division'),
    )


def reconstruct(mod, n0, n1, rows):
    old = mod.kernel_at(n0)
    residual = apply(rows, old)
    coordinates = kernel(list(map(list, zip(*residual))), len(old))
    result = [
        [sum(t[i] * old[i][j] for i in range(len(old))) for j in range(len(mod.cols))]
        for t in coordinates
    ]
    require(hnf_rows(result) == hnf_rows(mod.kernel_at(n1)), 'complete block kernel')


def block_checks():
    frames, _ = retained_helpers()
    for x, n0, n1, expected_cap, missing, frame_w, full_w in [
        (11417944064, 5, 8, 2, 75, 71, 50),
        (11417944064, 5, 16, 4, 85, 99, 79),
        (62, 20, 64, 13, 7, 89, 88),
    ]:
        c = source(x, n1 + 2)
        powers = whole_powers(c, 4, n0, n1)
        require(powers == ppow(c, 4, n1), 'all Taylor powers, including old head')
        direct = frames.frame(c, n1, 3)
        original = frames.powers
        try:
            frames.powers = lambda cc, N: powers
            compressed = frames.frame(c, n1, 3)
        finally:
            frames.powers = original
        require(direct == compressed, 'every pivot, discrepancy, content and cap')
        D = max(direct['row_degrees'])
        require(D == expected_cap, 'final frame cap')
        mod = Module('F', c, 3, 4, [D] * 5, x + 1)
        rows = [
            [powers[j][l - h] if l >= h else 0 for j, h in mod.cols]
            for l in range(n0, n1)
        ]
        reconstruct(mod, n0, n1, rows)
        lifts = [
            [row[j][h] if h < len(row[j]) else 0 for j, h in mod.cols]
            for row in direct['coefficient_rows']
        ]
        frame = odd_sat([mod.E(v) for v in lifts])
        full = odd_sat(split(mod, mod.kernel_at(n1))[0])
        require(
            v2(int(fmpz_mat(frame).det())) - v2(int(fmpz_mat(full).det())) == missing,
            'missing binary saturation index',
        )
        require(v2(gcd(*(ev(J, x + 1) for J in frame))) == frame_w, 'frame value ideal')
        require(
            v2(gcd(*(ev(J, x + 1) for J in full))) == full_w, 'complete value ideal'
        )
    c = source(63, 15)
    require(
        c[6] == 7 and ppow(c, 2, 15)[2][12] == 49,
        'quadratic term missed by an unrestricted linear reset formula',
    )
    require(whole_powers(c, 4, 1, 15) == ppow(c, 4, 15), 'quadratic repair')
    c = source(62, 66)
    mod = Module('G', c, 3, 6, [6 + j for j in range(7)], 63)
    cp = list(c)
    cp[0] += 1
    powers = whole_powers(cp, 6, 63, 64)
    factors = ppow([1, -1] + [0] * 62, 6, 64)
    columns = [pmul(factors[6 - j], powers[j], 64) for j in range(7)]
    rows = [
        [columns[j][l - h] if l >= h else 0 for j, h in mod.cols] for l in range(63, 64)
    ]
    reconstruct(mod, 63, 64, rows)
    for N, rank in [(63, 7), (64, 6)]:
        image, _, zero = split(mod, mod.kernel_at(N))
        require(len(image) == rank and not zero, 'C63 complete image rank and fiber')
        require(gcd(*(ev(J, 63) for J in image)) == 2**87, 'unchanged C63 value ideal')


def cap_checks():
    for x, caps, n0, n1 in [
        (3, [2, 2], 1, 3),
        (27, [5] * 5, 19, 24),
        (11417944064, [3] * 5, 5, 8),
        (62, [13] * 5, 20, 28),
    ]:
        mod = Module('F', source(x, n1 + 2), 3, len(caps) - 1, caps, x + 1)
        low = Module('F', mod.c, 3, mod.d, [b - 1 for b in caps], x + 1)
        old, new = mod.kernel_at(n0), mod.kernel_at(n1)
        lower = low.kernel_at(n0)
        pos = {c: i for i, c in enumerate(mod.cols)}
        multiplied = []
        for v in lower:
            out = [0] * len(mod.cols)
            for a, (j, h) in zip(v, low.cols):
                out[pos[j, h]] -= 2 * a
                out[pos[j, h + 1]] += 3 * a
            multiplied.append(out)
        require(
            hnf_rows(multiplied) == hnf_rows(split(mod, old)[2]),
            'full zero-image fiber',
        )
        R = hnf_rows(apply(mod.rows(n0, n1), old))
        Rminus = hnf_rows(apply(low.rows(n0, n1), lower))
        actual = hnf_rows(apply(mod.rows(n0, n1), multiplied))
        predicted = hnf_rows(
            [
                [-2 * r[0]] + [3 * r[i - 1] - 2 * r[i] for i in range(1, len(r))]
                for r in Rminus
            ]
        )
        require(actual == predicted, 'complete residual difference transport')
        I0, I1 = split(mod, old)[0], split(mod, new)[0]
        require(len(I0) - len(I1) == len(R) - len(Rminus), 'image rank loss')
        if x == 3:
            require(
                hnf_rows(I0) == hnf_rows([[2, 0], [0, 1]]), 'odd-factor incoming image'
            )
            require(
                hnf_rows(I1) == hnf_rows([[-28, -9], [0, 2]]),
                'odd-factor outgoing image',
            )
            require(
                abs(int(fmpz_mat(I1).det())) == 28 * abs(int(fmpz_mat(I0).det())),
                'raw image index includes the odd factor seven',
            )
    require(
        min(abs(3 + 6 * t) + abs(-2 - 6 * t) for t in range(-2, 3)) == 5,
        'cap-one fiber minimum',
    )
    require(Q(1) + Q(3, 2) < 5, 'inverse bound cannot be used as a forward bound')


def head_checks():
    for record in INPUTS['heads']:
        x, p, k, caps, s = (record[key] for key in ['x', 'p', 'k', 'caps', 's'])
        n0, n1 = record['block']
        C = (p - 2) * x + 1
        mod = Module('F', source(x, n1 + 2, p), p, k, caps, C)
        low = Module('F', mod.c, p, k, [b - s for b in caps], C)
        K = mod.kernel_at(n1)
        head = [i for i, (j, h) in enumerate(mod.cols) if h < s]
        projection = [[v[i] for i in head] for v in K]
        coords = kernel(list(map(list, zip(*projection))), len(K))
        direct = [
            [sum(t[i] * K[i][j] for i in range(len(K))) for j in range(len(mod.cols))]
            for t in coords
        ]
        after = [shift(mod, low, v, s) for v in low.kernel_at(n1 - s)]
        before = [shift(mod, low, v, s) for v in low.kernel_at(n0 - s)]
        require(hnf_rows(direct) == hnf_rows(after), 'strengthened head kernel')
        G = gcd(*(ev(mod.E(v), C) for v in after))
        require(
            G == record['boundary_kernel_value_generator'], 'head character modulus'
        )
        v, reduced = record['coefficient_lift'], record['reduced_coefficient_lift']
        for lift in [v, reduced]:
            require(
                not any(apply(mod.rows(0, n1), [lift])[0]), 'complete selected contact'
            )
            require(
                [lift[i] for i in head] == record['chosen_head'],
                'selected head unchanged',
            )
            require(ev(mod.E(lift), C) % G != 0, 'nonzero value character')
        require(mod.E(reduced) == record['reduced_J'], 'changed original class witness')
        require(
            (ev(mod.E(reduced), C) - ev(mod.E(v), C)) % G == 0,
            'head-fiber value preservation',
        )
        pos = {c: i for i, c in enumerate(mod.cols)}
        tail = [v[pos[j, h + s]] for j, h in low.cols]
        headv = [a if h < s else 0 for a, (j, h) in zip(v, mod.cols)]
        rhs = apply(mod.rows(0, n1), [headv])[0]
        require(
            not any(rhs[:s])
            and apply(low.rows(0, n1 - s), [tail])[0] == [-a for a in rhs[s:]],
            'complete inhomogeneous lower-order problem',
        )
        for Z in [before, after]:
            ph = phase(mod, v, Z)
            B = ph['weighted_basis']
            lower = [[r[pos[j, h + s]] // 2**s for j, h in low.cols] for r in B]
            require(
                all(r[pos[j, h + s]] % 2**s == 0 for r in B for j, h in low.cols),
                'tail weight scaling',
            )
            gl = fmpz_mat(lower) * fmpz_mat(lower).transpose()
            require(fmpz_mat(ph['Gram']) == 4**s * gl, 'complete Gram scaling')
            target = [a * w for a, w in zip(tail, low.weights())]
            rr = fmpq_mat([[sum(a * b for a, b in zip(r, target)) for r in lower]])
            theta = rr * fmpq_mat(gl).inv()
            require(
                all(
                    (
                        Q(ph['a_mod_D'][i], ph['D'])
                        - Q(int(theta[0, i].numerator), int(theta[0, i].denominator))
                    ).denominator
                    == 1
                    for i in range(len(lower))
                ),
                'complete adjugate phase scaling',
            )
        survival = 2 if C == 28 else 20
        weighted = [a * w for a, w in zip(v, mod.weights())]
        initial = sum(abs(a) for a in babai(weighted, ph['weighted_basis']))
        for h in range(survival + 1):
            require(
                ((2**h * ev(mod.E(v), C)) % G != 0) == (h < survival),
                'finite dyadic lifetime of the selected head character',
            )
            if h < survival:
                candidate = babai([2**h * a for a in weighted], ph['weighted_basis'])
                require(
                    sum(abs(a) for a in candidate) == 2**h * initial,
                    'tested dyadic rounding does not improve normalized price',
                )
        if C == 28:
            cost = sum(abs(a * w) for a, w in zip(reduced, mod.weights()))
            require(cost == 25549355520 and cost < 2**35, 'changed-class upper price')
            fixed = [53587648, 1913844, 68349, 2441, 88]
            image, lifts, zero = split(mod, K)
            den, lift = lift_of(fixed, image, lifts)
            require(
                den == 1 and len(zero) == 1 and ev(fixed, C) == 2**28, 'fixed section'
            )
            ph = phase(mod, lift, zero)
            exact = Q(*ph['perp_squared']) + Q(*ph['dual_lower_squared'])
            require(
                exact == ph['Babai_squared'] and exact > 2**128,
                'every lift of the fixed section costs more than 2^64',
            )


def parity_checks():
    for kind, x, p, k, caps, n0, n1 in [
        ('F', 27, 3, 4, [5] * 5, 19, 24),
        ('F', 11417944064, 3, 4, [3] * 5, 5, 8),
        ('G', 62, 3, 6, [6 + j for j in range(7)], 63, 64),
        ('F', 7, 3, 4, [5] * 5, 12, 14),
        ('F', 94208, 5, 4, [5] * 5, 12, 15),
    ]:
        C = (p - 2) * x + 1
        mod = Module(kind, source(x, n1 + 2, p), p, k, caps, C)
        transition(mod, n0, n1)
        for N in [n0, n1]:
            K = mod.kernel_at(N)
            vals = [ev(mod.E(v), C) for v in K]
            delta = gcd(*vals)
            if not delta:
                continue
            L = modular_kernel(K, vals, 2 * delta)
            u = value_section(K, vals)
            ph = phase(mod, u, L)
            require(
                ph['perp_squared'] == [0, 1],
                'full modular fiber has no perpendicular term',
            )
            require(
                all((2 * a) % ph['D'] == 0 for a in ph['a_mod_D'])
                and any(ph['a_mod_D']),
                'complete phase has order exactly two',
            )
    mod = Module('G', source(62, 66), 3, 6, [6 + j for j in range(7)], 63)
    old = INPUTS['C63_before_parity_lift']
    require(not any(apply(mod.rows(0, 63), [old])[0]), 'C63 incoming witness contact')
    require(ev(mod.E(old), 63) % (2**88) == 2**87, 'C63 incoming witness parity')
    upper = sum(abs(a * w) for a, w in zip(old, mod.weights()))
    cert = INPUTS['C63_after_dual']
    y = [Q(a, cert['denominator']) for a in cert['numerators']]
    K = mod.kernel_at(64)
    B = [[a * w for a, w in zip(v, mod.weights())] for v in K]
    delta = gcd(*(ev(mod.E(v), 63) for v in K))
    require(delta == 2**87, 'C63 outgoing value generator')
    for v, b in zip(K, B):
        require(
            (
                sum(a * t for a, t in zip(y, b)) - Q(ev(mod.E(v), 63), 2 * delta)
            ).denominator
            == 1,
            'dual witness has parity phase on every complete kernel generator',
        )
    norm2 = sum(a * a for a in y)
    lower2 = 1 / (4 * norm2)
    require(lower2 > 2**276 and upper < 2**128, 'exact C63 absolute price bounds')
    require(
        lower2 > 2**22 * upper**2,
        'full odd-value minimum increases by more than eleven bits',
    )


def reset_checks():
    a = 2**20
    c = [a - 1, a, 0, 0, 2 * a, 0, 0, 28 * a]
    require(not Module('F', c, 3, 1, [3, 3], 1).kernel_at(8), 'no linear contact')
    determinant = fmpz_mat(
        [[2 * a, 0, 0, a], [0, 2 * a, 0, 0], [0, 0, 2 * a, 0], [28 * a, 0, 0, 2 * a]]
    ).det()
    require(int(determinant) == -96 * a**4, 'linear subsystem determinant')
    S = [
        0,
        a * (a - 1) // 2,
        a * a // 2,
        (a - 1) ** 2,
        0,
        -a // 2,
        0,
        -2 * (a - 1),
        0,
        0,
        0,
        1,
    ] + [0] * 8
    J = [23 * a * a - 25 * a + 8, 25 * a - 16, 8, 0, 0]
    baseC = a * ((2**13 - 101) // 3) + 1
    mod = Module('F', c, 3, 4, [3] * 5, baseC)
    require(
        not any(apply(mod.rows(0, 8), [S])[0]) and mod.E(S) == J,
        'explicit quadratic contact',
    )
    images, lifts, _ = split(mod, mod.kernel_at(8))
    constant = [2**49, 0, 0, 0, 0]
    constant_den, constant_lift = lift_of(constant, images, lifts)
    require(
        constant_den == 1 and mod.E(constant_lift) == constant,
        'constant 2^49 has an integral lift, excluding all odd value factors',
    )
    require(gcd(*(ev(t, baseC) for t in images)) == 2**49, 'base value ideal')
    require(
        all(
            sum(j * t[j] * baseC ** (j - 1) for j in range(1, 5)) % 2**16 == 0
            for t in images
        ),
        'uniform value-ideal derivative divisibility',
    )
    full = odd_sat(images)
    coords = kernel([[t[j] for t in full] for j in range(2, 5)], len(full))
    affine = [
        [sum(u[i] * full[i][j] for i in range(len(full))) for j in range(2)]
        for u in coords
    ]
    b = 649 * a + 1
    require(
        hnf_rows(affine) == hnf_rows([[-(2**18) * b, 2**18], [2**49, 0]]),
        'full affine image intersection',
    )
    affJ = [-(2**18) * b, 2**18, 0, 0, 0]
    den, lift = lift_of(affJ, images, lifts)
    require(den == 1 and mod.E(lift) == affJ, 'integral affine witness')
    for d in INPUTS['reset_family_d']:
        x = a * ((2 ** (d + 5) - 101) // 3)
        C = x + 1
        require(source(x, 10)[:8] == c, 'literal reset family prefix')
        require((C - baseC) % 2**33 == 0, 'fixed value congruence')
        prefix = sum(Q(c[i]) * Q(2, 3) ** i for i in range(5))
        require(
            Q(c[7]) * Q(2, 3) ** 7 / (C + prefix) == Q(112, 729 * 2**d - 2160),
            'relative reset mass',
        )
        m = (2 ** (2 * d + 4) - 1541 * 2 ** (d - 4) + 145) // 9
        require(
            ev(J, C) == 2**49 * m and m % 2 == 1 and gcd(*J) == 8, 'exact odd quotient'
        )
        modC = Module('F', c, 3, 4, [3] * 5, C)
        require(
            ev(J, C) == sum(abs(t * w) for t, w in zip(S, modC.weights())),
            'exact coefficient price',
        )
        require(
            C >= 8 * a and ev(J, C) < 12 * C * C and ev(J, C) < 8 * C**3,
            'global minimizer degree bounds',
        )
        require(
            gcd(*(ev(t, C) for t in images)) == 2**49,
            'whole value ideal at family input',
        )
        bound = 2**18 * (C + b)
        require(
            bound < C * C and C + b < 2 * C and 2 * b < 2**31, 'affine minimum ball'
        )
        require(
            norm_C(affJ, C) == bound
            and ev(affJ, C) == 2**49 * ((2 ** (d - 6) - 1) // 3),
            'original-image witness',
        )
        require(C + b > 2**31, 'original primitive margin remains negative')


def failure_and_model_checks():
    mod = Module('F', source(27, 32), 3, 4, [11, 10, 10, 10, 10], 28)
    lift = INPUTS['C28_division_lift']
    require(not any(apply(mod.rows(0, 24), [lift])[0]), 'root-division input contact')
    require(mod.E(lift) == [672, 1488, -54, 0, 0], 'root-division original polynomial')
    divided = divide_actual(lift, mod)
    require(
        divided['A_contact_order'] == 1 and divided['mixed_contact_order'] == 24,
        'ordinary contact descent fails while mixed contact survives',
    )
    require(
        divided['divided_image'] == [24, 54, 0, 0] and divided['divided_value'] == 1536,
        'root division loses the proposed conductor',
    )
    mod = Module('F', source(1, 4), 3, 2, [1, 1, 0], 2)
    S = [0, -1, 1, -1, 1]
    require(
        not any(apply(mod.rows(0, 2), [S])[0]) and mod.E(S) == [-2, -1, 3],
        'actual prefix product',
    )
    require(
        norm_C(mod.E(S), 2) == 16 and norm_C([2, 3], 2) * norm_C([1, -1], 2) == 24,
        'prefix product norm is not multiplicative',
    )
    _, roots = retained_helpers()
    roots.seed_seven_unit_quotient()
    controls = roots.rational_controls()
    require(
        controls['seed_seven_U'] == '-356/81' and controls['quinary_U'] == '-100/7',
        'cycle quotients',
    )
    require(
        Q(9 * (7 - 7), 4096) == 0 and Q(9 * (8 - 7), 4096) != 0,
        'fixed seed-seven Delta',
    )
    signed = Module('F', source(-5, 20), 3, 4, [5] * 5, -4)
    require(
        all(ev(signed.E(v), -4) == 0 for v in signed.kernel_at(14)),
        'signed ternary roots retained',
    )
    c, u = [0], [1]
    for n in range(1, 51):
        c.append(u[-1] % 2)
        u.append((3 * u[-1] + c[-1]) // 2)
        partial = 2 + sum(Q(c[i]) * Q(2, 3) ** i for i in range(1, n + 1))
        require(
            partial == 2 * u[n] * Q(2, 3) ** n and 2 <= partial <= 4,
            'fixed-C telescope',
        )
    require(c[1:4] == [1, 0, 1], 'explicit violation of the cumulative-even source law')
    for N, expected in [(12, 12), (24, 25), (40, 44)]:
        mod = Module('F', c, 3, 4, [2 * N // 5] * 5, 2)
        K = mod.kernel_at(N)
        weights = mod.weights()
        rows = lll([[a * w for a, w in zip(v, weights)] for v in K])
        cheap = 0
        for row in rows:
            require(
                all(a % w == 0 for a, w in zip(row, weights)),
                'integer weighted contact',
            )
            v = [a // w for a, w in zip(row, weights)]
            J = mod.E(v)
            require(ev(J, 2) % 2**N == 0, 'formal model contact divisibility')
            if sum(abs(a) for a in row) < 2**N:
                require(any(J) and ev(J, 2) == 0, 'cheap formal contacts are captured')
                cheap += 1
        require(
            cheap == expected and len(K) == expected + 1,
            'finite nonliteral control counts',
        )


def auxiliary_repair_checks():
    for x, caps, n0, n1, ranks, cap_bits, value_gain in [
        (11417944064, [2] * 5, 5, 8, [3, 3], 62, 24),
        (11417944064, [3] * 5, 5, 8, [3, 3], 38, 23),
        (11417944064, [5] * 5, 5, 8, [3, 3], 21, 24),
        (27, [11, 10, 10, 10, 10], 19, 24, [5, 5], 1, 6),
        (62, [13, 12, 12, 12, 12], 22, 28, [6, 6], 2, 8),
        (62, [5] * 5, 20, 28, [8, 5], None, 15),
    ]:
        row = block('finite cap control', x, 3, 4, caps, n0, n1)
        require(
            row['residual_ranks'] == ranks and row['W'][1] - row['W'][0] == value_gain,
            'complete cap-step and value comparison',
        )
        if cap_bits is not None:
            require(row['cap_ratio'][0] == cap_bits, 'binary cap-step quotient')
    row = metric_case('complete reset point', 11417944064, 3, [3] * 5, 8)
    point = Q(*row['point_squared'])
    lower = Q(*row['radius_lower_squared'])
    upper = Q(*row['radius_upper_squared'])
    require(
        point < 2**140 and lower > 2**274 and upper < 2**276,
        'particular lower-cap point versus whole covering radius',
    )
    require(
        lower > 2**134 * point,
        'covering radius is more than 67 bits dearer than the point',
    )
    for x, caps, N, first, order in [
        (27, [11, 10, 10, 10, 10], 24, 7, 2),
        (62, [13, 12, 12, 12, 12], 28, 9, 6),
    ]:
        mod = Module('F', source(x, N + 2), 3, 4, caps, x + 1)
        delta = gcd(*(ev(mod.E(v), x + 1) for v in mod.kernel_at(N)))
        for s in range(1, first + 1):
            low = Module('F', mod.c, 3, 4, [b - s for b in caps], x + 1)
            G = 2**s * gcd(*(ev(low.E(v), x + 1) for v in low.kernel_at(N - s)))
            require(
                G // delta == (1 if s < first else order),
                'first nonzero full head character',
            )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, job in [
        ('whole blocks, complete kernels and retained frame contents', block_checks),
        ('cap recursion, complete residuals and odd quotient', cap_checks),
        ('strengthened head fibers and changed original class', head_checks),
        ('full parity phases, dual projection and C63 price jump', parity_checks),
        ('literal reset family and both complete minima', reset_checks),
        (
            'failed repairs, cycle controls and fixed positive nonliteral source',
            failure_and_model_checks,
        ),
        (
            'cap comparisons, pointwise radius repair and variable head widths',
            auxiliary_repair_checks,
        ),
    ]:
        try:
            job()
        except Exception as exc:
            checker.check(label, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(label, True)
        sys.stdout.flush()
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
