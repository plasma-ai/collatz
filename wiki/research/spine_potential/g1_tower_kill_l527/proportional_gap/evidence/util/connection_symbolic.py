"""Symbolic local-minor valuations of T_h, uniformly for h beyond a threshold.

Use the Laurent variable x=r**(-h).  Every coefficient is an exact element
of Q[t]/(t**20-2); the number of terms does not depend on h.  Affine term
valuation comparisons prove dominance for every integer h>=the threshold.
"""

from __future__ import annotations

import itertools
import json
import math

from flint import fmpq, fmpz_mat

from .core import vp
from .exact import require
from .field_descent import ONE, ZERO, inv, monomial, mul, power, v20
from .source_connection import transition


def term(k=0, c=ONE):
    return {k: c} if c else {}


def add(*polys):
    out = {}
    for poly in polys:
        for k, c in poly.items():
            out[k] = out.get(k, ZERO) + c
    return {k: c for k, c in out.items() if c}


def neg(poly):
    return {k: -c for k, c in poly.items()}


def multiply(A, B):
    out = {}
    for i, a in A.items():
        for j, b in B.items():
            out[i + j] = out.get(i + j, ZERO) + mul(a, b)
    return {k: c for k, c in out.items() if c}


def product(*polys):
    out = term()
    for poly in polys:
        out = multiply(out, poly)
    return out


def imono(poly):
    require(len(poly) == 1, 'Exact obligation: len(poly) == 1')
    k, c = next(iter(poly.items()))
    return term(-k, inv(c))


def mm(A, B):
    return [
        [add(*(multiply(A[i][k], B[k][j]) for k in range(3))) for j in range(3)]
        for i in range(3)
    ]


def symbolic_connection(a=3):
    r = monomial(26, a)
    z0 = monomial(295, a**11)
    u0 = term(4, mul(power(r, -4), inv(z0)))
    u1 = multiply(u0, term(0, ONE * fmpq(2, a)))
    s = add(u0, u1)
    p = multiply(u0, u1)
    R = term(1, power(r, -1))
    R2 = multiply(R, R)
    q, qp = (term(2, power(r, -3)), term(2, power(r, -4)))
    J = [
        [multiply(R2, p), neg(multiply(R, s)), term()],
        [multiply(q, p), neg(multiply(q, s)), q],
        [
            product(qp, q, p),
            multiply(qp, add(multiply(add(term(), neg(R2)), p), neg(multiply(q, s)))),
            multiply(qp, add(q, multiply(add(R, neg(term())), s))),
        ],
    ]
    for step in range(4):
        u0 = term(4, mul(power(r, -4 - step), inv(z0)))
        u1 = multiply(u0, term(0, ONE * fmpq(2, a)))
        s, p = (add(u0, u1), multiply(u0, u1))
        R = term(1, power(r, -2))
        R2 = multiply(R, R)
        rminusN = term(2, power(r, -2))
        rNplus2 = term(-2, power(r, 4))
        prefactor = multiply(rminusN, imono(p))
        JM = [
            [
                multiply(prefactor, add(s, product(rNplus2, R2, p))),
                neg(multiply(prefactor, add(term(), product(rNplus2, R, s)))),
                multiply(prefactor, rNplus2),
            ],
            [term(2, power(r, -3)), {}, {}],
            [{}, term(2, power(r, -4)), {}],
        ]
        J = mm(JM, J)
    return J


def minor(A, rows, cols):
    total = {}
    for perm in itertools.permutations(range(len(rows))):
        sign = (-1) ** sum(
            perm[i] > perm[j] for i in range(len(perm)) for j in range(i + 1, len(perm))
        )
        summand = product(*(A[rows[i]][cols[perm[i]]] for i in range(len(rows))))
        total = add(total, summand if sign == 1 else neg(summand))
    return total


def valuation3(c):
    return min(vp(int(v.p), 3) - vp(int(v.q), 3) for v in c if v)


def unit_at_three(c, value):
    normalized = c * fmpq(3) ** (-value)
    matrix = []
    for e in range(20):
        row = mul(monomial(e), normalized)
        matrix.append(
            [int(row[k].p) * pow(int(row[k].q), -1, 3) % 3 for k in range(20)]
        )
    return int(fmpz_mat(matrix).det()) % 3 != 0


