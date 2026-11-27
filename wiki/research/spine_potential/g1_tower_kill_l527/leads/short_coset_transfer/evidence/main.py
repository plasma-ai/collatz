"""Replay finite arithmetic tests for the sampled short-coset route.

Exact integer, rational, and F_3 arithmetic; python-flint is a project dependency.
The default checks all retained tables. --quick reduces the orders and bit depth.
No finite result here proves irrationality or an asymptotic impossibility.
"""

from fractions import Fraction
from math import gcd, lcm

from flint import fmpq, fmpq_mat, nmod_mat

from tools import Checker, evidence_parser

from util.bit_relations import check_bit_relations
from util.condensation import check_condensation
from util.periodic import check_periodic
from util.released import check_released
from util.repairs import check_repairs
from util.transport import check_transport

EXPECTED_PADE = {
    'affine': [
        (38, 21),
        (108, 81),
        (210, 173),
        (344, 297),
        (510, 452),
        (708, 636),
        (938, 858),
        (1200, 1108),
    ],
    'alternating': [
        (39, 21),
        (110, 90),
        (213, 186),
        (348, 337),
        (515, 514),
        (714, 763),
        (945, 1033),
        (1208, 1390),
    ],
    'binary': [
        (40, 23),
        (109, 89),
        (212, 201),
        (352, 363),
        (521, 580),
        (722, 866),
        (954, 1226),
        (1210, 1650),
    ],
}
EXPECTED_BLOCK = [(261, 276), (890, 1015), (1887, 2211), (3252, 3863)]
EXPECTED_WORDS = {1: 2, 2: 4, 3: 8, 4: 16, 5: 31, 6: 58, 8: 153, 10: 273}


def require(checker, name, condition):
    """Record a failed obligation and stop, also under python -O."""
    if not checker.check(name, bool(condition)):
        raise ArithmeticError(name)


