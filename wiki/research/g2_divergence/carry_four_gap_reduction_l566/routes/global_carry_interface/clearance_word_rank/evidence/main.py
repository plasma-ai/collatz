"""Exact finite controls for the synchronizing clearance-rank obstruction.

Run from the repository root with uv run --no-sync python. Full coverage
also runs under --quick. Stdlib integers/Fractions and tools.Checker only;
no files written. Expected runtime a few seconds. Checks rational-period
blocks, complete multiplier embeddings, progression distributions, actual
pd controls and three explicit rank failures. The universal coefficient
obstruction, synchronization bound and limiting arguments are proved in
the accompanying prose, not by this finite sample.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

Row = tuple[Fraction, ...]
Matrix = tuple[tuple[Fraction | None, ...], ...]


def require(condition: bool, label: str) -> None:
    """Construction guards remain active under Python -O."""
    if not condition:
        raise ValueError(label)


def depth(value: int) -> int:
    """Exact v2(value+1) on positive integers."""
    require(value >= 1, "depth needs a positive input")
    return ((value + 1) & -(value + 1)).bit_length() - 1


def shortcut(value: int) -> int:
    """Literal positive shortcut map."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def score_cutoff(cube: int) -> int:
    """Return H with 32**H > cube * 27**H, using integers only."""
    left, right, horizon = 1, cube, 0
    while left <= right:
        left *= 32
        right *= 27
        horizon += 1
    return horizon


def exact_clearance(value: int) -> int:
    """Whole-future D3, with the analytic cutoff rather than convergence."""
    horizon = score_cutoff((value + 1) ** 3)
    score = 0
    current = value
    for time in range(horizon):
        score = max(score, 3 * depth(current) - 2 * time)
        current = shortcut(current)
    return score


def first_pd_jump(value: int) -> tuple[int, int]:
    """Least score maximizer after one mandatory step, with its exact time."""
    current = shortcut(value)
    horizon = score_cutoff((current + 1) ** 3)
    best_score = -1
    best_time, best_value = 1, current
    for index in range(horizon):
        score = 3 * depth(current) - 2 * index
        if score > best_score:
            best_score = score
            best_time, best_value = index + 1, current
        current = shortcut(current)
    return best_time, best_value


def matrix(rows: tuple[tuple[int | Fraction | None, ...], ...]) -> Matrix:
    """Convert every present entry to exact rational arithmetic."""
    return tuple(tuple(None if entry is None else Fraction(entry) for entry in row)
                 for row in rows)


def multiply(row: Row, operator: Matrix) -> Row:
    """A row times a max-plus matrix with explicit absent paths."""
    return tuple(max(row[i] + operator[i][j] for i in range(3)
                     if operator[i][j] is not None) for j in range(3))


def normalize(row: Row) -> Row:
    """Normalize at coordinate zero."""
    return tuple(entry - row[0] for entry in row)


def fixture(number: int) -> tuple[dict[tuple[int, int], Matrix], Row, Row, Row]:
    """Three declared controls, not a coefficient search or a complete class."""
    if number == 0:
        zero = matrix(((2, 0, 0), (None, 1, 0), (None, None, 1)))
        one = matrix(((1, None, None), (0, 1, None), (0, 0, 2)))
        operators = {(q, 0): zero for q in (0, 1)}
        operators.update({(q, 1): one for q in (0, 1)})
        slopes = (Fraction(1, 2), Fraction(3, 4), Fraction(1, 4))
    elif number == 1:
        operators = {
            (0, 0): matrix(((Fraction(3, 2), -2, Fraction(1, 2)),
                            (None, 1, 3), (None, None, 1))),
            (1, 0): matrix(((Fraction(3, 2), 1, -3),
                            (None, 1, -1), (None, None, 1))),
            (0, 1): matrix(((1, None, None), (2, 1, None), (-1, 3, 4))),
            (1, 1): matrix(((1, None, None), (-2, 1, None), (1, -1, 4))),
        }
        slopes = (Fraction(0), Fraction(1, 3), Fraction(2, 3))
    else:
        require(number == 2, "unknown declared fixture")
        zero = matrix(((Fraction(5, 4), 2, 2), (None, 1, 2), (None, None, 1)))
        one = matrix(((1, None, None), (2, 1, None), (2, 2, Fraction(3, 2))))
        operators = {(q, 0): zero for q in (0, 1)}
        operators.update({(q, 1): one for q in (0, 1)})
        slopes = (Fraction(1, 8),) * 3
    return operators, (Fraction(1),) * 3, (Fraction(1), Fraction(2), Fraction(3)), slopes


