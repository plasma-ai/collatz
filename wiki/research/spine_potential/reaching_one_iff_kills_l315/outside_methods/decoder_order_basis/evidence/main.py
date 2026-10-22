"""Check finite primitive decoder bases and certified natural controls.

Run from the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/evidence/main.py

Domain: every binary prefix of lengths 1 through 8, the retained natural
controls, and six members of the explicitly proved pd family. Arithmetic is
Python integers and fractions.Fraction, on one thread. Expected runtime is
several seconds. --quick has the same coverage; --inputs can select a
replacement witness for a failure test. No infinite H1 assertion is tested.
The universal recurrence, family and reset proofs are in the owning pages.
"""

from __future__ import annotations

import json
import sys
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import gcd, lcm
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser

Poly = tuple[int, ...]
Column = tuple[Poly, Poly]
Columns = tuple[Column, Column]


def require(condition: bool, message: str) -> None:
    """Enforce an obligation even under optimized Python."""
    if not condition:
        raise ValueError(message)


def trim(values: list[int] | tuple[int, ...]) -> Poly:
    """Store a polynomial without trailing zero coefficients."""
    result = list(values)
    while result and result[-1] == 0:
        result.pop()
    return tuple(result)


def coefficient(poly: Poly, index: int) -> int:
    """Read a coefficient, treating missing or negative indices as zero."""
    return poly[index] if 0 <= index < len(poly) else 0


def combine(a: Poly, b: Poly, x: int = 1, y: int = 1) -> Poly:
    """Compute an exact integer linear combination of polynomials."""
    return trim(
        [
            x * coefficient(a, k) + y * coefficient(b, k)
            for k in range(max(len(a), len(b)))
        ]
    )


def multiply(a: Poly, b: Poly) -> Poly:
    """Multiply integer polynomials by complete convolution."""
    if not a or not b:
        return ()
    values = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            values[i + j] += x * y
    return trim(values)


def shift(poly: Poly, amount: int = 1) -> Poly:
    """Multiply a polynomial by a power of X."""
    return (0,) * amount + poly if poly else ()


def monomial(degree: int, value: int = 1) -> Poly:
    """Construct one nonzero monomial."""
    return (0,) * degree + (value,)


def content(column: Column) -> int:
    """Take the gcd of every coefficient in both rows."""
    return gcd(*(abs(x) for row in column for x in row))


def h2(poly: Poly) -> int:
    """Compute the coefficient height weighted by powers of two."""
    return sum(abs(x) * 2**k for k, x in enumerate(poly))


def value(poly: Poly) -> int:
    """Evaluate an integer polynomial at two."""
    return sum(x * 2**k for k, x in enumerate(poly))


def height(column: Column, seed: int) -> int:
    """Compute the pair height with the original positive carrier."""
    return (seed + 1) * h2(column[0]) + h2(column[1])


def integer_value(column: Column, seed: int) -> int:
    """Evaluate the same carrier integer used by the consumer."""
    return (seed + 1) * value(column[0]) + value(column[1])


def determinant(columns: Columns) -> Poly:
    """Compute the complete polynomial determinant."""
    return combine(
        multiply(columns[0][0], columns[1][1]),
        multiply(columns[1][0], columns[0][1]),
        1,
        -1,
    )


def decoder(word: list[int]) -> tuple[list[Fraction], list[int]]:
    """Build literal rational coefficients and prefix odd counts."""
    odd_counts = [0]
    series = []
    for bit in word:
        require(bit in (0, 1), 'nonbinary input')
        series.append(Fraction(1 - bit, 3 ** odd_counts[-1]))
        odd_counts.append(odd_counts[-1] + bit)
    return series, odd_counts


def discrepancy(column: Column, series: list[Fraction], degree: int) -> Fraction:
    """Read one residual coefficient from its complete convolution."""
    return sum(
        (x * series[degree - k] for k, x in enumerate(column[0]) if k <= degree),
        Fraction(0),
    ) - coefficient(column[1], degree)