def valuation2(value):
    """Return the valuation of a nonzero integer or rational."""
    value = Fraction(value)
    if not value:
        raise ArithmeticError('valuation of zero')
    a, b = abs(value.numerator), value.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def binary_bits(length, checker):
    """Build the specified determinant-defined sequence, choosing 0 first."""
    beta = [1]

    def determinant(values, start, size, signed):
        def entry(k):
            return (2 * values[k] - 1) % 3 if signed else values[k]

        return int(
            nmod_mat(
                [[entry(start + i + j) for j in range(size)] for i in range(size)], 3
            ).det()
        )

    for size in range(1, (length + 1) // 2 + 1):
        for start, signed in ((1, False), (2, True)):
            candidates = [
                bit for bit in (0, 1) if determinant(beta + [bit], start, size, signed)
            ]
            require(checker, f'bit extension {size}/{start}', candidates)
            beta.append(candidates[0])
    return ([0] + [1 - bit for bit in beta[1:]])[:length]


def coefficients(bits, count):
    """c_j=2^T_j/3^(S_(j+1)-d_0) for d_j=4j+5+b_j, g_j=1."""
    depths = [4 * j + 5 + bit for j, bit in enumerate(bits[: count + 1])]
    odd_clock, value_clock = 0, 0
    result = []
    for j in range(count):
        odd_clock += depths[j]
        result.append(Fraction(1 << value_clock, 3 ** (odd_clock - depths[0])))
        value_clock += 1 + depths[j + 1]
    return result


def normalized_bank_mod(bits, precision):
    """Compute -3^d_0 rho by the original reset recurrence, independently."""
    modulus = 1 << precision
    slope, offset, clock = 1, 0, 0
    depths = [4 * j + 5 + bit for j, bit in enumerate(bits)]
    for j in range(len(depths) - 1):
        multiplier = pow(3, depths[j], modulus)
        offset = (multiplier * offset + (1 << clock)) % modulus
        slope = multiplier * slope % modulus
        clock += 1 + depths[j + 1]
        if clock >= precision:
            rho = -offset * pow(slope, -1, modulus) % modulus
            return -pow(3, depths[0], modulus) * rho % modulus
    raise ArithmeticError('insufficient tape for the declared precision')


def primitive_pair(numerator, denominator):
    """Clear rational denominators, then remove all common integer content."""
    common = lcm(numerator.denominator, denominator.denominator)
    a, b = int(common * numerator), int(common * denominator)
    content = gcd(a, b)
    if not content:
        raise ArithmeticError('zero pair')
    return a // content, b // content


def pade_case(bits, name, n, checker):
    """Solve the actual [2n-1/n] system and check against the reset bank."""
    m = 2 * n
    c = coefficients(bits, m + n + 1)
    fc = [fmpq(x.numerator, x.denominator) for x in c]
    matrix = fmpq_mat([[fc[k - j] for j in range(1, n + 1)] for k in range(m, m + n)])
    require(checker, f'{name}/{n} nonsingular', matrix.det() != 0)
    solution = matrix.solve(fmpq_mat([[-fc[k]] for k in range(m, m + n)]))
    q = [Fraction(1)] + [
        Fraction(int(solution[j, 0].numerator), int(solution[j, 0].denominator))
        for j in range(n)
    ]

    def product(k):
        return sum(q[j] * c[k - j] for j in range(min(k, n) + 1))

    for k in range(m, m + n):
        require(checker, f'{name}/{n} cancellation {k}', product(k) == 0)
    a, b = primitive_pair(sum(product(k) for k in range(m)), sum(q))
    precision = 4096
    f = normalized_bank_mod(bits, precision)
    error = (b * f - a) % (1 << precision)
    require(checker, f'{name}/{n} error is resolved', error != 0)
    observed = (valuation2(error), max(abs(a).bit_length(), abs(b).bit_length()))
    require(
        checker, f'{name}/{n} retained pair', observed == EXPECTED_PADE[name][n - 1]
    )
    print(f'{name} n={n}: valuation={observed[0]}, height_bits={observed[1]}')


def gaussian(n, q):
    """Coefficients G_(n,j)(q), from the finite Gaussian recurrence."""
    row = [Fraction(1)]
    for size in range(1, n + 1):
        row = [
            (row[j] if j < size else 0) + (q ** (size - j) * row[j - 1] if j else 0)
            for j in range(size + 1)
        ]
    return row


def block_case(n, checker):
    """Test the common denominator for the alternating two-ladder bank."""
    m = 4 * n
    h = Fraction(2, 3) ** 8
    q = h * h
    z0, c1 = Fraction(2**25, 3**23), Fraction(2**11, 3**10)
    z1 = z0 * h
    gauss = gaussian(2 * n, h)
    polynomial = [
        (-1) ** j * z0**j * h ** (2 * m * j - (j * j + 3 * j) // 2) * gauss[j]
        for j in range(2 * n + 1)
    ]

    def product(k, z):
        return sum(
            polynomial[j] * z ** (k - j) * q ** ((k - j) * (k - j - 1) // 2)
            for j in range(min(k, 2 * n) + 1)
        )

    for ladder, z in enumerate((z0, z1)):
        for k in range(m, m + n):
            require(checker, f'block/{n}/{ladder} cancellation {k}', product(k, z) == 0)
    numerator = sum(product(k, z0) + c1 * product(k, z1) for k in range(m))
    denominator = sum(polynomial)
    a, b = primitive_pair(numerator, denominator)
    precision = 184 * n * n + 77 * n + 1
    f = normalized_bank_mod([j % 2 for j in range(100)], precision)
    error = (b * f - a) % (1 << precision)
    require(checker, f'block/{n} exact error', error == 1 << (precision - 1))
    observed = (precision - 1, max(abs(a).bit_length(), abs(b).bit_length()))
    require(checker, f'block/{n} retained pair', observed == EXPECTED_BLOCK[n - 1])
    print(f'two-ladder n={n}: valuation={observed[0]}, height_bits={observed[1]}')


def controls(checker):
    """Verify constant-bank resets; all short-certificate root claims are symbolic."""
    for p, eta, depth, gap in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        slope, offset, clock = 1, 0, 0
        for j in range(17):
            require(checker, f'cycle {p}/{eta}/{j}', slope + offset == 1 << clock)
            offset = p**depth * offset + eta * (2**gap - 1) * (1 << clock)
            slope *= p**depth
            clock += depth + gap


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--repairs-only',
        action='store_true',
        help='check only the Gaussian repair grids',
    )
    args = parser.parse_args()
    checker = Checker(quiet=True)
    if args.repairs_only:
        check_repairs(checker, coefficients, normalized_bank_mod, gaussian, args.quick)
        return checker.finish()
    controls(checker)
    bits = binary_bits(512 if not args.quick else 100, checker)
    orders = range(1, 9 if not args.quick else 3)
    for name, tape in (
        ('affine', [0] * 100),
        ('alternating', [j % 2 for j in range(100)]),
        ('binary', bits),
    ):
        for n in orders:
            pade_case(tape, name, n, checker)
    for n in range(1, 5 if not args.quick else 3):
        block_case(n, checker)
    for depth in range(1, 6 if not args.quick else 3):
        stride = 2**depth
        words = {tuple(bits[r + stride * k] for k in range(16)) for r in range(stride)}
        require(checker, f'decimation depth {depth}', len(words) == stride)
        print(f'decimation depth={depth}: distinct length-16 words={len(words)}')
    if not args.quick:
        for length, expected in EXPECTED_WORDS.items():
            words = {tuple(bits[j : j + length]) for j in range(512 - length + 1)}
            require(checker, f'contiguous words {length}', len(words) == expected)
        check_bit_relations(checker, bits)
    check_transport(
        checker, bits, coefficients, normalized_bank_mod, gaussian, args.quick
    )
    check_condensation(checker, bits, coefficients, normalized_bank_mod, args.quick)
    check_released(checker, bits, coefficients, normalized_bank_mod, args.quick)
    check_periodic(checker, args.quick)
    check_repairs(checker, coefficients, normalized_bank_mod, gaussian, args.quick)
    print(
        'Finite arithmetic observations only; no asymptotic or irrationality conclusion.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
