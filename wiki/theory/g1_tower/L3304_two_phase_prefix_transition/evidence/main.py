"""Reconstruct exact phase transitions, full prices and compatible controls.

Uses the retained full integral-source routines. No cached basis or
private scratch is an input; all acceptance comparisons are exact.
"""

import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat

from tools import evidence_parser

SOURCE = (
    Path(__file__).resolve().parents[4]
    / 'research'
    / 'spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources'
)
sys.path.insert(0, str(SOURCE / 'evidence/util'))
sys.path.insert(0, str(SOURCE / 'escape_costs/evidence/util'))

from checks import CHECKER, require
from degree_update import weighted_graph
from phase_basis import phase_basis
from prefix_filter import matrix_norm, rowlist, source
from source import pair_record, v2


def rational(x):
    return fmpq(x.numerator, x.denominator)


def transition(m):
    t = F(2, 3) ** m
    b = 81 + 36 * t + 48 * t**2 + 40 * t**3 + 256 * t**4
    return fmpq_mat(
        [
            [rational(24 * t**3), rational(-8 * t**3)],
            [rational(512 * t - 3 * b), rational(b)],
        ]
    )


def symbolic():
    t, z = fmpq_poly([0, 1]), fmpq(2, 3)

    def local(x):
        c = 1 + (1 - z) * sum((2 * x) ** j for j in range(1, 5))
        e = 1 - 2 * z * x
        return [
            [x**3, x**3 * (1 - 2 * x)],
            [(c - x**3) / (z - 1), (e - x**3 * (1 - 2 * x)) / (z - 1)],
        ]

    def product(a, b):
        return [
            [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)
        ]

    b = 81 + 36 * t + 48 * t**2 + 40 * t**3 + 256 * t**4
    h = [[24 * t**3, -8 * t**3], [512 * t - 3 * b, b]]
    want = product(
        local(z * t), [[16 * t**4, 0], [sum((2 * t) ** j for j in range(4)), 1]]
    )
    actual = product(h, local(t))
    for i in range(2):
        for j in range(2):
            require(
                actual[i][j] == 81 * want[i][j],
                'symbolic transition coefficient identity',
            )
    require(
        h[0][0] * h[1][1] - h[0][1] * h[1][0] == 4096 * t**4,
        'symbolic transition determinant',
    )


