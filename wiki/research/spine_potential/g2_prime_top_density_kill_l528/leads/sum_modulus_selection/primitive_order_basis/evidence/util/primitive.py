"""Exact two-column primitive order bases and finite eligibility checks."""

from __future__ import annotations

from flint import ctx, fmpz_poly, nmod_mat

ctx.threads = 1


def require(condition, message):
    """A mathematical guard that remains active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def pair_list(column):
    return [[int(value) for value in polynomial.coeffs()] for polynomial in column]


def pair_norm(column):
    return sum(abs(int(value)) for polynomial in column for value in polynomial.coeffs())


def normalize(column, index, degree):
    content = column[0].content().gcd(column[1].content())
    require(content > 0, 'zero column')
    lead = column[index][degree]
    require(lead != 0, 'missing diagonal leading coefficient')
    sign = 1 if lead > 0 else -1
    # fmpz_poly true division by a scalar requires exact integral quotients.
    return [sign * polynomial / content for polynomial in column], int(content)


def validate_basis(coefficients, columns, degrees, order):
    """Check both Popov conditions, primitive content, order and determinant."""
    series = fmpz_poly(coefficients[:order])
    require(sum(degrees) == order, 'degree sum')
    for index in range(2):
        column = columns[index]
        require((series * column[0] - column[1]).truncate(order).is_zero(),
                'residual order')
        require(column[index].degree() == degrees[index], 'diagonal degree')
        require(column[index][degrees[index]] > 0, 'diagonal sign')
        require(columns[1 - index][index].degree() < degrees[index],
                'row degree')
        require(max(polynomial.degree() for polynomial in column) == degrees[index],
                'column degree')
        require(column[0].content().gcd(column[1].content()) == 1,
                'primitive content')
    require(columns[0][1].degree() < degrees[0], 'upper triangular leading matrix')
    determinant = columns[0][0] * columns[1][1] - columns[1][0] * columns[0][1]
    scalar = columns[0][0][degrees[0]] * columns[1][1][degrees[1]]
    require(determinant == fmpz_poly([scalar]).left_shift(order),
            'monomial determinant')


def snapshot(columns, degrees, raw_columns=None, raw_scale=None):
    result = {
        'columns': [pair_list(column) for column in columns],
        'nu': degrees[:],
        'norms': list(map(pair_norm, columns)),
        'q_heights': [
            max(abs(int(value)) for value in column[0].coeffs())
            for column in columns
        ],
        'D': int(columns[0][0][degrees[0]] * columns[1][1][degrees[1]]),
    }
    result['h'] = max(result['norms'])
    if raw_columns is not None:
        result['raw_scale'] = int(raw_scale)
        result['raw_contents'] = [
            int(column[0].content().gcd(column[1].content()))
            for column in raw_columns
        ]
    return result


def construct(coefficients, orders, *, compare_raw=False, record_steps=()):
    """Regenerate from I_2; compare_raw also runs the unnormalized recurrence."""
    columns = [
        [fmpz_poly([1]), fmpz_poly()],
        [fmpz_poly(), fmpz_poly([1])],
    ]
    raw_columns = [column[:] for column in columns]
    raw_scale = 1
    degrees = [0, 0]
    series = fmpz_poly(coefficients)
    snapshots, transitions = {}, []
    for order in range(max(orders)):
        discrepancies = [
            int((series * column[0])[order] - column[1][order])
            for column in columns
        ]
        require(any(discrepancies), 'no nonzero discrepancy')
        pivot = min(
            (index for index in range(2) if discrepancies[index]),
            key=lambda index: (degrees[index], index),
        )
        other = 1 - pivot
        leading = [int(columns[index][index][degrees[index]]) for index in range(2)]
        correction = (
            int(columns[pivot][other][degrees[other] - 1])
            if degrees[other] else 0
        )
        nonpivot = [
            discrepancies[pivot] * columns[other][row]
            - discrepancies[other] * columns[pivot][row]
            for row in range(2)
        ]
        pivot_column = [
            leading[other] * discrepancies[pivot] * columns[pivot][row].left_shift(1)
            - correction * nonpivot[row]
            for row in range(2)
        ]
        new_degrees = degrees[:]
        new_degrees[pivot] += 1
        new_columns = [None, None]
        new_columns[pivot], pivot_content = normalize(
            pivot_column, pivot, new_degrees[pivot],
        )
        new_columns[other], other_content = normalize(
            nonpivot, other, new_degrees[other],
        )
        contents = [0, 0]
        contents[pivot], contents[other] = pivot_content, other_content
        new_leading = [
            int(new_columns[index][index][new_degrees[index]])
            for index in range(2)
        ]
        require(sum(new_degrees) == order + 1, 'updated degree sum')
        for index in range(2):
            require(new_columns[index][index].degree() == new_degrees[index],
                    'updated diagonal degree')
            require(new_columns[1 - index][index].degree() < new_degrees[index],
                    'updated row reduction')
            require(max(polynomial.degree() for polynomial in new_columns[index])
                    == new_degrees[index], 'updated column degree')
        require(new_columns[0][1].degree() < new_degrees[0],
                'updated triangular leading matrix')
        require(
            new_leading[0] * new_leading[1] * pivot_content * other_content
            == leading[other] * discrepancies[pivot] ** 2 * leading[0] * leading[1],
            'content determinant identity',
        )
        if compare_raw:
            raw_discrepancies = [
                int((series * column[0])[order] - column[1][order])
                for column in raw_columns
            ]
            raw_pivot = min(
                (index for index in range(2) if raw_discrepancies[index]),
                key=lambda index: (degrees[index], index),
            )
            require(raw_pivot == pivot, 'raw pivot differs')
            raw_correction = (
                int(raw_columns[pivot][other][degrees[other] - 1])
                if degrees[other] else 0
            )
            new_raw_other = [
                (raw_discrepancies[pivot] * raw_columns[other][row]
                 - raw_discrepancies[other] * raw_columns[pivot][row]) / raw_scale
                for row in range(2)
            ]
            new_raw_pivot = [
                (raw_discrepancies[pivot] * raw_columns[pivot][row].left_shift(1)
                 - raw_correction * new_raw_other[row]) / raw_scale
                for row in range(2)
            ]
            raw_columns[pivot], raw_columns[other] = new_raw_pivot, new_raw_other
            raw_scale = raw_discrepancies[pivot]
            require(
                all(raw_columns[index][index][new_degrees[index]] == raw_scale
                    for index in range(2)),
                'raw common leading coefficient',
            )
            require(
                [normalize(raw_columns[index], index, new_degrees[index])[0]
                 for index in range(2)] == new_columns,
                'raw primitive normalization differs',
            )
        if order in record_steps:
            old_norms = list(map(pair_norm, columns))
            new_norms = list(map(pair_norm, new_columns))
            bound = (
                abs(discrepancies[pivot]) * old_norms[other]
                + abs(discrepancies[other]) * old_norms[pivot]
            )
            require(new_norms[other] * other_content <= bound, 'nonpivot norm bound')
            require(
                new_norms[pivot] * pivot_content
                <= abs(leading[other] * discrepancies[pivot]) * old_norms[pivot]
                + abs(correction) * bound,
                'pivot norm bound',
            )
            transitions.append({
                's': order, 'pivot': pivot, 'e': discrepancies, 'l': leading,
                't': correction, 'contents': contents, 'old_norms': old_norms,
                'new_norms': new_norms, 'nu': new_degrees,
            })
        columns, degrees = new_columns, new_degrees
        if order + 1 in orders:
            validate_basis(coefficients, columns, degrees, order + 1)
            snapshots[str(order + 1)] = snapshot(
                columns, degrees,
                raw_columns if compare_raw else None,
                raw_scale if compare_raw else None,
            )
    return snapshots, transitions


def complexity_profile(values, prime):
    """Entry N is the minimal recurrence length for the first N values."""
    connection, previous_connection = [1], [1]
    length, delay, old_discrepancy = 0, 1, 1
    profile = [0]
    for position, value in enumerate(values):
        discrepancy = (
            value + sum(connection[index] * values[position - index]
                        for index in range(1, len(connection)))
        ) % prime
        if discrepancy == 0:
            delay += 1
        else:
            old_connection = connection[:]
            ratio = discrepancy * pow(old_discrepancy, -1, prime) % prime
            connection += [0] * max(0, len(previous_connection) + delay - len(connection))
            for index, coefficient in enumerate(previous_connection):
                connection[index + delay] = (
                    connection[index + delay] - ratio * coefficient
                ) % prime
            if 2 * length <= position:
                length = position + 1 - length
                previous_connection, old_discrepancy, delay = old_connection, discrepancy, 1
            else:
                delay += 1
        profile.append(length)
    return profile


def recurrence_ranks(values, length, prime):
    rows = [
        [values[position - index] % prime for index in range(1, length + 1)]
        for position in range(length, len(values))
    ]
    augmented = [
        row + [-values[position] % prime]
        for row, position in zip(rows, range(length, len(values)), strict=True)
    ]
    return [nmod_mat(rows, prime).rank(), nmod_mat(augmented, prime).rank()]


def window_ranks(coefficients, level, prime):
    rows = [
        [coefficients[2 * level + 1 + row - column] % prime
         for column in range(2 * level + 1)]
        for row in range(level)
    ]
    return [
        nmod_mat(rows, prime).rank(),
        nmod_mat(rows + [[1] * (2 * level + 1)], prime).rank(),
    ]


def signed_runs(coefficients, level):
    """Scan both signs on [1,3r], retaining the greatest rational upper bound."""
    endpoint = 3 * level
    best = None
    count = 0
    for lag in range(1, endpoint):
        position = 1
        while position + lag <= endpoint:
            sign = coefficients[position] * coefficients[position + lag]
            start = position
            position += 1
            while (
                position + lag <= endpoint
                and coefficients[position] * coefficients[position + lag] == sign
            ):
                position += 1
            length = position - start
            upper = 1750 * length - 231 * (start + lag)
            if best is None or upper > best['bound']:
                best = {'bound': upper, 'i': start, 'k': lag, 'R': length, 'sign': sign}
            count += 1
    require(best is not None, 'no signed runs')
    return {
        'r': level, 'maximum': best, 'runs': count,
        'eligible': best['bound'] < 25 * level,
    }
