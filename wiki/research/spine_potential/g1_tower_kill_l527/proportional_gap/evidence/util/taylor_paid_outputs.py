"""Replay selected polynomial and scalar outputs without repeating discovery."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq, fmpz_mat

from util import polynomial_parameter as P, scalar_common as Q
from util.asymmetric_windows import expected
from util.odd_descent import parity_block
from util.scalar_profiles import kernel, nzhnf

ASSETS = Path(__file__).resolve().parent.parent / 'assets/taylor_quotient'


def need(ok, why):
    if not ok:
        raise ValueError(why)


def run(checker):
    base = ASSETS
    data = P.build(12, 3, 4)
    phases = [(-expected(12, 43, d)[4]) % 20 for d in range(-2, 4)]
    exps = [expected(12, 43, d)[5] for d in range(-2, 4)]
    emax = max(exps)
    point = fmpq(2) ** 13 / 3**10
    block, w = parity_block(12)
    records = json.loads((base / 'even_polynomials.json').read_text())['rows']
    for rec in records:
        held = rec['best']
        row = [int(x, 16) for x in held['polynomial_hex']]
        native = [fmpq(0)] * 600
        for k, v in enumerate(row):
            field, s = divmod(k, 5)
            win, e = divmod(field, 20)
            carry, j = divmod(e + phases[win], 20)
            native[(20 * win + j) * 5 + s] = fmpq(v) * 2**carry / point**s
        P.check_formal(data, native)
        iv = [
            3 ** (emax - exps[j // 20]) * sum(row[5 * j : 5 * (j + 1)])
            for j in range(120)
        ]
        need(sum(iv[-20 + j] for j in block) % 2 == 1, 'exact original odd class')
        need(iv == [int(x, 16) for x in held['input_hex']], 'unchanged original input')
        paid = P.measure_inputs(data, iv)
        for key in (
            'c1_hex',
            'c0_hex',
            'content_hex',
            'value',
            'height',
            'margin',
            'weighted_input_bits',
        ):
            need(paid[key] == held[key], 'replayed full price ' + key)
        need(
            max(abs(x).bit_length() for x in row) == held['coefficient_bits'],
            'all coefficient sizes paid',
        )
        need(
            sum(abs(x) for x in row).bit_length() == held['coefficient_l1_bits'],
            'full coefficient one-norm',
        )
        need(paid['value'] + paid['output_content_v2'] == w, 'complete two-content')
        c1, c0 = int(paid['c1_hex'], 16), int(paid['c0_hex'], 16)
        minus = (c1 * Q.bank(3, -1, 10, 6000) + c0) % (1 << 6000)
        need(
            minus and Q.vp_int(minus, 2) == paid['value'], 'negative-offset actual bank'
        )
        checker.check(
            f'degree-four even-kernel repair, penalty {rec["penalty"]}: full original price and negative-offset bank',
            True,
        )

    scalar = json.loads((base / 'scalar_output.json').read_text())
    constraints, physical = [], []
    for aa, cc in data['source']:
        for e in range(20):
            shifted = Q.mul(Q.monomial(e), aa)
            pa = Q.project(shifted)
            constraints.append(
                [
                    int(Q.project(Q.mul(Q.monomial(k), shifted)) - weight * pa)
                    for k, weight in list(P.WEIGHTS.items())[1:]
                ]
            )
            physical.append([int(pa), int(Q.project(Q.mul(Q.monomial(e), cc)))])
    full_inputs = kernel(fmpz_mat(constraints))
    full_output = full_inputs * fmpz_mat(physical)
    image = nzhnf(full_output)
    first_content = 2 * 3**390
    need(image.nrows() == 2, 'complete original scalar rank')
    need(abs(image.det()) == first_content * (1 << w), 'full scalar image index')
    need(
        math.gcd(*(int(full_output[i, 0]) for i in range(full_output.nrows())))
        == first_content,
        'complete first-output divisor',
    )
    bank = Q.bank(3, 1, 10, w)
    need(
        all(
            (int(image[i, 0]) * bank - int(image[i, 1])) % (1 << w) == 0
            for i in range(2)
        ),
        'whole scalar image congruence',
    )
    checker.check(
        'complete h=12 scalar image from the full integer descent kernel', True
    )
    for held in scalar['odd']:
        iv = [int(x, 16) for x in held['input_hex']]
        paid = P.measure_inputs(data, iv)
        for key in (
            'c1_hex',
            'c0_hex',
            'content_hex',
            'value',
            'height',
            'margin',
            'weighted_input_bits',
        ):
            need(paid[key] == held[key], 'scalar quotient complete price ' + key)
        need(sum(iv[-20 + j] for j in block) % 2 == 1, 'scalar image actual odd input')
        checker.check(
            'odd scalar output with complete original-input witness and scalar content',
            True,
        )

    need(2 ** (1 + 2) == 3**2 - (2**1 - 1), '3x-1 cyclic reset')
    need(2 ** (3 + 2) == 5**2 + (2**3 - 1), '5x+1 cyclic reset')
    need(2**2 % 3 == 1, '5x+1 integer bank chart')
    checker.check('both bounded-depth cyclic reset controls', True)