def verify_forms(
    columns: Columns, series: list[Fraction], order: int, seed: int, det_constant: int
) -> None:
    """Check order, full contents, determinant and actual integer quotients."""
    require(det_constant > 0, 'nonpositive determinant constant')
    require(determinant(columns) == monomial(order, det_constant), 'determinant')
    for column in columns:
        require(content(column) == 1, 'nonprimitive full column')
        for k in range(order):
            require(discrepancy(column, series, k) == 0, 'approximation order')
        require(integer_value(column, seed) % 2**order == 0, 'evaluation congruence')
        require(
            abs(integer_value(column, seed)) <= height(column, seed), 'value height'
        )
    quotients = [integer_value(column, seed) // 2**order for column in columns]
    require(
        value(columns[0][0]) * quotients[1] - value(columns[1][0]) * quotients[0]
        == det_constant,
        'same-integer determinant identity',
    )
    require(any(quotients), 'nonzero integer pair')


@dataclass(frozen=True)
class State:
    """Store a primitive basis and its two diagonal degrees."""

    order: int
    columns: Columns
    degrees: tuple[int, int]

    @property
    def determinant_constant(self) -> int:
        """Read the positive product of diagonal leading coefficients."""
        return coefficient(self.columns[0][0], self.degrees[0]) * coefficient(
            self.columns[1][1], self.degrees[1]
        )


def verify_state(state: State, series: list[Fraction], seed: int) -> None:
    """Check all Popov conditions and the determinant height boundary."""
    columns, degrees = state.columns, state.degrees
    require(sum(degrees) == state.order, 'degree sum')
    for j in range(2):
        require(len(columns[j][j]) - 1 == degrees[j], 'diagonal degree')
        require(coefficient(columns[j][j], degrees[j]) > 0, 'diagonal sign')
        require(len(columns[1 - j][j]) - 1 < degrees[j], 'off-diagonal row degree')
        require(all(len(row) - 1 <= degrees[j] for row in columns[j]), 'column degree')
    require(len(columns[0][1]) - 1 < degrees[0], 'strict lower-left degree')
    verify_forms(columns, series, state.order, seed, state.determinant_constant)
    heights = [height(column, seed) for column in columns]
    require(
        heights[0] * heights[1]
        >= (seed + 1) * state.determinant_constant * 2**state.order,
        'determinant height boundary',
    )


def basis(
    word: list[int], seed: int, *, full_denominator: bool = False
) -> Iterator[tuple[State, dict[str, Any] | None]]:
    """Generate primitive columns, checking every transition from first principles."""
    series, odd_counts = decoder(word)
    state = State(0, (((1,), ()), ((), (1,))), (0, 0))
    verify_state(state, series, seed)
    yield state, None
    for s in range(len(word)):
        columns, degrees = state.columns, state.degrees
        errors = [discrepancy(column, series, s) for column in columns]
        minimal = lcm(*(error.denominator for error in errors))
        available = 3 ** odd_counts[s]
        require(available % minimal == 0, 'complete denominator clearing')
        denominator = available if full_denominator else minimal
        scaled = [error * denominator for error in errors]
        require(
            all(error.denominator == 1 for error in scaled), 'integer discrepancies'
        )
        integers = [int(error) for error in scaled]
        eligible = [j for j in range(2) if integers[j]]
        require(bool(eligible), 'both discrepancies vanish')
        i = min(eligible, key=lambda j: (degrees[j], j))
        j = 1 - i
        leading = coefficient(columns[j][j], degrees[j])
        correction = coefficient(columns[i][j], degrees[j] - 1)
        raw_other: Column = (
            combine(columns[j][0], columns[i][0], integers[i], -integers[j]),
            combine(columns[j][1], columns[i][1], integers[i], -integers[j]),
        )
        raw_pivot: Column = (
            combine(
                shift(columns[i][0]), raw_other[0], leading * integers[i], -correction
            ),
            combine(
                shift(columns[i][1]), raw_other[1], leading * integers[i], -correction
            ),
        )
        raw: Columns = (raw_pivot, raw_other) if i == 0 else (raw_other, raw_pivot)
        contents = [content(column) for column in raw]
        require(all(k > 0 for k in contents), 'zero raw column')
        sign = 1 if integers[i] > 0 else -1
        normalized: list[Column] = []
        for a, column in enumerate(raw):
            require(
                all(x % contents[a] == 0 for row in column for x in row),
                'content division',
            )
            normalized.append(
                (
                    tuple(sign * x // contents[a] for x in column[0]),
                    tuple(sign * x // contents[a] for x in column[1]),
                )
            )
        new_degrees = list(degrees)
        new_degrees[i] += 1
        next_state = State(
            s + 1, (normalized[0], normalized[1]), (new_degrees[0], new_degrees[1])
        )
        verify_state(next_state, series, seed)
        require(
            next_state.determinant_constant * contents[0] * contents[1]
            == leading * integers[i] ** 2 * state.determinant_constant,
            'determinant update with both contents',
        )
        old_heights = [height(column, seed) for column in columns]
        new_heights = [height(column, seed) for column in next_state.columns]
        upper_other = (
            abs(integers[i]) * old_heights[j] + abs(integers[j]) * old_heights[i]
        )
        upper_pivot = (
            2 * leading * abs(integers[i]) * old_heights[i]
            + abs(correction) * upper_other
        )
        require(new_heights[j] * contents[j] <= upper_other, 'nonpivot height bound')
        require(
            new_heights[i] * contents[i] <= upper_pivot, 'pivot weighted height bound'
        )
        old_values = [integer_value(column, seed) for column in columns]
        new_values = [integer_value(column, seed) for column in next_state.columns]
        eval_other = integers[i] * old_values[j] - integers[j] * old_values[i]
        eval_pivot = 2 * leading * integers[i] * old_values[i] - correction * eval_other
        require(
            new_values[j] * contents[j] == sign * eval_other, 'nonpivot integer update'
        )
        require(
            new_values[i] * contents[i] == sign * eval_pivot, 'pivot integer update'
        )
        record = {
            'b': denominator,
            'E': integers,
            'pivot': i + 1,
            'leading': leading,
            'correction': correction,
            'contents': contents,
            'D': next_state.determinant_constant,
            'heights': new_heights,
            'evaluations': new_values,
        }
        state = next_state
        yield state, record


def shortcut(seed: int) -> int:
    """Apply the literal positive-carrier shortcut map."""
    return (3 * seed + 1) // 2 if seed % 2 else seed // 2


def word_from_seed(seed: int, length: int) -> list[int]:
    """Generate an actual finite parity word."""
    word = []
    for _ in range(length):
        word.append(seed % 2)
        seed = shortcut(seed)
    return word


def realize(word: list[int]) -> int:
    """Construct and check a positive natural realizer of a finite word."""
    carry, odd = 0, 0
    for k, bit in enumerate(word):
        carry = 3**bit * carry + bit * 2**k
        odd += bit
    modulus = 2 ** len(word)
    seed = (-carry * pow(3**odd, -1, modulus)) % modulus + modulus
    require(word_from_seed(seed, len(word)) == word, 'natural prefix realization')
    return seed


def orbit(seed: int, limit: int) -> tuple[list[int], int]:
    """Certify a complete eventually periodic future or fail on exhaustion."""
    states: list[int] = []
    seen: dict[int, int] = {}
    current = seed
    while current not in seen:
        require(len(states) < limit, 'orbit limit exhausted: no future certificate')
        seen[current] = len(states)
        states.append(current)
        current = shortcut(current)
    cycle_start = seen[current]
    require(shortcut(states[-1]) == states[cycle_start], 'cycle closure')
    return states, cycle_start


def orbit_at(states: list[int], cycle_start: int, time: int) -> int:
    """Read a state using the certified periodic extension."""
    if time < len(states):
        return states[time]
    return states[cycle_start + (time - cycle_start) % (len(states) - cycle_start)]


def depth(seed: int) -> int:
    """Compute the natural centered binary valuation."""
    centered = seed + 1
    require(centered > 0, 'natural depth domain')
    return (centered & -centered).bit_length() - 1


def certified_pd(states: list[int], cycle_start: int, time: int) -> bool:
    """Decide pd against the entire certified future."""
    period = len(states) - cycle_start
    endpoint = max(time, cycle_start) + period
    initial = depth(orbit_at(states, cycle_start, time))
    # Every later occurrence of a tested periodic phase has larger elapsed
    # time and the same depth. This finite maximum certifies the entire tail.
    return all(
        3 * depth(orbit_at(states, cycle_start, future))
        <= 3 * initial + 2 * (future - time)
        for future in range(time, endpoint)
    )


def check_prefixes(inputs: dict[str, Any]) -> str:
    """Replay both denominator choices on every declared binary prefix."""
    require(inputs['binary_length'] == 8, 'declared complete prefix coverage')
    count = transitions = 0
    for length in range(1, inputs['binary_length'] + 1):
        for bits in product((0, 1), repeat=length):
            word = list(bits)
            seed = realize(word)
            minimal = list(basis(word, seed))
            full = list(basis(word, seed, full_denominator=True))
            require(
                [state for state, _ in minimal] == [state for state, _ in full],
                'clearing denominator changes primitive basis',
            )
            count += 1
            transitions += length
    expected = sum(2**length for length in range(1, inputs['binary_length'] + 1))
    require(count == expected, 'binary prefix coverage')
    return (
        f'{count} prefixes; {transitions} transitions, each with two clearing choices'
    )


def check_witness(inputs: dict[str, Any]) -> str:
    """Regenerate the retained complete-column content witness."""
    fixture = inputs['content_witness']
    word = word_from_seed(fixture['seed'], fixture['order'])
    state, record = list(basis(word, fixture['seed']))[-1]
    require(record is not None, 'missing transition')
    require(
        [[list(row) for row in column] for column in state.columns]
        == fixture['columns'],
        'literal endpoint columns',
    )
    require(list(state.degrees) == fixture['degrees'], 'literal endpoint degrees')
    require(
        record == fixture['record'], 'literal contents, heights and integer evaluations'
    )
    full_state, full_record = list(basis(word, fixture['seed'], full_denominator=True))[
        -1
    ]
    require(
        full_state == state and full_record is not None, 'full denominator endpoint'
    )
    require(full_record['b'] == 27, 'complete 3-power denominator')
    require(full_record['contents'] == [72, 432], 'complete 3-power contents')
    return 'seed 3, order 8; minimal and full clearing, including even contents'


def check_family(inputs: dict[str, Any], limit: int) -> str:
    """Check exact family members and the failed local height inequality."""
    require(inputs['family_depths'] == [1, 2, 3, 4, 5, 6], 'declared family coverage')
    for d in inputs['family_depths']:
        k = 3 ** (d - 1)
        numerator = 2**k + 1
        require(numerator % 3**d == 0 and numerator % 3 ** (d + 1) != 0, 'family v3')
        core = numerator // 3**d
        require(core > 0 and core % 2 == 1, 'family natural odd core')
        seed = 2**d * core - 1
        states, cycle_start = orbit(seed, limit)
        for j in range(d + 1):
            require(
                orbit_at(states, cycle_start, j) == 3**j * 2 ** (d - j) * core - 1,
                'family odd block',
            )
        require(
            orbit_at(states, cycle_start, d) == 2**k, 'family power-of-two endpoint'
        )
        require(orbit_at(states, cycle_start, d + k) == 1, 'family terminates')
        require(certified_pd(states, cycle_start, 0), 'family entire-future pd')
        word = word_from_seed(seed, d + 1)
        state, record = list(basis(word, seed))[-1]
        require(
            state.columns == (((0, 1), ()), ((3**d,), monomial(d))),
            'family exact first-zero columns',
        )
        require(
            record is not None and record['contents'] == [1, 1], 'family full contents'
        )
        require(state.determinant_constant == 1, 'family determinant')
        heights = [height(column, seed) for column in state.columns]
        require(heights == [2 * (seed + 1), 3**d * (seed + 1) + 2**d], 'family heights')
        if d >= 2:
            require(max(heights) > 2 ** (d + 1) * (seed + 1), 'local-law refutation')
        else:
            require(max(heights) == 2 ** (d + 1) * (seed + 1), 'depth-one equality')
    return f'{len(inputs["family_depths"])} exact family members, all complete futures'


def lift_columns(prefix: Poly, denominator: int, time: int, tails: Columns) -> Columns:
    """Transport tail columns with the complete original prefix."""
    columns = []
    for q, p in tails:
        columns.append(
            (
                tuple(denominator * x for x in q),
                combine(multiply(prefix, q), shift(p, time)),
            )
        )
    return columns[0], columns[1]


def check_natural_controls(inputs: dict[str, Any], limit: int) -> str:
    """Check natural bases and all selected certified pd reset forms."""
    require(
        inputs['natural_seeds'] == [0, 1, 2, 3, 7, 27, 151], 'declared natural controls'
    )
    require(inputs['natural_order'] == 32, 'declared natural order coverage')
    anchors = transitions = 0
    for seed in inputs['natural_seeds']:
        states, cycle_start = orbit(seed, limit)
        word = word_from_seed(seed, inputs['natural_order'])
        minimal = list(basis(word, seed))
        full = list(basis(word, seed, full_denominator=True))
        require(
            [state for state, _ in minimal] == [state for state, _ in full],
            'natural basis clearing covariance',
        )
        transitions += inputs['natural_order']
        for time, current in enumerate(states):
            if time and states[time - 1] % 2:
                continue
            d = depth(current)
            if not d or not certified_pd(states, cycle_start, time):
                continue
            anchors += 1
            word = word_from_seed(seed, time + d + 1)
            series, odd_counts = decoder(word)
            denominator = 3 ** odd_counts[time]
            prefix = trim(
                [
                    (1 - word[k]) * 3 ** (odd_counts[time] - odd_counts[k])
                    for k in range(time)
                ]
            )
            core = (current + 1) // 2**d
            require(core >= 1 and core % 2 == 1, 'anchor odd core')
            require(
                denominator * (seed + 1) + value(prefix) == 2**time * (current + 1),
                'positive carrier prefix identity',
            )
            for r in range(d + 1):
                tails: Columns = (((1,), ()), ((), monomial(r)))
                columns = lift_columns(prefix, denominator, time, tails)
                verify_forms(columns, series, time + r, seed, denominator)
                require(
                    [height(column, seed) for column in columns]
                    == [2 ** (time + d) * core, 2 ** (time + r)],
                    'within-block exact boundary',
                )
            tails = (((0, 1), ()), ((3**d,), monomial(d)))
            columns = lift_columns(prefix, denominator, time, tails)
            order = time + d + 1
            verify_forms(columns, series, order, seed, denominator)
            expected = [2**order * core, 2 ** (order - 1) * (3**d * core + 1)]
            require(
                [height(column, seed) for column in columns] == expected,
                'reset heights',
            )
            require(
                [integer_value(column, seed) for column in columns] == expected,
                'same reset integers',
            )
            require(all(h >= 2**order for h in expected), 'reset strict-bound failure')
    require(anchors > 0, 'no certified pd anchor checked')
    return f'{len(inputs["natural_seeds"])} seeds; {transitions} transitions; {anchors} pd run starts'


def run_group(checker: Checker, label: str, task: Callable[[], str]) -> None:
    """Report a finite check group without suppressing failed obligations."""
    try:
        detail = task()
    except (ArithmeticError, KeyError, TypeError, ValueError) as error:
        checker.check(label, False, str(error))
    else:
        checker.check(label, True, detail)


def main() -> int:
    """Run all retained evidence groups and propagate the verdict."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--inputs',
        type=Path,
        default=Path(__file__).parent / 'assets' / 'controls.json',
    )
    parser.add_argument('--orbit-limit', type=int, default=1024)
    arguments = parser.parse_args()
    inputs = json.loads(arguments.inputs.read_text())
    checker = Checker()
    run_group(
        checker,
        'rational basis on all short natural-realized words',
        lambda: check_prefixes(inputs),
    )
    run_group(
        checker, 'literal complete-content witness', lambda: check_witness(inputs)
    )
    run_group(
        checker,
        'entire-future pd family and failed local law',
        lambda: check_family(inputs, arguments.orbit_limit),
    )
    run_group(
        checker,
        'natural recurrences and exact reset boundary',
        lambda: check_natural_controls(inputs, arguments.orbit_limit),
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
