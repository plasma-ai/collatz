"""Exact first-return compression of the annular inverse graph."""

from __future__ import annotations

from util.native import require
from util.return_certificates import step


def inv_b(z):
    r = z % 4
    if r == 2:
        return None
    sigma = (0, 1, 0, -1)[r]
    return (3 * z + sigma) // 4


def induced(q, m):
    boundary = (4 * m + 1) // 3
    require(
        m % 2 == 0 and m <= 2 * q < boundary, 'm % 2 == 0 and m <= 2 * q < boundary'
    )
    z = 3 * q
    h = inv_b(z)
    if h is None:
        return (None, 2)
    length = 2
    if h >= boundary:
        h = inv_b(h)
        length = 3
        if h is None:
            return (None, length)
    require(m <= h < boundary, 'm <= h < boundary')
    return (None if h % 2 else h // 2, length)


def run():
    cases, max_length, defined = (0, 0, 0)
    examples = []
    for m in range(2, 1025, 2):
        boundary = (4 * m + 1) // 3
        inverse = {}
        for d in range(m, 2 * m):
            z = step(d, 2 if d < 3 * m // 2 else 1)
            if z is not None:
                require(
                    m <= z < 2 * m and z not in inverse,
                    'm <= z < 2 * m and z not in inverse',
                )
                inverse[z] = d
        for q in range(m // 2, (boundary - 1) // 2 + 1):
            z = 2 * q
            direct_length = 0
            while True:
                z = inverse.get(z)
                direct_length += 1
                if z is None or z < boundary:
                    break
                require(direct_length < 4, 'direct_length < 4')
            direct = None if z is None or z % 2 else z // 2
            result, length = induced(q, m)
            require(result == direct, 'result == direct')
            if result is not None:
                require(length == direct_length, 'length == direct_length')
                defined += 1
                max_length = max(max_length, length)
            cases += 1
            if m in (2, 8):
                examples.append(dict(m=m, q=q, result=result, length=length))
    require(induced(1, 2) == (1, 2), 'induced(1, 2) == (1, 2)')
    require(induced(5, 8) == (4, 3), 'induced(5, 8) == (4, 3)')
    require(induced(4, 8)[0] is None, 'induced(4, 8)[0] is None')
    single = []
    double = []
    for q in range(32):
        h = inv_b(3 * q)
        if h is not None:
            if q < 8 and h % 2 == 0:
                single.append([q, 8 * (h // 2) - 9 * q])
            z = inv_b(h)
            if z is not None and z % 2 == 0:
                double.append([q, 32 * (z // 2) - 27 * q])
    require(single == [[0, 0], [1, -1], [7, 1]], 'single == [[0, 0], [1, -1], [7, 1]]')
    require(
        double
        == [
            [0, 0],
            [5, -7],
            [7, 3],
            [12, -4],
            [13, 1],
            [19, -1],
            [20, 4],
            [25, -3],
            [27, 7],
        ],
        'double == [[0, 0], [5, -7], [7, 3], [12, -4], [13, 1], [19, -1], [20, 4], [25, -3], [27, 7]]',
    )
    report = dict(
        maximum_minimum=1024,
        induced_inputs=cases,
        defined_returns=defined,
        maximum_return_length=max_length,
        examples=examples,
        single_residue_and_correction=single,
        double_residue_and_correction=double,
        scope='formula and guard agreement with the complete inverse graph; not an acyclicity theorem',
    )
    return report
