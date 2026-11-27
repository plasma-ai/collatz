"""First local-saturation test for the exact three-source connection."""

from __future__ import annotations

import json
import math
import time
from collections import Counter

from flint import fmpq, fmpq_mat, fmpz_mat

from .core import vp
from .exact import require
from .field_descent import ONE, monomial, mul, power
from .source_connection import determinant, transition

require(30 % 5 == 0 and 30 % 25 != 0, 'Exact obligation: 30 % 5 == 0 and 30 % 25 != 0')
require(
    all(c % 5 == 0 for c in (80, 80, 40, 10)),
    'Exact obligation: all((c % 5 == 0 for c in (80, 80, 40, 10)))',
)
require(
    all((x**4 - 2) % 5 for x in range(5)),
    'Exact obligation: all(((x ** 4 - 2) % 5 for x in range(5)))',
)
require(
    all(
        (-(b**3) + 2 * b * c) % 5 or (-b * b * c + c * c - 2) % 5
        for b in range(5)
        for c in range(5)
    ),
    'Exact obligation: all(((-b ** 3 + 2 * b * c) % 5 or (-b * b * c + c * c - 2) % 5 for b in range(5) for c in range(5)))',
)


def vpi5(F):
    """Uniformizer pi=t**4-2, with unramified basis 1,t,t**2,t**3."""
    orders = []
    for k in range(5):
        coefficients = [
            sum(
                (
                    F[j + 4 * column] * math.comb(column, k) * 2 ** (column - k)
                    for column in range(k, 5)
                ),
                fmpq(0),
            )
            for j in range(4)
        ]
        order = min(
            (vp(int(x.p), 5) - vp(int(x.q), 5) for x in coefficients if x),
            default=10**9,
        )
        orders.append(5 * order + k)
    return min(orders)


def exceptional_five(h, T):
    r = monomial(26, 3)
    R = power(r, -h - 1)
    sigma, tau = (vpi5(R - ONE), vpi5(R + ONE))
    pair = vpi5(R - ONE * fmpq(3, 2)) + vpi5(R - ONE * fmpq(2, 3))
    kappas = [0, sigma + min(tau, 5), sigma + pair - min(tau, 5)]
    minor1 = min(vpi5(x) for row in T for x in row if x)
    minor2 = min(
        vpi5(mul(T[i][j], T[k][column]) - mul(T[i][column], T[k][j]))
        for i in range(3)
        for k in range(i + 1, 3)
        for j in range(3)
        for column in range(j + 1, 3)
    )
    require(
        [minor1, minor2, vpi5(determinant(T))]
        == [kappas[0], sum(kappas[:2]), sum(kappas)],
        'Exact obligation: [minor1, minor2, vpi5(determinant(T))] == [kappas[0], sum(kappas[:2]), sum(kappas)]',
    )
    exponents = []
    for k in kappas:
        q, residue = divmod(k, 5)
        exponents.extend([q] * (4 * (5 - residue)) + [q + 1] * (4 * residue))
    return (exponents, dict(sigma_pi=sigma, tau_pi=tau, field_smith_pi=kappas))


def remove_primes(x, primes):
    for p in primes:
        x //= p ** vp(x, p)
    return x


def run(h, a=3):
    start = time.monotonic()
    T = transition(h, a)
    lift = fmpq_mat(
        [
            [mul(monomial(e), T[i][j])[k] for j in range(3) for k in range(20)]
            for i in range(3)
            for e in range(20)
        ]
    )
    denominator = math.lcm(*(int(x.q) for x in lift.entries()))
    matrix = fmpz_mat(
        [[int(lift[i, j] * denominator) for j in range(60)] for i in range(60)]
    )
    smith = matrix.snf()
    diagonal = [abs(int(smith[i, i])) for i in range(60)]
    require(
        all(diagonal) and all((y % x == 0 for x, y in zip(diagonal, diagonal[1:]))),
        'Exact obligation: all(diagonal) and all((y % x == 0 for x, y in zip(diagonal, diagonal[1:])))',
    )
    det = abs(int(matrix.det()))
    require(math.prod(diagonal) == det, 'Exact obligation: math.prod(diagonal) == det')
    field_det = determinant(T)
    norm = fmpq_mat(
        [[mul(monomial(e), field_det)[k] for k in range(20)] for e in range(20)]
    ).det()
    require(
        abs(norm * denominator**60) == det,
        'Exact obligation: abs(norm * denominator ** 60) == det',
    )
    local = {
        str(p): dict(
            sorted(Counter(vp(x, p) - vp(denominator, p) for x in diagonal).items())
        )
        for p in (2, a)
    }
    other = [x // (2 ** vp(x, 2) * a ** vp(x, a)) for x in diagonal]
    r = monomial(26, a)
    R = power(r, -h - 1)
    factors = [
        ONE,
        R - ONE,
        mul(R - ONE, mul(R - ONE * fmpq(a, 2), R - ONE * fmpq(2, a))),
    ]
    diag_raw = fmpq_mat(
        [
            [
                mul(monomial(e), factors[i])[k] if i == j else fmpq(0)
                for j in range(3)
                for k in range(20)
            ]
            for i in range(3)
            for e in range(20)
        ]
    )
    diag_den = math.lcm(*(int(x.q) for x in diag_raw.entries()))
    diag_matrix = fmpz_mat(
        [[int(diag_raw[i, j] * diag_den) for j in range(60)] for i in range(60)]
    )
    diag_smith = diag_matrix.snf()
    localized_primes = (2, a, a + 2)
    require(
        [remove_primes(x, localized_primes) for x in diagonal]
        == [
            remove_primes(abs(int(diag_smith[i, i])), localized_primes)
            for i in range(60)
        ],
        'Exact obligation: [remove_primes(x, localized_primes) for x in diagonal] == [remove_primes(abs(int(diag_smith[i, i])), localized_primes) for i in range(60)]',
    )
    rec = dict(
        h=h,
        a=a,
        denominator_bits=denominator.bit_length(),
        local_invariant_exponents=local,
        nontrivial_other_invariants=sum(x != 1 for x in other),
        largest_other_invariant_bits=max(other).bit_length(),
        determinant_other_bits=math.prod(other).bit_length(),
        localized_diagonal_verified=True,
        seconds=round(time.monotonic() - start, 2),
    )
    if a == 3:
        predicted, exceptional = exceptional_five(h, T)
        require(
            sorted(predicted)
            == sorted(vp(x, 5) - vp(denominator, 5) for x in diagonal),
            'Exact obligation: sorted(predicted) == sorted((vp(x, 5) - vp(denominator, 5) for x in diagonal))',
        )
        rec['exceptional_five'] = exceptional
    print(json.dumps(rec), flush=True)
    return rec
