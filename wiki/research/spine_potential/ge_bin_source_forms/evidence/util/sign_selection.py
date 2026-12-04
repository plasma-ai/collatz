"""Exact witnesses for rank supply, failed sign cones, and positive tails.

Called by the owner's main.py. Discovery searches are not rerun. All checks
use integers or rational arithmetic and retain each complete finite source.
"""

from __future__ import annotations

import itertools
import json
from collections.abc import Sequence
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from flint import fmpq_mat, fmpz_mat

from tools import Checker

CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parents[1]
P, Q, R = 243, 128, 115
RHO = F(P, Q)
BETA = F(3, 2)


def require(name: str, condition: bool) -> None:
    """Record an optimization-safe obligation and stop on failure."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def bits(word: str) -> list[int]:
    """Decode a nonempty literal binary input."""
    require('nonempty binary word', bool(word) and set(word) <= {'0', '1'})
    return [int(x) for x in word]


def dot(a: Sequence[int | F], b: Sequence[int | F]) -> int | F:
    """Pair a vector with the initial entries of another vector."""
    require('dot product has enough entries', len(a) <= len(b))
    return sum(x * b[i] for i, x in enumerate(a))


def tails(c: Sequence[int], beta: F) -> list[F]:
    """Compute all weighted polynomial tails by exact recurrence."""
    result = [F(0)] * len(c)
    value = F(0)
    for j in reversed(range(len(c))):
        value = c[j] + beta * value
        result[j] = value
    return result


def orbit(
    y0: int, w: Sequence[int], p: int = P, sign: int = 1, coset: int = 106
) -> list[int]:
    """Replay the full unchanged ordinary source and its literal digits."""
    r = p - Q
    require('positive fixed source in stated coset', y0 > 0 and y0 % r == coset)
    ys = [y0]
    for e in w:
        num = p * ys[-1] + sign * r * e
        require('literal transition integral', e in (0, 1) and num % Q == 0)
        ys.append(num // Q)
    require(
        'all source states positive and in coset',
        all(y > 0 and y % r == coset for y in ys),
    )
    return ys


def realizer(w: Sequence[int]) -> int:
    """Construct the least positive coset-106 realizer of a finite word."""
    mod = Q ** len(w)
    numerator = sum(e * P ** (len(w) - j - 1) * Q**j for j, e in enumerate(w))
    residue = -R * numerator * pow(P, -len(w), mod) % mod
    return residue + mod * ((106 - residue) * pow(mod, -1, R) % R)


def fits(c: Sequence[int], w: Sequence[int], s: int) -> bool:
    """Check every specified residual equation within the input horizon."""
    require('fit stays inside literal word', len(c) + s - 1 <= len(w))
    return all(dot(c, w[j:]) == 0 for j in range(s))


def check_form(
    c: Sequence[int], w: Sequence[int], ys: Sequence[int], s: int, p: int = P
) -> None:
    """Check sign, precision and full source price of an integer form."""
    require(
        'actual form coefficients are nonzero integers',
        any(c) and all(type(x) is int for x in c),
    )
    require('actual residual fit', fits(c, w, s))
    require('positive tail certificate', min(tails(c, BETA)) >= 0)
    rho = F(p, Q)
    pr = tails(c, rho)[0]
    value = dot(c, ys)
    e = max(sum(max(x, 0) for x in c), sum(max(-x, 0) for x in c))
    require(
        'positive evaluation and integer precision',
        pr > 0 and value > 0 and value % Q**s == 0,
    )
    cn = F(ys[-1]) / rho ** len(w)
    require(
        'sharpened terminal shadow with complete source',
        abs(value - cn * pr) < e / rho**s,
    )
    threshold = (Q**s - e / rho**s) / pr
    require('finite source is not falsely excluded', threshold < ys[0] + 1)


def kernel(w: Sequence[int], s: int, d: int) -> fmpz_mat:
    """Construct a saturated integer kernel with a checked unimodular map."""
    a = fmpz_mat([[w[i + j] for i in range(d + 1)] for j in range(s)])
    h, u = a.transpose().hnf(transform=True)
    require(
        'exact unimodular kernel transformation',
        h == u * a.transpose() and abs(int(u.det())) == 1,
    )
    rows = [
        [int(u[i, j]) for j in range(u.ncols())]
        for i in range(h.nrows())
        if all(h[i, j] == 0 for j in range(h.ncols()))
    ]
    result = fmpz_mat(rows)
    require(
        'full saturated kernel',
        result.nrows() == d + 1 - a.rank()
        and result * a.transpose() == fmpz_mat(result.nrows(), s),
    )
    return result


def determinant(w: Sequence[int], s: int) -> int:
    """Compute a leading binary Hankel determinant exactly."""
    return int(fmpz_mat([[w[i + j] for j in range(s)] for i in range(s)]).det())


def check_rank(data: dict[str, Any]) -> None:
    """Distinguish rational rank from integer onto-ness on finite inputs."""
    counts = [0, 0, 0]
    for w in itertools.product((0, 1), repeat=9):
        h = fmpz_mat([[w[i + j] for i in range(5)] for j in range(4)])
        full = h.rank() == 4
        snf = h.snf()
        onto = all(snf[i, i] == 1 for i in range(4))
        counts[0] += full
        counts[1] += onto
        counts[2] += full and not onto
        if full:
            ys = orbit(realizer(w), w)
            k = kernel(w, 3, 5)
            vals = [
                dot([int(k[i, j]) for j in range(k.ncols())], ys)
                for i in range(k.nrows())
            ]
            require(
                'rational rank supplies basis nonvanishing',
                any(vals) and all(v % Q**3 == 0 for v in vals),
            )
    require('complete rational rank versus onto counts', counts == [420, 376, 44])
    row = data['rank_witness']
    w = bits(row['word'])
    ys = orbit(int(row['y0']), w)
    h = fmpz_mat([[w[i + j] for i in range(5)] for j in range(4)]).snf()
    require(
        'retained nononto Smith diagonal',
        [int(h[i, i]) for i in range(4)] == row['smith'] == [1, 1, 1, 2],
    )
    for c, value in zip(row['basis'], row['Y'], strict=True):
        require(
            'retained rank witness', fits(c, w, 3) and dot(c, ys) == int(value) != 0
        )

    w = [1, 0, 0, 0, 0, 0]
    for j in range(180):
        w.append(w[j] ^ w[j + 1])
    require(
        'binary recurrence period',
        all(w[i] == w[i + 63] for i in range(123))
        and all(w[:6] != w[j : j + 6] for j in range(1, 63)),
    )
    for s in (8, 12, 16, 20):
        h = fmpz_mat([[w[i + j] for i in range(2 * s)] for j in range(s + 1)])
        snf = h.snf()
        require(
            'unique windows do not force integral onto',
            len({tuple(w[i : i + s]) for i in range(2 * s + 1)}) == 2 * s + 1
            and h.rank() == s + 1
            and any(snf[i, i] == 2 for i in range(s + 1)),
        )


def check_normal_jumps() -> None:
    """Replay every supported first normal jump at length twelve."""
    checked = 0
    for w in itertools.product((0, 1), repeat=12):
        if 1 not in w:
            continue
        r = w.index(1) + 1
        if 2 * r > len(w):
            continue
        h = fmpq_mat([[w[i + j] for j in range(r)] for i in range(r)])
        coeff = h.inv() * fmpq_mat([[w[r + i]] for i in range(r)])
        a = [F(str(coeff[i, 0])) for i in range(r)]
        for k in range(len(w) - r):
            e = F(w[k + r]) - dot(a, w[k:])
            if not e:
                continue
            require('first discrepancy after fitted rows', k >= r)
            m, b = k + 1, k + 1 - r
            if 2 * m - 1 <= len(w):
                expect = (-1) ** (b * (b - 1) // 2) * determinant(w, r) * e**b
                require(
                    'next normal determinant identity', determinant(w, m) == expect != 0
                )
                require(
                    'intermediate determinants vanish',
                    all(determinant(w, j) == 0 for j in range(r + 1, m)),
                )
                checked += 1
            break
    require('complete supported first jumps at length twelve', checked == 3748)


def check_separators(data: dict[str, Any]) -> None:
    """Check exact cone counterexamples and their positive-form repairs."""
    row = data['all_order_counterexample']
    w, s, d = bits(row['word']), row['s'], row['d']
    require(
        'normal all-order witness with unique windows',
        determinant(w, s) == 1
        and len({tuple(w[i : i + s]) for i in range(d + 1)}) == d + 1,
    )
    f = [dot(row['separator'], w[i:]) for i in range(d + 1)]
    margins = []
    for _ in range(d):
        f = [f[i + 1] - f[i] for i in range(len(f) - 1)]
        margins.append(min(f))
    require(
        'common strict separator for every allowed order',
        margins == row['minimum_margins'] and min(margins) > 0,
    )
    c = data['primitive_tail_form']['P']
    cert = data['primitive_tail_form']
    expanded = [cert['state_coefficient']] + [0] * (len(c) - 1)
    for i, a in enumerate(cert['slope_coefficients']):
        expanded[i] -= 3 * a
        expanded[i + 1] += 2 * a
    require(
        'rational sign identity for unchanged integer polynomial',
        expanded == [cert['sign_identity_scale'] * x for x in c],
    )
    for item in data['source_controls']:
        ys = orbit(int(item['y0']), w, item['p'], item['forcing_sign'], item['coset'])
        check_form(c, w, ys, s, item['p'])
        require('retained map value', dot(c, ys) == int(item['Y']))
        require(
            'positive lower-slope increments on full source',
            all(2 * ys[i + 1] - 3 * ys[i] > 0 for i in range(len(w))),
        )
    require(
        'paid ratio distinguishes multipliers', RHO**2 / 4 < 1 and F(3125, Q) ** 2 > Q
    )
    for value, digit in ((0, 0), (-1, 1)):
        require(
            'constant controls retained',
            Q * value == P * value + R * digit
            and fits(c, [digit] * 15, 5)
            and dot(c, [value] * 16) == 0,
        )

    row = data['short_degree_cone_counterexample']
    w, s, d = bits(row['word']), row['s'], row['d']
    f = [dot(row['weights'], w[i:]) for i in range(d + 1)]
    require(
        'normal short-degree witness with unique windows',
        determinant(w, s) == 1
        and len({tuple(w[i : i + s]) for i in range(d + 1)}) == d + 1,
    )
    require(
        'strict separator of full ratio-tail cone',
        f == row['values']
        and min(f) > 0
        and min(Q * f[i + 1] - P * f[i] for i in range(d)) == 905,
    )
    orbit(int(row['full_source']), w)

    row = data['inverse_bound_counterexample']
    w, s = bits(row['word']), row['s']
    a = [F(int(x), int(y)) for x, y in row['weights']]
    f = [dot(a, w[i:]) for i in range(s)]
    vertex = [F(0) if j < row['t'] else BETA ** (j - s + 1) for j in range(s)]
    require(
        'exact inverse-bound witness',
        determinant(w, s) == 1
        and f == vertex
        and sum(max(F(0), x) for x in a) == F(826, 27) > BETA ** (s + 1),
    )

    row = data['first_difference_counterexample']
    w, s, d = bits(row['word']), row['s'], row['d']
    f = [dot(row['weights'], w[i:]) for i in range(d + 1)]
    require(
        'long strict first-difference separator',
        len(w) == 186
        and min(f[i + 1] - f[i] for i in range(d)) == row['min_margin'] == 10,
    )
    for row in data['difference_repairs']:
        w = bits(row['word'])
        ys = orbit(int(row['y0']), w)
        c, a = row['P'], row['Q']
        expanded = [0] * (len(a) + 2)
        for i, x in enumerate(a):
            expanded[i] += x
            expanded[i + 1] -= 2 * x
            expanded[i + 2] += x
        require(
            'second-difference repair has nonnegative generator',
            min(a) >= 0 and expanded == c,
        )
        require(
            'second-difference positive fit on unchanged full source',
            fits(c, w, row['s'])
            and dot(c, ys) == int(row['Y']) > 0
            and int(row['Y']) % Q ** row['s'] == 0,
        )


def check_basis_adversaries(data: dict[str, Any]) -> None:
    """Check intrinsic dual lower bounds and cheap useful positive forms."""
    for row in data['basis_adversaries']:
        w, s, d = bits(row['word']), row['s'], row['d']
        dual = [F(x) for x in row['dual']]
        require(
            'anti-block word construction',
            len(w) == 3 * s
            and w[s : 2 * s] == [1 - x for x in w[:s]]
            and w[2 * s : -1] == w[: s - 1]
            and w[-1] != w[s - 1],
        )
        require(
            'normal and distinct anti-block windows',
            determinant(w, s + 1) != 0
            and len({tuple(w[i : i + s]) for i in range(d + 1)}) == d + 1,
        )
        k = kernel(w, s, d)
        require(
            'dual is in real span of kernel',
            all(sum(dual[i] * w[i + j] for i in range(d + 1)) == 0 for j in range(s)),
        )
        pairings = [
            dot(dual, [int(k[j, i]) for i in range(d + 1)]) for j in range(k.nrows())
        ]
        require(
            'nonzero integral dual functional',
            any(pairings) and all(x.denominator == 1 for x in pairings),
        )
        norm2 = sum(x * x for x in dual)
        require(
            'intrinsic last-minimum lower bound',
            0
            < norm2
            == F(row['dual_squared_norm'])
            < F(1, 2 ** (2 * row['last_minimum_strict_lower_power_two'])),
        )
        if row['repetition_poor']:
            require(
                'stated finite repetition predicate',
                all(
                    any(w[i + j] != w[i + j + period] for j in range(length - period))
                    for period in range(3, len(w))
                    if (length := 11 * period // 5 + 1) <= len(w)
                    for i in range(len(w) - length + 1)
                ),
            )
        poly = [-1, 1] + [0] * (s - 2) + [-1, 1]
        ys = orbit(realizer(w), w)
        check_form(poly, w, ys, 2 * s - 2)
    for row in data['tail_forms']:
        w = bits(row['word'])
        ys = orbit(int(row['y0']), w)
        c = [int(x) for x in row['P']]
        check_form(c, w, ys, row['s'])
        require(
            'retained large primitive form',
            max(map(abs, c)) == int(row['height']) and dot(c, ys) == int(row['Y']),
        )


def rejects(c: Sequence[int]) -> bool:
    """Test rejection in both orientations at both retained slopes."""
    return all(
        min(tails([sign * x for x in c], beta)) < 0
        or tails([sign * x for x in c], RHO)[0] <= 0
        for beta in (BETA, RHO)
        for sign in (-1, 1)
    )


def check_zero_lines(data: dict[str, Any]) -> None:
    """Reject the two zero forms while retaining positive and rational controls."""
    w = [0, 0, 1]
    ys = orbit(173654016, w)
    old = [-P, Q]
    require(
        'root zero-line and exact rejection',
        fits(old, w, 1)
        and dot(old, ys) == 0
        and Q * w[2] - P * w[1] == 128
        and rejects(old),
    )
    check_form([1], w, ys, 2)
    check_form([-1, 1], w, ys, 1)
    z = data['affine_zero_line']
    w, gamma, t = z['bits'], z['coefficients'], z['t']
    v = [z['v0']]
    for e in w:
        num = P * v[-1] - 9 + e
        require('affine fixture integral transition', num % Q == 0)
        v.append(num // Q)
    ys = [R * x - 9 for x in v]
    require(
        'unchanged affine fixture normalization',
        ys[0] == 44845516219039159071969236150648831 and ys == orbit(ys[0], w),
    )
    zeta = 14038596381612258492094717403681372
    require(
        'two released fixture names refer to same source',
        z['x0'] + 1 == 36 * v[0] - 4 == zeta and 36 * ys[0] == 115 * zeta + 136,
    )
    require(
        'affine zero-line identity',
        dot(gamma, ys) + t == 0 and all(dot(gamma, w[j:]) == t for j in range(z['m'])),
    )
    c = [0] * (len(gamma) + 1)
    for i, x in enumerate(gamma):
        c[i] -= x
        c[i + 1] += x
    require(
        'nonroot homogeneous zero-line rejected',
        fits(c, w, z['m'] - 1)
        and dot(c, ys) == 0
        and tails(c, RHO)[0] != 0
        and rejects(c),
    )
    if tails(c, RHO)[0] < 0:
        c = [-x for x in c]
    require(
        'exact negative tails at both slopes',
        [i for i, x in enumerate(tails(c, RHO)) if x < 0] == [1, 2, 6, 8, 9, 10, 13]
        and [i for i, x in enumerate(tails(c, BETA)) if x < 0] == [8, 9, 10, 13],
    )
    check_form([0, 0, 0, 0, 1], w, ys, 6)
    rational = F(-43296677050392327348251915697, 89552831137382319073249991473)
    require(
        'rational control in coset',
        rational.numerator * pow(rational.denominator, -1, R) % R == 106,
    )
    w = bits('1000001000000') * 2
    vals = [rational]
    for e in w:
        vals.append((P * vals[-1] + R * e) / Q)
    c = [-1] + [0] * 12 + [1]
    require(
        'negative rational periodic control preserved',
        vals[13] == rational
        and all(-1 < y < 0 for y in vals)
        and fits(c, w, 13)
        and dot(c, vals) == 0
        and min(tails(c, BETA)) > 0,
    )


def run() -> int:
    """Run all retained sign-selection certificates and propagate failure."""
    data = json.loads((HERE / 'assets/sign_selection.json').read_text())
    check_rank(data)
    check_normal_jumps()
    check_separators(data)
    check_basis_adversaries(data)
    check_zero_lines(data)
    print('Checked rational rank, normal jumps, exact cone separators, dual witnesses,')
    print('positive tail forms, unchanged source heights and both zero-line fixtures.')
    print(
        'These checks do not establish a universal degree or coefficient-price bound.'
    )
    return CHECK.finish()
