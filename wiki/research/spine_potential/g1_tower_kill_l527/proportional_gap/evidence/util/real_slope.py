"""Replay the retained exact slope witness without repeating lattice reduction."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq, fmpq_poly

from .core import bank, vp
from .exact import require
from .field_descent import ZERO, monomial, mul, project
from .weighted_source import PI, E, field_data


def run():
    saved = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/real_slope_h6.json').read_text()
    )
    h = saved['h']
    fd = field_data(h, 2, 4 * h + 4, 3, 1)
    u = [int(x, 16) for x in saved['input_hex']]
    U = [fmpq_poly(u[20 * j : 20 * j + 20]) for j in range(3)]
    A = sum((mul(U[j], fd[j][0]) for j in range(3)), ZERO)
    C = sum((mul(U[j], fd[j][1]) for j in range(3)), ZERO)
    require(
        all(project(mul(A, monomial(e))) == PI[e] * project(A) for e in E),
        'Retained exact obligation failed',
    )
    outs = [
        (project(mul(monomial(e), a)), project(mul(monomial(e), c)))
        for a, c in fd
        for e in range(20)
    ]
    D = math.lcm(*(int(x.q) for row in outs for x in row))
    c1 = D * project(A)
    c0 = D * project(C)
    require(c1.q == c0.q == 1, 'Retained exact obligation failed')
    c1, c0 = (int(c1), int(c0))
    rp, zp = (fmpq(821, 1000), fmpq(234, 1000))
    kap = (
        D
        * fmpq(4, 3**10)
        * (1 + fmpq(3, 2) ** 10)
        * fmpq(9, 4) ** (2 * h)
        * rp ** (5 * h * (h + 1) // 2)
        * zp ** (3 * h + 3)
        / (1 - zp)
    )
    require(
        kap == fmpq(int(saved['kappa_num_hex'], 16), int(saved['kappa_den_hex'], 16)),
        'Retained exact obligation failed',
    )
    require(
        abs(c1) * kap.q > sum(map(abs, u)) * kap.p, 'Retained exact obligation failed'
    )
    require(c1 * c0 <= 0 or abs(c0) < abs(c1), 'Retained exact obligation failed')
    K = vp(D, 2) + (65 * h * h + 890 * h + 622 + 19) // 20
    precision = K + 100
    rho = bank(3, 1, 10, precision)
    value = (c1 * rho - c0) % (1 << precision)
    require(value and vp(value, 2) >= K, 'Retained exact obligation failed')
    margin = K - (abs(c1) + abs(c0)).bit_length()
    require(margin == 52, 'Retained exact obligation failed')
    return dict(
        h=h,
        exact_descent=True,
        exact_slope=True,
        no_positive_integer_root=True,
        K=K,
        actual_value=vp(value, 2),
        margin=margin,
    )
