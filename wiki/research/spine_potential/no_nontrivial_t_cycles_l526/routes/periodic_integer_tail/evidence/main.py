"""Exact controls for the integer-tail consumer and periodic carry matching.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail/evidence/main.py

The complete deterministic check takes under a few seconds. It uses exact
integers/Fractions and the shared tools harness; it writes no files.
Input words and all finite ranges are declared here. The prose proves the
universal lattice and repetition results. Only the explicit stopping data
for 1 through 27, combined with that prose's invariant, certify the stated
all-horizon fixed-count obstruction. No full-cycle exclusion is certified.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser

TAIL_27 = '1101111101011011101111010011101101111110011110001010100010011100001000'
SOURCE_39 = '110110110110110110110110101010110110101'
CANDIDATE_39 = '110100111111111111111111101011000100100'
SMALL_DELTA = (
    0,
    1,
    1,
    2,
    2,
    2,
    1,
    3,
    1,
    3,
    2,
    3,
    3,
    2,
    2,
    4,
    3,
    2,
    2,
    4,
    4,
    3,
    3,
    4,
    2,
    4,
    -12,
)


def require(condition: bool, message: str) -> None:
    """Keep necessary guards active under Python optimization."""
    if not condition:
        raise ValueError(message)


def carry(word: str) -> int:
    """Append bits to the chronological affine numerator."""
    require(set(word) <= {'0', '1'}, 'binary word')
    value = 0
    for time, bit in enumerate(word):
        if bit == '1':
            value = 3 * value + 2**time
    return value


def replay(start: int, word: str) -> list[int]:
    """Check every literal parity and return the complete integer path."""
    values = [start]
    for bit in word:
        require(values[-1] % 2 == int(bit), 'incorrect literal parity')
        value = values[-1]
        values.append((3 * value + 1) // 2 if bit == '1' else value // 2)
    return values


def first_one(start: int) -> tuple[str, list[int]]:
    """Compute a bounded first visit to 1, rejecting failure to terminate."""
    values = [start]
    bits = []
    while values[-1] != 1:
        require(len(bits) < 1000, 'first-one computation exceeded its bound')
        value = values[-1]
        bit = value % 2
        bits.append(str(bit))
        values.append((3 * value + 1) // 2 if bit else value // 2)
    return ''.join(bits), values


def check_tail(
    source: str,
    candidate: str,
    start: int,
    head_length: int,
    extra_ones: int,
    expected_surplus: int,
    expected_seed: int,
    expected_endpoint: int,
) -> None:
    """Reconstruct an integer tail from its complete original carry guard."""
    require(len(source) == len(candidate), 'equal original durations')
    count = source.count('1')
    require(candidate.count('1') == count + extra_ones, 'candidate odd count')
    head, tail = candidate[:head_length], candidate[head_length:]
    require(head.count('1') == extra_ones, 'head odd count')
    surplus = Fraction(carry(candidate) - carry(source), 3**count)
    require(surplus == expected_surplus >= 0, 'full nonnegative ternary surplus')
    seed = Fraction(start - surplus + carry(head), 2**head_length)
    require(seed.denominator == 1 and seed == expected_seed, 'integer tail seed')
    source_values = replay(start, source)
    target_values = replay(int(seed), tail)
    require(
        source_values[-1] == target_values[-1] == expected_endpoint, 'common endpoint'
    )
    require(0 < seed < start, 'strict original-seed gain')
    require(
        3**count * seed + carry(tail) == 2 ** len(tail) * expected_endpoint,
        'complete shortened denominator',
    )


def joining_controls() -> None:
    """Check both simple cases and an actual prefix with no forward drop."""
    check_tail('11000', '11010', 3, 1, 1, 2, 1, 1)
    check_tail('1000', '1110', 5, 2, 2, 6, 1, 1)
    check_tail(
        SOURCE_39, CANDIDATE_39, 515496738811, 3, 2, 24, 64437092349, 794488214531
    )
    values = replay(515496738811, SOURCE_39)
    require(min(values[1:]) > values[0], 'no displayed source drop')
    multiplier = Fraction(1)
    minimum = Fraction(2)
    for bit in SOURCE_39:
        multiplier *= Fraction(3 if bit == '1' else 1, 2)
        minimum = min(minimum, multiplier)
    require(
        minimum == Fraction(282429536481, 274877906944) > 1,
        'exact prefix multiplier minimum',
    )


def full_lattice_control() -> None:
    """Full terminal guard, ordered insertions, and a fractional normalization."""
    source = '10' * 41
    candidate = '11' + '0' * 10 + TAIL_27
    count = source.count('1')
    require(len(source) == len(candidate) == 82, '82-symbol length')
    require(candidate.count('1') == 43, 'two inserted ones')
    surplus = Fraction(carry(candidate) - carry(source), 3**count)
    require(surplus == -110586, 'signed original surplus')
    require(
        replay(27, TAIL_27)[-1] == replay(1, source)[-1] == 1, 'full control endpoint'
    )
    p, q = 4, 6
    candidate_positions = [i for i, bit in enumerate(candidate) if bit == '1']
    inserted = candidate_positions[p], candidate_positions[q + 1]
    retained = [
        position
        for i, position in enumerate(candidate_positions)
        if i not in (p, q + 1)
    ]
    source_positions = list(range(0, 82, 2))
    require(inserted == (15, 18), 'insertion times')
    require(retained[p - 1] < inserted[0] < retained[p], 'first insertion order')
    require(retained[q - 1] < inserted[1] < retained[q], 'second insertion order')
    charges = []
    for j, (a, b) in enumerate(zip(source_positions, retained, strict=True)):
        phase = int(j >= p) + int(j >= q)
        charge = 3 ** (2 - phase) * 2**b - 2**a
        if j == p - 1:
            charge += 3 * 2 ** inserted[0]
        if j == q - 1:
            charge += 2 ** inserted[1]
        charges.append(charge)
    raw = int(surplus)
    raw_states = []
    for j, (a, b, charge) in enumerate(
        zip(source_positions, retained, charges, strict=True)
    ):
        raw_states.append(raw)
        backward = sum(
            (Fraction(charges[i], 3 ** (i - j + 1)) for i in range(j, count)),
            Fraction(0),
        )
        require(backward == raw, 'complete backward carry')
        require(raw % 2 ** min(a, b) == 0, 'ordered backward dyadic lattice')
        if j == 1:
            require((a, b, raw) == (2, 1, -331766), 'normalization witness')
            require(
                Fraction(raw, 2**a) == Fraction(-165883, 2),
                'fractional normalized carry',
            )
        raw = 3 * raw - charge
    require(raw == 0, 'full terminal guard')
    require(
        candidate[60:66] == '10' * 3 and retained[33:36] == [60, 62, 64],
        'literal repeated candidate block',
    )
    normalized = [Fraction(64 * raw_states[j], 2 ** (2 * j)) for j in range(33, 37)]
    require(normalized == [-513, -369, -261, -180], 'earned period lattice')
    require(
        3**3 * (normalized[0] - 63) == 4**3 * (normalized[-1] - 63),
        'full-word period defect identity',
    )


def period_endpoint_controls() -> None:
    """Compare divisibility with direct inverse recurrences, including signs."""
    checked = 0
    for length, ones, forcing in [(2, 1, 8), (4, 2, -2), (4, 2, 38), (5, 3, -17)]:
        u, h = 2**length, 3**ones
        delta = u - h
        for repeats in range(1, 5):
            for end in range(-30, 31):
                value = Fraction(end)
                intermediate = [value]
                for _ in range(repeats):
                    value = Fraction(u * value + forcing, h)
                    intermediate.append(value)
                defect = delta * end + forcing
                expected = defect % h**repeats == 0
                require((value.denominator == 1) == expected, 'terminal defect test')
                require(
                    all(item.denominator == 1 for item in intermediate) == expected,
                    'all intermediate lattice guards',
                )
                if expected:
                    initial_defect = delta * int(value) + forcing
                    require(initial_defect % u**repeats == 0, 'initial dyadic defect')
                    require(
                        h**repeats * initial_defect == u**repeats * defect,
                        'exact two-place identity',
                    )
                checked += 1
    require(checked == 976, 'declared endpoint grid')


def sharpness_and_stationarity() -> None:
    """Retain the cost of growing boundaries and the full candidate conductor."""
    for repeats in range(1, 13):
        value = -8 + 4**repeats
        for step in range(repeats):
            numerator = 3 * value - 8
            require(numerator % 4 == 0, 'sharpness intermediate lattice')
            value = numerator // 4
            require(
                value == -8 + 3 ** (step + 1) * 4 ** (repeats - step - 1),
                'sharpness direct trajectory',
            )
        require(value + 8 == 3**repeats, 'sharp ternary defect')
    require(carry('1010') == 7 and carry('1100') == 5, 'same-cell numerators')
    require(replay(1, '1010')[-1] == 1, 'integral source period')
    fixed_carry = Fraction(carry('1010') - carry('1100'), 2**4 - 3**2)
    require(fixed_carry == Fraction(2, 7), 'nonintegral candidate stationary carry')
    require((9 * fixed_carry + 2) / 16 == fixed_carry, 'stationary equation')


def fixed_count_obstruction() -> None:
    """Certify the finite inputs used by the all-horizon invariant proof."""
    for start, expected in enumerate(SMALL_DELTA, 1):
        word, values = first_one(start)
        require(values[-1] == 1 and 1 not in values[:-1], 'first arrival at 1')
        require(len(word) - 2 * word.count('1') == expected, 'stopping-count invariant')
        require(replay(start, word) == values, 'literal stopping path')
        require(
            3 ** word.count('1') * start + carry(word) == 2 ** len(word),
            'independent affine stopping identity',
        )
        if start < 27:
            require(expected >= 0, 'smaller-seed invariant floor')
        else:
            require(
                word == TAIL_27 and (len(word), word.count('1')) == (70, 41),
                'retained 27 itinerary',
            )
            require(values[59] == 23 and min(values[1:59]) > 27, 'first smaller join')
            require(word[:59].count('1') == 37, 'count difference at the join')
            require(
                replay(23, word[59:])[-1] == 1 and word[59:].count('1') == 4,
                '23 completion and its changed count',
            )


def source_three_controls() -> None:
    """Finite corroboration only of the separately proved all-prefix result."""
    source = '11000' + '10' * 6
    for length in range(4, 16):
        word = source[:length]
        count = word.count('1')
        for positions in combinations(range(length), count + 2):
            candidate = ''.join('1' if i in positions else '0' for i in range(length))
            surplus = Fraction(carry(candidate) - carry(word), 3**count)
            require(
                surplus.denominator != 1 or surplus < 0,
                'source 3 two-insertion obstruction',
            )


def actual_block_controls() -> None:
    """Test the two-place identity on literal repeated integer segments."""
    counts = {0: 0, 1: 0}
    for start in range(1, 28):
        word, values = first_one(start)
        for cut in range(len(word)):
            for length in range(1, min(4, len(word) - cut) + 1):
                block = word[cut : cut + length]
                ones = block.count('1')
                delta = 2**length - 3**ones
                block_carry = carry(block)
                for repeats in range(1, 4):
                    end = cut + repeats * length
                    if word[cut:end] != block * repeats:
                        continue
                    x, z = values[cut], values[end]
                    initial = delta * x - block_carry
                    terminal = delta * z - block_carry
                    require(
                        2 ** (repeats * length) * terminal
                        == 3 ** (repeats * ones) * initial,
                        'actual repeated-block identity',
                    )
                    require(
                        initial % 2 ** (repeats * length) == 0,
                        'actual initial dyadic divisibility',
                    )
                    require(
                        terminal % 3 ** (repeats * ones) == 0,
                        'actual terminal ternary divisibility',
                    )
                    counts[int(ones > 0)] += 1
    require(
        all(value > 0 for value in counts.values()), 'zero and nonzero count blocks'
    )


def main() -> int:
    """Run the full finite control set and propagate every failed obligation."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, run in [
        ('complete integer-tail joins and prefix multiplier', joining_controls),
        (
            'ordered backward lattice with full terminal countercontrol',
            full_lattice_control,
        ),
        ('976 exact period endpoint and lattice tests', period_endpoint_controls),
        (
            'boundary sharpness and original-conductor stationarity',
            sharpness_and_stationarity,
        ),
        (
            'all stopping data for the fixed-count obstruction at 27',
            fixed_count_obstruction,
        ),
        ('finite source-3 two-insertion controls', source_three_controls),
        (
            'literal repeated-block controls with varying count and duration',
            actual_block_controls,
        ),
    ]:
        try:
            run()
        except (ValueError, ArithmeticError) as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