def finite_original_bank(m, sign):
    # More than the next cut's required precision, with an actual positive
    # realization of every chosen letter. Different m gives a different seed.
    word = []
    for j in range(4 * (m + 2)):
        word.extend([1] * (1 + (j + 3) // 4) + [0])
    seed, multiplier, carry = 0, 1, 0
    for time, bit in enumerate(word):
        if ((multiplier * seed + carry) >> time) % 2 != bit:
            seed += 2**time
        if bit:
            multiplier *= 3
            carry = 3 * carry + sign * 2**time
    seed += 2 ** len(word)
    state = seed
    for bit in word:
        require(state > 0 and state % 2 == bit, 'positive finite original control')
        state = (3 * state + sign) // 2 if bit else state // 2
    return seed + sign


def phase(m):
    degree = 4 * m
    contact = 2 * degree
    basis, coefficients, _ = phase_basis(4, m)
    copied, prefix = source('ramp', 4 * (m - 2), len(coefficients))
    require(copied == coefficients, 'literal original tail source agrees')
    odd, even, depth, _, _ = prefix
    k = odd + depth
    r = k - 1
    precision = even + k + contact + 5
    graph = weighted_graph(basis, coefficients, degree, prefix)
    total_degree = degree + k
    raw = fmpz_mat(
        [
            [
                sum(int(graph[i, j]) for j in range(total_degree + 1)),
                sum(
                    int(graph[i, j])
                    for j in range(total_degree + 1, 2 * total_degree + 2)
                ),
            ]
            for i in range(2)
        ]
    )
    modulus = 3**r
    residue = (-int(raw[0, 1]) * pow(int(raw[1, 1]), -1, modulus)) % modulus
    initial = fmpz_mat([[1, residue], [0, modulus]])
    reduced, change = (initial * graph).lll(transform=True)
    require(
        change * initial * graph == reduced and abs(int(change.det())) == 1,
        'full weighted reduction is unimodular on the filter',
    )
    coordinates = change * initial
    image = fmpq_mat(
        [[fmpq(int(raw[i, j]), modulus) for j in range(2)] for i in range(2)]
    )
    integral_image = fmpq_mat(coordinates) * image
    require(
        all(x.denominator == 1 for x in integral_image),
        'normalized filtered image is integral',
    )
    require(
        abs(int(integral_image.det())) == 3 * 2**precision, 'full filtered image index'
    )
    require(abs(int(coordinates.det())) == modulus, 'exact source filter index')

    # Test ordinary combinations, cancellation combinations, and all returned
    # filtered basis rows, without replacing their complete coefficient costs.
    pairs = [(p, q) for p in range(-3, 4) for q in range(-3, 4)]
    pairs += [(int(coordinates[i, 0]), int(coordinates[i, 1])) for i in range(2)]
    eta = F(2, 3) ** (3 * m)
    for p, q in pairs:
        full_cost = sum(
            abs(p * int(graph[0, j]) + q * int(graph[1, j]))
            for j in range(graph.ncols())
        )
        paid = F(full_cost, modulus)
        weighted = 3 ** (degree + 1) * (eta * abs(p) + abs(q))
        require(
            F(601, 729) * weighted <= paid <= 172 * weighted,
            'two-sided complete polynomial price',
        )

    records = [
        pair_record(row, coefficients, degree, contact, depth, prefix)
        for row in rowlist(coordinates * basis)
    ]
    character_rows = 0
    for i, record in enumerate(records):
        u, v = [int(integral_image[i, j]) for j in range(2)]
        complete_gcd = gcd(
            int((coordinates * raw)[i, 0]), int((coordinates * raw)[i, 1])
        )
        require(complete_gcd == int(record['gcd']), 'full evaluated gcd retained')
        require(u % 3 == 0, 'original slope restriction retained')
        if v % 3:
            character_rows += 1
            normalized_gcd = gcd(u, v)
            require(
                normalized_gcd == 2 ** v2(normalized_gcd),
                'escaping row has no residual odd gcd',
            )
        for sign in (-1, 1):
            bank = finite_original_bank(m, sign)
            value = u * bank + sign * v
            require(
                value != 0 and v2(value) >= precision,
                'same-original-bank signed evaluation',
            )
    require(
        character_rows >= 1, 'at least one character row in the full filtered basis'
    )
    # The primitive source lift of a same-bank root, before selecting any
    # short rows. These compatible finite banks vary with the cut.
    bank = finite_original_bank(m, 1)
    actual = [int(raw[i, 0]) * bank + int(raw[i, 1]) for i in range(2)]
    require(
        all(v2(value) == precision for value in actual),
        'both exact original error orders on the unreduced basis',
    )
    require(gcd(*actual) == 2**precision, 'primitive same-bank root divisor')
    root = [actual[1] // 2**precision, -actual[0] // 2**precision]
    require(gcd(*root) == 1, 'primitive source coordinates of the root')
    root_image = [sum(root[i] * int(raw[i, j]) for i in range(2)) for j in range(2)]
    require(
        all(value % modulus == 0 for value in root_image),
        'root belongs to the actual integral filter',
    )
    require(root_image[1] // modulus % 3 == 0, 'root has zero ternary character')
    require(root_image[0] * bank + root_image[1] == 0, 'same bank root is retained')
    return coordinates, image, integral_image, precision


def main():
    args = evidence_parser(__doc__).parse_args()
    symbolic()
    cuts = [2, 3, 6] if args.quick else [2, 3, 4, 5, 6, 8, 10, 14, 18]
    cache = {}
    for m in cuts:
        if m not in cache:
            cache[m] = phase(m)
        if m + 1 not in cache:
            cache[m + 1] = phase(m + 1)
        old, new = cache[m], cache[m + 1]
        h = transition(m)
        t = F(2, 3) ** m
        require(h * old[1] == new[1], 'complete original image transition')
        require(matrix_norm(h) <= 324, 'bounded forward operator')
        require(
            F(81, 4096) / t**4 <= matrix_norm(h.inv()) <= F(243, 4096) / t**4,
            'both inverse norm bounds',
        )
        integral = fmpq_mat(new[0]) * h * fmpq_mat(old[0]).inv()
        require(
            all(x.denominator == 1 for x in integral),
            'integral transition on the actual domains',
        )
        delta = new[3] - old[3]
        require(
            delta == 4 * m + 12 and abs(int(integral.det())) == 2**delta,
            'transition determinant',
        )
        require(gcd(*(int(x) for x in integral)) == 1, 'first Smith factor is one')
        require(
            lcm(*(int(x.denominator) for x in integral.inv())) == 2**delta,
            'inverse denominator is fully retained',
        )
        require(
            integral * old[2] == new[2],
            'new source and old source have equal evaluated forms',
        )
        print(
            f'm={m}: full prices, signed banks, maps and Smith factors checked.',
            flush=True,
        )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
