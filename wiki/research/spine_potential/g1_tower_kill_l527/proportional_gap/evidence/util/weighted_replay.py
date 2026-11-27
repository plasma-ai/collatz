"""Replay the saved finite witnesses without constructing or reducing a lattice."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq, fmpq_poly

from .core import bank, evalmod, vp
from .exact import require
from .field_descent import ZERO, monomial, mul, project
from .weighted_source import PI, E, field_data


def run():
    for h in (4, 6, 8):
        saved = json.loads(
            (
                Path(__file__).resolve().parents[1]
                / 'assets'
                / f'weighted_witness_h{h}_3_1.json'
            ).read_text()
        )
        require(
            (saved['h'], saved['m'], saved['a'], saved['eta']) == (h, 4 * h + 4, 3, 1),
            'weighted witness domain',
        )
        m = 4 * h + 4
        fd = field_data(h, 2, m, 3, 1)
        k = 5 * h + 5
        L = 2 * h + 2
        d = -(-(234 * h * h + 804 * h + 78) // 20)
        canonical_D = 2**d * 3 ** (28 * h + 60)
        output_coordinates = []
        for A0, C0 in fd:
            for e in range(20):
                output_coordinates.extend(
                    (project(mul(monomial(e), A0)), project(mul(monomial(e), C0)))
                )
        D = math.lcm(*(int(v.q) for v in output_coordinates))
        require(
            canonical_D % D == 0 and canonical_D // D & canonical_D // D - 1 == 0,
            'Exact obligation: canonical_D % D == 0 and canonical_D // D & canonical_D // D - 1 == 0',
        )
        K = vp(D, 2) - -(65 * h * h + 890 * h + 622) // 20
        require(
            len(saved['records']) == 1 and len(saved['records'][0]['best']) == 2,
            'complete weighted witness coverage',
        )
        for record in saved['records'][0]['best']:
            require(
                len(record['coefficients']) == 60
                and all(type(x) is int for x in record['coefficients']),
                'sixty integer input coefficients',
            )
            U = [
                fmpq_poly(record['coefficients'][20 * j : 20 * (j + 1)])
                for j in range(3)
            ]
            A = sum((mul(U[j], fd[j][0]) for j in range(3)), ZERO)
            C = sum((mul(U[j], fd[j][1]) for j in range(3)), ZERO)
            mu = project(A)
            require(
                all(project(mul(A, monomial(e))) == PI[e] * mu for e in E),
                'Exact obligation: all((project(mul(A, monomial(e))) == PI[e] * mu for e in E))',
            )
            c1, c0 = (mu * D, -project(C) * D)
            require(c1.q == c0.q == 1, 'Exact obligation: c1.q == c0.q == 1')
            c1, c0 = (int(c1), int(c0))
            ct = math.gcd(c1, c0)
            p1, p0 = (c1 // ct, c0 // ct)
            require(
                [hex(p0), hex(p1)] == record['output'] and hex(ct) == record['content'],
                "Exact obligation: [hex(p0), hex(p1)] == record['output'] and hex(ct) == record['content']",
            )
            require(
                p1 % 3 == 0 and p0 % 3 != 0,
                'Exact obligation: p1 % 3 == 0 and p0 % 3 != 0',
            )
            V = K - vp(ct, 2)
            H = (abs(p1) + abs(p0)).bit_length()
            require(
                (V, H) == (record['K'], record['H']),
                "Exact obligation: (V, H) == (record['K'], record['H'])",
            )
            B = 1 << max(abs(x) for x in record['coefficients']).bit_length()
            z = fmpq(2**14, 3**10)
            R = (
                2
                * D
                * fmpq(1, 3**10)
                * (1 + fmpq(3, 2) ** 10)
                * 120
                * B
                * fmpq(9, 4) ** (2 * h)
            )
            R *= fmpq(5, 6) ** (k * (k - 1) // 2 - k * L) * z ** (k - L) / (1 - z)
            ceiling = -(-int(R.p) // int(R.q))
            bound = -(-(2 * abs(c1) + ceiling) // ct)
            require(
                abs(p1) + abs(p0) <= bound
                and bound.bit_length() == record['exact_source_height_bound'],
                "Exact obligation: abs(p1) + abs(p0) <= bound and bound.bit_length() == record['exact_source_height_bound']",
            )
            precision = K + 2048
            rho = bank(3, 1, 10, precision)
            value = evalmod([p0, p1], rho, 1 << precision)
            require(
                value and vp(value, 2) >= V,
                'Exact obligation: value and vp(value, 2) >= V',
            )
            print(
                json.dumps(
                    dict(
                        h=h,
                        K=V,
                        H=H,
                        exact_margin=V - H,
                        source_margin=V - bound.bit_length(),
                        value=vp(value, 2),
                        residue_escape=True,
                    )
                ),
                flush=True,
            )
    require(
        3**5 < 2**8 and 3**12 > 2**19,
        'Exact obligation: 3 ** 5 < 2 ** 8 and 3 ** 12 > 2 ** 19',
    )
    require(2**13 * 2**10 < 5**10, 'Exact obligation: 2 ** 13 * 2 ** 10 < 5 ** 10')
    require(2**3 * 4**10 < 5**10, 'Exact obligation: 2 ** 3 * 4 ** 10 < 5 ** 10')
    require(2 * 5**4 < 6**4, 'Exact obligation: 2 * 5 ** 4 < 6 ** 4')
    require(62 * 5**11 < 9 * 6**11, 'Exact obligation: 62 * 5 ** 11 < 9 * 6 ** 11')
    for h in range(20):
        m = 4 * h + 4
        alpha0 = h * (2 * h + 1)
        gamma = 13 * m * m + 282 * m - 2 * h * (26 * m + 295)
        exponent = gamma + 26 * alpha0
        require(
            exponent == 52 * h * h + 772 * h + 1336,
            'Exact obligation: exponent == 52 * h * h + 772 * h + 1336',
        )
        residue = exponent % 20
        require(residue in (0, 8, 16), 'Exact obligation: residue in (0, 8, 16)')
        require(
            project(monomial(residue) - monomial(residue - 6)) in (1, 2),
            'Exact obligation: project(monomial(residue) - monomial(residue - 6)) in (1, 2)',
        )
    print(
        json.dumps({'leading_residue_period': 'passed', 'rational_bounds': 'passed'}),
        flush=True,
    )