def certify(polys, prime):
    coefficient_value = valuation3 if prime == 3 else v20
    slope = (lambda k: k) if prime == 3 else lambda k: -26 * k
    candidates = [
        (slope(k), coefficient_value(c), label, k, c)
        for label, P in polys
        for k, c in P.items()
    ]
    target_slope, target_intercept, label, exponent, coeff = min(
        candidates, key=lambda z: z[:2]
    )
    threshold = 1
    for rate, value, _, _, _ in candidates:
        require(rate >= target_slope, 'Exact obligation: rate >= target_slope')
        if rate == target_slope:
            require(
                value >= target_intercept, 'Exact obligation: value >= target_intercept'
            )
        else:
            threshold = max(
                threshold,
                math.ceil(fmpq(target_intercept - value, rate - target_slope)),
            )
    attaining = next((P for minor_label, P in polys if minor_label == label))
    for k, c in attaining.items():
        if k == exponent:
            continue
        ds = slope(k) - target_slope
        require(ds > 0, 'Exact obligation: ds > 0')
        threshold = max(
            threshold, math.floor(fmpq(target_intercept - coefficient_value(c), ds)) + 1
        )
    for rate, value, _, _, _ in candidates:
        require(
            (rate - target_slope) * threshold + value - target_intercept >= 0,
            'Exact obligation: (rate - target_slope) * threshold + value - target_intercept >= 0',
        )
    for k, c in attaining.items():
        if k != exponent:
            require(
                (slope(k) - target_slope) * threshold
                + coefficient_value(c)
                - target_intercept
                > 0,
                'Exact obligation: (slope(k) - target_slope) * threshold + coefficient_value(c) - target_intercept > 0',
            )
    if prime == 3:
        require(
            unit_at_three(coeff, target_intercept),
            'Exact obligation: unit_at_three(coeff, target_intercept)',
        )
    return dict(
        prime=prime,
        valuation_scale='v3' if prime == 3 else 'v_t=20v2',
        slope=target_slope,
        intercept=target_intercept,
        valid_for_h_at_least=threshold,
        attaining_minor=label,
        leading_x_exponent=exponent,
        leading_coefficient=str(coeff).replace('x', 't'),
        checked_terms=len(candidates),
    )


def run():
    A = symbolic_connection()
    r = monomial(26, 3)
    for h in (1, 2, 4, 6):
        value = [
            [sum((mul(c, power(r, -h * k)) for k, c in P.items()), ZERO) for P in row]
            for row in A
        ]
        require(value == transition(h), 'Exact obligation: value == transition(h)')
    records = []
    for k in (1, 2, 3):
        polys = [
            (str((rows, cols)), minor(A, rows, cols))
            for rows in itertools.combinations(range(3), k)
            for cols in itertools.combinations(range(3), k)
        ]
        require(
            sum(len(P) for _, P in polys) == {1: 78, 2: 89, 3: 5}[k],
            'complete symbolic minor term count',
        )
        require(
            max(j for _, P in polys for j in P) == {1: 18, 2: 18, 3: 8}[k],
            'ordinary exterior-power degree',
        )
        require(
            all((P for _, P in polys)), 'Exact obligation: all((P for _, P in polys))'
        )
        for prime in (2, 3):
            rec = certify(polys, prime)
            rec['minor_order'] = k
            records.append(rec)
            print(json.dumps(rec), flush=True)
    require(
        [(v['slope'], v['intercept']) for v in records]
        == [(-468, -1116), (-6, -44), (-468, -514), (-4, -53), (-208, 1062), (4, -43)],
        "Exact obligation: [(v['slope'], v['intercept']) for v in records] == [(-468, -1116), (-6, -44), (-468, -514), (-4, -53), (-208, 1062), (4, -43)]",
    )
    expected_coefficients = [
        monomial(4) * fmpq(3**42, 2**56),
        monomial(17) * fmpq(5 * 2**57, 3**44),
        monomial(6) * fmpq(19 * 3**18, 2**26),
        monomial(6) * fmpq(2**71, 3**53),
        monomial(2) * fmpq(2**53, 3**39),
        monomial(6) * fmpq(2**58, 3**43),
    ]
    require(
        [v['leading_coefficient'] for v in records]
        == [str(c).replace('x', 't') for c in expected_coefficients],
        "Exact obligation: [v['leading_coefficient'] for v in records] == [str(c).replace('x', 't') for c in expected_coefficients]",
    )
    require(
        all(v['valid_for_h_at_least'] == 1 for v in records),
        "Exact obligation: all((v['valid_for_h_at_least'] == 1 for v in records))",
    )
    return records
