"""Check the twenty finite estimates in L14517.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/evidence/main.py

Allow a minute. NumPy sums bounded integer arrays. Python integers,
fractions and integer roots from gmpy2 give all rate comparisons.
Quick mode samples the rows of the lifted operators only. The proof
gives the estimates at arbitrary lengths and the counting argument.
"""

from __future__ import annotations

import zlib
from fractions import Fraction
from itertools import combinations_with_replacement, product
from pathlib import Path
from struct import Struct

import numpy as np
from gmpy2 import iroot

from tools import Checker, evidence_parser

ASSETS = Path(__file__).parent / 'assets'
DEN = 10**8
Table = list[tuple[int, ...]]
Half = tuple[int, ...]

# p, q, G, cutoff, depth, k numerator and denominator, rate numerator, exponent
SINGLE = (
    (7, 3, 6, 8, 2, 3, 1, 5296300113, '0.74977210'),
    (8, 3, 6, 8, 2, 3, 2, 19177655020, '0.89112609'),
    (9, 4, 6, 6, 2, 4, 1, 3915204490, '0.54985553'),
    (11, 4, 6, 6, 2, 2, 1, 16802206258, '0.71979575'),
    (13, 4, 6, 6, 1, 5, 4, 76007533685, '0.84991771'),
    (11, 5, 6, 6, 2, 4, 1, 3504871521, '0.45261463'),
    (12, 5, 6, 6, 2, 3, 1, 6072132837, '0.51328540'),
    (13, 5, 4, 8, 2, 2, 1, 2002985594, '0.58138952'),
    (14, 5, 4, 8, 2, 3, 2, 3410258165, '0.63500023'),
    (16, 5, 6, 6, 1, 2, 1, 37864230381, '0.71781776'),
    (17, 5, 6, 6, 1, 3, 2, 74152941400, '0.75855667'),
    (18, 5, 6, 6, 1, 11, 10, 176425927516, '0.79578375'),
)

# p, q, left and right rate numerators, exponent
COUPLED = (
    (5, 3, 357112223, 342428497, '0.392242'),
    (7, 4, 415965615, 394145694, '0.343855'),
    (9, 5, 456676980, 429626919, '0.313206'),
    (8, 5, 316097160, 306493646, '0.234967'),
    (7, 3, 1365802214, 998428181, '0.749492'),
)


def greedy(p: int, q: int, length: int) -> tuple[int, ...]:
    """Compute the digits of one with denominator q**i after i places."""
    numerator = 1
    digits = []
    for i in range(1, length + 1):
        digit, numerator = divmod(p * numerator, q**i)
        digits.append(digit)
    return tuple(digits)


