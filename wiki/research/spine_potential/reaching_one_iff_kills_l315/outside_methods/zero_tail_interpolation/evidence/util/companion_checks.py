"""Check retained companion identities and exact evaluated lattice witnesses.

Nine finite pairs: five actual natural prefixes and four specified prefixes
of the two infinite positional controls. All arithmetic is integer or Fraction;
no search, lattice reduction, or external approximation theorem is trusted.
The universal construction and second-minimum criterion have written proofs.
These finite checks imply no whole-H1 height bound.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path

from tools import Checker


def require(ok: bool, label: str) -> None:
    """Keep every obligation active under optimized Python."""
    if not ok:
        raise ValueError(label)


def v2(n: int) -> int:
    """Return the finite binary valuation of a nonzero integer."""
    require(n != 0, 'companion valuation of zero')
    return (abs(n) & -abs(n)).bit_length() - 1


def v3(n: int) -> int:
    """Return the finite ternary valuation of a nonzero integer."""
    require(n != 0, 'companion valuation of zero')
    value, exponent = abs(n), 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent


def zero_coefficients(witness: dict, length: int) -> list[int]:
    """Reconstruct the declared word, then assign its successive powers of 3."""
    kind = witness['family']
    word: list[int] = []
    if kind == 'natural':
        x = witness['seed']
        require(isinstance(x, int) and x > 0, 'positive natural control')
        for _ in range(length):
            bit = x % 2
            word.append(bit)
            x = (3 * x + 1) // 2 if bit else x // 2
    else:
        require(kind in ('ramp', 'free_valley'), 'companion word family')
        j = 0
        while len(word) < length:
            if kind == 'ramp':
                word.extend([1] * (5 + j) + [0])
            else:
                depth = 20 + 2 * j
                word.extend([1] * depth + [0])
                word.extend(
                    int((k * k + 3 * k + j) % 7 < 4) for k in range(depth // 2 - 2)
                )
                word.append(0)
            j += 1
    zeros = 0
    result = []
    for bit in word[:length]:
        result.append(0 if bit else 3**zeros)
        zeros += 1 - bit
    return result


def multiply(a: list[int], b: list[int]) -> list[int]:
    """Multiply finite coefficient lists exactly."""
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def evaluation(p: list[int], degree: int) -> int:
    """Return 3^degree times the evaluation at 2/3."""
    return sum(value * 2**j * 3 ** (degree - j) for j, value in enumerate(p))


def determinant(rows: list[list[int]]) -> int:
    """Compute the two-row determinant."""
    return rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]


def hankel_odd(c: list[int], order: int) -> bool:
    """Use row elimination over the two-element field."""
    rows = [sum((c[i + j] % 2) << j for j in range(order)) for i in range(order)]
    for column in range(order):
        pivot = next((i for i in range(column, order) if rows[i] >> column & 1), None)
        if pivot is None:
            return False
        rows[pivot], rows[column] = rows[column], rows[pivot]
        for i in range(column + 1, order):
            if rows[i] >> column & 1:
                rows[i] ^= rows[column]
    return True


def exact_determinant(matrix: list[list[int]]) -> int:
    """Use fraction-free elimination, including singular and row-swap cases."""
    rows = [row[:] for row in matrix]
    sign, divisor = 1, 1
    size = len(rows)
    for k in range(size - 1):
        pivot_row = next((i for i in range(k, size) if rows[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            rows[k], rows[pivot_row] = rows[pivot_row], rows[k]
            sign = -sign
        pivot = rows[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = pivot * rows[i][j] - rows[i][k] * rows[k][j]
                require(numerator % divisor == 0, 'exact determinant division')
                rows[i][j] = numerator // divisor
            rows[i][k] = 0
        divisor = pivot
    return sign * rows[-1][-1]


def check_quotient_determinants(witness: dict, c: list[int]) -> None:
    """Check the mixed quotient identities on the five retained natural seeds."""
    seed, order = witness['seed'], witness['order']
    a = seed + 1
    g: list[int] = []
    for k, value in enumerate(c):
        numerator = (a if k == 0 else 3 * g[-1]) + value
        require(numerator % 2 == 0, 'natural quotient coefficient is integral')
        g.append(numerator // 2)
    require(all(value > 0 for value in g), 'natural quotient is positive')
    s = [a] + [3 * value for value in g]
    hankel = exact_determinant([[c[i + j] for j in range(order)] for i in range(order)])
    ds = []
    for j in (order, order + 1):
        raw = exact_determinant([[s[u + v] for v in range(j)] for u in range(j)])
        require(raw % 3 ** (j - 1) == 0, 'quotient determinant ternary normalization')
        ds.append(raw // 3 ** (j - 1))
    dr, dn = ds
    require(hankel % 2 == dr % 2 == 1, 'odd mixed determinant at normal order')
    h = witness['denominator']
    g0, g1 = witness['contents']
    values = [x + a * y for x, y in witness['primitive_rows']]
    modulus = 2 ** (2 * order - 1)
    require(
        hankel * g0 * values[0] == (-1) ** order * h * 2 * modulus * dn,
        'normal quotient determinant identity',
    )
    difference = 2 * dn - dr
    require(
        hankel * g1 * values[1] == (-1) ** order * h * modulus * difference,
        'companion quotient determinant identity',
    )
    require(values[1] % modulus == 0, 'integer exact-error quotient')
    unit = values[1] // modulus
    require(unit % 2 == 1 and difference % 2 == 1, 'odd exact-error quotient')
    require(
        v3(unit) == v3(h) + v3(difference) - v3(g1) - v3(hankel),
        'exact quotient ternary content',
    )
    expected = {
        (2, 1): (1, 3, -3, 9),
        (1, 2): (-1, 1, 0, 1),
        (72, 3): (-729, -729, 0, 9),
        (48, 4): (531441, -59049, 0, 3),
        (19, 6): (98415, 10935, 0, -5),
    }
    require((hankel, dr, dn, unit) == expected[seed, order], 'mixed determinant table')


def transform(matrix: list[list[int]], rows: list[list[int]]) -> list[list[int]]:
    """Apply the recorded integer row change."""
    return [
        [sum(v[k] * rows[k][j] for k in range(2)) for j in range(2)] for v in matrix
    ]


def cutoff(rows: list[list[int]], exponent: int) -> int:
    """Largest nonnegative bound from the two displayed linear majorants."""
    limit = 2**exponent
    bounds = []
    for a, b in rows:
        if b:
            bounds.append((limit - 1 - abs(a)) // abs(b) - 1)
        else:
            require(abs(a) < limit, 'constant row cannot satisfy the majorant')
    require(bool(bounds), 'independent rows have a nonconstant member')
    return max(0, min(bounds))


def check_preimage(
    witness: dict, row: list[int], c: list[int], *, exact_error: bool = False
) -> None:
    """Reconstruct an odd-denominator auxiliary preimage by Cramer's rule."""
    rows = witness['primitive_rows']
    delta = determinant(rows)
    weights = [
        Fraction(determinant([row, rows[1]]), delta),
        Fraction(determinant([rows[0], row]), delta),
    ]
    require(all(x.denominator % 2 for x in weights), 'odd saturation coefficients')
    polynomials = []
    for component in range(2):
        size = max(len(pair[component]) for pair in witness['polynomials'])
        polynomial = [Fraction(0)] * size
        for weight, content, pair in zip(
            weights, witness['contents'], witness['polynomials'], strict=True
        ):
            for j, value in enumerate(pair[component]):
                polynomial[j] += weight * Fraction(value, content)
        polynomials.append(polynomial)
    denominator = lcm(*(x.denominator for p in polynomials for x in p))
    require(denominator % 2 == 1, 'odd preimage clearing denominator')
    p, q = [[int(x * denominator) for x in poly] for poly in polynomials]
    order = witness['order']
    contact = 2 * order - 1
    require(len(p) <= order and len(q) <= order + 1, 'saturated degree bounds')
    residual = multiply(q, c)
    for k, value in enumerate(p):
        residual[k] -= value
    require(not any(residual[:contact]), 'saturated formal contact')
    if exact_error:
        require(weights[0].numerator % 2 == 0, 'even normal-row coefficient')
        require(weights[1].numerator % 2 == 1, 'odd companion-row coefficient')
        require(q[0] % 2 == 1, 'exact-error odd constant')
        require(residual[contact] % 2 == 1, 'exact-error odd first coefficient')
    values = [evaluation(p, order), evaluation(q, order)]
    require(values == [denominator * x for x in row], 'saturated exact evaluation')
    content = gcd(*values)
    row_content = gcd(*row)
    require(content == denominator * row_content, 'saturated full integer content')
    require(v2(content) == v2(row_content), 'saturation has no extra binary loss')
    primitive = [x // content for x in values]
    require(primitive == [x // row_content for x in row], 'saturated primitive row')


def check_companions(checks: Checker) -> None:
    """Check every retained pair, its changes of basis, and its finite bounds."""
    path = Path(__file__).resolve().parents[1] / 'assets' / 'companion_pairs.json'
    witnesses = json.loads(path.read_text())['witnesses']
    expected = {
        ('natural', 2, 1),
        ('natural', 1, 2),
        ('natural', 72, 3),
        ('natural', 48, 4),
        ('natural', 19, 6),
        ('ramp', None, 22),
        ('ramp', None, 66),
        ('free_valley', None, 21),
        ('free_valley', None, 65),
    }
    identities = {(w['family'], w.get('seed'), w['order']) for w in witnesses}
    require(identities == expected and len(witnesses) == len(expected), 'pair coverage')
    for witness in witnesses:
        order = witness['order']
        contact = 2 * order - 1
        modulus = 2**contact
        c = zero_coefficients(witness, 2 * order + 1)
        require(hankel_odd(c, order), 'odd Hankel order for companion')
        h = witness['denominator']
        require(isinstance(h, int) and h > 0 and h % 2 == 1, 'odd clearing factor')
        pairs = witness['polynomials']
        require(len(pairs) == 2, 'companion pair count')
        evaluated = []
        residuals = []
        for i, (p, q) in enumerate(pairs):
            require(len(p) <= order and len(q) <= order + 1, 'companion degrees')
            require(all(isinstance(x, int) for x in p + q), 'integer companion tuple')
            require(q[0] == h, 'odd companion constant')
            residual = multiply(q, c)
            for k, value in enumerate(p):
                residual[k] -= value
            require(not any(residual[:contact]), 'companion formal contact')
            require(residual[contact] == i * h, 'exact companion first discrepancy')
            residuals.append(residual)
            values = [evaluation(p, order), evaluation(q, order)]
            common = gcd(*values)
            require(values[1] % 2 == 1 and common % 2 == 1, 'no binary content loss')
            require(common == witness['contents'][i], 'full companion integer content')
            evaluated.append([x // common for x in values])
        require(evaluated == witness['primitive_rows'], 'primitive companion rows')
        left = multiply(pairs[0][0], pairs[1][1])
        right = multiply(pairs[1][0], pairs[0][1])
        size = max(len(left), len(right), contact + 1)
        left += [0] * (size - len(left))
        right += [0] * (size - len(right))
        cross = [a - b for a, b in zip(left, right, strict=True)]
        expected_cross = [0] * size
        expected_cross[contact] = h * h
        require(cross == expected_cross, 'exact monomial polynomial determinant')
        delta = determinant(evaluated)
        g0, g1 = witness['contents']
        require(delta == witness['determinant'], 'evaluated determinant witness')
        require(delta * g0 * g1 == 3 * h * h * modulus, 'cleared determinant identity')
        require(v2(delta) == contact, 'exact companion binary determinant content')
        require(v3(delta) == 1 + 2 * v3(h) - v3(g0) - v3(g1), 'exact ternary content')
        odd_core = delta // 2 ** v2(delta) // 3 ** v3(delta)
        require(odd_core > 0 and gcd(odd_core, 6) == 1, 'fully stripped determinant')
        residue = (
            -sum(
                value * 2**k * pow(3, -k, modulus)
                for k, value in enumerate(c[:contact])
            )
            % modulus
        )
        require(residue == witness['target_residue'], 'independent zero-series residue')
        next_modulus = 2 * modulus
        residue_next = (
            -sum(
                value * 2**k * pow(3, -k, next_modulus)
                for k, value in enumerate(c[: contact + 1])
            )
            % next_modulus
        )
        require(
            residue_next == witness['target_residue_next'],
            'independent next target bit',
        )
        require(
            (evaluated[0][0] + residue_next * evaluated[0][1]) % next_modulus == 0,
            'normal row retains its additional bit',
        )
        require(
            (evaluated[1][0] + residue_next * evaluated[1][1]) % next_modulus
            == modulus,
            'companion has exact target valuation',
        )
        require(
            all((a + residue * b) % modulus == 0 for a, b in evaluated), 'value contact'
        )
        least = (residue - 1) % modulus or modulus
        reduced = witness['reduced_rows']
        require(
            abs(determinant(witness['reduction_matrix'])) == 1, 'integer basis change'
        )
        require(
            transform(witness['reduction_matrix'], evaluated) == reduced, 'reduced rows'
        )
        require(
            abs(determinant(reduced)) == delta, 'integer basis preserves determinant'
        )
        saturated = witness['saturated_rows']
        matrix = witness['saturation_reduction']
        require(abs(determinant(matrix)) == 1, 'saturation basis change')
        require(
            transform(matrix, [[modulus, 0], [-residue, 1]]) == saturated,
            'saturated rows',
        )
        require(
            abs(determinant(saturated)) == modulus, 'entire congruence lattice basis'
        )
        for row in saturated:
            check_preimage(witness, row, c)
        for kind, rows in (('reduced', reduced), ('saturated', saturated)):
            unit = witness[kind + '_unit_row']
            combined = transform([unit['combination']], rows)[0]
            common = gcd(*combined)
            require(common == unit['content'] and common % 2 == 1, 'odd coset content')
            row = [x // common for x in combined]
            require(
                row == unit['primitive_row'] and gcd(*row) == 1, 'primitive coset row'
            )
            require(row[1] % 2 == 1, 'coset row denominator is odd')
            require(
                (row[0] + residue_next * row[1]) % next_modulus == modulus,
                'coset row has exact target valuation',
            )
            check_preimage(witness, row, c, exact_error=True)
            require(
                max(map(abs, row)).bit_length() == unit['height_bits'],
                'coset candidate height',
            )
            bound = cutoff([row], contact)
            require(bound == unit['excluded_through_n'], 'coset finite bound')
            least_next = (residue_next - 1) % next_modulus or next_modulus
            require(bound < least_next, 'coset bound respects its entire prefix')
            if bound:
                require(
                    abs(row[0]) + (bound + 1) * abs(row[1]) < modulus,
                    'strict coset majorant',
                )
            require(
                abs(row[0]) + (bound + 2) * abs(row[1]) >= modulus,
                'coset majorant endpoint',
            )
        for rows, bits_key, bound_key in (
            (evaluated, 'height_bits', 'paired_excluded_through_n'),
            (reduced, 'reduced_height_bits', 'reduced_excluded_through_n'),
            (saturated, 'saturated_height_bits', 'saturated_excluded_through_n'),
        ):
            bits = [max(map(abs, row)).bit_length() for row in rows]
            require(bits == witness[bits_key], 'retained row heights')
            bound = cutoff(rows, contact)
            require(
                bound == witness[bound_key] and bound < least, 'finite exclusion bound'
            )
            if bound:
                require(
                    all(abs(a) + (bound + 1) * abs(b) < modulus for a, b in rows),
                    'strict paired finite majorant',
                )
            require(
                any(abs(a) + (bound + 2) * abs(b) >= modulus for a, b in rows),
                'majorant endpoint is maximal',
            )
        if witness['family'] == 'natural':
            seed = witness['seed']
            check_quotient_determinants(witness, c)
            values = [a + (seed + 1) * b for a, b in evaluated]
            require(
                any(values) and all(x % modulus == 0 for x in values),
                'natural pair escape',
            )
            require(v2(values[1]) == contact, 'natural companion has exact valuation')
            if seed == 72:
                require(
                    evaluated[0] == [73, -1] and values == [0, 288],
                    'natural root witness',
                )
                require(
                    residuals[0][2 * order] == -54 * h, 'formal root error survives'
                )
                require(c == [1, 3, 9, 0, 27, 0, 0], 'natural root coefficient witness')
        if witness['family'] == 'free_valley' and order == 65:
            require(delta.bit_length() == 1010, 'large odd-index determinant')
            require(delta > 2 ** (2 * contact + 1), 'same-lattice height obstruction')
            require(witness['reduced_excluded_through_n'] == 0, 'failed reduced pair')
        checks.check(
            f'{witness["family"]} companion pair r={order}',
            True,
            f'M={contact}; primitive heights={witness["height_bits"]}; '
            f'saturated finite bound={witness["saturated_excluded_through_n"]}',
        )
