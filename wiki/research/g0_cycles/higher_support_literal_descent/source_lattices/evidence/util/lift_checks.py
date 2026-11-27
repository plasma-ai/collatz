"""Exact lift certificates, rounding constructions and scope counterexamples."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import lcm
from pathlib import Path

from sympy import Matrix

from .arithmetic import literal
from .common import need, period, prefix
from .construct import compositions, verify
from .lifts import verify_actual

ASSETS = Path(__file__).parents[1] / 'assets'


def matrices(w, d):
    k, a = len(w) // d, sum(w) // d
    S = prefix(w)
    F = Matrix(
        k,
        k,
        lambda j, r: sum(Q(2) ** (a * ell + S(j - r - ell * k)) for ell in range(d)),
    )
    return F, F.inv(), k, a


def rounded(w, v, m, b, labels, center, d=1):
    F, inv, k, a = matrices(w, d)
    H = prefix(v)
    rho = Q(2**a, m**k)
    eta = max(rho, 1 / rho)
    center = Matrix(center)
    Z = [Q(x) for x in F * center]
    kappa = max(Q(x / y) for x, y in zip(inv.applyfunc(abs) * (F * center), center))
    need(eta < (1 + 1 / kappa) ** 2, 'strict rounding criterion')
    c = [(j - labels[j]) % k for j in range(k)]
    U = [Q(m) ** c[j] * Q(2) ** H(j - c[j]) for j in range(k)]
    direction = 1 if rho > 1 else -1
    for j in range(k):
        count = 0
        while (U[j] / Z[j]) ** 2 > eta:
            U[j] /= eta
            c[j] += direction * k
            count += 1
            need(count < 100000, 'rounding terminates within declared execution bound')
        while (U[j] / Z[j]) ** 2 < 1 / eta:
            U[j] *= eta
            c[j] -= direction * k
            count += 1
            need(count < 100000, 'rounding terminates within declared execution bound')
        need(1 / eta <= (U[j] / Z[j]) ** 2 <= eta, 'exact rounded interval')
    small = [Q(x) for x in inv * Matrix(U)]
    need(min(small) > 0, 'strictly positive rounded inverse image')
    B = [small[t % k] * 2 ** (a * (t // k)) for t in range(len(w))]
    return verify_actual(w, v, m, b, B, c * d), kappa


def certificates():
    records = json.loads((ASSETS / 'lifts.json').read_text())
    expected_labels = {
        'label_counterexample_up',
        'label_counterexample_down',
        'eight_up',
        'eight_down',
        'retained_up',
        'retained_down',
        'five13_up',
        'five13_down',
        'one_label_exchange',
        'eight_coefficient_local_span13',
        'nonlocal_rounding',
    }
    need(len(records) == len(expected_labels), 'eleven exact certificate inputs')
    need(
        {r['label'] for r in records} == expected_labels,
        'declared certificate coverage',
    )
    for row in records:
        w = tuple(row['source'])
        m, b = row['m'], row['b']
        cert = row['certificate']
        v, B, c = tuple(cert['target']), list(map(Q, cert['B'])), cert['carries']
        need(min(B) > 0, 'all displayed certificate coefficients are strictly positive')
        need(period(w) == len(w), 'each certificate uses its original primitive source')
        actual = verify_actual(w, v, m, b, B, c)
        for key in (
            'target',
            'target_primitive',
            'carries',
            'B',
            'source_q',
            'target_q',
            'source_max',
            'target_max',
            'rank_down',
            'E',
        ):
            need(
                json.loads(json.dumps(actual[key])) == cert[key],
                f'{row["label"]}: {key}',
            )
        need(actual['rank_down'], 'rank against original primitive source')
        if 'coefficient_local' in cert:
            need(
                json.loads(json.dumps(actual)) == cert,
                'complete dyadic split certificate',
            )
        else:
            old = verify(w, v, m, b, B, c)
            need(
                json.loads(json.dumps(old)) == cert,
                'coefficient-local certificate replay',
            )
        if row['label'] not in ('nonlocal_rounding', 'retained_up', 'retained_down'):
            need(
                max(map(Q, actual['E'])) < 12, 'exact crossing correction below twelve'
            )
    return len(records)


def modal_obstruction():
    w, v = (1, 1, 2, 1, 3, 2), (1, 2, 1, 2, 2, 2)
    F, inv, K, _ = matrices(w, 1)
    den = lcm(*(int(x.q) for x in inv))
    need(den == 960, 'full inverse denominator in modal counterexample')
    rows = [[int(inv[t, j] * den) % 5 for j in range(K)] for t in range(K)]
    base = [1, 3, 4, 2, 1, 3]
    need(
        all(
            row == [(scale * x) % 5 for x in base]
            for row, scale in zip(rows, (1, 2, 4, 3, 1, 2))
        ),
        'one exact modal condition',
    )
    X = literal(w, 3, 1)
    order = sorted(range(K), key=lambda j: X[j])
    up = tuple(order.index(j) for j in range(K))
    need(up == (0, 2, 4, 3, 5, 1), 'actual ascending source-height labels')
    residues = []
    for p in (up, tuple(K - 1 - x for x in up)):
        row = []
        for r in range(K):
            H = prefix(v[r:] + v[:r])
            row.append(
                sum((-1) ** j * 2 ** H(p[j]) * pow(3, -p[j], 5) for j in range(K)) % 5
            )
        residues.append(row)
    need(
        residues == [[3, 2, 4, 4, 3, 1], [3, 2, 1, 4, 3, 4]],
        'all twelve fixed-height/rooting failures',
    )
    need((2**10 - 3**6) % 5 == 0, 'whole-lap multiplier is one at the obstruction')
    need(
        literal(v, 3, 1)[0].denominator == X[0].denominator == 295,
        'modal failure despite actual conductor compatibility',
    )


def rounding_tests():
    w = (1,) * 12 + (2, 3, 7)
    center = [1, 3, 9, 27, 81]
    count = 0
    for u in compositions(8, 5):
        for p in (list(range(5)), list(reversed(range(5)))):
            cert, kappa = rounded(w, u * 3, 3, 1, p, center, 3)
            need(kappa == Q(30360485558569, 5879771433747), 'retained-fold exact kappa')
            need(
                cert['target_q'] == 13 and cert['target_primitive'] == 5,
                'whole conductor cancellation and reduced primitive period',
            )
            need(cert['rank_down'], 'retained-fold original rank decreases')
            count += 1
    need(count == 70, 'all thirty-five reduced words and both label orders')
    w, v = (1, 1, 1, 1, 7, 3), (1, 3, 3) * 2
    cert, kappa = rounded(w, v, 5, 1, [0, 2, 3, 4, 5, 1], [1, 5, 25, 128, 645, 3251])
    need(kappa == Q(15932092369, 644715300), 'nonlocal rounding exact kappa')
    need(not cert['coefficient_local'], 'rounding need not cure individual locality')
    need(
        cert['alpha'] == '44781/16384' and cert['gamma'] == '-146449/16384',
        'nonlocal rounded target has dyadic whole projection',
    )
    need(
        max(map(Q, cert['E'])) > 12, 'rounding alone does not bound crossing by twelve'
    )
    need(
        cert['target_primitive'] == 3 and cert['rank_down'],
        'period supplies this rank drop',
    )
    w = (1, 1, 3, 1, 1, 2, 1, 3)
    F, inv, K, A = matrices(w, 1)
    P = inv.applyfunc(abs) * F
    center = Matrix([2 ** (A * t // K) for t in range(K)])
    for _ in range(16):
        center = P * center
    lower = min(Q(x / y) for x, y in zip(P * center, center))
    need(
        Q(2**A, 3**K) >= (1 + 1 / lower) ** 2,
        'eight-phase lower bound excludes every center for the independent-box criterion',
    )


def scope_tests():
    x, y = literal((1, 1, 3), 3, 1)[0], literal((1, 2, 3, 2), 3, 1)[0]
    need(
        y == 4 * x * x - 57 and (x.denominator, y.denominator) == (5, 25),
        'polynomial certificates may raise conductor powers',
    )
    w = (1, 1, 1, 1, 4)
    x = literal(w, 3, 1)[0]
    y = literal((4,), 3, 1)[0]
    need(
        x == Q(211, 13) and y == Q(1, 13) == 9 * x - 146,
        'ordinary slope restriction does not restrict rational lower-period targets',
    )
    D = 2**25 - 3**15
    need(D == 19205525 and D // 5 == 5 * 768221, 'shared cyclotomic prime')
    need(
        literal((1,) * 14 + (11,), 3, 1)[0].denominator == D,
        'primitive source with the stated determinant conductor',
    )
    for forcing in (1, 101):
        cert = verify_actual(
            (2, 2, 3), (1, 3, 3), 3, forcing, [Q(3, 16), Q(1), Q(2)], [1, 0, 2]
        )
        need(
            not cert['rank_down'] and max(map(Q, cert['E'])) == Q(1, 2),
            'ordinary unit forcing is necessary for the twelve-spacing consumer',
        )
    X, Y = literal((1, 3, 3), 5, 1), literal((2, 2, 3), 5, 1)
    need(
        X[0].denominator == 1 and Y[0].denominator == 3 and max(Y) < max(X),
        'smaller native-five rational target is not ordinary',
    )
    S, H = prefix((1, 3, 3)), prefix((2, 2, 3))
    B = [Q(2, 3), Q(8, 3), Q(0)]
    need(
        all(
            sum(B[t] * Q(2) ** S(j - t) for t in range(3)) == Q(2) ** H(j)
            for j in range(3)
        ),
        'bad-conductor control has genuine positive windows',
    )
    need(
        X[0].denominator % Y[0].denominator != 0, 'actual admission rejects that target'
    )


def run():
    count = certificates()
    modal_obstruction()
    rounding_tests()
    scope_tests()
    print(
        f'Lifts: {count} certificates; 70 folded roundings; modal and scope controls.'
    )