def read_word(value: int, operators: dict[tuple[int, int], Matrix],
              initial_zero: Row, initial_one: Row) -> Row:
    """Complete canonical word; no implicit padding or missing leading one."""
    require(value >= 1, "canonical input must be positive")
    previous = value & 1
    row = initial_one if previous else initial_zero
    value >>= 1
    while value:
        bit = value & 1
        row = multiply(row, operators[previous, bit])
        previous = bit
        value >>= 1
    return row


def rank(value: int, clearance: int, data: tuple) -> Fraction:
    """Exact terminal-discounted scalar rank for a declared fixture."""
    operators, initial_zero, initial_one, slopes = data
    row = read_word(value, operators, initial_zero, initial_one)
    return max(entry - slope * clearance for entry, slope in zip(row, slopes, strict=True))


def main() -> int:
    """Recompute all finite controls; cached summaries are not read."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()

    order_ok = frequency_ok = True
    blocks = 0
    for exponent in range(1, 9):
        modulus = 3**exponent
        period = 2 * 3 ** (exponent - 1)
        residues = []
        residue = 1
        for _ in range(period):
            residues.append(residue)
            residue = 2 * residue % modulus
        order_ok &= (residue == 1 and len(set(residues)) == period
                     and set(residues) == {r for r in range(modulus) if r % 3})
        word = ((1 << period) - 1) // modulus
        bits = tuple((word >> index) & 1 for index in range(period))
        for width in range(1, 7):
            actual = Counter(sum(bits[(start + offset) % period] << offset
                                 for offset in range(width)) for start in range(period))
            expected = Counter((1 << width) * r // modulus for r in residues)
            frequency_ok &= actual == expected
            frequency_ok &= all(abs(actual[block] * (1 << width) - period)
                                <= 4 * (1 << width) for block in range(1 << width))
            blocks += 1
    checks.check("orders of two visit every unit modulo 3**k for k=1..8", order_ok)
    checks.check("48 cyclic low-first block distributions match exact remainder intervals",
                 frequency_ok and blocks == 48)

    embeddings_ok = omitted_carry_detected = True
    embeddings = 0
    for base, power, repeats in product((3, 9), range(1, 4), range(1, 4)):
        modulus = base**power
        period = 2 * modulus // 3
        denominator = (1 << period) - 1
        word = denominator // modulus
        low_length = modulus.bit_length()
        core_length = period * repeats
        repeated = word * ((1 << core_length) - 1) // denominator
        source = (repeated + (1 << core_length)) << low_length
        target = modulus * (source + 1) - 1
        expected = (modulus - 1) + (((1 << core_length) - 1
                                    + modulus * (1 << core_length)) << low_length)
        embeddings_ok &= source > 0 and source % 2 == 0 and target == expected
        embeddings_ok &= target % (1 << low_length) == modulus - 1
        embeddings_ok &= (target >> low_length) % (1 << core_length) == (1 << core_length) - 1
        embeddings_ok &= target >> (low_length + core_length) == modulus
        omitted_carry_detected &= target != expected - (modulus - 1)
        embeddings += 1
    checks.check("18 exact multiplier cores include both boundary carries",
                 embeddings_ok and embeddings == 18)
    checks.check("omitting the low affine carry changes every embedded integer",
                 omitted_carry_detected)

    progression_ok = True
    progressions = 0
    for base, power in product((3, 9), range(1, 4)):
        modulus = base**power
        width = modulus.bit_length() + 2
        size = 1 << (width - 1)
        low_values = []
        tops: Counter[int] = Counter()
        for index in range(size):
            source = (1 << width) + 2 * index
            target = modulus * (source + 1) - 1
            low_values.append(target % (1 << width))
            tops[target >> width] += 1
        progression_ok &= set(low_values) == set(range(0, 1 << width, 2))
        progression_ok &= len(low_values) == len(set(low_values))
        progression_ok &= set(tops) == set(range(modulus, 2 * modulus))
        progression_ok &= all(abs(tops[top] * modulus - size) <= 2 * modulus
                              for top in range(modulus, 2 * modulus))
        progressions += 1
    checks.check("six progressions have exact uniform low words and bounded top discrepancy",
                 progression_ok and progressions == 6)

    macro_ok = True
    macros = 0
    for mantissa, exponent in product(range(1, 64, 2), range(6, 13)):
        source = (mantissa << exponent) - 5
        values = [source]
        for _ in range(3):
            values.append(shortcut(values[-1]))
        macro_ok &= tuple(map(depth, values)) == (2, 1, 0, 2)
        macro_ok &= values[-1] == 9 * (mantissa << (exponent - 3)) - 5
        macro_ok &= min(values) > 1
        macros += 1
    checks.check("224 literal 110 segments satisfy every input and output depth-two guard",
                 macro_ok and macros == 224)

    pd_ok = True
    for mantissa in (1, 3, 5, 7, 17, 31, 65, 127):
        exponent = score_cutoff((3 * mantissa) ** 3) + 1
        source = (mantissa << exponent) - 1
        successor = shortcut(source)
        pd_ok &= exact_clearance(source) == 3 * exponent
        pd_ok &= exact_clearance(successor) == 3 * (exponent - 1)
        pd_ok &= depth(source) == exponent and depth(successor) == exponent - 1
    checks.check("eight arbitrary-mantissa adjacent resets use actual whole-future D3", pd_ok)
    checks.check("small exact-clearance boundary control", exact_clearance(1) == 3
                 and exact_clearance(2) == 1 and exact_clearance(3) == 6
                 and exact_clearance(5) == 3)

    jump_ok = True
    for source in range(1, 65):
        time, endpoint = first_pd_jump(source)
        current = source
        for index in range(1, time + 1):
            current = shortcut(current)
            is_pd = exact_clearance(current) == 3 * depth(current)
            jump_ok &= is_pd == (index == time)
        jump_ok &= current == endpoint
    checks.check("64 least-maximizer jumps are exactly the next pd time", jump_ok)

    for number in range(3):
        data = fixture(number)
        operators, initial_zero, initial_one, slopes = data
        contexts = []
        for value in range(1, 256):
            row = read_word(value, operators, initial_zero, initial_one)
            contexts.append((normalize(row), 1))
        reset = None
        for length in range(1, 129):
            following = []
            for row, memory in contexts:
                following.append((normalize(multiply(row, operators[memory, 0])), 0))
            contexts = following
            if len({row for row, _ in contexts}) == 1:
                reset = length
                break
        checks.check(f"fixture {number}: a zero block synchronizes all 255 complete-word controls",
                     reset is not None)

        witness = None
        for mantissa in range(1, 64, 2):
            exponent = max(64, score_cutoff((3 * mantissa) ** 3) + 1)
            source = (mantissa << exponent) - 1
            successor = shortcut(source)
            left = rank(source, 3 * exponent, data)
            right = rank(successor, 3 * (exponent - 1), data)
            if right > left:
                witness = (mantissa, exponent, right - left)
                require(exact_clearance(source) == 3 * exponent, "source annotation was not actual")
                require(exact_clearance(successor) == 3 * (exponent - 1),
                        "target annotation was not actual")
                break
        checks.check(f"fixture {number}: actual pd step defeats its terminal-discount rank",
                     witness is not None)
        if witness is not None:
            print(f"fixture {number}: m={witness[0]}, d={witness[1]}, gain={witness[2]}, "
                  f"minimum slope={min(slopes)}, reset length={reset}")

    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