def recognizer(p: int, q: int, length: int, reverse: bool) -> Table:
    """Build the suffix automaton in reading order, then identify equal states."""
    limit = greedy(p, q, length)
    alphabet = range(p // q + 1)
    forbidden = set()
    for i, bound in enumerate(limit):
        for digit in range(bound + 1, len(alphabet)):
            word = (*limit[:i], digit)
            forbidden.add(word[::-1] if reverse else word)

    # The forward 7/3 input uses all prefix lengths, even if equivalent.
    direct = not reverse and (p, q) == (7, 3)
    prefixes = {w[:i] for w in forbidden for i in range(len(w))}
    if direct:
        prefixes = {limit[:i] for i in range(length)}
    states = [()]
    table = []
    for state in states:
        row = []
        for digit in alphabet:
            word = (*state, digit)
            tails = [word[i:] for i in range(len(word) + 1)]
            if forbidden.intersection(tails):
                row.append(-1)
                continue
            child = next(t for t in tails if t in prefixes)
            if child not in states:
                states.append(child)
            row.append(states.index(child))
        table.append(tuple(row))
    if direct:
        return table

    # Refinement in breadth-first order keeps the first name of each class.
    labels = [0] * len(table)
    while True:
        signatures = [tuple(-1 if t < 0 else labels[t] for t in row) for row in table]
        classes = list(dict.fromkeys(signatures))
        refined = [classes.index(s) for s in signatures]
        if refined == labels:
            return classes
        labels = refined


def read_vector(name: str, layout: str, parameters: tuple, count: int) -> np.ndarray:
    """Check one zlib stream, its full parameter list and exact payload size."""
    header = Struct('<' + layout)
    size = header.size + 4 * count
    stream = zlib.decompressobj()
    raw = stream.decompress((ASSETS / name).read_bytes(), size + 1)
    if len(raw) != size or not stream.eof or stream.unused_data:
        raise ValueError(f'Bad length for {name}')
    if header.unpack_from(raw) != parameters:
        raise ValueError(f'Bad parameters for {name}')
    return np.frombuffer(raw, dtype='<u4', offset=header.size)


def support(
    table: Table,
    halves: list[Half],
    rows: list[tuple[int, int]],
    base: int,
    unit: int,
    depth: int,
) -> np.ndarray:
    """Form actual differences of sums of accepted words at depth d."""
    width = base**depth
    # Unit zero denotes the digitwise difference alphabet -2,...,2.
    ratio = base * pow(unit, -1, width) if unit else base
    values = []
    for start in range(len(table)):
        paths = [(start, 0)]
        for i in range(depth):
            place = pow(ratio, i, width)
            paths = [
                (child, (value + place * digit) % width)
                for state, value in paths
                for digit, child in enumerate(table[state])
                if child >= 0
            ]
        values.append({v for _, v in paths})

    sums = []
    for half in halves:
        totals = {0}
        for state in half:
            totals = {(s + x) % width for s in totals for x in values[state]}
        sums.append(totals)

    # Each digit difference is shifted by two in base five. In that case
    # every half sum is at most (width-1)/2 and no wrap occurs.
    offset = 0 if unit else (width - 1) // 2
    masks = [sum(1 << ((offset - x) % width) for x in xs) for xs in sums]
    stride = (width + 7) // 8
    packed = bytearray()
    for left, right in rows:
        bits = 0
        for x in sums[left]:
            bits |= masks[right] << x
        folded = (bits | (bits >> width)) & ((1 << width) - 1)
        packed.extend(folded.to_bytes(stride, 'little'))
    data = np.frombuffer(packed, dtype=np.uint8).reshape(len(rows), stride)
    return np.unpackbits(data, axis=1, count=width, bitorder='little').view(np.bool_)


def balanced(checker: Checker, p: int, q: int, rate: int) -> None:
    """Enumerate all reachable rows of the forward equal-digit-sum test."""
    table = recognizer(p, q, 14, False)
    states = [((0, 0), (0, 0))]
    edges = []
    for left, right in states:
        targets = []
        for a, b, c, d in product(range(2), repeat=4):
            if a + b != c + d:
                continue
            u, v, y, z = [
                table[s][bit] for s, bit in zip(left + right, (a, b, c, d), strict=True)
            ]
            if min(u, v, y, z) < 0:
                continue
            child = tuple(sorted((tuple(sorted((u, v))), tuple(sorted((y, z))))))
            if child not in states:
                states.append(child)
            targets.append(states.index(child))
        edges.append(targets)

    name = f'cert_{p}{q}_right_e4zc_M14.zlib'
    parameters = (b'E4ZCCRT1', p, q, 14, len(states), rate, DEN)
    vector = read_vector(name, '8s4I2Q', parameters, len(states)).tolist()
    checker.check(
        f'{name} on {len(states)} rows',
        min(vector) > 0
        and all(
            DEN * sum(vector[j] for j in successors) <= rate * value
            for value, successors in zip(vector, edges, strict=True)
        ),
    )


def root_up(n: int, degree: int) -> int:
    """Compute a ceiling and check the upper bound with ordinary integers."""
    lower, exact = iroot(n, degree)
    upper = int(lower) + int(not exact)
    if upper**degree < n:
        raise ArithmeticError('Insufficient upper root')
    return upper


def norm_ok(value: int, lifts: list[int], a: int, b: int, rate: int) -> bool:
    """Test the a/b norm or, when b=0, the maximum over the lifts."""
    if b == 0:
        return DEN * max(lifts) <= rate * value
    if b == 1:
        return DEN**a * sum(x**a for x in lifts) <= (rate * value) ** a
    scale = 10 ** (12 * b)
    upper = sum(root_up(scale * x**a, b) for x in lifts if x)
    return DEN**a * upper**b <= scale * (rate * value) ** a


def operator(
    checker: Checker,
    name: str,
    table: Table,
    halves: list[Half],
    rows: list[tuple[int, int]],
    vector: np.ndarray,
    base: int,
    unit: int,
    a: int,
    b: int,
    rate: int,
    quick: bool,
) -> None:
    """Sum over ordered digit choices, storing a zero row for every rejection."""
    width = vector.shape[1]
    n = len(halves)
    lookup = np.zeros((n + 1, n + 1, width), dtype=np.uint32)
    inverse = (-np.arange(width) - int(unit == 0)) % width
    for i, (left, right) in enumerate(rows):
        lookup[left, right] = vector[i]
        if left != right:
            lookup[right, left] = vector[i, inverse]

    # Each half-action is a tuple of digits in the original slots.
    # Sort only the successor states. Rejected actions have index n.
    choices = list(product(range(len(table[0])), repeat=len(halves[0])))
    index = {half: i for i, half in enumerate(halves)}
    child = np.empty((n, len(choices)), dtype=np.int64)
    for i, half in enumerate(halves):
        for j, digits in enumerate(choices):
            target = tuple(
                sorted(table[s][d] for s, d in zip(half, digits, strict=True))
            )
            child[i, j] = n if target[0] < 0 else index[target]

    # Each signed sum fixes the parent columns and the child indices.
    sums = np.array([sum(digits) for digits in choices])
    differences = sums[:, None] - sums[None, :]
    lifts = np.arange(base * width).reshape(base, width)
    actions = []
    for sigma in range(-max(sums), max(sums) + 1):
        pos, neg = np.nonzero(differences == sigma)
        residue = sigma % base if unit else sigma + 2
        parents = lifts[:, residue::base]
        columns = (
            unit * ((parents - sigma) // base) % width if unit else parents // base
        )
        actions.append((pos, neg, residue, columns))

    selected = np.arange(0, len(rows), 101 if quick else 1)
    checked = 0
    for start in range(0, len(selected), 32):
        batch = selected[start : start + 32]
        left, right = np.array([rows[i] for i in batch]).T
        values = np.zeros((len(batch), base, width), dtype=np.int64)
        for pos, neg, residue, columns in actions:
            plus = child[left[:, None], pos]
            minus = child[right[:, None], neg]
            # At most 4**6 terms below 2**32, so every sum fits in 44 bits.
            subtotal = lookup[plus, minus].sum(axis=1, dtype=np.int64)
            values[:, :, residue::base] += subtotal[:, columns]
        for i, block in zip(batch, values, strict=True):
            for w, (v, entries) in enumerate(
                zip(vector[i].tolist(), block.T.tolist(), strict=True)
            ):
                if not norm_ok(v, entries, a, b, rate):
                    checker.check(f'{name} row {i} column {w}', False)
                    return
                checked += 1
    checker.check(f'{name} on {checked} coordinates', checked == len(selected) * width)


def lifted(
    checker: Checker,
    p: int,
    q: int,
    group: int,
    length: int,
    depth: int,
    a: int,
    b: int,
    rate: int,
    quick: bool,
    side: str = '',
) -> None:
    """Read a full or sparse vector against the reconstructed domain."""
    forward = side == 'right'
    digitwise = side == 'left' and p < 2 * q
    base, unit = (q, p) if forward else (p, q)
    if digitwise:
        base, unit = 5, 0
    table = recognizer(p, q, length, not forward)
    halves = list(combinations_with_replacement(range(len(table)), group // 2))
    rows = list(combinations_with_replacement(range(len(halves)), 2))
    active = support(table, halves, rows, base, unit, depth)
    size, width = active.shape
    count = int(active.sum())
    if side:
        if forward:
            name = 'cert_73_right_3adic_M10_d6.zlib'
            layout = '8s7I2Q'
            prefix = (b'Q2CRT001', p, q, length, depth)
        else:
            mode = 'zc' if digitwise else 'padic'
            name = f'cert_{p}{q}_left_{mode}_M{length}_d{depth}_k{a}.zlib'
            layout = '8s10I2Q'
            prefix = (b'L4CRT001', int(digitwise), p, q, length, depth, a, b)
        parameters = (*prefix, size, width, count, rate, DEN)
        vector = np.zeros_like(active, dtype=np.uint32)
        vector[active] = read_vector(name, layout, parameters, count)
    else:
        norm = str(a) if b == 1 else f'{a}_{b}'
        name = f'cert_{p}_{q}_G{group}_M{length}_d{depth}_k{norm}.zlib'
        fields = (0x4D414834, group, p, q, length, depth, a, b, rate, DEN, size, width)
        vector = read_vector(name, '8I2Q2I', fields, size * width).reshape(size, width)
    checker.check(
        f'{name} support {count}/{size * width}', np.array_equal(vector > 0, active)
    )
    operator(checker, name, table, halves, rows, vector, base, unit, a, b, rate, quick)


def renewal(checker: Checker, p: int, length: int, m: int, rate: Fraction) -> None:
    """Compute the first fifteen renewal coefficients by cyclic addition."""
    q = 5
    limit = greedy(p, q, 14 + length)
    width = p**length
    total = Fraction()
    scale = 10**15
    for k in range(15):
        paths = [(k, 0)]
        for step in range(length):
            paths = [
                (state + 1 if digit == limit[state] else 0, p * value + q**step * digit)
                for state, value in paths
                for digit in range(limit[state] + 1)
            ]
        digits = [value for state, value in paths if state == 0]
        counts = [1] + [0] * (width - 1)
        for _ in range(m):
            counts = [
                sum(counts[(t - value) % width] for value in digits)
                for t in range(width)
            ]
        energy = sum(v * v for v in counts)
        root = root_up(scale ** (2 * m) * energy, 2 * m)
        total += Fraction(root, scale) / rate ** (length + k)

    tail = (Fraction(p, q) / rate) ** length / rate**15 / (1 - 1 / rate)
    margin = Fraction({19: 162647, 21: 177321}[p], scale)
    checker.check(f'{p}/5 renewal sum with tail', rate > 1 and total + tail < 1 - margin)


def log_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose the log after removing a power of two to keep t at most 1/3."""
    shifts = 0
    while x >= 2:
        shifts += 1
        x /= 2
    if x < 1:
        raise ValueError('Log argument below one')
    lower = tail = Fraction()
    for t, weight in ((Fraction(1, 3), shifts), ((x - 1) / (x + 1), 1)):
        lower += weight * sum(2 * t**i / i for i in range(1, 41, 2))
        tail += weight * 2 * t**41 / (41 * (1 - t * t))
    return lower, lower + tail


def exponent(
    checker: Checker,
    p: int,
    q: int,
    group: int,
    loss: Fraction,
    left: Fraction,
    target: str,
    right: Fraction | None = None,
) -> None:
    """Bound the raw exponent from above and the original count rate from below."""
    ln_q, upper_q = log_bounds(Fraction(q))
    lower_p, upper_p = log_bounds(Fraction(p))
    lower_alpha = lower_p / upper_q
    lower_factor = loss * lower_alpha
    factor = loss * upper_p / ln_q
    phi = log_bounds(left)[1] / ln_q
    if right is None:
        bound = phi / (group - factor)
        lower_c = lower_factor / (group - lower_factor)
        upper_c = factor / (group - factor)
    else:
        bound = (phi + factor * log_bounds(right)[1] / (3 * ln_q)) / 4
        lower_c = lower_factor / 3
        upper_c = factor / 3
    checker.check(
        f'{p}/{q} exponent {target}',
        group > factor and bound < Fraction(target) < lower_alpha - 1,
    )
    if (p, q) in {(5, 3), (7, 4), (9, 5), (8, 5), (9, 4), (11, 5), (12, 5)}:
        checker.check(
            f'{p}/{q} saving at h + floor(h/20)',
            lower_c > Fraction(1, 20)
            and lower_alpha - 1 - Fraction(target) > 20 * upper_c * Fraction('0.0071'),
        )


def mixed(checker: Checker) -> None:
    """Pair the sixth moment on the left at 7/3 with the terminal fourth moment."""
    left = next(row[-2] for row in SINGLE if row[:2] == (7, 3))
    right = next(row[-2] for row in COUPLED if row[:2] == (7, 3))
    lower_p, upper_p = log_bounds(Fraction(7))
    lower_q, upper_q = log_bounds(Fraction(3))
    lower_alpha, upper_alpha = lower_p / upper_q, upper_p / lower_q
    lower_c, upper_c = 4 * lower_alpha / 27, 4 * upper_alpha / 27
    phi = log_bounds(Fraction(left, DEN))[1] / lower_q
    terminal = log_bounds(Fraction(right, DEN))[1] / lower_q
    gamma = Fraction('0.73961402')
    checker.check(
        '7/3 mixed exponent',
        phi / 6 + upper_c * terminal / 4 < gamma < lower_alpha - 1,
    )
    checker.check(
        '7/3 mixed saving at h + floor(h/20)',
        lower_c > Fraction(1, 20)
        and lower_alpha - 1 - gamma > 20 * upper_c * Fraction('0.006'),
    )
    # Use a lower bound on t to bound the interpolated exponent from above.
    t = lower_alpha / (9 - lower_alpha) / upper_c
    checker.check(
        '7/3 at the first deadline',
        upper_alpha / (9 - upper_alpha) < lower_c
        and (1 - t) * (upper_alpha - 1) + t * gamma < Fraction('0.741709'),
    )
    checker.check(
        '7/3 at the second deadline',
        upper_c < lower_alpha / 6 and gamma < Fraction('0.749492'),
    )


def main() -> int:
    """Run all vector, renewal and exponent checks."""
    args = evidence_parser('Check the twenty Mahler estimates.').parse_args()
    checker = Checker()
    if args.quick:
        print('Quick mode checks all supports but only every 101st lifted row.')
    for p, q, group, length, depth, a, b, rate, target in SINGLE:
        lifted(checker, p, q, group, length, depth, a, b, rate, args.quick)
        exponent(checker, p, q, group, Fraction(a - b, a), Fraction(rate, DEN), target)
    for p, q, left, right, target in COUPLED:
        length, k = (14, 4) if p < 2 * q else (10, 2)
        lifted(checker, p, q, 4, length, 3, k, 1, left, args.quick, 'left')
        if p < 2 * q:
            balanced(checker, p, q, right)
        else:
            lifted(checker, p, q, 4, length, 6, 1, 0, right, args.quick, 'right')
        exponent(
            checker,
            p,
            q,
            4,
            Fraction(k - 1, k),
            Fraction(left, DEN),
            target,
            Fraction(right, DEN),
        )
    for p, length, m, value, target in (
        (19, 2, 32, '3.649467245', '0.82803856'),
        (21, 1, 64, '4.110844450', '0.89151211'),
    ):
        rate = Fraction(value)
        renewal(checker, p, length, m, rate)
        exponent(checker, p, 5, 2 * m, Fraction(1), rate ** (2 * m), target)
    mixed(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
