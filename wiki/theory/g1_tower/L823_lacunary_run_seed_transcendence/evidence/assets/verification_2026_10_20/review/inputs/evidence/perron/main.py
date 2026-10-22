"""Exact finite controls for the primitive-matrix Perron seed theorem.

From the repository root:
    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/
        routes/perron_orbit_theta_stratum/evidence/main.py
(Join the displayed path onto one command line.)

Uses Python integers, fractions, and tools.Checker; writes no files.
Default: 16384 seed bits and 16 exact recurrence indices per example.
--quick: 4096 bits, with the same algebraic controls.
Expected runtime: a few seconds to a minute, depending on the machine.

Checks literal per-one sums against independently updated cylinder carries
and the two-block analytic carrier, finite block boundary terms, finite-prefix
and shifted-tail restoration, and orientation/constant/normalization mutations.
Examples include bounded gaps with dependent values, a singular primitive
matrix, and a DIV*/TENDING family outside the L765 cone. These are finite
identity and convention checks, not proofs of transcendence, Perron
asymptotics, infinite membership, or the imported arithmetic theorem.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

Matrix = tuple[tuple[int, ...], ...]
Vector = tuple[int, ...]


def dot(left: Vector, right: Vector) -> int:
    """Integer scalar product, refusing inconsistent dimensions."""
    if len(left) != len(right):
        raise ValueError('inconsistent vector dimensions')
    return sum(x * y for x, y in zip(left, right))


def mv(matrix: Matrix, column: Vector) -> Vector:
    """Ordinary matrix action on a column."""
    return tuple(dot(row, column) for row in matrix)


def transpose(matrix: Matrix) -> Matrix:
    """Transpose the square matrix used in the monomial convention."""
    return tuple(tuple(row[i] for row in matrix) for i in range(len(matrix)))


def orbit(matrix: Matrix, initial: Vector, count: int) -> list[Vector]:
    """Exact finite orbit, without spectral approximation."""
    result = [initial]
    for _ in range(count - 1):
        result.append(mv(matrix, result[-1]))
    return result


def literal_seed(letters: list[int]) -> int:
    """The defining per-one sum modulo 2^len(letters)."""
    modulus = 1 << len(letters)
    total, inverse_power = 0, 1
    inverse_three = pow(3, -1, modulus)
    for position, bit in enumerate(letters):
        if bit not in (0, 1):
            raise ValueError('nonbinary letter')
        if bit:
            inverse_power = inverse_power * inverse_three % modulus
            total = (total + (1 << position) * inverse_power) % modulus
    return -total % modulus


def cylinder_seed(letters: list[int]) -> int:
    """Update the affine cylinder carry before inverting one denominator."""
    modulus = 1 << len(letters)
    carry = ones = 0
    for position, bit in enumerate(letters):
        carry = (3**bit * carry + bit * (1 << position)) % modulus
        ones += bit
    return -carry * pow(3, -ones, modulus) % modulus


def letters_from_schedule(w: list[int], n: list[int], size: int) -> list[int]:
    """Construct exactly size letters, refusing an exhausted or invalid tail."""
    result: list[int] = []
    for j in range(len(w) - 1):
        depth = w[j + 1] - w[j]
        gap = n[j + 1] - n[j] - depth
        if depth <= 0 or gap <= 0:
            raise ValueError('not a positive run/gap schedule')
        result.extend([1] * min(depth, size - len(result)))
        result.extend([0] * min(gap, size - len(result)))
        if len(result) == size:
            return result
    raise ValueError('finite schedule does not cover requested precision')


def carrier_residue(
    matrix: Matrix,
    states: list[Vector],
    a: Vector,
    b: Vector,
    bits: int,
) -> tuple[int, int, int, int]:
    """Evaluate both support streams and normalize only after exact division."""
    st = transpose(matrix)
    px, denominator = mv(st, a), mv(st, b)
    py = tuple(a[i] + denominator[i] - b[i] for i in range(len(a)))
    n0, w0 = dot(a, states[0]), dot(b, states[0])
    if min(px + py) <= 0 or min(denominator) < 0 or n0 < 0 or w0 < 0:
        raise ValueError('shift required before evaluating this carrier')
    modulus = 1 << (bits + n0)
    first = second = 0
    for q in states:
        ex, ey, den = dot(px, q), dot(py, q), dot(denominator, q)
        if min(ex, ey) >= bits + n0:
            break
        first = (first + pow(2, ex, modulus) * pow(3, -den, modulus)) % modulus
        second = (second + pow(2, ey, modulus) * pow(3, -den, modulus)) % modulus
    else:
        raise ValueError('support window exhausted before a certified cutoff')
    difference = (first - second) % modulus
    if difference % (1 << n0):
        raise ValueError('normalization division is not integral')
    normalized = difference // (1 << n0) * pow(3, w0, 1 << bits)
    predicted = (-1 - normalized) % (1 << bits)
    return predicted, first, second, modulus


def finite_boundary(checks: Checker, name: str, w: list[int], n: list[int]) -> None:
    """Check the finite telescope including its terminal term, over Q."""
    count = 2
    endpoint = n[count] - n[0]
    letters = letters_from_schedule(w, n, endpoint)
    ones = 0
    literal = Fraction(0)
    for t, bit in enumerate(letters):
        ones += bit
        if bit:
            literal += Fraction(2**t, 3**ones)
    boundary = Fraction(2**endpoint, 3 ** (w[count] - w[0]))
    signed_sum = Fraction(0)
    for j in range(count):
        depth = w[j + 1] - w[j]
        signed_sum += Fraction(
            2 ** (n[j + 1] - n[0]) - 2 ** (n[j] - n[0] + depth),
            3 ** (w[j + 1] - w[0]),
        )
    checks.check(
        name + ': finite boundary identity', literal == 1 + signed_sum - boundary
    )
    checks.check(name + ': missing boundary mutation fires', literal != 1 + signed_sum)


def example(
    checks: Checker,
    name: str,
    matrix: Matrix,
    initial: Vector,
    a: Vector,
    b: Vector,
    bits: int,
) -> tuple[list[int], list[int]]:
    """Finite independent constructions for one fully specified schedule."""
    states = orbit(matrix, initial, 96)
    n = [dot(a, q) for q in states]
    w = [dot(b, q) for q in states]
    d = [w[j + 1] - w[j] for j in range(16)]
    g = [n[j + 1] - n[j] - d[j] for j in range(16)]
    checks.check(name + ': positive schedule at 16 indices', min(d + g) > 0)
    st = transpose(matrix)
    px, den = mv(st, a), mv(st, b)
    py = tuple(a[i] + den[i] - b[i] for i in range(len(a)))
    checks.check(
        name + ': contracting coordinates and nonnegative denominator exponents',
        min(px + py) > 0 and min(den) >= 0,
    )
    checks.check(
        name + ': support exponent interface at 16 indices',
        all(
            dot(px, states[j]) == n[j + 1]
            and dot(py, states[j]) == n[j] + d[j]
            and dot(den, states[j]) == w[j + 1]
            for j in range(16)
        ),
    )
    checks.check(
        name + ': coordinate transpose convention', dot(mv(st, px), states[3]) == n[5]
    )
    predicted, first, second, modulus = carrier_residue(matrix, states, a, b, bits)
    letters = letters_from_schedule(w, n, bits)
    literal = literal_seed(letters)
    checks.check(
        name + ': literal seed equals cylinder seed', literal == cylinder_seed(letters)
    )
    checks.check(name + ': literal seed equals carrier', literal == predicted)
    checks.check(
        name + ': omitted constant mutation fires',
        literal != (predicted + 1) % (1 << bits),
    )
    checks.check(
        name + ': omitted normalization mutation fires',
        literal != (-1 - (first - second)) % (1 << bits),
    )
    prefix = [1, 0, 1, 1, 0]
    extended_modulus = 1 << (bits + len(prefix))
    restored = (
        literal_seed(prefix + [0] * bits)
        + (1 << len(prefix)) * predicted * pow(3, -sum(prefix), extended_modulus)
    ) % extended_modulus
    checks.check(
        name + ': nonempty prefix restoration',
        restored == literal_seed(prefix + letters),
    )
    finite_boundary(checks, name, w, n)
    if name == 'bounded_gap':
        checks.check(
            'non-symmetric orientation mutation fires',
            dot(mv(matrix, px), states[3]) != n[5],
        )
        checks.check(
            'bounded-gap closed column formula',
            all(
                states[j] == (2 * 7**j - 1 - 3 * j, 2 * 7**j + 3 * j, 2 * 7**j + 1)
                and d[j] == 12 * 7**j - 3
                and g[j] == 3
                for j in range(16)
            ),
        )
        checks.check(
            'dependent values: first stream equals eight times second',
            (first - 8 * second) % modulus == 0,
        )
        checks.check(
            'same-index class does not cancel in the signed difference',
            (first - second) % modulus != 0,
        )
    if name == 'singular':
        checks.check(
            'singular closed column formula',
            all(states[j] == tuple(6**j * z for z in initial) for j in range(16)),
        )
    if name == 'outside_cone':
        checks.check(
            'negative h increments at every checked index',
            all(3 * d[j] - 2 * (n[j + 1] - n[j]) < 0 for j in range(16)),
        )
        checks.check('strict real drift uses exact integers', 3**7 > 2**11)
        q = [3 * d[j + 1] - 2 * g[j] for j in range(15)]
        debt = [5 * d[j] - q[j] for j in range(15)]
        checks.check(
            'outside-cone positive finite clearance and descent', min(q + debt) > 0
        )
        anchors = [n[j] - n[0] for j in range(16)]
        scores = [3 * d[j] - 2 * anchors[j] for j in range(16)]
        checks.check(
            'outside-cone exact anchor-score differences',
            all(scores[j + 1] - scores[j] == -debt[j] for j in range(15)),
        )
        checks.check(
            'outside-cone exact exit-clearance identities',
            all(scores[j + 1] + 2 * (anchors[j] + d[j]) == q[j] for j in range(15)),
        )
    return w, n


def main() -> int:
    """Execute every finite control, including a positive-coordinate shift."""
    args = evidence_parser(__doc__ or '').parse_args()
    bits = 4096 if args.quick else 16384
    checks = Checker()
    matrix = ((4, 3, 0), (1, 2, 4), (2, 2, 3))
    initial = (1, 2, 3)
    square = tuple(mv(transpose(matrix), row) for row in matrix)
    checks.check(
        'bounded-gap matrix has positive square',
        min(x for row in square for x in row) > 0,
    )
    example(checks, 'bounded_gap', matrix, initial, (0, 0, 1), (1, 0, 0), bits)
    singular = ((2, 2, 2), (3, 3, 3), (1, 1, 1))
    checks.check(
        'singular matrix is positive with duplicate columns',
        len(set(transpose(singular))) == 1,
    )
    example(checks, 'singular', singular, (2, 3, 1), (0, 1, 0), (1, 0, 0), bits)
    companion = (
        (0, 1, 0, 0, 0),
        (0, 0, 1, 0, 0),
        (0, 0, 0, 1, 0),
        (0, 0, 0, 0, 1),
        (1, 1, 0, 0, 0),
    )
    base = (30, 35, 41, 48, 56)
    example(
        checks,
        'outside_cone',
        transpose(companion),
        (1, 0, 0, 0, 0),
        tuple(11 * x for x in base),
        tuple(7 * x for x in base),
        bits,
    )
    a, b = (-1, 0, 2), (1, 0, 0)
    st = transpose(matrix)
    checks.check(
        'signed observation really needs a coordinate shift', min(mv(st, a)) == 0
    )
    shifted_a, shifted_b = mv(st, mv(st, a)), mv(st, mv(st, b))
    shifted_w, shifted_n = example(
        checks, 'shifted', matrix, initial, shifted_a, shifted_b, bits
    )
    states = orbit(matrix, initial, 96)
    original_w = [dot(b, q) for q in states]
    original_n = [dot(a, q) for q in states]
    checks.check(
        'observation shift is exactly a two-block schedule tail',
        shifted_w[:16] == original_w[2:18] and shifted_n[:16] == original_n[2:18],
    )
    prefix_length = original_n[2] - original_n[0]
    prefix = letters_from_schedule(original_w, original_n, prefix_length)
    tail = letters_from_schedule(shifted_w, shifted_n, bits)
    target_modulus = 1 << (bits + prefix_length)
    restored = (
        literal_seed(prefix + [0] * bits)
        + (1 << prefix_length)
        * literal_seed(tail)
        * pow(3, -sum(prefix), target_modulus)
    ) % target_modulus
    checks.check(
        'positive-coordinate tail restores the original literal seed',
        restored
        == literal_seed(
            letters_from_schedule(original_w, original_n, bits + prefix_length)
        ),
    )
    checks.check(
        'zero-gap boundary has rational all-ones seed',
        literal_seed([1] * bits) == (1 << bits) - 1,
    )
    print(f'Finite scope: {bits} seed bits; 16 recurrence indices per example.')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
