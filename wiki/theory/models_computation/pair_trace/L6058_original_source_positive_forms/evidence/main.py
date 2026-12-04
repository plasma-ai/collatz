"""Replay original-source carry, exact cone optima and finite stencil certificates.

Run with uv run --no-sync python -O evidence/main.py from this claim directory.
Full and quick modes are identical. Normally below one minute and 1 GiB.
Finite certificates do not prove the conditional infinite construction.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from sympy import Matrix
from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def v2(x):
    x = F(x)
    require(x != 0, 'valuation input nonzero')
    a, b = abs(x.numerator), x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def ev(q, z):
    value = F(0)
    for a in reversed(q):
        value = value * z + a
    return value


def source_data(n, mult, sign, count):
    aa, states = [], [n]
    for t in range(100000):
        x = states[-1]
        if x % 2:
            aa.append(t)
            if len(aa) == count:
                break
        states.append((mult * x + sign) // 2 if x % 2 else x // 2)
    require(len(aa) == count, 'bounded exact source replay completed')
    c = [2 ** (a - j) for j, a in enumerate(aa)]
    carry = [c[j + 1] * states[aa[j + 1]] for j in range(count - 1)]
    previous = [n] + carry[:-1]
    require(
        all(2 * g - mult * h == sign * cj for g, h, cj in zip(carry, previous, c)),
        'exact carries',
    )
    require(
        all(cj == 2 ** v2(h) for cj, h in zip(c, [n] + carry)),
        'maximal source dyadic divisor',
    )
    require(all(b % a == 0 for a, b in zip(c, c[1:])), 'nested divisibility')
    return aa, states, c, carry


def check_form(row, q, expected=None):
    n, mult, sign = row['source'], row['multiplier'], row['intercept']
    d, H = row['d'], row['H']
    aa, states, c, carry = source_data(n, mult, sign, H + 2)
    q = list(map(int, q))
    require(len(q) == d + 1, 'full coefficient vector')
    p = [sum(q[j] * c[k - j] for j in range(k + 1)) for k in range(d + 1)]
    require(
        all(sum(q[j] * c[k - j] for j in range(d + 1)) == 0 for k in range(d + 1, H)),
        'formal cancellation',
    )
    z = F(2, mult)
    rawu, rawv = mult**d * ev(p, z), mult**d * ev(q, z)
    require(rawu.denominator == rawv.denominator == 1, 'whole denominator')
    rawu, rawv = int(rawu), int(rawv)
    content = gcd(rawu, rawv)
    require(content > 0, 'nonzero evaluated pair')
    u, v = rawu // content, rawv // content
    theta0 = min(v2(a) + aa[H - j] + j for j, a in enumerate(q) if a)
    theta = theta0 - v2(content)
    error = mult * n * v + sign * u
    h = [sum(q[j] * carry[k - j] for j in range(min(k, d) + 1)) for k in range(H)]
    require(
        all(2 * h[k] == mult * h[k - 1] for k in range(d + 1, H)),
        'carry quotient recurrence',
    )
    require(h[d] % 2 ** (H - d - 1) == 0, 'integral carry divisibility')
    require(
        mult * n * rawv + sign * rawu == 2 ** (d + 1) * h[d], 'complete source error'
    )
    require(not error or v2(error) >= theta, 'conservative precision')
    W = sum(abs(a) * z**j for j, a in enumerate(q))
    if q[0]:
        require(
            F(2) ** theta0 / (mult**d * W) <= F(2 ** aa[H], mult**d),
            'raw fixed-width upper bound',
        )
    if q[0] > sum(abs(q[j]) * z**j for j in range(1, d + 1)):
        require(u > 0 and v > 0, 'dominated evaluations positive')
    if expected:
        values = dict(
            U=str(u),
            V=str(v),
            theta0=theta0,
            theta=theta,
            raw_error=str(error * content),
            exact_error=str(error),
            weighted_norm=str(W),
            height=str(max(abs(u), abs(v))),
            conservative_margin=theta - max(abs(u), abs(v)).bit_length(),
        )
        require(
            all(values[k] == expected[k] for k in values), 'retained evaluated witness'
        )
    return aa, states, c, carry, theta0


def egcd(a, b):
    oa, ob = a, b
    u, v, s, t = 1, 0, 0, 1
    while b:
        k = a // b
        a, b, u, s, v, t = b, a - k * b, s, u - k * s, t, v - k * t
    if a < 0:
        a, u, v = -a, -u, -v
    require(u * oa + v * ob == a, 'Bezout identity')
    return a, u, v


def transform(row):
    r = list(map(int, row))
    trans = Matrix.eye(len(r))
    for j in range(1, len(r)):
        if r[j]:
            a, b = r[0], r[j]
            g, u, v = egcd(a, b)
            c0, cj = trans[:, 0], trans[:, j]
            trans[:, 0] = u * c0 + v * cj
            trans[:, j] = (-b // g) * c0 + (a // g) * cj
            r[0], r[j] = g, 0
    if r[0] < 0:
        trans[:, 0] = -trans[:, 0]
        r[0] = -r[0]
    require(Matrix([row]) * trans == Matrix([r]), 'row reduction')
    require(abs(trans.det()) == 1, 'unimodular column operation')
    return r[0], trans


def kernel(rows):
    basis = Matrix.eye(len(rows[0]))
    for row in rows:
        rr = list(Matrix([row]) * basis)
        if any(rr):
            _, trans = transform(rr)
            basis = basis * trans[:, 1:]
    require(
        Matrix(rows) * basis == Matrix.zeros(len(rows), basis.cols),
        'saturated row restrictions',
    )
    return basis


def image(basis, erow, vrow):
    er = list(Matrix([erow]) * basis)
    vr = list(Matrix([vrow]) * basis)
    if not any(er):
        return dict(
            rank=int(any(vr)),
            error_generator='0',
            vertical_period=str(gcd(*map(int, vr))),
        )
    eg, trans = transform(er)
    vv = list(Matrix([vr]) * trans)
    period = gcd(*map(int, vv[1:])) if len(vv) > 1 else 0
    residue = int(vv[0]) % period if period else int(vv[0])
    return dict(
        rank=2 if period else 1,
        error_generator=str(eg),
        value_residue=str(residue),
        vertical_period=str(period),
        error_v2=v2(eg),
    )


def cones():
    rows_data = json.loads((ASSETS / 'cone_certificates.json').read_text())
    for row in rows_data:
        n, mult, sign, d, H = (
            row[k] for k in ('source', 'multiplier', 'intercept', 'd', 'H')
        )
        aa, _, c, carry = source_data(n, mult, sign, H + 2)
        cols = row['columns']
        require(cols == [0] + list(range(row['delay'], d + 1)), 'fixed support')
        rows = [[c[k - j] for j in cols] for k in range(d + 1, H)]
        basis = kernel(rows)
        erow = [2 ** (d + 1) * carry[d - j] for j in cols]
        vrow = [mult ** (d - j) * 2**j for j in cols]
        align = [c[H] // c[H - j] for j in cols]
        aligned = Matrix.diag(*align) * kernel(
            [[a * w for a, w in zip(rr, align)] for rr in rows]
        )
        require(
            image(basis, erow, vrow) == row['unweighted_image'], 'full integer image'
        )
        require(
            image(aligned, erow, vrow) == row['aligned_image'], 'aligned integer image'
        )
        require(
            str(gcd(*map(int, basis[0, :]))) == row['q0_generator']
            and str(gcd(*map(int, aligned[0, :]))) == row['aligned_q0_generator'],
            'constant coefficient ideals',
        )
        cert = row['dominance']
        q, dual = list(map(F, cert['rational_q'])), list(map(F, cert['dual']))
        require(q[0] == 1 and len(dual) == len(rows), 'primal-dual dimensions')
        require(
            all(sum(a * b for a, b in zip(rr, q)) == 0 for rr in rows),
            'exact primal constraints',
        )
        z = F(2, mult)
        minimum = sum(abs(qj) * z**j for j, qj in zip(cols[1:], q[1:]))
        require(minimum == F(cert['minimum_tail']), 'exact primal objective')
        require(
            all(
                abs(sum(rows[k][j] * dual[k] for k in range(len(rows)))) <= z ** cols[j]
                for j in range(1, len(cols))
            ),
            'every dual inequality',
        )
        require(
            sum(-rows[k][0] * dual[k] for k in range(len(rows))) == minimum,
            'matching exact dual objective',
        )
        require((minimum < 1) == cert['dominance_possible'], 'dominance verdict')
        fullq = [0] * (d + 1)
        for j, qj in zip(cols, cert['integer_q_on_columns']):
            fullq[j] = qj
        check_form(row, fullq, cert['form'])
        require(aa[H] == row['a_H'], 'same original odd clock')
    return len(rows_data)


def stencils():
    rows_data = json.loads((ASSETS / 'stencil_certificates.json').read_text())
    for row in rows_data:
        d, m, H = row['d'], row['m'], row['H']
        aa, states, c, _ = source_data(
            row['source'], row['multiplier'], row['intercept'], H + 2
        )
        allcols = Matrix([[c[k + r] for k in range(d)] for r in range(1, m + 1)])
        B = allcols[:, row['pivots']]
        require(B.rank() == row['rank'] == allcols.rank(), 'finite column rank')
        if not row['full_rank_in_test']:
            continue
        delta = int(B.det())
        uu = B.adjugate() * Matrix([c[d + r] for r in range(1, m + 1)])
        q = [0] * (d + 1)
        q[0] = abs(delta)
        for k, u in zip(row['pivots'], uu):
            q[d - k] = -int(u) * (1 if delta > 0 else -1)
        require(
            q == row['form']['q'] and str(delta) == row['delta'],
            'exact cofactor witness',
        )
        require(all(u % c[d + 1] == 0 for u in uu), 'source divisibility')
        _, _, _, _, theta0 = check_form(row, q, row['form'])
        require(theta0 >= aa[d + 1] + m, 'cofactor precision')
        z = F(2, row['multiplier'])
        rho = sum(abs(q[j]) * z**j for j in range(1, d + 1)) / q[0]
        require(rho == F(row['rho']), 'cofactor weighted tail')
        require(
            min(states[: aa[H] + 1]) == row['original_prefix_floor'],
            'unchanged original prefix floor',
        )
    # This zero-error witness is an actual original-27 prefix, not a reseed.
    zeroq = [1, 0, 0, 0, -10, -2, 12, 16, -24, 0, 0, 16, 0]
    row = dict(source=27, multiplier=3, intercept=1, d=12, H=19)
    _, _, c, _, _ = check_form(row, zeroq)
    p = [sum(zeroq[j] * c[k - j] for j in range(k + 1)) for k in range(13)]
    require(
        ev(p, F(2, 3)) + 81 * ev(zeroq, F(2, 3)) == 0,
        'actual source zero-error counterexample',
    )
    q20 = [
        1,
        0,
        0,
        0,
        0,
        -2,
        0,
        -2,
        0,
        -4,
        0,
        -32,
        -16,
        -80,
        -96,
        0,
        256,
        160,
        0,
        -64,
        640,
    ]
    row20 = dict(source=27, multiplier=3, intercept=1, d=20, H=31)
    _, _, c20, _, _ = check_form(row20, q20)
    p20 = [sum(q20[j] * c20[k - j] for j in range(k + 1)) for k in range(21)]
    require(
        ev(p20, F(2, 3)) + 81 * ev(q20, F(2, 3)) == 0,
        'unit-constant degree-20 zero error',
    )
    require(
        sum(abs(q20[j]) * F(2, 3) ** j for j in range(1, 21))
        == F(8686028224, 3486784401),
        'unit constant does not ensure dominance',
    )
    return len(rows_data)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check(
        'exact cone primal-dual and saturated-image certificates', cones() == 7
    )
    checker.check(
        'finite stencils, signed controls and actual zero-error form', stencils() == 8
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
