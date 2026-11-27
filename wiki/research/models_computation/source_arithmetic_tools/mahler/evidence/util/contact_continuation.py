"""Whole finite witnesses for formal contact continuation and its prices.

The universal degree and counting arguments are written proofs. This leg
checks 512 support coefficients, eight minimal degrees, three complete
integer-lattice updates, ten elimination rows, a crossed-minor/local-exchange
witness, and four formal pencils with all original coordinates. Certificates
were obtained by exact elimination, HNF and LLL discovery. Replay performs
no lattice search, assumes no optimum, and checks every retained equation.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat

from . import recurrent_sources as source
from .checks import require
from .cone_lifting import exact_denominator_coefficients
from .exponent_pade import actual_coefficients

ASSETS = Path(__file__).resolve().parent.parent / 'assets/contact_continuation'


def integer_matrix(degree, order):
    """Clear every coefficient equation, keeping both full polynomial sides."""
    f = actual_coefficients(order)
    rows = []
    for k in range(order):
        row = [f[k - j] if k >= j else F(0) for j in range(degree + 1)]
        row += [F(-int(k == j)) for j in range(degree + 1)]
        den = math.lcm(*(x.denominator for x in row))
        values = [int(x * den) for x in row]
        content = math.gcd(*values)
        rows.append([x // content for x in values])
    return fmpz_mat(rows)


def matrix(rows):
    return fmpz_mat([[int(x) for x in row] for row in rows])


def full_kernel(equations, basis, label):
    """Rational dimension plus ambient primitivity proves entire integer kernel."""
    require(basis.ncols() == equations.ncols(), label + ' full coordinate count')
    require(
        equations * basis.transpose() == fmpz_mat(equations.nrows(), basis.nrows()),
        label + ' every contact equation',
    )
    require(
        basis.rank() == basis.nrows() == equations.ncols() - equations.rank(),
        label + ' complete rational dimension',
    )
    snf = basis.snf()
    require(
        all(snf[i, i] == 1 for i in range(basis.nrows())),
        label + ' complete saturated integer lattice',
    )


def hnf_rows(basis):
    hh = basis.hnf()
    return fmpz_mat(
        [
            [hh[i, j] for j in range(hh.ncols())]
            for i in range(hh.nrows())
            if any(hh[i, j] for j in range(hh.ncols()))
        ]
    )


def evaluate(row, degree):
    return [
        sum(F(row[side * (degree + 1) + j]) * source.q**j for j in range(degree + 1))
        for side in range(2)
    ]


def contact(row, degree, order):
    require(len(row) == 2 * (degree + 1), 'whole contact coordinate count')
    mm = integer_matrix(degree, order)
    require(
        mm * matrix([row]).transpose() == fmpz_mat(order, 1),
        'every full rational contact equation',
    )


def price(row, degree, order):
    left, right = evaluate(row, degree)
    raw = [27 * left, 35 * left + source.c * right]
    den = math.lcm(*(t.denominator for t in raw))
    integers = [int(t * den) for t in raw]
    content = math.gcd(*integers)
    require(content > 0, 'nonzero complete original pair')
    primitive = [x // content for x in integers]
    raw_bits = max(map(abs, integers)).bit_length()
    bits = max(raw_bits, 11 + 10 * order) + 1000
    value = (integers[0] * source.residue(bits, 'actual') + integers[1]) % (1 << bits)
    require(value != 0, 'exact whole source valuation resolved')
    valuation = source.v2(value)
    require(den % 2 and valuation >= 11 + 10 * order, 'uncancelled native precision')
    return dict(
        pair=primitive,
        coefficient_bits=max(map(abs, row)).bit_length(),
        primitive_bits=max(map(abs, primitive)).bit_length(),
        raw_bits=raw_bits,
        K_raw=valuation,
        K=valuation - source.v2(content),
        K_floor=11 + 10 * order,
        same_sign=raw[0] * raw[1] > 0,
        content=content,
        den=den,
    )


def rounding(case, basis):
    degree, order = case['D'], case['R']
    v = list(map(int, case['lift']))
    uu = [list(map(int, row)) for row in case['correction_basis']]
    w = list(map(F, case['section']))
    cc = list(map(F, case['projection_coordinates']))
    g = int(case['g'])
    require(len(v) == len(w) == 2 * (degree + 1), 'entire section coordinates')
    require(
        v[0] == g == math.gcd(*(int(basis[i, 0]) for i in range(basis.nrows())))
        and g % 2,
        'complete odd constant image',
    )
    require(len(uu) == basis.nrows() - 1 == len(cc), 'entire correction dimension')
    require(hnf_rows(matrix([v] + uu)) == hnf_rows(basis), 'whole lifting lattice')
    require(
        all(row[0] == 0 for row in uu) and w[0] == 1,
        'zero-constant corrections and fixed real section',
    )
    require(
        all(
            F(v[j]) - g * w[j] == sum(a * u[j] for a, u in zip(cc, uu))
            for j in range(len(v))
        ),
        'full section decomposition',
    )
    alpha = max(map(abs, w[: degree + 1]))
    beta = max(map(abs, w))
    radius = sum(F(max(map(abs, row)), 2) for row in uu)
    require(
        alpha < 4
        and tuple(map(str, [alpha, beta, radius]))
        == (case['alpha'], case['beta'], case['E']),
        'complete real and correction norms',
    )
    multiplier = max(1, math.ceil(radius / (4 - alpha) / g))
    multiplier += int(multiplier % 2 == 0)
    require(
        multiplier == int(case['odd_multiplier']), 'smallest adequate odd multiplier'
    )
    nearest = lambda x: (2 * x.numerator + x.denominator) // (2 * x.denominator)
    row = [
        multiplier * v[j] - sum(nearest(multiplier * a) * u[j] for a, u in zip(cc, uu))
        for j in range(len(v))
    ]
    require(row == list(map(int, case['coefficients'])), 'whole rounded contact')
    bound = beta * (radius / (4 - alpha) + 2 * g) + radius
    require(
        str(bound) == case['bound']
        and math.ceil(bound).bit_length() == case['bound_bits'],
        'complete rounding payer',
    )
    require(
        max(map(abs, row)) < bound
        and row[0] % 2
        and max(map(abs, row[: degree + 1])) <= 4 * row[0],
        'useful integral cone',
    )
    contact(row, degree, order)
    result = price(row, degree, order)
    require(
        result['same_sign'] and result['content'] % 2, 'same-sign fully refunded pair'
    )
    require(
        result['pair'] == list(map(int, case['primitive_pair'])),
        'both primitive coordinates',
    )
    for key in ['K', 'K_floor', 'primitive_bits', 'coefficient_bits']:
        require(result[key] == case[key], 'rounded ' + key)
    require(
        result['K_floor'] - result['primitive_bits'] == case['guaranteed_margin'] < 0,
        'finite guaranteed margin remains negative',
    )


def borders():
    expected = [(16, 24, 39, 18), (18, 27, 3, 18), (20, 30, 75, 0)]
    for degree, order, binary, ternary in expected:
        case = json.loads((ASSETS / f'bordered_{degree}_{order}.json').read_text())
        require(
            (case['old_D'], case['old_R'], case['D'], case['R'])
            == (degree, order, degree + 2, order + 3),
            'entire continuation domain',
        )
        old, saturated, new = [
            matrix(case[key]) for key in ['old_basis', 'saturated_basis', 'basis']
        ]
        full_kernel(integer_matrix(degree, order), old, 'old')
        low = integer_matrix(degree + 2, order)
        full_kernel(low, saturated, 'enlarged')
        shifted = []
        for row in old.tolist():
            for shift in range(3):
                shifted.append(
                    [0] * shift
                    + list(row[: degree + 1])
                    + [0] * (2 - shift)
                    + [0] * shift
                    + list(row[degree + 1 :])
                    + [0] * (2 - shift)
                )
        ww = hnf_rows(fmpz_mat(shifted))
        require(
            low * ww.transpose() == fmpz_mat(order, ww.nrows())
            and ww.nrows() == saturated.nrows(),
            'complete rational shift span',
        )
        snf = ww.snf()
        index = math.prod(int(snf[i, i]) for i in range(ww.nrows()))
        require(
            index == int(case['shift_index']) == 2**binary * 3**ternary,
            'whole finite shift-saturation index',
        )
        all_rows = integer_matrix(degree + 2, order + 3)
        border = fmpz_mat(
            [
                [all_rows[i, j] for j in range(all_rows.ncols())]
                for i in range(order, order + 3)
            ]
        )
        induced = border * saturated.transpose()
        coordinates = matrix(case['border_kernel_basis'])
        full_kernel(induced, coordinates, 'three-row coordinate kernel')
        require(induced.rank() == 3, 'entire three-row border rank')
        require(hnf_rows(coordinates * saturated) == hnf_rows(new), 'whole border lift')
        full_kernel(all_rows, new, 'continued')
        for key, basis in [
            ('saturated_basis_bits', saturated),
            ('induced_kernel_bits', coordinates),
        ]:
            require(
                max(abs(int(x)).bit_length() for row in basis.tolist() for x in row)
                == case[key],
                'finite ' + key,
            )
        rounding(case, new)


def valuation3(value):
    value = F(value)
    require(value != 0, 'nonzero ternary valuation input')
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % 3 == 0:
        numerator //= 3
        result += 1
    while denominator % 3 == 0:
        denominator //= 3
        result -= 1
    return result


def profiles():
    points = []
    maxima = []
    for ell in range(1, 513):
        discrepancy = F(source.tape(ell, 'actual')) - F(ell, 2)
        value = source.h(ell, 'actual') + (source.h(0, 'actual') if ell == 1 else 0)
        require(discrepancy in (0, F(1, 2), 1), 'finite complementary Thue discrepancy')
        require(
            valuation3(value) == -F(61, 2) * ell - 15 - discrepancy,
            'complete ternary profile including both zero deposits',
        )
        points.append((source.C(ell), valuation3(value), ell))
        if discrepancy == 1:
            maxima.append(ell)
    require(
        maxima[0] == 2 and max(b - a for a, b in zip(maxima, maxima[1:])) == 6,
        'finite maximum-discrepancy gaps',
    )
    hull = []
    for point in points:
        while len(hull) >= 2:
            x, y, _ = point
            x1, y1, _ = hull[-1]
            x0, y0, _ = hull[-2]
            if (y1 - y0) * (x - x1) < (y - y1) * (x1 - x0):
                break
            hull.pop()
        hull.append(point)
    require(len(hull) - 1 == 191, 'entire finite hull edge count')
    for left, right in zip(hull, hull[1:]):
        require(
            0 < right[2] - left[2] <= 6 and right[0] - left[0] <= 6 * left[2] + 15,
            'six-index finite Newton edge',
        )
    expected = [
        (12, 6),
        (24, 12),
        (27, 13),
        (30, 15),
        (33, 16),
        (48, 24),
        (72, 36),
        (96, 48),
    ]
    for order, degree in expected:
        require(
            integer_matrix(degree, order).rank() < 2 * degree + 2,
            'finite minimum-degree contact exists',
        )
        require(
            integer_matrix(degree - 1, order).rank() == 2 * degree,
            'all smaller contact degrees excluded',
        )
    control, endpoints = exact_denominator_coefficients(231, 692223836235623)
    require(endpoints == 21, 'entire retained fixed-original control endpoint domain')
    for ell in range(1, 22):
        require(
            valuation3(control[source.C(ell)])
            == -30 * ell - source.tape(ell, 'actual') - 15,
            'positive-original control shares exact ternary profile',
        )


def eliminations():
    data = json.loads((ASSETS / 'elimination.json').read_text())
    require(
        [(x['D'], x['R'], x['reverse']) for x in data]
        == [(d, 3 * d // 2, rev) for d in [8, 16, 32, 48, 64] for rev in [False, True]],
        'entire ten-row elimination domain',
    )
    for case in data:
        degree, order = case['D'], case['R']
        row = list(map(int, case['coefficients']))
        contact(row, degree, order)
        require(
            row[0] % 2 and max(map(abs, row[: degree + 1])) <= 4 * row[0],
            'selected elimination row has entire useful cone',
        )
        result = price(row, degree, order)
        require(
            result['same_sign'] and result['content'] == 1,
            'whole elimination pair and no refund',
        )
        require(
            result['pair'] == list(map(int, case['pair'])),
            'both elimination source coordinates',
        )
        for key in ['K', 'K_floor', 'primitive_bits', 'coefficient_bits']:
            require(result[key] == case[key], 'elimination ' + key)
        require(
            result['K_floor'] - result['primitive_bits']
            == case['guaranteed_margin']
            < 0,
            'elimination guaranteed price fails at this cut',
        )


def local_exchange():
    numerator = lambda ell: (7 * 2 ** (28 + 5 * ell) - 51 * 3 ** (15 + 3 * ell)) // 5
    for ell in range(17):
        mm, nn = numerator(ell), numerator(ell + 1)
        require(
            nn - 32 * mm == 17 * 3 ** (16 + 3 * ell) and math.gcd(mm, nn) == 1,
            'full adjacent numerator recurrence and coprimality',
        )
        small = pow(mm, -1, 17)
        quotient = (1 - small * mm) // 17
        u = small - F(32 * quotient, 3 ** (16 + 3 * ell))
        v = F(quotient, 3 ** (16 + 3 * ell))
        require(u * mm + v * nn == 1, 'entire localized Bezout identity')
    crossed = 3**31 * numerator(2) * numerator(6) - 2**39 * numerator(4) * numerator(5)
    require(
        crossed == 57754718299502404738797676463741520461316707,
        'crossed minor retains both products',
    )
    require(
        math.gcd(crossed, 6 * 17 * math.prod(numerator(i) for i in range(17))) == 1,
        'crossed factor is outside exactly the tested numerator bank',
    )
    require(
        source.h(4, 'actual') * source.h(5, 'actual')
        - source.h(2, 'actual') * source.h(6, 'actual')
        == -F(2**309 * crossed, 3**306),
        'full crossed determinant',
    )
    local = [
        [source.h(4, 'actual'), source.h(3, 'actual'), source.h(2, 'actual')],
        [source.h(6, 'actual'), F(0), source.h(5, 'actual')],
    ]
    cleared = fmpz_mat([[int(x * 3**198) for x in row] for row in local])
    require(
        all((x * 3**198).denominator == 1 for row in local for x in row),
        'complete local denominator clearing',
    )
    snf = cleared.snf()
    require(
        [int(snf[i, i]) for i in range(2)] == [2**78, 2**231 * 3**90],
        'entire projected Smith invariants',
    )
    case = json.loads((ASSETS / 'local_exchange.json').read_text())
    head = list(map(int, case['local_primitive_head']))
    require(len(head) == 33 and math.gcd(*head) == 1, 'whole primitive local head')
    f = actual_coefficients(48)
    residuals = {
        str(k): str(sum(F(head[j]) * f[k - j] for j in range(33)))
        for k in range(33, 48)
        if sum(F(head[j]) * f[k - j] for j in range(33))
    }
    require(
        residuals == case['remaining_high_rows']
        and list(map(int, residuals)) == [35, 36, 37, 38, 40, 45, 47],
        'local repair fails exactly the retained global rows',
    )


def pencils():
    data = json.loads((ASSETS / 'pencils.json').read_text())
    require(
        [(x['D'], x['R']) for x in data] == [(16, 24), (32, 48), (48, 72), (64, 96)],
        'entire four-pencil domain',
    )
    for case in data:
        degree, order = case['D'], case['R']
        rows = [list(map(int, row)) for row in case['rows']]
        require(len(rows) == 2, 'both formal pencil rows')
        values = []
        contents = []
        for row, expected in zip(rows, case['prices']):
            contact(row, degree, order)
            values.append(evaluate(row, degree))
            result = price(row, degree, order)
            contents.append(result['content'])
            for key in [
                'coefficient_bits',
                'raw_bits',
                'primitive_bits',
                'K_raw',
                'K_floor',
                'same_sign',
            ]:
                require(result[key] == expected[key], 'finite pencil ' + key)
            require(
                result['K_floor'] - result['raw_bits']
                == expected['guaranteed_margin']
                < 0,
                'short tested pencil still misses the guaranteed price',
            )
        require(
            contents == {16: [2, 4], 32: [2, 1], 48: [1, 1], 64: [1, 2]}[degree],
            'both entire pencil contents, including binary refund',
        )
        require(
            [11 + 10 * order - source.v2(value) for value in contents]
            == {16: [250, 249], 32: [490, 491], 48: [731, 731], 64: [971, 970]}[degree],
            'native precision after complete primitive content',
        )
        determinant = [0] * (2 * degree + 1)
        for u in range(degree + 1):
            for v in range(degree + 1):
                determinant[u + v] += (
                    rows[0][u] * rows[1][degree + 1 + v]
                    - rows[1][u] * rows[0][degree + 1 + v]
                )
        require(
            not any(determinant[:order]),
            'every determinant coefficient below contact order',
        )
        residual = determinant[order:]
        while residual and residual[-1] == 0:
            residual.pop()
        require(
            len(residual) - 1 == case['residual_degree'],
            'complete nonzero formal residual degree',
        )
        specialized = sum(F(value) * source.q**j for j, value in enumerate(residual))
        require(
            specialized != 0
            and specialized * source.q**order
            == values[0][0] * values[1][1] - values[1][0] * values[0][1],
            'entire specialized determinant is nonzero at this cut',
        )
        weights = [
            (source.v2(value) + 10 * j, j) for j, value in enumerate(residual) if value
        ]
        minimum = min(value for value, _ in weights)
        require(
            [j for value, j in weights if value == minimum] == [0],
            'unique binary leading term in the complete finite residual',
        )
        require(
            minimum
            == {16: 232, 32: 310, 48: 385, 64: 464}[degree]
            == source.v2(specialized),
            'exact finite residual valuation',
        )
        # A formal pencil can acquire an exact common specialization zero.
        for row in rows:
            new = []
            for side in range(2):
                poly = row[side * (degree + 1) : (side + 1) * (degree + 1)]
                result = [0] * (degree + 2)
                for j, value in enumerate(poly):
                    result[j] -= 1024 * value
                    result[j + 1] += 6561 * value
                new.extend(result)
            contact(new, degree + 1, order)
            require(
                evaluate(new, degree + 1) == [0, 0],
                'formal independence does not ensure specialization escape',
            )
        require(
            any(determinant),
            'multiplication by a nonzero polynomial preserves formal independence',
        )


def replay():
    """Run the full declared finite domain; every failure propagates under -O."""
    profiles()
    local_exchange()
    eliminations()
    borders()
    pencils()
    return dict(
        profile_points=512,
        finite_newton_edges=191,
        minimum_degrees=8,
        elimination_rows=10,
        complete_borders=3,
        formal_pencils=4,
        fixed_original_endpoints=21,
        universal_scope='written proof only',
    )
