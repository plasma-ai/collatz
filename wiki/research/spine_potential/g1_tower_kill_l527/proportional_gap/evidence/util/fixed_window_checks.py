"""Exact fixed-window identities, integral lifts and reverse contact checks."""

from __future__ import annotations

import json
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_poly, nmod_mat

from tools import Checker
from util import fixed_window_construction, fixed_window_models, reverse_pade
from util.core import bank
from util.field_descent import ONE, ZERO, inv, monomial, mul, power, project
from util.fixed_window_replay import replay_lifts
from util.reverse_pade_replay import replay_reverse
from util.weighted_source import PI, E, field_data

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def vp(value: int, prime: int) -> int:
    value = abs(int(value))
    if not value:
        return 10**9
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def field_order(value, prime: int) -> int:
    return min((vp(c.p, prime) - vp(c.q, prime) for c in value if c), default=10**9)


def reduction(value, prime: int) -> list[int]:
    normalized = value * fmpq(prime) ** -field_order(value, prime)
    return [
        int(normalized[i].p) * pow(int(normalized[i].q), -1, prime) % prime
        for i in range(20)
    ]


def check_direction_witnesses(checker: Checker) -> None:
    cases = json.loads((ASSETS / 'content_directions.json').read_text())
    canonical = {'u': [], 'A': [], 'C': []}
    selected = {}
    for case in cases:
        h, m = case['h'], case['m']
        source = field_data(h, 2, m, 3, 1)
        columns = [
            (project(mul(monomial(i), a)), project(mul(monomial(i), c)))
            for a, c in source
            for i in range(20)
        ]
        denominator = lcm(*(int(c.q) for row in columns for c in row))
        e = m * (m + 21) // 2 + 10 - 2 * h * (m + 11) + h * (2 * h + 1)
        k0, length = m + h + 1, 2 * h + 2
        exponent = k0 * (k0 - 1) // 2 - k0 * length
        lower = (
            vp(denominator, 2)
            + (26 * exponent + 275 * (k0 - length) - 200 - 3 + 19) // 20
        )
        rho = bank(3, 1, 10, lower + 256)
        reduced_a = []
        ternary = []
        for witness in case['rows']:
            u = list(map(int, witness['u']))
            us = [fmpq_poly(u[20 * j : 20 * j + 20]) for j in range(3)]
            a = sum((mul(us[j], source[j][0]) for j in range(3)), ZERO)
            c = sum((mul(us[j], source[j][1]) for j in range(3)), ZERO)
            require(
                all(project(mul(a, monomial(i))) == PI[i] * project(a) for i in E),
                'content input descent',
            )
            c1, c0 = int(denominator * project(a)), int(denominator * project(c))
            require(vp(c1, 3) >= e, 'leading multiplier divisor')
            content = gcd(c1, c0)
            odd = content >> vp(content, 2)
            pair = [c1 // odd, c0 // odd]
            value = vp((pair[0] * rho - pair[1]) % (1 << (lower + 256)), 2)
            require(lower <= value < lower + 256, 'nonzero original-bank value')
            margin = lower - sum(map(abs, pair)).bit_length()
            require(margin == witness['margin'], 'complete content margin')
            if case['guard'] == 'T' and vp(c0, 3) < e:
                ternary.append((margin, pair))
            if case['guard'] == 'R':
                require(all(field_order(v, 3) == 0 for v in us), 'unit field inputs')
                require(field_order(a, 3) == h * (2 * h + 1), 'field leading order')
                b0 = e - h * (2 * h + 1)
                require(
                    field_order(c, 3) == -b0, 'field constant has no projected gain'
                )
                if h == 6:
                    require(
                        vp(project(c).p, 3) - vp(project(c).q, 3) == witness['vpiC'],
                        'projected h6 order',
                    )
                ar, cr = reduction(a, 3), reduction(c, 3)
                canonical['u'].append([v % 3 for v in u])
                canonical['A'].append(ar)
                canonical['C'].append(cr)
                reduced_a.append(ar)
                r = monomial(26, 3)
                for z in (monomial(295, 3**11), monomial(275, 3**10)):
                    for k in (m - 2, m - 1, m):
                        node = inv(mul(power(r, k), z))
                        val = us[0] + mul(us[1], node) + mul(us[2], mul(node, node))
                        require(field_order(val, 3) == 0, 'top root is a unit')
        for x, y in combinations(reduced_a, 2):
            for k in range(20):
                z = mul(fmpq_poly(x), monomial(k))
                require(
                    not any(
                        all(int(z[i] * scalar) % 3 == y[i] for i in range(20))
                        for scalar in (1, 2)
                    ),
                    'no monomial relation in sampled rows',
                )
        if case['guard'] == 'T':
            require(bool(ternary), 'nonempty strict ternary guard')
            selected[h, m] = (lower, max(ternary, key=lambda row: row[0])[1])
        checker.check(f'h={h},m={m},{case["guard"]}: source direction witnesses', True)
    for label, rows in canonical.items():
        checker.check(
            f'{label}: twelve independent reductions modulo three',
            len(rows) == 12 and nmod_mat(rows, 3).rank() == 12,
        )
    expected = {
        (4, 20): (614, 620, 2, 66),
        (4, 21): (657, 659, 1, 58),
        (4, 22): (701, 704, 1, 48),
        (6, 28): (1082, 1085, 2, 132),
        (6, 29): (1139, 1139, 1, 128),
        (6, 30): (1196, 1200, 1, 121),
    }
    for (h, m), target in expected.items():
        k1, x = selected[h, m]
        k2, y = selected[h, m + 1]
        determinant = x[0] * y[1] - x[1] * y[0]
        k = min(k1, k2)
        require(bool(determinant), 'nonzero consecutive Casoratian')
        checker.check(
            f'h={h},m={m}: paid Casoratian quotient',
            (
                k,
                vp(determinant, 2),
                vp(determinant, 3),
                (abs(determinant) >> k).bit_length(),
            )
            == target,
        )


def run(checker: Checker) -> None:
    checker.check('rank55 conservative cone constant', 120 * 55**57 < 2**340)
    for h in (2, 4, 6, 8):
        a0 = field_data(h, 2, 4 * h + 4, 3, 1)[0][0]
        v = inv(a0)
        norm2 = sum((c * c for c in v), fmpq(0))
        nu = (
            fmpq(4, 3**10)
            * (1 + fmpq(3, 2) ** 10)
            * fmpq(9, 4) ** (2 * h)
            * fmpq(821, 1000) ** (5 * h * (h + 1) // 2)
            * fmpq(234, 1000) ** (3 * h + 3)
            / (1 - fmpq(234, 1000))
        )
        checker.check(
            f'h={h}: exact restricted-functional test',
            (1 / (nu * nu * norm2) >= 2**340) == (h >= 6),
        )
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        for m in (12, 22):
            row = fixed_window_models.boundary(2, m, a, eta)
            checker.check(
                f'a={a},eta={eta},m={m}: Laurent boundary and cancellation',
                row['boundary_actual_x_spans'] == [[-3, 0]] * 3,
            )
        h, m = 2, 16
        r = monomial(26, a)
        nodes = [
            inv(mul(power(r, m), z))
            for z in (monomial(295, a**11), monomial(275, a**10))
        ]
        multiplier = [mul(*nodes), -nodes[0] - nodes[1], ONE]
        old, new = field_data(h, 4, m, a, eta), field_data(h + 1, 2, m - 1, a, eta)
        require(
            all(
                sum((mul(multiplier[i], old[i + j][k]) for i in range(3)), ZERO)
                == new[j][k]
                for j in range(3)
                for k in range(2)
            ),
            'top root block is window shift',
        )
        row = fixed_window_construction.run(2, 12, a, eta)
        checker.check(
            f'a={a},eta={eta}: rank53 actual null kernel',
            row['null_rank'] == 53 and row['eq_rank'] == 7,
        )
        checker.check(
            f'a={a},eta={eta}: outside-2a image index',
            int(row['other_index_hex'], 16) == (3 if a == 5 else 1),
        )
    for m in (20, 32, 48, 80):
        row = fixed_window_construction.run(2, m)
        checker.check(
            f'm={m}: complete fixed-depth source and null image',
            row['null_rank'] == 53 and int(row['other_index_hex'], 16) == 1,
        )
    replay_lifts(checker)
    check_direction_witnesses(checker)
    scalar_expected = {
        12: (331, 2926, 126),
        24: (812, 4914, 420),
        48: (2347, 9574, 1440),
        80: (5553, 17207, 3696),
    }
    for m in scalar_expected:
        rows = fixed_window_models.scalar(2, m)
        checker.check(
            f'm={m}: all three fixed scalar recipes lose margin',
            all(row['negative_root'] and row['margin'] < 0 for row in rows),
        )
        checker.check(
            f'm={m}: scalar recipe exact value and full height',
            (rows[0]['V'], rows[0]['H'], rows[0]['v_a_leading']) == scalar_expected[m],
        )
    replay_reverse(checker)
    cases = [
        (40, 8, 8, False, -11),
        (80, 16, 16, False, -712),
        (120, 24, 24, False, -2856),
        (80, 8, 8, False, -324),
        (80, 8, 16, False, -223),
        (80, 16, 8, False, -1402),
        (40, 8, 7, True, -116),
        (80, 16, 15, True, -692),
        (120, 24, 23, True, -2019),
        (40, 4, 3, True, -176),
        (60, 4, 3, True, -445),
        (80, 4, 3, True, -826),
    ]
    diagonal_profile = {8: (380, 259, 1), 16: (2988, 1594, 1), 24: (13185, 4894, 66)}
    shared_profile = {8: (105, 6), 16: (599, 5), 24: (1982, 125)}
    for m, q, p, shared, margin in cases:
        profile = m == 5 * q and q in diagonal_profile and (p == q or shared)
        row = reverse_pade.run(m, q, p=p, shared=shared, profile=profile)
        checker.check(
            f'm={m},p={p},q={q},shared={shared}: full paid contact margin',
            row['margin'] == margin,
        )
        if q == 4 and shared:
            checker.check(
                f'm={m}: singular normalization repaired', row['used_nullspace']
            )
        if profile:
            prof = row['cofactor_profile']
            if shared:
                measured = prof['primitive_cofactor_bits'], prof['other_content_bits']
                target = shared_profile[q]
            else:
                measured = (
                    prof['raw_cofactor_bits'],
                    prof['primitive_cofactor_bits'],
                    prof['other_content_bits'],
                )
                target = diagonal_profile[q]
            checker.check(
                f'q={q},shared={shared}: complete cofactor content', measured == target
            )
