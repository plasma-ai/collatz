"""Check exact retained quadratic counterexamples independently of their search."""

import json
from math import isqrt
from pathlib import Path

from paths import EVID  # installs the common exact evidence helpers
from flint import fmpz_poly
from util.boundary import require
from util.nonlinear import digits, ev

fixture = json.loads(
    (
        Path(__file__).resolve().parents[1] / 'assets/source_zero_quadratics.json'
    ).read_text()
)
require(
    fixture['parameters'] == dict(a=3, b=2, M=1, y0=1, d=16, m=48, K=2), 'parameters'
)
code, states, complete = digits(1, 3, 2, 49, 1)
require(complete and states[0] == 1, 'one actual complete-digit original')
require(len(fixture['witnesses']) == 2, 'two retained witnesses')
for rec in fixture['witnesses']:
    A, B, C = (fmpz_poly(rec[key]) for key in ('A', 'B', 'C'))
    require(max(A.degree(), B.degree(), C.degree()) == 16, 'degree')
    require(A.gcd(B).gcd(C).degree() == 0, 'primitive over Q[X]')
    digits_poly = fmpz_poly(code)
    substituted = A + B * digits_poly + C * digits_poly * digits_poly
    require(all(substituted[i] == 0 for i in range(48)), 'full contact order')
    require(substituted[48] != 0, 'order is exactly 48')
    discriminant = B * B - 4 * A * C
    sample, value = rec['discriminant_nonsquare_sample']
    require(discriminant(sample) == value, 'nonsquare sample')
    require(
        value < 0 or isqrt(value) ** 2 != value, 'formal irreducibility certificate'
    )
    specialized = [ev(list(P), 3, 2, 16) for P in (A, B, C)]
    require(
        specialized == rec['specialized_coefficients'], 'every evaluated coefficient'
    )
    Q = fmpz_poly(specialized)
    require(Q(-3) == 0, 'original evaluation is zero')
    absolute_price = sum(abs(c) * 3**j for j, c in enumerate(specialized))
    full_price = 3**16 * sum(
        sum(abs(int(c)) for c in P) * 3**j for j, P in enumerate((A, B, C))
    )
    require(absolute_price == rec['absolute_price'] < 2**48, 'evaluated price')
    require(full_price == rec['full_coefficient_price'] < 2**48, 'full source price')
    U0, U1 = map(fmpz_poly, rec['U'])
    V = fmpz_poly(rec['V'])
    require(U0 + 3 * U1 == B and U1 == C, 'point ideal Y coefficients')
    require(3 * U0 + fmpz_poly([-2, 3]) * V == A, 'point ideal constant coefficient')
    cofactor, remainder = divmod(Q, fmpz_poly([3, 1]))
    require(
        not remainder and int(cofactor(-3)) % 2,
        'zero-factor division loses the modulus',
    )
print('ALL RETAINED QUADRATIC WITNESSES PASS')
